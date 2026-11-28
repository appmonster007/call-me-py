"""Billing service, payment gateway hierarchy, ledger entries, and refunds."""
from __future__ import annotations

from dataclasses import dataclass

from ..core.decorators import retry
from ..core.events import EventBus
from ..core.registry import Registry
from ..errors import PaymentError
from ..models import Invoice, Money, Order


@dataclass
class PaymentReceipt:
    """Receipt produced by a PaymentGateway charge or refund."""

    receipt_id: str
    gateway: str
    amount: Money
    fee: Money
    captured: bool = True


class PaymentGateway:
    """Base payment gateway interface."""

    gateway_name: str = "base"

    def fee_for(self, amount: Money) -> Money:
        return Money.zero(amount.currency)

    def authorize(self, order_id: str, amount: Money) -> str:
        if amount.cents <= 0:
            raise PaymentError("non-positive charge amount")
        return f"auth-{self.gateway_name}-{order_id}"

    def charge(self, order_id: str, amount: Money) -> PaymentReceipt:
        token = self.authorize(order_id, amount)
        return PaymentReceipt(
            receipt_id=f"rcpt-{token}",
            gateway=self.gateway_name,
            amount=amount,
            fee=self.fee_for(amount),
            captured=True,
        )

    def refund(self, receipt: PaymentReceipt) -> PaymentReceipt:
        return PaymentReceipt(
            receipt_id=f"rfnd-{receipt.receipt_id}",
            gateway=self.gateway_name,
            amount=receipt.amount,
            fee=Money.zero(receipt.amount.currency),
            captured=False,
        )


class CardGateway(PaymentGateway):
    """Credit/debit card gateway with percentage + fixed processing fee."""

    gateway_name = "card"

    def fee_for(self, amount: Money) -> Money:
        pct = amount * 0.029
        return pct + Money.from_cents(30, amount.currency)


class WalletGateway(PaymentGateway):
    """Digital wallet gateway with lower percentage fee."""

    gateway_name = "wallet"

    def fee_for(self, amount: Money) -> Money:
        pct = amount * 0.015
        return pct + Money.from_cents(15, amount.currency)


class WireGateway(PaymentGateway):
    """Bank transfer gateway with flat settlement fee."""

    gateway_name = "wire"

    def fee_for(self, amount: Money) -> Money:
        return Money.from_cents(150, amount.currency)


class Ledger:
    """Double-entry style append-only billing ledger."""

    def __init__(self) -> None:
        self.entries: list[dict[str, object]] = []

    def record(self, kind: str, order_id: str, amount: Money, fee: Money) -> None:
        self.entries.append({
            "kind": kind,
            "order_id": order_id,
            "amount_cents": amount.cents,
            "fee_cents": fee.cents,
            "currency": amount.currency,
        })

    def net_volume_cents(self) -> int:
        total = 0
        for row in self.entries:
            amt = int(row["amount_cents"])  # type: ignore[arg-type]
            total += amt if row["kind"] == "charge" else -amt
        return total


class BillingService:
    """Processes order charges, issues invoices, records ledger rows, and handles refunds."""

    def __init__(self, gateways: Registry, ledger: Ledger, bus: EventBus) -> None:
        self.gateways = gateways
        self.ledger = ledger
        self.bus = bus
        self.receipts: dict[str, PaymentReceipt] = {}

    @retry(attempts=2)
    def capture_order(self, order: Order, method: str = "card") -> Invoice:
        gateway: PaymentGateway = self.gateways.resolve(method)
        total = order.grand_total()
        receipt = gateway.charge(order.entity_id, total)
        self.receipts[order.entity_id] = receipt
        self.ledger.record("charge", order.entity_id, receipt.amount, receipt.fee)
        invoice = Invoice(
            invoice_id=f"inv-{order.entity_id}",
            order_id=order.entity_id,
            subtotal=order.raw_subtotal(),
            tax=order.tax_amount,
            total=total,
            paid=True,
        )
        order.invoice = invoice
        self.bus.publish(
            "billing.captured",
            {"order_id": order.entity_id, "gateway": method, "total_cents": total.cents},
            source="billing",
        )
        return invoice

    def refund_order(self, order: Order) -> PaymentReceipt:
        receipt = self.receipts[order.entity_id]
        gateway: PaymentGateway = self.gateways.resolve(receipt.gateway)
        refund_rcpt = gateway.refund(receipt)
        self.ledger.record("refund", order.entity_id, refund_rcpt.amount, refund_rcpt.fee)
        self.bus.publish("billing.refunded", {"order_id": order.entity_id}, source="billing")
        return refund_rcpt


def build_gateway_registry() -> Registry:
    """Populate the default payment gateway registry."""
    reg = Registry("gateways")
    reg.register("card", CardGateway())
    reg.register("wallet", WalletGateway())
    reg.register("wire", WireGateway())
    return reg
