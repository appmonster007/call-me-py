"""Calibration adapters for Harbor sensors.

Each adapter applies the vendor's gain and offset, then clamps the value to the range the
sensor is specified for. Models are looked up by ``"harbor/<model>"``.
"""
from __future__ import annotations

from functools import partial

from ...core import pipe
from ...models import Reading
from ..helpers import Adapter, Calibrator, bounded, calibrate, linear, scale_shift_clamp, scaled, shifted

MODELS: dict[str, Adapter] = {}


def px182_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, -0.26), lambda r: bounded(r, -30.9, 101.6))


hx997_r4: Adapter = linear(1.0015, 0.44, -45.0, 89.9)


def bx27_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0107), -0.51), -34.0, 88.0)


ax847_r2: Adapter = Calibrator(1.0081, -0.19, -57.9, 113.5)


@calibrate(MODELS, "harbor/ax374-r3")

def ax374_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0057), -0.42), -49.5, 100.8)


def bx943_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.29), lambda r: bounded(r, -40.2, 107.2))


bx856_r2: Adapter = partial(scale_shift_clamp, 1.0053, 0.46, -55.0, 88.6)


def px154_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9883), 0.01), -37.5, 109.8)


bx735_r1: Adapter = Calibrator(1.0063, 0.14, -37.6, 106.6)


@calibrate(MODELS, "harbor/wx234-r3")

def wx234_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0061), 0.2), -36.7, 82.7)


def wx815_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, 0.03), lambda r: bounded(r, -29.3, 85.1))


wx327_r3: Adapter = linear(0.999, 0.34, -36.6, 85.6)


def ax313_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9881), 0.12), -41.1, 105.2)


wx967_r4: Adapter = Calibrator(1.0144, -0.18, -30.0, 96.0)


@calibrate(MODELS, "harbor/tx318-r1")

def tx318_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9914), 0.18), -25.8, 90.3)


def px486_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, -0.37), lambda r: bounded(r, -44.2, 113.7))


tx16_r2: Adapter = partial(scale_shift_clamp, 1.0134, 0.27, -49.2, 110.6)


def tx761_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0132), -0.42), -40.6, 88.5)


ax528_r4: Adapter = Calibrator(0.9938, -0.37, -44.7, 110.9)


@calibrate(MODELS, "harbor/hx784-r1")

def hx784_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9882), 0.14), -57.7, 106.8)


def tx306_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, 0.52), lambda r: bounded(r, -27.8, 80.4))


tx999_r2: Adapter = linear(0.9996, 0.51, -49.5, 108.4)


def bx859_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0001), 0.14), -30.8, 94.2)


ax615_r3: Adapter = Calibrator(1.0032, 0.38, -22.4, 91.4)


@calibrate(MODELS, "harbor/ax253-r3")

def ax253_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0094), 0.14), -51.2, 117.9)


def tx874_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, 0.08), lambda r: bounded(r, -35.2, 81.2))


bx998_r3: Adapter = partial(scale_shift_clamp, 1.0064, -0.34, -27.0, 97.6)


def px888_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9945), -0.08), -44.7, 110.0)


bx269_r4: Adapter = Calibrator(1.0035, -0.06, -36.3, 101.7)


@calibrate(MODELS, "harbor/bx454-r3")

def bx454_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9898), -0.45), -45.0, 117.5)


def px420_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.16), lambda r: bounded(r, -25.6, 91.0))


ax841_r1: Adapter = linear(0.9924, -0.48, -48.6, 90.0)


def wx583_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0001), -0.11), -27.5, 103.0)


bx831_r3: Adapter = Calibrator(0.9893, -0.44, -34.0, 95.0)


@calibrate(MODELS, "harbor/hx370-r4")

def hx370_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0124), 0.09), -36.4, 109.3)


def px470_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, -0.23), lambda r: bounded(r, -41.0, 94.9))


hx68_r3: Adapter = partial(scale_shift_clamp, 1.0089, -0.4, -51.8, 111.6)


def wx238_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0029), -0.03), -35.3, 97.8)


bx841_r2: Adapter = Calibrator(1.0027, 0.33, -39.1, 102.5)


@calibrate(MODELS, "harbor/px388-r2")

def px388_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0109), -0.3), -41.5, 82.1)


def hx320_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, 0.11), lambda r: bounded(r, -50.9, 86.6))


ax700_r2: Adapter = linear(0.9959, 0.22, -58.5, 117.6)


def px227_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9868), -0.43), -21.5, 90.8)


bx360_r4: Adapter = Calibrator(0.997, 0.45, -32.2, 82.7)


@calibrate(MODELS, "harbor/hx922-r4")

def hx922_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0117), 0.1), -22.4, 80.3)


def tx860_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, -0.48), lambda r: bounded(r, -53.3, 108.4))


ax847_r4: Adapter = partial(scale_shift_clamp, 1.0036, 0.17, -41.8, 94.1)


def ax197_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0006), -0.53), -57.3, 119.5)


ax221_r2: Adapter = Calibrator(1.0045, -0.19, -27.1, 81.4)


@calibrate(MODELS, "harbor/bx307-r3")

def bx307_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.015), 0.21), -55.7, 103.0)


def bx490_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.4), lambda r: bounded(r, -36.5, 82.5))


hx729_r2: Adapter = linear(1.0081, 0.36, -25.3, 85.8)


def bx799_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0072), -0.03), -49.0, 100.1)


hx149_r2: Adapter = Calibrator(1.0142, -0.3, -44.2, 107.9)


@calibrate(MODELS, "harbor/bx654-r2")

def bx654_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0018), 0.4), -48.3, 103.7)


def wx849_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, -0.39), lambda r: bounded(r, -22.2, 107.7))


wx301_r1: Adapter = partial(scale_shift_clamp, 1.0147, -0.05, -30.3, 103.9)


def hx454_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9961), 0.14), -50.8, 106.4)


wx586_r3: Adapter = Calibrator(0.9995, 0.21, -53.5, 96.4)


@calibrate(MODELS, "harbor/wx585-r3")

def wx585_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0065), 0.05), -39.0, 86.5)


def bx703_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, -0.4), lambda r: bounded(r, -24.5, 90.0))


ax767_r3: Adapter = linear(0.9896, -0.1, -20.5, 96.7)


def bx301_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9867), -0.43), -54.0, 94.7)


px427_r3: Adapter = Calibrator(0.9949, 0.29, -34.0, 89.4)


@calibrate(MODELS, "harbor/wx482-r2")

def wx482_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.002), -0.6), -51.6, 115.8)


def ax779_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.48), lambda r: bounded(r, -22.4, 109.2))


hx774_r2: Adapter = partial(scale_shift_clamp, 0.9928, -0.55, -59.5, 115.2)


def ax682_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9951), -0.57), -37.3, 118.0)


tx149_r4: Adapter = Calibrator(1.01, 0.14, -46.1, 83.3)


@calibrate(MODELS, "harbor/tx873-r3")

def tx873_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.004), 0.41), -56.5, 101.1)


def hx680_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, -0.48), lambda r: bounded(r, -36.8, 99.9))


tx881_r2: Adapter = linear(1.0038, 0.1, -44.7, 114.0)


def hx672_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9883), -0.11), -36.2, 88.8)


px66_r4: Adapter = Calibrator(0.9882, 0.06, -26.1, 108.7)


@calibrate(MODELS, "harbor/hx684-r1")

def hx684_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9957), -0.45), -56.7, 84.0)


def bx991_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.01), lambda r: bounded(r, -59.0, 91.0))


ax449_r1: Adapter = partial(scale_shift_clamp, 1.0071, -0.23, -43.9, 107.2)


def px941_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0012), 0.48), -42.7, 84.7)


bx344_r4: Adapter = Calibrator(1.0024, 0.36, -53.1, 94.3)


@calibrate(MODELS, "harbor/bx94-r2")

def bx94_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0045), 0.22), -51.1, 110.6)


def tx422_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, -0.07), lambda r: bounded(r, -53.4, 100.7))


ax880_r4: Adapter = linear(1.0078, -0.48, -51.7, 98.6)


def ax569_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9916), -0.39), -46.1, 89.9)


hx209_r4: Adapter = Calibrator(0.9882, -0.34, -43.4, 86.6)


@calibrate(MODELS, "harbor/px919-r3")

def px919_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0025), -0.08), -43.4, 99.7)


def tx872_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, -0.15), lambda r: bounded(r, -43.5, 102.4))


wx735_r4: Adapter = partial(scale_shift_clamp, 1.0109, 0.55, -24.3, 82.8)


def wx924_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0141), 0.09), -29.3, 85.4)


bx666_r4: Adapter = Calibrator(1.0109, -0.03, -31.2, 118.6)


@calibrate(MODELS, "harbor/tx200-r2")

def tx200_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.007), 0.36), -31.3, 112.0)


def wx600_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, -0.06), lambda r: bounded(r, -24.7, 86.1))


ax804_r2: Adapter = linear(1.0018, 0.46, -31.5, 97.6)


def ax58_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9851), -0.1), -55.5, 116.6)


wx263_r4: Adapter = Calibrator(0.9965, 0.2, -48.2, 85.9)


@calibrate(MODELS, "harbor/wx405-r1")

def wx405_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9939), 0.43), -42.8, 88.9)


def px331_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9915), lambda r: shifted(r, 0.36), lambda r: bounded(r, -47.7, 91.3))


px380_r1: Adapter = partial(scale_shift_clamp, 1.0094, -0.05, -39.7, 114.5)


def ax369_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9889), 0.1), -51.5, 92.8)


hx643_r2: Adapter = Calibrator(1.0023, 0.32, -57.0, 109.0)


@calibrate(MODELS, "harbor/hx663-r4")

def hx663_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9891), 0.07), -49.5, 109.0)


def ax278_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, 0.52), lambda r: bounded(r, -30.6, 93.3))


px447_r2: Adapter = linear(1.0012, -0.35, -33.0, 98.2)


def ax403_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0041), 0.46), -45.4, 117.0)


bx943_r3: Adapter = Calibrator(0.997, -0.28, -24.6, 115.5)


@calibrate(MODELS, "harbor/px813-r2")

def px813_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9918), 0.2), -52.7, 84.6)


def bx903_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, -0.52), lambda r: bounded(r, -33.2, 100.4))


ax962_r2: Adapter = partial(scale_shift_clamp, 0.9968, -0.56, -45.5, 109.0)


def wx479_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0018), 0.23), -50.9, 87.8)


hx73_r3: Adapter = Calibrator(1.0029, 0.55, -39.1, 101.6)


@calibrate(MODELS, "harbor/px872-r1")

def px872_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9869), -0.53), -23.6, 87.0)


def tx112_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, -0.38), lambda r: bounded(r, -28.7, 111.8))


tx92_r1: Adapter = linear(0.9981, 0.2, -36.9, 84.7)


def tx296_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9913), 0.35), -38.7, 114.6)


wx292_r1: Adapter = Calibrator(1.0048, -0.38, -45.5, 84.6)


@calibrate(MODELS, "harbor/ax551-r2")

def ax551_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9924), -0.41), -29.2, 91.4)


def px319_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.48), lambda r: bounded(r, -25.0, 119.5))


px124_r1: Adapter = partial(scale_shift_clamp, 1.0021, -0.23, -24.5, 96.4)


def px386_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9981), -0.43), -21.9, 84.0)


ax8_r2: Adapter = Calibrator(0.9927, -0.37, -22.8, 86.6)


@calibrate(MODELS, "harbor/ax499-r3")

def ax499_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9943), -0.42), -55.3, 119.6)


def bx135_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, 0.19), lambda r: bounded(r, -30.2, 105.8))


hx177_r1: Adapter = linear(0.9885, -0.34, -21.4, 84.6)


def ax291_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9958), -0.29), -26.1, 97.4)


tx107_r3: Adapter = Calibrator(0.9968, 0.3, -24.0, 83.3)


@calibrate(MODELS, "harbor/wx60-r2")

def wx60_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0129), -0.3), -25.7, 90.8)


def bx380_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, 0.11), lambda r: bounded(r, -21.2, 117.7))


wx910_r3: Adapter = partial(scale_shift_clamp, 0.9956, 0.44, -52.8, 107.1)


def ax515_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9988), 0.26), -34.6, 107.7)


wx363_r1: Adapter = Calibrator(1.0119, 0.36, -44.4, 105.2)


@calibrate(MODELS, "harbor/bx462-r1")

def bx462_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9989), 0.46), -47.2, 91.7)


def ax717_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, 0.11), lambda r: bounded(r, -40.4, 103.2))


hx707_r3: Adapter = linear(1.0134, -0.05, -53.4, 112.5)


def hx837_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0029), 0.59), -23.4, 83.3)


hx604_r2: Adapter = Calibrator(1.0031, -0.49, -38.2, 106.8)


@calibrate(MODELS, "harbor/hx590-r3")

def hx590_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0097), -0.36), -38.9, 90.5)


def ax335_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, -0.27), lambda r: bounded(r, -29.6, 91.7))


tx890_r2: Adapter = partial(scale_shift_clamp, 1.005, -0.36, -24.9, 88.6)


def px565_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0068), 0.0), -54.9, 102.2)


bx850_r2: Adapter = Calibrator(0.9961, -0.51, -53.2, 97.5)


@calibrate(MODELS, "harbor/hx512-r2")

def hx512_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9949), 0.47), -54.2, 82.5)


def tx315_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, 0.43), lambda r: bounded(r, -42.2, 81.5))


tx455_r3: Adapter = linear(1.0002, 0.23, -33.2, 81.4)


def hx616_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0009), 0.28), -45.8, 89.7)


ax186_r4: Adapter = Calibrator(1.0054, 0.54, -59.8, 109.4)


@calibrate(MODELS, "harbor/tx379-r2")

def tx379_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.006), -0.3), -27.2, 118.5)


def hx589_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, -0.43), lambda r: bounded(r, -35.1, 85.6))


px502_r4: Adapter = partial(scale_shift_clamp, 1.0007, 0.41, -20.2, 94.7)


def bx992_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0053), 0.22), -53.7, 118.3)


px605_r1: Adapter = Calibrator(0.9989, 0.59, -25.0, 83.2)


@calibrate(MODELS, "harbor/hx317-r4")

def hx317_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0011), -0.54), -55.3, 109.8)


def bx844_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, -0.3), lambda r: bounded(r, -50.9, 81.8))


tx293_r4: Adapter = linear(0.9864, -0.24, -28.7, 117.0)


def bx713_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9868), 0.23), -23.5, 112.2)


hx829_r1: Adapter = Calibrator(1.007, -0.24, -47.0, 115.0)


@calibrate(MODELS, "harbor/px899-r3")

def px899_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9998), -0.25), -58.9, 90.5)


def hx614_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, 0.54), lambda r: bounded(r, -35.9, 97.5))


ax323_r3: Adapter = partial(scale_shift_clamp, 1.0107, 0.53, -45.4, 82.6)


def hx359_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9927), 0.29), -37.6, 81.2)


tx777_r4: Adapter = Calibrator(1.0069, -0.33, -33.9, 89.9)


@calibrate(MODELS, "harbor/wx399-r4")

def wx399_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0067), 0.17), -57.9, 115.9)


def wx471_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, 0.52), lambda r: bounded(r, -34.0, 100.7))


hx499_r4: Adapter = linear(0.9916, -0.42, -46.9, 116.8)


def wx734_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9982), -0.47), -43.9, 109.8)


ax17_r2: Adapter = Calibrator(1.0068, 0.21, -49.7, 110.2)


@calibrate(MODELS, "harbor/bx586-r2")

def bx586_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0114), -0.38), -50.4, 89.6)


def tx225_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, 0.1), lambda r: bounded(r, -33.0, 85.2))


tx478_r3: Adapter = partial(scale_shift_clamp, 0.9932, -0.49, -29.4, 110.0)


def px563_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9865), 0.35), -25.1, 84.2)


px27_r1: Adapter = Calibrator(0.99, -0.45, -50.5, 117.7)


@calibrate(MODELS, "harbor/wx198-r1")

def wx198_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9981), -0.48), -55.3, 101.7)


def tx313_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, -0.55), lambda r: bounded(r, -33.3, 102.2))


px877_r1: Adapter = linear(1.0075, 0.44, -28.5, 115.2)


def bx634_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0149), 0.5), -37.5, 81.1)


px960_r2: Adapter = Calibrator(1.0146, 0.14, -32.5, 111.3)


@calibrate(MODELS, "harbor/wx15-r2")

def wx15_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0088), 0.5), -53.4, 100.3)


def px809_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, 0.03), lambda r: bounded(r, -27.3, 110.7))


ax843_r2: Adapter = partial(scale_shift_clamp, 0.9873, 0.3, -28.7, 101.1)


def px349_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0034), 0.53), -21.6, 105.3)


wx385_r4: Adapter = Calibrator(0.9901, 0.33, -51.4, 118.5)


@calibrate(MODELS, "harbor/ax86-r3")

def ax86_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0133), 0.37), -45.8, 119.0)


def bx25_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.04), lambda r: bounded(r, -42.0, 101.8))


ax582_r1: Adapter = linear(1.0078, -0.32, -27.5, 94.2)


def hx601_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0103), 0.28), -33.6, 118.7)


wx438_r4: Adapter = Calibrator(1.0084, -0.41, -25.8, 89.3)


@calibrate(MODELS, "harbor/px964-r3")

def px964_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.014), 0.55), -32.2, 89.7)


def px27_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, 0.55), lambda r: bounded(r, -47.5, 109.3))


ax904_r1: Adapter = partial(scale_shift_clamp, 1.0031, 0.38, -27.1, 116.1)


def hx211_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9959), -0.16), -35.1, 96.8)


tx534_r2: Adapter = Calibrator(1.0068, -0.15, -24.4, 94.0)


@calibrate(MODELS, "harbor/hx575-r3")

def hx575_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9861), -0.45), -32.4, 108.8)


def px687_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, 0.29), lambda r: bounded(r, -42.8, 111.7))


px617_r3: Adapter = linear(1.0104, -0.03, -56.9, 86.5)


def ax545_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9891), 0.1), -42.6, 83.2)


px495_r4: Adapter = Calibrator(0.9964, 0.2, -41.2, 98.8)


@calibrate(MODELS, "harbor/wx322-r4")

def wx322_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0015), 0.36), -38.2, 106.8)


def px339_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, -0.51), lambda r: bounded(r, -42.7, 93.7))


ax233_r1: Adapter = partial(scale_shift_clamp, 0.9946, -0.28, -22.2, 85.6)


def hx600_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9867), -0.47), -33.7, 94.1)


bx100_r3: Adapter = Calibrator(1.0127, 0.25, -23.5, 106.3)


@calibrate(MODELS, "harbor/wx545-r1")

def wx545_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.001), -0.55), -44.8, 108.2)


def tx458_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, 0.51), lambda r: bounded(r, -54.7, 90.9))


ax735_r4: Adapter = linear(0.9855, 0.39, -41.9, 100.6)


def tx251_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9878), -0.33), -57.3, 80.2)


px389_r4: Adapter = Calibrator(1.0052, -0.57, -32.5, 85.0)


@calibrate(MODELS, "harbor/tx701-r4")

def tx701_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9947), -0.32), -34.7, 91.4)


def ax837_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9893), lambda r: shifted(r, -0.3), lambda r: bounded(r, -38.1, 110.1))


px282_r2: Adapter = partial(scale_shift_clamp, 1.0015, -0.52, -37.7, 87.1)


def px589_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0118), -0.39), -43.7, 113.7)


wx558_r2: Adapter = Calibrator(0.9852, 0.32, -58.4, 113.4)


@calibrate(MODELS, "harbor/tx243-r1")

def tx243_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0066), -0.07), -20.0, 81.8)


def ax714_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, 0.02), lambda r: bounded(r, -45.5, 98.6))


px225_r1: Adapter = linear(1.0085, -0.33, -56.8, 98.8)


def tx639_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9941), -0.4), -51.3, 91.6)


wx121_r2: Adapter = Calibrator(1.0118, 0.51, -32.0, 100.8)


@calibrate(MODELS, "harbor/bx5-r1")

def bx5_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9866), 0.43), -43.1, 82.9)


def px6_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, -0.34), lambda r: bounded(r, -21.7, 97.0))


hx617_r4: Adapter = partial(scale_shift_clamp, 0.9933, 0.21, -37.7, 84.8)


def px432_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.006), -0.18), -43.1, 103.8)


px712_r4: Adapter = Calibrator(1.0015, -0.54, -43.8, 97.3)


@calibrate(MODELS, "harbor/tx846-r3")

def tx846_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0067), -0.28), -57.2, 119.8)


def tx464_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, 0.33), lambda r: bounded(r, -44.2, 80.0))


bx269_r1: Adapter = linear(0.9851, 0.18, -41.2, 100.0)


def wx658_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9986), -0.38), -31.9, 103.5)


ax211_r2: Adapter = Calibrator(1.0132, -0.34, -45.9, 96.9)


@calibrate(MODELS, "harbor/ax930-r2")

def ax930_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9873), 0.06), -25.9, 80.2)


def px261_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, 0.1), lambda r: bounded(r, -44.9, 107.9))


hx728_r2: Adapter = partial(scale_shift_clamp, 1.0049, -0.38, -43.6, 80.6)


def ax402_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9982), -0.19), -25.6, 101.0)


px310_r2: Adapter = Calibrator(1.0099, 0.13, -33.3, 100.5)


@calibrate(MODELS, "harbor/hx636-r2")

def hx636_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.988), 0.16), -47.4, 83.6)


def hx197_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, 0.1), lambda r: bounded(r, -39.7, 88.7))


px979_r4: Adapter = linear(1.0017, 0.21, -28.1, 101.9)


def bx839_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9976), -0.13), -56.0, 118.0)


px638_r4: Adapter = Calibrator(0.9889, -0.39, -26.5, 96.0)


@calibrate(MODELS, "harbor/wx455-r1")

def wx455_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0109), -0.46), -20.5, 103.7)


def px948_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, 0.36), lambda r: bounded(r, -39.2, 93.9))


bx411_r3: Adapter = partial(scale_shift_clamp, 0.9932, 0.57, -36.5, 81.1)


def hx206_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0004), -0.17), -24.2, 115.3)


tx415_r3: Adapter = Calibrator(0.9896, 0.55, -57.7, 82.6)


@calibrate(MODELS, "harbor/bx673-r4")

def bx673_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0001), 0.45), -51.4, 91.1)


def hx774_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, -0.04), lambda r: bounded(r, -40.0, 87.2))


tx227_r1: Adapter = linear(0.988, 0.33, -57.0, 90.9)


def hx617_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0027), 0.07), -29.0, 86.4)


px149_r1: Adapter = Calibrator(1.0098, -0.51, -45.5, 96.0)


@calibrate(MODELS, "harbor/wx838-r3")

def wx838_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9958), -0.29), -59.2, 116.2)


def wx353_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.34), lambda r: bounded(r, -46.5, 112.8))


bx209_r4: Adapter = partial(scale_shift_clamp, 1.004, -0.03, -52.8, 105.1)


def wx21_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9906), 0.35), -38.1, 114.6)


px519_r1: Adapter = Calibrator(0.989, 0.02, -31.5, 88.8)


@calibrate(MODELS, "harbor/px489-r2")

def px489_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0149), 0.56), -39.0, 111.3)


def px435_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, -0.5), lambda r: bounded(r, -35.5, 97.0))


px395_r2: Adapter = linear(1.0051, 0.44, -51.8, 119.3)


def tx492_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9883), -0.59), -59.5, 110.1)


px86_r1: Adapter = Calibrator(1.0131, 0.25, -26.7, 101.7)


@calibrate(MODELS, "harbor/hx516-r2")

def hx516_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0115), -0.27), -27.4, 116.6)


def bx878_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, 0.03), lambda r: bounded(r, -58.5, 106.6))


bx315_r4: Adapter = partial(scale_shift_clamp, 1.0096, 0.37, -38.3, 113.6)


def hx510_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9978), -0.07), -36.9, 81.3)


wx268_r3: Adapter = Calibrator(0.9914, -0.14, -20.3, 92.3)


@calibrate(MODELS, "harbor/tx643-r2")

def tx643_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0114), 0.4), -35.0, 94.3)


def wx830_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, -0.01), lambda r: bounded(r, -22.5, 115.2))


hx684_r3: Adapter = linear(0.9881, 0.12, -57.5, 109.3)


def bx553_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9919), 0.18), -52.8, 99.9)


hx628_r4: Adapter = Calibrator(1.0083, 0.19, -54.2, 93.9)


@calibrate(MODELS, "harbor/bx219-r1")

def bx219_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0117), 0.6), -21.1, 100.4)


def wx812_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, -0.34), lambda r: bounded(r, -29.2, 100.2))


tx735_r1: Adapter = partial(scale_shift_clamp, 0.9854, 0.4, -57.5, 93.2)


def ax506_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0124), 0.31), -38.5, 111.9)


px982_r3: Adapter = Calibrator(0.9935, 0.3, -31.0, 92.7)


@calibrate(MODELS, "harbor/px67-r3")

def px67_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9995), -0.31), -35.6, 101.1)


def bx631_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, -0.05), lambda r: bounded(r, -55.8, 96.6))


wx473_r1: Adapter = linear(0.9985, 0.01, -50.6, 108.0)


def tx520_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9938), -0.25), -27.7, 85.8)


wx532_r4: Adapter = Calibrator(1.0, 0.59, -59.0, 108.7)


@calibrate(MODELS, "harbor/bx589-r1")

def bx589_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0055), -0.41), -51.1, 94.4)


def px153_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, 0.29), lambda r: bounded(r, -56.0, 111.8))


tx892_r2: Adapter = partial(scale_shift_clamp, 1.0072, 0.41, -41.5, 87.2)


def wx190_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9853), -0.52), -47.4, 105.8)


tx745_r2: Adapter = Calibrator(1.0032, -0.25, -47.4, 107.0)


@calibrate(MODELS, "harbor/wx804-r2")

def wx804_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0136), 0.33), -29.7, 89.1)


def wx710_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, 0.07), lambda r: bounded(r, -46.0, 80.8))


tx974_r3: Adapter = linear(0.9979, 0.57, -52.9, 82.0)


def bx851_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9997), -0.48), -38.3, 107.8)


ax74_r4: Adapter = Calibrator(1.0053, -0.43, -24.6, 99.7)


@calibrate(MODELS, "harbor/bx965-r3")

def bx965_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0019), -0.45), -28.6, 91.2)


def wx308_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9915), lambda r: shifted(r, 0.24), lambda r: bounded(r, -24.8, 86.8))


wx530_r2: Adapter = partial(scale_shift_clamp, 1.0088, -0.08, -33.0, 107.3)


def tx896_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0079), 0.21), -56.3, 83.9)


tx844_r1: Adapter = Calibrator(0.9937, -0.11, -35.8, 98.2)


@calibrate(MODELS, "harbor/hx435-r4")

def hx435_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.005), 0.19), -20.3, 111.8)


def ax988_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, -0.14), lambda r: bounded(r, -20.2, 114.0))


wx654_r4: Adapter = linear(0.9865, 0.21, -41.9, 98.7)


def bx804_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0145), -0.38), -41.4, 86.3)


ax538_r2: Adapter = Calibrator(1.0073, -0.09, -57.2, 117.2)


@calibrate(MODELS, "harbor/wx416-r2")

def wx416_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0068), -0.5), -32.1, 91.0)


def wx775_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0036), lambda r: shifted(r, 0.53), lambda r: bounded(r, -30.7, 102.9))


tx949_r2: Adapter = partial(scale_shift_clamp, 0.997, 0.04, -32.4, 119.3)


def hx202_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0057), -0.25), -57.9, 103.0)


bx694_r3: Adapter = Calibrator(1.0042, -0.16, -24.2, 109.7)


@calibrate(MODELS, "harbor/tx150-r2")

def tx150_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9936), -0.03), -28.1, 109.2)


def bx534_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, -0.03), lambda r: bounded(r, -32.8, 84.2))


bx123_r2: Adapter = linear(0.9892, -0.37, -47.7, 119.8)


def bx537_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9879), -0.47), -53.0, 112.3)


px567_r2: Adapter = Calibrator(0.9864, -0.14, -21.6, 98.0)


@calibrate(MODELS, "harbor/bx679-r4")

def bx679_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9945), 0.58), -57.0, 87.5)


def ax711_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, 0.47), lambda r: bounded(r, -58.1, 118.7))


ax767_r4: Adapter = partial(scale_shift_clamp, 1.0002, -0.41, -51.1, 116.9)


def wx444_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0084), 0.03), -30.4, 91.8)


wx80_r1: Adapter = Calibrator(0.9916, -0.03, -45.6, 90.9)


@calibrate(MODELS, "harbor/tx389-r2")

def tx389_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.998), -0.57), -48.5, 86.6)


def ax218_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, -0.53), lambda r: bounded(r, -40.5, 81.0))


wx738_r4: Adapter = linear(0.9986, -0.13, -35.7, 106.7)


def hx309_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9981), -0.18), -58.0, 113.9)


px11_r4: Adapter = Calibrator(1.0137, -0.09, -44.8, 84.0)


@calibrate(MODELS, "harbor/bx752-r2")

def bx752_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9887), -0.38), -59.2, 81.0)


def tx456_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, -0.32), lambda r: bounded(r, -20.0, 101.9))


ax997_r4: Adapter = partial(scale_shift_clamp, 0.9871, -0.28, -54.6, 119.2)


def tx955_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9962), -0.16), -30.3, 103.4)


wx639_r1: Adapter = Calibrator(0.9943, 0.38, -54.7, 95.9)


@calibrate(MODELS, "harbor/ax241-r1")

def ax241_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9989), 0.47), -27.2, 97.4)


def px864_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, -0.06), lambda r: bounded(r, -41.1, 111.8))


hx873_r4: Adapter = linear(0.9852, -0.25, -37.7, 109.3)


def ax33_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.007), -0.3), -36.8, 86.7)


tx74_r2: Adapter = Calibrator(0.9875, -0.1, -27.3, 106.0)


@calibrate(MODELS, "harbor/hx771-r1")

def hx771_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0136), -0.25), -28.4, 115.6)


def bx63_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9963), lambda r: shifted(r, 0.11), lambda r: bounded(r, -28.9, 89.7))


hx456_r3: Adapter = partial(scale_shift_clamp, 0.997, 0.15, -59.0, 105.5)


def tx9_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9941), -0.11), -41.8, 88.8)


hx64_r4: Adapter = Calibrator(1.0096, 0.22, -30.9, 101.0)


@calibrate(MODELS, "harbor/bx157-r4")

def bx157_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9889), -0.55), -25.4, 108.6)


def hx753_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, -0.34), lambda r: bounded(r, -20.6, 88.8))


ax749_r1: Adapter = linear(1.0015, 0.12, -59.1, 100.1)


def hx319_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0017), -0.04), -59.8, 102.7)


wx887_r1: Adapter = Calibrator(0.9906, -0.38, -35.2, 82.5)


@calibrate(MODELS, "harbor/wx846-r1")

def wx846_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0078), 0.12), -58.8, 87.6)


def wx837_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, 0.38), lambda r: bounded(r, -28.9, 94.8))


bx581_r1: Adapter = partial(scale_shift_clamp, 1.0072, -0.42, -44.8, 109.8)


def wx903_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9929), 0.56), -29.7, 96.0)


hx198_r4: Adapter = Calibrator(0.9971, 0.02, -54.2, 90.4)


@calibrate(MODELS, "harbor/wx61-r1")

def wx61_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0095), -0.46), -58.3, 103.5)


def wx935_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, 0.19), lambda r: bounded(r, -55.6, 94.6))


wx933_r2: Adapter = linear(0.9925, -0.59, -54.4, 97.5)


def ax933_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9952), -0.16), -20.7, 98.0)


wx559_r1: Adapter = Calibrator(1.0103, -0.42, -58.8, 104.1)


@calibrate(MODELS, "harbor/bx534-r1")

def bx534_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9868), -0.24), -52.1, 103.0)


def wx815_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, 0.11), lambda r: bounded(r, -24.1, 105.3))


bx141_r1: Adapter = partial(scale_shift_clamp, 1.0149, -0.52, -49.8, 100.1)


def ax346_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9858), -0.2), -21.1, 112.1)


px581_r3: Adapter = Calibrator(1.0032, 0.28, -39.1, 99.1)


@calibrate(MODELS, "harbor/tx579-r4")

def tx579_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0122), 0.24), -46.5, 88.6)


def tx82_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, -0.15), lambda r: bounded(r, -51.4, 96.9))


px886_r3: Adapter = linear(0.9963, 0.28, -33.6, 101.7)


def tx807_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9929), 0.54), -34.8, 86.8)


wx889_r1: Adapter = Calibrator(1.0096, 0.53, -55.9, 102.3)


@calibrate(MODELS, "harbor/ax141-r2")

def ax141_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9877), -0.51), -28.8, 83.2)


def tx378_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, -0.24), lambda r: bounded(r, -24.7, 115.1))


tx717_r2: Adapter = partial(scale_shift_clamp, 0.9942, -0.31, -43.2, 119.6)


def px173_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0074), -0.34), -27.6, 83.0)


hx768_r2: Adapter = Calibrator(1.0147, -0.18, -45.2, 81.3)


@calibrate(MODELS, "harbor/ax222-r2")

def ax222_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.999), -0.25), -43.7, 88.6)


def bx850_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, -0.16), lambda r: bounded(r, -31.1, 94.5))


bx857_r1: Adapter = linear(0.9965, 0.06, -49.8, 114.9)


def bx793_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9886), 0.19), -27.6, 111.5)


hx936_r1: Adapter = Calibrator(1.0014, -0.19, -43.7, 99.3)


@calibrate(MODELS, "harbor/wx624-r1")

def wx624_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.013), -0.32), -26.7, 107.0)


def ax274_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, 0.46), lambda r: bounded(r, -21.2, 119.7))


hx385_r2: Adapter = partial(scale_shift_clamp, 1.0027, 0.2, -44.4, 81.7)


def px669_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9887), 0.44), -43.5, 108.5)


ax605_r2: Adapter = Calibrator(0.9861, -0.38, -21.9, 87.2)


@calibrate(MODELS, "harbor/wx860-r4")

def wx860_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0123), 0.3), -54.8, 116.3)


def hx926_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, -0.1), lambda r: bounded(r, -49.1, 104.7))


px722_r4: Adapter = linear(0.9914, 0.13, -51.3, 115.7)


def ax112_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9858), -0.55), -36.0, 98.1)


bx913_r2: Adapter = Calibrator(1.0048, 0.26, -27.0, 94.4)


@calibrate(MODELS, "harbor/bx734-r3")

def bx734_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0002), -0.03), -42.3, 119.6)


def bx12_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, -0.45), lambda r: bounded(r, -37.7, 107.9))


tx830_r4: Adapter = partial(scale_shift_clamp, 0.9855, 0.26, -55.7, 107.7)


def px299_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0053), -0.36), -56.3, 118.6)


px212_r1: Adapter = Calibrator(1.0099, 0.45, -42.5, 119.0)


@calibrate(MODELS, "harbor/tx63-r1")

def tx63_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9949), -0.09), -55.5, 88.0)


def bx927_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, -0.2), lambda r: bounded(r, -57.7, 105.8))


hx943_r3: Adapter = linear(1.0054, 0.34, -53.8, 87.7)


def hx570_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0068), -0.28), -44.4, 100.4)


wx189_r4: Adapter = Calibrator(1.0031, 0.43, -30.2, 114.0)


@calibrate(MODELS, "harbor/px320-r3")

def px320_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9995), -0.21), -29.6, 87.1)


def hx603_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, 0.56), lambda r: bounded(r, -42.4, 88.7))


ax727_r1: Adapter = partial(scale_shift_clamp, 0.992, -0.48, -41.6, 110.7)


def ax526_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0067), -0.13), -59.7, 96.7)


hx321_r1: Adapter = Calibrator(1.012, 0.05, -30.6, 81.9)


@calibrate(MODELS, "harbor/bx767-r3")

def bx767_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0021), 0.15), -35.5, 88.6)


def tx690_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, 0.48), lambda r: bounded(r, -38.2, 83.6))


ax461_r4: Adapter = linear(0.9882, -0.05, -34.2, 113.1)


def bx223_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9889), 0.05), -55.4, 86.4)


wx318_r4: Adapter = Calibrator(0.9924, 0.0, -42.3, 99.9)


@calibrate(MODELS, "harbor/wx746-r2")

def wx746_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0057), -0.52), -39.1, 99.2)


def bx457_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, 0.06), lambda r: bounded(r, -53.1, 95.7))


px850_r3: Adapter = partial(scale_shift_clamp, 1.0111, 0.41, -58.0, 97.1)


def wx582_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9877), -0.49), -29.5, 96.0)


hx716_r3: Adapter = Calibrator(0.9974, -0.16, -37.2, 85.1)


@calibrate(MODELS, "harbor/tx665-r2")

def tx665_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9939), -0.15), -21.6, 91.9)


def tx144_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, 0.05), lambda r: bounded(r, -29.4, 116.4))


bx703_r3: Adapter = linear(1.0095, -0.29, -42.5, 84.8)


def wx289_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0027), -0.16), -47.7, 87.2)


px784_r4: Adapter = Calibrator(1.0038, 0.04, -21.1, 92.0)


@calibrate(MODELS, "harbor/hx145-r3")

def hx145_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0014), -0.55), -29.9, 93.5)


def ax553_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, 0.52), lambda r: bounded(r, -52.5, 88.9))


px738_r2: Adapter = partial(scale_shift_clamp, 0.9889, 0.16, -43.6, 89.3)


def px674_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0092), -0.04), -33.8, 117.3)


tx242_r2: Adapter = Calibrator(0.9896, 0.49, -31.4, 99.5)


@calibrate(MODELS, "harbor/bx741-r1")

def bx741_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9852), 0.06), -42.2, 94.1)


def ax7_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, -0.26), lambda r: bounded(r, -33.1, 111.6))


px380_r4: Adapter = linear(1.0141, 0.34, -20.3, 115.9)


def tx234_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0111), 0.55), -36.6, 86.4)


ax436_r4: Adapter = Calibrator(1.0075, 0.54, -54.2, 82.0)


@calibrate(MODELS, "harbor/tx463-r3")

def tx463_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9954), -0.11), -30.8, 88.7)


def hx659_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, 0.11), lambda r: bounded(r, -34.9, 95.5))


px364_r3: Adapter = partial(scale_shift_clamp, 1.0126, 0.51, -38.1, 96.8)


def bx144_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0097), 0.18), -59.2, 116.6)


ax703_r3: Adapter = Calibrator(1.0128, -0.56, -32.0, 94.8)


@calibrate(MODELS, "harbor/ax381-r1")

def ax381_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9952), -0.47), -57.1, 83.3)


def ax561_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, -0.08), lambda r: bounded(r, -59.4, 119.9))


ax271_r4: Adapter = linear(0.9954, 0.27, -23.4, 87.3)


def hx464_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9885), 0.31), -54.8, 80.0)


bx38_r2: Adapter = Calibrator(1.0017, 0.13, -34.5, 91.7)


@calibrate(MODELS, "harbor/hx300-r4")

def hx300_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9892), -0.38), -27.8, 91.0)


def px174_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, 0.37), lambda r: bounded(r, -39.4, 88.4))


hx169_r2: Adapter = partial(scale_shift_clamp, 0.9947, 0.12, -28.9, 100.0)


def hx355_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0137), 0.35), -26.8, 82.5)


px852_r4: Adapter = Calibrator(0.9976, 0.14, -29.6, 90.8)


@calibrate(MODELS, "harbor/px620-r1")

def px620_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9957), 0.54), -34.0, 114.7)


def tx618_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, 0.27), lambda r: bounded(r, -54.1, 106.0))


bx760_r2: Adapter = linear(0.9911, 0.38, -35.5, 94.4)


def bx759_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.988), -0.28), -25.8, 103.8)


wx46_r3: Adapter = Calibrator(0.9949, -0.58, -41.4, 116.1)


@calibrate(MODELS, "harbor/tx422-r3")

def tx422_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0147), 0.45), -42.1, 111.1)


def px590_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.02), lambda r: bounded(r, -51.2, 101.5))


ax922_r3: Adapter = partial(scale_shift_clamp, 1.0126, -0.3, -36.2, 81.6)


def bx279_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0136), 0.54), -25.8, 104.9)


hx553_r2: Adapter = Calibrator(0.9869, -0.38, -56.4, 114.3)


@calibrate(MODELS, "harbor/px988-r1")

def px988_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0129), -0.21), -49.4, 114.8)


def px947_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, -0.37), lambda r: bounded(r, -26.6, 99.4))


hx183_r2: Adapter = linear(1.0077, -0.45, -39.0, 104.8)


def hx834_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9913), 0.01), -41.8, 100.5)


tx32_r3: Adapter = Calibrator(1.0081, 0.31, -57.9, 110.2)


@calibrate(MODELS, "harbor/wx106-r1")

def wx106_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0086), 0.32), -51.6, 104.3)


def hx489_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.02), lambda r: bounded(r, -24.6, 94.9))


tx908_r1: Adapter = partial(scale_shift_clamp, 0.9949, 0.5, -25.8, 92.3)


def tx359_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0111), -0.05), -21.0, 89.4)


tx713_r4: Adapter = Calibrator(1.0117, 0.59, -24.0, 115.9)


@calibrate(MODELS, "harbor/wx149-r3")

def wx149_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9872), -0.3), -49.1, 102.4)


def wx148_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0113), lambda r: shifted(r, 0.3), lambda r: bounded(r, -38.1, 112.7))


tx387_r3: Adapter = linear(1.0063, -0.11, -32.1, 109.0)


def px531_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0143), 0.16), -59.5, 83.6)


tx594_r4: Adapter = Calibrator(1.0082, 0.11, -54.0, 85.8)


@calibrate(MODELS, "harbor/bx565-r3")

def bx565_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0131), 0.49), -46.1, 94.3)


def ax530_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, 0.04), lambda r: bounded(r, -53.2, 91.6))


hx511_r3: Adapter = partial(scale_shift_clamp, 0.9857, -0.56, -39.8, 100.7)


def hx494_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.999), -0.26), -51.9, 83.2)


px824_r1: Adapter = Calibrator(0.9871, -0.31, -32.2, 92.1)


@calibrate(MODELS, "harbor/bx62-r2")

def bx62_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0144), 0.48), -49.2, 82.8)


def px459_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, -0.08), lambda r: bounded(r, -37.5, 116.9))


tx814_r4: Adapter = linear(0.9873, 0.44, -34.5, 107.6)


def ax376_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9988), -0.35), -28.3, 113.1)


wx684_r3: Adapter = Calibrator(1.0084, 0.42, -38.1, 87.8)


@calibrate(MODELS, "harbor/px795-r2")

def px795_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0122), -0.51), -37.8, 107.1)


def wx728_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, -0.31), lambda r: bounded(r, -35.7, 111.6))


ax531_r1: Adapter = partial(scale_shift_clamp, 1.0132, -0.3, -43.0, 117.5)


def tx833_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0079), 0.32), -44.9, 97.4)


wx15_r3: Adapter = Calibrator(0.9979, -0.1, -40.2, 83.3)


@calibrate(MODELS, "harbor/tx625-r2")

def tx625_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0063), -0.21), -24.8, 103.0)


def tx35_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, 0.22), lambda r: bounded(r, -46.6, 96.8))


px456_r4: Adapter = linear(1.0025, -0.16, -54.8, 90.8)


def bx564_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9899), -0.24), -24.9, 93.8)


wx613_r3: Adapter = Calibrator(0.986, -0.35, -32.2, 110.6)


@calibrate(MODELS, "harbor/hx281-r4")

def hx281_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0055), 0.41), -31.8, 81.8)


def wx488_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, 0.48), lambda r: bounded(r, -47.9, 100.9))


hx308_r4: Adapter = partial(scale_shift_clamp, 1.0137, -0.49, -22.7, 88.5)


def tx38_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0108), -0.3), -46.5, 96.1)


bx359_r4: Adapter = Calibrator(1.0129, -0.36, -36.6, 111.2)


@calibrate(MODELS, "harbor/tx482-r1")

def tx482_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.995), 0.53), -20.2, 100.0)


def hx749_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, 0.48), lambda r: bounded(r, -27.5, 105.6))


ax557_r4: Adapter = linear(0.9897, 0.31, -47.2, 109.3)


def wx734_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9882), 0.6), -42.4, 108.2)


hx90_r4: Adapter = Calibrator(1.0105, -0.09, -56.1, 85.0)


@calibrate(MODELS, "harbor/bx588-r3")

def bx588_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9991), 0.48), -42.9, 81.4)


def tx182_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, 0.33), lambda r: bounded(r, -31.0, 101.8))


hx419_r1: Adapter = partial(scale_shift_clamp, 1.0121, -0.23, -27.5, 106.1)


def wx584_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9851), -0.48), -45.0, 102.1)


hx130_r2: Adapter = Calibrator(1.0022, 0.41, -24.8, 99.3)


@calibrate(MODELS, "harbor/wx736-r1")

def wx736_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9986), -0.06), -49.0, 95.0)


def bx928_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.42), lambda r: bounded(r, -28.9, 83.8))


tx359_r3: Adapter = linear(0.9997, -0.29, -57.3, 81.6)


def px969_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9904), -0.14), -23.6, 86.6)


wx945_r3: Adapter = Calibrator(0.9885, -0.29, -47.7, 106.0)


@calibrate(MODELS, "harbor/px430-r3")

def px430_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9868), 0.31), -53.2, 95.9)


def hx496_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, 0.4), lambda r: bounded(r, -27.0, 94.7))


ax525_r2: Adapter = partial(scale_shift_clamp, 1.0041, -0.08, -53.6, 114.3)


def bx800_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9984), 0.04), -36.7, 87.0)


wx91_r4: Adapter = Calibrator(0.9927, 0.22, -57.5, 110.8)


@calibrate(MODELS, "harbor/ax629-r2")

def ax629_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9957), 0.14), -34.2, 116.4)


def wx613_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, -0.09), lambda r: bounded(r, -58.4, 104.2))


ax77_r1: Adapter = linear(1.0048, -0.16, -52.5, 86.8)


def ax195_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0041), -0.2), -33.3, 98.4)


hx737_r3: Adapter = Calibrator(0.9954, 0.22, -55.7, 111.9)


@calibrate(MODELS, "harbor/wx101-r1")

def wx101_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9919), 0.17), -27.9, 102.9)


def wx591_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.08), lambda r: bounded(r, -51.6, 90.3))


tx922_r1: Adapter = partial(scale_shift_clamp, 1.0149, -0.11, -56.6, 89.8)


def hx87_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9859), -0.14), -52.1, 98.7)


tx969_r1: Adapter = Calibrator(0.9853, -0.38, -52.7, 111.2)


@calibrate(MODELS, "harbor/hx917-r3")

def hx917_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0072), -0.4), -20.1, 91.2)


def wx41_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, -0.42), lambda r: bounded(r, -50.9, 91.4))


wx879_r3: Adapter = linear(0.9953, -0.37, -42.9, 82.8)


def px91_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0013), -0.15), -28.9, 112.1)


bx442_r1: Adapter = Calibrator(0.9949, -0.41, -30.1, 106.5)


@calibrate(MODELS, "harbor/tx890-r3")

def tx890_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0035), 0.42), -29.2, 96.4)


def hx415_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, -0.3), lambda r: bounded(r, -54.6, 113.7))


bx556_r3: Adapter = partial(scale_shift_clamp, 1.0044, -0.02, -40.9, 88.3)


def tx735_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0038), -0.37), -37.7, 88.8)


px488_r4: Adapter = Calibrator(0.9891, -0.37, -56.4, 84.7)


@calibrate(MODELS, "harbor/ax547-r2")

def ax547_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0122), -0.5), -55.7, 113.9)


def tx567_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9928), lambda r: shifted(r, -0.43), lambda r: bounded(r, -29.5, 91.2))


hx725_r1: Adapter = linear(0.9996, -0.25, -38.4, 87.3)


def bx518_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9885), 0.03), -54.9, 103.1)


ax258_r4: Adapter = Calibrator(1.0001, 0.31, -27.3, 111.7)


@calibrate(MODELS, "harbor/wx708-r2")

def wx708_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9923), 0.45), -52.4, 110.3)


def wx470_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, 0.25), lambda r: bounded(r, -21.8, 81.0))


tx114_r2: Adapter = partial(scale_shift_clamp, 1.0093, -0.31, -37.4, 83.6)


def ax814_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0126), -0.58), -57.9, 90.7)


ax888_r1: Adapter = Calibrator(0.9939, 0.44, -20.0, 119.9)


@calibrate(MODELS, "harbor/wx683-r1")

def wx683_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0002), 0.03), -26.6, 113.7)


def ax646_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.53), lambda r: bounded(r, -43.1, 120.0))


px922_r2: Adapter = linear(1.0115, 0.6, -54.2, 91.6)


def hx254_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0142), -0.15), -30.9, 116.3)


px984_r1: Adapter = Calibrator(1.0101, -0.55, -20.0, 104.4)


@calibrate(MODELS, "harbor/tx763-r2")

def tx763_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9947), -0.35), -32.9, 103.7)


def bx87_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, -0.43), lambda r: bounded(r, -28.0, 114.2))


tx814_r3: Adapter = partial(scale_shift_clamp, 0.989, 0.54, -23.5, 91.2)


def tx273_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0017), -0.1), -20.1, 92.2)


ax363_r2: Adapter = Calibrator(0.9943, -0.16, -42.5, 106.7)


@calibrate(MODELS, "harbor/bx769-r3")

def bx769_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9851), -0.16), -42.1, 85.1)


def bx361_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, -0.39), lambda r: bounded(r, -49.7, 117.4))


hx933_r3: Adapter = linear(0.9928, 0.24, -46.8, 110.6)


def hx44_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0055), -0.17), -21.7, 90.7)


ax739_r2: Adapter = Calibrator(0.9949, -0.22, -53.2, 106.7)


@calibrate(MODELS, "harbor/hx499-r1")

def hx499_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0081), 0.6), -48.0, 104.6)


def px93_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, 0.01), lambda r: bounded(r, -20.0, 110.5))


hx55_r4: Adapter = partial(scale_shift_clamp, 1.0028, -0.53, -23.1, 98.2)


def tx350_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9951), -0.22), -20.3, 91.9)


tx998_r1: Adapter = Calibrator(0.9978, -0.26, -46.9, 109.8)


@calibrate(MODELS, "harbor/hx114-r1")

def hx114_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9873), -0.07), -34.9, 106.9)


def hx671_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, -0.52), lambda r: bounded(r, -40.8, 88.4))


tx658_r1: Adapter = linear(1.0097, -0.24, -56.5, 108.2)


def hx340_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9907), -0.09), -56.5, 117.1)


hx694_r4: Adapter = Calibrator(0.991, 0.54, -30.4, 118.2)


@calibrate(MODELS, "harbor/ax119-r1")

def ax119_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9989), -0.42), -39.7, 107.7)


def px21_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, -0.27), lambda r: bounded(r, -36.4, 95.9))


px844_r4: Adapter = partial(scale_shift_clamp, 0.9951, -0.14, -50.3, 80.1)


def ax807_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0115), -0.37), -47.2, 111.3)


hx477_r4: Adapter = Calibrator(0.9937, 0.4, -47.8, 84.7)


@calibrate(MODELS, "harbor/wx445-r2")

def wx445_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9981), -0.58), -31.8, 86.7)


def bx697_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.57), lambda r: bounded(r, -49.4, 108.7))


ax301_r3: Adapter = linear(0.9991, -0.13, -47.7, 107.5)


def ax974_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9857), 0.51), -47.7, 113.6)


px248_r2: Adapter = Calibrator(0.9864, -0.07, -43.3, 90.4)


@calibrate(MODELS, "harbor/px18-r1")

def px18_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0015), -0.53), -39.0, 90.8)


def tx885_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.28), lambda r: bounded(r, -36.9, 97.5))


tx19_r4: Adapter = partial(scale_shift_clamp, 1.0003, 0.04, -52.7, 91.8)


def wx964_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.007), -0.48), -52.8, 93.0)


ax642_r2: Adapter = Calibrator(1.0069, 0.34, -21.6, 84.6)


@calibrate(MODELS, "harbor/bx953-r1")

def bx953_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0114), -0.58), -51.8, 87.6)


def px822_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, 0.57), lambda r: bounded(r, -55.1, 118.1))


bx275_r1: Adapter = linear(0.9871, 0.58, -46.1, 115.9)


def ax209_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0143), -0.45), -52.6, 82.3)


tx921_r2: Adapter = Calibrator(0.9855, 0.44, -24.3, 117.7)


@calibrate(MODELS, "harbor/px718-r2")

def px718_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9934), 0.05), -31.1, 103.0)


def bx638_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, 0.4), lambda r: bounded(r, -35.0, 105.0))


bx642_r3: Adapter = partial(scale_shift_clamp, 0.9937, 0.35, -40.9, 105.9)


def hx165_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0079), 0.39), -57.7, 117.3)


px870_r3: Adapter = Calibrator(0.99, 0.46, -23.1, 98.7)


@calibrate(MODELS, "harbor/bx191-r3")

def bx191_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0128), -0.36), -42.7, 94.9)


def tx13_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, 0.16), lambda r: bounded(r, -35.7, 110.4))


tx270_r2: Adapter = linear(1.009, 0.46, -26.8, 106.6)


def ax266_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0025), 0.15), -31.0, 91.9)


wx251_r2: Adapter = Calibrator(1.0056, -0.24, -25.8, 113.0)


@calibrate(MODELS, "harbor/wx568-r1")

def wx568_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.988), -0.02), -30.1, 103.4)


def ax553_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, -0.48), lambda r: bounded(r, -52.0, 118.1))


wx162_r2: Adapter = partial(scale_shift_clamp, 0.9854, 0.01, -32.7, 103.1)


def wx776_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0033), -0.09), -24.8, 118.4)


bx611_r2: Adapter = Calibrator(1.0085, -0.24, -21.5, 92.3)


@calibrate(MODELS, "harbor/tx330-r3")

def tx330_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9997), -0.12), -54.0, 102.6)


def tx948_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, 0.17), lambda r: bounded(r, -49.5, 83.4))


wx568_r2: Adapter = linear(0.9924, -0.3, -51.8, 92.8)


def bx277_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0133), 0.51), -24.1, 108.7)


px356_r2: Adapter = Calibrator(0.9897, 0.3, -21.7, 102.7)


@calibrate(MODELS, "harbor/tx704-r3")

def tx704_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9855), 0.54), -24.5, 85.3)


def ax554_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, 0.26), lambda r: bounded(r, -21.8, 87.7))


ax247_r1: Adapter = partial(scale_shift_clamp, 1.0096, -0.29, -58.8, 94.7)


def bx848_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0057), 0.05), -50.9, 103.7)


tx967_r1: Adapter = Calibrator(0.987, -0.12, -38.8, 100.2)


@calibrate(MODELS, "harbor/tx687-r2")

def tx687_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9915), 0.12), -50.7, 117.2)


def ax738_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, -0.57), lambda r: bounded(r, -49.7, 90.6))


hx492_r4: Adapter = linear(0.988, -0.3, -42.7, 84.1)


def tx31_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9962), -0.26), -48.5, 105.4)


wx532_r2: Adapter = Calibrator(0.9905, 0.03, -34.2, 106.0)


@calibrate(MODELS, "harbor/bx205-r1")

def bx205_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0005), -0.45), -51.9, 102.4)


def tx418_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, 0.43), lambda r: bounded(r, -21.8, 83.0))


ax905_r1: Adapter = partial(scale_shift_clamp, 0.9999, -0.43, -24.4, 84.6)


def hx810_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0026), 0.25), -20.2, 116.0)


bx133_r1: Adapter = Calibrator(0.9953, 0.13, -45.7, 117.1)


@calibrate(MODELS, "harbor/px559-r1")

def px559_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.994), -0.06), -40.4, 95.1)


def px279_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.46), lambda r: bounded(r, -30.9, 88.6))


bx643_r2: Adapter = linear(1.0061, 0.14, -53.1, 92.3)


def tx503_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9915), 0.59), -51.5, 82.9)


wx247_r3: Adapter = Calibrator(0.9991, 0.55, -26.0, 89.8)


@calibrate(MODELS, "harbor/hx613-r2")

def hx613_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0073), 0.48), -37.5, 102.2)


def bx530_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, 0.29), lambda r: bounded(r, -53.9, 106.1))


tx470_r2: Adapter = partial(scale_shift_clamp, 1.0074, -0.54, -33.3, 117.1)


def px277_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9949), 0.14), -33.9, 109.0)


bx3_r3: Adapter = Calibrator(1.0111, 0.18, -35.9, 100.3)


@calibrate(MODELS, "harbor/ax769-r4")

def ax769_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0085), 0.59), -55.6, 82.3)


def hx459_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, 0.02), lambda r: bounded(r, -36.5, 94.2))


bx861_r1: Adapter = linear(0.9931, 0.41, -29.2, 109.6)


def wx310_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0016), 0.36), -28.4, 115.5)


ax918_r2: Adapter = Calibrator(1.0055, 0.5, -44.3, 103.9)


@calibrate(MODELS, "harbor/tx700-r3")

def tx700_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0143), 0.09), -43.5, 107.9)


def ax956_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, 0.29), lambda r: bounded(r, -30.2, 84.8))


tx886_r1: Adapter = partial(scale_shift_clamp, 0.9955, 0.1, -50.7, 93.0)


def hx960_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9994), 0.27), -38.9, 109.2)


wx907_r1: Adapter = Calibrator(0.9964, -0.08, -22.0, 106.7)


@calibrate(MODELS, "harbor/bx171-r3")

def bx171_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0055), -0.43), -46.0, 114.0)


def bx823_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, 0.3), lambda r: bounded(r, -54.6, 103.9))


tx83_r3: Adapter = linear(0.9965, 0.27, -26.9, 91.4)


def px618_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9854), 0.13), -27.1, 107.8)


bx144_r1: Adapter = Calibrator(0.9874, -0.02, -27.9, 85.0)


@calibrate(MODELS, "harbor/wx343-r1")

def wx343_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.008), -0.21), -36.3, 97.5)


def bx598_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, -0.2), lambda r: bounded(r, -49.2, 103.3))


bx176_r3: Adapter = partial(scale_shift_clamp, 0.9898, 0.35, -21.2, 112.7)


def px7_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0103), -0.45), -27.7, 92.6)


bx559_r2: Adapter = Calibrator(0.9868, 0.24, -37.6, 90.8)


@calibrate(MODELS, "harbor/tx308-r1")

def tx308_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9888), 0.26), -45.6, 117.4)


MODELS.update({
    "harbor/px182-r4": px182_r4,
    "harbor/hx997-r4": hx997_r4,
    "harbor/bx27-r3": bx27_r3,
    "harbor/ax847-r2": ax847_r2,
    "harbor/bx943-r1": bx943_r1,
    "harbor/bx856-r2": bx856_r2,
    "harbor/px154-r1": px154_r1,
    "harbor/bx735-r1": bx735_r1,
    "harbor/wx815-r1": wx815_r1,
    "harbor/wx327-r3": wx327_r3,
    "harbor/ax313-r4": ax313_r4,
    "harbor/wx967-r4": wx967_r4,
    "harbor/px486-r3": px486_r3,
    "harbor/tx16-r2": tx16_r2,
    "harbor/tx761-r3": tx761_r3,
    "harbor/ax528-r4": ax528_r4,
    "harbor/tx306-r2": tx306_r2,
    "harbor/tx999-r2": tx999_r2,
    "harbor/bx859-r4": bx859_r4,
    "harbor/ax615-r3": ax615_r3,
    "harbor/tx874-r2": tx874_r2,
    "harbor/bx998-r3": bx998_r3,
    "harbor/px888-r4": px888_r4,
    "harbor/bx269-r4": bx269_r4,
    "harbor/px420-r1": px420_r1,
    "harbor/ax841-r1": ax841_r1,
    "harbor/wx583-r2": wx583_r2,
    "harbor/bx831-r3": bx831_r3,
    "harbor/px470-r1": px470_r1,
    "harbor/hx68-r3": hx68_r3,
    "harbor/wx238-r1": wx238_r1,
    "harbor/bx841-r2": bx841_r2,
    "harbor/hx320-r4": hx320_r4,
    "harbor/ax700-r2": ax700_r2,
    "harbor/px227-r2": px227_r2,
    "harbor/bx360-r4": bx360_r4,
    "harbor/tx860-r4": tx860_r4,
    "harbor/ax847-r4": ax847_r4,
    "harbor/ax197-r3": ax197_r3,
    "harbor/ax221-r2": ax221_r2,
    "harbor/bx490-r2": bx490_r2,
    "harbor/hx729-r2": hx729_r2,
    "harbor/bx799-r1": bx799_r1,
    "harbor/hx149-r2": hx149_r2,
    "harbor/wx849-r3": wx849_r3,
    "harbor/wx301-r1": wx301_r1,
    "harbor/hx454-r3": hx454_r3,
    "harbor/wx586-r3": wx586_r3,
    "harbor/bx703-r1": bx703_r1,
    "harbor/ax767-r3": ax767_r3,
    "harbor/bx301-r3": bx301_r3,
    "harbor/px427-r3": px427_r3,
    "harbor/ax779-r1": ax779_r1,
    "harbor/hx774-r2": hx774_r2,
    "harbor/ax682-r1": ax682_r1,
    "harbor/tx149-r4": tx149_r4,
    "harbor/hx680-r1": hx680_r1,
    "harbor/tx881-r2": tx881_r2,
    "harbor/hx672-r1": hx672_r1,
    "harbor/px66-r4": px66_r4,
    "harbor/bx991-r2": bx991_r2,
    "harbor/ax449-r1": ax449_r1,
    "harbor/px941-r2": px941_r2,
    "harbor/bx344-r4": bx344_r4,
    "harbor/tx422-r2": tx422_r2,
    "harbor/ax880-r4": ax880_r4,
    "harbor/ax569-r2": ax569_r2,
    "harbor/hx209-r4": hx209_r4,
    "harbor/tx872-r4": tx872_r4,
    "harbor/wx735-r4": wx735_r4,
    "harbor/wx924-r2": wx924_r2,
    "harbor/bx666-r4": bx666_r4,
    "harbor/wx600-r3": wx600_r3,
    "harbor/ax804-r2": ax804_r2,
    "harbor/ax58-r2": ax58_r2,
    "harbor/wx263-r4": wx263_r4,
    "harbor/px331-r3": px331_r3,
    "harbor/px380-r1": px380_r1,
    "harbor/ax369-r3": ax369_r3,
    "harbor/hx643-r2": hx643_r2,
    "harbor/ax278-r2": ax278_r2,
    "harbor/px447-r2": px447_r2,
    "harbor/ax403-r3": ax403_r3,
    "harbor/bx943-r3": bx943_r3,
    "harbor/bx903-r4": bx903_r4,
    "harbor/ax962-r2": ax962_r2,
    "harbor/wx479-r2": wx479_r2,
    "harbor/hx73-r3": hx73_r3,
    "harbor/tx112-r1": tx112_r1,
    "harbor/tx92-r1": tx92_r1,
    "harbor/tx296-r2": tx296_r2,
    "harbor/wx292-r1": wx292_r1,
    "harbor/px319-r1": px319_r1,
    "harbor/px124-r1": px124_r1,
    "harbor/px386-r3": px386_r3,
    "harbor/ax8-r2": ax8_r2,
    "harbor/bx135-r1": bx135_r1,
    "harbor/hx177-r1": hx177_r1,
    "harbor/ax291-r1": ax291_r1,
    "harbor/tx107-r3": tx107_r3,
    "harbor/bx380-r1": bx380_r1,
    "harbor/wx910-r3": wx910_r3,
    "harbor/ax515-r4": ax515_r4,
    "harbor/wx363-r1": wx363_r1,
    "harbor/ax717-r2": ax717_r2,
    "harbor/hx707-r3": hx707_r3,
    "harbor/hx837-r1": hx837_r1,
    "harbor/hx604-r2": hx604_r2,
    "harbor/ax335-r3": ax335_r3,
    "harbor/tx890-r2": tx890_r2,
    "harbor/px565-r4": px565_r4,
    "harbor/bx850-r2": bx850_r2,
    "harbor/tx315-r4": tx315_r4,
    "harbor/tx455-r3": tx455_r3,
    "harbor/hx616-r1": hx616_r1,
    "harbor/ax186-r4": ax186_r4,
    "harbor/hx589-r4": hx589_r4,
    "harbor/px502-r4": px502_r4,
    "harbor/bx992-r4": bx992_r4,
    "harbor/px605-r1": px605_r1,
    "harbor/bx844-r1": bx844_r1,
    "harbor/tx293-r4": tx293_r4,
    "harbor/bx713-r3": bx713_r3,
    "harbor/hx829-r1": hx829_r1,
    "harbor/hx614-r2": hx614_r2,
    "harbor/ax323-r3": ax323_r3,
    "harbor/hx359-r1": hx359_r1,
    "harbor/tx777-r4": tx777_r4,
    "harbor/wx471-r3": wx471_r3,
    "harbor/hx499-r4": hx499_r4,
    "harbor/wx734-r4": wx734_r4,
    "harbor/ax17-r2": ax17_r2,
    "harbor/tx225-r3": tx225_r3,
    "harbor/tx478-r3": tx478_r3,
    "harbor/px563-r3": px563_r3,
    "harbor/px27-r1": px27_r1,
    "harbor/tx313-r3": tx313_r3,
    "harbor/px877-r1": px877_r1,
    "harbor/bx634-r3": bx634_r3,
    "harbor/px960-r2": px960_r2,
    "harbor/px809-r1": px809_r1,
    "harbor/ax843-r2": ax843_r2,
    "harbor/px349-r2": px349_r2,
    "harbor/wx385-r4": wx385_r4,
    "harbor/bx25-r1": bx25_r1,
    "harbor/ax582-r1": ax582_r1,
    "harbor/hx601-r1": hx601_r1,
    "harbor/wx438-r4": wx438_r4,
    "harbor/px27-r3": px27_r3,
    "harbor/ax904-r1": ax904_r1,
    "harbor/hx211-r2": hx211_r2,
    "harbor/tx534-r2": tx534_r2,
    "harbor/px687-r2": px687_r2,
    "harbor/px617-r3": px617_r3,
    "harbor/ax545-r4": ax545_r4,
    "harbor/px495-r4": px495_r4,
    "harbor/px339-r3": px339_r3,
    "harbor/ax233-r1": ax233_r1,
    "harbor/hx600-r4": hx600_r4,
    "harbor/bx100-r3": bx100_r3,
    "harbor/tx458-r3": tx458_r3,
    "harbor/ax735-r4": ax735_r4,
    "harbor/tx251-r1": tx251_r1,
    "harbor/px389-r4": px389_r4,
    "harbor/ax837-r2": ax837_r2,
    "harbor/px282-r2": px282_r2,
    "harbor/px589-r2": px589_r2,
    "harbor/wx558-r2": wx558_r2,
    "harbor/ax714-r1": ax714_r1,
    "harbor/px225-r1": px225_r1,
    "harbor/tx639-r2": tx639_r2,
    "harbor/wx121-r2": wx121_r2,
    "harbor/px6-r4": px6_r4,
    "harbor/hx617-r4": hx617_r4,
    "harbor/px432-r3": px432_r3,
    "harbor/px712-r4": px712_r4,
    "harbor/tx464-r3": tx464_r3,
    "harbor/bx269-r1": bx269_r1,
    "harbor/wx658-r1": wx658_r1,
    "harbor/ax211-r2": ax211_r2,
    "harbor/px261-r2": px261_r2,
    "harbor/hx728-r2": hx728_r2,
    "harbor/ax402-r4": ax402_r4,
    "harbor/px310-r2": px310_r2,
    "harbor/hx197-r2": hx197_r2,
    "harbor/px979-r4": px979_r4,
    "harbor/bx839-r2": bx839_r2,
    "harbor/px638-r4": px638_r4,
    "harbor/px948-r3": px948_r3,
    "harbor/bx411-r3": bx411_r3,
    "harbor/hx206-r3": hx206_r3,
    "harbor/tx415-r3": tx415_r3,
    "harbor/hx774-r3": hx774_r3,
    "harbor/tx227-r1": tx227_r1,
    "harbor/hx617-r3": hx617_r3,
    "harbor/px149-r1": px149_r1,
    "harbor/wx353-r1": wx353_r1,
    "harbor/bx209-r4": bx209_r4,
    "harbor/wx21-r4": wx21_r4,
    "harbor/px519-r1": px519_r1,
    "harbor/px435-r4": px435_r4,
    "harbor/px395-r2": px395_r2,
    "harbor/tx492-r2": tx492_r2,
    "harbor/px86-r1": px86_r1,
    "harbor/bx878-r3": bx878_r3,
    "harbor/bx315-r4": bx315_r4,
    "harbor/hx510-r3": hx510_r3,
    "harbor/wx268-r3": wx268_r3,
    "harbor/wx830-r3": wx830_r3,
    "harbor/hx684-r3": hx684_r3,
    "harbor/bx553-r3": bx553_r3,
    "harbor/hx628-r4": hx628_r4,
    "harbor/wx812-r2": wx812_r2,
    "harbor/tx735-r1": tx735_r1,
    "harbor/ax506-r1": ax506_r1,
    "harbor/px982-r3": px982_r3,
    "harbor/bx631-r1": bx631_r1,
    "harbor/wx473-r1": wx473_r1,
    "harbor/tx520-r4": tx520_r4,
    "harbor/wx532-r4": wx532_r4,
    "harbor/px153-r2": px153_r2,
    "harbor/tx892-r2": tx892_r2,
    "harbor/wx190-r4": wx190_r4,
    "harbor/tx745-r2": tx745_r2,
    "harbor/wx710-r2": wx710_r2,
    "harbor/tx974-r3": tx974_r3,
    "harbor/bx851-r4": bx851_r4,
    "harbor/ax74-r4": ax74_r4,
    "harbor/wx308-r2": wx308_r2,
    "harbor/wx530-r2": wx530_r2,
    "harbor/tx896-r1": tx896_r1,
    "harbor/tx844-r1": tx844_r1,
    "harbor/ax988-r2": ax988_r2,
    "harbor/wx654-r4": wx654_r4,
    "harbor/bx804-r4": bx804_r4,
    "harbor/ax538-r2": ax538_r2,
    "harbor/wx775-r4": wx775_r4,
    "harbor/tx949-r2": tx949_r2,
    "harbor/hx202-r3": hx202_r3,
    "harbor/bx694-r3": bx694_r3,
    "harbor/bx534-r2": bx534_r2,
    "harbor/bx123-r2": bx123_r2,
    "harbor/bx537-r1": bx537_r1,
    "harbor/px567-r2": px567_r2,
    "harbor/ax711-r3": ax711_r3,
    "harbor/ax767-r4": ax767_r4,
    "harbor/wx444-r2": wx444_r2,
    "harbor/wx80-r1": wx80_r1,
    "harbor/ax218-r4": ax218_r4,
    "harbor/wx738-r4": wx738_r4,
    "harbor/hx309-r4": hx309_r4,
    "harbor/px11-r4": px11_r4,
    "harbor/tx456-r2": tx456_r2,
    "harbor/ax997-r4": ax997_r4,
    "harbor/tx955-r2": tx955_r2,
    "harbor/wx639-r1": wx639_r1,
    "harbor/px864-r2": px864_r2,
    "harbor/hx873-r4": hx873_r4,
    "harbor/ax33-r2": ax33_r2,
    "harbor/tx74-r2": tx74_r2,
    "harbor/bx63-r2": bx63_r2,
    "harbor/hx456-r3": hx456_r3,
    "harbor/tx9-r4": tx9_r4,
    "harbor/hx64-r4": hx64_r4,
    "harbor/hx753-r1": hx753_r1,
    "harbor/ax749-r1": ax749_r1,
    "harbor/hx319-r2": hx319_r2,
    "harbor/wx887-r1": wx887_r1,
    "harbor/wx837-r4": wx837_r4,
    "harbor/bx581-r1": bx581_r1,
    "harbor/wx903-r3": wx903_r3,
    "harbor/hx198-r4": hx198_r4,
    "harbor/wx935-r3": wx935_r3,
    "harbor/wx933-r2": wx933_r2,
    "harbor/ax933-r1": ax933_r1,
    "harbor/wx559-r1": wx559_r1,
    "harbor/wx815-r4": wx815_r4,
    "harbor/bx141-r1": bx141_r1,
    "harbor/ax346-r1": ax346_r1,
    "harbor/px581-r3": px581_r3,
    "harbor/tx82-r3": tx82_r3,
    "harbor/px886-r3": px886_r3,
    "harbor/tx807-r2": tx807_r2,
    "harbor/wx889-r1": wx889_r1,
    "harbor/tx378-r1": tx378_r1,
    "harbor/tx717-r2": tx717_r2,
    "harbor/px173-r3": px173_r3,
    "harbor/hx768-r2": hx768_r2,
    "harbor/bx850-r1": bx850_r1,
    "harbor/bx857-r1": bx857_r1,
    "harbor/bx793-r1": bx793_r1,
    "harbor/hx936-r1": hx936_r1,
    "harbor/ax274-r2": ax274_r2,
    "harbor/hx385-r2": hx385_r2,
    "harbor/px669-r4": px669_r4,
    "harbor/ax605-r2": ax605_r2,
    "harbor/hx926-r1": hx926_r1,
    "harbor/px722-r4": px722_r4,
    "harbor/ax112-r3": ax112_r3,
    "harbor/bx913-r2": bx913_r2,
    "harbor/bx12-r2": bx12_r2,
    "harbor/tx830-r4": tx830_r4,
    "harbor/px299-r1": px299_r1,
    "harbor/px212-r1": px212_r1,
    "harbor/bx927-r1": bx927_r1,
    "harbor/hx943-r3": hx943_r3,
    "harbor/hx570-r2": hx570_r2,
    "harbor/wx189-r4": wx189_r4,
    "harbor/hx603-r4": hx603_r4,
    "harbor/ax727-r1": ax727_r1,
    "harbor/ax526-r2": ax526_r2,
    "harbor/hx321-r1": hx321_r1,
    "harbor/tx690-r1": tx690_r1,
    "harbor/ax461-r4": ax461_r4,
    "harbor/bx223-r1": bx223_r1,
    "harbor/wx318-r4": wx318_r4,
    "harbor/bx457-r1": bx457_r1,
    "harbor/px850-r3": px850_r3,
    "harbor/wx582-r4": wx582_r4,
    "harbor/hx716-r3": hx716_r3,
    "harbor/tx144-r1": tx144_r1,
    "harbor/bx703-r3": bx703_r3,
    "harbor/wx289-r3": wx289_r3,
    "harbor/px784-r4": px784_r4,
    "harbor/ax553-r4": ax553_r4,
    "harbor/px738-r2": px738_r2,
    "harbor/px674-r3": px674_r3,
    "harbor/tx242-r2": tx242_r2,
    "harbor/ax7-r2": ax7_r2,
    "harbor/px380-r4": px380_r4,
    "harbor/tx234-r2": tx234_r2,
    "harbor/ax436-r4": ax436_r4,
    "harbor/hx659-r4": hx659_r4,
    "harbor/px364-r3": px364_r3,
    "harbor/bx144-r2": bx144_r2,
    "harbor/ax703-r3": ax703_r3,
    "harbor/ax561-r1": ax561_r1,
    "harbor/ax271-r4": ax271_r4,
    "harbor/hx464-r1": hx464_r1,
    "harbor/bx38-r2": bx38_r2,
    "harbor/px174-r1": px174_r1,
    "harbor/hx169-r2": hx169_r2,
    "harbor/hx355-r1": hx355_r1,
    "harbor/px852-r4": px852_r4,
    "harbor/tx618-r2": tx618_r2,
    "harbor/bx760-r2": bx760_r2,
    "harbor/bx759-r3": bx759_r3,
    "harbor/wx46-r3": wx46_r3,
    "harbor/px590-r4": px590_r4,
    "harbor/ax922-r3": ax922_r3,
    "harbor/bx279-r3": bx279_r3,
    "harbor/hx553-r2": hx553_r2,
    "harbor/px947-r3": px947_r3,
    "harbor/hx183-r2": hx183_r2,
    "harbor/hx834-r2": hx834_r2,
    "harbor/tx32-r3": tx32_r3,
    "harbor/hx489-r4": hx489_r4,
    "harbor/tx908-r1": tx908_r1,
    "harbor/tx359-r4": tx359_r4,
    "harbor/tx713-r4": tx713_r4,
    "harbor/wx148-r2": wx148_r2,
    "harbor/tx387-r3": tx387_r3,
    "harbor/px531-r4": px531_r4,
    "harbor/tx594-r4": tx594_r4,
    "harbor/ax530-r1": ax530_r1,
    "harbor/hx511-r3": hx511_r3,
    "harbor/hx494-r2": hx494_r2,
    "harbor/px824-r1": px824_r1,
    "harbor/px459-r3": px459_r3,
    "harbor/tx814-r4": tx814_r4,
    "harbor/ax376-r2": ax376_r2,
    "harbor/wx684-r3": wx684_r3,
    "harbor/wx728-r4": wx728_r4,
    "harbor/ax531-r1": ax531_r1,
    "harbor/tx833-r3": tx833_r3,
    "harbor/wx15-r3": wx15_r3,
    "harbor/tx35-r2": tx35_r2,
    "harbor/px456-r4": px456_r4,
    "harbor/bx564-r2": bx564_r2,
    "harbor/wx613-r3": wx613_r3,
    "harbor/wx488-r3": wx488_r3,
    "harbor/hx308-r4": hx308_r4,
    "harbor/tx38-r3": tx38_r3,
    "harbor/bx359-r4": bx359_r4,
    "harbor/hx749-r1": hx749_r1,
    "harbor/ax557-r4": ax557_r4,
    "harbor/wx734-r3": wx734_r3,
    "harbor/hx90-r4": hx90_r4,
    "harbor/tx182-r3": tx182_r3,
    "harbor/hx419-r1": hx419_r1,
    "harbor/wx584-r1": wx584_r1,
    "harbor/hx130-r2": hx130_r2,
    "harbor/bx928-r1": bx928_r1,
    "harbor/tx359-r3": tx359_r3,
    "harbor/px969-r2": px969_r2,
    "harbor/wx945-r3": wx945_r3,
    "harbor/hx496-r1": hx496_r1,
    "harbor/ax525-r2": ax525_r2,
    "harbor/bx800-r1": bx800_r1,
    "harbor/wx91-r4": wx91_r4,
    "harbor/wx613-r2": wx613_r2,
    "harbor/ax77-r1": ax77_r1,
    "harbor/ax195-r2": ax195_r2,
    "harbor/hx737-r3": hx737_r3,
    "harbor/wx591-r4": wx591_r4,
    "harbor/tx922-r1": tx922_r1,
    "harbor/hx87-r3": hx87_r3,
    "harbor/tx969-r1": tx969_r1,
    "harbor/wx41-r3": wx41_r3,
    "harbor/wx879-r3": wx879_r3,
    "harbor/px91-r1": px91_r1,
    "harbor/bx442-r1": bx442_r1,
    "harbor/hx415-r2": hx415_r2,
    "harbor/bx556-r3": bx556_r3,
    "harbor/tx735-r2": tx735_r2,
    "harbor/px488-r4": px488_r4,
    "harbor/tx567-r3": tx567_r3,
    "harbor/hx725-r1": hx725_r1,
    "harbor/bx518-r4": bx518_r4,
    "harbor/ax258-r4": ax258_r4,
    "harbor/wx470-r1": wx470_r1,
    "harbor/tx114-r2": tx114_r2,
    "harbor/ax814-r3": ax814_r3,
    "harbor/ax888-r1": ax888_r1,
    "harbor/ax646-r2": ax646_r2,
    "harbor/px922-r2": px922_r2,
    "harbor/hx254-r3": hx254_r3,
    "harbor/px984-r1": px984_r1,
    "harbor/bx87-r2": bx87_r2,
    "harbor/tx814-r3": tx814_r3,
    "harbor/tx273-r4": tx273_r4,
    "harbor/ax363-r2": ax363_r2,
    "harbor/bx361-r1": bx361_r1,
    "harbor/hx933-r3": hx933_r3,
    "harbor/hx44-r2": hx44_r2,
    "harbor/ax739-r2": ax739_r2,
    "harbor/px93-r1": px93_r1,
    "harbor/hx55-r4": hx55_r4,
    "harbor/tx350-r3": tx350_r3,
    "harbor/tx998-r1": tx998_r1,
    "harbor/hx671-r3": hx671_r3,
    "harbor/tx658-r1": tx658_r1,
    "harbor/hx340-r4": hx340_r4,
    "harbor/hx694-r4": hx694_r4,
    "harbor/px21-r2": px21_r2,
    "harbor/px844-r4": px844_r4,
    "harbor/ax807-r1": ax807_r1,
    "harbor/hx477-r4": hx477_r4,
    "harbor/bx697-r3": bx697_r3,
    "harbor/ax301-r3": ax301_r3,
    "harbor/ax974-r3": ax974_r3,
    "harbor/px248-r2": px248_r2,
    "harbor/tx885-r3": tx885_r3,
    "harbor/tx19-r4": tx19_r4,
    "harbor/wx964-r1": wx964_r1,
    "harbor/ax642-r2": ax642_r2,
    "harbor/px822-r4": px822_r4,
    "harbor/bx275-r1": bx275_r1,
    "harbor/ax209-r2": ax209_r2,
    "harbor/tx921-r2": tx921_r2,
    "harbor/bx638-r4": bx638_r4,
    "harbor/bx642-r3": bx642_r3,
    "harbor/hx165-r3": hx165_r3,
    "harbor/px870-r3": px870_r3,
    "harbor/tx13-r4": tx13_r4,
    "harbor/tx270-r2": tx270_r2,
    "harbor/ax266-r3": ax266_r3,
    "harbor/wx251-r2": wx251_r2,
    "harbor/ax553-r3": ax553_r3,
    "harbor/wx162-r2": wx162_r2,
    "harbor/wx776-r4": wx776_r4,
    "harbor/bx611-r2": bx611_r2,
    "harbor/tx948-r1": tx948_r1,
    "harbor/wx568-r2": wx568_r2,
    "harbor/bx277-r3": bx277_r3,
    "harbor/px356-r2": px356_r2,
    "harbor/ax554-r2": ax554_r2,
    "harbor/ax247-r1": ax247_r1,
    "harbor/bx848-r4": bx848_r4,
    "harbor/tx967-r1": tx967_r1,
    "harbor/ax738-r2": ax738_r2,
    "harbor/hx492-r4": hx492_r4,
    "harbor/tx31-r4": tx31_r4,
    "harbor/wx532-r2": wx532_r2,
    "harbor/tx418-r2": tx418_r2,
    "harbor/ax905-r1": ax905_r1,
    "harbor/hx810-r3": hx810_r3,
    "harbor/bx133-r1": bx133_r1,
    "harbor/px279-r2": px279_r2,
    "harbor/bx643-r2": bx643_r2,
    "harbor/tx503-r1": tx503_r1,
    "harbor/wx247-r3": wx247_r3,
    "harbor/bx530-r4": bx530_r4,
    "harbor/tx470-r2": tx470_r2,
    "harbor/px277-r1": px277_r1,
    "harbor/bx3-r3": bx3_r3,
    "harbor/hx459-r1": hx459_r1,
    "harbor/bx861-r1": bx861_r1,
    "harbor/wx310-r1": wx310_r1,
    "harbor/ax918-r2": ax918_r2,
    "harbor/ax956-r4": ax956_r4,
    "harbor/tx886-r1": tx886_r1,
    "harbor/hx960-r4": hx960_r4,
    "harbor/wx907-r1": wx907_r1,
    "harbor/bx823-r3": bx823_r3,
    "harbor/tx83-r3": tx83_r3,
    "harbor/px618-r4": px618_r4,
    "harbor/bx144-r1": bx144_r1,
    "harbor/bx598-r4": bx598_r4,
    "harbor/bx176-r3": bx176_r3,
    "harbor/px7-r2": px7_r2,
    "harbor/bx559-r2": bx559_r2,
})
