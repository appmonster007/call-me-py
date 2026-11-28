"""Calibration adapters for Harbor sensors.

Each adapter applies the vendor's gain and offset, then clamps the value to the range the
sensor is specified for. Models are looked up by ``"harbor/<model>"``.
"""
from __future__ import annotations

from ...core import pipe
from ...models import Reading
from ..helpers import Adapter, bounded, scaled, shifted


def px182_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, -0.26), lambda r: bounded(r, -30.9, 101.6))


def hx997_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, 0.44), lambda r: bounded(r, -45.0, 89.9))


def bx27_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, -0.51), lambda r: bounded(r, -34.0, 88.0))


def ax847_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, -0.19), lambda r: bounded(r, -57.9, 113.5))


def ax374_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, -0.42), lambda r: bounded(r, -49.5, 100.8))


def bx943_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.29), lambda r: bounded(r, -40.2, 107.2))


def bx856_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, 0.46), lambda r: bounded(r, -55.0, 88.6))


def px154_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, 0.01), lambda r: bounded(r, -37.5, 109.8))


def bx735_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, 0.14), lambda r: bounded(r, -37.6, 106.6))


def wx234_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, 0.2), lambda r: bounded(r, -36.7, 82.7))


def wx815_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, 0.03), lambda r: bounded(r, -29.3, 85.1))


def wx327_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, 0.34), lambda r: bounded(r, -36.6, 85.6))


def ax313_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, 0.12), lambda r: bounded(r, -41.1, 105.2))


def wx967_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, -0.18), lambda r: bounded(r, -30.0, 96.0))


def tx318_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, 0.18), lambda r: bounded(r, -25.8, 90.3))


def px486_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, -0.37), lambda r: bounded(r, -44.2, 113.7))


def tx16_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, 0.27), lambda r: bounded(r, -49.2, 110.6))


def tx761_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.42), lambda r: bounded(r, -40.6, 88.5))


def ax528_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9938), lambda r: shifted(r, -0.37), lambda r: bounded(r, -44.7, 110.9))


def hx784_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, 0.14), lambda r: bounded(r, -57.7, 106.8))


def tx306_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, 0.52), lambda r: bounded(r, -27.8, 80.4))


def tx999_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.51), lambda r: bounded(r, -49.5, 108.4))


def bx859_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, 0.14), lambda r: bounded(r, -30.8, 94.2))


def ax615_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0032), lambda r: shifted(r, 0.38), lambda r: bounded(r, -22.4, 91.4))


def ax253_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, 0.14), lambda r: bounded(r, -51.2, 117.9))


def tx874_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, 0.08), lambda r: bounded(r, -35.2, 81.2))


def bx998_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0064), lambda r: shifted(r, -0.34), lambda r: bounded(r, -27.0, 97.6))


def px888_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.08), lambda r: bounded(r, -44.7, 110.0))


def bx269_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, -0.06), lambda r: bounded(r, -36.3, 101.7))


def bx454_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, -0.45), lambda r: bounded(r, -45.0, 117.5))


def px420_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.16), lambda r: bounded(r, -25.6, 91.0))


def ax841_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, -0.48), lambda r: bounded(r, -48.6, 90.0))


def wx583_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, -0.11), lambda r: bounded(r, -27.5, 103.0))


def bx831_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9893), lambda r: shifted(r, -0.44), lambda r: bounded(r, -34.0, 95.0))


def hx370_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, 0.09), lambda r: bounded(r, -36.4, 109.3))


def px470_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, -0.23), lambda r: bounded(r, -41.0, 94.9))


def hx68_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, -0.4), lambda r: bounded(r, -51.8, 111.6))


def wx238_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, -0.03), lambda r: bounded(r, -35.3, 97.8))


def bx841_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, 0.33), lambda r: bounded(r, -39.1, 102.5))


def px388_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.3), lambda r: bounded(r, -41.5, 82.1))


def hx320_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, 0.11), lambda r: bounded(r, -50.9, 86.6))


def ax700_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, 0.22), lambda r: bounded(r, -58.5, 117.6))


def px227_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, -0.43), lambda r: bounded(r, -21.5, 90.8))


def bx360_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, 0.45), lambda r: bounded(r, -32.2, 82.7))


def hx922_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, 0.1), lambda r: bounded(r, -22.4, 80.3))


def tx860_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, -0.48), lambda r: bounded(r, -53.3, 108.4))


def ax847_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0036), lambda r: shifted(r, 0.17), lambda r: bounded(r, -41.8, 94.1))


def ax197_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, -0.53), lambda r: bounded(r, -57.3, 119.5))


def ax221_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, -0.19), lambda r: bounded(r, -27.1, 81.4))


def bx307_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.015), lambda r: shifted(r, 0.21), lambda r: bounded(r, -55.7, 103.0))


def bx490_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.4), lambda r: bounded(r, -36.5, 82.5))


def hx729_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, 0.36), lambda r: bounded(r, -25.3, 85.8))


def bx799_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, -0.03), lambda r: bounded(r, -49.0, 100.1))


def hx149_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, -0.3), lambda r: bounded(r, -44.2, 107.9))


def bx654_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, 0.4), lambda r: bounded(r, -48.3, 103.7))


def wx849_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, -0.39), lambda r: bounded(r, -22.2, 107.7))


def wx301_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0147), lambda r: shifted(r, -0.05), lambda r: bounded(r, -30.3, 103.9))


def hx454_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, 0.14), lambda r: bounded(r, -50.8, 106.4))


def wx586_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9995), lambda r: shifted(r, 0.21), lambda r: bounded(r, -53.5, 96.4))


def wx585_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, 0.05), lambda r: bounded(r, -39.0, 86.5))


def bx703_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, -0.4), lambda r: bounded(r, -24.5, 90.0))


def ax767_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, -0.1), lambda r: bounded(r, -20.5, 96.7))


def bx301_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, -0.43), lambda r: bounded(r, -54.0, 94.7))


def px427_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.29), lambda r: bounded(r, -34.0, 89.4))


def wx482_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.6), lambda r: bounded(r, -51.6, 115.8))


def ax779_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.48), lambda r: bounded(r, -22.4, 109.2))


def hx774_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9928), lambda r: shifted(r, -0.55), lambda r: bounded(r, -59.5, 115.2))


def ax682_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, -0.57), lambda r: bounded(r, -37.3, 118.0))


def tx149_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, 0.14), lambda r: bounded(r, -46.1, 83.3))


def tx873_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, 0.41), lambda r: bounded(r, -56.5, 101.1))


def hx680_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, -0.48), lambda r: bounded(r, -36.8, 99.9))


def tx881_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, 0.1), lambda r: bounded(r, -44.7, 114.0))


def hx672_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, -0.11), lambda r: bounded(r, -36.2, 88.8))


def px66_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, 0.06), lambda r: bounded(r, -26.1, 108.7))


def hx684_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.45), lambda r: bounded(r, -56.7, 84.0))


def bx991_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.01), lambda r: bounded(r, -59.0, 91.0))


def ax449_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, -0.23), lambda r: bounded(r, -43.9, 107.2))


def px941_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, 0.48), lambda r: bounded(r, -42.7, 84.7))


def bx344_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0024), lambda r: shifted(r, 0.36), lambda r: bounded(r, -53.1, 94.3))


def bx94_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, 0.22), lambda r: bounded(r, -51.1, 110.6))


def tx422_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, -0.07), lambda r: bounded(r, -53.4, 100.7))


def ax880_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, -0.48), lambda r: bounded(r, -51.7, 98.6))


def ax569_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, -0.39), lambda r: bounded(r, -46.1, 89.9))


def hx209_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, -0.34), lambda r: bounded(r, -43.4, 86.6))


def px919_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, -0.08), lambda r: bounded(r, -43.4, 99.7))


def tx872_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, -0.15), lambda r: bounded(r, -43.5, 102.4))


def wx735_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, 0.55), lambda r: bounded(r, -24.3, 82.8))


def wx924_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, 0.09), lambda r: bounded(r, -29.3, 85.4))


def bx666_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.03), lambda r: bounded(r, -31.2, 118.6))


def tx200_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, 0.36), lambda r: bounded(r, -31.3, 112.0))


def wx600_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, -0.06), lambda r: bounded(r, -24.7, 86.1))


def ax804_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, 0.46), lambda r: bounded(r, -31.5, 97.6))


def ax58_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, -0.1), lambda r: bounded(r, -55.5, 116.6))


def wx263_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, 0.2), lambda r: bounded(r, -48.2, 85.9))


def wx405_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, 0.43), lambda r: bounded(r, -42.8, 88.9))


def px331_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9915), lambda r: shifted(r, 0.36), lambda r: bounded(r, -47.7, 91.3))


def px380_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, -0.05), lambda r: bounded(r, -39.7, 114.5))


def ax369_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, 0.1), lambda r: bounded(r, -51.5, 92.8))


def hx643_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, 0.32), lambda r: bounded(r, -57.0, 109.0))


def hx663_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, 0.07), lambda r: bounded(r, -49.5, 109.0))


def ax278_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, 0.52), lambda r: bounded(r, -30.6, 93.3))


def px447_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, -0.35), lambda r: bounded(r, -33.0, 98.2))


def ax403_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, 0.46), lambda r: bounded(r, -45.4, 117.0))


def bx943_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, -0.28), lambda r: bounded(r, -24.6, 115.5))


def px813_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, 0.2), lambda r: bounded(r, -52.7, 84.6))


def bx903_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, -0.52), lambda r: bounded(r, -33.2, 100.4))


def ax962_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, -0.56), lambda r: bounded(r, -45.5, 109.0))


def wx479_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, 0.23), lambda r: bounded(r, -50.9, 87.8))


def hx73_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, 0.55), lambda r: bounded(r, -39.1, 101.6))


def px872_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, -0.53), lambda r: bounded(r, -23.6, 87.0))


def tx112_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, -0.38), lambda r: bounded(r, -28.7, 111.8))


def tx92_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, 0.2), lambda r: bounded(r, -36.9, 84.7))


def tx296_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, 0.35), lambda r: bounded(r, -38.7, 114.6))


def wx292_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.38), lambda r: bounded(r, -45.5, 84.6))


def ax551_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, -0.41), lambda r: bounded(r, -29.2, 91.4))


def px319_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.48), lambda r: bounded(r, -25.0, 119.5))


def px124_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0021), lambda r: shifted(r, -0.23), lambda r: bounded(r, -24.5, 96.4))


def px386_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, -0.43), lambda r: bounded(r, -21.9, 84.0))


def ax8_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, -0.37), lambda r: bounded(r, -22.8, 86.6))


def ax499_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, -0.42), lambda r: bounded(r, -55.3, 119.6))


def bx135_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, 0.19), lambda r: bounded(r, -30.2, 105.8))


def hx177_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.34), lambda r: bounded(r, -21.4, 84.6))


def ax291_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, -0.29), lambda r: bounded(r, -26.1, 97.4))


def tx107_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, 0.3), lambda r: bounded(r, -24.0, 83.3))


def wx60_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, -0.3), lambda r: bounded(r, -25.7, 90.8))


def bx380_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, 0.11), lambda r: bounded(r, -21.2, 117.7))


def wx910_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, 0.44), lambda r: bounded(r, -52.8, 107.1))


def ax515_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, 0.26), lambda r: bounded(r, -34.6, 107.7))


def wx363_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, 0.36), lambda r: bounded(r, -44.4, 105.2))


def bx462_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, 0.46), lambda r: bounded(r, -47.2, 91.7))


def ax717_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, 0.11), lambda r: bounded(r, -40.4, 103.2))


def hx707_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, -0.05), lambda r: bounded(r, -53.4, 112.5))


def hx837_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, 0.59), lambda r: bounded(r, -23.4, 83.3))


def hx604_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, -0.49), lambda r: bounded(r, -38.2, 106.8))


def hx590_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, -0.36), lambda r: bounded(r, -38.9, 90.5))


def ax335_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, -0.27), lambda r: bounded(r, -29.6, 91.7))


def tx890_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, -0.36), lambda r: bounded(r, -24.9, 88.6))


def px565_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, 0.0), lambda r: bounded(r, -54.9, 102.2))


def bx850_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, -0.51), lambda r: bounded(r, -53.2, 97.5))


def hx512_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.47), lambda r: bounded(r, -54.2, 82.5))


def tx315_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, 0.43), lambda r: bounded(r, -42.2, 81.5))


def tx455_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, 0.23), lambda r: bounded(r, -33.2, 81.4))


def hx616_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, 0.28), lambda r: bounded(r, -45.8, 89.7))


def ax186_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, 0.54), lambda r: bounded(r, -59.8, 109.4))


def tx379_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, -0.3), lambda r: bounded(r, -27.2, 118.5))


def hx589_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, -0.43), lambda r: bounded(r, -35.1, 85.6))


def px502_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, 0.41), lambda r: bounded(r, -20.2, 94.7))


def bx992_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, 0.22), lambda r: bounded(r, -53.7, 118.3))


def px605_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, 0.59), lambda r: bounded(r, -25.0, 83.2))


def hx317_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, -0.54), lambda r: bounded(r, -55.3, 109.8))


def bx844_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, -0.3), lambda r: bounded(r, -50.9, 81.8))


def tx293_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9864), lambda r: shifted(r, -0.24), lambda r: bounded(r, -28.7, 117.0))


def bx713_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, 0.23), lambda r: bounded(r, -23.5, 112.2))


def hx829_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, -0.24), lambda r: bounded(r, -47.0, 115.0))


def px899_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, -0.25), lambda r: bounded(r, -58.9, 90.5))


def hx614_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, 0.54), lambda r: bounded(r, -35.9, 97.5))


def ax323_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, 0.53), lambda r: bounded(r, -45.4, 82.6))


def hx359_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.29), lambda r: bounded(r, -37.6, 81.2))


def tx777_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, -0.33), lambda r: bounded(r, -33.9, 89.9))


def wx399_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, 0.17), lambda r: bounded(r, -57.9, 115.9))


def wx471_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, 0.52), lambda r: bounded(r, -34.0, 100.7))


def hx499_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, -0.42), lambda r: bounded(r, -46.9, 116.8))


def wx734_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, -0.47), lambda r: bounded(r, -43.9, 109.8))


def ax17_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, 0.21), lambda r: bounded(r, -49.7, 110.2))


def bx586_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, -0.38), lambda r: bounded(r, -50.4, 89.6))


def tx225_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, 0.1), lambda r: bounded(r, -33.0, 85.2))


def tx478_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.49), lambda r: bounded(r, -29.4, 110.0))


def px563_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, 0.35), lambda r: bounded(r, -25.1, 84.2))


def px27_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, -0.45), lambda r: bounded(r, -50.5, 117.7))


def wx198_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, -0.48), lambda r: bounded(r, -55.3, 101.7))


def tx313_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, -0.55), lambda r: bounded(r, -33.3, 102.2))


def px877_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0075), lambda r: shifted(r, 0.44), lambda r: bounded(r, -28.5, 115.2))


def bx634_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, 0.5), lambda r: bounded(r, -37.5, 81.1))


def px960_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, 0.14), lambda r: bounded(r, -32.5, 111.3))


def wx15_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, 0.5), lambda r: bounded(r, -53.4, 100.3))


def px809_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, 0.03), lambda r: bounded(r, -27.3, 110.7))


def ax843_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, 0.3), lambda r: bounded(r, -28.7, 101.1))


def px349_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, 0.53), lambda r: bounded(r, -21.6, 105.3))


def wx385_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, 0.33), lambda r: bounded(r, -51.4, 118.5))


def ax86_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, 0.37), lambda r: bounded(r, -45.8, 119.0))


def bx25_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.04), lambda r: bounded(r, -42.0, 101.8))


def ax582_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, -0.32), lambda r: bounded(r, -27.5, 94.2))


def hx601_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.28), lambda r: bounded(r, -33.6, 118.7))


def wx438_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0084), lambda r: shifted(r, -0.41), lambda r: bounded(r, -25.8, 89.3))


def px964_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, 0.55), lambda r: bounded(r, -32.2, 89.7))


def px27_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, 0.55), lambda r: bounded(r, -47.5, 109.3))


def ax904_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, 0.38), lambda r: bounded(r, -27.1, 116.1))


def hx211_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, -0.16), lambda r: bounded(r, -35.1, 96.8))


def tx534_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, -0.15), lambda r: bounded(r, -24.4, 94.0))


def hx575_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, -0.45), lambda r: bounded(r, -32.4, 108.8))


def px687_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, 0.29), lambda r: bounded(r, -42.8, 111.7))


def px617_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.03), lambda r: bounded(r, -56.9, 86.5))


def ax545_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, 0.1), lambda r: bounded(r, -42.6, 83.2))


def px495_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, 0.2), lambda r: bounded(r, -41.2, 98.8))


def wx322_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, 0.36), lambda r: bounded(r, -38.2, 106.8))


def px339_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, -0.51), lambda r: bounded(r, -42.7, 93.7))


def ax233_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, -0.28), lambda r: bounded(r, -22.2, 85.6))


def hx600_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, -0.47), lambda r: bounded(r, -33.7, 94.1))


def bx100_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, 0.25), lambda r: bounded(r, -23.5, 106.3))


def wx545_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, -0.55), lambda r: bounded(r, -44.8, 108.2))


def tx458_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, 0.51), lambda r: bounded(r, -54.7, 90.9))


def ax735_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.39), lambda r: bounded(r, -41.9, 100.6))


def tx251_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, -0.33), lambda r: bounded(r, -57.3, 80.2))


def px389_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, -0.57), lambda r: bounded(r, -32.5, 85.0))


def tx701_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, -0.32), lambda r: bounded(r, -34.7, 91.4))


def ax837_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9893), lambda r: shifted(r, -0.3), lambda r: bounded(r, -38.1, 110.1))


def px282_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, -0.52), lambda r: bounded(r, -37.7, 87.1))


def px589_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, -0.39), lambda r: bounded(r, -43.7, 113.7))


def wx558_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.32), lambda r: bounded(r, -58.4, 113.4))


def tx243_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, -0.07), lambda r: bounded(r, -20.0, 81.8))


def ax714_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, 0.02), lambda r: bounded(r, -45.5, 98.6))


def px225_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.33), lambda r: bounded(r, -56.8, 98.8))


def tx639_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, -0.4), lambda r: bounded(r, -51.3, 91.6))


def wx121_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, 0.51), lambda r: bounded(r, -32.0, 100.8))


def bx5_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, 0.43), lambda r: bounded(r, -43.1, 82.9))


def px6_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, -0.34), lambda r: bounded(r, -21.7, 97.0))


def hx617_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, 0.21), lambda r: bounded(r, -37.7, 84.8))


def px432_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, -0.18), lambda r: bounded(r, -43.1, 103.8))


def px712_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, -0.54), lambda r: bounded(r, -43.8, 97.3))


def tx846_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, -0.28), lambda r: bounded(r, -57.2, 119.8))


def tx464_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, 0.33), lambda r: bounded(r, -44.2, 80.0))


def bx269_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, 0.18), lambda r: bounded(r, -41.2, 100.0))


def wx658_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, -0.38), lambda r: bounded(r, -31.9, 103.5))


def ax211_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.34), lambda r: bounded(r, -45.9, 96.9))


def ax930_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, 0.06), lambda r: bounded(r, -25.9, 80.2))


def px261_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, 0.1), lambda r: bounded(r, -44.9, 107.9))


def hx728_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, -0.38), lambda r: bounded(r, -43.6, 80.6))


def ax402_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, -0.19), lambda r: bounded(r, -25.6, 101.0))


def px310_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, 0.13), lambda r: bounded(r, -33.3, 100.5))


def hx636_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, 0.16), lambda r: bounded(r, -47.4, 83.6))


def hx197_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, 0.1), lambda r: bounded(r, -39.7, 88.7))


def px979_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, 0.21), lambda r: bounded(r, -28.1, 101.9))


def bx839_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, -0.13), lambda r: bounded(r, -56.0, 118.0))


def px638_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, -0.39), lambda r: bounded(r, -26.5, 96.0))


def wx455_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.46), lambda r: bounded(r, -20.5, 103.7))


def px948_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, 0.36), lambda r: bounded(r, -39.2, 93.9))


def bx411_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, 0.57), lambda r: bounded(r, -36.5, 81.1))


def hx206_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.17), lambda r: bounded(r, -24.2, 115.3))


def tx415_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, 0.55), lambda r: bounded(r, -57.7, 82.6))


def bx673_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, 0.45), lambda r: bounded(r, -51.4, 91.1))


def hx774_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, -0.04), lambda r: bounded(r, -40.0, 87.2))


def tx227_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, 0.33), lambda r: bounded(r, -57.0, 90.9))


def hx617_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, 0.07), lambda r: bounded(r, -29.0, 86.4))


def px149_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, -0.51), lambda r: bounded(r, -45.5, 96.0))


def wx838_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, -0.29), lambda r: bounded(r, -59.2, 116.2))


def wx353_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.34), lambda r: bounded(r, -46.5, 112.8))


def bx209_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, -0.03), lambda r: bounded(r, -52.8, 105.1))


def wx21_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, 0.35), lambda r: bounded(r, -38.1, 114.6))


def px519_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, 0.02), lambda r: bounded(r, -31.5, 88.8))


def px489_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, 0.56), lambda r: bounded(r, -39.0, 111.3))


def px435_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, -0.5), lambda r: bounded(r, -35.5, 97.0))


def px395_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, 0.44), lambda r: bounded(r, -51.8, 119.3))


def tx492_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, -0.59), lambda r: bounded(r, -59.5, 110.1))


def px86_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, 0.25), lambda r: bounded(r, -26.7, 101.7))


def hx516_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, -0.27), lambda r: bounded(r, -27.4, 116.6))


def bx878_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, 0.03), lambda r: bounded(r, -58.5, 106.6))


def bx315_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.37), lambda r: bounded(r, -38.3, 113.6))


def hx510_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, -0.07), lambda r: bounded(r, -36.9, 81.3))


def wx268_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, -0.14), lambda r: bounded(r, -20.3, 92.3))


def tx643_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, 0.4), lambda r: bounded(r, -35.0, 94.3))


def wx830_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, -0.01), lambda r: bounded(r, -22.5, 115.2))


def hx684_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, 0.12), lambda r: bounded(r, -57.5, 109.3))


def bx553_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, 0.18), lambda r: bounded(r, -52.8, 99.9))


def hx628_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, 0.19), lambda r: bounded(r, -54.2, 93.9))


def bx219_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, 0.6), lambda r: bounded(r, -21.1, 100.4))


def wx812_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, -0.34), lambda r: bounded(r, -29.2, 100.2))


def tx735_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, 0.4), lambda r: bounded(r, -57.5, 93.2))


def ax506_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, 0.31), lambda r: bounded(r, -38.5, 111.9))


def px982_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, 0.3), lambda r: bounded(r, -31.0, 92.7))


def px67_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9995), lambda r: shifted(r, -0.31), lambda r: bounded(r, -35.6, 101.1))


def bx631_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, -0.05), lambda r: bounded(r, -55.8, 96.6))


def wx473_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, 0.01), lambda r: bounded(r, -50.6, 108.0))


def tx520_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9938), lambda r: shifted(r, -0.25), lambda r: bounded(r, -27.7, 85.8))


def wx532_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, 0.59), lambda r: bounded(r, -59.0, 108.7))


def bx589_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, -0.41), lambda r: bounded(r, -51.1, 94.4))


def px153_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, 0.29), lambda r: bounded(r, -56.0, 111.8))


def tx892_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, 0.41), lambda r: bounded(r, -41.5, 87.2))


def wx190_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, -0.52), lambda r: bounded(r, -47.4, 105.8))


def tx745_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0032), lambda r: shifted(r, -0.25), lambda r: bounded(r, -47.4, 107.0))


def wx804_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, 0.33), lambda r: bounded(r, -29.7, 89.1))


def wx710_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, 0.07), lambda r: bounded(r, -46.0, 80.8))


def tx974_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, 0.57), lambda r: bounded(r, -52.9, 82.0))


def bx851_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, -0.48), lambda r: bounded(r, -38.3, 107.8))


def ax74_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, -0.43), lambda r: bounded(r, -24.6, 99.7))


def bx965_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, -0.45), lambda r: bounded(r, -28.6, 91.2))


def wx308_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9915), lambda r: shifted(r, 0.24), lambda r: bounded(r, -24.8, 86.8))


def wx530_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, -0.08), lambda r: bounded(r, -33.0, 107.3))


def tx896_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, 0.21), lambda r: bounded(r, -56.3, 83.9))


def tx844_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, -0.11), lambda r: bounded(r, -35.8, 98.2))


def hx435_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, 0.19), lambda r: bounded(r, -20.3, 111.8))


def ax988_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, -0.14), lambda r: bounded(r, -20.2, 114.0))


def wx654_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, 0.21), lambda r: bounded(r, -41.9, 98.7))


def bx804_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, -0.38), lambda r: bounded(r, -41.4, 86.3))


def ax538_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, -0.09), lambda r: bounded(r, -57.2, 117.2))


def wx416_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, -0.5), lambda r: bounded(r, -32.1, 91.0))


def wx775_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0036), lambda r: shifted(r, 0.53), lambda r: bounded(r, -30.7, 102.9))


def tx949_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, 0.04), lambda r: bounded(r, -32.4, 119.3))


def hx202_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, -0.25), lambda r: bounded(r, -57.9, 103.0))


def bx694_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, -0.16), lambda r: bounded(r, -24.2, 109.7))


def tx150_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, -0.03), lambda r: bounded(r, -28.1, 109.2))


def bx534_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, -0.03), lambda r: bounded(r, -32.8, 84.2))


def bx123_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, -0.37), lambda r: bounded(r, -47.7, 119.8))


def bx537_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9879), lambda r: shifted(r, -0.47), lambda r: bounded(r, -53.0, 112.3))


def px567_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9864), lambda r: shifted(r, -0.14), lambda r: bounded(r, -21.6, 98.0))


def bx679_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, 0.58), lambda r: bounded(r, -57.0, 87.5))


def ax711_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, 0.47), lambda r: bounded(r, -58.1, 118.7))


def ax767_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, -0.41), lambda r: bounded(r, -51.1, 116.9))


def wx444_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0084), lambda r: shifted(r, 0.03), lambda r: bounded(r, -30.4, 91.8))


def wx80_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, -0.03), lambda r: bounded(r, -45.6, 90.9))


def tx389_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, -0.57), lambda r: bounded(r, -48.5, 86.6))


def ax218_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, -0.53), lambda r: bounded(r, -40.5, 81.0))


def wx738_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, -0.13), lambda r: bounded(r, -35.7, 106.7))


def hx309_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, -0.18), lambda r: bounded(r, -58.0, 113.9))


def px11_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, -0.09), lambda r: bounded(r, -44.8, 84.0))


def bx752_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, -0.38), lambda r: bounded(r, -59.2, 81.0))


def tx456_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, -0.32), lambda r: bounded(r, -20.0, 101.9))


def ax997_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, -0.28), lambda r: bounded(r, -54.6, 119.2))


def tx955_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, -0.16), lambda r: bounded(r, -30.3, 103.4))


def wx639_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, 0.38), lambda r: bounded(r, -54.7, 95.9))


def ax241_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, 0.47), lambda r: bounded(r, -27.2, 97.4))


def px864_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, -0.06), lambda r: bounded(r, -41.1, 111.8))


def hx873_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, -0.25), lambda r: bounded(r, -37.7, 109.3))


def ax33_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, -0.3), lambda r: bounded(r, -36.8, 86.7))


def tx74_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, -0.1), lambda r: bounded(r, -27.3, 106.0))


def hx771_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, -0.25), lambda r: bounded(r, -28.4, 115.6))


def bx63_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9963), lambda r: shifted(r, 0.11), lambda r: bounded(r, -28.9, 89.7))


def hx456_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, 0.15), lambda r: bounded(r, -59.0, 105.5))


def tx9_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, -0.11), lambda r: bounded(r, -41.8, 88.8))


def hx64_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.22), lambda r: bounded(r, -30.9, 101.0))


def bx157_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, -0.55), lambda r: bounded(r, -25.4, 108.6))


def hx753_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, -0.34), lambda r: bounded(r, -20.6, 88.8))


def ax749_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, 0.12), lambda r: bounded(r, -59.1, 100.1))


def hx319_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, -0.04), lambda r: bounded(r, -59.8, 102.7))


def wx887_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, -0.38), lambda r: bounded(r, -35.2, 82.5))


def wx846_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, 0.12), lambda r: bounded(r, -58.8, 87.6))


def wx837_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, 0.38), lambda r: bounded(r, -28.9, 94.8))


def bx581_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, -0.42), lambda r: bounded(r, -44.8, 109.8))


def wx903_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, 0.56), lambda r: bounded(r, -29.7, 96.0))


def hx198_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, 0.02), lambda r: bounded(r, -54.2, 90.4))


def wx61_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, -0.46), lambda r: bounded(r, -58.3, 103.5))


def wx935_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, 0.19), lambda r: bounded(r, -55.6, 94.6))


def wx933_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, -0.59), lambda r: bounded(r, -54.4, 97.5))


def ax933_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, -0.16), lambda r: bounded(r, -20.7, 98.0))


def wx559_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, -0.42), lambda r: bounded(r, -58.8, 104.1))


def bx534_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, -0.24), lambda r: bounded(r, -52.1, 103.0))


def wx815_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, 0.11), lambda r: bounded(r, -24.1, 105.3))


def bx141_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.52), lambda r: bounded(r, -49.8, 100.1))


def ax346_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, -0.2), lambda r: bounded(r, -21.1, 112.1))


def px581_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0032), lambda r: shifted(r, 0.28), lambda r: bounded(r, -39.1, 99.1))


def tx579_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, 0.24), lambda r: bounded(r, -46.5, 88.6))


def tx82_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, -0.15), lambda r: bounded(r, -51.4, 96.9))


def px886_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9963), lambda r: shifted(r, 0.28), lambda r: bounded(r, -33.6, 101.7))


def tx807_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, 0.54), lambda r: bounded(r, -34.8, 86.8))


def wx889_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.53), lambda r: bounded(r, -55.9, 102.3))


def ax141_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, -0.51), lambda r: bounded(r, -28.8, 83.2))


def tx378_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, -0.24), lambda r: bounded(r, -24.7, 115.1))


def tx717_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, -0.31), lambda r: bounded(r, -43.2, 119.6))


def px173_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, -0.34), lambda r: bounded(r, -27.6, 83.0))


def hx768_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0147), lambda r: shifted(r, -0.18), lambda r: bounded(r, -45.2, 81.3))


def ax222_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, -0.25), lambda r: bounded(r, -43.7, 88.6))


def bx850_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, -0.16), lambda r: bounded(r, -31.1, 94.5))


def bx857_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, 0.06), lambda r: bounded(r, -49.8, 114.9))


def bx793_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, 0.19), lambda r: bounded(r, -27.6, 111.5))


def hx936_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, -0.19), lambda r: bounded(r, -43.7, 99.3))


def wx624_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, -0.32), lambda r: bounded(r, -26.7, 107.0))


def ax274_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, 0.46), lambda r: bounded(r, -21.2, 119.7))


def hx385_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, 0.2), lambda r: bounded(r, -44.4, 81.7))


def px669_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.44), lambda r: bounded(r, -43.5, 108.5))


def ax605_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, -0.38), lambda r: bounded(r, -21.9, 87.2))


def wx860_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.3), lambda r: bounded(r, -54.8, 116.3))


def hx926_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, -0.1), lambda r: bounded(r, -49.1, 104.7))


def px722_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, 0.13), lambda r: bounded(r, -51.3, 115.7))


def ax112_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, -0.55), lambda r: bounded(r, -36.0, 98.1))


def bx913_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, 0.26), lambda r: bounded(r, -27.0, 94.4))


def bx734_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, -0.03), lambda r: bounded(r, -42.3, 119.6))


def bx12_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, -0.45), lambda r: bounded(r, -37.7, 107.9))


def tx830_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.26), lambda r: bounded(r, -55.7, 107.7))


def px299_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, -0.36), lambda r: bounded(r, -56.3, 118.6))


def px212_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, 0.45), lambda r: bounded(r, -42.5, 119.0))


def tx63_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, -0.09), lambda r: bounded(r, -55.5, 88.0))


def bx927_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, -0.2), lambda r: bounded(r, -57.7, 105.8))


def hx943_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, 0.34), lambda r: bounded(r, -53.8, 87.7))


def hx570_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, -0.28), lambda r: bounded(r, -44.4, 100.4))


def wx189_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, 0.43), lambda r: bounded(r, -30.2, 114.0))


def px320_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9995), lambda r: shifted(r, -0.21), lambda r: bounded(r, -29.6, 87.1))


def hx603_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, 0.56), lambda r: bounded(r, -42.4, 88.7))


def ax727_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, -0.48), lambda r: bounded(r, -41.6, 110.7))


def ax526_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, -0.13), lambda r: bounded(r, -59.7, 96.7))


def hx321_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, 0.05), lambda r: bounded(r, -30.6, 81.9))


def bx767_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0021), lambda r: shifted(r, 0.15), lambda r: bounded(r, -35.5, 88.6))


def tx690_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, 0.48), lambda r: bounded(r, -38.2, 83.6))


def ax461_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, -0.05), lambda r: bounded(r, -34.2, 113.1))


def bx223_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, 0.05), lambda r: bounded(r, -55.4, 86.4))


def wx318_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, 0.0), lambda r: bounded(r, -42.3, 99.9))


def wx746_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, -0.52), lambda r: bounded(r, -39.1, 99.2))


def bx457_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, 0.06), lambda r: bounded(r, -53.1, 95.7))


def px850_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, 0.41), lambda r: bounded(r, -58.0, 97.1))


def wx582_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, -0.49), lambda r: bounded(r, -29.5, 96.0))


def hx716_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, -0.16), lambda r: bounded(r, -37.2, 85.1))


def tx665_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, -0.15), lambda r: bounded(r, -21.6, 91.9))


def tx144_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, 0.05), lambda r: bounded(r, -29.4, 116.4))


def bx703_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, -0.29), lambda r: bounded(r, -42.5, 84.8))


def wx289_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, -0.16), lambda r: bounded(r, -47.7, 87.2))


def px784_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, 0.04), lambda r: bounded(r, -21.1, 92.0))


def hx145_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, -0.55), lambda r: bounded(r, -29.9, 93.5))


def ax553_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, 0.52), lambda r: bounded(r, -52.5, 88.9))


def px738_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, 0.16), lambda r: bounded(r, -43.6, 89.3))


def px674_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, -0.04), lambda r: bounded(r, -33.8, 117.3))


def tx242_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, 0.49), lambda r: bounded(r, -31.4, 99.5))


def bx741_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.06), lambda r: bounded(r, -42.2, 94.1))


def ax7_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, -0.26), lambda r: bounded(r, -33.1, 111.6))


def px380_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, 0.34), lambda r: bounded(r, -20.3, 115.9))


def tx234_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, 0.55), lambda r: bounded(r, -36.6, 86.4))


def ax436_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0075), lambda r: shifted(r, 0.54), lambda r: bounded(r, -54.2, 82.0))


def tx463_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, -0.11), lambda r: bounded(r, -30.8, 88.7))


def hx659_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, 0.11), lambda r: bounded(r, -34.9, 95.5))


def px364_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.51), lambda r: bounded(r, -38.1, 96.8))


def bx144_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, 0.18), lambda r: bounded(r, -59.2, 116.6))


def ax703_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, -0.56), lambda r: bounded(r, -32.0, 94.8))


def ax381_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, -0.47), lambda r: bounded(r, -57.1, 83.3))


def ax561_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, -0.08), lambda r: bounded(r, -59.4, 119.9))


def ax271_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, 0.27), lambda r: bounded(r, -23.4, 87.3))


def hx464_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, 0.31), lambda r: bounded(r, -54.8, 80.0))


def bx38_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, 0.13), lambda r: bounded(r, -34.5, 91.7))


def hx300_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, -0.38), lambda r: bounded(r, -27.8, 91.0))


def px174_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, 0.37), lambda r: bounded(r, -39.4, 88.4))


def hx169_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, 0.12), lambda r: bounded(r, -28.9, 100.0))


def hx355_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, 0.35), lambda r: bounded(r, -26.8, 82.5))


def px852_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, 0.14), lambda r: bounded(r, -29.6, 90.8))


def px620_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, 0.54), lambda r: bounded(r, -34.0, 114.7))


def tx618_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, 0.27), lambda r: bounded(r, -54.1, 106.0))


def bx760_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, 0.38), lambda r: bounded(r, -35.5, 94.4))


def bx759_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.28), lambda r: bounded(r, -25.8, 103.8))


def wx46_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, -0.58), lambda r: bounded(r, -41.4, 116.1))


def tx422_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0147), lambda r: shifted(r, 0.45), lambda r: bounded(r, -42.1, 111.1))


def px590_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.02), lambda r: bounded(r, -51.2, 101.5))


def ax922_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, -0.3), lambda r: bounded(r, -36.2, 81.6))


def bx279_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, 0.54), lambda r: bounded(r, -25.8, 104.9))


def hx553_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, -0.38), lambda r: bounded(r, -56.4, 114.3))


def px988_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, -0.21), lambda r: bounded(r, -49.4, 114.8))


def px947_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, -0.37), lambda r: bounded(r, -26.6, 99.4))


def hx183_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0077), lambda r: shifted(r, -0.45), lambda r: bounded(r, -39.0, 104.8))


def hx834_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, 0.01), lambda r: bounded(r, -41.8, 100.5))


def tx32_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, 0.31), lambda r: bounded(r, -57.9, 110.2))


def wx106_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, 0.32), lambda r: bounded(r, -51.6, 104.3))


def hx489_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.02), lambda r: bounded(r, -24.6, 94.9))


def tx908_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.5), lambda r: bounded(r, -25.8, 92.3))


def tx359_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, -0.05), lambda r: bounded(r, -21.0, 89.4))


def tx713_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, 0.59), lambda r: bounded(r, -24.0, 115.9))


def wx149_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, -0.3), lambda r: bounded(r, -49.1, 102.4))


def wx148_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0113), lambda r: shifted(r, 0.3), lambda r: bounded(r, -38.1, 112.7))


def tx387_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, -0.11), lambda r: bounded(r, -32.1, 109.0))


def px531_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, 0.16), lambda r: bounded(r, -59.5, 83.6))


def tx594_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0082), lambda r: shifted(r, 0.11), lambda r: bounded(r, -54.0, 85.8))


def bx565_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, 0.49), lambda r: bounded(r, -46.1, 94.3))


def ax530_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, 0.04), lambda r: bounded(r, -53.2, 91.6))


def hx511_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, -0.56), lambda r: bounded(r, -39.8, 100.7))


def hx494_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, -0.26), lambda r: bounded(r, -51.9, 83.2))


def px824_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, -0.31), lambda r: bounded(r, -32.2, 92.1))


def bx62_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, 0.48), lambda r: bounded(r, -49.2, 82.8))


def px459_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, -0.08), lambda r: bounded(r, -37.5, 116.9))


def tx814_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, 0.44), lambda r: bounded(r, -34.5, 107.6))


def ax376_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, -0.35), lambda r: bounded(r, -28.3, 113.1))


def wx684_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0084), lambda r: shifted(r, 0.42), lambda r: bounded(r, -38.1, 87.8))


def px795_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, -0.51), lambda r: bounded(r, -37.8, 107.1))


def wx728_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, -0.31), lambda r: bounded(r, -35.7, 111.6))


def ax531_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.3), lambda r: bounded(r, -43.0, 117.5))


def tx833_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, 0.32), lambda r: bounded(r, -44.9, 97.4))


def wx15_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, -0.1), lambda r: bounded(r, -40.2, 83.3))


def tx625_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, -0.21), lambda r: bounded(r, -24.8, 103.0))


def tx35_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, 0.22), lambda r: bounded(r, -46.6, 96.8))


def px456_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, -0.16), lambda r: bounded(r, -54.8, 90.8))


def bx564_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, -0.24), lambda r: bounded(r, -24.9, 93.8))


def wx613_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, -0.35), lambda r: bounded(r, -32.2, 110.6))


def hx281_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, 0.41), lambda r: bounded(r, -31.8, 81.8))


def wx488_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, 0.48), lambda r: bounded(r, -47.9, 100.9))


def hx308_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, -0.49), lambda r: bounded(r, -22.7, 88.5))


def tx38_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, -0.3), lambda r: bounded(r, -46.5, 96.1))


def bx359_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, -0.36), lambda r: bounded(r, -36.6, 111.2))


def tx482_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, 0.53), lambda r: bounded(r, -20.2, 100.0))


def hx749_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, 0.48), lambda r: bounded(r, -27.5, 105.6))


def ax557_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9897), lambda r: shifted(r, 0.31), lambda r: bounded(r, -47.2, 109.3))


def wx734_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, 0.6), lambda r: bounded(r, -42.4, 108.2))


def hx90_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, -0.09), lambda r: bounded(r, -56.1, 85.0))


def bx588_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9991), lambda r: shifted(r, 0.48), lambda r: bounded(r, -42.9, 81.4))


def tx182_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, 0.33), lambda r: bounded(r, -31.0, 101.8))


def hx419_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, -0.23), lambda r: bounded(r, -27.5, 106.1))


def wx584_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, -0.48), lambda r: bounded(r, -45.0, 102.1))


def hx130_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, 0.41), lambda r: bounded(r, -24.8, 99.3))


def wx736_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, -0.06), lambda r: bounded(r, -49.0, 95.0))


def bx928_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.42), lambda r: bounded(r, -28.9, 83.8))


def tx359_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, -0.29), lambda r: bounded(r, -57.3, 81.6))


def px969_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, -0.14), lambda r: bounded(r, -23.6, 86.6))


def wx945_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.29), lambda r: bounded(r, -47.7, 106.0))


def px430_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, 0.31), lambda r: bounded(r, -53.2, 95.9))


def hx496_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, 0.4), lambda r: bounded(r, -27.0, 94.7))


def ax525_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, -0.08), lambda r: bounded(r, -53.6, 114.3))


def bx800_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9984), lambda r: shifted(r, 0.04), lambda r: bounded(r, -36.7, 87.0))


def wx91_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.22), lambda r: bounded(r, -57.5, 110.8))


def ax629_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, 0.14), lambda r: bounded(r, -34.2, 116.4))


def wx613_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, -0.09), lambda r: bounded(r, -58.4, 104.2))


def ax77_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.16), lambda r: bounded(r, -52.5, 86.8))


def ax195_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, -0.2), lambda r: bounded(r, -33.3, 98.4))


def hx737_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, 0.22), lambda r: bounded(r, -55.7, 111.9))


def wx101_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, 0.17), lambda r: bounded(r, -27.9, 102.9))


def wx591_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.08), lambda r: bounded(r, -51.6, 90.3))


def tx922_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.11), lambda r: bounded(r, -56.6, 89.8))


def hx87_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, -0.14), lambda r: bounded(r, -52.1, 98.7))


def tx969_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, -0.38), lambda r: bounded(r, -52.7, 111.2))


def hx917_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, -0.4), lambda r: bounded(r, -20.1, 91.2))


def wx41_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, -0.42), lambda r: bounded(r, -50.9, 91.4))


def wx879_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, -0.37), lambda r: bounded(r, -42.9, 82.8))


def px91_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, -0.15), lambda r: bounded(r, -28.9, 112.1))


def bx442_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, -0.41), lambda r: bounded(r, -30.1, 106.5))


def tx890_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, 0.42), lambda r: bounded(r, -29.2, 96.4))


def hx415_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, -0.3), lambda r: bounded(r, -54.6, 113.7))


def bx556_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.02), lambda r: bounded(r, -40.9, 88.3))


def tx735_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, -0.37), lambda r: bounded(r, -37.7, 88.8))


def px488_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, -0.37), lambda r: bounded(r, -56.4, 84.7))


def ax547_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, -0.5), lambda r: bounded(r, -55.7, 113.9))


def tx567_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9928), lambda r: shifted(r, -0.43), lambda r: bounded(r, -29.5, 91.2))


def hx725_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, -0.25), lambda r: bounded(r, -38.4, 87.3))


def bx518_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, 0.03), lambda r: bounded(r, -54.9, 103.1))


def ax258_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, 0.31), lambda r: bounded(r, -27.3, 111.7))


def wx708_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, 0.45), lambda r: bounded(r, -52.4, 110.3))


def wx470_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, 0.25), lambda r: bounded(r, -21.8, 81.0))


def tx114_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, -0.31), lambda r: bounded(r, -37.4, 83.6))


def ax814_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, -0.58), lambda r: bounded(r, -57.9, 90.7))


def ax888_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, 0.44), lambda r: bounded(r, -20.0, 119.9))


def wx683_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, 0.03), lambda r: bounded(r, -26.6, 113.7))


def ax646_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.53), lambda r: bounded(r, -43.1, 120.0))


def px922_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, 0.6), lambda r: bounded(r, -54.2, 91.6))


def hx254_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, -0.15), lambda r: bounded(r, -30.9, 116.3))


def px984_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, -0.55), lambda r: bounded(r, -20.0, 104.4))


def tx763_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, -0.35), lambda r: bounded(r, -32.9, 103.7))


def bx87_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, -0.43), lambda r: bounded(r, -28.0, 114.2))


def tx814_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, 0.54), lambda r: bounded(r, -23.5, 91.2))


def tx273_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, -0.1), lambda r: bounded(r, -20.1, 92.2))


def ax363_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, -0.16), lambda r: bounded(r, -42.5, 106.7))


def bx769_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, -0.16), lambda r: bounded(r, -42.1, 85.1))


def bx361_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, -0.39), lambda r: bounded(r, -49.7, 117.4))


def hx933_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9928), lambda r: shifted(r, 0.24), lambda r: bounded(r, -46.8, 110.6))


def hx44_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, -0.17), lambda r: bounded(r, -21.7, 90.7))


def ax739_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, -0.22), lambda r: bounded(r, -53.2, 106.7))


def hx499_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, 0.6), lambda r: bounded(r, -48.0, 104.6))


def px93_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, 0.01), lambda r: bounded(r, -20.0, 110.5))


def hx55_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, -0.53), lambda r: bounded(r, -23.1, 98.2))


def tx350_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, -0.22), lambda r: bounded(r, -20.3, 91.9))


def tx998_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, -0.26), lambda r: bounded(r, -46.9, 109.8))


def hx114_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, -0.07), lambda r: bounded(r, -34.9, 106.9))


def hx671_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, -0.52), lambda r: bounded(r, -40.8, 88.4))


def tx658_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, -0.24), lambda r: bounded(r, -56.5, 108.2))


def hx340_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, -0.09), lambda r: bounded(r, -56.5, 117.1))


def hx694_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, 0.54), lambda r: bounded(r, -30.4, 118.2))


def ax119_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, -0.42), lambda r: bounded(r, -39.7, 107.7))


def px21_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, -0.27), lambda r: bounded(r, -36.4, 95.9))


def px844_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, -0.14), lambda r: bounded(r, -50.3, 80.1))


def ax807_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, -0.37), lambda r: bounded(r, -47.2, 111.3))


def hx477_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, 0.4), lambda r: bounded(r, -47.8, 84.7))


def wx445_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, -0.58), lambda r: bounded(r, -31.8, 86.7))


def bx697_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.57), lambda r: bounded(r, -49.4, 108.7))


def ax301_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9991), lambda r: shifted(r, -0.13), lambda r: bounded(r, -47.7, 107.5))


def ax974_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, 0.51), lambda r: bounded(r, -47.7, 113.6))


def px248_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9864), lambda r: shifted(r, -0.07), lambda r: bounded(r, -43.3, 90.4))


def px18_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, -0.53), lambda r: bounded(r, -39.0, 90.8))


def tx885_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.28), lambda r: bounded(r, -36.9, 97.5))


def tx19_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, 0.04), lambda r: bounded(r, -52.7, 91.8))


def wx964_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, -0.48), lambda r: bounded(r, -52.8, 93.0))


def ax642_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, 0.34), lambda r: bounded(r, -21.6, 84.6))


def bx953_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, -0.58), lambda r: bounded(r, -51.8, 87.6))


def px822_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, 0.57), lambda r: bounded(r, -55.1, 118.1))


def bx275_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, 0.58), lambda r: bounded(r, -46.1, 115.9))


def ax209_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, -0.45), lambda r: bounded(r, -52.6, 82.3))


def tx921_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.44), lambda r: bounded(r, -24.3, 117.7))


def px718_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, 0.05), lambda r: bounded(r, -31.1, 103.0))


def bx638_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, 0.4), lambda r: bounded(r, -35.0, 105.0))


def bx642_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, 0.35), lambda r: bounded(r, -40.9, 105.9))


def hx165_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, 0.39), lambda r: bounded(r, -57.7, 117.3))


def px870_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, 0.46), lambda r: bounded(r, -23.1, 98.7))


def bx191_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, -0.36), lambda r: bounded(r, -42.7, 94.9))


def tx13_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, 0.16), lambda r: bounded(r, -35.7, 110.4))


def tx270_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, 0.46), lambda r: bounded(r, -26.8, 106.6))


def ax266_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, 0.15), lambda r: bounded(r, -31.0, 91.9))


def wx251_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, -0.24), lambda r: bounded(r, -25.8, 113.0))


def wx568_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.02), lambda r: bounded(r, -30.1, 103.4))


def ax553_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, -0.48), lambda r: bounded(r, -52.0, 118.1))


def wx162_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, 0.01), lambda r: bounded(r, -32.7, 103.1))


def wx776_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, -0.09), lambda r: bounded(r, -24.8, 118.4))


def bx611_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.24), lambda r: bounded(r, -21.5, 92.3))


def tx330_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, -0.12), lambda r: bounded(r, -54.0, 102.6))


def tx948_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, 0.17), lambda r: bounded(r, -49.5, 83.4))


def wx568_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, -0.3), lambda r: bounded(r, -51.8, 92.8))


def bx277_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, 0.51), lambda r: bounded(r, -24.1, 108.7))


def px356_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9897), lambda r: shifted(r, 0.3), lambda r: bounded(r, -21.7, 102.7))


def tx704_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.54), lambda r: bounded(r, -24.5, 85.3))


def ax554_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, 0.26), lambda r: bounded(r, -21.8, 87.7))


def ax247_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, -0.29), lambda r: bounded(r, -58.8, 94.7))


def bx848_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, 0.05), lambda r: bounded(r, -50.9, 103.7))


def tx967_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, -0.12), lambda r: bounded(r, -38.8, 100.2))


def tx687_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9915), lambda r: shifted(r, 0.12), lambda r: bounded(r, -50.7, 117.2))


def ax738_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, -0.57), lambda r: bounded(r, -49.7, 90.6))


def hx492_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.3), lambda r: bounded(r, -42.7, 84.1))


def tx31_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, -0.26), lambda r: bounded(r, -48.5, 105.4))


def wx532_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9905), lambda r: shifted(r, 0.03), lambda r: bounded(r, -34.2, 106.0))


def bx205_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, -0.45), lambda r: bounded(r, -51.9, 102.4))


def tx418_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, 0.43), lambda r: bounded(r, -21.8, 83.0))


def ax905_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, -0.43), lambda r: bounded(r, -24.4, 84.6))


def hx810_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, 0.25), lambda r: bounded(r, -20.2, 116.0))


def bx133_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.13), lambda r: bounded(r, -45.7, 117.1))


def px559_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.994), lambda r: shifted(r, -0.06), lambda r: bounded(r, -40.4, 95.1))


def px279_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.46), lambda r: bounded(r, -30.9, 88.6))


def bx643_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, 0.14), lambda r: bounded(r, -53.1, 92.3))


def tx503_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9915), lambda r: shifted(r, 0.59), lambda r: bounded(r, -51.5, 82.9))


def wx247_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9991), lambda r: shifted(r, 0.55), lambda r: bounded(r, -26.0, 89.8))


def hx613_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, 0.48), lambda r: bounded(r, -37.5, 102.2))


def bx530_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, 0.29), lambda r: bounded(r, -53.9, 106.1))


def tx470_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, -0.54), lambda r: bounded(r, -33.3, 117.1))


def px277_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.14), lambda r: bounded(r, -33.9, 109.0))


def bx3_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, 0.18), lambda r: bounded(r, -35.9, 100.3))


def ax769_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, 0.59), lambda r: bounded(r, -55.6, 82.3))


def hx459_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, 0.02), lambda r: bounded(r, -36.5, 94.2))


def bx861_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9931), lambda r: shifted(r, 0.41), lambda r: bounded(r, -29.2, 109.6))


def wx310_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, 0.36), lambda r: bounded(r, -28.4, 115.5))


def ax918_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, 0.5), lambda r: bounded(r, -44.3, 103.9))


def tx700_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, 0.09), lambda r: bounded(r, -43.5, 107.9))


def ax956_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, 0.29), lambda r: bounded(r, -30.2, 84.8))


def tx886_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, 0.1), lambda r: bounded(r, -50.7, 93.0))


def hx960_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9994), lambda r: shifted(r, 0.27), lambda r: bounded(r, -38.9, 109.2))


def wx907_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, -0.08), lambda r: bounded(r, -22.0, 106.7))


def bx171_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, -0.43), lambda r: bounded(r, -46.0, 114.0))


def bx823_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, 0.3), lambda r: bounded(r, -54.6, 103.9))


def tx83_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, 0.27), lambda r: bounded(r, -26.9, 91.4))


def px618_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, 0.13), lambda r: bounded(r, -27.1, 107.8))


def bx144_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.02), lambda r: bounded(r, -27.9, 85.0))


def wx343_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, -0.21), lambda r: bounded(r, -36.3, 97.5))


def bx598_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, -0.2), lambda r: bounded(r, -49.2, 103.3))


def bx176_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, 0.35), lambda r: bounded(r, -21.2, 112.7))


def px7_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, -0.45), lambda r: bounded(r, -27.7, 92.6))


def bx559_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, 0.24), lambda r: bounded(r, -37.6, 90.8))


def tx308_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, 0.26), lambda r: bounded(r, -45.6, 117.4))


MODELS: dict[str, Adapter] = {
    "harbor/px182-r4": px182_r4,
    "harbor/hx997-r4": hx997_r4,
    "harbor/bx27-r3": bx27_r3,
    "harbor/ax847-r2": ax847_r2,
    "harbor/ax374-r3": ax374_r3,
    "harbor/bx943-r1": bx943_r1,
    "harbor/bx856-r2": bx856_r2,
    "harbor/px154-r1": px154_r1,
    "harbor/bx735-r1": bx735_r1,
    "harbor/wx234-r3": wx234_r3,
    "harbor/wx815-r1": wx815_r1,
    "harbor/wx327-r3": wx327_r3,
    "harbor/ax313-r4": ax313_r4,
    "harbor/wx967-r4": wx967_r4,
    "harbor/tx318-r1": tx318_r1,
    "harbor/px486-r3": px486_r3,
    "harbor/tx16-r2": tx16_r2,
    "harbor/tx761-r3": tx761_r3,
    "harbor/ax528-r4": ax528_r4,
    "harbor/hx784-r1": hx784_r1,
    "harbor/tx306-r2": tx306_r2,
    "harbor/tx999-r2": tx999_r2,
    "harbor/bx859-r4": bx859_r4,
    "harbor/ax615-r3": ax615_r3,
    "harbor/ax253-r3": ax253_r3,
    "harbor/tx874-r2": tx874_r2,
    "harbor/bx998-r3": bx998_r3,
    "harbor/px888-r4": px888_r4,
    "harbor/bx269-r4": bx269_r4,
    "harbor/bx454-r3": bx454_r3,
    "harbor/px420-r1": px420_r1,
    "harbor/ax841-r1": ax841_r1,
    "harbor/wx583-r2": wx583_r2,
    "harbor/bx831-r3": bx831_r3,
    "harbor/hx370-r4": hx370_r4,
    "harbor/px470-r1": px470_r1,
    "harbor/hx68-r3": hx68_r3,
    "harbor/wx238-r1": wx238_r1,
    "harbor/bx841-r2": bx841_r2,
    "harbor/px388-r2": px388_r2,
    "harbor/hx320-r4": hx320_r4,
    "harbor/ax700-r2": ax700_r2,
    "harbor/px227-r2": px227_r2,
    "harbor/bx360-r4": bx360_r4,
    "harbor/hx922-r4": hx922_r4,
    "harbor/tx860-r4": tx860_r4,
    "harbor/ax847-r4": ax847_r4,
    "harbor/ax197-r3": ax197_r3,
    "harbor/ax221-r2": ax221_r2,
    "harbor/bx307-r3": bx307_r3,
    "harbor/bx490-r2": bx490_r2,
    "harbor/hx729-r2": hx729_r2,
    "harbor/bx799-r1": bx799_r1,
    "harbor/hx149-r2": hx149_r2,
    "harbor/bx654-r2": bx654_r2,
    "harbor/wx849-r3": wx849_r3,
    "harbor/wx301-r1": wx301_r1,
    "harbor/hx454-r3": hx454_r3,
    "harbor/wx586-r3": wx586_r3,
    "harbor/wx585-r3": wx585_r3,
    "harbor/bx703-r1": bx703_r1,
    "harbor/ax767-r3": ax767_r3,
    "harbor/bx301-r3": bx301_r3,
    "harbor/px427-r3": px427_r3,
    "harbor/wx482-r2": wx482_r2,
    "harbor/ax779-r1": ax779_r1,
    "harbor/hx774-r2": hx774_r2,
    "harbor/ax682-r1": ax682_r1,
    "harbor/tx149-r4": tx149_r4,
    "harbor/tx873-r3": tx873_r3,
    "harbor/hx680-r1": hx680_r1,
    "harbor/tx881-r2": tx881_r2,
    "harbor/hx672-r1": hx672_r1,
    "harbor/px66-r4": px66_r4,
    "harbor/hx684-r1": hx684_r1,
    "harbor/bx991-r2": bx991_r2,
    "harbor/ax449-r1": ax449_r1,
    "harbor/px941-r2": px941_r2,
    "harbor/bx344-r4": bx344_r4,
    "harbor/bx94-r2": bx94_r2,
    "harbor/tx422-r2": tx422_r2,
    "harbor/ax880-r4": ax880_r4,
    "harbor/ax569-r2": ax569_r2,
    "harbor/hx209-r4": hx209_r4,
    "harbor/px919-r3": px919_r3,
    "harbor/tx872-r4": tx872_r4,
    "harbor/wx735-r4": wx735_r4,
    "harbor/wx924-r2": wx924_r2,
    "harbor/bx666-r4": bx666_r4,
    "harbor/tx200-r2": tx200_r2,
    "harbor/wx600-r3": wx600_r3,
    "harbor/ax804-r2": ax804_r2,
    "harbor/ax58-r2": ax58_r2,
    "harbor/wx263-r4": wx263_r4,
    "harbor/wx405-r1": wx405_r1,
    "harbor/px331-r3": px331_r3,
    "harbor/px380-r1": px380_r1,
    "harbor/ax369-r3": ax369_r3,
    "harbor/hx643-r2": hx643_r2,
    "harbor/hx663-r4": hx663_r4,
    "harbor/ax278-r2": ax278_r2,
    "harbor/px447-r2": px447_r2,
    "harbor/ax403-r3": ax403_r3,
    "harbor/bx943-r3": bx943_r3,
    "harbor/px813-r2": px813_r2,
    "harbor/bx903-r4": bx903_r4,
    "harbor/ax962-r2": ax962_r2,
    "harbor/wx479-r2": wx479_r2,
    "harbor/hx73-r3": hx73_r3,
    "harbor/px872-r1": px872_r1,
    "harbor/tx112-r1": tx112_r1,
    "harbor/tx92-r1": tx92_r1,
    "harbor/tx296-r2": tx296_r2,
    "harbor/wx292-r1": wx292_r1,
    "harbor/ax551-r2": ax551_r2,
    "harbor/px319-r1": px319_r1,
    "harbor/px124-r1": px124_r1,
    "harbor/px386-r3": px386_r3,
    "harbor/ax8-r2": ax8_r2,
    "harbor/ax499-r3": ax499_r3,
    "harbor/bx135-r1": bx135_r1,
    "harbor/hx177-r1": hx177_r1,
    "harbor/ax291-r1": ax291_r1,
    "harbor/tx107-r3": tx107_r3,
    "harbor/wx60-r2": wx60_r2,
    "harbor/bx380-r1": bx380_r1,
    "harbor/wx910-r3": wx910_r3,
    "harbor/ax515-r4": ax515_r4,
    "harbor/wx363-r1": wx363_r1,
    "harbor/bx462-r1": bx462_r1,
    "harbor/ax717-r2": ax717_r2,
    "harbor/hx707-r3": hx707_r3,
    "harbor/hx837-r1": hx837_r1,
    "harbor/hx604-r2": hx604_r2,
    "harbor/hx590-r3": hx590_r3,
    "harbor/ax335-r3": ax335_r3,
    "harbor/tx890-r2": tx890_r2,
    "harbor/px565-r4": px565_r4,
    "harbor/bx850-r2": bx850_r2,
    "harbor/hx512-r2": hx512_r2,
    "harbor/tx315-r4": tx315_r4,
    "harbor/tx455-r3": tx455_r3,
    "harbor/hx616-r1": hx616_r1,
    "harbor/ax186-r4": ax186_r4,
    "harbor/tx379-r2": tx379_r2,
    "harbor/hx589-r4": hx589_r4,
    "harbor/px502-r4": px502_r4,
    "harbor/bx992-r4": bx992_r4,
    "harbor/px605-r1": px605_r1,
    "harbor/hx317-r4": hx317_r4,
    "harbor/bx844-r1": bx844_r1,
    "harbor/tx293-r4": tx293_r4,
    "harbor/bx713-r3": bx713_r3,
    "harbor/hx829-r1": hx829_r1,
    "harbor/px899-r3": px899_r3,
    "harbor/hx614-r2": hx614_r2,
    "harbor/ax323-r3": ax323_r3,
    "harbor/hx359-r1": hx359_r1,
    "harbor/tx777-r4": tx777_r4,
    "harbor/wx399-r4": wx399_r4,
    "harbor/wx471-r3": wx471_r3,
    "harbor/hx499-r4": hx499_r4,
    "harbor/wx734-r4": wx734_r4,
    "harbor/ax17-r2": ax17_r2,
    "harbor/bx586-r2": bx586_r2,
    "harbor/tx225-r3": tx225_r3,
    "harbor/tx478-r3": tx478_r3,
    "harbor/px563-r3": px563_r3,
    "harbor/px27-r1": px27_r1,
    "harbor/wx198-r1": wx198_r1,
    "harbor/tx313-r3": tx313_r3,
    "harbor/px877-r1": px877_r1,
    "harbor/bx634-r3": bx634_r3,
    "harbor/px960-r2": px960_r2,
    "harbor/wx15-r2": wx15_r2,
    "harbor/px809-r1": px809_r1,
    "harbor/ax843-r2": ax843_r2,
    "harbor/px349-r2": px349_r2,
    "harbor/wx385-r4": wx385_r4,
    "harbor/ax86-r3": ax86_r3,
    "harbor/bx25-r1": bx25_r1,
    "harbor/ax582-r1": ax582_r1,
    "harbor/hx601-r1": hx601_r1,
    "harbor/wx438-r4": wx438_r4,
    "harbor/px964-r3": px964_r3,
    "harbor/px27-r3": px27_r3,
    "harbor/ax904-r1": ax904_r1,
    "harbor/hx211-r2": hx211_r2,
    "harbor/tx534-r2": tx534_r2,
    "harbor/hx575-r3": hx575_r3,
    "harbor/px687-r2": px687_r2,
    "harbor/px617-r3": px617_r3,
    "harbor/ax545-r4": ax545_r4,
    "harbor/px495-r4": px495_r4,
    "harbor/wx322-r4": wx322_r4,
    "harbor/px339-r3": px339_r3,
    "harbor/ax233-r1": ax233_r1,
    "harbor/hx600-r4": hx600_r4,
    "harbor/bx100-r3": bx100_r3,
    "harbor/wx545-r1": wx545_r1,
    "harbor/tx458-r3": tx458_r3,
    "harbor/ax735-r4": ax735_r4,
    "harbor/tx251-r1": tx251_r1,
    "harbor/px389-r4": px389_r4,
    "harbor/tx701-r4": tx701_r4,
    "harbor/ax837-r2": ax837_r2,
    "harbor/px282-r2": px282_r2,
    "harbor/px589-r2": px589_r2,
    "harbor/wx558-r2": wx558_r2,
    "harbor/tx243-r1": tx243_r1,
    "harbor/ax714-r1": ax714_r1,
    "harbor/px225-r1": px225_r1,
    "harbor/tx639-r2": tx639_r2,
    "harbor/wx121-r2": wx121_r2,
    "harbor/bx5-r1": bx5_r1,
    "harbor/px6-r4": px6_r4,
    "harbor/hx617-r4": hx617_r4,
    "harbor/px432-r3": px432_r3,
    "harbor/px712-r4": px712_r4,
    "harbor/tx846-r3": tx846_r3,
    "harbor/tx464-r3": tx464_r3,
    "harbor/bx269-r1": bx269_r1,
    "harbor/wx658-r1": wx658_r1,
    "harbor/ax211-r2": ax211_r2,
    "harbor/ax930-r2": ax930_r2,
    "harbor/px261-r2": px261_r2,
    "harbor/hx728-r2": hx728_r2,
    "harbor/ax402-r4": ax402_r4,
    "harbor/px310-r2": px310_r2,
    "harbor/hx636-r2": hx636_r2,
    "harbor/hx197-r2": hx197_r2,
    "harbor/px979-r4": px979_r4,
    "harbor/bx839-r2": bx839_r2,
    "harbor/px638-r4": px638_r4,
    "harbor/wx455-r1": wx455_r1,
    "harbor/px948-r3": px948_r3,
    "harbor/bx411-r3": bx411_r3,
    "harbor/hx206-r3": hx206_r3,
    "harbor/tx415-r3": tx415_r3,
    "harbor/bx673-r4": bx673_r4,
    "harbor/hx774-r3": hx774_r3,
    "harbor/tx227-r1": tx227_r1,
    "harbor/hx617-r3": hx617_r3,
    "harbor/px149-r1": px149_r1,
    "harbor/wx838-r3": wx838_r3,
    "harbor/wx353-r1": wx353_r1,
    "harbor/bx209-r4": bx209_r4,
    "harbor/wx21-r4": wx21_r4,
    "harbor/px519-r1": px519_r1,
    "harbor/px489-r2": px489_r2,
    "harbor/px435-r4": px435_r4,
    "harbor/px395-r2": px395_r2,
    "harbor/tx492-r2": tx492_r2,
    "harbor/px86-r1": px86_r1,
    "harbor/hx516-r2": hx516_r2,
    "harbor/bx878-r3": bx878_r3,
    "harbor/bx315-r4": bx315_r4,
    "harbor/hx510-r3": hx510_r3,
    "harbor/wx268-r3": wx268_r3,
    "harbor/tx643-r2": tx643_r2,
    "harbor/wx830-r3": wx830_r3,
    "harbor/hx684-r3": hx684_r3,
    "harbor/bx553-r3": bx553_r3,
    "harbor/hx628-r4": hx628_r4,
    "harbor/bx219-r1": bx219_r1,
    "harbor/wx812-r2": wx812_r2,
    "harbor/tx735-r1": tx735_r1,
    "harbor/ax506-r1": ax506_r1,
    "harbor/px982-r3": px982_r3,
    "harbor/px67-r3": px67_r3,
    "harbor/bx631-r1": bx631_r1,
    "harbor/wx473-r1": wx473_r1,
    "harbor/tx520-r4": tx520_r4,
    "harbor/wx532-r4": wx532_r4,
    "harbor/bx589-r1": bx589_r1,
    "harbor/px153-r2": px153_r2,
    "harbor/tx892-r2": tx892_r2,
    "harbor/wx190-r4": wx190_r4,
    "harbor/tx745-r2": tx745_r2,
    "harbor/wx804-r2": wx804_r2,
    "harbor/wx710-r2": wx710_r2,
    "harbor/tx974-r3": tx974_r3,
    "harbor/bx851-r4": bx851_r4,
    "harbor/ax74-r4": ax74_r4,
    "harbor/bx965-r3": bx965_r3,
    "harbor/wx308-r2": wx308_r2,
    "harbor/wx530-r2": wx530_r2,
    "harbor/tx896-r1": tx896_r1,
    "harbor/tx844-r1": tx844_r1,
    "harbor/hx435-r4": hx435_r4,
    "harbor/ax988-r2": ax988_r2,
    "harbor/wx654-r4": wx654_r4,
    "harbor/bx804-r4": bx804_r4,
    "harbor/ax538-r2": ax538_r2,
    "harbor/wx416-r2": wx416_r2,
    "harbor/wx775-r4": wx775_r4,
    "harbor/tx949-r2": tx949_r2,
    "harbor/hx202-r3": hx202_r3,
    "harbor/bx694-r3": bx694_r3,
    "harbor/tx150-r2": tx150_r2,
    "harbor/bx534-r2": bx534_r2,
    "harbor/bx123-r2": bx123_r2,
    "harbor/bx537-r1": bx537_r1,
    "harbor/px567-r2": px567_r2,
    "harbor/bx679-r4": bx679_r4,
    "harbor/ax711-r3": ax711_r3,
    "harbor/ax767-r4": ax767_r4,
    "harbor/wx444-r2": wx444_r2,
    "harbor/wx80-r1": wx80_r1,
    "harbor/tx389-r2": tx389_r2,
    "harbor/ax218-r4": ax218_r4,
    "harbor/wx738-r4": wx738_r4,
    "harbor/hx309-r4": hx309_r4,
    "harbor/px11-r4": px11_r4,
    "harbor/bx752-r2": bx752_r2,
    "harbor/tx456-r2": tx456_r2,
    "harbor/ax997-r4": ax997_r4,
    "harbor/tx955-r2": tx955_r2,
    "harbor/wx639-r1": wx639_r1,
    "harbor/ax241-r1": ax241_r1,
    "harbor/px864-r2": px864_r2,
    "harbor/hx873-r4": hx873_r4,
    "harbor/ax33-r2": ax33_r2,
    "harbor/tx74-r2": tx74_r2,
    "harbor/hx771-r1": hx771_r1,
    "harbor/bx63-r2": bx63_r2,
    "harbor/hx456-r3": hx456_r3,
    "harbor/tx9-r4": tx9_r4,
    "harbor/hx64-r4": hx64_r4,
    "harbor/bx157-r4": bx157_r4,
    "harbor/hx753-r1": hx753_r1,
    "harbor/ax749-r1": ax749_r1,
    "harbor/hx319-r2": hx319_r2,
    "harbor/wx887-r1": wx887_r1,
    "harbor/wx846-r1": wx846_r1,
    "harbor/wx837-r4": wx837_r4,
    "harbor/bx581-r1": bx581_r1,
    "harbor/wx903-r3": wx903_r3,
    "harbor/hx198-r4": hx198_r4,
    "harbor/wx61-r1": wx61_r1,
    "harbor/wx935-r3": wx935_r3,
    "harbor/wx933-r2": wx933_r2,
    "harbor/ax933-r1": ax933_r1,
    "harbor/wx559-r1": wx559_r1,
    "harbor/bx534-r1": bx534_r1,
    "harbor/wx815-r4": wx815_r4,
    "harbor/bx141-r1": bx141_r1,
    "harbor/ax346-r1": ax346_r1,
    "harbor/px581-r3": px581_r3,
    "harbor/tx579-r4": tx579_r4,
    "harbor/tx82-r3": tx82_r3,
    "harbor/px886-r3": px886_r3,
    "harbor/tx807-r2": tx807_r2,
    "harbor/wx889-r1": wx889_r1,
    "harbor/ax141-r2": ax141_r2,
    "harbor/tx378-r1": tx378_r1,
    "harbor/tx717-r2": tx717_r2,
    "harbor/px173-r3": px173_r3,
    "harbor/hx768-r2": hx768_r2,
    "harbor/ax222-r2": ax222_r2,
    "harbor/bx850-r1": bx850_r1,
    "harbor/bx857-r1": bx857_r1,
    "harbor/bx793-r1": bx793_r1,
    "harbor/hx936-r1": hx936_r1,
    "harbor/wx624-r1": wx624_r1,
    "harbor/ax274-r2": ax274_r2,
    "harbor/hx385-r2": hx385_r2,
    "harbor/px669-r4": px669_r4,
    "harbor/ax605-r2": ax605_r2,
    "harbor/wx860-r4": wx860_r4,
    "harbor/hx926-r1": hx926_r1,
    "harbor/px722-r4": px722_r4,
    "harbor/ax112-r3": ax112_r3,
    "harbor/bx913-r2": bx913_r2,
    "harbor/bx734-r3": bx734_r3,
    "harbor/bx12-r2": bx12_r2,
    "harbor/tx830-r4": tx830_r4,
    "harbor/px299-r1": px299_r1,
    "harbor/px212-r1": px212_r1,
    "harbor/tx63-r1": tx63_r1,
    "harbor/bx927-r1": bx927_r1,
    "harbor/hx943-r3": hx943_r3,
    "harbor/hx570-r2": hx570_r2,
    "harbor/wx189-r4": wx189_r4,
    "harbor/px320-r3": px320_r3,
    "harbor/hx603-r4": hx603_r4,
    "harbor/ax727-r1": ax727_r1,
    "harbor/ax526-r2": ax526_r2,
    "harbor/hx321-r1": hx321_r1,
    "harbor/bx767-r3": bx767_r3,
    "harbor/tx690-r1": tx690_r1,
    "harbor/ax461-r4": ax461_r4,
    "harbor/bx223-r1": bx223_r1,
    "harbor/wx318-r4": wx318_r4,
    "harbor/wx746-r2": wx746_r2,
    "harbor/bx457-r1": bx457_r1,
    "harbor/px850-r3": px850_r3,
    "harbor/wx582-r4": wx582_r4,
    "harbor/hx716-r3": hx716_r3,
    "harbor/tx665-r2": tx665_r2,
    "harbor/tx144-r1": tx144_r1,
    "harbor/bx703-r3": bx703_r3,
    "harbor/wx289-r3": wx289_r3,
    "harbor/px784-r4": px784_r4,
    "harbor/hx145-r3": hx145_r3,
    "harbor/ax553-r4": ax553_r4,
    "harbor/px738-r2": px738_r2,
    "harbor/px674-r3": px674_r3,
    "harbor/tx242-r2": tx242_r2,
    "harbor/bx741-r1": bx741_r1,
    "harbor/ax7-r2": ax7_r2,
    "harbor/px380-r4": px380_r4,
    "harbor/tx234-r2": tx234_r2,
    "harbor/ax436-r4": ax436_r4,
    "harbor/tx463-r3": tx463_r3,
    "harbor/hx659-r4": hx659_r4,
    "harbor/px364-r3": px364_r3,
    "harbor/bx144-r2": bx144_r2,
    "harbor/ax703-r3": ax703_r3,
    "harbor/ax381-r1": ax381_r1,
    "harbor/ax561-r1": ax561_r1,
    "harbor/ax271-r4": ax271_r4,
    "harbor/hx464-r1": hx464_r1,
    "harbor/bx38-r2": bx38_r2,
    "harbor/hx300-r4": hx300_r4,
    "harbor/px174-r1": px174_r1,
    "harbor/hx169-r2": hx169_r2,
    "harbor/hx355-r1": hx355_r1,
    "harbor/px852-r4": px852_r4,
    "harbor/px620-r1": px620_r1,
    "harbor/tx618-r2": tx618_r2,
    "harbor/bx760-r2": bx760_r2,
    "harbor/bx759-r3": bx759_r3,
    "harbor/wx46-r3": wx46_r3,
    "harbor/tx422-r3": tx422_r3,
    "harbor/px590-r4": px590_r4,
    "harbor/ax922-r3": ax922_r3,
    "harbor/bx279-r3": bx279_r3,
    "harbor/hx553-r2": hx553_r2,
    "harbor/px988-r1": px988_r1,
    "harbor/px947-r3": px947_r3,
    "harbor/hx183-r2": hx183_r2,
    "harbor/hx834-r2": hx834_r2,
    "harbor/tx32-r3": tx32_r3,
    "harbor/wx106-r1": wx106_r1,
    "harbor/hx489-r4": hx489_r4,
    "harbor/tx908-r1": tx908_r1,
    "harbor/tx359-r4": tx359_r4,
    "harbor/tx713-r4": tx713_r4,
    "harbor/wx149-r3": wx149_r3,
    "harbor/wx148-r2": wx148_r2,
    "harbor/tx387-r3": tx387_r3,
    "harbor/px531-r4": px531_r4,
    "harbor/tx594-r4": tx594_r4,
    "harbor/bx565-r3": bx565_r3,
    "harbor/ax530-r1": ax530_r1,
    "harbor/hx511-r3": hx511_r3,
    "harbor/hx494-r2": hx494_r2,
    "harbor/px824-r1": px824_r1,
    "harbor/bx62-r2": bx62_r2,
    "harbor/px459-r3": px459_r3,
    "harbor/tx814-r4": tx814_r4,
    "harbor/ax376-r2": ax376_r2,
    "harbor/wx684-r3": wx684_r3,
    "harbor/px795-r2": px795_r2,
    "harbor/wx728-r4": wx728_r4,
    "harbor/ax531-r1": ax531_r1,
    "harbor/tx833-r3": tx833_r3,
    "harbor/wx15-r3": wx15_r3,
    "harbor/tx625-r2": tx625_r2,
    "harbor/tx35-r2": tx35_r2,
    "harbor/px456-r4": px456_r4,
    "harbor/bx564-r2": bx564_r2,
    "harbor/wx613-r3": wx613_r3,
    "harbor/hx281-r4": hx281_r4,
    "harbor/wx488-r3": wx488_r3,
    "harbor/hx308-r4": hx308_r4,
    "harbor/tx38-r3": tx38_r3,
    "harbor/bx359-r4": bx359_r4,
    "harbor/tx482-r1": tx482_r1,
    "harbor/hx749-r1": hx749_r1,
    "harbor/ax557-r4": ax557_r4,
    "harbor/wx734-r3": wx734_r3,
    "harbor/hx90-r4": hx90_r4,
    "harbor/bx588-r3": bx588_r3,
    "harbor/tx182-r3": tx182_r3,
    "harbor/hx419-r1": hx419_r1,
    "harbor/wx584-r1": wx584_r1,
    "harbor/hx130-r2": hx130_r2,
    "harbor/wx736-r1": wx736_r1,
    "harbor/bx928-r1": bx928_r1,
    "harbor/tx359-r3": tx359_r3,
    "harbor/px969-r2": px969_r2,
    "harbor/wx945-r3": wx945_r3,
    "harbor/px430-r3": px430_r3,
    "harbor/hx496-r1": hx496_r1,
    "harbor/ax525-r2": ax525_r2,
    "harbor/bx800-r1": bx800_r1,
    "harbor/wx91-r4": wx91_r4,
    "harbor/ax629-r2": ax629_r2,
    "harbor/wx613-r2": wx613_r2,
    "harbor/ax77-r1": ax77_r1,
    "harbor/ax195-r2": ax195_r2,
    "harbor/hx737-r3": hx737_r3,
    "harbor/wx101-r1": wx101_r1,
    "harbor/wx591-r4": wx591_r4,
    "harbor/tx922-r1": tx922_r1,
    "harbor/hx87-r3": hx87_r3,
    "harbor/tx969-r1": tx969_r1,
    "harbor/hx917-r3": hx917_r3,
    "harbor/wx41-r3": wx41_r3,
    "harbor/wx879-r3": wx879_r3,
    "harbor/px91-r1": px91_r1,
    "harbor/bx442-r1": bx442_r1,
    "harbor/tx890-r3": tx890_r3,
    "harbor/hx415-r2": hx415_r2,
    "harbor/bx556-r3": bx556_r3,
    "harbor/tx735-r2": tx735_r2,
    "harbor/px488-r4": px488_r4,
    "harbor/ax547-r2": ax547_r2,
    "harbor/tx567-r3": tx567_r3,
    "harbor/hx725-r1": hx725_r1,
    "harbor/bx518-r4": bx518_r4,
    "harbor/ax258-r4": ax258_r4,
    "harbor/wx708-r2": wx708_r2,
    "harbor/wx470-r1": wx470_r1,
    "harbor/tx114-r2": tx114_r2,
    "harbor/ax814-r3": ax814_r3,
    "harbor/ax888-r1": ax888_r1,
    "harbor/wx683-r1": wx683_r1,
    "harbor/ax646-r2": ax646_r2,
    "harbor/px922-r2": px922_r2,
    "harbor/hx254-r3": hx254_r3,
    "harbor/px984-r1": px984_r1,
    "harbor/tx763-r2": tx763_r2,
    "harbor/bx87-r2": bx87_r2,
    "harbor/tx814-r3": tx814_r3,
    "harbor/tx273-r4": tx273_r4,
    "harbor/ax363-r2": ax363_r2,
    "harbor/bx769-r3": bx769_r3,
    "harbor/bx361-r1": bx361_r1,
    "harbor/hx933-r3": hx933_r3,
    "harbor/hx44-r2": hx44_r2,
    "harbor/ax739-r2": ax739_r2,
    "harbor/hx499-r1": hx499_r1,
    "harbor/px93-r1": px93_r1,
    "harbor/hx55-r4": hx55_r4,
    "harbor/tx350-r3": tx350_r3,
    "harbor/tx998-r1": tx998_r1,
    "harbor/hx114-r1": hx114_r1,
    "harbor/hx671-r3": hx671_r3,
    "harbor/tx658-r1": tx658_r1,
    "harbor/hx340-r4": hx340_r4,
    "harbor/hx694-r4": hx694_r4,
    "harbor/ax119-r1": ax119_r1,
    "harbor/px21-r2": px21_r2,
    "harbor/px844-r4": px844_r4,
    "harbor/ax807-r1": ax807_r1,
    "harbor/hx477-r4": hx477_r4,
    "harbor/wx445-r2": wx445_r2,
    "harbor/bx697-r3": bx697_r3,
    "harbor/ax301-r3": ax301_r3,
    "harbor/ax974-r3": ax974_r3,
    "harbor/px248-r2": px248_r2,
    "harbor/px18-r1": px18_r1,
    "harbor/tx885-r3": tx885_r3,
    "harbor/tx19-r4": tx19_r4,
    "harbor/wx964-r1": wx964_r1,
    "harbor/ax642-r2": ax642_r2,
    "harbor/bx953-r1": bx953_r1,
    "harbor/px822-r4": px822_r4,
    "harbor/bx275-r1": bx275_r1,
    "harbor/ax209-r2": ax209_r2,
    "harbor/tx921-r2": tx921_r2,
    "harbor/px718-r2": px718_r2,
    "harbor/bx638-r4": bx638_r4,
    "harbor/bx642-r3": bx642_r3,
    "harbor/hx165-r3": hx165_r3,
    "harbor/px870-r3": px870_r3,
    "harbor/bx191-r3": bx191_r3,
    "harbor/tx13-r4": tx13_r4,
    "harbor/tx270-r2": tx270_r2,
    "harbor/ax266-r3": ax266_r3,
    "harbor/wx251-r2": wx251_r2,
    "harbor/wx568-r1": wx568_r1,
    "harbor/ax553-r3": ax553_r3,
    "harbor/wx162-r2": wx162_r2,
    "harbor/wx776-r4": wx776_r4,
    "harbor/bx611-r2": bx611_r2,
    "harbor/tx330-r3": tx330_r3,
    "harbor/tx948-r1": tx948_r1,
    "harbor/wx568-r2": wx568_r2,
    "harbor/bx277-r3": bx277_r3,
    "harbor/px356-r2": px356_r2,
    "harbor/tx704-r3": tx704_r3,
    "harbor/ax554-r2": ax554_r2,
    "harbor/ax247-r1": ax247_r1,
    "harbor/bx848-r4": bx848_r4,
    "harbor/tx967-r1": tx967_r1,
    "harbor/tx687-r2": tx687_r2,
    "harbor/ax738-r2": ax738_r2,
    "harbor/hx492-r4": hx492_r4,
    "harbor/tx31-r4": tx31_r4,
    "harbor/wx532-r2": wx532_r2,
    "harbor/bx205-r1": bx205_r1,
    "harbor/tx418-r2": tx418_r2,
    "harbor/ax905-r1": ax905_r1,
    "harbor/hx810-r3": hx810_r3,
    "harbor/bx133-r1": bx133_r1,
    "harbor/px559-r1": px559_r1,
    "harbor/px279-r2": px279_r2,
    "harbor/bx643-r2": bx643_r2,
    "harbor/tx503-r1": tx503_r1,
    "harbor/wx247-r3": wx247_r3,
    "harbor/hx613-r2": hx613_r2,
    "harbor/bx530-r4": bx530_r4,
    "harbor/tx470-r2": tx470_r2,
    "harbor/px277-r1": px277_r1,
    "harbor/bx3-r3": bx3_r3,
    "harbor/ax769-r4": ax769_r4,
    "harbor/hx459-r1": hx459_r1,
    "harbor/bx861-r1": bx861_r1,
    "harbor/wx310-r1": wx310_r1,
    "harbor/ax918-r2": ax918_r2,
    "harbor/tx700-r3": tx700_r3,
    "harbor/ax956-r4": ax956_r4,
    "harbor/tx886-r1": tx886_r1,
    "harbor/hx960-r4": hx960_r4,
    "harbor/wx907-r1": wx907_r1,
    "harbor/bx171-r3": bx171_r3,
    "harbor/bx823-r3": bx823_r3,
    "harbor/tx83-r3": tx83_r3,
    "harbor/px618-r4": px618_r4,
    "harbor/bx144-r1": bx144_r1,
    "harbor/wx343-r1": wx343_r1,
    "harbor/bx598-r4": bx598_r4,
    "harbor/bx176-r3": bx176_r3,
    "harbor/px7-r2": px7_r2,
    "harbor/bx559-r2": bx559_r2,
    "harbor/tx308-r1": tx308_r1,
}
