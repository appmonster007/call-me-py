"""Calibration adapters for Kelvin sensors.

Each adapter applies the vendor's gain and offset, then clamps the value to the range the
sensor is specified for. Models are looked up by ``"kelvin/<model>"``.
"""
from __future__ import annotations

from ...core import pipe
from ...models import Reading
from ..helpers import Adapter, bounded, scaled, shifted


def ax857_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, -0.59), lambda r: bounded(r, -39.3, 94.6))


def tx798_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, -0.42), lambda r: bounded(r, -20.3, 105.5))


def wx119_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, -0.05), lambda r: bounded(r, -39.5, 87.6))


def hx276_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, -0.0), lambda r: bounded(r, -46.2, 106.0))


def tx781_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, -0.12), lambda r: bounded(r, -20.2, 88.1))


def wx232_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, -0.36), lambda r: bounded(r, -51.5, 108.7))


def hx141_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, 0.11), lambda r: bounded(r, -42.7, 95.9))


def wx309_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, 0.06), lambda r: bounded(r, -44.6, 88.8))


def px281_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, 0.24), lambda r: bounded(r, -48.9, 112.8))


def bx420_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, 0.0), lambda r: bounded(r, -52.7, 116.9))


def hx629_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0032), lambda r: shifted(r, 0.38), lambda r: bounded(r, -29.2, 98.9))


def bx703_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.19), lambda r: bounded(r, -29.5, 111.5))


def tx627_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, 0.56), lambda r: bounded(r, -33.6, 102.0))


def hx48_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, 0.45), lambda r: bounded(r, -44.3, 90.4))


def px820_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, -0.15), lambda r: bounded(r, -51.2, 91.2))


def px227_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, -0.58), lambda r: bounded(r, -42.9, 82.2))


def px933_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, 0.53), lambda r: bounded(r, -47.4, 100.7))


def bx497_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9864), lambda r: shifted(r, 0.56), lambda r: bounded(r, -56.8, 91.5))


def hx862_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.24), lambda r: bounded(r, -32.9, 117.9))


def ax692_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, 0.08), lambda r: bounded(r, -39.1, 98.2))


def px260_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, 0.53), lambda r: bounded(r, -59.2, 110.8))


def wx899_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, 0.3), lambda r: bounded(r, -48.4, 93.1))


def hx74_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.48), lambda r: bounded(r, -51.5, 115.3))


def px780_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, -0.14), lambda r: bounded(r, -45.8, 116.1))


def wx973_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.33), lambda r: bounded(r, -31.7, 97.2))


def px122_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, -0.56), lambda r: bounded(r, -34.2, 114.6))


def bx129_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, 0.3), lambda r: bounded(r, -27.6, 98.9))


def hx391_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, 0.2), lambda r: bounded(r, -46.8, 119.6))


def hx754_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, -0.54), lambda r: bounded(r, -54.4, 95.0))


def hx802_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, 0.25), lambda r: bounded(r, -54.7, 115.4))


def hx329_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, 0.27), lambda r: bounded(r, -43.4, 80.1))


def wx235_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, 0.4), lambda r: bounded(r, -43.4, 111.0))


def hx223_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0064), lambda r: shifted(r, -0.45), lambda r: bounded(r, -54.0, 105.6))


def bx913_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0021), lambda r: shifted(r, 0.05), lambda r: bounded(r, -24.9, 105.5))


def hx393_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0077), lambda r: shifted(r, -0.35), lambda r: bounded(r, -46.5, 101.0))


def wx472_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, -0.03), lambda r: bounded(r, -21.5, 95.7))


def bx98_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, 0.15), lambda r: bounded(r, -31.5, 87.9))


def ax467_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, 0.55), lambda r: bounded(r, -38.0, 88.5))


def ax541_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, -0.12), lambda r: bounded(r, -31.9, 91.1))


def hx220_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9963), lambda r: shifted(r, 0.49), lambda r: bounded(r, -37.6, 94.8))


def tx792_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, 0.38), lambda r: bounded(r, -52.0, 107.8))


def bx690_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, -0.22), lambda r: bounded(r, -34.5, 107.2))


def ax690_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, 0.22), lambda r: bounded(r, -51.7, 107.3))


def hx583_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, -0.57), lambda r: bounded(r, -44.4, 97.2))


def px861_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, -0.08), lambda r: bounded(r, -33.2, 119.0))


def hx218_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, -0.2), lambda r: bounded(r, -29.1, 112.7))


def hx154_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, 0.28), lambda r: bounded(r, -45.9, 100.0))


def hx964_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9915), lambda r: shifted(r, 0.52), lambda r: bounded(r, -43.9, 101.3))


def hx574_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, 0.22), lambda r: bounded(r, -43.4, 99.8))


def bx28_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, 0.59), lambda r: bounded(r, -45.1, 89.8))


def bx354_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9991), lambda r: shifted(r, 0.59), lambda r: bounded(r, -29.1, 97.2))


def bx971_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, 0.47), lambda r: bounded(r, -35.7, 89.7))


def bx153_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, 0.59), lambda r: bounded(r, -28.3, 104.0))


def wx647_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.34), lambda r: bounded(r, -37.4, 109.3))


def ax174_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, -0.44), lambda r: bounded(r, -35.7, 85.0))


def hx651_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, 0.02), lambda r: bounded(r, -44.9, 83.0))


def px118_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, 0.45), lambda r: bounded(r, -43.9, 118.6))


def wx88_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.52), lambda r: bounded(r, -46.0, 110.4))


def bx657_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, -0.31), lambda r: bounded(r, -21.5, 108.6))


def tx314_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, -0.5), lambda r: bounded(r, -33.1, 95.2))


def hx877_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, -0.08), lambda r: bounded(r, -27.2, 111.1))


def wx311_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, -0.45), lambda r: bounded(r, -26.7, 88.3))


def tx443_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.46), lambda r: bounded(r, -20.3, 99.8))


def tx339_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, 0.23), lambda r: bounded(r, -30.5, 103.3))


def wx106_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, -0.27), lambda r: bounded(r, -23.5, 81.7))


def px729_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, -0.17), lambda r: bounded(r, -28.8, 112.2))


def bx126_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, 0.03), lambda r: bounded(r, -45.2, 107.9))


def bx746_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, 0.35), lambda r: bounded(r, -25.6, 83.6))


def bx812_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, -0.18), lambda r: bounded(r, -51.5, 93.3))


def tx556_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, 0.55), lambda r: bounded(r, -27.0, 107.5))


def tx330_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, -0.31), lambda r: bounded(r, -28.5, 80.6))


def ax580_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0024), lambda r: shifted(r, 0.0), lambda r: bounded(r, -57.4, 91.0))


def wx293_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, 0.26), lambda r: bounded(r, -35.9, 107.1))


def ax662_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0139), lambda r: shifted(r, -0.59), lambda r: bounded(r, -26.7, 102.5))


def bx137_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.5), lambda r: bounded(r, -43.1, 111.9))


def tx461_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.23), lambda r: bounded(r, -26.6, 118.7))


def hx666_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, -0.11), lambda r: bounded(r, -48.2, 95.6))


def wx204_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, -0.17), lambda r: bounded(r, -48.2, 91.2))


def ax298_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, -0.53), lambda r: bounded(r, -38.0, 83.7))


def bx970_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, -0.58), lambda r: bounded(r, -21.5, 115.5))


def bx602_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, -0.0), lambda r: bounded(r, -38.4, 113.0))


def wx844_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, 0.4), lambda r: bounded(r, -50.5, 96.6))


def ax438_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, -0.54), lambda r: bounded(r, -52.4, 93.2))


def tx898_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, -0.13), lambda r: bounded(r, -31.0, 108.5))


def bx54_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, 0.38), lambda r: bounded(r, -47.4, 110.8))


def bx40_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, -0.34), lambda r: bounded(r, -37.6, 86.7))


def ax914_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, 0.43), lambda r: bounded(r, -44.6, 98.6))


def tx319_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, 0.08), lambda r: bounded(r, -50.7, 91.6))


def ax228_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9938), lambda r: shifted(r, 0.36), lambda r: bounded(r, -53.5, 101.5))


def wx232_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, 0.49), lambda r: bounded(r, -21.7, 85.4))


def ax872_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, -0.31), lambda r: bounded(r, -21.3, 107.0))


def bx804_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, 0.19), lambda r: bounded(r, -33.2, 91.5))


def tx81_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, -0.35), lambda r: bounded(r, -52.4, 91.1))


def hx74_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.49), lambda r: bounded(r, -54.2, 93.2))


def wx396_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, 0.14), lambda r: bounded(r, -48.1, 100.1))


def wx493_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, -0.38), lambda r: bounded(r, -32.4, 103.1))


def hx311_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, -0.19), lambda r: bounded(r, -50.9, 94.1))


def ax543_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, -0.46), lambda r: bounded(r, -25.0, 96.3))


def ax953_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, -0.07), lambda r: bounded(r, -34.4, 112.0))


def hx923_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, -0.22), lambda r: bounded(r, -59.2, 109.4))


def ax169_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, 0.17), lambda r: bounded(r, -37.3, 97.5))


def px184_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, 0.13), lambda r: bounded(r, -32.7, 85.5))


def tx780_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, 0.04), lambda r: bounded(r, -29.1, 98.4))


def px747_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, -0.13), lambda r: bounded(r, -35.6, 89.6))


def wx999_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, -0.15), lambda r: bounded(r, -51.1, 107.0))


def bx677_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, -0.55), lambda r: bounded(r, -54.4, 116.1))


def px520_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, -0.32), lambda r: bounded(r, -28.0, 95.6))


def tx200_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, -0.15), lambda r: bounded(r, -40.6, 109.1))


def tx250_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, 0.11), lambda r: bounded(r, -43.5, 97.4))


def hx908_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, -0.46), lambda r: bounded(r, -50.1, 109.2))


def bx422_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, 0.31), lambda r: bounded(r, -31.9, 106.5))


def px667_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, 0.45), lambda r: bounded(r, -33.0, 93.1))


def ax191_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, 0.24), lambda r: bounded(r, -25.8, 113.9))


def bx725_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, -0.4), lambda r: bounded(r, -54.3, 115.5))


def ax953_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, 0.51), lambda r: bounded(r, -53.3, 89.2))


def wx536_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, 0.12), lambda r: bounded(r, -41.9, 83.8))


def bx13_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, 0.37), lambda r: bounded(r, -39.4, 118.0))


def bx902_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, 0.4), lambda r: bounded(r, -24.4, 117.4))


def wx775_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, 0.57), lambda r: bounded(r, -31.2, 111.4))


def tx474_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, 0.48), lambda r: bounded(r, -38.6, 93.2))


def px666_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, 0.09), lambda r: bounded(r, -55.3, 88.4))


def wx484_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, -0.41), lambda r: bounded(r, -26.5, 102.3))


def hx92_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, 0.0), lambda r: bounded(r, -37.7, 87.8))


def ax52_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, 0.11), lambda r: bounded(r, -46.6, 114.2))


def hx622_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.47), lambda r: bounded(r, -39.7, 115.7))


def ax103_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, -0.23), lambda r: bounded(r, -22.2, 87.3))


def tx314_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, -0.22), lambda r: bounded(r, -31.0, 103.4))


def wx575_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, 0.37), lambda r: bounded(r, -56.8, 85.9))


def bx948_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, 0.35), lambda r: bounded(r, -34.8, 91.6))


def hx227_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, -0.56), lambda r: bounded(r, -38.9, 92.4))


def wx730_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, -0.17), lambda r: bounded(r, -51.3, 87.9))


def hx721_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, 0.2), lambda r: bounded(r, -29.4, 90.3))


def tx308_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, 0.56), lambda r: bounded(r, -54.4, 86.4))


def bx27_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, 0.02), lambda r: bounded(r, -25.8, 90.2))


def wx597_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, 0.49), lambda r: bounded(r, -44.8, 99.1))


def hx34_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, -0.47), lambda r: bounded(r, -33.3, 86.4))


def px216_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.35), lambda r: bounded(r, -50.7, 89.2))


def ax64_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0082), lambda r: shifted(r, -0.32), lambda r: bounded(r, -24.3, 116.4))


def wx935_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, 0.03), lambda r: bounded(r, -22.1, 88.7))


def wx850_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, -0.4), lambda r: bounded(r, -53.6, 95.4))


def wx757_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.015), lambda r: shifted(r, 0.38), lambda r: bounded(r, -39.9, 102.2))


def tx252_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, -0.17), lambda r: bounded(r, -53.1, 114.5))


def ax998_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0037), lambda r: shifted(r, -0.39), lambda r: bounded(r, -58.0, 86.1))


def hx875_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, 0.28), lambda r: bounded(r, -55.8, 108.2))


def bx106_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, 0.04), lambda r: bounded(r, -26.1, 80.7))


def ax595_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, -0.45), lambda r: bounded(r, -54.5, 108.1))


def px208_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, 0.56), lambda r: bounded(r, -49.7, 88.6))


def wx346_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0024), lambda r: shifted(r, -0.29), lambda r: bounded(r, -46.1, 83.7))


def px50_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, 0.27), lambda r: bounded(r, -48.1, 85.9))


def ax763_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, -0.08), lambda r: bounded(r, -20.3, 81.2))


def ax289_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.38), lambda r: bounded(r, -36.8, 110.0))


def tx874_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, 0.2), lambda r: bounded(r, -46.3, 87.3))


def bx195_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, 0.21), lambda r: bounded(r, -43.7, 105.4))


def hx547_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, 0.6), lambda r: bounded(r, -46.2, 105.4))


def tx893_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.52), lambda r: bounded(r, -36.2, 112.1))


def px931_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, 0.22), lambda r: bounded(r, -36.4, 91.0))


def wx163_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0037), lambda r: shifted(r, -0.07), lambda r: bounded(r, -40.2, 98.8))


def px691_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, -0.23), lambda r: bounded(r, -24.9, 97.9))


def hx534_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, 0.2), lambda r: bounded(r, -28.8, 80.2))


def bx168_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, -0.48), lambda r: bounded(r, -20.6, 83.4))


def hx617_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0062), lambda r: shifted(r, 0.2), lambda r: bounded(r, -38.3, 90.9))


def bx610_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.54), lambda r: bounded(r, -54.3, 114.8))


def ax907_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.42), lambda r: bounded(r, -29.6, 108.6))


def ax531_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, 0.5), lambda r: bounded(r, -34.6, 119.3))


def wx576_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, 0.39), lambda r: bounded(r, -27.4, 82.4))


def hx40_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, -0.12), lambda r: bounded(r, -33.1, 88.8))


def px854_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, -0.52), lambda r: bounded(r, -22.0, 112.6))


def wx972_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, 0.37), lambda r: bounded(r, -50.7, 109.8))


def wx41_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, 0.1), lambda r: bounded(r, -29.6, 109.6))


def tx837_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, 0.51), lambda r: bounded(r, -57.7, 93.4))


def tx59_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, 0.02), lambda r: bounded(r, -59.0, 107.9))


def hx392_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, 0.36), lambda r: bounded(r, -21.4, 99.2))


def px715_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, 0.37), lambda r: bounded(r, -56.7, 88.2))


def hx9_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, 0.2), lambda r: bounded(r, -59.4, 106.9))


def ax670_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, -0.25), lambda r: bounded(r, -52.1, 104.5))


def hx771_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, -0.52), lambda r: bounded(r, -42.1, 99.5))


def px452_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, 0.01), lambda r: bounded(r, -42.3, 106.5))


def hx515_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, 0.25), lambda r: bounded(r, -50.3, 99.8))


def tx608_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, -0.46), lambda r: bounded(r, -40.2, 110.7))


def bx317_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, 0.05), lambda r: bounded(r, -32.3, 111.8))


def bx355_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, -0.08), lambda r: bounded(r, -30.8, 97.5))


def px495_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, 0.56), lambda r: bounded(r, -37.6, 86.5))


def wx499_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, -0.36), lambda r: bounded(r, -52.9, 94.4))


def ax842_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, 0.04), lambda r: bounded(r, -32.7, 100.5))


def tx840_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.45), lambda r: bounded(r, -28.4, 115.0))


def wx646_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, -0.32), lambda r: bounded(r, -55.2, 92.0))


def ax965_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9995), lambda r: shifted(r, 0.59), lambda r: bounded(r, -46.6, 91.0))


def bx227_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, 0.47), lambda r: bounded(r, -32.3, 99.7))


def ax501_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, -0.47), lambda r: bounded(r, -32.3, 88.9))


def bx650_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, 0.46), lambda r: bounded(r, -48.6, 96.0))


def px402_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, 0.35), lambda r: bounded(r, -45.4, 116.7))


def px282_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, 0.28), lambda r: bounded(r, -26.8, 91.5))


def hx682_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, 0.56), lambda r: bounded(r, -35.7, 104.6))


def tx57_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, -0.06), lambda r: bounded(r, -45.5, 106.4))


def wx360_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0147), lambda r: shifted(r, 0.46), lambda r: bounded(r, -44.0, 84.0))


def ax422_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, 0.02), lambda r: bounded(r, -42.6, 106.3))


def wx113_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, 0.27), lambda r: bounded(r, -33.5, 89.6))


def tx184_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, -0.17), lambda r: bounded(r, -22.0, 101.8))


def px62_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, 0.41), lambda r: bounded(r, -43.4, 89.1))


def tx645_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, -0.05), lambda r: bounded(r, -53.3, 116.8))


def bx855_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, -0.47), lambda r: bounded(r, -31.9, 109.1))


def tx986_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, 0.15), lambda r: bounded(r, -48.8, 113.9))


def bx95_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, 0.05), lambda r: bounded(r, -35.2, 83.9))


def px515_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, -0.36), lambda r: bounded(r, -54.4, 100.8))


def hx817_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, -0.6), lambda r: bounded(r, -39.2, 94.5))


def wx487_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, -0.32), lambda r: bounded(r, -20.1, 114.9))


def hx916_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, -0.37), lambda r: bounded(r, -20.8, 113.8))


def ax248_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0075), lambda r: shifted(r, 0.3), lambda r: bounded(r, -24.5, 112.0))


def wx92_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, 0.08), lambda r: bounded(r, -53.2, 104.7))


def ax141_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, -0.23), lambda r: bounded(r, -45.7, 117.2))


def bx152_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.985), lambda r: shifted(r, -0.14), lambda r: bounded(r, -33.4, 81.4))


def bx682_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, 0.58), lambda r: bounded(r, -40.6, 80.8))


def px458_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, 0.55), lambda r: bounded(r, -44.4, 97.9))


def px573_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, -0.18), lambda r: bounded(r, -35.2, 102.0))


def hx650_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, -0.38), lambda r: bounded(r, -37.6, 100.9))


def tx420_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, -0.52), lambda r: bounded(r, -43.3, 80.2))


def tx202_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, -0.59), lambda r: bounded(r, -56.7, 85.3))


def ax733_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, -0.02), lambda r: bounded(r, -40.8, 101.1))


def wx8_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, -0.54), lambda r: bounded(r, -27.3, 84.2))


def px665_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, 0.35), lambda r: bounded(r, -42.7, 101.3))


def tx119_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, -0.05), lambda r: bounded(r, -20.2, 98.7))


def wx394_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, -0.03), lambda r: bounded(r, -33.4, 111.1))


def bx492_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.47), lambda r: bounded(r, -58.5, 85.4))


def hx30_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, 0.54), lambda r: bounded(r, -59.0, 110.2))


def hx724_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, -0.26), lambda r: bounded(r, -50.9, 109.3))


def ax202_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, -0.32), lambda r: bounded(r, -39.6, 84.8))


def tx99_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, -0.1), lambda r: bounded(r, -28.2, 106.6))


def tx73_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, 0.05), lambda r: bounded(r, -43.2, 106.4))


def hx590_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, 0.2), lambda r: bounded(r, -28.8, 85.3))


def wx230_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.33), lambda r: bounded(r, -53.1, 96.0))


def wx290_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9991), lambda r: shifted(r, 0.32), lambda r: bounded(r, -38.9, 101.8))


def px349_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, -0.23), lambda r: bounded(r, -28.3, 100.3))


def ax846_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, -0.09), lambda r: bounded(r, -26.3, 103.4))


def hx637_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, 0.35), lambda r: bounded(r, -35.6, 95.1))


def ax128_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, -0.24), lambda r: bounded(r, -47.7, 81.3))


def bx81_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, 0.12), lambda r: bounded(r, -56.5, 86.1))


def ax478_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, -0.57), lambda r: bounded(r, -22.6, 115.5))


def px713_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, 0.23), lambda r: bounded(r, -53.5, 111.3))


def tx740_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, -0.16), lambda r: bounded(r, -44.3, 91.4))


def hx409_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, -0.0), lambda r: bounded(r, -29.6, 99.8))


def tx639_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, 0.59), lambda r: bounded(r, -28.0, 105.3))


def bx451_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, -0.25), lambda r: bounded(r, -52.3, 107.7))


def px551_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0024), lambda r: shifted(r, 0.59), lambda r: bounded(r, -54.9, 81.0))


def hx746_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, 0.57), lambda r: bounded(r, -26.3, 117.2))


def ax996_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.0), lambda r: bounded(r, -22.0, 118.3))


def hx764_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, -0.11), lambda r: bounded(r, -58.5, 90.7))


def px1_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, 0.19), lambda r: bounded(r, -58.6, 83.0))


def hx568_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, 0.32), lambda r: bounded(r, -57.7, 82.2))


def ax777_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, 0.56), lambda r: bounded(r, -34.5, 101.8))


def bx7_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, -0.43), lambda r: bounded(r, -51.6, 92.7))


def wx634_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, -0.37), lambda r: bounded(r, -36.6, 107.8))


def wx655_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, 0.42), lambda r: bounded(r, -54.0, 88.9))


def ax168_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, 0.49), lambda r: bounded(r, -27.4, 94.2))


def bx22_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.49), lambda r: bounded(r, -45.7, 97.1))


def ax915_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, 0.44), lambda r: bounded(r, -49.1, 110.2))


def hx579_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, 0.59), lambda r: bounded(r, -48.3, 82.6))


def tx894_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, 0.4), lambda r: bounded(r, -27.6, 85.7))


def tx260_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, 0.54), lambda r: bounded(r, -45.7, 85.0))


def ax798_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.32), lambda r: bounded(r, -38.7, 87.9))


def wx506_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, 0.08), lambda r: bounded(r, -27.2, 96.5))


def px603_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, 0.2), lambda r: bounded(r, -46.6, 83.1))


def hx426_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.01), lambda r: bounded(r, -44.2, 90.3))


def tx755_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, 0.36), lambda r: bounded(r, -36.8, 109.8))


def wx568_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, -0.53), lambda r: bounded(r, -30.3, 117.4))


def ax938_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, 0.47), lambda r: bounded(r, -28.3, 114.9))


def wx338_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, 0.59), lambda r: bounded(r, -35.4, 89.2))


def bx64_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.5), lambda r: bounded(r, -47.5, 96.8))


def ax507_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, -0.13), lambda r: bounded(r, -52.0, 108.4))


def wx19_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0075), lambda r: shifted(r, 0.51), lambda r: bounded(r, -45.1, 102.5))


def bx338_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, 0.57), lambda r: bounded(r, -46.7, 117.4))


def px643_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, -0.6), lambda r: bounded(r, -29.0, 88.0))


def ax395_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.985), lambda r: shifted(r, 0.52), lambda r: bounded(r, -33.9, 107.6))


def tx150_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9879), lambda r: shifted(r, 0.05), lambda r: bounded(r, -47.7, 114.1))


def px196_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0037), lambda r: shifted(r, -0.03), lambda r: bounded(r, -37.2, 97.1))


def tx479_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, -0.04), lambda r: bounded(r, -21.0, 111.4))


def tx79_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, -0.49), lambda r: bounded(r, -48.5, 118.6))


def tx657_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, 0.07), lambda r: bounded(r, -58.9, 91.7))


def bx732_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, 0.21), lambda r: bounded(r, -57.9, 105.2))


def tx199_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, -0.55), lambda r: bounded(r, -42.9, 88.9))


def tx750_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, -0.2), lambda r: bounded(r, -50.9, 82.8))


def hx399_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, 0.43), lambda r: bounded(r, -25.6, 93.4))


def px765_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, 0.43), lambda r: bounded(r, -40.7, 118.5))


def wx457_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, -0.17), lambda r: bounded(r, -45.5, 96.1))


def px323_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, 0.58), lambda r: bounded(r, -49.3, 116.7))


def tx304_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, -0.15), lambda r: bounded(r, -35.0, 83.4))


def px851_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, 0.51), lambda r: bounded(r, -34.7, 92.4))


def hx738_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, 0.16), lambda r: bounded(r, -25.6, 112.7))


def hx229_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, -0.06), lambda r: bounded(r, -48.0, 85.4))


def bx886_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0036), lambda r: shifted(r, -0.08), lambda r: bounded(r, -38.4, 116.9))


def px353_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.38), lambda r: bounded(r, -42.9, 90.9))


def ax254_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, 0.09), lambda r: bounded(r, -28.1, 91.9))


def ax178_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, 0.42), lambda r: bounded(r, -30.4, 104.7))


def px608_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9928), lambda r: shifted(r, 0.19), lambda r: bounded(r, -54.3, 114.3))


def bx154_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, -0.08), lambda r: bounded(r, -53.7, 114.7))


def tx726_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, 0.51), lambda r: bounded(r, -39.9, 102.2))


def bx82_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, 0.13), lambda r: bounded(r, -57.2, 114.1))


def wx984_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, -0.28), lambda r: bounded(r, -25.6, 114.7))


def hx827_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, -0.19), lambda r: bounded(r, -56.2, 99.0))


def ax935_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, 0.42), lambda r: bounded(r, -51.8, 93.1))


def hx734_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.27), lambda r: bounded(r, -56.7, 88.6))


def wx885_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, -0.06), lambda r: bounded(r, -50.8, 102.7))


def wx879_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, 0.26), lambda r: bounded(r, -52.0, 105.3))


def px23_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, -0.33), lambda r: bounded(r, -47.8, 105.3))


def ax949_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, -0.15), lambda r: bounded(r, -57.9, 87.8))


def tx651_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9991), lambda r: shifted(r, -0.48), lambda r: bounded(r, -44.7, 119.6))


def bx733_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, 0.48), lambda r: bounded(r, -59.5, 112.5))


def wx398_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, 0.39), lambda r: bounded(r, -53.6, 96.1))


def tx668_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, 0.58), lambda r: bounded(r, -50.8, 109.0))


def ax211_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, 0.36), lambda r: bounded(r, -55.1, 111.4))


def px583_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, -0.09), lambda r: bounded(r, -37.1, 91.2))


def hx395_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, -0.24), lambda r: bounded(r, -23.2, 87.6))


def hx187_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, 0.04), lambda r: bounded(r, -23.6, 101.5))


def tx260_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, 0.02), lambda r: bounded(r, -33.7, 83.7))


def wx93_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, -0.33), lambda r: bounded(r, -27.7, 100.7))


def bx51_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.985), lambda r: shifted(r, -0.35), lambda r: bounded(r, -57.2, 110.1))


def hx940_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.28), lambda r: bounded(r, -22.8, 106.2))


def wx670_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, -0.11), lambda r: bounded(r, -30.1, 119.8))


def px761_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.41), lambda r: bounded(r, -29.5, 99.8))


def bx933_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, 0.03), lambda r: bounded(r, -31.5, 99.1))


def wx974_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, -0.11), lambda r: bounded(r, -26.7, 91.3))


def ax832_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, 0.35), lambda r: bounded(r, -42.8, 111.2))


def ax478_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, -0.26), lambda r: bounded(r, -32.1, 117.2))


def hx341_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, 0.41), lambda r: bounded(r, -48.1, 91.3))


def bx576_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, 0.27), lambda r: bounded(r, -43.9, 82.0))


def ax626_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, -0.2), lambda r: bounded(r, -34.5, 103.6))


def wx95_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, 0.55), lambda r: bounded(r, -37.0, 90.1))


def tx193_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, -0.56), lambda r: bounded(r, -26.2, 118.8))


def wx997_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.05), lambda r: bounded(r, -45.6, 90.1))


def tx18_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, 0.04), lambda r: bounded(r, -36.6, 96.0))


def tx567_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9915), lambda r: shifted(r, 0.52), lambda r: bounded(r, -35.6, 96.8))


def px332_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, -0.17), lambda r: bounded(r, -52.7, 89.5))


def ax216_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, 0.02), lambda r: bounded(r, -25.6, 82.7))


def hx309_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, 0.41), lambda r: bounded(r, -37.9, 102.8))


def wx694_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, -0.53), lambda r: bounded(r, -51.5, 91.6))


def ax176_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, -0.55), lambda r: bounded(r, -57.5, 119.3))


def bx515_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, -0.44), lambda r: bounded(r, -57.9, 88.1))


def bx890_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, -0.4), lambda r: bounded(r, -53.5, 109.6))


def wx746_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, 0.25), lambda r: bounded(r, -34.2, 88.1))


def wx352_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0024), lambda r: shifted(r, 0.39), lambda r: bounded(r, -35.2, 98.0))


def tx264_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, 0.26), lambda r: bounded(r, -36.9, 91.4))


def tx225_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, 0.14), lambda r: bounded(r, -38.9, 105.4))


def hx360_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, -0.37), lambda r: bounded(r, -21.4, 119.0))


def hx225_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, -0.22), lambda r: bounded(r, -47.7, 115.6))


def hx536_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, -0.35), lambda r: bounded(r, -21.9, 98.1))


def wx57_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, 0.11), lambda r: bounded(r, -58.0, 110.5))


def bx277_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, -0.1), lambda r: bounded(r, -55.2, 99.2))


def px798_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, 0.12), lambda r: bounded(r, -28.4, 85.6))


def wx595_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, 0.45), lambda r: bounded(r, -41.2, 83.8))


def ax310_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, 0.56), lambda r: bounded(r, -27.5, 87.5))


def hx163_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, 0.19), lambda r: bounded(r, -56.5, 89.9))


def px701_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, -0.21), lambda r: bounded(r, -41.8, 83.2))


def tx225_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.34), lambda r: bounded(r, -45.4, 105.1))


def wx609_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9931), lambda r: shifted(r, -0.44), lambda r: bounded(r, -37.9, 96.4))


def hx242_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, -0.07), lambda r: bounded(r, -45.5, 95.7))


def tx686_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0082), lambda r: shifted(r, -0.03), lambda r: bounded(r, -48.4, 80.5))


def hx427_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, 0.32), lambda r: bounded(r, -39.1, 109.0))


def wx363_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, 0.23), lambda r: bounded(r, -52.4, 88.0))


def tx104_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9905), lambda r: shifted(r, -0.16), lambda r: bounded(r, -41.4, 109.6))


def wx416_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0082), lambda r: shifted(r, 0.47), lambda r: bounded(r, -59.3, 114.8))


def hx830_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, -0.17), lambda r: bounded(r, -26.6, 97.1))


def wx619_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, 0.51), lambda r: bounded(r, -33.0, 102.7))


def tx984_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, 0.45), lambda r: bounded(r, -24.5, 109.0))


def bx141_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.49), lambda r: bounded(r, -38.2, 80.6))


def ax182_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9938), lambda r: shifted(r, -0.19), lambda r: bounded(r, -53.4, 99.8))


def hx5_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.32), lambda r: bounded(r, -21.4, 83.1))


def hx231_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0139), lambda r: shifted(r, -0.25), lambda r: bounded(r, -55.5, 107.8))


def ax796_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, 0.19), lambda r: bounded(r, -34.4, 110.1))


def tx29_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, 0.2), lambda r: bounded(r, -20.1, 107.9))


def hx152_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, -0.28), lambda r: bounded(r, -48.3, 85.8))


def px247_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9991), lambda r: shifted(r, -0.57), lambda r: bounded(r, -56.9, 92.3))


def wx510_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, 0.14), lambda r: bounded(r, -59.9, 114.4))


def tx336_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, 0.15), lambda r: bounded(r, -47.1, 84.5))


def wx616_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, 0.41), lambda r: bounded(r, -27.5, 93.5))


def hx381_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, 0.12), lambda r: bounded(r, -50.5, 94.8))


def hx954_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, 0.19), lambda r: bounded(r, -55.6, 105.1))


def ax341_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0147), lambda r: shifted(r, 0.19), lambda r: bounded(r, -42.4, 89.7))


def wx94_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, 0.45), lambda r: bounded(r, -36.6, 98.4))


def ax146_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, 0.4), lambda r: bounded(r, -36.2, 103.2))


def hx88_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, -0.45), lambda r: bounded(r, -48.5, 87.0))


def wx288_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, -0.55), lambda r: bounded(r, -58.6, 89.0))


def tx518_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, 0.5), lambda r: bounded(r, -29.6, 105.2))


def bx502_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, -0.01), lambda r: bounded(r, -43.0, 110.5))


def tx466_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, -0.51), lambda r: bounded(r, -56.8, 97.1))


def bx730_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, -0.48), lambda r: bounded(r, -47.0, 113.8))


def ax674_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, 0.28), lambda r: bounded(r, -36.0, 112.8))


def ax552_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, 0.26), lambda r: bounded(r, -46.5, 98.1))


def hx792_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, -0.57), lambda r: bounded(r, -51.6, 111.1))


def px557_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, 0.05), lambda r: bounded(r, -27.8, 95.3))


def ax585_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, 0.21), lambda r: bounded(r, -24.6, 91.0))


def ax984_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.56), lambda r: bounded(r, -21.9, 107.0))


def bx306_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, -0.17), lambda r: bounded(r, -47.3, 102.1))


def wx787_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, -0.08), lambda r: bounded(r, -33.4, 100.0))


def bx210_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, -0.29), lambda r: bounded(r, -44.0, 117.0))


def bx680_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, -0.11), lambda r: bounded(r, -46.9, 86.9))


def tx338_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0032), lambda r: shifted(r, -0.14), lambda r: bounded(r, -53.4, 93.3))


def hx138_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9897), lambda r: shifted(r, 0.6), lambda r: bounded(r, -58.0, 106.7))


def tx30_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, -0.08), lambda r: bounded(r, -48.4, 114.4))


def tx785_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, 0.55), lambda r: bounded(r, -26.2, 110.7))


def ax321_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.11), lambda r: bounded(r, -31.6, 82.1))


def ax592_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, 0.02), lambda r: bounded(r, -29.9, 89.8))


def px688_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, -0.43), lambda r: bounded(r, -51.4, 95.6))


def tx580_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, 0.27), lambda r: bounded(r, -34.5, 98.2))


def tx253_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, 0.51), lambda r: bounded(r, -35.8, 112.9))


def bx991_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, -0.54), lambda r: bounded(r, -59.1, 108.8))


def tx598_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, -0.47), lambda r: bounded(r, -25.4, 116.5))


def ax758_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, -0.19), lambda r: bounded(r, -55.6, 103.5))


def tx869_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, 0.54), lambda r: bounded(r, -41.1, 114.8))


def ax820_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, -0.56), lambda r: bounded(r, -30.3, 89.3))


def hx970_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, -0.51), lambda r: bounded(r, -53.8, 109.6))


def ax717_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, 0.54), lambda r: bounded(r, -39.9, 92.6))


def wx732_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.58), lambda r: bounded(r, -26.2, 100.9))


def wx929_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, -0.25), lambda r: bounded(r, -50.4, 84.1))


def bx609_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, 0.21), lambda r: bounded(r, -21.3, 93.9))


def ax634_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, -0.11), lambda r: bounded(r, -23.0, 90.3))


def bx308_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, 0.11), lambda r: bounded(r, -39.5, 93.3))


def ax114_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, 0.46), lambda r: bounded(r, -46.3, 111.9))


def px384_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, -0.2), lambda r: bounded(r, -39.8, 106.7))


def px331_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, -0.25), lambda r: bounded(r, -22.2, 101.7))


def hx369_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, 0.07), lambda r: bounded(r, -29.7, 86.1))


def px514_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, 0.3), lambda r: bounded(r, -38.8, 101.6))


def bx468_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, 0.45), lambda r: bounded(r, -37.9, 104.4))


def wx636_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, 0.25), lambda r: bounded(r, -37.1, 101.5))


def bx996_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, 0.42), lambda r: bounded(r, -34.6, 105.2))


def px300_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0139), lambda r: shifted(r, -0.07), lambda r: bounded(r, -26.8, 102.9))


def ax911_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.42), lambda r: bounded(r, -34.5, 98.0))


def ax158_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, 0.18), lambda r: bounded(r, -39.7, 93.7))


def ax128_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, 0.48), lambda r: bounded(r, -45.4, 83.2))


def hx10_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.22), lambda r: bounded(r, -22.9, 88.4))


def px906_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, 0.22), lambda r: bounded(r, -34.0, 114.1))


def tx848_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, 0.27), lambda r: bounded(r, -28.3, 113.5))


def tx615_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, -0.38), lambda r: bounded(r, -40.1, 103.0))


def wx755_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, 0.18), lambda r: bounded(r, -59.9, 89.8))


def wx173_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, 0.16), lambda r: bounded(r, -39.0, 108.2))


def hx668_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.985), lambda r: shifted(r, -0.42), lambda r: bounded(r, -57.2, 110.4))


def ax916_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, -0.4), lambda r: bounded(r, -20.2, 85.9))


def bx940_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, 0.38), lambda r: bounded(r, -55.1, 97.2))


def wx510_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, -0.35), lambda r: bounded(r, -33.6, 99.6))


def px69_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, 0.15), lambda r: bounded(r, -29.1, 91.7))


def px431_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.31), lambda r: bounded(r, -31.7, 80.6))


def tx329_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.15), lambda r: bounded(r, -22.5, 99.7))


def wx356_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.46), lambda r: bounded(r, -26.2, 91.0))


def ax614_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, -0.05), lambda r: bounded(r, -48.1, 106.4))


def ax568_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, 0.13), lambda r: bounded(r, -37.8, 95.9))


def ax102_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, 0.34), lambda r: bounded(r, -39.7, 97.0))


def wx103_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, 0.3), lambda r: bounded(r, -44.7, 96.0))


def px176_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, 0.11), lambda r: bounded(r, -45.6, 83.7))


def hx683_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, -0.3), lambda r: bounded(r, -40.8, 113.6))


def bx477_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, -0.53), lambda r: bounded(r, -52.7, 87.5))


def wx495_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, 0.43), lambda r: bounded(r, -27.4, 118.5))


def bx978_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0075), lambda r: shifted(r, -0.02), lambda r: bounded(r, -40.2, 87.1))


def tx148_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, -0.1), lambda r: bounded(r, -45.7, 90.1))


def tx865_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0139), lambda r: shifted(r, 0.15), lambda r: bounded(r, -45.2, 90.3))


def tx349_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, 0.39), lambda r: bounded(r, -57.7, 110.5))


def ax48_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.35), lambda r: bounded(r, -26.5, 117.2))


def tx937_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, 0.48), lambda r: bounded(r, -49.3, 91.7))


def ax514_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, 0.49), lambda r: bounded(r, -32.4, 106.5))


def wx352_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0046), lambda r: shifted(r, -0.07), lambda r: bounded(r, -58.8, 106.6))


def hx476_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, -0.34), lambda r: bounded(r, -51.9, 99.7))


def bx897_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.32), lambda r: bounded(r, -38.4, 109.7))


def tx403_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, -0.1), lambda r: bounded(r, -50.1, 101.6))


def px223_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, -0.54), lambda r: bounded(r, -27.4, 91.1))


def tx863_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9897), lambda r: shifted(r, -0.4), lambda r: bounded(r, -57.9, 93.6))


def hx247_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, -0.14), lambda r: bounded(r, -31.0, 107.7))


def ax746_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, 0.47), lambda r: bounded(r, -56.3, 81.2))


def px860_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, -0.45), lambda r: bounded(r, -23.2, 110.7))


def tx143_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.03), lambda r: bounded(r, -47.6, 104.3))


def wx367_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, 0.06), lambda r: bounded(r, -25.2, 98.4))


def wx239_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, 0.02), lambda r: bounded(r, -47.9, 97.0))


def px173_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, -0.23), lambda r: bounded(r, -54.4, 88.1))


def wx426_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, -0.06), lambda r: bounded(r, -24.6, 85.2))


def bx131_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, 0.47), lambda r: bounded(r, -20.4, 109.4))


def wx439_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, -0.54), lambda r: bounded(r, -31.2, 85.8))


def px78_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, -0.01), lambda r: bounded(r, -22.3, 97.3))


def tx808_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, 0.28), lambda r: bounded(r, -24.1, 92.1))


def bx546_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, -0.39), lambda r: bounded(r, -49.2, 93.3))


def wx485_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, 0.37), lambda r: bounded(r, -51.3, 116.0))


def wx997_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, 0.26), lambda r: bounded(r, -51.3, 118.6))


def px824_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, 0.29), lambda r: bounded(r, -53.2, 105.1))


def wx913_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, -0.44), lambda r: bounded(r, -56.2, 95.9))


def hx143_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, -0.13), lambda r: bounded(r, -30.0, 103.4))


def ax79_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, 0.31), lambda r: bounded(r, -40.0, 94.5))


def px367_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0032), lambda r: shifted(r, -0.2), lambda r: bounded(r, -59.2, 90.2))


def tx126_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, 0.27), lambda r: bounded(r, -53.7, 87.6))


def tx869_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, 0.28), lambda r: bounded(r, -38.7, 115.6))


def hx328_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, -0.22), lambda r: bounded(r, -27.3, 114.9))


def px738_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, 0.04), lambda r: bounded(r, -48.2, 90.5))


def bx510_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, 0.53), lambda r: bounded(r, -25.4, 117.2))


def ax537_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.11), lambda r: bounded(r, -59.0, 111.1))


def wx424_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9963), lambda r: shifted(r, -0.08), lambda r: bounded(r, -48.7, 90.4))


def px151_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, -0.28), lambda r: bounded(r, -44.9, 92.3))


def wx21_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, 0.54), lambda r: bounded(r, -24.4, 108.5))


def tx118_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.43), lambda r: bounded(r, -33.4, 106.6))


def hx813_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, -0.56), lambda r: bounded(r, -58.3, 95.9))


def wx715_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, -0.2), lambda r: bounded(r, -29.8, 91.6))


def hx608_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, 0.1), lambda r: bounded(r, -37.1, 119.2))


def hx573_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.01), lambda r: bounded(r, -38.3, 102.8))


def hx477_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, -0.48), lambda r: bounded(r, -46.8, 80.3))


def tx974_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.26), lambda r: bounded(r, -52.9, 113.4))


def tx365_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, 0.12), lambda r: bounded(r, -44.5, 118.3))


def bx161_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, -0.53), lambda r: bounded(r, -34.4, 119.0))


def px417_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, -0.13), lambda r: bounded(r, -21.0, 96.6))


def tx669_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, -0.45), lambda r: bounded(r, -35.9, 111.3))


def wx421_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, -0.5), lambda r: bounded(r, -36.1, 91.7))


def bx197_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, 0.09), lambda r: bounded(r, -35.4, 92.3))


def bx161_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, 0.19), lambda r: bounded(r, -26.2, 114.1))


def px166_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, -0.15), lambda r: bounded(r, -53.1, 82.5))


def hx938_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, -0.09), lambda r: bounded(r, -54.0, 95.2))


def tx770_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, -0.11), lambda r: bounded(r, -33.8, 116.0))


def px437_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, -0.24), lambda r: bounded(r, -57.0, 114.9))


def hx948_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, 0.53), lambda r: bounded(r, -53.8, 92.6))


def hx380_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.08), lambda r: bounded(r, -23.9, 87.6))


def bx53_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, 0.24), lambda r: bounded(r, -35.1, 118.4))


def px346_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, -0.49), lambda r: bounded(r, -28.3, 96.0))


def tx558_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, 0.52), lambda r: bounded(r, -48.4, 118.2))


def bx376_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, 0.28), lambda r: bounded(r, -52.6, 97.9))


def bx243_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, -0.33), lambda r: bounded(r, -58.8, 100.6))


def wx208_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, -0.28), lambda r: bounded(r, -24.5, 96.0))


def bx450_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.53), lambda r: bounded(r, -34.1, 93.7))


def bx704_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, 0.12), lambda r: bounded(r, -51.9, 84.6))


def wx86_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, -0.48), lambda r: bounded(r, -33.4, 95.1))


def wx765_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, -0.5), lambda r: bounded(r, -58.7, 101.6))


def wx249_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, -0.37), lambda r: bounded(r, -57.9, 101.5))


def bx8_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, -0.38), lambda r: bounded(r, -41.8, 99.4))


def px601_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, 0.0), lambda r: bounded(r, -57.0, 113.1))


def tx53_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, -0.4), lambda r: bounded(r, -60.0, 112.5))


def bx933_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, 0.09), lambda r: bounded(r, -43.3, 109.7))


def tx792_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, 0.6), lambda r: bounded(r, -43.9, 99.3))


def ax442_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.58), lambda r: bounded(r, -50.9, 95.8))


def wx110_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, -0.12), lambda r: bounded(r, -42.6, 91.9))


def wx149_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.46), lambda r: bounded(r, -35.7, 107.6))


def bx691_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, 0.28), lambda r: bounded(r, -39.3, 94.6))


def px679_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, -0.57), lambda r: bounded(r, -37.6, 101.3))


def wx82_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, 0.04), lambda r: bounded(r, -51.1, 85.4))


def px197_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, 0.01), lambda r: bounded(r, -44.2, 105.7))


def wx962_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, -0.5), lambda r: bounded(r, -41.3, 93.0))


def wx318_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, 0.57), lambda r: bounded(r, -57.8, 115.2))


def px320_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, -0.42), lambda r: bounded(r, -37.1, 85.7))


def tx50_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0077), lambda r: shifted(r, 0.08), lambda r: bounded(r, -22.8, 102.2))


def hx193_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, 0.5), lambda r: bounded(r, -34.8, 118.1))


def ax705_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9864), lambda r: shifted(r, 0.58), lambda r: bounded(r, -44.6, 89.4))


def wx376_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0135), lambda r: shifted(r, -0.46), lambda r: bounded(r, -48.4, 86.9))


def tx856_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, -0.32), lambda r: bounded(r, -20.2, 98.8))


def hx68_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, 0.3), lambda r: bounded(r, -50.0, 102.5))


def ax251_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, -0.09), lambda r: bounded(r, -59.7, 116.0))


def px113_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, -0.23), lambda r: bounded(r, -54.9, 94.9))


def wx987_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, -0.07), lambda r: bounded(r, -33.6, 98.7))


def bx957_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, -0.31), lambda r: bounded(r, -58.0, 90.7))


def ax300_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, 0.16), lambda r: bounded(r, -54.8, 99.8))


def hx43_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9963), lambda r: shifted(r, 0.03), lambda r: bounded(r, -59.7, 85.6))


def wx332_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, 0.34), lambda r: bounded(r, -24.9, 88.5))


def px331_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, 0.47), lambda r: bounded(r, -53.9, 118.0))


def px121_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, -0.25), lambda r: bounded(r, -46.7, 82.7))


def ax774_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, 0.1), lambda r: bounded(r, -51.1, 111.8))


def bx85_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, 0.11), lambda r: bounded(r, -53.0, 104.3))


def hx483_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, -0.11), lambda r: bounded(r, -56.3, 116.0))


def hx373_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, -0.25), lambda r: bounded(r, -41.1, 81.9))


def bx32_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, -0.03), lambda r: bounded(r, -26.4, 116.5))


def px519_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.4), lambda r: bounded(r, -45.2, 95.7))


def wx138_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.48), lambda r: bounded(r, -30.4, 110.1))


def tx889_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, 0.56), lambda r: bounded(r, -44.3, 102.1))


def bx160_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, -0.03), lambda r: bounded(r, -58.4, 95.5))


def ax32_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, -0.59), lambda r: bounded(r, -30.6, 97.1))


def tx553_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, 0.52), lambda r: bounded(r, -33.0, 96.9))


def wx665_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0082), lambda r: shifted(r, -0.47), lambda r: bounded(r, -47.9, 108.4))


def ax959_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, 0.07), lambda r: bounded(r, -32.1, 93.6))


def ax384_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, -0.25), lambda r: bounded(r, -43.3, 84.5))


def wx227_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, 0.14), lambda r: bounded(r, -32.2, 102.2))


def bx576_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, -0.2), lambda r: bounded(r, -25.1, 87.8))


def px364_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, 0.17), lambda r: bounded(r, -32.6, 98.6))


def px14_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, -0.34), lambda r: bounded(r, -35.4, 93.3))


def wx848_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9905), lambda r: shifted(r, -0.2), lambda r: bounded(r, -43.5, 107.3))


def bx538_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, 0.47), lambda r: bounded(r, -42.4, 80.6))


def bx848_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, 0.52), lambda r: bounded(r, -21.7, 103.9))


def tx934_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.41), lambda r: bounded(r, -54.4, 110.6))


def hx67_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.45), lambda r: bounded(r, -26.6, 106.8))


def wx419_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, -0.18), lambda r: bounded(r, -46.5, 111.4))


def hx968_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, 0.46), lambda r: bounded(r, -31.6, 101.6))


def bx179_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, -0.02), lambda r: bounded(r, -42.1, 88.8))


def px952_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, -0.15), lambda r: bounded(r, -51.8, 81.9))


def tx706_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, 0.08), lambda r: bounded(r, -36.0, 83.2))


def tx58_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, 0.48), lambda r: bounded(r, -27.5, 96.8))


def bx764_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.35), lambda r: bounded(r, -35.5, 104.5))


def tx646_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, -0.46), lambda r: bounded(r, -22.6, 82.8))


def px115_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, 0.15), lambda r: bounded(r, -41.6, 119.2))


def hx850_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, -0.47), lambda r: bounded(r, -22.6, 88.0))


def wx346_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, 0.03), lambda r: bounded(r, -40.0, 120.0))


def hx301_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, -0.08), lambda r: bounded(r, -20.6, 111.4))


def tx287_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, -0.5), lambda r: bounded(r, -44.1, 82.4))


def wx582_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, -0.26), lambda r: bounded(r, -34.6, 89.9))


def bx255_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, 0.13), lambda r: bounded(r, -35.4, 112.6))


def bx4_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, -0.5), lambda r: bounded(r, -29.4, 90.0))


def tx669_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, -0.34), lambda r: bounded(r, -54.0, 94.2))


def wx981_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, 0.56), lambda r: bounded(r, -52.8, 106.0))


def wx514_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.01), lambda r: bounded(r, -22.3, 111.1))


def px396_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, -0.35), lambda r: bounded(r, -37.6, 102.7))


def bx586_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.37), lambda r: bounded(r, -39.1, 91.0))


def wx210_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.4), lambda r: bounded(r, -35.9, 88.0))


def px648_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, -0.56), lambda r: bounded(r, -33.5, 95.1))


def wx566_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, -0.41), lambda r: bounded(r, -29.0, 117.8))


def tx576_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.03), lambda r: bounded(r, -34.3, 111.9))


def bx689_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.59), lambda r: bounded(r, -34.6, 90.4))


def ax275_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0036), lambda r: shifted(r, 0.35), lambda r: bounded(r, -23.9, 84.6))


def bx350_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, -0.35), lambda r: bounded(r, -26.1, 109.7))


def wx932_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, 0.41), lambda r: bounded(r, -34.5, 115.0))


def tx627_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, -0.32), lambda r: bounded(r, -30.3, 83.7))


def wx528_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, 0.51), lambda r: bounded(r, -35.3, 88.0))


def tx114_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, -0.12), lambda r: bounded(r, -30.7, 108.1))


def bx404_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, 0.07), lambda r: bounded(r, -31.8, 103.6))


def bx802_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, -0.57), lambda r: bounded(r, -49.0, 118.0))


def ax825_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, 0.18), lambda r: bounded(r, -38.2, 106.9))


def bx478_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, 0.57), lambda r: bounded(r, -43.1, 113.1))


def wx565_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, 0.25), lambda r: bounded(r, -58.1, 102.3))


def hx51_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, -0.21), lambda r: bounded(r, -23.5, 116.7))


def tx673_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.54), lambda r: bounded(r, -31.6, 91.7))


def hx99_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, 0.47), lambda r: bounded(r, -21.2, 84.8))


def px30_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, -0.33), lambda r: bounded(r, -24.1, 114.1))


def wx670_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, -0.43), lambda r: bounded(r, -46.2, 83.8))


def px475_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, -0.3), lambda r: bounded(r, -44.2, 114.3))


def px159_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, -0.54), lambda r: bounded(r, -45.6, 98.9))


def wx284_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, 0.53), lambda r: bounded(r, -22.7, 116.7))


def ax971_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, 0.5), lambda r: bounded(r, -53.2, 113.5))


def wx952_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, -0.26), lambda r: bounded(r, -38.1, 112.2))


def px406_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, 0.5), lambda r: bounded(r, -55.0, 95.8))


def hx388_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.57), lambda r: bounded(r, -30.9, 107.4))


def ax453_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, 0.21), lambda r: bounded(r, -45.7, 103.6))


def ax402_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9963), lambda r: shifted(r, 0.16), lambda r: bounded(r, -39.2, 110.7))


def wx157_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, -0.31), lambda r: bounded(r, -39.1, 102.5))


def tx445_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0077), lambda r: shifted(r, -0.06), lambda r: bounded(r, -49.6, 93.8))


def wx196_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, -0.56), lambda r: bounded(r, -52.7, 88.8))


def wx468_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, 0.49), lambda r: bounded(r, -41.2, 114.6))


def bx426_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, 0.42), lambda r: bounded(r, -59.5, 111.5))


def wx602_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, -0.19), lambda r: bounded(r, -46.3, 87.5))


def px585_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, -0.25), lambda r: bounded(r, -23.9, 107.2))


def bx811_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.14), lambda r: bounded(r, -54.8, 114.2))


def px95_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, -0.43), lambda r: bounded(r, -24.7, 114.7))


def hx932_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, 0.32), lambda r: bounded(r, -21.3, 80.5))


def tx978_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, 0.25), lambda r: bounded(r, -56.7, 97.8))


def px90_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0084), lambda r: shifted(r, -0.38), lambda r: bounded(r, -25.9, 119.5))


def px209_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, 0.17), lambda r: bounded(r, -47.2, 83.9))


def px603_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, 0.41), lambda r: bounded(r, -53.1, 108.3))


MODELS: dict[str, Adapter] = {
    "kelvin/ax857-r2": ax857_r2,
    "kelvin/tx798-r2": tx798_r2,
    "kelvin/wx119-r4": wx119_r4,
    "kelvin/hx276-r4": hx276_r4,
    "kelvin/tx781-r4": tx781_r4,
    "kelvin/wx232-r1": wx232_r1,
    "kelvin/hx141-r4": hx141_r4,
    "kelvin/wx309-r4": wx309_r4,
    "kelvin/px281-r2": px281_r2,
    "kelvin/bx420-r2": bx420_r2,
    "kelvin/hx629-r1": hx629_r1,
    "kelvin/bx703-r1": bx703_r1,
    "kelvin/tx627-r2": tx627_r2,
    "kelvin/hx48-r4": hx48_r4,
    "kelvin/px820-r3": px820_r3,
    "kelvin/px227-r2": px227_r2,
    "kelvin/px933-r4": px933_r4,
    "kelvin/bx497-r1": bx497_r1,
    "kelvin/hx862-r1": hx862_r1,
    "kelvin/ax692-r4": ax692_r4,
    "kelvin/px260-r4": px260_r4,
    "kelvin/wx899-r1": wx899_r1,
    "kelvin/hx74-r3": hx74_r3,
    "kelvin/px780-r1": px780_r1,
    "kelvin/wx973-r4": wx973_r4,
    "kelvin/px122-r1": px122_r1,
    "kelvin/bx129-r2": bx129_r2,
    "kelvin/hx391-r3": hx391_r3,
    "kelvin/hx754-r4": hx754_r4,
    "kelvin/hx802-r3": hx802_r3,
    "kelvin/hx329-r3": hx329_r3,
    "kelvin/wx235-r2": wx235_r2,
    "kelvin/hx223-r1": hx223_r1,
    "kelvin/bx913-r4": bx913_r4,
    "kelvin/hx393-r2": hx393_r2,
    "kelvin/wx472-r2": wx472_r2,
    "kelvin/bx98-r2": bx98_r2,
    "kelvin/ax467-r4": ax467_r4,
    "kelvin/ax541-r4": ax541_r4,
    "kelvin/hx220-r1": hx220_r1,
    "kelvin/tx792-r4": tx792_r4,
    "kelvin/bx690-r2": bx690_r2,
    "kelvin/ax690-r2": ax690_r2,
    "kelvin/hx583-r3": hx583_r3,
    "kelvin/px861-r3": px861_r3,
    "kelvin/hx218-r1": hx218_r1,
    "kelvin/hx154-r4": hx154_r4,
    "kelvin/hx964-r1": hx964_r1,
    "kelvin/hx574-r1": hx574_r1,
    "kelvin/bx28-r2": bx28_r2,
    "kelvin/bx354-r3": bx354_r3,
    "kelvin/bx971-r4": bx971_r4,
    "kelvin/bx153-r3": bx153_r3,
    "kelvin/wx647-r3": wx647_r3,
    "kelvin/ax174-r1": ax174_r1,
    "kelvin/hx651-r2": hx651_r2,
    "kelvin/px118-r3": px118_r3,
    "kelvin/wx88-r1": wx88_r1,
    "kelvin/bx657-r1": bx657_r1,
    "kelvin/tx314-r3": tx314_r3,
    "kelvin/hx877-r3": hx877_r3,
    "kelvin/wx311-r2": wx311_r2,
    "kelvin/tx443-r4": tx443_r4,
    "kelvin/tx339-r3": tx339_r3,
    "kelvin/wx106-r2": wx106_r2,
    "kelvin/px729-r3": px729_r3,
    "kelvin/bx126-r3": bx126_r3,
    "kelvin/bx746-r2": bx746_r2,
    "kelvin/bx812-r1": bx812_r1,
    "kelvin/tx556-r3": tx556_r3,
    "kelvin/tx330-r4": tx330_r4,
    "kelvin/ax580-r4": ax580_r4,
    "kelvin/wx293-r3": wx293_r3,
    "kelvin/ax662-r2": ax662_r2,
    "kelvin/bx137-r4": bx137_r4,
    "kelvin/tx461-r2": tx461_r2,
    "kelvin/hx666-r4": hx666_r4,
    "kelvin/wx204-r3": wx204_r3,
    "kelvin/ax298-r4": ax298_r4,
    "kelvin/bx970-r4": bx970_r4,
    "kelvin/bx602-r4": bx602_r4,
    "kelvin/wx844-r2": wx844_r2,
    "kelvin/ax438-r1": ax438_r1,
    "kelvin/tx898-r1": tx898_r1,
    "kelvin/bx54-r2": bx54_r2,
    "kelvin/bx40-r2": bx40_r2,
    "kelvin/ax914-r4": ax914_r4,
    "kelvin/tx319-r4": tx319_r4,
    "kelvin/ax228-r3": ax228_r3,
    "kelvin/wx232-r3": wx232_r3,
    "kelvin/ax872-r1": ax872_r1,
    "kelvin/bx804-r2": bx804_r2,
    "kelvin/tx81-r1": tx81_r1,
    "kelvin/hx74-r2": hx74_r2,
    "kelvin/wx396-r4": wx396_r4,
    "kelvin/wx493-r3": wx493_r3,
    "kelvin/hx311-r3": hx311_r3,
    "kelvin/ax543-r4": ax543_r4,
    "kelvin/ax953-r2": ax953_r2,
    "kelvin/hx923-r2": hx923_r2,
    "kelvin/ax169-r4": ax169_r4,
    "kelvin/px184-r4": px184_r4,
    "kelvin/tx780-r4": tx780_r4,
    "kelvin/px747-r1": px747_r1,
    "kelvin/wx999-r3": wx999_r3,
    "kelvin/bx677-r3": bx677_r3,
    "kelvin/px520-r2": px520_r2,
    "kelvin/tx200-r2": tx200_r2,
    "kelvin/tx250-r2": tx250_r2,
    "kelvin/hx908-r3": hx908_r3,
    "kelvin/bx422-r1": bx422_r1,
    "kelvin/px667-r1": px667_r1,
    "kelvin/ax191-r3": ax191_r3,
    "kelvin/bx725-r4": bx725_r4,
    "kelvin/ax953-r4": ax953_r4,
    "kelvin/wx536-r4": wx536_r4,
    "kelvin/bx13-r3": bx13_r3,
    "kelvin/bx902-r2": bx902_r2,
    "kelvin/wx775-r4": wx775_r4,
    "kelvin/tx474-r2": tx474_r2,
    "kelvin/px666-r1": px666_r1,
    "kelvin/wx484-r2": wx484_r2,
    "kelvin/hx92-r1": hx92_r1,
    "kelvin/ax52-r4": ax52_r4,
    "kelvin/hx622-r1": hx622_r1,
    "kelvin/ax103-r4": ax103_r4,
    "kelvin/tx314-r2": tx314_r2,
    "kelvin/wx575-r1": wx575_r1,
    "kelvin/bx948-r2": bx948_r2,
    "kelvin/hx227-r4": hx227_r4,
    "kelvin/wx730-r2": wx730_r2,
    "kelvin/hx721-r1": hx721_r1,
    "kelvin/tx308-r3": tx308_r3,
    "kelvin/bx27-r4": bx27_r4,
    "kelvin/wx597-r2": wx597_r2,
    "kelvin/hx34-r4": hx34_r4,
    "kelvin/px216-r4": px216_r4,
    "kelvin/ax64-r1": ax64_r1,
    "kelvin/wx935-r4": wx935_r4,
    "kelvin/wx850-r3": wx850_r3,
    "kelvin/wx757-r3": wx757_r3,
    "kelvin/tx252-r1": tx252_r1,
    "kelvin/ax998-r3": ax998_r3,
    "kelvin/hx875-r1": hx875_r1,
    "kelvin/bx106-r2": bx106_r2,
    "kelvin/ax595-r4": ax595_r4,
    "kelvin/px208-r4": px208_r4,
    "kelvin/wx346-r1": wx346_r1,
    "kelvin/px50-r1": px50_r1,
    "kelvin/ax763-r2": ax763_r2,
    "kelvin/ax289-r2": ax289_r2,
    "kelvin/tx874-r1": tx874_r1,
    "kelvin/bx195-r4": bx195_r4,
    "kelvin/hx547-r1": hx547_r1,
    "kelvin/tx893-r1": tx893_r1,
    "kelvin/px931-r2": px931_r2,
    "kelvin/wx163-r4": wx163_r4,
    "kelvin/px691-r1": px691_r1,
    "kelvin/hx534-r4": hx534_r4,
    "kelvin/bx168-r4": bx168_r4,
    "kelvin/hx617-r4": hx617_r4,
    "kelvin/bx610-r2": bx610_r2,
    "kelvin/ax907-r2": ax907_r2,
    "kelvin/ax531-r3": ax531_r3,
    "kelvin/wx576-r3": wx576_r3,
    "kelvin/hx40-r2": hx40_r2,
    "kelvin/px854-r1": px854_r1,
    "kelvin/wx972-r1": wx972_r1,
    "kelvin/wx41-r2": wx41_r2,
    "kelvin/tx837-r4": tx837_r4,
    "kelvin/tx59-r3": tx59_r3,
    "kelvin/hx392-r2": hx392_r2,
    "kelvin/px715-r1": px715_r1,
    "kelvin/hx9-r3": hx9_r3,
    "kelvin/ax670-r2": ax670_r2,
    "kelvin/hx771-r3": hx771_r3,
    "kelvin/px452-r3": px452_r3,
    "kelvin/hx515-r2": hx515_r2,
    "kelvin/tx608-r2": tx608_r2,
    "kelvin/bx317-r3": bx317_r3,
    "kelvin/bx355-r2": bx355_r2,
    "kelvin/px495-r3": px495_r3,
    "kelvin/wx499-r3": wx499_r3,
    "kelvin/ax842-r4": ax842_r4,
    "kelvin/tx840-r3": tx840_r3,
    "kelvin/wx646-r2": wx646_r2,
    "kelvin/ax965-r4": ax965_r4,
    "kelvin/bx227-r4": bx227_r4,
    "kelvin/ax501-r4": ax501_r4,
    "kelvin/bx650-r3": bx650_r3,
    "kelvin/px402-r4": px402_r4,
    "kelvin/px282-r4": px282_r4,
    "kelvin/hx682-r1": hx682_r1,
    "kelvin/tx57-r3": tx57_r3,
    "kelvin/wx360-r3": wx360_r3,
    "kelvin/ax422-r2": ax422_r2,
    "kelvin/wx113-r1": wx113_r1,
    "kelvin/tx184-r1": tx184_r1,
    "kelvin/px62-r3": px62_r3,
    "kelvin/tx645-r4": tx645_r4,
    "kelvin/bx855-r4": bx855_r4,
    "kelvin/tx986-r3": tx986_r3,
    "kelvin/bx95-r3": bx95_r3,
    "kelvin/px515-r2": px515_r2,
    "kelvin/hx817-r2": hx817_r2,
    "kelvin/wx487-r4": wx487_r4,
    "kelvin/hx916-r3": hx916_r3,
    "kelvin/ax248-r2": ax248_r2,
    "kelvin/wx92-r4": wx92_r4,
    "kelvin/ax141-r2": ax141_r2,
    "kelvin/bx152-r3": bx152_r3,
    "kelvin/bx682-r2": bx682_r2,
    "kelvin/px458-r2": px458_r2,
    "kelvin/px573-r3": px573_r3,
    "kelvin/hx650-r3": hx650_r3,
    "kelvin/tx420-r3": tx420_r3,
    "kelvin/tx202-r1": tx202_r1,
    "kelvin/ax733-r1": ax733_r1,
    "kelvin/wx8-r4": wx8_r4,
    "kelvin/px665-r4": px665_r4,
    "kelvin/tx119-r1": tx119_r1,
    "kelvin/wx394-r2": wx394_r2,
    "kelvin/bx492-r3": bx492_r3,
    "kelvin/hx30-r1": hx30_r1,
    "kelvin/hx724-r2": hx724_r2,
    "kelvin/ax202-r3": ax202_r3,
    "kelvin/tx99-r3": tx99_r3,
    "kelvin/tx73-r1": tx73_r1,
    "kelvin/hx590-r1": hx590_r1,
    "kelvin/wx230-r3": wx230_r3,
    "kelvin/wx290-r1": wx290_r1,
    "kelvin/px349-r4": px349_r4,
    "kelvin/ax846-r3": ax846_r3,
    "kelvin/hx637-r3": hx637_r3,
    "kelvin/ax128-r1": ax128_r1,
    "kelvin/bx81-r3": bx81_r3,
    "kelvin/ax478-r3": ax478_r3,
    "kelvin/px713-r3": px713_r3,
    "kelvin/tx740-r1": tx740_r1,
    "kelvin/hx409-r3": hx409_r3,
    "kelvin/tx639-r3": tx639_r3,
    "kelvin/bx451-r2": bx451_r2,
    "kelvin/px551-r3": px551_r3,
    "kelvin/hx746-r1": hx746_r1,
    "kelvin/ax996-r1": ax996_r1,
    "kelvin/hx764-r2": hx764_r2,
    "kelvin/px1-r1": px1_r1,
    "kelvin/hx568-r3": hx568_r3,
    "kelvin/ax777-r1": ax777_r1,
    "kelvin/bx7-r4": bx7_r4,
    "kelvin/wx634-r2": wx634_r2,
    "kelvin/wx655-r1": wx655_r1,
    "kelvin/ax168-r4": ax168_r4,
    "kelvin/bx22-r2": bx22_r2,
    "kelvin/ax915-r2": ax915_r2,
    "kelvin/hx579-r1": hx579_r1,
    "kelvin/tx894-r4": tx894_r4,
    "kelvin/tx260-r2": tx260_r2,
    "kelvin/ax798-r3": ax798_r3,
    "kelvin/wx506-r1": wx506_r1,
    "kelvin/px603-r1": px603_r1,
    "kelvin/hx426-r4": hx426_r4,
    "kelvin/tx755-r4": tx755_r4,
    "kelvin/wx568-r3": wx568_r3,
    "kelvin/ax938-r3": ax938_r3,
    "kelvin/wx338-r2": wx338_r2,
    "kelvin/bx64-r1": bx64_r1,
    "kelvin/ax507-r1": ax507_r1,
    "kelvin/wx19-r1": wx19_r1,
    "kelvin/bx338-r2": bx338_r2,
    "kelvin/px643-r4": px643_r4,
    "kelvin/ax395-r1": ax395_r1,
    "kelvin/tx150-r2": tx150_r2,
    "kelvin/px196-r2": px196_r2,
    "kelvin/tx479-r1": tx479_r1,
    "kelvin/tx79-r2": tx79_r2,
    "kelvin/tx657-r3": tx657_r3,
    "kelvin/bx732-r1": bx732_r1,
    "kelvin/tx199-r1": tx199_r1,
    "kelvin/tx750-r3": tx750_r3,
    "kelvin/hx399-r1": hx399_r1,
    "kelvin/px765-r4": px765_r4,
    "kelvin/wx457-r2": wx457_r2,
    "kelvin/px323-r4": px323_r4,
    "kelvin/tx304-r2": tx304_r2,
    "kelvin/px851-r2": px851_r2,
    "kelvin/hx738-r3": hx738_r3,
    "kelvin/hx229-r4": hx229_r4,
    "kelvin/bx886-r1": bx886_r1,
    "kelvin/px353-r2": px353_r2,
    "kelvin/ax254-r3": ax254_r3,
    "kelvin/ax178-r4": ax178_r4,
    "kelvin/px608-r2": px608_r2,
    "kelvin/bx154-r4": bx154_r4,
    "kelvin/tx726-r2": tx726_r2,
    "kelvin/bx82-r4": bx82_r4,
    "kelvin/wx984-r1": wx984_r1,
    "kelvin/hx827-r1": hx827_r1,
    "kelvin/ax935-r2": ax935_r2,
    "kelvin/hx734-r3": hx734_r3,
    "kelvin/wx885-r3": wx885_r3,
    "kelvin/wx879-r3": wx879_r3,
    "kelvin/px23-r2": px23_r2,
    "kelvin/ax949-r1": ax949_r1,
    "kelvin/tx651-r4": tx651_r4,
    "kelvin/bx733-r3": bx733_r3,
    "kelvin/wx398-r1": wx398_r1,
    "kelvin/tx668-r4": tx668_r4,
    "kelvin/ax211-r1": ax211_r1,
    "kelvin/px583-r3": px583_r3,
    "kelvin/hx395-r4": hx395_r4,
    "kelvin/hx187-r2": hx187_r2,
    "kelvin/tx260-r1": tx260_r1,
    "kelvin/wx93-r1": wx93_r1,
    "kelvin/bx51-r3": bx51_r3,
    "kelvin/hx940-r1": hx940_r1,
    "kelvin/wx670-r1": wx670_r1,
    "kelvin/px761-r4": px761_r4,
    "kelvin/bx933-r4": bx933_r4,
    "kelvin/wx974-r3": wx974_r3,
    "kelvin/ax832-r4": ax832_r4,
    "kelvin/ax478-r4": ax478_r4,
    "kelvin/hx341-r4": hx341_r4,
    "kelvin/bx576-r4": bx576_r4,
    "kelvin/ax626-r3": ax626_r3,
    "kelvin/wx95-r3": wx95_r3,
    "kelvin/tx193-r2": tx193_r2,
    "kelvin/wx997-r3": wx997_r3,
    "kelvin/tx18-r2": tx18_r2,
    "kelvin/tx567-r3": tx567_r3,
    "kelvin/px332-r4": px332_r4,
    "kelvin/ax216-r4": ax216_r4,
    "kelvin/hx309-r4": hx309_r4,
    "kelvin/wx694-r3": wx694_r3,
    "kelvin/ax176-r3": ax176_r3,
    "kelvin/bx515-r4": bx515_r4,
    "kelvin/bx890-r1": bx890_r1,
    "kelvin/wx746-r3": wx746_r3,
    "kelvin/wx352-r3": wx352_r3,
    "kelvin/tx264-r4": tx264_r4,
    "kelvin/tx225-r1": tx225_r1,
    "kelvin/hx360-r4": hx360_r4,
    "kelvin/hx225-r4": hx225_r4,
    "kelvin/hx536-r2": hx536_r2,
    "kelvin/wx57-r3": wx57_r3,
    "kelvin/bx277-r4": bx277_r4,
    "kelvin/px798-r1": px798_r1,
    "kelvin/wx595-r2": wx595_r2,
    "kelvin/ax310-r3": ax310_r3,
    "kelvin/hx163-r1": hx163_r1,
    "kelvin/px701-r1": px701_r1,
    "kelvin/tx225-r4": tx225_r4,
    "kelvin/wx609-r1": wx609_r1,
    "kelvin/hx242-r1": hx242_r1,
    "kelvin/tx686-r2": tx686_r2,
    "kelvin/hx427-r4": hx427_r4,
    "kelvin/wx363-r1": wx363_r1,
    "kelvin/tx104-r3": tx104_r3,
    "kelvin/wx416-r4": wx416_r4,
    "kelvin/hx830-r3": hx830_r3,
    "kelvin/wx619-r4": wx619_r4,
    "kelvin/tx984-r1": tx984_r1,
    "kelvin/bx141-r1": bx141_r1,
    "kelvin/ax182-r2": ax182_r2,
    "kelvin/hx5-r1": hx5_r1,
    "kelvin/hx231-r3": hx231_r3,
    "kelvin/ax796-r1": ax796_r1,
    "kelvin/tx29-r4": tx29_r4,
    "kelvin/hx152-r4": hx152_r4,
    "kelvin/px247-r4": px247_r4,
    "kelvin/wx510-r4": wx510_r4,
    "kelvin/tx336-r3": tx336_r3,
    "kelvin/wx616-r2": wx616_r2,
    "kelvin/hx381-r4": hx381_r4,
    "kelvin/hx954-r1": hx954_r1,
    "kelvin/ax341-r2": ax341_r2,
    "kelvin/wx94-r2": wx94_r2,
    "kelvin/ax146-r2": ax146_r2,
    "kelvin/hx88-r4": hx88_r4,
    "kelvin/wx288-r2": wx288_r2,
    "kelvin/tx518-r2": tx518_r2,
    "kelvin/bx502-r1": bx502_r1,
    "kelvin/tx466-r3": tx466_r3,
    "kelvin/bx730-r1": bx730_r1,
    "kelvin/ax674-r1": ax674_r1,
    "kelvin/ax552-r4": ax552_r4,
    "kelvin/hx792-r1": hx792_r1,
    "kelvin/px557-r3": px557_r3,
    "kelvin/ax585-r4": ax585_r4,
    "kelvin/ax984-r3": ax984_r3,
    "kelvin/bx306-r1": bx306_r1,
    "kelvin/wx787-r2": wx787_r2,
    "kelvin/bx210-r3": bx210_r3,
    "kelvin/bx680-r4": bx680_r4,
    "kelvin/tx338-r1": tx338_r1,
    "kelvin/hx138-r4": hx138_r4,
    "kelvin/tx30-r4": tx30_r4,
    "kelvin/tx785-r2": tx785_r2,
    "kelvin/ax321-r2": ax321_r2,
    "kelvin/ax592-r3": ax592_r3,
    "kelvin/px688-r3": px688_r3,
    "kelvin/tx580-r4": tx580_r4,
    "kelvin/tx253-r4": tx253_r4,
    "kelvin/bx991-r1": bx991_r1,
    "kelvin/tx598-r4": tx598_r4,
    "kelvin/ax758-r1": ax758_r1,
    "kelvin/tx869-r1": tx869_r1,
    "kelvin/ax820-r3": ax820_r3,
    "kelvin/hx970-r3": hx970_r3,
    "kelvin/ax717-r4": ax717_r4,
    "kelvin/wx732-r3": wx732_r3,
    "kelvin/wx929-r4": wx929_r4,
    "kelvin/bx609-r1": bx609_r1,
    "kelvin/ax634-r3": ax634_r3,
    "kelvin/bx308-r3": bx308_r3,
    "kelvin/ax114-r2": ax114_r2,
    "kelvin/px384-r4": px384_r4,
    "kelvin/px331-r3": px331_r3,
    "kelvin/hx369-r1": hx369_r1,
    "kelvin/px514-r3": px514_r3,
    "kelvin/bx468-r4": bx468_r4,
    "kelvin/wx636-r2": wx636_r2,
    "kelvin/bx996-r4": bx996_r4,
    "kelvin/px300-r2": px300_r2,
    "kelvin/ax911-r4": ax911_r4,
    "kelvin/ax158-r1": ax158_r1,
    "kelvin/ax128-r3": ax128_r3,
    "kelvin/hx10-r1": hx10_r1,
    "kelvin/px906-r1": px906_r1,
    "kelvin/tx848-r4": tx848_r4,
    "kelvin/tx615-r2": tx615_r2,
    "kelvin/wx755-r2": wx755_r2,
    "kelvin/wx173-r3": wx173_r3,
    "kelvin/hx668-r2": hx668_r2,
    "kelvin/ax916-r3": ax916_r3,
    "kelvin/bx940-r4": bx940_r4,
    "kelvin/wx510-r1": wx510_r1,
    "kelvin/px69-r4": px69_r4,
    "kelvin/px431-r2": px431_r2,
    "kelvin/tx329-r1": tx329_r1,
    "kelvin/wx356-r3": wx356_r3,
    "kelvin/ax614-r1": ax614_r1,
    "kelvin/ax568-r2": ax568_r2,
    "kelvin/ax102-r4": ax102_r4,
    "kelvin/wx103-r3": wx103_r3,
    "kelvin/px176-r3": px176_r3,
    "kelvin/hx683-r2": hx683_r2,
    "kelvin/bx477-r2": bx477_r2,
    "kelvin/wx495-r4": wx495_r4,
    "kelvin/bx978-r1": bx978_r1,
    "kelvin/tx148-r1": tx148_r1,
    "kelvin/tx865-r2": tx865_r2,
    "kelvin/tx349-r3": tx349_r3,
    "kelvin/ax48-r3": ax48_r3,
    "kelvin/tx937-r2": tx937_r2,
    "kelvin/ax514-r3": ax514_r3,
    "kelvin/wx352-r2": wx352_r2,
    "kelvin/hx476-r4": hx476_r4,
    "kelvin/bx897-r4": bx897_r4,
    "kelvin/tx403-r4": tx403_r4,
    "kelvin/px223-r1": px223_r1,
    "kelvin/tx863-r1": tx863_r1,
    "kelvin/hx247-r2": hx247_r2,
    "kelvin/ax746-r1": ax746_r1,
    "kelvin/px860-r1": px860_r1,
    "kelvin/tx143-r3": tx143_r3,
    "kelvin/wx367-r2": wx367_r2,
    "kelvin/wx239-r1": wx239_r1,
    "kelvin/px173-r4": px173_r4,
    "kelvin/wx426-r3": wx426_r3,
    "kelvin/bx131-r1": bx131_r1,
    "kelvin/wx439-r2": wx439_r2,
    "kelvin/px78-r2": px78_r2,
    "kelvin/tx808-r2": tx808_r2,
    "kelvin/bx546-r2": bx546_r2,
    "kelvin/wx485-r1": wx485_r1,
    "kelvin/wx997-r2": wx997_r2,
    "kelvin/px824-r1": px824_r1,
    "kelvin/wx913-r2": wx913_r2,
    "kelvin/hx143-r4": hx143_r4,
    "kelvin/ax79-r1": ax79_r1,
    "kelvin/px367-r4": px367_r4,
    "kelvin/tx126-r1": tx126_r1,
    "kelvin/tx869-r4": tx869_r4,
    "kelvin/hx328-r3": hx328_r3,
    "kelvin/px738-r3": px738_r3,
    "kelvin/bx510-r3": bx510_r3,
    "kelvin/ax537-r2": ax537_r2,
    "kelvin/wx424-r1": wx424_r1,
    "kelvin/px151-r4": px151_r4,
    "kelvin/wx21-r2": wx21_r2,
    "kelvin/tx118-r4": tx118_r4,
    "kelvin/hx813-r3": hx813_r3,
    "kelvin/wx715-r1": wx715_r1,
    "kelvin/hx608-r2": hx608_r2,
    "kelvin/hx573-r3": hx573_r3,
    "kelvin/hx477-r1": hx477_r1,
    "kelvin/tx974-r1": tx974_r1,
    "kelvin/tx365-r3": tx365_r3,
    "kelvin/bx161-r2": bx161_r2,
    "kelvin/px417-r4": px417_r4,
    "kelvin/tx669-r1": tx669_r1,
    "kelvin/wx421-r3": wx421_r3,
    "kelvin/bx197-r3": bx197_r3,
    "kelvin/bx161-r3": bx161_r3,
    "kelvin/px166-r4": px166_r4,
    "kelvin/hx938-r4": hx938_r4,
    "kelvin/tx770-r2": tx770_r2,
    "kelvin/px437-r2": px437_r2,
    "kelvin/hx948-r3": hx948_r3,
    "kelvin/hx380-r1": hx380_r1,
    "kelvin/bx53-r1": bx53_r1,
    "kelvin/px346-r2": px346_r2,
    "kelvin/tx558-r4": tx558_r4,
    "kelvin/bx376-r3": bx376_r3,
    "kelvin/bx243-r4": bx243_r4,
    "kelvin/wx208-r2": wx208_r2,
    "kelvin/bx450-r3": bx450_r3,
    "kelvin/bx704-r2": bx704_r2,
    "kelvin/wx86-r4": wx86_r4,
    "kelvin/wx765-r4": wx765_r4,
    "kelvin/wx249-r1": wx249_r1,
    "kelvin/bx8-r3": bx8_r3,
    "kelvin/px601-r4": px601_r4,
    "kelvin/tx53-r3": tx53_r3,
    "kelvin/bx933-r1": bx933_r1,
    "kelvin/tx792-r1": tx792_r1,
    "kelvin/ax442-r3": ax442_r3,
    "kelvin/wx110-r3": wx110_r3,
    "kelvin/wx149-r2": wx149_r2,
    "kelvin/bx691-r4": bx691_r4,
    "kelvin/px679-r4": px679_r4,
    "kelvin/wx82-r3": wx82_r3,
    "kelvin/px197-r2": px197_r2,
    "kelvin/wx962-r3": wx962_r3,
    "kelvin/wx318-r2": wx318_r2,
    "kelvin/px320-r3": px320_r3,
    "kelvin/tx50-r4": tx50_r4,
    "kelvin/hx193-r2": hx193_r2,
    "kelvin/ax705-r2": ax705_r2,
    "kelvin/wx376-r2": wx376_r2,
    "kelvin/tx856-r1": tx856_r1,
    "kelvin/hx68-r4": hx68_r4,
    "kelvin/ax251-r2": ax251_r2,
    "kelvin/px113-r1": px113_r1,
    "kelvin/wx987-r2": wx987_r2,
    "kelvin/bx957-r4": bx957_r4,
    "kelvin/ax300-r4": ax300_r4,
    "kelvin/hx43-r1": hx43_r1,
    "kelvin/wx332-r4": wx332_r4,
    "kelvin/px331-r2": px331_r2,
    "kelvin/px121-r2": px121_r2,
    "kelvin/ax774-r1": ax774_r1,
    "kelvin/bx85-r1": bx85_r1,
    "kelvin/hx483-r4": hx483_r4,
    "kelvin/hx373-r2": hx373_r2,
    "kelvin/bx32-r2": bx32_r2,
    "kelvin/px519-r3": px519_r3,
    "kelvin/wx138-r1": wx138_r1,
    "kelvin/tx889-r2": tx889_r2,
    "kelvin/bx160-r1": bx160_r1,
    "kelvin/ax32-r3": ax32_r3,
    "kelvin/tx553-r1": tx553_r1,
    "kelvin/wx665-r2": wx665_r2,
    "kelvin/ax959-r1": ax959_r1,
    "kelvin/ax384-r1": ax384_r1,
    "kelvin/wx227-r2": wx227_r2,
    "kelvin/bx576-r3": bx576_r3,
    "kelvin/px364-r4": px364_r4,
    "kelvin/px14-r1": px14_r1,
    "kelvin/wx848-r4": wx848_r4,
    "kelvin/bx538-r2": bx538_r2,
    "kelvin/bx848-r4": bx848_r4,
    "kelvin/tx934-r3": tx934_r3,
    "kelvin/hx67-r3": hx67_r3,
    "kelvin/wx419-r2": wx419_r2,
    "kelvin/hx968-r2": hx968_r2,
    "kelvin/bx179-r1": bx179_r1,
    "kelvin/px952-r2": px952_r2,
    "kelvin/tx706-r1": tx706_r1,
    "kelvin/tx58-r4": tx58_r4,
    "kelvin/bx764-r4": bx764_r4,
    "kelvin/tx646-r3": tx646_r3,
    "kelvin/px115-r3": px115_r3,
    "kelvin/hx850-r3": hx850_r3,
    "kelvin/wx346-r4": wx346_r4,
    "kelvin/hx301-r3": hx301_r3,
    "kelvin/tx287-r1": tx287_r1,
    "kelvin/wx582-r3": wx582_r3,
    "kelvin/bx255-r2": bx255_r2,
    "kelvin/bx4-r3": bx4_r3,
    "kelvin/tx669-r2": tx669_r2,
    "kelvin/wx981-r3": wx981_r3,
    "kelvin/wx514-r2": wx514_r2,
    "kelvin/px396-r2": px396_r2,
    "kelvin/bx586-r3": bx586_r3,
    "kelvin/wx210-r2": wx210_r2,
    "kelvin/px648-r4": px648_r4,
    "kelvin/wx566-r2": wx566_r2,
    "kelvin/tx576-r4": tx576_r4,
    "kelvin/bx689-r3": bx689_r3,
    "kelvin/ax275-r2": ax275_r2,
    "kelvin/bx350-r2": bx350_r2,
    "kelvin/wx932-r1": wx932_r1,
    "kelvin/tx627-r3": tx627_r3,
    "kelvin/wx528-r2": wx528_r2,
    "kelvin/tx114-r4": tx114_r4,
    "kelvin/bx404-r3": bx404_r3,
    "kelvin/bx802-r2": bx802_r2,
    "kelvin/ax825-r3": ax825_r3,
    "kelvin/bx478-r2": bx478_r2,
    "kelvin/wx565-r2": wx565_r2,
    "kelvin/hx51-r2": hx51_r2,
    "kelvin/tx673-r3": tx673_r3,
    "kelvin/hx99-r4": hx99_r4,
    "kelvin/px30-r2": px30_r2,
    "kelvin/wx670-r4": wx670_r4,
    "kelvin/px475-r1": px475_r1,
    "kelvin/px159-r4": px159_r4,
    "kelvin/wx284-r4": wx284_r4,
    "kelvin/ax971-r2": ax971_r2,
    "kelvin/wx952-r2": wx952_r2,
    "kelvin/px406-r4": px406_r4,
    "kelvin/hx388-r3": hx388_r3,
    "kelvin/ax453-r4": ax453_r4,
    "kelvin/ax402-r3": ax402_r3,
    "kelvin/wx157-r4": wx157_r4,
    "kelvin/tx445-r4": tx445_r4,
    "kelvin/wx196-r2": wx196_r2,
    "kelvin/wx468-r4": wx468_r4,
    "kelvin/bx426-r4": bx426_r4,
    "kelvin/wx602-r1": wx602_r1,
    "kelvin/px585-r1": px585_r1,
    "kelvin/bx811-r1": bx811_r1,
    "kelvin/px95-r4": px95_r4,
    "kelvin/hx932-r3": hx932_r3,
    "kelvin/tx978-r4": tx978_r4,
    "kelvin/px90-r4": px90_r4,
    "kelvin/px209-r3": px209_r3,
    "kelvin/px603-r3": px603_r3,
}
