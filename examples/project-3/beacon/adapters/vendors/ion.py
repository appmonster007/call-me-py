"""Calibration adapters for Ion sensors.

Each adapter applies the vendor's gain and offset, then clamps the value to the range the
sensor is specified for. Models are looked up by ``"ion/<model>"``.
"""
from __future__ import annotations

from ...core import pipe
from ...models import Reading
from ..helpers import Adapter, bounded, scaled, shifted


def ax173_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, 0.5), lambda r: bounded(r, -41.2, 102.5))


def bx366_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, -0.51), lambda r: bounded(r, -53.6, 110.4))


def px995_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, 0.05), lambda r: bounded(r, -22.1, 105.1))


def wx130_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, -0.3), lambda r: bounded(r, -35.5, 115.4))


def px859_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, 0.38), lambda r: bounded(r, -55.0, 110.3))


def hx344_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, 0.28), lambda r: bounded(r, -29.5, 113.5))


def wx606_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, 0.13), lambda r: bounded(r, -45.7, 88.0))


def px525_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, 0.27), lambda r: bounded(r, -42.3, 105.0))


def tx981_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.994), lambda r: shifted(r, 0.02), lambda r: bounded(r, -50.3, 101.5))


def tx861_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, 0.13), lambda r: bounded(r, -43.7, 103.1))


def wx563_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, -0.22), lambda r: bounded(r, -28.0, 92.0))


def tx844_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0046), lambda r: shifted(r, -0.41), lambda r: bounded(r, -21.0, 99.9))


def tx104_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, -0.38), lambda r: bounded(r, -55.8, 112.9))


def px854_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, 0.45), lambda r: bounded(r, -53.9, 96.6))


def wx251_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, 0.04), lambda r: bounded(r, -55.4, 100.2))


def hx715_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0037), lambda r: shifted(r, 0.28), lambda r: bounded(r, -45.7, 85.5))


def ax205_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, 0.42), lambda r: bounded(r, -55.4, 89.1))


def tx937_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, -0.3), lambda r: bounded(r, -43.0, 93.6))


def tx783_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, 0.54), lambda r: bounded(r, -30.9, 111.8))


def bx677_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, -0.14), lambda r: bounded(r, -52.3, 93.8))


def wx11_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.44), lambda r: bounded(r, -48.7, 112.2))


def hx675_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, -0.37), lambda r: bounded(r, -28.8, 99.2))


def tx583_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, 0.24), lambda r: bounded(r, -56.3, 110.9))


def bx740_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, 0.39), lambda r: bounded(r, -55.8, 95.9))


def ax644_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, 0.04), lambda r: bounded(r, -20.4, 81.2))


def px202_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, -0.26), lambda r: bounded(r, -22.2, 109.4))


def tx682_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, 0.28), lambda r: bounded(r, -30.3, 97.9))


def px225_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, 0.17), lambda r: bounded(r, -47.9, 100.8))


def wx86_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, 0.16), lambda r: bounded(r, -36.2, 97.6))


def tx921_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, 0.13), lambda r: bounded(r, -58.6, 113.6))


def wx168_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, -0.17), lambda r: bounded(r, -45.0, 95.5))


def tx860_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.07), lambda r: bounded(r, -47.7, 84.9))


def tx324_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, 0.31), lambda r: bounded(r, -57.8, 103.0))


def ax59_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, 0.51), lambda r: bounded(r, -43.5, 94.9))


def wx740_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, 0.05), lambda r: bounded(r, -53.6, 110.4))


def bx289_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, 0.32), lambda r: bounded(r, -42.3, 89.7))


def tx750_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, 0.27), lambda r: bounded(r, -33.4, 94.3))


def hx714_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.985), lambda r: shifted(r, 0.56), lambda r: bounded(r, -39.7, 115.6))


def bx306_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, -0.12), lambda r: bounded(r, -56.1, 83.5))


def wx314_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, -0.05), lambda r: bounded(r, -53.2, 91.1))


def px704_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.985), lambda r: shifted(r, 0.22), lambda r: bounded(r, -50.9, 117.0))


def ax297_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, -0.14), lambda r: bounded(r, -52.4, 98.7))


def hx856_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, -0.28), lambda r: bounded(r, -43.0, 87.0))


def tx278_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, -0.49), lambda r: bounded(r, -57.8, 97.4))


def hx802_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.47), lambda r: bounded(r, -26.1, 87.6))


def tx74_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.47), lambda r: bounded(r, -50.2, 91.0))


def bx941_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, 0.19), lambda r: bounded(r, -34.7, 112.1))


def px431_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, -0.17), lambda r: bounded(r, -23.7, 113.8))


def ax182_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, -0.23), lambda r: bounded(r, -34.6, 109.5))


def hx555_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, -0.04), lambda r: bounded(r, -43.1, 96.6))


def hx101_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, 0.23), lambda r: bounded(r, -49.5, 116.3))


def bx218_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, -0.59), lambda r: bounded(r, -52.5, 90.5))


def bx756_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, 0.28), lambda r: bounded(r, -33.3, 111.8))


def hx283_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, -0.57), lambda r: bounded(r, -35.0, 88.0))


def tx212_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0147), lambda r: shifted(r, 0.11), lambda r: bounded(r, -52.6, 110.5))


def bx185_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, -0.35), lambda r: bounded(r, -38.5, 118.1))


def px44_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, -0.01), lambda r: bounded(r, -45.4, 94.2))


def tx874_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, -0.56), lambda r: bounded(r, -42.7, 109.8))


def wx893_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9991), lambda r: shifted(r, -0.19), lambda r: bounded(r, -32.6, 117.1))


def bx384_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, 0.32), lambda r: bounded(r, -59.8, 89.0))


def tx977_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, 0.2), lambda r: bounded(r, -49.9, 96.8))


def hx717_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, -0.53), lambda r: bounded(r, -27.3, 119.4))


def px558_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, 0.08), lambda r: bounded(r, -42.3, 84.8))


def hx324_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, 0.37), lambda r: bounded(r, -32.6, 101.0))


def bx571_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, -0.48), lambda r: bounded(r, -46.4, 93.8))


def tx288_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, -0.31), lambda r: bounded(r, -22.7, 80.5))


def px836_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, 0.46), lambda r: bounded(r, -50.6, 98.7))


def bx386_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, -0.44), lambda r: bounded(r, -54.5, 89.0))


def ax581_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, 0.51), lambda r: bounded(r, -59.8, 84.4))


def wx260_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, 0.09), lambda r: bounded(r, -36.6, 88.1))


def tx678_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, -0.29), lambda r: bounded(r, -24.2, 84.4))


def tx649_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, -0.52), lambda r: bounded(r, -49.4, 84.5))


def hx985_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, 0.58), lambda r: bounded(r, -29.3, 93.7))


def tx515_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, 0.55), lambda r: bounded(r, -27.5, 80.4))


def tx520_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, 0.48), lambda r: bounded(r, -33.5, 106.9))


def ax167_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, -0.23), lambda r: bounded(r, -39.1, 115.3))


def wx390_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.15), lambda r: bounded(r, -47.7, 112.3))


def wx132_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, -0.52), lambda r: bounded(r, -30.1, 88.2))


def px753_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, 0.1), lambda r: bounded(r, -35.7, 109.6))


def wx721_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, -0.56), lambda r: bounded(r, -44.1, 88.5))


def ax741_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.58), lambda r: bounded(r, -28.7, 96.6))


def hx454_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, -0.24), lambda r: bounded(r, -50.1, 118.5))


def ax51_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, 0.41), lambda r: bounded(r, -50.0, 85.7))


def px15_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, 0.13), lambda r: bounded(r, -41.4, 89.4))


def ax938_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, -0.48), lambda r: bounded(r, -21.8, 99.6))


def bx486_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, -0.33), lambda r: bounded(r, -29.5, 80.4))


def ax60_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, -0.25), lambda r: bounded(r, -54.2, 84.6))


def px953_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, -0.21), lambda r: bounded(r, -28.9, 80.5))


def px309_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, 0.16), lambda r: bounded(r, -53.2, 106.6))


def ax168_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, -0.11), lambda r: bounded(r, -50.4, 118.9))


def hx307_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, 0.34), lambda r: bounded(r, -58.6, 98.1))


def ax936_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0036), lambda r: shifted(r, 0.59), lambda r: bounded(r, -53.8, 96.2))


def ax478_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, -0.4), lambda r: bounded(r, -54.7, 113.0))


def bx706_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, -0.56), lambda r: bounded(r, -39.8, 116.4))


def bx312_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, 0.43), lambda r: bounded(r, -36.8, 95.2))


def bx71_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, 0.52), lambda r: bounded(r, -42.7, 90.0))


def wx148_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, -0.19), lambda r: bounded(r, -50.8, 111.2))


def wx724_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, -0.31), lambda r: bounded(r, -28.2, 100.8))


def hx995_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9897), lambda r: shifted(r, 0.43), lambda r: bounded(r, -31.1, 118.6))


def ax380_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, -0.42), lambda r: bounded(r, -33.2, 93.9))


def px693_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.26), lambda r: bounded(r, -29.1, 108.6))


def tx723_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, 0.55), lambda r: bounded(r, -44.1, 110.1))


def hx518_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.04), lambda r: bounded(r, -41.0, 103.2))


def px364_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, -0.3), lambda r: bounded(r, -44.4, 93.6))


def wx546_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, 0.31), lambda r: bounded(r, -40.9, 97.9))


def tx517_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, -0.4), lambda r: bounded(r, -52.1, 113.8))


def hx678_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, 0.31), lambda r: bounded(r, -39.6, 104.8))


def hx425_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, 0.01), lambda r: bounded(r, -24.5, 91.4))


def tx373_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, 0.15), lambda r: bounded(r, -47.5, 117.2))


def ax906_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.2), lambda r: bounded(r, -42.6, 92.5))


def bx898_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, 0.2), lambda r: bounded(r, -40.9, 118.2))


def px843_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, -0.04), lambda r: bounded(r, -31.3, 89.6))


def ax24_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, -0.36), lambda r: bounded(r, -25.3, 88.2))


def tx44_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, 0.12), lambda r: bounded(r, -57.2, 111.2))


def px220_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, 0.45), lambda r: bounded(r, -30.5, 81.7))


def wx600_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, 0.45), lambda r: bounded(r, -37.0, 98.9))


def ax487_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, -0.6), lambda r: bounded(r, -43.4, 100.0))


def wx435_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, 0.08), lambda r: bounded(r, -56.7, 117.0))


def hx625_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, 0.41), lambda r: bounded(r, -20.3, 105.2))


def bx13_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, -0.01), lambda r: bounded(r, -46.3, 106.0))


def px461_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, 0.38), lambda r: bounded(r, -42.4, 104.2))


def hx739_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, -0.2), lambda r: bounded(r, -50.2, 89.6))


def wx166_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, -0.1), lambda r: bounded(r, -50.4, 109.8))


def ax270_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, 0.57), lambda r: bounded(r, -46.8, 107.6))


def ax150_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, 0.05), lambda r: bounded(r, -34.7, 86.2))


def tx228_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, -0.56), lambda r: bounded(r, -54.6, 104.7))


def px643_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, 0.57), lambda r: bounded(r, -47.0, 96.9))


def wx773_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, -0.3), lambda r: bounded(r, -39.0, 80.5))


def px805_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, -0.03), lambda r: bounded(r, -43.9, 100.7))


def px336_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, -0.54), lambda r: bounded(r, -34.3, 83.7))


def ax513_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, -0.29), lambda r: bounded(r, -24.4, 101.3))


def bx924_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, -0.2), lambda r: bounded(r, -45.1, 97.3))


def ax493_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, -0.28), lambda r: bounded(r, -45.3, 96.0))


def ax620_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0021), lambda r: shifted(r, -0.6), lambda r: bounded(r, -51.1, 96.4))


def wx267_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.28), lambda r: bounded(r, -29.8, 99.6))


def px387_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, 0.4), lambda r: bounded(r, -26.0, 97.8))


def ax66_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, 0.16), lambda r: bounded(r, -43.7, 97.8))


def wx35_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, -0.39), lambda r: bounded(r, -34.9, 118.6))


def wx574_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, 0.35), lambda r: bounded(r, -47.3, 98.7))


def wx380_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.5), lambda r: bounded(r, -38.3, 98.3))


def px190_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, 0.23), lambda r: bounded(r, -21.5, 109.3))


def wx349_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, 0.44), lambda r: bounded(r, -29.5, 83.4))


def hx687_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, 0.17), lambda r: bounded(r, -56.2, 89.8))


def ax950_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, 0.34), lambda r: bounded(r, -45.3, 94.6))


def bx654_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, -0.48), lambda r: bounded(r, -36.8, 83.4))


def hx269_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, 0.43), lambda r: bounded(r, -31.9, 80.2))


def px286_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, 0.55), lambda r: bounded(r, -45.4, 104.9))


def ax538_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0032), lambda r: shifted(r, -0.26), lambda r: bounded(r, -53.7, 99.5))


def wx716_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, 0.17), lambda r: bounded(r, -57.5, 88.8))


def px216_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, -0.38), lambda r: bounded(r, -21.4, 97.1))


def wx846_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, 0.24), lambda r: bounded(r, -46.6, 115.4))


def hx26_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0024), lambda r: shifted(r, -0.24), lambda r: bounded(r, -38.2, 116.5))


def ax352_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, -0.27), lambda r: bounded(r, -55.5, 85.5))


def px949_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, -0.57), lambda r: bounded(r, -39.3, 109.8))


def bx179_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, -0.52), lambda r: bounded(r, -52.9, 100.5))


def tx332_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, -0.12), lambda r: bounded(r, -49.4, 119.1))


def bx510_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, -0.57), lambda r: bounded(r, -38.3, 90.8))


def wx237_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, 0.34), lambda r: bounded(r, -22.2, 101.6))


def ax896_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, -0.24), lambda r: bounded(r, -34.9, 88.9))


def wx538_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, -0.03), lambda r: bounded(r, -22.1, 92.6))


def wx554_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, -0.5), lambda r: bounded(r, -48.7, 90.2))


def wx219_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.52), lambda r: bounded(r, -57.8, 117.2))


def bx635_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.16), lambda r: bounded(r, -56.1, 83.5))


def ax862_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, -0.57), lambda r: bounded(r, -42.6, 83.7))


def px680_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, 0.15), lambda r: bounded(r, -37.0, 108.4))


def bx686_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, 0.19), lambda r: bounded(r, -41.9, 109.9))


def hx271_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, -0.52), lambda r: bounded(r, -25.3, 82.7))


def bx111_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9995), lambda r: shifted(r, -0.46), lambda r: bounded(r, -44.3, 96.7))


def ax471_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.38), lambda r: bounded(r, -46.4, 84.6))


def ax576_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, 0.43), lambda r: bounded(r, -29.1, 91.2))


def ax665_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, -0.06), lambda r: bounded(r, -23.2, 113.4))


def ax759_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, 0.47), lambda r: bounded(r, -57.9, 87.3))


def wx390_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, -0.45), lambda r: bounded(r, -58.0, 93.7))


def bx51_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, -0.17), lambda r: bounded(r, -23.9, 114.1))


def px983_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, 0.24), lambda r: bounded(r, -23.8, 116.5))


def tx39_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, 0.41), lambda r: bounded(r, -57.0, 84.3))


def hx708_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, 0.41), lambda r: bounded(r, -26.9, 119.4))


def ax628_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, 0.49), lambda r: bounded(r, -35.8, 115.1))


def hx851_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, 0.3), lambda r: bounded(r, -53.3, 82.4))


def ax250_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, -0.19), lambda r: bounded(r, -52.1, 112.4))


def ax431_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, -0.17), lambda r: bounded(r, -51.1, 81.6))


def tx391_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, 0.02), lambda r: bounded(r, -44.9, 84.5))


def hx465_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, 0.58), lambda r: bounded(r, -56.5, 95.9))


def hx657_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, 0.17), lambda r: bounded(r, -23.7, 98.7))


def px386_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, -0.35), lambda r: bounded(r, -55.2, 118.6))


def px612_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, 0.15), lambda r: bounded(r, -39.6, 118.5))


def px732_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, -0.59), lambda r: bounded(r, -50.8, 96.6))


def ax443_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, 0.41), lambda r: bounded(r, -33.7, 111.2))


def hx428_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, -0.48), lambda r: bounded(r, -20.3, 109.3))


def hx788_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, 0.24), lambda r: bounded(r, -37.9, 98.9))


def ax32_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.1), lambda r: bounded(r, -29.7, 117.8))


def bx171_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, 0.48), lambda r: bounded(r, -46.8, 89.3))


def bx490_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, -0.59), lambda r: bounded(r, -37.9, 103.7))


def hx37_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, 0.2), lambda r: bounded(r, -22.3, 100.5))


def ax83_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, -0.27), lambda r: bounded(r, -56.8, 90.4))


def px423_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, 0.06), lambda r: bounded(r, -34.0, 94.4))


def hx239_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, -0.47), lambda r: bounded(r, -32.3, 112.6))


def px536_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.44), lambda r: bounded(r, -58.8, 96.6))


def ax999_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, -0.08), lambda r: bounded(r, -29.1, 101.1))


def ax492_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, 0.25), lambda r: bounded(r, -59.7, 114.3))


def hx246_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, 0.13), lambda r: bounded(r, -34.4, 97.8))


def px347_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, -0.44), lambda r: bounded(r, -53.2, 84.5))


def ax876_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, -0.04), lambda r: bounded(r, -47.7, 92.1))


def px234_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, 0.36), lambda r: bounded(r, -24.3, 92.1))


def tx994_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9897), lambda r: shifted(r, 0.18), lambda r: bounded(r, -53.7, 90.0))


def tx699_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, -0.1), lambda r: bounded(r, -48.1, 84.9))


def tx698_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.44), lambda r: bounded(r, -27.0, 100.7))


def wx523_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, 0.27), lambda r: bounded(r, -41.9, 94.8))


def tx913_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, -0.47), lambda r: bounded(r, -50.9, 81.1))


def ax443_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, 0.58), lambda r: bounded(r, -26.9, 111.4))


def bx213_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0047), lambda r: shifted(r, 0.59), lambda r: bounded(r, -30.0, 87.9))


def tx634_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, -0.09), lambda r: bounded(r, -41.2, 106.6))


def tx43_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, -0.47), lambda r: bounded(r, -27.0, 92.4))


def bx473_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, 0.23), lambda r: bounded(r, -54.0, 100.4))


def hx950_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, -0.18), lambda r: bounded(r, -33.5, 98.7))


def tx575_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0024), lambda r: shifted(r, 0.12), lambda r: bounded(r, -40.0, 91.7))


def hx883_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.36), lambda r: bounded(r, -27.0, 80.8))


def tx462_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, -0.32), lambda r: bounded(r, -20.6, 108.9))


def px560_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.54), lambda r: bounded(r, -24.2, 81.3))


def px572_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.34), lambda r: bounded(r, -42.0, 113.9))


def px724_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, 0.41), lambda r: bounded(r, -49.1, 90.6))


def ax623_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, -0.23), lambda r: bounded(r, -50.9, 90.1))


def tx797_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, 0.13), lambda r: bounded(r, -20.6, 88.1))


def px549_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, 0.41), lambda r: bounded(r, -44.8, 114.0))


def tx813_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, -0.14), lambda r: bounded(r, -54.5, 108.2))


def ax782_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, 0.34), lambda r: bounded(r, -33.3, 108.9))


def px649_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, -0.25), lambda r: bounded(r, -20.4, 89.2))


def tx608_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, 0.15), lambda r: bounded(r, -44.7, 81.6))


def wx906_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0147), lambda r: shifted(r, -0.02), lambda r: bounded(r, -59.2, 99.0))


def hx752_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, -0.52), lambda r: bounded(r, -46.2, 100.2))


def wx250_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, -0.56), lambda r: bounded(r, -42.9, 101.0))


def bx358_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, 0.48), lambda r: bounded(r, -37.4, 85.9))


def wx587_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, 0.31), lambda r: bounded(r, -42.1, 89.5))


def bx76_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9893), lambda r: shifted(r, 0.58), lambda r: bounded(r, -49.7, 92.2))


def bx717_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9931), lambda r: shifted(r, -0.16), lambda r: bounded(r, -37.5, 106.4))


def bx730_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, -0.18), lambda r: bounded(r, -23.4, 95.7))


def hx772_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, -0.04), lambda r: bounded(r, -53.9, 102.3))


def wx648_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, 0.36), lambda r: bounded(r, -46.8, 104.7))


def tx134_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, -0.03), lambda r: bounded(r, -22.6, 103.7))


def ax255_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, -0.48), lambda r: bounded(r, -26.0, 103.3))


def bx611_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, 0.21), lambda r: bounded(r, -25.6, 103.2))


def tx937_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, 0.34), lambda r: bounded(r, -48.1, 118.5))


def px169_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, 0.05), lambda r: bounded(r, -55.3, 83.6))


def px988_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, 0.57), lambda r: bounded(r, -47.4, 106.7))


def bx18_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, 0.13), lambda r: bounded(r, -53.1, 100.9))


def hx201_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, 0.18), lambda r: bounded(r, -32.1, 113.0))


def px815_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, -0.11), lambda r: bounded(r, -29.5, 89.9))


def hx740_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, 0.1), lambda r: bounded(r, -56.0, 112.4))


def wx789_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9897), lambda r: shifted(r, 0.23), lambda r: bounded(r, -26.0, 95.8))


def wx183_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.42), lambda r: bounded(r, -20.9, 87.9))


def bx962_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, -0.19), lambda r: bounded(r, -48.9, 83.2))


def bx69_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, 0.57), lambda r: bounded(r, -50.3, 89.0))


def ax486_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.12), lambda r: bounded(r, -47.1, 87.3))


def tx929_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, -0.54), lambda r: bounded(r, -47.4, 87.1))


def px628_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, 0.57), lambda r: bounded(r, -49.0, 115.3))


def ax837_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, 0.29), lambda r: bounded(r, -28.5, 96.2))


def hx382_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.32), lambda r: bounded(r, -23.1, 97.3))


def bx209_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, 0.25), lambda r: bounded(r, -45.6, 89.3))


def ax658_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, 0.37), lambda r: bounded(r, -20.7, 108.7))


def px716_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, 0.09), lambda r: bounded(r, -30.2, 93.1))


def wx543_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, 0.02), lambda r: bounded(r, -35.7, 85.3))


def px918_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.42), lambda r: bounded(r, -33.7, 103.1))


def px989_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0077), lambda r: shifted(r, 0.17), lambda r: bounded(r, -51.2, 102.9))


def tx812_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, 0.17), lambda r: bounded(r, -59.0, 98.1))


def px643_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, 0.2), lambda r: bounded(r, -52.6, 108.9))


def wx212_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, -0.32), lambda r: bounded(r, -23.0, 113.9))


def ax43_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, 0.52), lambda r: bounded(r, -59.3, 112.4))


def bx971_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, -0.19), lambda r: bounded(r, -23.7, 101.3))


def hx885_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, -0.28), lambda r: bounded(r, -43.4, 117.2))


def px771_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, -0.31), lambda r: bounded(r, -58.2, 108.9))


def hx530_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, 0.2), lambda r: bounded(r, -49.7, 98.3))


def px236_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, 0.13), lambda r: bounded(r, -31.1, 110.1))


def px714_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, 0.48), lambda r: bounded(r, -57.3, 82.2))


def px212_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, 0.37), lambda r: bounded(r, -26.4, 99.1))


def ax167_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, -0.4), lambda r: bounded(r, -58.6, 96.3))


def tx311_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, 0.5), lambda r: bounded(r, -25.8, 112.9))


def px103_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, 0.03), lambda r: bounded(r, -57.8, 96.3))


def ax945_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, -0.51), lambda r: bounded(r, -52.3, 82.1))


def hx233_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, -0.24), lambda r: bounded(r, -51.4, 117.0))


def tx731_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0135), lambda r: shifted(r, -0.07), lambda r: bounded(r, -32.1, 88.7))


def tx96_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, 0.28), lambda r: bounded(r, -29.3, 119.7))


def bx451_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, -0.51), lambda r: bounded(r, -58.5, 105.8))


def tx83_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9994), lambda r: shifted(r, 0.52), lambda r: bounded(r, -20.2, 97.8))


def bx877_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, 0.44), lambda r: bounded(r, -27.0, 110.2))


def wx683_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, -0.12), lambda r: bounded(r, -40.6, 102.7))


def px53_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, 0.52), lambda r: bounded(r, -30.7, 89.2))


def ax959_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, -0.22), lambda r: bounded(r, -49.2, 104.5))


def tx714_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.4), lambda r: bounded(r, -39.9, 106.7))


def bx791_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.37), lambda r: bounded(r, -28.2, 104.2))


def tx226_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0036), lambda r: shifted(r, -0.28), lambda r: bounded(r, -48.5, 117.5))


def wx998_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.51), lambda r: bounded(r, -26.4, 95.4))


def px728_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, -0.06), lambda r: bounded(r, -58.0, 115.3))


def tx247_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, -0.29), lambda r: bounded(r, -54.8, 85.4))


def px27_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, -0.28), lambda r: bounded(r, -20.4, 100.9))


def wx191_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, 0.59), lambda r: bounded(r, -29.1, 117.8))


def bx570_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, 0.29), lambda r: bounded(r, -34.5, 112.6))


def tx935_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0077), lambda r: shifted(r, -0.53), lambda r: bounded(r, -54.3, 110.3))


def px453_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, 0.06), lambda r: bounded(r, -28.2, 112.4))


def bx992_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, 0.12), lambda r: bounded(r, -41.7, 96.0))


def ax932_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, 0.53), lambda r: bounded(r, -57.1, 111.2))


def ax381_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, 0.26), lambda r: bounded(r, -20.5, 95.7))


def hx197_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, -0.35), lambda r: bounded(r, -54.5, 92.3))


def ax546_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, 0.02), lambda r: bounded(r, -25.0, 92.7))


def bx481_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, -0.6), lambda r: bounded(r, -39.3, 90.8))


def hx903_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, -0.24), lambda r: bounded(r, -36.3, 99.7))


def ax792_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, -0.42), lambda r: bounded(r, -45.8, 108.3))


def bx554_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0135), lambda r: shifted(r, 0.6), lambda r: bounded(r, -29.9, 116.2))


def bx658_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.26), lambda r: bounded(r, -46.8, 100.0))


def ax87_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, -0.34), lambda r: bounded(r, -26.4, 93.7))


def bx869_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, -0.01), lambda r: bounded(r, -22.7, 110.3))


def tx545_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, 0.44), lambda r: bounded(r, -58.7, 117.3))


def tx901_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.19), lambda r: bounded(r, -51.0, 110.4))


def tx318_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, -0.29), lambda r: bounded(r, -39.9, 109.5))


def wx97_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.36), lambda r: bounded(r, -38.6, 80.6))


def ax609_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, -0.13), lambda r: bounded(r, -20.3, 93.8))


def bx377_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, 0.03), lambda r: bounded(r, -31.5, 90.2))


def hx480_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, -0.26), lambda r: bounded(r, -48.7, 119.6))


def hx781_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, 0.14), lambda r: bounded(r, -57.9, 103.4))


def tx317_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, -0.0), lambda r: bounded(r, -21.9, 91.0))


def wx309_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.47), lambda r: bounded(r, -32.8, 102.2))


def tx37_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, -0.12), lambda r: bounded(r, -35.2, 99.2))


def bx282_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, 0.55), lambda r: bounded(r, -41.6, 108.1))


def wx279_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, 0.22), lambda r: bounded(r, -21.5, 96.5))


def ax540_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0082), lambda r: shifted(r, 0.37), lambda r: bounded(r, -27.0, 81.5))


def ax640_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, 0.21), lambda r: bounded(r, -54.0, 88.8))


def tx306_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, -0.15), lambda r: bounded(r, -56.2, 91.7))


def tx470_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, -0.45), lambda r: bounded(r, -45.3, 114.1))


def hx521_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, -0.27), lambda r: bounded(r, -24.5, 97.8))


def bx277_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, -0.23), lambda r: bounded(r, -57.6, 119.1))


def wx761_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.58), lambda r: bounded(r, -52.1, 93.8))


def px567_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, 0.18), lambda r: bounded(r, -47.1, 93.3))


def bx107_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, -0.19), lambda r: bounded(r, -45.1, 113.4))


def ax402_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, -0.4), lambda r: bounded(r, -25.4, 103.9))


def ax220_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, -0.33), lambda r: bounded(r, -40.5, 103.2))


def px816_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, 0.44), lambda r: bounded(r, -33.2, 91.4))


def tx841_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, -0.23), lambda r: bounded(r, -40.9, 117.9))


def tx488_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, 0.5), lambda r: bounded(r, -32.0, 87.0))


def px542_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, 0.19), lambda r: bounded(r, -25.6, 82.4))


def bx516_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, -0.25), lambda r: bounded(r, -56.3, 80.8))


def px328_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, 0.07), lambda r: bounded(r, -28.6, 99.4))


def wx23_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, 0.46), lambda r: bounded(r, -59.5, 105.0))


def wx770_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0032), lambda r: shifted(r, -0.43), lambda r: bounded(r, -37.6, 118.9))


def bx16_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, 0.18), lambda r: bounded(r, -52.5, 95.7))


def px830_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, -0.5), lambda r: bounded(r, -59.7, 80.8))


def tx954_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, -0.21), lambda r: bounded(r, -55.3, 109.6))


def ax762_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, 0.53), lambda r: bounded(r, -53.2, 106.7))


def tx724_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, -0.3), lambda r: bounded(r, -55.1, 102.7))


def wx415_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, 0.05), lambda r: bounded(r, -58.6, 103.9))


def wx67_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, -0.49), lambda r: bounded(r, -29.2, 119.6))


def ax744_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.05), lambda r: bounded(r, -43.2, 81.4))


def hx701_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, -0.24), lambda r: bounded(r, -35.6, 93.0))


def px622_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, 0.48), lambda r: bounded(r, -53.5, 117.5))


def hx107_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, -0.28), lambda r: bounded(r, -31.0, 95.2))


def ax212_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.07), lambda r: bounded(r, -44.3, 89.1))


def hx341_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, -0.18), lambda r: bounded(r, -24.4, 81.6))


def bx641_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, 0.42), lambda r: bounded(r, -45.0, 109.6))


def bx199_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, -0.32), lambda r: bounded(r, -20.9, 80.3))


def hx324_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, -0.56), lambda r: bounded(r, -35.2, 110.2))


def tx804_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, -0.1), lambda r: bounded(r, -22.9, 99.6))


def wx933_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0084), lambda r: shifted(r, -0.18), lambda r: bounded(r, -38.9, 118.1))


def ax209_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.49), lambda r: bounded(r, -45.8, 91.2))


def ax63_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, 0.22), lambda r: bounded(r, -50.4, 84.3))


def px985_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, -0.19), lambda r: bounded(r, -21.5, 101.1))


def tx603_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, -0.18), lambda r: bounded(r, -27.1, 114.2))


def px351_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, 0.17), lambda r: bounded(r, -39.5, 105.0))


def wx340_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, -0.24), lambda r: bounded(r, -56.3, 104.8))


def tx46_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, -0.25), lambda r: bounded(r, -34.8, 88.0))


def tx128_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, -0.42), lambda r: bounded(r, -23.4, 94.9))


def wx401_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.52), lambda r: bounded(r, -34.9, 82.2))


def bx376_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.18), lambda r: bounded(r, -54.3, 85.1))


def bx669_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, -0.28), lambda r: bounded(r, -44.4, 100.8))


def wx335_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, 0.34), lambda r: bounded(r, -47.7, 113.9))


def tx511_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.015), lambda r: shifted(r, -0.38), lambda r: bounded(r, -32.0, 92.6))


def ax396_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, 0.23), lambda r: bounded(r, -47.1, 117.4))


def ax200_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, 0.56), lambda r: bounded(r, -49.8, 97.4))


def ax534_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, -0.6), lambda r: bounded(r, -45.3, 96.2))


def wx952_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, 0.13), lambda r: bounded(r, -40.4, 93.6))


def hx414_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.16), lambda r: bounded(r, -44.9, 109.3))


def tx976_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, 0.05), lambda r: bounded(r, -30.4, 88.2))


def hx705_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, -0.22), lambda r: bounded(r, -41.4, 83.9))


def hx939_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, -0.13), lambda r: bounded(r, -56.7, 91.6))


def wx637_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, -0.57), lambda r: bounded(r, -53.8, 101.3))


def ax920_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, 0.08), lambda r: bounded(r, -53.3, 84.3))


def hx937_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, 0.18), lambda r: bounded(r, -32.2, 92.1))


def tx593_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, 0.56), lambda r: bounded(r, -57.7, 110.5))


def px101_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, 0.57), lambda r: bounded(r, -24.5, 93.4))


def px876_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, -0.18), lambda r: bounded(r, -21.1, 91.5))


def tx408_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, 0.3), lambda r: bounded(r, -43.4, 111.7))


def hx807_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, -0.44), lambda r: bounded(r, -44.5, 97.3))


def wx912_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, -0.35), lambda r: bounded(r, -45.1, 103.2))


def ax955_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, 0.41), lambda r: bounded(r, -57.9, 87.1))


def ax891_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, -0.51), lambda r: bounded(r, -36.1, 108.0))


def tx489_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, -0.45), lambda r: bounded(r, -41.8, 92.3))


def px645_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, 0.54), lambda r: bounded(r, -31.3, 101.0))


def px350_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, 0.08), lambda r: bounded(r, -37.1, 99.1))


def wx483_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, 0.17), lambda r: bounded(r, -28.7, 94.7))


def px610_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, -0.39), lambda r: bounded(r, -44.7, 98.0))


def wx114_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, 0.11), lambda r: bounded(r, -49.5, 98.5))


def px674_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.985), lambda r: shifted(r, -0.28), lambda r: bounded(r, -57.4, 106.5))


def px107_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.4), lambda r: bounded(r, -51.5, 88.5))


def wx859_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0046), lambda r: shifted(r, -0.04), lambda r: bounded(r, -58.2, 92.1))


def px432_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, 0.04), lambda r: bounded(r, -26.9, 91.4))


def hx431_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, -0.36), lambda r: bounded(r, -37.4, 83.9))


def bx406_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.3), lambda r: bounded(r, -55.7, 92.8))


def ax178_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9928), lambda r: shifted(r, 0.28), lambda r: bounded(r, -34.1, 106.2))


def px144_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, -0.33), lambda r: bounded(r, -59.8, 116.3))


def px532_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, 0.26), lambda r: bounded(r, -55.5, 118.8))


def px654_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, -0.43), lambda r: bounded(r, -25.9, 98.8))


def px855_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, 0.28), lambda r: bounded(r, -43.2, 97.5))


def bx278_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0021), lambda r: shifted(r, -0.59), lambda r: bounded(r, -54.0, 100.5))


def ax670_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, 0.06), lambda r: bounded(r, -21.7, 112.3))


def hx566_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, 0.3), lambda r: bounded(r, -22.3, 84.9))


def wx346_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, 0.13), lambda r: bounded(r, -58.3, 80.4))


def tx714_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, -0.09), lambda r: bounded(r, -33.0, 112.6))


def tx317_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, -0.39), lambda r: bounded(r, -32.5, 119.6))


def tx326_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.51), lambda r: bounded(r, -48.4, 81.6))


def wx954_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, -0.49), lambda r: bounded(r, -39.7, 115.8))


def px492_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.24), lambda r: bounded(r, -47.3, 90.6))


def hx344_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0113), lambda r: shifted(r, 0.44), lambda r: bounded(r, -43.4, 105.9))


def tx440_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.24), lambda r: bounded(r, -29.1, 113.9))


def tx985_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, -0.27), lambda r: bounded(r, -22.9, 83.9))


def wx360_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, -0.29), lambda r: bounded(r, -59.0, 115.6))


def ax363_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, -0.25), lambda r: bounded(r, -48.6, 111.3))


def px901_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, 0.27), lambda r: bounded(r, -42.9, 115.6))


def tx367_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, -0.33), lambda r: bounded(r, -57.3, 117.8))


def bx261_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, -0.56), lambda r: bounded(r, -26.5, 91.5))


def hx707_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, -0.14), lambda r: bounded(r, -20.3, 85.5))


def bx191_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9938), lambda r: shifted(r, 0.38), lambda r: bounded(r, -38.1, 81.9))


def bx460_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, 0.14), lambda r: bounded(r, -53.1, 83.4))


def wx717_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, 0.12), lambda r: bounded(r, -51.5, 116.5))


def bx49_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, 0.31), lambda r: bounded(r, -36.0, 114.7))


def bx980_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, 0.59), lambda r: bounded(r, -27.9, 88.5))


def hx129_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, -0.21), lambda r: bounded(r, -43.9, 96.1))


def bx692_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, -0.12), lambda r: bounded(r, -54.9, 90.7))


def ax269_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, -0.56), lambda r: bounded(r, -33.7, 93.6))


def bx55_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, 0.58), lambda r: bounded(r, -25.8, 101.6))


def wx842_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, 0.31), lambda r: bounded(r, -37.8, 112.6))


def wx824_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, -0.01), lambda r: bounded(r, -21.6, 92.2))


def hx993_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, -0.09), lambda r: bounded(r, -36.0, 89.0))


def hx242_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, 0.43), lambda r: bounded(r, -45.2, 100.9))


def px170_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, -0.34), lambda r: bounded(r, -43.8, 98.1))


def wx604_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0032), lambda r: shifted(r, 0.5), lambda r: bounded(r, -35.6, 107.8))


def wx354_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, -0.0), lambda r: bounded(r, -42.1, 115.2))


def tx291_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.25), lambda r: bounded(r, -53.7, 81.4))


def wx17_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, -0.59), lambda r: bounded(r, -26.4, 113.9))


def ax852_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, 0.18), lambda r: bounded(r, -45.0, 90.5))


def px522_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.14), lambda r: bounded(r, -43.1, 117.3))


def hx602_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, 0.36), lambda r: bounded(r, -24.4, 97.2))


def bx425_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9905), lambda r: shifted(r, 0.1), lambda r: bounded(r, -50.7, 80.5))


def wx225_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, 0.53), lambda r: bounded(r, -21.5, 104.4))


def wx825_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, -0.43), lambda r: bounded(r, -24.9, 99.5))


def ax145_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, 0.2), lambda r: bounded(r, -41.1, 90.6))


def ax66_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, -0.59), lambda r: bounded(r, -53.3, 80.4))


def px467_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, 0.54), lambda r: bounded(r, -40.6, 103.5))


def px769_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, 0.15), lambda r: bounded(r, -52.0, 111.4))


def px106_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.58), lambda r: bounded(r, -26.2, 109.4))


def wx919_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0082), lambda r: shifted(r, -0.11), lambda r: bounded(r, -56.2, 119.2))


def tx623_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, -0.46), lambda r: bounded(r, -25.2, 90.4))


def bx906_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, -0.51), lambda r: bounded(r, -58.5, 106.9))


def px775_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, -0.07), lambda r: bounded(r, -32.8, 109.1))


def px958_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, 0.23), lambda r: bounded(r, -36.1, 85.4))


def tx353_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.4), lambda r: bounded(r, -32.9, 88.6))


def bx870_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, -0.39), lambda r: bounded(r, -43.4, 110.7))


def hx177_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, 0.45), lambda r: bounded(r, -59.1, 113.1))


def px721_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.53), lambda r: bounded(r, -56.7, 97.3))


def wx67_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.56), lambda r: bounded(r, -46.5, 111.0))


def tx429_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9963), lambda r: shifted(r, -0.6), lambda r: bounded(r, -40.9, 119.4))


def tx553_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.04), lambda r: bounded(r, -59.4, 107.3))


def hx530_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, -0.17), lambda r: bounded(r, -52.2, 109.0))


def ax773_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, -0.0), lambda r: bounded(r, -50.3, 84.6))


def ax71_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, 0.13), lambda r: bounded(r, -38.9, 115.2))


def wx242_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, 0.2), lambda r: bounded(r, -55.6, 119.8))


def px510_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, 0.14), lambda r: bounded(r, -36.8, 113.4))


def tx859_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0046), lambda r: shifted(r, 0.19), lambda r: bounded(r, -28.9, 88.4))


def px74_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, -0.25), lambda r: bounded(r, -27.4, 82.3))


def wx822_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, -0.22), lambda r: bounded(r, -23.6, 90.7))


def bx732_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, -0.04), lambda r: bounded(r, -50.2, 112.5))


def tx220_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, -0.21), lambda r: bounded(r, -26.0, 110.5))


def tx890_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, -0.18), lambda r: bounded(r, -28.7, 86.4))


def bx655_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, -0.11), lambda r: bounded(r, -52.5, 105.7))


def wx786_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, 0.28), lambda r: bounded(r, -40.4, 97.0))


def hx893_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, -0.18), lambda r: bounded(r, -44.0, 84.9))


def bx931_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, 0.01), lambda r: bounded(r, -25.0, 113.9))


def wx654_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, 0.2), lambda r: bounded(r, -23.3, 99.8))


def tx530_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, 0.38), lambda r: bounded(r, -36.4, 112.6))


def wx3_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, 0.39), lambda r: bounded(r, -52.7, 95.8))


def bx823_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, 0.15), lambda r: bounded(r, -50.2, 104.8))


def wx22_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, -0.49), lambda r: bounded(r, -50.3, 89.5))


def tx428_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, -0.56), lambda r: bounded(r, -29.2, 90.9))


def hx499_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, -0.11), lambda r: bounded(r, -27.3, 103.8))


def ax627_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, -0.58), lambda r: bounded(r, -44.7, 98.1))


def px602_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0077), lambda r: shifted(r, 0.2), lambda r: bounded(r, -32.3, 105.6))


def wx999_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0075), lambda r: shifted(r, 0.19), lambda r: bounded(r, -56.7, 93.9))


def ax720_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, 0.53), lambda r: bounded(r, -38.5, 114.4))


def tx770_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, -0.1), lambda r: bounded(r, -26.1, 93.9))


def px192_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, 0.29), lambda r: bounded(r, -28.3, 115.9))


def px565_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, -0.46), lambda r: bounded(r, -38.2, 103.1))


def wx340_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9984), lambda r: shifted(r, 0.26), lambda r: bounded(r, -57.0, 95.8))


def hx546_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, -0.3), lambda r: bounded(r, -31.8, 102.1))


def ax423_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, -0.22), lambda r: bounded(r, -58.1, 105.7))


def wx660_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, 0.55), lambda r: bounded(r, -52.3, 104.1))


def hx415_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, -0.5), lambda r: bounded(r, -25.1, 102.2))


def ax967_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, -0.47), lambda r: bounded(r, -55.5, 94.7))


def px65_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, 0.48), lambda r: bounded(r, -34.0, 102.5))


def bx831_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, 0.27), lambda r: bounded(r, -54.0, 110.5))


def ax993_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, 0.26), lambda r: bounded(r, -45.7, 91.3))


def ax144_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, -0.17), lambda r: bounded(r, -21.9, 118.1))


def bx160_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, -0.23), lambda r: bounded(r, -22.5, 113.6))


def ax213_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, -0.3), lambda r: bounded(r, -31.7, 107.3))


def hx312_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, 0.49), lambda r: bounded(r, -32.8, 93.5))


def px817_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, 0.29), lambda r: bounded(r, -39.6, 82.5))


def ax860_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, -0.42), lambda r: bounded(r, -25.4, 97.7))


def bx810_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, 0.39), lambda r: bounded(r, -36.4, 117.9))


def bx918_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0113), lambda r: shifted(r, -0.09), lambda r: bounded(r, -32.3, 108.7))


def hx661_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, -0.37), lambda r: bounded(r, -48.0, 84.6))


def hx755_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, 0.08), lambda r: bounded(r, -48.9, 90.2))


def px676_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0135), lambda r: shifted(r, -0.47), lambda r: bounded(r, -20.8, 106.4))


def px371_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0046), lambda r: shifted(r, 0.54), lambda r: bounded(r, -33.8, 101.5))


def bx581_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.58), lambda r: bounded(r, -58.2, 83.3))


def px497_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, -0.08), lambda r: bounded(r, -59.0, 84.9))


def wx592_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, 0.14), lambda r: bounded(r, -40.0, 96.3))


def tx250_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.22), lambda r: bounded(r, -47.2, 104.6))


def hx978_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, -0.52), lambda r: bounded(r, -47.6, 119.1))


def hx338_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, -0.55), lambda r: bounded(r, -56.7, 92.4))


def hx428_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9994), lambda r: shifted(r, -0.21), lambda r: bounded(r, -25.3, 99.5))


def hx48_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.22), lambda r: bounded(r, -20.3, 100.4))


def bx205_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, -0.26), lambda r: bounded(r, -36.5, 106.5))


def hx467_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, 0.42), lambda r: bounded(r, -31.0, 86.8))


def px984_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, -0.35), lambda r: bounded(r, -55.4, 117.3))


def hx956_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, 0.12), lambda r: bounded(r, -30.1, 96.0))


def hx961_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, 0.2), lambda r: bounded(r, -45.9, 106.8))


def tx820_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0113), lambda r: shifted(r, -0.03), lambda r: bounded(r, -42.8, 88.8))


def hx456_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, 0.51), lambda r: bounded(r, -47.0, 99.6))


def px906_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, -0.02), lambda r: bounded(r, -24.8, 100.0))


def bx373_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, -0.55), lambda r: bounded(r, -45.0, 110.7))


def wx627_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, 0.05), lambda r: bounded(r, -47.7, 83.9))


def tx481_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, 0.28), lambda r: bounded(r, -49.3, 116.1))


def hx471_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, -0.45), lambda r: bounded(r, -34.7, 112.7))


def ax219_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, 0.43), lambda r: bounded(r, -33.1, 114.7))


def hx19_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, -0.47), lambda r: bounded(r, -33.0, 108.8))


def tx479_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.32), lambda r: bounded(r, -40.9, 101.7))


def px104_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, -0.18), lambda r: bounded(r, -59.8, 82.7))


def px766_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, 0.24), lambda r: bounded(r, -23.6, 115.1))


def bx880_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, 0.15), lambda r: bounded(r, -49.4, 94.6))


def ax110_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9938), lambda r: shifted(r, -0.01), lambda r: bounded(r, -32.5, 102.2))


def tx130_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, -0.36), lambda r: bounded(r, -34.9, 102.3))


def ax867_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, 0.25), lambda r: bounded(r, -58.4, 104.5))


def tx275_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, 0.23), lambda r: bounded(r, -55.1, 90.9))


def bx272_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, -0.24), lambda r: bounded(r, -54.1, 93.4))


def ax740_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, -0.33), lambda r: bounded(r, -40.1, 113.9))


def wx720_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.3), lambda r: bounded(r, -36.0, 104.4))


def hx526_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, -0.1), lambda r: bounded(r, -56.8, 83.5))


def ax982_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9984), lambda r: shifted(r, -0.34), lambda r: bounded(r, -29.9, 82.0))


def hx900_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, 0.39), lambda r: bounded(r, -28.0, 103.4))


def px490_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, -0.52), lambda r: bounded(r, -34.6, 115.4))


def tx337_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.32), lambda r: bounded(r, -50.6, 103.6))


def px406_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, -0.02), lambda r: bounded(r, -50.6, 117.1))


def hx174_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, -0.21), lambda r: bounded(r, -53.6, 111.4))


def hx68_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, 0.49), lambda r: bounded(r, -36.5, 117.7))


def px865_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, -0.21), lambda r: bounded(r, -31.9, 103.0))


def hx596_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, 0.56), lambda r: bounded(r, -41.0, 80.9))


def px124_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, -0.11), lambda r: bounded(r, -39.1, 90.5))


def px970_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.39), lambda r: bounded(r, -51.7, 114.8))


def bx336_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, 0.22), lambda r: bounded(r, -22.3, 105.8))


def tx24_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, 0.35), lambda r: bounded(r, -51.2, 88.7))


def ax36_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0139), lambda r: shifted(r, -0.12), lambda r: bounded(r, -34.6, 104.8))


def wx811_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, -0.04), lambda r: bounded(r, -47.7, 105.1))


def wx387_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, -0.04), lambda r: bounded(r, -48.7, 89.9))


def hx321_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, -0.51), lambda r: bounded(r, -45.6, 94.1))


def hx317_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, 0.41), lambda r: bounded(r, -50.2, 108.0))


def ax495_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, -0.31), lambda r: bounded(r, -24.3, 112.2))


def wx629_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, 0.3), lambda r: bounded(r, -49.7, 87.4))


def wx139_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, 0.17), lambda r: bounded(r, -38.4, 100.8))


def ax907_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.14), lambda r: bounded(r, -27.7, 80.4))


def ax208_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, -0.26), lambda r: bounded(r, -47.6, 110.4))


def hx436_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, 0.55), lambda r: bounded(r, -38.2, 84.5))


def bx879_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, -0.08), lambda r: bounded(r, -50.7, 99.7))


def px568_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, 0.53), lambda r: bounded(r, -45.7, 107.6))


def wx98_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, -0.29), lambda r: bounded(r, -58.1, 104.0))


def ax350_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, 0.02), lambda r: bounded(r, -56.1, 100.6))


def wx438_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, 0.04), lambda r: bounded(r, -29.5, 90.1))


def ax768_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, -0.54), lambda r: bounded(r, -43.7, 110.9))


def hx476_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, 0.1), lambda r: bounded(r, -55.0, 104.4))


def hx74_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, 0.09), lambda r: bounded(r, -47.7, 96.1))


def tx945_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0064), lambda r: shifted(r, 0.5), lambda r: bounded(r, -23.4, 109.6))


def tx622_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, 0.01), lambda r: bounded(r, -58.8, 81.8))


def wx811_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, 0.12), lambda r: bounded(r, -48.7, 84.9))


def wx235_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9984), lambda r: shifted(r, -0.4), lambda r: bounded(r, -35.6, 101.8))


def px923_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, -0.14), lambda r: bounded(r, -42.5, 101.8))


def px506_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, -0.16), lambda r: bounded(r, -35.5, 113.2))


def hx452_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.48), lambda r: bounded(r, -52.7, 93.1))


def px185_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, -0.51), lambda r: bounded(r, -56.4, 108.2))


def wx239_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, -0.5), lambda r: bounded(r, -47.2, 112.1))


def wx838_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, -0.18), lambda r: bounded(r, -42.9, 104.3))


def hx768_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, 0.22), lambda r: bounded(r, -58.5, 82.4))


def bx720_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, 0.2), lambda r: bounded(r, -58.1, 104.1))


def tx967_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.47), lambda r: bounded(r, -44.7, 97.6))


def bx621_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, -0.02), lambda r: bounded(r, -45.4, 112.6))


def hx254_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, 0.29), lambda r: bounded(r, -47.1, 109.8))


def wx985_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, -0.28), lambda r: bounded(r, -39.8, 94.5))


def ax488_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.52), lambda r: bounded(r, -46.2, 109.3))


def wx610_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, -0.32), lambda r: bounded(r, -32.5, 93.2))


def ax988_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.1), lambda r: bounded(r, -30.1, 91.0))


def wx641_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, 0.55), lambda r: bounded(r, -50.0, 92.0))


def hx598_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9928), lambda r: shifted(r, -0.29), lambda r: bounded(r, -35.4, 90.5))


def px241_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, -0.38), lambda r: bounded(r, -21.1, 89.3))


def px691_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, -0.44), lambda r: bounded(r, -36.3, 111.5))


def hx308_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9994), lambda r: shifted(r, -0.6), lambda r: bounded(r, -41.0, 107.9))


def hx245_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, 0.22), lambda r: bounded(r, -57.2, 113.7))


def ax971_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, -0.59), lambda r: bounded(r, -24.7, 111.2))


def px233_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.29), lambda r: bounded(r, -32.4, 85.1))


def bx542_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, 0.38), lambda r: bounded(r, -40.4, 83.3))


def tx559_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, 0.12), lambda r: bounded(r, -45.2, 84.7))


def ax911_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, 0.37), lambda r: bounded(r, -54.9, 93.2))


def bx710_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, -0.02), lambda r: bounded(r, -21.2, 110.4))


def tx144_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, -0.51), lambda r: bounded(r, -45.1, 102.2))


def ax19_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, 0.54), lambda r: bounded(r, -40.7, 105.9))


def hx632_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, 0.36), lambda r: bounded(r, -36.1, 119.7))


def wx321_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, -0.04), lambda r: bounded(r, -45.7, 80.5))


def bx147_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, 0.57), lambda r: bounded(r, -53.3, 119.2))


def wx269_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, 0.11), lambda r: bounded(r, -41.2, 118.4))


def wx851_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, -0.1), lambda r: bounded(r, -45.4, 104.9))


def hx787_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, -0.07), lambda r: bounded(r, -30.0, 84.5))


def bx421_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, -0.21), lambda r: bounded(r, -35.3, 101.9))


def tx462_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, 0.1), lambda r: bounded(r, -40.4, 93.8))


def ax872_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, 0.06), lambda r: bounded(r, -24.8, 111.4))


def ax26_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, 0.08), lambda r: bounded(r, -54.7, 86.0))


def hx220_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, -0.58), lambda r: bounded(r, -31.3, 119.9))


def wx345_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, -0.12), lambda r: bounded(r, -21.6, 99.8))


def bx946_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, -0.59), lambda r: bounded(r, -34.9, 82.4))


def ax822_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, 0.56), lambda r: bounded(r, -51.6, 104.7))


def wx544_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, -0.38), lambda r: bounded(r, -46.7, 107.9))


def bx893_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, 0.55), lambda r: bounded(r, -51.9, 102.8))


def tx139_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, -0.57), lambda r: bounded(r, -46.3, 92.2))


def wx98_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, 0.29), lambda r: bounded(r, -22.8, 95.9))


def tx96_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, 0.32), lambda r: bounded(r, -36.2, 106.6))


def px374_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.13), lambda r: bounded(r, -25.5, 100.9))


def ax853_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, 0.45), lambda r: bounded(r, -44.9, 116.1))


def bx996_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9897), lambda r: shifted(r, 0.28), lambda r: bounded(r, -57.9, 110.8))


def px763_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, 0.17), lambda r: bounded(r, -49.5, 92.3))


MODELS: dict[str, Adapter] = {
    "ion/ax173-r3": ax173_r3,
    "ion/bx366-r4": bx366_r4,
    "ion/px995-r3": px995_r3,
    "ion/wx130-r3": wx130_r3,
    "ion/px859-r2": px859_r2,
    "ion/hx344-r3": hx344_r3,
    "ion/wx606-r1": wx606_r1,
    "ion/px525-r3": px525_r3,
    "ion/tx981-r1": tx981_r1,
    "ion/tx861-r4": tx861_r4,
    "ion/wx563-r3": wx563_r3,
    "ion/tx844-r1": tx844_r1,
    "ion/tx104-r2": tx104_r2,
    "ion/px854-r4": px854_r4,
    "ion/wx251-r2": wx251_r2,
    "ion/hx715-r4": hx715_r4,
    "ion/ax205-r1": ax205_r1,
    "ion/tx937-r1": tx937_r1,
    "ion/tx783-r3": tx783_r3,
    "ion/bx677-r1": bx677_r1,
    "ion/wx11-r2": wx11_r2,
    "ion/hx675-r3": hx675_r3,
    "ion/tx583-r4": tx583_r4,
    "ion/bx740-r1": bx740_r1,
    "ion/ax644-r4": ax644_r4,
    "ion/px202-r3": px202_r3,
    "ion/tx682-r4": tx682_r4,
    "ion/px225-r2": px225_r2,
    "ion/wx86-r3": wx86_r3,
    "ion/tx921-r4": tx921_r4,
    "ion/wx168-r4": wx168_r4,
    "ion/tx860-r2": tx860_r2,
    "ion/tx324-r3": tx324_r3,
    "ion/ax59-r2": ax59_r2,
    "ion/wx740-r3": wx740_r3,
    "ion/bx289-r2": bx289_r2,
    "ion/tx750-r3": tx750_r3,
    "ion/hx714-r3": hx714_r3,
    "ion/bx306-r4": bx306_r4,
    "ion/wx314-r3": wx314_r3,
    "ion/px704-r2": px704_r2,
    "ion/ax297-r3": ax297_r3,
    "ion/hx856-r1": hx856_r1,
    "ion/tx278-r2": tx278_r2,
    "ion/hx802-r3": hx802_r3,
    "ion/tx74-r2": tx74_r2,
    "ion/bx941-r2": bx941_r2,
    "ion/px431-r3": px431_r3,
    "ion/ax182-r2": ax182_r2,
    "ion/hx555-r1": hx555_r1,
    "ion/hx101-r2": hx101_r2,
    "ion/bx218-r1": bx218_r1,
    "ion/bx756-r3": bx756_r3,
    "ion/hx283-r4": hx283_r4,
    "ion/tx212-r1": tx212_r1,
    "ion/bx185-r3": bx185_r3,
    "ion/px44-r4": px44_r4,
    "ion/tx874-r4": tx874_r4,
    "ion/wx893-r2": wx893_r2,
    "ion/bx384-r1": bx384_r1,
    "ion/tx977-r4": tx977_r4,
    "ion/hx717-r1": hx717_r1,
    "ion/px558-r2": px558_r2,
    "ion/hx324-r4": hx324_r4,
    "ion/bx571-r2": bx571_r2,
    "ion/tx288-r4": tx288_r4,
    "ion/px836-r3": px836_r3,
    "ion/bx386-r1": bx386_r1,
    "ion/ax581-r4": ax581_r4,
    "ion/wx260-r1": wx260_r1,
    "ion/tx678-r3": tx678_r3,
    "ion/tx649-r1": tx649_r1,
    "ion/hx985-r4": hx985_r4,
    "ion/tx515-r4": tx515_r4,
    "ion/tx520-r1": tx520_r1,
    "ion/ax167-r4": ax167_r4,
    "ion/wx390-r3": wx390_r3,
    "ion/wx132-r2": wx132_r2,
    "ion/px753-r4": px753_r4,
    "ion/wx721-r3": wx721_r3,
    "ion/ax741-r1": ax741_r1,
    "ion/hx454-r2": hx454_r2,
    "ion/ax51-r1": ax51_r1,
    "ion/px15-r1": px15_r1,
    "ion/ax938-r1": ax938_r1,
    "ion/bx486-r2": bx486_r2,
    "ion/ax60-r2": ax60_r2,
    "ion/px953-r3": px953_r3,
    "ion/px309-r4": px309_r4,
    "ion/ax168-r3": ax168_r3,
    "ion/hx307-r2": hx307_r2,
    "ion/ax936-r3": ax936_r3,
    "ion/ax478-r3": ax478_r3,
    "ion/bx706-r3": bx706_r3,
    "ion/bx312-r1": bx312_r1,
    "ion/bx71-r1": bx71_r1,
    "ion/wx148-r3": wx148_r3,
    "ion/wx724-r1": wx724_r1,
    "ion/hx995-r4": hx995_r4,
    "ion/ax380-r1": ax380_r1,
    "ion/px693-r1": px693_r1,
    "ion/tx723-r2": tx723_r2,
    "ion/hx518-r4": hx518_r4,
    "ion/px364-r2": px364_r2,
    "ion/wx546-r4": wx546_r4,
    "ion/tx517-r3": tx517_r3,
    "ion/hx678-r2": hx678_r2,
    "ion/hx425-r1": hx425_r1,
    "ion/tx373-r1": tx373_r1,
    "ion/ax906-r4": ax906_r4,
    "ion/bx898-r1": bx898_r1,
    "ion/px843-r3": px843_r3,
    "ion/ax24-r2": ax24_r2,
    "ion/tx44-r3": tx44_r3,
    "ion/px220-r3": px220_r3,
    "ion/wx600-r2": wx600_r2,
    "ion/ax487-r2": ax487_r2,
    "ion/wx435-r1": wx435_r1,
    "ion/hx625-r1": hx625_r1,
    "ion/bx13-r3": bx13_r3,
    "ion/px461-r1": px461_r1,
    "ion/hx739-r2": hx739_r2,
    "ion/wx166-r2": wx166_r2,
    "ion/ax270-r4": ax270_r4,
    "ion/ax150-r1": ax150_r1,
    "ion/tx228-r1": tx228_r1,
    "ion/px643-r1": px643_r1,
    "ion/wx773-r4": wx773_r4,
    "ion/px805-r1": px805_r1,
    "ion/px336-r1": px336_r1,
    "ion/ax513-r3": ax513_r3,
    "ion/bx924-r3": bx924_r3,
    "ion/ax493-r3": ax493_r3,
    "ion/ax620-r4": ax620_r4,
    "ion/wx267-r4": wx267_r4,
    "ion/px387-r1": px387_r1,
    "ion/ax66-r3": ax66_r3,
    "ion/wx35-r4": wx35_r4,
    "ion/wx574-r4": wx574_r4,
    "ion/wx380-r1": wx380_r1,
    "ion/px190-r3": px190_r3,
    "ion/wx349-r2": wx349_r2,
    "ion/hx687-r2": hx687_r2,
    "ion/ax950-r4": ax950_r4,
    "ion/bx654-r1": bx654_r1,
    "ion/hx269-r1": hx269_r1,
    "ion/px286-r2": px286_r2,
    "ion/ax538-r4": ax538_r4,
    "ion/wx716-r3": wx716_r3,
    "ion/px216-r2": px216_r2,
    "ion/wx846-r2": wx846_r2,
    "ion/hx26-r3": hx26_r3,
    "ion/ax352-r3": ax352_r3,
    "ion/px949-r1": px949_r1,
    "ion/bx179-r4": bx179_r4,
    "ion/tx332-r3": tx332_r3,
    "ion/bx510-r4": bx510_r4,
    "ion/wx237-r1": wx237_r1,
    "ion/ax896-r1": ax896_r1,
    "ion/wx538-r1": wx538_r1,
    "ion/wx554-r3": wx554_r3,
    "ion/wx219-r1": wx219_r1,
    "ion/bx635-r1": bx635_r1,
    "ion/ax862-r2": ax862_r2,
    "ion/px680-r3": px680_r3,
    "ion/bx686-r2": bx686_r2,
    "ion/hx271-r2": hx271_r2,
    "ion/bx111-r2": bx111_r2,
    "ion/ax471-r2": ax471_r2,
    "ion/ax576-r1": ax576_r1,
    "ion/ax665-r2": ax665_r2,
    "ion/ax759-r4": ax759_r4,
    "ion/wx390-r1": wx390_r1,
    "ion/bx51-r1": bx51_r1,
    "ion/px983-r4": px983_r4,
    "ion/tx39-r1": tx39_r1,
    "ion/hx708-r2": hx708_r2,
    "ion/ax628-r2": ax628_r2,
    "ion/hx851-r3": hx851_r3,
    "ion/ax250-r1": ax250_r1,
    "ion/ax431-r1": ax431_r1,
    "ion/tx391-r1": tx391_r1,
    "ion/hx465-r2": hx465_r2,
    "ion/hx657-r2": hx657_r2,
    "ion/px386-r1": px386_r1,
    "ion/px612-r3": px612_r3,
    "ion/px732-r4": px732_r4,
    "ion/ax443-r2": ax443_r2,
    "ion/hx428-r2": hx428_r2,
    "ion/hx788-r2": hx788_r2,
    "ion/ax32-r4": ax32_r4,
    "ion/bx171-r3": bx171_r3,
    "ion/bx490-r1": bx490_r1,
    "ion/hx37-r4": hx37_r4,
    "ion/ax83-r3": ax83_r3,
    "ion/px423-r2": px423_r2,
    "ion/hx239-r3": hx239_r3,
    "ion/px536-r2": px536_r2,
    "ion/ax999-r2": ax999_r2,
    "ion/ax492-r1": ax492_r1,
    "ion/hx246-r1": hx246_r1,
    "ion/px347-r2": px347_r2,
    "ion/ax876-r1": ax876_r1,
    "ion/px234-r1": px234_r1,
    "ion/tx994-r1": tx994_r1,
    "ion/tx699-r2": tx699_r2,
    "ion/tx698-r4": tx698_r4,
    "ion/wx523-r2": wx523_r2,
    "ion/tx913-r1": tx913_r1,
    "ion/ax443-r3": ax443_r3,
    "ion/bx213-r1": bx213_r1,
    "ion/tx634-r1": tx634_r1,
    "ion/tx43-r1": tx43_r1,
    "ion/bx473-r3": bx473_r3,
    "ion/hx950-r4": hx950_r4,
    "ion/tx575-r3": tx575_r3,
    "ion/hx883-r3": hx883_r3,
    "ion/tx462-r4": tx462_r4,
    "ion/px560-r4": px560_r4,
    "ion/px572-r1": px572_r1,
    "ion/px724-r1": px724_r1,
    "ion/ax623-r4": ax623_r4,
    "ion/tx797-r4": tx797_r4,
    "ion/px549-r3": px549_r3,
    "ion/tx813-r3": tx813_r3,
    "ion/ax782-r4": ax782_r4,
    "ion/px649-r1": px649_r1,
    "ion/tx608-r4": tx608_r4,
    "ion/wx906-r1": wx906_r1,
    "ion/hx752-r4": hx752_r4,
    "ion/wx250-r3": wx250_r3,
    "ion/bx358-r1": bx358_r1,
    "ion/wx587-r1": wx587_r1,
    "ion/bx76-r4": bx76_r4,
    "ion/bx717-r2": bx717_r2,
    "ion/bx730-r1": bx730_r1,
    "ion/hx772-r3": hx772_r3,
    "ion/wx648-r4": wx648_r4,
    "ion/tx134-r2": tx134_r2,
    "ion/ax255-r2": ax255_r2,
    "ion/bx611-r3": bx611_r3,
    "ion/tx937-r2": tx937_r2,
    "ion/px169-r4": px169_r4,
    "ion/px988-r1": px988_r1,
    "ion/bx18-r1": bx18_r1,
    "ion/hx201-r4": hx201_r4,
    "ion/px815-r3": px815_r3,
    "ion/hx740-r1": hx740_r1,
    "ion/wx789-r4": wx789_r4,
    "ion/wx183-r3": wx183_r3,
    "ion/bx962-r3": bx962_r3,
    "ion/bx69-r3": bx69_r3,
    "ion/ax486-r2": ax486_r2,
    "ion/tx929-r3": tx929_r3,
    "ion/px628-r3": px628_r3,
    "ion/ax837-r4": ax837_r4,
    "ion/hx382-r1": hx382_r1,
    "ion/bx209-r2": bx209_r2,
    "ion/ax658-r2": ax658_r2,
    "ion/px716-r2": px716_r2,
    "ion/wx543-r3": wx543_r3,
    "ion/px918-r4": px918_r4,
    "ion/px989-r1": px989_r1,
    "ion/tx812-r4": tx812_r4,
    "ion/px643-r4": px643_r4,
    "ion/wx212-r2": wx212_r2,
    "ion/ax43-r2": ax43_r2,
    "ion/bx971-r2": bx971_r2,
    "ion/hx885-r4": hx885_r4,
    "ion/px771-r3": px771_r3,
    "ion/hx530-r4": hx530_r4,
    "ion/px236-r1": px236_r1,
    "ion/px714-r1": px714_r1,
    "ion/px212-r2": px212_r2,
    "ion/ax167-r1": ax167_r1,
    "ion/tx311-r3": tx311_r3,
    "ion/px103-r3": px103_r3,
    "ion/ax945-r3": ax945_r3,
    "ion/hx233-r3": hx233_r3,
    "ion/tx731-r3": tx731_r3,
    "ion/tx96-r2": tx96_r2,
    "ion/bx451-r2": bx451_r2,
    "ion/tx83-r1": tx83_r1,
    "ion/bx877-r2": bx877_r2,
    "ion/wx683-r1": wx683_r1,
    "ion/px53-r3": px53_r3,
    "ion/ax959-r2": ax959_r2,
    "ion/tx714-r4": tx714_r4,
    "ion/bx791-r2": bx791_r2,
    "ion/tx226-r1": tx226_r1,
    "ion/wx998-r2": wx998_r2,
    "ion/px728-r4": px728_r4,
    "ion/tx247-r2": tx247_r2,
    "ion/px27-r4": px27_r4,
    "ion/wx191-r1": wx191_r1,
    "ion/bx570-r1": bx570_r1,
    "ion/tx935-r1": tx935_r1,
    "ion/px453-r1": px453_r1,
    "ion/bx992-r1": bx992_r1,
    "ion/ax932-r3": ax932_r3,
    "ion/ax381-r1": ax381_r1,
    "ion/hx197-r3": hx197_r3,
    "ion/ax546-r4": ax546_r4,
    "ion/bx481-r2": bx481_r2,
    "ion/hx903-r2": hx903_r2,
    "ion/ax792-r1": ax792_r1,
    "ion/bx554-r2": bx554_r2,
    "ion/bx658-r2": bx658_r2,
    "ion/ax87-r1": ax87_r1,
    "ion/bx869-r1": bx869_r1,
    "ion/tx545-r1": tx545_r1,
    "ion/tx901-r1": tx901_r1,
    "ion/tx318-r4": tx318_r4,
    "ion/wx97-r2": wx97_r2,
    "ion/ax609-r4": ax609_r4,
    "ion/bx377-r1": bx377_r1,
    "ion/hx480-r1": hx480_r1,
    "ion/hx781-r4": hx781_r4,
    "ion/tx317-r3": tx317_r3,
    "ion/wx309-r4": wx309_r4,
    "ion/tx37-r1": tx37_r1,
    "ion/bx282-r2": bx282_r2,
    "ion/wx279-r2": wx279_r2,
    "ion/ax540-r2": ax540_r2,
    "ion/ax640-r3": ax640_r3,
    "ion/tx306-r1": tx306_r1,
    "ion/tx470-r1": tx470_r1,
    "ion/hx521-r1": hx521_r1,
    "ion/bx277-r4": bx277_r4,
    "ion/wx761-r4": wx761_r4,
    "ion/px567-r1": px567_r1,
    "ion/bx107-r2": bx107_r2,
    "ion/ax402-r2": ax402_r2,
    "ion/ax220-r2": ax220_r2,
    "ion/px816-r4": px816_r4,
    "ion/tx841-r4": tx841_r4,
    "ion/tx488-r2": tx488_r2,
    "ion/px542-r4": px542_r4,
    "ion/bx516-r1": bx516_r1,
    "ion/px328-r2": px328_r2,
    "ion/wx23-r3": wx23_r3,
    "ion/wx770-r4": wx770_r4,
    "ion/bx16-r4": bx16_r4,
    "ion/px830-r4": px830_r4,
    "ion/tx954-r2": tx954_r2,
    "ion/ax762-r4": ax762_r4,
    "ion/tx724-r4": tx724_r4,
    "ion/wx415-r4": wx415_r4,
    "ion/wx67-r2": wx67_r2,
    "ion/ax744-r3": ax744_r3,
    "ion/hx701-r2": hx701_r2,
    "ion/px622-r4": px622_r4,
    "ion/hx107-r3": hx107_r3,
    "ion/ax212-r2": ax212_r2,
    "ion/hx341-r2": hx341_r2,
    "ion/bx641-r1": bx641_r1,
    "ion/bx199-r4": bx199_r4,
    "ion/hx324-r2": hx324_r2,
    "ion/tx804-r2": tx804_r2,
    "ion/wx933-r3": wx933_r3,
    "ion/ax209-r3": ax209_r3,
    "ion/ax63-r2": ax63_r2,
    "ion/px985-r1": px985_r1,
    "ion/tx603-r2": tx603_r2,
    "ion/px351-r4": px351_r4,
    "ion/wx340-r3": wx340_r3,
    "ion/tx46-r2": tx46_r2,
    "ion/tx128-r1": tx128_r1,
    "ion/wx401-r3": wx401_r3,
    "ion/bx376-r3": bx376_r3,
    "ion/bx669-r2": bx669_r2,
    "ion/wx335-r1": wx335_r1,
    "ion/tx511-r3": tx511_r3,
    "ion/ax396-r3": ax396_r3,
    "ion/ax200-r2": ax200_r2,
    "ion/ax534-r4": ax534_r4,
    "ion/wx952-r2": wx952_r2,
    "ion/hx414-r3": hx414_r3,
    "ion/tx976-r4": tx976_r4,
    "ion/hx705-r2": hx705_r2,
    "ion/hx939-r3": hx939_r3,
    "ion/wx637-r1": wx637_r1,
    "ion/ax920-r3": ax920_r3,
    "ion/hx937-r1": hx937_r1,
    "ion/tx593-r4": tx593_r4,
    "ion/px101-r4": px101_r4,
    "ion/px876-r1": px876_r1,
    "ion/tx408-r4": tx408_r4,
    "ion/hx807-r2": hx807_r2,
    "ion/wx912-r3": wx912_r3,
    "ion/ax955-r1": ax955_r1,
    "ion/ax891-r4": ax891_r4,
    "ion/tx489-r4": tx489_r4,
    "ion/px645-r1": px645_r1,
    "ion/px350-r3": px350_r3,
    "ion/wx483-r3": wx483_r3,
    "ion/px610-r3": px610_r3,
    "ion/wx114-r3": wx114_r3,
    "ion/px674-r3": px674_r3,
    "ion/px107-r4": px107_r4,
    "ion/wx859-r1": wx859_r1,
    "ion/px432-r4": px432_r4,
    "ion/hx431-r1": hx431_r1,
    "ion/bx406-r4": bx406_r4,
    "ion/ax178-r3": ax178_r3,
    "ion/px144-r1": px144_r1,
    "ion/px532-r2": px532_r2,
    "ion/px654-r4": px654_r4,
    "ion/px855-r4": px855_r4,
    "ion/bx278-r2": bx278_r2,
    "ion/ax670-r1": ax670_r1,
    "ion/hx566-r4": hx566_r4,
    "ion/wx346-r3": wx346_r3,
    "ion/tx714-r2": tx714_r2,
    "ion/tx317-r4": tx317_r4,
    "ion/tx326-r3": tx326_r3,
    "ion/wx954-r2": wx954_r2,
    "ion/px492-r2": px492_r2,
    "ion/hx344-r2": hx344_r2,
    "ion/tx440-r2": tx440_r2,
    "ion/tx985-r2": tx985_r2,
    "ion/wx360-r2": wx360_r2,
    "ion/ax363-r3": ax363_r3,
    "ion/px901-r3": px901_r3,
    "ion/tx367-r4": tx367_r4,
    "ion/bx261-r1": bx261_r1,
    "ion/hx707-r1": hx707_r1,
    "ion/bx191-r1": bx191_r1,
    "ion/bx460-r3": bx460_r3,
    "ion/wx717-r2": wx717_r2,
    "ion/bx49-r1": bx49_r1,
    "ion/bx980-r4": bx980_r4,
    "ion/hx129-r3": hx129_r3,
    "ion/bx692-r2": bx692_r2,
    "ion/ax269-r4": ax269_r4,
    "ion/bx55-r3": bx55_r3,
    "ion/wx842-r2": wx842_r2,
    "ion/wx824-r4": wx824_r4,
    "ion/hx993-r1": hx993_r1,
    "ion/hx242-r2": hx242_r2,
    "ion/px170-r1": px170_r1,
    "ion/wx604-r3": wx604_r3,
    "ion/wx354-r1": wx354_r1,
    "ion/tx291-r4": tx291_r4,
    "ion/wx17-r1": wx17_r1,
    "ion/ax852-r1": ax852_r1,
    "ion/px522-r1": px522_r1,
    "ion/hx602-r2": hx602_r2,
    "ion/bx425-r2": bx425_r2,
    "ion/wx225-r4": wx225_r4,
    "ion/wx825-r1": wx825_r1,
    "ion/ax145-r4": ax145_r4,
    "ion/ax66-r1": ax66_r1,
    "ion/px467-r4": px467_r4,
    "ion/px769-r1": px769_r1,
    "ion/px106-r4": px106_r4,
    "ion/wx919-r1": wx919_r1,
    "ion/tx623-r2": tx623_r2,
    "ion/bx906-r3": bx906_r3,
    "ion/px775-r2": px775_r2,
    "ion/px958-r2": px958_r2,
    "ion/tx353-r1": tx353_r1,
    "ion/bx870-r4": bx870_r4,
    "ion/hx177-r3": hx177_r3,
    "ion/px721-r2": px721_r2,
    "ion/wx67-r3": wx67_r3,
    "ion/tx429-r1": tx429_r1,
    "ion/tx553-r3": tx553_r3,
    "ion/hx530-r2": hx530_r2,
    "ion/ax773-r3": ax773_r3,
    "ion/ax71-r2": ax71_r2,
    "ion/wx242-r1": wx242_r1,
    "ion/px510-r2": px510_r2,
    "ion/tx859-r2": tx859_r2,
    "ion/px74-r4": px74_r4,
    "ion/wx822-r4": wx822_r4,
    "ion/bx732-r1": bx732_r1,
    "ion/tx220-r1": tx220_r1,
    "ion/tx890-r1": tx890_r1,
    "ion/bx655-r2": bx655_r2,
    "ion/wx786-r1": wx786_r1,
    "ion/hx893-r4": hx893_r4,
    "ion/bx931-r4": bx931_r4,
    "ion/wx654-r3": wx654_r3,
    "ion/tx530-r4": tx530_r4,
    "ion/wx3-r4": wx3_r4,
    "ion/bx823-r4": bx823_r4,
    "ion/wx22-r1": wx22_r1,
    "ion/tx428-r2": tx428_r2,
    "ion/hx499-r2": hx499_r2,
    "ion/ax627-r4": ax627_r4,
    "ion/px602-r3": px602_r3,
    "ion/wx999-r3": wx999_r3,
    "ion/ax720-r1": ax720_r1,
    "ion/tx770-r3": tx770_r3,
    "ion/px192-r3": px192_r3,
    "ion/px565-r1": px565_r1,
    "ion/wx340-r4": wx340_r4,
    "ion/hx546-r1": hx546_r1,
    "ion/ax423-r2": ax423_r2,
    "ion/wx660-r4": wx660_r4,
    "ion/hx415-r4": hx415_r4,
    "ion/ax967-r1": ax967_r1,
    "ion/px65-r2": px65_r2,
    "ion/bx831-r1": bx831_r1,
    "ion/ax993-r4": ax993_r4,
    "ion/ax144-r3": ax144_r3,
    "ion/bx160-r4": bx160_r4,
    "ion/ax213-r1": ax213_r1,
    "ion/hx312-r2": hx312_r2,
    "ion/px817-r2": px817_r2,
    "ion/ax860-r4": ax860_r4,
    "ion/bx810-r1": bx810_r1,
    "ion/bx918-r1": bx918_r1,
    "ion/hx661-r2": hx661_r2,
    "ion/hx755-r4": hx755_r4,
    "ion/px676-r2": px676_r2,
    "ion/px371-r3": px371_r3,
    "ion/bx581-r3": bx581_r3,
    "ion/px497-r3": px497_r3,
    "ion/wx592-r4": wx592_r4,
    "ion/tx250-r1": tx250_r1,
    "ion/hx978-r1": hx978_r1,
    "ion/hx338-r3": hx338_r3,
    "ion/hx428-r3": hx428_r3,
    "ion/hx48-r4": hx48_r4,
    "ion/bx205-r3": bx205_r3,
    "ion/hx467-r2": hx467_r2,
    "ion/px984-r4": px984_r4,
    "ion/hx956-r1": hx956_r1,
    "ion/hx961-r3": hx961_r3,
    "ion/tx820-r4": tx820_r4,
    "ion/hx456-r2": hx456_r2,
    "ion/px906-r1": px906_r1,
    "ion/bx373-r4": bx373_r4,
    "ion/wx627-r3": wx627_r3,
    "ion/tx481-r3": tx481_r3,
    "ion/hx471-r2": hx471_r2,
    "ion/ax219-r1": ax219_r1,
    "ion/hx19-r4": hx19_r4,
    "ion/tx479-r4": tx479_r4,
    "ion/px104-r2": px104_r2,
    "ion/px766-r2": px766_r2,
    "ion/bx880-r1": bx880_r1,
    "ion/ax110-r4": ax110_r4,
    "ion/tx130-r3": tx130_r3,
    "ion/ax867-r1": ax867_r1,
    "ion/tx275-r3": tx275_r3,
    "ion/bx272-r2": bx272_r2,
    "ion/ax740-r1": ax740_r1,
    "ion/wx720-r4": wx720_r4,
    "ion/hx526-r1": hx526_r1,
    "ion/ax982-r1": ax982_r1,
    "ion/hx900-r4": hx900_r4,
    "ion/px490-r4": px490_r4,
    "ion/tx337-r4": tx337_r4,
    "ion/px406-r4": px406_r4,
    "ion/hx174-r3": hx174_r3,
    "ion/hx68-r4": hx68_r4,
    "ion/px865-r3": px865_r3,
    "ion/hx596-r4": hx596_r4,
    "ion/px124-r4": px124_r4,
    "ion/px970-r4": px970_r4,
    "ion/bx336-r3": bx336_r3,
    "ion/tx24-r4": tx24_r4,
    "ion/ax36-r4": ax36_r4,
    "ion/wx811-r3": wx811_r3,
    "ion/wx387-r2": wx387_r2,
    "ion/hx321-r3": hx321_r3,
    "ion/hx317-r1": hx317_r1,
    "ion/ax495-r2": ax495_r2,
    "ion/wx629-r3": wx629_r3,
    "ion/wx139-r4": wx139_r4,
    "ion/ax907-r1": ax907_r1,
    "ion/ax208-r2": ax208_r2,
    "ion/hx436-r2": hx436_r2,
    "ion/bx879-r1": bx879_r1,
    "ion/px568-r4": px568_r4,
    "ion/wx98-r4": wx98_r4,
    "ion/ax350-r1": ax350_r1,
    "ion/wx438-r1": wx438_r1,
    "ion/ax768-r4": ax768_r4,
    "ion/hx476-r3": hx476_r3,
    "ion/hx74-r1": hx74_r1,
    "ion/tx945-r4": tx945_r4,
    "ion/tx622-r2": tx622_r2,
    "ion/wx811-r4": wx811_r4,
    "ion/wx235-r4": wx235_r4,
    "ion/px923-r3": px923_r3,
    "ion/px506-r2": px506_r2,
    "ion/hx452-r4": hx452_r4,
    "ion/px185-r4": px185_r4,
    "ion/wx239-r4": wx239_r4,
    "ion/wx838-r3": wx838_r3,
    "ion/hx768-r4": hx768_r4,
    "ion/bx720-r2": bx720_r2,
    "ion/tx967-r1": tx967_r1,
    "ion/bx621-r4": bx621_r4,
    "ion/hx254-r4": hx254_r4,
    "ion/wx985-r3": wx985_r3,
    "ion/ax488-r4": ax488_r4,
    "ion/wx610-r2": wx610_r2,
    "ion/ax988-r3": ax988_r3,
    "ion/wx641-r1": wx641_r1,
    "ion/hx598-r4": hx598_r4,
    "ion/px241-r4": px241_r4,
    "ion/px691-r1": px691_r1,
    "ion/hx308-r4": hx308_r4,
    "ion/hx245-r2": hx245_r2,
    "ion/ax971-r1": ax971_r1,
    "ion/px233-r4": px233_r4,
    "ion/bx542-r3": bx542_r3,
    "ion/tx559-r1": tx559_r1,
    "ion/ax911-r3": ax911_r3,
    "ion/bx710-r3": bx710_r3,
    "ion/tx144-r1": tx144_r1,
    "ion/ax19-r3": ax19_r3,
    "ion/hx632-r3": hx632_r3,
    "ion/wx321-r2": wx321_r2,
    "ion/bx147-r2": bx147_r2,
    "ion/wx269-r2": wx269_r2,
    "ion/wx851-r1": wx851_r1,
    "ion/hx787-r3": hx787_r3,
    "ion/bx421-r3": bx421_r3,
    "ion/tx462-r3": tx462_r3,
    "ion/ax872-r4": ax872_r4,
    "ion/ax26-r4": ax26_r4,
    "ion/hx220-r1": hx220_r1,
    "ion/wx345-r2": wx345_r2,
    "ion/bx946-r3": bx946_r3,
    "ion/ax822-r3": ax822_r3,
    "ion/wx544-r2": wx544_r2,
    "ion/bx893-r3": bx893_r3,
    "ion/tx139-r3": tx139_r3,
    "ion/wx98-r3": wx98_r3,
    "ion/tx96-r1": tx96_r1,
    "ion/px374-r4": px374_r4,
    "ion/ax853-r4": ax853_r4,
    "ion/bx996-r3": bx996_r3,
    "ion/px763-r4": px763_r4,
}
