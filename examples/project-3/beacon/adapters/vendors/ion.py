"""Calibration adapters for Ion sensors.

Each adapter applies the vendor's gain and offset, then clamps the value to the range the
sensor is specified for. Models are looked up by ``"ion/<model>"``.
"""
from __future__ import annotations

from functools import partial

from ...core import pipe
from ...models import Reading
from ..helpers import Adapter, Calibrator, bounded, calibrate, linear, scale_shift_clamp, scaled, shifted

MODELS: dict[str, Adapter] = {}


def ax173_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, 0.5), lambda r: bounded(r, -41.2, 102.5))


bx366_r4: Adapter = linear(1.0028, -0.51, -53.6, 110.4)


def px995_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9944), 0.05), -22.1, 105.1)


wx130_r3: Adapter = Calibrator(0.989, -0.3, -35.5, 115.4)


@calibrate(MODELS, "ion/px859-r2")

def px859_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9964), 0.38), -55.0, 110.3)


def hx344_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, 0.28), lambda r: bounded(r, -29.5, 113.5))


wx606_r1: Adapter = partial(scale_shift_clamp, 1.001, 0.13, -45.7, 88.0)


def px525_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0003), 0.27), -42.3, 105.0)


tx981_r1: Adapter = Calibrator(0.994, 0.02, -50.3, 101.5)


@calibrate(MODELS, "ion/tx861-r4")

def tx861_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0066), 0.13), -43.7, 103.1)


def wx563_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, -0.22), lambda r: bounded(r, -28.0, 92.0))


tx844_r1: Adapter = linear(1.0046, -0.41, -21.0, 99.9)


def tx104_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0071), -0.38), -55.8, 112.9)


px854_r4: Adapter = Calibrator(1.0044, 0.45, -53.9, 96.6)


@calibrate(MODELS, "ion/wx251-r2")

def wx251_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0043), 0.04), -55.4, 100.2)


def hx715_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0037), lambda r: shifted(r, 0.28), lambda r: bounded(r, -45.7, 85.5))


ax205_r1: Adapter = partial(scale_shift_clamp, 0.9858, 0.42, -55.4, 89.1)


def tx937_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.009), -0.3), -43.0, 93.6)


tx783_r3: Adapter = Calibrator(0.9868, 0.54, -30.9, 111.8)


@calibrate(MODELS, "ion/bx677-r1")

def bx677_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0039), -0.14), -52.3, 93.8)


def wx11_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.44), lambda r: bounded(r, -48.7, 112.2))


hx675_r3: Adapter = linear(0.9862, -0.37, -28.8, 99.2)


def tx583_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0029), 0.24), -56.3, 110.9)


bx740_r1: Adapter = Calibrator(1.0038, 0.39, -55.8, 95.9)


@calibrate(MODELS, "ion/ax644-r4")

def ax644_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0063), 0.04), -20.4, 81.2)


def px202_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, -0.26), lambda r: bounded(r, -22.2, 109.4))


tx682_r4: Adapter = partial(scale_shift_clamp, 1.0028, 0.28, -30.3, 97.9)


def px225_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0022), 0.17), -47.9, 100.8)


wx86_r3: Adapter = Calibrator(0.9912, 0.16, -36.2, 97.6)


@calibrate(MODELS, "ion/tx921-r4")

def tx921_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0006), 0.13), -58.6, 113.6)


def wx168_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, -0.17), lambda r: bounded(r, -45.0, 95.5))


tx860_r2: Adapter = linear(0.9874, -0.07, -47.7, 84.9)


def tx324_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0137), 0.31), -57.8, 103.0)


ax59_r2: Adapter = Calibrator(0.9892, 0.51, -43.5, 94.9)


@calibrate(MODELS, "ion/wx740-r3")

def wx740_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9907), 0.05), -53.6, 110.4)


def bx289_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, 0.32), lambda r: bounded(r, -42.3, 89.7))


tx750_r3: Adapter = partial(scale_shift_clamp, 0.9899, 0.27, -33.4, 94.3)


def hx714_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.985), 0.56), -39.7, 115.6)


bx306_r4: Adapter = Calibrator(1.001, -0.12, -56.1, 83.5)


@calibrate(MODELS, "ion/wx314-r3")

def wx314_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.005), -0.05), -53.2, 91.1)


def px704_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.985), lambda r: shifted(r, 0.22), lambda r: bounded(r, -50.9, 117.0))


ax297_r3: Adapter = linear(1.0098, -0.14, -52.4, 98.7)


def hx856_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9877), -0.28), -43.0, 87.0)


tx278_r2: Adapter = Calibrator(0.9851, -0.49, -57.8, 97.4)


@calibrate(MODELS, "ion/hx802-r3")

def hx802_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9922), 0.47), -26.1, 87.6)


def tx74_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.47), lambda r: bounded(r, -50.2, 91.0))


bx941_r2: Adapter = partial(scale_shift_clamp, 0.9926, 0.19, -34.7, 112.1)


def px431_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0083), -0.17), -23.7, 113.8)


ax182_r2: Adapter = Calibrator(1.0106, -0.23, -34.6, 109.5)


@calibrate(MODELS, "ion/hx555-r1")

def hx555_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9882), -0.04), -43.1, 96.6)


def hx101_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, 0.23), lambda r: bounded(r, -49.5, 116.3))


bx218_r1: Adapter = linear(1.0115, -0.59, -52.5, 90.5)


def bx756_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0049), 0.28), -33.3, 111.8)


hx283_r4: Adapter = Calibrator(1.003, -0.57, -35.0, 88.0)


@calibrate(MODELS, "ion/tx212-r1")

def tx212_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0147), 0.11), -52.6, 110.5)


def bx185_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, -0.35), lambda r: bounded(r, -38.5, 118.1))


px44_r4: Adapter = partial(scale_shift_clamp, 0.9977, -0.01, -45.4, 94.2)


def tx874_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0083), -0.56), -42.7, 109.8)


wx893_r2: Adapter = Calibrator(0.9991, -0.19, -32.6, 117.1)


@calibrate(MODELS, "ion/bx384-r1")

def bx384_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9895), 0.32), -59.8, 89.0)


def tx977_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, 0.2), lambda r: bounded(r, -49.9, 96.8))


hx717_r1: Adapter = linear(1.0035, -0.53, -27.3, 119.4)


def px558_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9858), 0.08), -42.3, 84.8)


hx324_r4: Adapter = Calibrator(0.9921, 0.37, -32.6, 101.0)


@calibrate(MODELS, "ion/bx571-r2")

def bx571_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9883), -0.48), -46.4, 93.8)


def tx288_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, -0.31), lambda r: bounded(r, -22.7, 80.5))


px836_r3: Adapter = partial(scale_shift_clamp, 0.99, 0.46, -50.6, 98.7)


def bx386_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0128), -0.44), -54.5, 89.0)


ax581_r4: Adapter = Calibrator(0.9873, 0.51, -59.8, 84.4)


@calibrate(MODELS, "ion/wx260-r1")

def wx260_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.995), 0.09), -36.6, 88.1)


def tx678_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, -0.29), lambda r: bounded(r, -24.2, 84.4))


tx649_r1: Adapter = linear(0.9946, -0.52, -49.4, 84.5)


def hx985_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0104), 0.58), -29.3, 93.7)


tx515_r4: Adapter = Calibrator(1.0085, 0.55, -27.5, 80.4)


@calibrate(MODELS, "ion/tx520-r1")

def tx520_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.999), 0.48), -33.5, 106.9)


def ax167_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, -0.23), lambda r: bounded(r, -39.1, 115.3))


wx390_r3: Adapter = partial(scale_shift_clamp, 0.9932, -0.15, -47.7, 112.3)


def wx132_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.997), -0.52), -30.1, 88.2)


px753_r4: Adapter = Calibrator(0.9939, 0.1, -35.7, 109.6)


@calibrate(MODELS, "ion/wx721-r3")

def wx721_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9956), -0.56), -44.1, 88.5)


def ax741_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.58), lambda r: bounded(r, -28.7, 96.6))


hx454_r2: Adapter = linear(1.0065, -0.24, -50.1, 118.5)


def ax51_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9966), 0.41), -50.0, 85.7)


px15_r1: Adapter = Calibrator(0.9974, 0.13, -41.4, 89.4)


@calibrate(MODELS, "ion/ax938-r1")

def ax938_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9929), -0.48), -21.8, 99.6)


def bx486_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, -0.33), lambda r: bounded(r, -29.5, 80.4))


ax60_r2: Adapter = partial(scale_shift_clamp, 1.0127, -0.25, -54.2, 84.6)


def px953_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9867), -0.21), -28.9, 80.5)


px309_r4: Adapter = Calibrator(1.0134, 0.16, -53.2, 106.6)


@calibrate(MODELS, "ion/ax168-r3")

def ax168_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9853), -0.11), -50.4, 118.9)


def hx307_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, 0.34), lambda r: bounded(r, -58.6, 98.1))


ax936_r3: Adapter = linear(1.0036, 0.59, -53.8, 96.2)


def ax478_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0098), -0.4), -54.7, 113.0)


bx706_r3: Adapter = Calibrator(1.0049, -0.56, -39.8, 116.4)


@calibrate(MODELS, "ion/bx312-r1")

def bx312_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0), 0.43), -36.8, 95.2)


def bx71_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, 0.52), lambda r: bounded(r, -42.7, 90.0))


wx148_r3: Adapter = partial(scale_shift_clamp, 1.0051, -0.19, -50.8, 111.2)


def wx724_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9976), -0.31), -28.2, 100.8)


hx995_r4: Adapter = Calibrator(0.9897, 0.43, -31.1, 118.6)


@calibrate(MODELS, "ion/ax380-r1")

def ax380_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9865), -0.42), -33.2, 93.9)


def px693_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.26), lambda r: bounded(r, -29.1, 108.6))


tx723_r2: Adapter = linear(1.0043, 0.55, -44.1, 110.1)


def hx518_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9996), 0.04), -41.0, 103.2)


px364_r2: Adapter = Calibrator(1.0072, -0.3, -44.4, 93.6)


@calibrate(MODELS, "ion/wx546-r4")

def wx546_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0105), 0.31), -40.9, 97.9)


def tx517_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, -0.4), lambda r: bounded(r, -52.1, 113.8))


hx678_r2: Adapter = partial(scale_shift_clamp, 1.0079, 0.31, -39.6, 104.8)


def hx425_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9999), 0.01), -24.5, 91.4)


tx373_r1: Adapter = Calibrator(0.9921, 0.15, -47.5, 117.2)


@calibrate(MODELS, "ion/ax906-r4")

def ax906_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.002), -0.2), -42.6, 92.5)


def bx898_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, 0.2), lambda r: bounded(r, -40.9, 118.2))


px843_r3: Adapter = linear(1.0006, -0.04, -31.3, 89.6)


def ax24_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9894), -0.36), -25.3, 88.2)


tx44_r3: Adapter = Calibrator(1.0074, 0.12, -57.2, 111.2)


@calibrate(MODELS, "ion/px220-r3")

def px220_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0054), 0.45), -30.5, 81.7)


def wx600_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, 0.45), lambda r: bounded(r, -37.0, 98.9))


ax487_r2: Adapter = partial(scale_shift_clamp, 1.0016, -0.6, -43.4, 100.0)


def wx435_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0069), 0.08), -56.7, 117.0)


hx625_r1: Adapter = Calibrator(1.0145, 0.41, -20.3, 105.2)


@calibrate(MODELS, "ion/bx13-r3")

def bx13_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9948), -0.01), -46.3, 106.0)


def px461_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, 0.38), lambda r: bounded(r, -42.4, 104.2))


hx739_r2: Adapter = linear(1.0, -0.2, -50.2, 89.6)


def wx166_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0042), -0.1), -50.4, 109.8)


ax270_r4: Adapter = Calibrator(0.99, 0.57, -46.8, 107.6)


@calibrate(MODELS, "ion/ax150-r1")

def ax150_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0142), 0.05), -34.7, 86.2)


def tx228_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, -0.56), lambda r: bounded(r, -54.6, 104.7))


px643_r1: Adapter = partial(scale_shift_clamp, 1.0102, 0.57, -47.0, 96.9)


def wx773_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9937), -0.3), -39.0, 80.5)


px805_r1: Adapter = Calibrator(1.013, -0.03, -43.9, 100.7)


@calibrate(MODELS, "ion/px336-r1")

def px336_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9965), -0.54), -34.3, 83.7)


def ax513_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, -0.29), lambda r: bounded(r, -24.4, 101.3))


bx924_r3: Adapter = linear(0.9898, -0.2, -45.1, 97.3)


def ax493_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9978), -0.28), -45.3, 96.0)


ax620_r4: Adapter = Calibrator(1.0021, -0.6, -51.1, 96.4)


@calibrate(MODELS, "ion/wx267-r4")

def wx267_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.002), -0.28), -29.8, 99.6)


def px387_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, 0.4), lambda r: bounded(r, -26.0, 97.8))


ax66_r3: Adapter = partial(scale_shift_clamp, 0.9998, 0.16, -43.7, 97.8)


def wx35_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9882), -0.39), -34.9, 118.6)


wx574_r4: Adapter = Calibrator(1.0001, 0.35, -47.3, 98.7)


@calibrate(MODELS, "ion/wx380-r1")

def wx380_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0138), 0.5), -38.3, 98.3)


def px190_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, 0.23), lambda r: bounded(r, -21.5, 109.3))


wx349_r2: Adapter = linear(0.9883, 0.44, -29.5, 83.4)


def hx687_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9989), 0.17), -56.2, 89.8)


ax950_r4: Adapter = Calibrator(0.9896, 0.34, -45.3, 94.6)


@calibrate(MODELS, "ion/bx654-r1")

def bx654_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0061), -0.48), -36.8, 83.4)


def hx269_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, 0.43), lambda r: bounded(r, -31.9, 80.2))


px286_r2: Adapter = partial(scale_shift_clamp, 0.9965, 0.55, -45.4, 104.9)


def ax538_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0032), -0.26), -53.7, 99.5)


wx716_r3: Adapter = Calibrator(1.0088, 0.17, -57.5, 88.8)


@calibrate(MODELS, "ion/px216-r2")

def px216_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0131), -0.38), -21.4, 97.1)


def wx846_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, 0.24), lambda r: bounded(r, -46.6, 115.4))


hx26_r3: Adapter = linear(1.0024, -0.24, -38.2, 116.5)


def ax352_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9949), -0.27), -55.5, 85.5)


px949_r1: Adapter = Calibrator(1.0057, -0.57, -39.3, 109.8)


@calibrate(MODELS, "ion/bx179-r4")

def bx179_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9993), -0.52), -52.9, 100.5)


def tx332_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, -0.12), lambda r: bounded(r, -49.4, 119.1))


bx510_r4: Adapter = partial(scale_shift_clamp, 1.0003, -0.57, -38.3, 90.8)


def wx237_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0052), 0.34), -22.2, 101.6)


ax896_r1: Adapter = Calibrator(0.9909, -0.24, -34.9, 88.9)


@calibrate(MODELS, "ion/wx538-r1")

def wx538_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0143), -0.03), -22.1, 92.6)


def wx554_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, -0.5), lambda r: bounded(r, -48.7, 90.2))


wx219_r1: Adapter = linear(0.9933, -0.52, -57.8, 117.2)


def bx635_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.002), -0.16), -56.1, 83.5)


ax862_r2: Adapter = Calibrator(0.9942, -0.57, -42.6, 83.7)


@calibrate(MODELS, "ion/px680-r3")

def px680_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9983), 0.15), -37.0, 108.4)


def bx686_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, 0.19), lambda r: bounded(r, -41.9, 109.9))


hx271_r2: Adapter = partial(scale_shift_clamp, 0.9854, -0.52, -25.3, 82.7)


def bx111_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9995), -0.46), -44.3, 96.7)


ax471_r2: Adapter = Calibrator(0.9855, 0.38, -46.4, 84.6)


@calibrate(MODELS, "ion/ax576-r1")

def ax576_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0079), 0.43), -29.1, 91.2)


def ax665_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, -0.06), lambda r: bounded(r, -23.2, 113.4))


ax759_r4: Adapter = linear(1.0095, 0.47, -57.9, 87.3)


def wx390_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0026), -0.45), -58.0, 93.7)


bx51_r1: Adapter = Calibrator(1.0105, -0.17, -23.9, 114.1)


@calibrate(MODELS, "ion/px983-r4")

def px983_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0041), 0.24), -23.8, 116.5)


def tx39_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, 0.41), lambda r: bounded(r, -57.0, 84.3))


hx708_r2: Adapter = partial(scale_shift_clamp, 0.9939, 0.41, -26.9, 119.4)


def ax628_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9867), 0.49), -35.8, 115.1)


hx851_r3: Adapter = Calibrator(0.992, 0.3, -53.3, 82.4)


@calibrate(MODELS, "ion/ax250-r1")

def ax250_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0012), -0.19), -52.1, 112.4)


def ax431_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, -0.17), lambda r: bounded(r, -51.1, 81.6))


tx391_r1: Adapter = linear(1.0026, 0.02, -44.9, 84.5)


def hx465_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0099), 0.58), -56.5, 95.9)


hx657_r2: Adapter = Calibrator(0.9873, 0.17, -23.7, 98.7)


@calibrate(MODELS, "ion/px386-r1")

def px386_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9904), -0.35), -55.2, 118.6)


def px612_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, 0.15), lambda r: bounded(r, -39.6, 118.5))


px732_r4: Adapter = partial(scale_shift_clamp, 0.9996, -0.59, -50.8, 96.6)


def ax443_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0079), 0.41), -33.7, 111.2)


hx428_r2: Adapter = Calibrator(1.0083, -0.48, -20.3, 109.3)


@calibrate(MODELS, "ion/hx788-r2")

def hx788_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0102), 0.24), -37.9, 98.9)


def ax32_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.1), lambda r: bounded(r, -29.7, 117.8))


bx171_r3: Adapter = linear(0.9858, 0.48, -46.8, 89.3)


def bx490_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9969), -0.59), -37.9, 103.7)


hx37_r4: Adapter = Calibrator(0.9862, 0.2, -22.3, 100.5)


@calibrate(MODELS, "ion/ax83-r3")

def ax83_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0072), -0.27), -56.8, 90.4)


def px423_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, 0.06), lambda r: bounded(r, -34.0, 94.4))


hx239_r3: Adapter = partial(scale_shift_clamp, 1.0111, -0.47, -32.3, 112.6)


def px536_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0132), -0.44), -58.8, 96.6)


ax999_r2: Adapter = Calibrator(0.9895, -0.08, -29.1, 101.1)


@calibrate(MODELS, "ion/ax492-r1")

def ax492_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9975), 0.25), -59.7, 114.3)


def hx246_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, 0.13), lambda r: bounded(r, -34.4, 97.8))


px347_r2: Adapter = linear(1.0056, -0.44, -53.2, 84.5)


def ax876_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9985), -0.04), -47.7, 92.1)


px234_r1: Adapter = Calibrator(1.0122, 0.36, -24.3, 92.1)


@calibrate(MODELS, "ion/tx994-r1")

def tx994_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9897), 0.18), -53.7, 90.0)


def tx699_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, -0.1), lambda r: bounded(r, -48.1, 84.9))


tx698_r4: Adapter = partial(scale_shift_clamp, 0.9874, -0.44, -27.0, 100.7)


def wx523_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9929), 0.27), -41.9, 94.8)


tx913_r1: Adapter = Calibrator(1.0028, -0.47, -50.9, 81.1)


@calibrate(MODELS, "ion/ax443-r3")

def ax443_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0017), 0.58), -26.9, 111.4)


def bx213_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0047), lambda r: shifted(r, 0.59), lambda r: bounded(r, -30.0, 87.9))


tx634_r1: Adapter = linear(1.0128, -0.09, -41.2, 106.6)


def tx43_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0146), -0.47), -27.0, 92.4)


bx473_r3: Adapter = Calibrator(0.9961, 0.23, -54.0, 100.4)


@calibrate(MODELS, "ion/hx950-r4")

def hx950_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0096), -0.18), -33.5, 98.7)


def tx575_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0024), lambda r: shifted(r, 0.12), lambda r: bounded(r, -40.0, 91.7))


hx883_r3: Adapter = partial(scale_shift_clamp, 0.9855, 0.36, -27.0, 80.8)


def tx462_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9909), -0.32), -20.6, 108.9)


px560_r4: Adapter = Calibrator(0.9874, -0.54, -24.2, 81.3)


@calibrate(MODELS, "ion/px572-r1")

def px572_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0096), 0.34), -42.0, 113.9)


def px724_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, 0.41), lambda r: bounded(r, -49.1, 90.6))


ax623_r4: Adapter = linear(0.9853, -0.23, -50.9, 90.1)


def tx797_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0074), 0.13), -20.6, 88.1)


px549_r3: Adapter = Calibrator(0.9998, 0.41, -44.8, 114.0)


@calibrate(MODELS, "ion/tx813-r3")

def tx813_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9971), -0.14), -54.5, 108.2)


def ax782_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, 0.34), lambda r: bounded(r, -33.3, 108.9))


px649_r1: Adapter = partial(scale_shift_clamp, 0.9918, -0.25, -20.4, 89.2)


def tx608_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.987), 0.15), -44.7, 81.6)


wx906_r1: Adapter = Calibrator(1.0147, -0.02, -59.2, 99.0)


@calibrate(MODELS, "ion/hx752-r4")

def hx752_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0119), -0.52), -46.2, 100.2)


def wx250_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, -0.56), lambda r: bounded(r, -42.9, 101.0))


bx358_r1: Adapter = linear(1.0017, 0.48, -37.4, 85.9)


def wx587_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9944), 0.31), -42.1, 89.5)


bx76_r4: Adapter = Calibrator(0.9893, 0.58, -49.7, 92.2)


@calibrate(MODELS, "ion/bx717-r2")

def bx717_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9931), -0.16), -37.5, 106.4)


def bx730_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, -0.18), lambda r: bounded(r, -23.4, 95.7))


hx772_r3: Adapter = partial(scale_shift_clamp, 0.9941, -0.04, -53.9, 102.3)


def wx648_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9861), 0.36), -46.8, 104.7)


tx134_r2: Adapter = Calibrator(0.9936, -0.03, -22.6, 103.7)


@calibrate(MODELS, "ion/ax255-r2")

def ax255_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9923), -0.48), -26.0, 103.3)


def bx611_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, 0.21), lambda r: bounded(r, -25.6, 103.2))


tx937_r2: Adapter = linear(1.002, 0.34, -48.1, 118.5)


def px169_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.989), 0.05), -55.3, 83.6)


px988_r1: Adapter = Calibrator(1.0098, 0.57, -47.4, 106.7)


@calibrate(MODELS, "ion/bx18-r1")

def bx18_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0107), 0.13), -53.1, 100.9)


def hx201_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, 0.18), lambda r: bounded(r, -32.1, 113.0))


px815_r3: Adapter = partial(scale_shift_clamp, 0.9916, -0.11, -29.5, 89.9)


def hx740_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9936), 0.1), -56.0, 112.4)


wx789_r4: Adapter = Calibrator(0.9897, 0.23, -26.0, 95.8)


@calibrate(MODELS, "ion/wx183-r3")

def wx183_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0149), -0.42), -20.9, 87.9)


def bx962_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, -0.19), lambda r: bounded(r, -48.9, 83.2))


bx69_r3: Adapter = linear(1.0028, 0.57, -50.3, 89.0)


def ax486_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0044), -0.12), -47.1, 87.3)


tx929_r3: Adapter = Calibrator(1.0061, -0.54, -47.4, 87.1)


@calibrate(MODELS, "ion/px628-r3")

def px628_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9933), 0.57), -49.0, 115.3)


def ax837_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, 0.29), lambda r: bounded(r, -28.5, 96.2))


hx382_r1: Adapter = partial(scale_shift_clamp, 1.0096, 0.32, -23.1, 97.3)


def bx209_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9872), 0.25), -45.6, 89.3)


ax658_r2: Adapter = Calibrator(0.9988, 0.37, -20.7, 108.7)


@calibrate(MODELS, "ion/px716-r2")

def px716_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0044), 0.09), -30.2, 93.1)


def wx543_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, 0.02), lambda r: bounded(r, -35.7, 85.3))


px918_r4: Adapter = linear(1.0004, -0.42, -33.7, 103.1)


def px989_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0077), 0.17), -51.2, 102.9)


tx812_r4: Adapter = Calibrator(0.9904, 0.17, -59.0, 98.1)


@calibrate(MODELS, "ion/px643-r4")

def px643_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0144), 0.2), -52.6, 108.9)


def wx212_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, -0.32), lambda r: bounded(r, -23.0, 113.9))


ax43_r2: Adapter = partial(scale_shift_clamp, 1.0007, 0.52, -59.3, 112.4)


def bx971_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0127), -0.19), -23.7, 101.3)


hx885_r4: Adapter = Calibrator(1.0089, -0.28, -43.4, 117.2)


@calibrate(MODELS, "ion/px771-r3")

def px771_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0001), -0.31), -58.2, 108.9)


def hx530_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, 0.2), lambda r: bounded(r, -49.7, 98.3))


px236_r1: Adapter = linear(1.01, 0.13, -31.1, 110.1)


def px714_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0124), 0.48), -57.3, 82.2)


px212_r2: Adapter = Calibrator(1.0117, 0.37, -26.4, 99.1)


@calibrate(MODELS, "ion/ax167-r1")

def ax167_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9863), -0.4), -58.6, 96.3)


def tx311_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, 0.5), lambda r: bounded(r, -25.8, 112.9))


px103_r3: Adapter = partial(scale_shift_clamp, 0.9962, 0.03, -57.8, 96.3)


def ax945_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0), -0.51), -52.3, 82.1)


hx233_r3: Adapter = Calibrator(1.0038, -0.24, -51.4, 117.0)


@calibrate(MODELS, "ion/tx731-r3")

def tx731_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0135), -0.07), -32.1, 88.7)


def tx96_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, 0.28), lambda r: bounded(r, -29.3, 119.7))


bx451_r2: Adapter = linear(0.9953, -0.51, -58.5, 105.8)


def tx83_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9994), 0.52), -20.2, 97.8)


bx877_r2: Adapter = Calibrator(0.9966, 0.44, -27.0, 110.2)


@calibrate(MODELS, "ion/wx683-r1")

def wx683_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9918), -0.12), -40.6, 102.7)


def px53_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, 0.52), lambda r: bounded(r, -30.7, 89.2))


ax959_r2: Adapter = partial(scale_shift_clamp, 0.9917, -0.22, -49.2, 104.5)


def tx714_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9922), 0.4), -39.9, 106.7)


bx791_r2: Adapter = Calibrator(0.9996, 0.37, -28.2, 104.2)


@calibrate(MODELS, "ion/tx226-r1")

def tx226_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0036), -0.28), -48.5, 117.5)


def wx998_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.51), lambda r: bounded(r, -26.4, 95.4))


px728_r4: Adapter = linear(1.0076, -0.06, -58.0, 115.3)


def tx247_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0027), -0.29), -54.8, 85.4)


px27_r4: Adapter = Calibrator(0.9881, -0.28, -20.4, 100.9)


@calibrate(MODELS, "ion/wx191-r1")

def wx191_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0058), 0.59), -29.1, 117.8)


def bx570_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, 0.29), lambda r: bounded(r, -34.5, 112.6))


tx935_r1: Adapter = partial(scale_shift_clamp, 1.0077, -0.53, -54.3, 110.3)


def px453_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0078), 0.06), -28.2, 112.4)


bx992_r1: Adapter = Calibrator(0.9901, 0.12, -41.7, 96.0)


@calibrate(MODELS, "ion/ax932-r3")

def ax932_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0133), 0.53), -57.1, 111.2)


def ax381_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, 0.26), lambda r: bounded(r, -20.5, 95.7))


hx197_r3: Adapter = linear(1.009, -0.35, -54.5, 92.3)


def ax546_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0012), 0.02), -25.0, 92.7)


bx481_r2: Adapter = Calibrator(0.995, -0.6, -39.3, 90.8)


@calibrate(MODELS, "ion/hx903-r2")

def hx903_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0101), -0.24), -36.3, 99.7)


def ax792_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, -0.42), lambda r: bounded(r, -45.8, 108.3))


bx554_r2: Adapter = partial(scale_shift_clamp, 1.0135, 0.6, -29.9, 116.2)


def bx658_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0004), -0.26), -46.8, 100.0)


ax87_r1: Adapter = Calibrator(0.9986, -0.34, -26.4, 93.7)


@calibrate(MODELS, "ion/bx869-r1")

def bx869_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9904), -0.01), -22.7, 110.3)


def tx545_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, 0.44), lambda r: bounded(r, -58.7, 117.3))


tx901_r1: Adapter = linear(1.0108, 0.19, -51.0, 110.4)


def tx318_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0145), -0.29), -39.9, 109.5)


wx97_r2: Adapter = Calibrator(0.9932, -0.36, -38.6, 80.6)


@calibrate(MODELS, "ion/ax609-r4")

def ax609_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0134), -0.13), -20.3, 93.8)


def bx377_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, 0.03), lambda r: bounded(r, -31.5, 90.2))


hx480_r1: Adapter = partial(scale_shift_clamp, 1.0058, -0.26, -48.7, 119.6)


def hx781_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9986), 0.14), -57.9, 103.4)


tx317_r3: Adapter = Calibrator(0.9869, -0.0, -21.9, 91.0)


@calibrate(MODELS, "ion/wx309-r4")

def wx309_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0022), -0.47), -32.8, 102.2)


def tx37_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, -0.12), lambda r: bounded(r, -35.2, 99.2))


bx282_r2: Adapter = linear(1.0009, 0.55, -41.6, 108.1)


def wx279_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9965), 0.22), -21.5, 96.5)


ax540_r2: Adapter = Calibrator(1.0082, 0.37, -27.0, 81.5)


@calibrate(MODELS, "ion/ax640-r3")

def ax640_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0137), 0.21), -54.0, 88.8)


def tx306_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, -0.15), lambda r: bounded(r, -56.2, 91.7))


tx470_r1: Adapter = partial(scale_shift_clamp, 1.0056, -0.45, -45.3, 114.1)


def hx521_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.003), -0.27), -24.5, 97.8)


bx277_r4: Adapter = Calibrator(1.0003, -0.23, -57.6, 119.1)


@calibrate(MODELS, "ion/wx761-r4")

def wx761_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.988), -0.58), -52.1, 93.8)


def px567_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, 0.18), lambda r: bounded(r, -47.1, 93.3))


bx107_r2: Adapter = linear(1.0141, -0.19, -45.1, 113.4)


def ax402_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.013), -0.4), -25.4, 103.9)


ax220_r2: Adapter = Calibrator(1.0108, -0.33, -40.5, 103.2)


@calibrate(MODELS, "ion/px816-r4")

def px816_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0008), 0.44), -33.2, 91.4)


def tx841_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, -0.23), lambda r: bounded(r, -40.9, 117.9))


tx488_r2: Adapter = partial(scale_shift_clamp, 0.9968, 0.5, -32.0, 87.0)


def px542_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9936), 0.19), -25.6, 82.4)


bx516_r1: Adapter = Calibrator(0.9918, -0.25, -56.3, 80.8)


@calibrate(MODELS, "ion/px328-r2")

def px328_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.014), 0.07), -28.6, 99.4)


def wx23_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, 0.46), lambda r: bounded(r, -59.5, 105.0))


wx770_r4: Adapter = linear(1.0032, -0.43, -37.6, 118.9)


def bx16_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0149), 0.18), -52.5, 95.7)


px830_r4: Adapter = Calibrator(0.9953, -0.5, -59.7, 80.8)


@calibrate(MODELS, "ion/tx954-r2")

def tx954_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.014), -0.21), -55.3, 109.6)


def ax762_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, 0.53), lambda r: bounded(r, -53.2, 106.7))


tx724_r4: Adapter = partial(scale_shift_clamp, 1.0006, -0.3, -55.1, 102.7)


def wx415_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0007), 0.05), -58.6, 103.9)


wx67_r2: Adapter = Calibrator(1.0001, -0.49, -29.2, 119.6)


@calibrate(MODELS, "ion/ax744-r3")

def ax744_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0004), -0.05), -43.2, 81.4)


def hx701_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, -0.24), lambda r: bounded(r, -35.6, 93.0))


px622_r4: Adapter = linear(1.0053, 0.48, -53.5, 117.5)


def hx107_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0079), -0.28), -31.0, 95.2)


ax212_r2: Adapter = Calibrator(0.9957, -0.07, -44.3, 89.1)


@calibrate(MODELS, "ion/hx341-r2")

def hx341_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9935), -0.18), -24.4, 81.6)


def bx641_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, 0.42), lambda r: bounded(r, -45.0, 109.6))


bx199_r4: Adapter = partial(scale_shift_clamp, 1.0121, -0.32, -20.9, 80.3)


def hx324_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9942), -0.56), -35.2, 110.2)


tx804_r2: Adapter = Calibrator(0.9903, -0.1, -22.9, 99.6)


@calibrate(MODELS, "ion/wx933-r3")

def wx933_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0084), -0.18), -38.9, 118.1)


def ax209_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.49), lambda r: bounded(r, -45.8, 91.2))


ax63_r2: Adapter = linear(1.01, 0.22, -50.4, 84.3)


def px985_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9863), -0.19), -21.5, 101.1)


tx603_r2: Adapter = Calibrator(0.9961, -0.18, -27.1, 114.2)


@calibrate(MODELS, "ion/px351-r4")

def px351_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.986), 0.17), -39.5, 105.0)


def wx340_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, -0.24), lambda r: bounded(r, -56.3, 104.8))


tx46_r2: Adapter = partial(scale_shift_clamp, 1.0016, -0.25, -34.8, 88.0)


def tx128_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0001), -0.42), -23.4, 94.9)


wx401_r3: Adapter = Calibrator(1.0044, -0.52, -34.9, 82.2)


@calibrate(MODELS, "ion/bx376-r3")

def bx376_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9996), 0.18), -54.3, 85.1)


def bx669_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, -0.28), lambda r: bounded(r, -44.4, 100.8))


wx335_r1: Adapter = linear(1.0061, 0.34, -47.7, 113.9)


def tx511_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.015), -0.38), -32.0, 92.6)


ax396_r3: Adapter = Calibrator(1.0045, 0.23, -47.1, 117.4)


@calibrate(MODELS, "ion/ax200-r2")

def ax200_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9926), 0.56), -49.8, 97.4)


def ax534_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, -0.6), lambda r: bounded(r, -45.3, 96.2))


wx952_r2: Adapter = partial(scale_shift_clamp, 0.9925, 0.13, -40.4, 93.6)


def hx414_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0085), -0.16), -44.9, 109.3)


tx976_r4: Adapter = Calibrator(1.0041, 0.05, -30.4, 88.2)


@calibrate(MODELS, "ion/hx705-r2")

def hx705_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0111), -0.22), -41.4, 83.9)


def hx939_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, -0.13), lambda r: bounded(r, -56.7, 91.6))


wx637_r1: Adapter = linear(1.0091, -0.57, -53.8, 101.3)


def ax920_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9929), 0.08), -53.3, 84.3)


hx937_r1: Adapter = Calibrator(1.0127, 0.18, -32.2, 92.1)


@calibrate(MODELS, "ion/tx593-r4")

def tx593_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0107), 0.56), -57.7, 110.5)


def px101_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, 0.57), lambda r: bounded(r, -24.5, 93.4))


px876_r1: Adapter = partial(scale_shift_clamp, 0.9914, -0.18, -21.1, 91.5)


def tx408_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9983), 0.3), -43.4, 111.7)


hx807_r2: Adapter = Calibrator(1.0112, -0.44, -44.5, 97.3)


@calibrate(MODELS, "ion/wx912-r3")

def wx912_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9968), -0.35), -45.1, 103.2)


def ax955_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, 0.41), lambda r: bounded(r, -57.9, 87.1))


ax891_r4: Adapter = linear(0.9886, -0.51, -36.1, 108.0)


def tx489_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0097), -0.45), -41.8, 92.3)


px645_r1: Adapter = Calibrator(0.987, 0.54, -31.3, 101.0)


@calibrate(MODELS, "ion/px350-r3")

def px350_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0016), 0.08), -37.1, 99.1)


def wx483_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, 0.17), lambda r: bounded(r, -28.7, 94.7))


px610_r3: Adapter = partial(scale_shift_clamp, 1.0096, -0.39, -44.7, 98.0)


def wx114_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9884), 0.11), -49.5, 98.5)


px674_r3: Adapter = Calibrator(0.985, -0.28, -57.4, 106.5)


@calibrate(MODELS, "ion/px107-r4")

def px107_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0132), -0.4), -51.5, 88.5)


def wx859_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0046), lambda r: shifted(r, -0.04), lambda r: bounded(r, -58.2, 92.1))


px432_r4: Adapter = linear(1.0104, 0.04, -26.9, 91.4)


def hx431_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9926), -0.36), -37.4, 83.9)


bx406_r4: Adapter = Calibrator(0.9992, 0.3, -55.7, 92.8)


@calibrate(MODELS, "ion/ax178-r3")

def ax178_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9928), 0.28), -34.1, 106.2)


def px144_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, -0.33), lambda r: bounded(r, -59.8, 116.3))


px532_r2: Adapter = partial(scale_shift_clamp, 1.0105, 0.26, -55.5, 118.8)


def px654_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.991), -0.43), -25.9, 98.8)


px855_r4: Adapter = Calibrator(1.0033, 0.28, -43.2, 97.5)


@calibrate(MODELS, "ion/bx278-r2")

def bx278_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0021), -0.59), -54.0, 100.5)


def ax670_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, 0.06), lambda r: bounded(r, -21.7, 112.3))


hx566_r4: Adapter = linear(1.0071, 0.3, -22.3, 84.9)


def wx346_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0088), 0.13), -58.3, 80.4)


tx714_r2: Adapter = Calibrator(1.0119, -0.09, -33.0, 112.6)


@calibrate(MODELS, "ion/tx317-r4")

def tx317_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9935), -0.39), -32.5, 119.6)


def tx326_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.51), lambda r: bounded(r, -48.4, 81.6))


wx954_r2: Adapter = partial(scale_shift_clamp, 0.9859, -0.49, -39.7, 115.8)


def px492_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9953), 0.24), -47.3, 90.6)


hx344_r2: Adapter = Calibrator(1.0113, 0.44, -43.4, 105.9)


@calibrate(MODELS, "ion/tx440-r2")

def tx440_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0109), -0.24), -29.1, 113.9)


def tx985_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, -0.27), lambda r: bounded(r, -22.9, 83.9))


wx360_r2: Adapter = linear(1.0095, -0.29, -59.0, 115.6)


def ax363_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9946), -0.25), -48.6, 111.3)


px901_r3: Adapter = Calibrator(0.9872, 0.27, -42.9, 115.6)


@calibrate(MODELS, "ion/tx367-r4")

def tx367_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0043), -0.33), -57.3, 117.8)


def bx261_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, -0.56), lambda r: bounded(r, -26.5, 91.5))


hx707_r1: Adapter = partial(scale_shift_clamp, 0.9967, -0.14, -20.3, 85.5)


def bx191_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9938), 0.38), -38.1, 81.9)


bx460_r3: Adapter = Calibrator(1.0114, 0.14, -53.1, 83.4)


@calibrate(MODELS, "ion/wx717-r2")

def wx717_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9935), 0.12), -51.5, 116.5)


def bx49_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, 0.31), lambda r: bounded(r, -36.0, 114.7))


bx980_r4: Adapter = linear(0.9911, 0.59, -27.9, 88.5)


def hx129_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9903), -0.21), -43.9, 96.1)


bx692_r2: Adapter = Calibrator(0.9894, -0.12, -54.9, 90.7)


@calibrate(MODELS, "ion/ax269-r4")

def ax269_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0105), -0.56), -33.7, 93.6)


def bx55_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, 0.58), lambda r: bounded(r, -25.8, 101.6))


wx842_r2: Adapter = partial(scale_shift_clamp, 0.9985, 0.31, -37.8, 112.6)


def wx824_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0136), -0.01), -21.6, 92.2)


hx993_r1: Adapter = Calibrator(0.9861, -0.09, -36.0, 89.0)


@calibrate(MODELS, "ion/hx242-r2")

def hx242_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9888), 0.43), -45.2, 100.9)


def px170_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, -0.34), lambda r: bounded(r, -43.8, 98.1))


wx604_r3: Adapter = linear(1.0032, 0.5, -35.6, 107.8)


def wx354_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9913), -0.0), -42.1, 115.2)


tx291_r4: Adapter = Calibrator(0.9992, -0.25, -53.7, 81.4)


@calibrate(MODELS, "ion/wx17-r1")

def wx17_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9923), -0.59), -26.4, 113.9)


def ax852_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, 0.18), lambda r: bounded(r, -45.0, 90.5))


px522_r1: Adapter = partial(scale_shift_clamp, 1.0085, -0.14, -43.1, 117.3)


def hx602_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0105), 0.36), -24.4, 97.2)


bx425_r2: Adapter = Calibrator(0.9905, 0.1, -50.7, 80.5)


@calibrate(MODELS, "ion/wx225-r4")

def wx225_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0132), 0.53), -21.5, 104.4)


def wx825_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, -0.43), lambda r: bounded(r, -24.9, 99.5))


ax145_r4: Adapter = linear(1.0006, 0.2, -41.1, 90.6)


def ax66_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9965), -0.59), -53.3, 80.4)


px467_r4: Adapter = Calibrator(0.9982, 0.54, -40.6, 103.5)


@calibrate(MODELS, "ion/px769-r1")

def px769_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0088), 0.15), -52.0, 111.4)


def px106_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.58), lambda r: bounded(r, -26.2, 109.4))


wx919_r1: Adapter = partial(scale_shift_clamp, 1.0082, -0.11, -56.2, 119.2)


def tx623_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9925), -0.46), -25.2, 90.4)


bx906_r3: Adapter = Calibrator(0.9961, -0.51, -58.5, 106.9)


@calibrate(MODELS, "ion/px775-r2")

def px775_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0145), -0.07), -32.8, 109.1)


def px958_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, 0.23), lambda r: bounded(r, -36.1, 85.4))


tx353_r1: Adapter = linear(1.0022, -0.4, -32.9, 88.6)


def bx870_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.007), -0.39), -43.4, 110.7)


hx177_r3: Adapter = Calibrator(0.9874, 0.45, -59.1, 113.1)


@calibrate(MODELS, "ion/px721-r2")

def px721_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0103), 0.53), -56.7, 97.3)


def wx67_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.56), lambda r: bounded(r, -46.5, 111.0))


tx429_r1: Adapter = partial(scale_shift_clamp, 0.9963, -0.6, -40.9, 119.4)


def tx553_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0096), 0.04), -59.4, 107.3)


hx530_r2: Adapter = Calibrator(0.9951, -0.17, -52.2, 109.0)


@calibrate(MODELS, "ion/ax773-r3")

def ax773_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9955), -0.0), -50.3, 84.6)


def ax71_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, 0.13), lambda r: bounded(r, -38.9, 115.2))


wx242_r1: Adapter = linear(0.9904, 0.2, -55.6, 119.8)


def px510_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9889), 0.14), -36.8, 113.4)


tx859_r2: Adapter = Calibrator(1.0046, 0.19, -28.9, 88.4)


@calibrate(MODELS, "ion/px74-r4")

def px74_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0141), -0.25), -27.4, 82.3)


def wx822_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, -0.22), lambda r: bounded(r, -23.6, 90.7))


bx732_r1: Adapter = partial(scale_shift_clamp, 0.9922, -0.04, -50.2, 112.5)


def tx220_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9868), -0.21), -26.0, 110.5)


tx890_r1: Adapter = Calibrator(0.987, -0.18, -28.7, 86.4)


@calibrate(MODELS, "ion/bx655-r2")

def bx655_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9996), -0.11), -52.5, 105.7)


def wx786_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, 0.28), lambda r: bounded(r, -40.4, 97.0))


hx893_r4: Adapter = linear(0.9936, -0.18, -44.0, 84.9)


def bx931_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0058), 0.01), -25.0, 113.9)


wx654_r3: Adapter = Calibrator(0.9878, 0.2, -23.3, 99.8)


@calibrate(MODELS, "ion/tx530-r4")

def tx530_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9884), 0.38), -36.4, 112.6)


def wx3_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, 0.39), lambda r: bounded(r, -52.7, 95.8))


bx823_r4: Adapter = partial(scale_shift_clamp, 0.9975, 0.15, -50.2, 104.8)


def wx22_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9964), -0.49), -50.3, 89.5)


tx428_r2: Adapter = Calibrator(1.012, -0.56, -29.2, 90.9)


@calibrate(MODELS, "ion/hx499-r2")

def hx499_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0059), -0.11), -27.3, 103.8)


def ax627_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, -0.58), lambda r: bounded(r, -44.7, 98.1))


px602_r3: Adapter = linear(1.0077, 0.2, -32.3, 105.6)


def wx999_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0075), 0.19), -56.7, 93.9)


ax720_r1: Adapter = Calibrator(1.0107, 0.53, -38.5, 114.4)


@calibrate(MODELS, "ion/tx770-r3")

def tx770_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9873), -0.1), -26.1, 93.9)


def px192_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, 0.29), lambda r: bounded(r, -28.3, 115.9))


px565_r1: Adapter = partial(scale_shift_clamp, 0.9983, -0.46, -38.2, 103.1)


def wx340_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9984), 0.26), -57.0, 95.8)


hx546_r1: Adapter = Calibrator(1.0034, -0.3, -31.8, 102.1)


@calibrate(MODELS, "ion/ax423-r2")

def ax423_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9998), -0.22), -58.1, 105.7)


def wx660_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, 0.55), lambda r: bounded(r, -52.3, 104.1))


hx415_r4: Adapter = linear(1.0124, -0.5, -25.1, 102.2)


def ax967_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9993), -0.47), -55.5, 94.7)


px65_r2: Adapter = Calibrator(0.9947, 0.48, -34.0, 102.5)


@calibrate(MODELS, "ion/bx831-r1")

def bx831_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0067), 0.27), -54.0, 110.5)


def ax993_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, 0.26), lambda r: bounded(r, -45.7, 91.3))


ax144_r3: Adapter = partial(scale_shift_clamp, 1.0009, -0.17, -21.9, 118.1)


def bx160_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9876), -0.23), -22.5, 113.6)


ax213_r1: Adapter = Calibrator(0.9855, -0.3, -31.7, 107.3)


@calibrate(MODELS, "ion/hx312-r2")

def hx312_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.011), 0.49), -32.8, 93.5)


def px817_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, 0.29), lambda r: bounded(r, -39.6, 82.5))


ax860_r4: Adapter = linear(1.0141, -0.42, -25.4, 97.7)


def bx810_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9993), 0.39), -36.4, 117.9)


bx918_r1: Adapter = Calibrator(1.0113, -0.09, -32.3, 108.7)


@calibrate(MODELS, "ion/hx661-r2")

def hx661_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9902), -0.37), -48.0, 84.6)


def hx755_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, 0.08), lambda r: bounded(r, -48.9, 90.2))


px676_r2: Adapter = partial(scale_shift_clamp, 1.0135, -0.47, -20.8, 106.4)


def px371_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0046), 0.54), -33.8, 101.5)


bx581_r3: Adapter = Calibrator(1.0138, 0.58, -58.2, 83.3)


@calibrate(MODELS, "ion/px497-r3")

def px497_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9996), -0.08), -59.0, 84.9)


def wx592_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, 0.14), lambda r: bounded(r, -40.0, 96.3))


tx250_r1: Adapter = linear(0.988, -0.22, -47.2, 104.6)


def hx978_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9883), -0.52), -47.6, 119.1)


hx338_r3: Adapter = Calibrator(1.0038, -0.55, -56.7, 92.4)


@calibrate(MODELS, "ion/hx428-r3")

def hx428_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9994), -0.21), -25.3, 99.5)


def hx48_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.22), lambda r: bounded(r, -20.3, 100.4))


bx205_r3: Adapter = partial(scale_shift_clamp, 0.9968, -0.26, -36.5, 106.5)


def hx467_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9932), 0.42), -31.0, 86.8)


px984_r4: Adapter = Calibrator(0.9854, -0.35, -55.4, 117.3)


@calibrate(MODELS, "ion/hx956-r1")

def hx956_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9901), 0.12), -30.1, 96.0)


def hx961_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, 0.2), lambda r: bounded(r, -45.9, 106.8))


tx820_r4: Adapter = linear(1.0113, -0.03, -42.8, 88.8)


def hx456_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.997), 0.51), -47.0, 99.6)


px906_r1: Adapter = Calibrator(1.0089, -0.02, -24.8, 100.0)


@calibrate(MODELS, "ion/bx373-r4")

def bx373_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9998), -0.55), -45.0, 110.7)


def wx627_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, 0.05), lambda r: bounded(r, -47.7, 83.9))


tx481_r3: Adapter = partial(scale_shift_clamp, 0.9891, 0.28, -49.3, 116.1)


def hx471_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0007), -0.45), -34.7, 112.7)


ax219_r1: Adapter = Calibrator(0.9919, 0.43, -33.1, 114.7)


@calibrate(MODELS, "ion/hx19-r4")

def hx19_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9929), -0.47), -33.0, 108.8)


def tx479_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.32), lambda r: bounded(r, -40.9, 101.7))


px104_r2: Adapter = linear(1.0017, -0.18, -59.8, 82.7)


def px766_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9884), 0.24), -23.6, 115.1)


bx880_r1: Adapter = Calibrator(0.9873, 0.15, -49.4, 94.6)


@calibrate(MODELS, "ion/ax110-r4")

def ax110_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9938), -0.01), -32.5, 102.2)


def tx130_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, -0.36), lambda r: bounded(r, -34.9, 102.3))


ax867_r1: Adapter = partial(scale_shift_clamp, 0.9857, 0.25, -58.4, 104.5)


def tx275_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9923), 0.23), -55.1, 90.9)


bx272_r2: Adapter = Calibrator(0.9948, -0.24, -54.1, 93.4)


@calibrate(MODELS, "ion/ax740-r1")

def ax740_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9946), -0.33), -40.1, 113.9)


def wx720_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.3), lambda r: bounded(r, -36.0, 104.4))


hx526_r1: Adapter = linear(1.0144, -0.1, -56.8, 83.5)


def ax982_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9984), -0.34), -29.9, 82.0)


hx900_r4: Adapter = Calibrator(1.0106, 0.39, -28.0, 103.4)


@calibrate(MODELS, "ion/px490-r4")

def px490_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9906), -0.52), -34.6, 115.4)


def tx337_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.32), lambda r: bounded(r, -50.6, 103.6))


px406_r4: Adapter = partial(scale_shift_clamp, 1.0039, -0.02, -50.6, 117.1)


def hx174_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0065), -0.21), -53.6, 111.4)


hx68_r4: Adapter = Calibrator(0.9862, 0.49, -36.5, 117.7)


@calibrate(MODELS, "ion/px865-r3")

def px865_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.986), -0.21), -31.9, 103.0)


def hx596_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, 0.56), lambda r: bounded(r, -41.0, 80.9))


px124_r4: Adapter = linear(0.9983, -0.11, -39.1, 90.5)


def px970_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9992), -0.39), -51.7, 114.8)


bx336_r3: Adapter = Calibrator(1.0085, 0.22, -22.3, 105.8)


@calibrate(MODELS, "ion/tx24-r4")

def tx24_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9997), 0.35), -51.2, 88.7)


def ax36_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0139), lambda r: shifted(r, -0.12), lambda r: bounded(r, -34.6, 104.8))


wx811_r3: Adapter = partial(scale_shift_clamp, 0.9943, -0.04, -47.7, 105.1)


def wx387_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0141), -0.04), -48.7, 89.9)


hx321_r3: Adapter = Calibrator(0.9979, -0.51, -45.6, 94.1)


@calibrate(MODELS, "ion/hx317-r1")

def hx317_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0018), 0.41), -50.2, 108.0)


def ax495_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, -0.31), lambda r: bounded(r, -24.3, 112.2))


wx629_r3: Adapter = linear(0.9961, 0.3, -49.7, 87.4)


def wx139_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9941), 0.17), -38.4, 100.8)


ax907_r1: Adapter = Calibrator(1.0085, -0.14, -27.7, 80.4)


@calibrate(MODELS, "ion/ax208-r2")

def ax208_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9948), -0.26), -47.6, 110.4)


def hx436_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, 0.55), lambda r: bounded(r, -38.2, 84.5))


bx879_r1: Adapter = partial(scale_shift_clamp, 0.9906, -0.08, -50.7, 99.7)


def px568_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0102), 0.53), -45.7, 107.6)


wx98_r4: Adapter = Calibrator(1.0026, -0.29, -58.1, 104.0)


@calibrate(MODELS, "ion/ax350-r1")

def ax350_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9858), 0.02), -56.1, 100.6)


def wx438_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, 0.04), lambda r: bounded(r, -29.5, 90.1))


ax768_r4: Adapter = linear(1.0067, -0.54, -43.7, 110.9)


def hx476_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0031), 0.1), -55.0, 104.4)


hx74_r1: Adapter = Calibrator(0.9933, 0.09, -47.7, 96.1)


@calibrate(MODELS, "ion/tx945-r4")

def tx945_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0064), 0.5), -23.4, 109.6)


def tx622_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, 0.01), lambda r: bounded(r, -58.8, 81.8))


wx811_r4: Adapter = partial(scale_shift_clamp, 0.9884, 0.12, -48.7, 84.9)


def wx235_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9984), -0.4), -35.6, 101.8)


px923_r3: Adapter = Calibrator(0.9953, -0.14, -42.5, 101.8)


@calibrate(MODELS, "ion/px506-r2")

def px506_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0083), -0.16), -35.5, 113.2)


def hx452_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.48), lambda r: bounded(r, -52.7, 93.1))


px185_r4: Adapter = linear(0.9956, -0.51, -56.4, 108.2)


def wx239_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0138), -0.5), -47.2, 112.1)


wx838_r3: Adapter = Calibrator(1.0093, -0.18, -42.9, 104.3)


@calibrate(MODELS, "ion/hx768-r4")

def hx768_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9919), 0.22), -58.5, 82.4)


def bx720_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, 0.2), lambda r: bounded(r, -58.1, 104.1))


tx967_r1: Adapter = partial(scale_shift_clamp, 1.0044, -0.47, -44.7, 97.6)


def bx621_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9998), -0.02), -45.4, 112.6)


hx254_r4: Adapter = Calibrator(1.0039, 0.29, -47.1, 109.8)


@calibrate(MODELS, "ion/wx985-r3")

def wx985_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9875), -0.28), -39.8, 94.5)


def ax488_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.52), lambda r: bounded(r, -46.2, 109.3))


wx610_r2: Adapter = linear(0.9913, -0.32, -32.5, 93.2)


def ax988_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9922), 0.1), -30.1, 91.0)


wx641_r1: Adapter = Calibrator(1.0091, 0.55, -50.0, 92.0)


@calibrate(MODELS, "ion/hx598-r4")

def hx598_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9928), -0.29), -35.4, 90.5)


def px241_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, -0.38), lambda r: bounded(r, -21.1, 89.3))


px691_r1: Adapter = partial(scale_shift_clamp, 0.9918, -0.44, -36.3, 111.5)


def hx308_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9994), -0.6), -41.0, 107.9)


hx245_r2: Adapter = Calibrator(1.0112, 0.22, -57.2, 113.7)


@calibrate(MODELS, "ion/ax971-r1")

def ax971_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0144), -0.59), -24.7, 111.2)


def px233_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.29), lambda r: bounded(r, -32.4, 85.1))


bx542_r3: Adapter = linear(0.9857, 0.38, -40.4, 83.3)


def tx559_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0051), 0.12), -45.2, 84.7)


ax911_r3: Adapter = Calibrator(0.9959, 0.37, -54.9, 93.2)


@calibrate(MODELS, "ion/bx710-r3")

def bx710_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0063), -0.02), -21.2, 110.4)


def tx144_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, -0.51), lambda r: bounded(r, -45.1, 102.2))


ax19_r3: Adapter = partial(scale_shift_clamp, 1.0022, 0.54, -40.7, 105.9)


def hx632_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0071), 0.36), -36.1, 119.7)


wx321_r2: Adapter = Calibrator(0.9954, -0.04, -45.7, 80.5)


@calibrate(MODELS, "ion/bx147-r2")

def bx147_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9943), 0.57), -53.3, 119.2)


def wx269_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, 0.11), lambda r: bounded(r, -41.2, 118.4))


wx851_r1: Adapter = linear(1.0007, -0.1, -45.4, 104.9)


def hx787_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0103), -0.07), -30.0, 84.5)


bx421_r3: Adapter = Calibrator(1.0003, -0.21, -35.3, 101.9)


@calibrate(MODELS, "ion/tx462-r3")

def tx462_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.992), 0.1), -40.4, 93.8)


def ax872_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, 0.06), lambda r: bounded(r, -24.8, 111.4))


ax26_r4: Adapter = partial(scale_shift_clamp, 0.9926, 0.08, -54.7, 86.0)


def hx220_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0063), -0.58), -31.3, 119.9)


wx345_r2: Adapter = Calibrator(0.9867, -0.12, -21.6, 99.8)


@calibrate(MODELS, "ion/bx946-r3")

def bx946_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0076), -0.59), -34.9, 82.4)


def ax822_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, 0.56), lambda r: bounded(r, -51.6, 104.7))


wx544_r2: Adapter = linear(1.014, -0.38, -46.7, 107.9)


def bx893_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9919), 0.55), -51.9, 102.8)


tx139_r3: Adapter = Calibrator(1.0061, -0.57, -46.3, 92.2)


@calibrate(MODELS, "ion/wx98-r3")

def wx98_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9921), 0.29), -22.8, 95.9)


def tx96_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, 0.32), lambda r: bounded(r, -36.2, 106.6))


px374_r4: Adapter = partial(scale_shift_clamp, 0.9852, 0.13, -25.5, 100.9)


def ax853_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9901), 0.45), -44.9, 116.1)


bx996_r3: Adapter = Calibrator(0.9897, 0.28, -57.9, 110.8)


@calibrate(MODELS, "ion/px763-r4")

def px763_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0058), 0.17), -49.5, 92.3)


MODELS.update({
    "ion/ax173-r3": ax173_r3,
    "ion/bx366-r4": bx366_r4,
    "ion/px995-r3": px995_r3,
    "ion/wx130-r3": wx130_r3,
    "ion/hx344-r3": hx344_r3,
    "ion/wx606-r1": wx606_r1,
    "ion/px525-r3": px525_r3,
    "ion/tx981-r1": tx981_r1,
    "ion/wx563-r3": wx563_r3,
    "ion/tx844-r1": tx844_r1,
    "ion/tx104-r2": tx104_r2,
    "ion/px854-r4": px854_r4,
    "ion/hx715-r4": hx715_r4,
    "ion/ax205-r1": ax205_r1,
    "ion/tx937-r1": tx937_r1,
    "ion/tx783-r3": tx783_r3,
    "ion/wx11-r2": wx11_r2,
    "ion/hx675-r3": hx675_r3,
    "ion/tx583-r4": tx583_r4,
    "ion/bx740-r1": bx740_r1,
    "ion/px202-r3": px202_r3,
    "ion/tx682-r4": tx682_r4,
    "ion/px225-r2": px225_r2,
    "ion/wx86-r3": wx86_r3,
    "ion/wx168-r4": wx168_r4,
    "ion/tx860-r2": tx860_r2,
    "ion/tx324-r3": tx324_r3,
    "ion/ax59-r2": ax59_r2,
    "ion/bx289-r2": bx289_r2,
    "ion/tx750-r3": tx750_r3,
    "ion/hx714-r3": hx714_r3,
    "ion/bx306-r4": bx306_r4,
    "ion/px704-r2": px704_r2,
    "ion/ax297-r3": ax297_r3,
    "ion/hx856-r1": hx856_r1,
    "ion/tx278-r2": tx278_r2,
    "ion/tx74-r2": tx74_r2,
    "ion/bx941-r2": bx941_r2,
    "ion/px431-r3": px431_r3,
    "ion/ax182-r2": ax182_r2,
    "ion/hx101-r2": hx101_r2,
    "ion/bx218-r1": bx218_r1,
    "ion/bx756-r3": bx756_r3,
    "ion/hx283-r4": hx283_r4,
    "ion/bx185-r3": bx185_r3,
    "ion/px44-r4": px44_r4,
    "ion/tx874-r4": tx874_r4,
    "ion/wx893-r2": wx893_r2,
    "ion/tx977-r4": tx977_r4,
    "ion/hx717-r1": hx717_r1,
    "ion/px558-r2": px558_r2,
    "ion/hx324-r4": hx324_r4,
    "ion/tx288-r4": tx288_r4,
    "ion/px836-r3": px836_r3,
    "ion/bx386-r1": bx386_r1,
    "ion/ax581-r4": ax581_r4,
    "ion/tx678-r3": tx678_r3,
    "ion/tx649-r1": tx649_r1,
    "ion/hx985-r4": hx985_r4,
    "ion/tx515-r4": tx515_r4,
    "ion/ax167-r4": ax167_r4,
    "ion/wx390-r3": wx390_r3,
    "ion/wx132-r2": wx132_r2,
    "ion/px753-r4": px753_r4,
    "ion/ax741-r1": ax741_r1,
    "ion/hx454-r2": hx454_r2,
    "ion/ax51-r1": ax51_r1,
    "ion/px15-r1": px15_r1,
    "ion/bx486-r2": bx486_r2,
    "ion/ax60-r2": ax60_r2,
    "ion/px953-r3": px953_r3,
    "ion/px309-r4": px309_r4,
    "ion/hx307-r2": hx307_r2,
    "ion/ax936-r3": ax936_r3,
    "ion/ax478-r3": ax478_r3,
    "ion/bx706-r3": bx706_r3,
    "ion/bx71-r1": bx71_r1,
    "ion/wx148-r3": wx148_r3,
    "ion/wx724-r1": wx724_r1,
    "ion/hx995-r4": hx995_r4,
    "ion/px693-r1": px693_r1,
    "ion/tx723-r2": tx723_r2,
    "ion/hx518-r4": hx518_r4,
    "ion/px364-r2": px364_r2,
    "ion/tx517-r3": tx517_r3,
    "ion/hx678-r2": hx678_r2,
    "ion/hx425-r1": hx425_r1,
    "ion/tx373-r1": tx373_r1,
    "ion/bx898-r1": bx898_r1,
    "ion/px843-r3": px843_r3,
    "ion/ax24-r2": ax24_r2,
    "ion/tx44-r3": tx44_r3,
    "ion/wx600-r2": wx600_r2,
    "ion/ax487-r2": ax487_r2,
    "ion/wx435-r1": wx435_r1,
    "ion/hx625-r1": hx625_r1,
    "ion/px461-r1": px461_r1,
    "ion/hx739-r2": hx739_r2,
    "ion/wx166-r2": wx166_r2,
    "ion/ax270-r4": ax270_r4,
    "ion/tx228-r1": tx228_r1,
    "ion/px643-r1": px643_r1,
    "ion/wx773-r4": wx773_r4,
    "ion/px805-r1": px805_r1,
    "ion/ax513-r3": ax513_r3,
    "ion/bx924-r3": bx924_r3,
    "ion/ax493-r3": ax493_r3,
    "ion/ax620-r4": ax620_r4,
    "ion/px387-r1": px387_r1,
    "ion/ax66-r3": ax66_r3,
    "ion/wx35-r4": wx35_r4,
    "ion/wx574-r4": wx574_r4,
    "ion/px190-r3": px190_r3,
    "ion/wx349-r2": wx349_r2,
    "ion/hx687-r2": hx687_r2,
    "ion/ax950-r4": ax950_r4,
    "ion/hx269-r1": hx269_r1,
    "ion/px286-r2": px286_r2,
    "ion/ax538-r4": ax538_r4,
    "ion/wx716-r3": wx716_r3,
    "ion/wx846-r2": wx846_r2,
    "ion/hx26-r3": hx26_r3,
    "ion/ax352-r3": ax352_r3,
    "ion/px949-r1": px949_r1,
    "ion/tx332-r3": tx332_r3,
    "ion/bx510-r4": bx510_r4,
    "ion/wx237-r1": wx237_r1,
    "ion/ax896-r1": ax896_r1,
    "ion/wx554-r3": wx554_r3,
    "ion/wx219-r1": wx219_r1,
    "ion/bx635-r1": bx635_r1,
    "ion/ax862-r2": ax862_r2,
    "ion/bx686-r2": bx686_r2,
    "ion/hx271-r2": hx271_r2,
    "ion/bx111-r2": bx111_r2,
    "ion/ax471-r2": ax471_r2,
    "ion/ax665-r2": ax665_r2,
    "ion/ax759-r4": ax759_r4,
    "ion/wx390-r1": wx390_r1,
    "ion/bx51-r1": bx51_r1,
    "ion/tx39-r1": tx39_r1,
    "ion/hx708-r2": hx708_r2,
    "ion/ax628-r2": ax628_r2,
    "ion/hx851-r3": hx851_r3,
    "ion/ax431-r1": ax431_r1,
    "ion/tx391-r1": tx391_r1,
    "ion/hx465-r2": hx465_r2,
    "ion/hx657-r2": hx657_r2,
    "ion/px612-r3": px612_r3,
    "ion/px732-r4": px732_r4,
    "ion/ax443-r2": ax443_r2,
    "ion/hx428-r2": hx428_r2,
    "ion/ax32-r4": ax32_r4,
    "ion/bx171-r3": bx171_r3,
    "ion/bx490-r1": bx490_r1,
    "ion/hx37-r4": hx37_r4,
    "ion/px423-r2": px423_r2,
    "ion/hx239-r3": hx239_r3,
    "ion/px536-r2": px536_r2,
    "ion/ax999-r2": ax999_r2,
    "ion/hx246-r1": hx246_r1,
    "ion/px347-r2": px347_r2,
    "ion/ax876-r1": ax876_r1,
    "ion/px234-r1": px234_r1,
    "ion/tx699-r2": tx699_r2,
    "ion/tx698-r4": tx698_r4,
    "ion/wx523-r2": wx523_r2,
    "ion/tx913-r1": tx913_r1,
    "ion/bx213-r1": bx213_r1,
    "ion/tx634-r1": tx634_r1,
    "ion/tx43-r1": tx43_r1,
    "ion/bx473-r3": bx473_r3,
    "ion/tx575-r3": tx575_r3,
    "ion/hx883-r3": hx883_r3,
    "ion/tx462-r4": tx462_r4,
    "ion/px560-r4": px560_r4,
    "ion/px724-r1": px724_r1,
    "ion/ax623-r4": ax623_r4,
    "ion/tx797-r4": tx797_r4,
    "ion/px549-r3": px549_r3,
    "ion/ax782-r4": ax782_r4,
    "ion/px649-r1": px649_r1,
    "ion/tx608-r4": tx608_r4,
    "ion/wx906-r1": wx906_r1,
    "ion/wx250-r3": wx250_r3,
    "ion/bx358-r1": bx358_r1,
    "ion/wx587-r1": wx587_r1,
    "ion/bx76-r4": bx76_r4,
    "ion/bx730-r1": bx730_r1,
    "ion/hx772-r3": hx772_r3,
    "ion/wx648-r4": wx648_r4,
    "ion/tx134-r2": tx134_r2,
    "ion/bx611-r3": bx611_r3,
    "ion/tx937-r2": tx937_r2,
    "ion/px169-r4": px169_r4,
    "ion/px988-r1": px988_r1,
    "ion/hx201-r4": hx201_r4,
    "ion/px815-r3": px815_r3,
    "ion/hx740-r1": hx740_r1,
    "ion/wx789-r4": wx789_r4,
    "ion/bx962-r3": bx962_r3,
    "ion/bx69-r3": bx69_r3,
    "ion/ax486-r2": ax486_r2,
    "ion/tx929-r3": tx929_r3,
    "ion/ax837-r4": ax837_r4,
    "ion/hx382-r1": hx382_r1,
    "ion/bx209-r2": bx209_r2,
    "ion/ax658-r2": ax658_r2,
    "ion/wx543-r3": wx543_r3,
    "ion/px918-r4": px918_r4,
    "ion/px989-r1": px989_r1,
    "ion/tx812-r4": tx812_r4,
    "ion/wx212-r2": wx212_r2,
    "ion/ax43-r2": ax43_r2,
    "ion/bx971-r2": bx971_r2,
    "ion/hx885-r4": hx885_r4,
    "ion/hx530-r4": hx530_r4,
    "ion/px236-r1": px236_r1,
    "ion/px714-r1": px714_r1,
    "ion/px212-r2": px212_r2,
    "ion/tx311-r3": tx311_r3,
    "ion/px103-r3": px103_r3,
    "ion/ax945-r3": ax945_r3,
    "ion/hx233-r3": hx233_r3,
    "ion/tx96-r2": tx96_r2,
    "ion/bx451-r2": bx451_r2,
    "ion/tx83-r1": tx83_r1,
    "ion/bx877-r2": bx877_r2,
    "ion/px53-r3": px53_r3,
    "ion/ax959-r2": ax959_r2,
    "ion/tx714-r4": tx714_r4,
    "ion/bx791-r2": bx791_r2,
    "ion/wx998-r2": wx998_r2,
    "ion/px728-r4": px728_r4,
    "ion/tx247-r2": tx247_r2,
    "ion/px27-r4": px27_r4,
    "ion/bx570-r1": bx570_r1,
    "ion/tx935-r1": tx935_r1,
    "ion/px453-r1": px453_r1,
    "ion/bx992-r1": bx992_r1,
    "ion/ax381-r1": ax381_r1,
    "ion/hx197-r3": hx197_r3,
    "ion/ax546-r4": ax546_r4,
    "ion/bx481-r2": bx481_r2,
    "ion/ax792-r1": ax792_r1,
    "ion/bx554-r2": bx554_r2,
    "ion/bx658-r2": bx658_r2,
    "ion/ax87-r1": ax87_r1,
    "ion/tx545-r1": tx545_r1,
    "ion/tx901-r1": tx901_r1,
    "ion/tx318-r4": tx318_r4,
    "ion/wx97-r2": wx97_r2,
    "ion/bx377-r1": bx377_r1,
    "ion/hx480-r1": hx480_r1,
    "ion/hx781-r4": hx781_r4,
    "ion/tx317-r3": tx317_r3,
    "ion/tx37-r1": tx37_r1,
    "ion/bx282-r2": bx282_r2,
    "ion/wx279-r2": wx279_r2,
    "ion/ax540-r2": ax540_r2,
    "ion/tx306-r1": tx306_r1,
    "ion/tx470-r1": tx470_r1,
    "ion/hx521-r1": hx521_r1,
    "ion/bx277-r4": bx277_r4,
    "ion/px567-r1": px567_r1,
    "ion/bx107-r2": bx107_r2,
    "ion/ax402-r2": ax402_r2,
    "ion/ax220-r2": ax220_r2,
    "ion/tx841-r4": tx841_r4,
    "ion/tx488-r2": tx488_r2,
    "ion/px542-r4": px542_r4,
    "ion/bx516-r1": bx516_r1,
    "ion/wx23-r3": wx23_r3,
    "ion/wx770-r4": wx770_r4,
    "ion/bx16-r4": bx16_r4,
    "ion/px830-r4": px830_r4,
    "ion/ax762-r4": ax762_r4,
    "ion/tx724-r4": tx724_r4,
    "ion/wx415-r4": wx415_r4,
    "ion/wx67-r2": wx67_r2,
    "ion/hx701-r2": hx701_r2,
    "ion/px622-r4": px622_r4,
    "ion/hx107-r3": hx107_r3,
    "ion/ax212-r2": ax212_r2,
    "ion/bx641-r1": bx641_r1,
    "ion/bx199-r4": bx199_r4,
    "ion/hx324-r2": hx324_r2,
    "ion/tx804-r2": tx804_r2,
    "ion/ax209-r3": ax209_r3,
    "ion/ax63-r2": ax63_r2,
    "ion/px985-r1": px985_r1,
    "ion/tx603-r2": tx603_r2,
    "ion/wx340-r3": wx340_r3,
    "ion/tx46-r2": tx46_r2,
    "ion/tx128-r1": tx128_r1,
    "ion/wx401-r3": wx401_r3,
    "ion/bx669-r2": bx669_r2,
    "ion/wx335-r1": wx335_r1,
    "ion/tx511-r3": tx511_r3,
    "ion/ax396-r3": ax396_r3,
    "ion/ax534-r4": ax534_r4,
    "ion/wx952-r2": wx952_r2,
    "ion/hx414-r3": hx414_r3,
    "ion/tx976-r4": tx976_r4,
    "ion/hx939-r3": hx939_r3,
    "ion/wx637-r1": wx637_r1,
    "ion/ax920-r3": ax920_r3,
    "ion/hx937-r1": hx937_r1,
    "ion/px101-r4": px101_r4,
    "ion/px876-r1": px876_r1,
    "ion/tx408-r4": tx408_r4,
    "ion/hx807-r2": hx807_r2,
    "ion/ax955-r1": ax955_r1,
    "ion/ax891-r4": ax891_r4,
    "ion/tx489-r4": tx489_r4,
    "ion/px645-r1": px645_r1,
    "ion/wx483-r3": wx483_r3,
    "ion/px610-r3": px610_r3,
    "ion/wx114-r3": wx114_r3,
    "ion/px674-r3": px674_r3,
    "ion/wx859-r1": wx859_r1,
    "ion/px432-r4": px432_r4,
    "ion/hx431-r1": hx431_r1,
    "ion/bx406-r4": bx406_r4,
    "ion/px144-r1": px144_r1,
    "ion/px532-r2": px532_r2,
    "ion/px654-r4": px654_r4,
    "ion/px855-r4": px855_r4,
    "ion/ax670-r1": ax670_r1,
    "ion/hx566-r4": hx566_r4,
    "ion/wx346-r3": wx346_r3,
    "ion/tx714-r2": tx714_r2,
    "ion/tx326-r3": tx326_r3,
    "ion/wx954-r2": wx954_r2,
    "ion/px492-r2": px492_r2,
    "ion/hx344-r2": hx344_r2,
    "ion/tx985-r2": tx985_r2,
    "ion/wx360-r2": wx360_r2,
    "ion/ax363-r3": ax363_r3,
    "ion/px901-r3": px901_r3,
    "ion/bx261-r1": bx261_r1,
    "ion/hx707-r1": hx707_r1,
    "ion/bx191-r1": bx191_r1,
    "ion/bx460-r3": bx460_r3,
    "ion/bx49-r1": bx49_r1,
    "ion/bx980-r4": bx980_r4,
    "ion/hx129-r3": hx129_r3,
    "ion/bx692-r2": bx692_r2,
    "ion/bx55-r3": bx55_r3,
    "ion/wx842-r2": wx842_r2,
    "ion/wx824-r4": wx824_r4,
    "ion/hx993-r1": hx993_r1,
    "ion/px170-r1": px170_r1,
    "ion/wx604-r3": wx604_r3,
    "ion/wx354-r1": wx354_r1,
    "ion/tx291-r4": tx291_r4,
    "ion/ax852-r1": ax852_r1,
    "ion/px522-r1": px522_r1,
    "ion/hx602-r2": hx602_r2,
    "ion/bx425-r2": bx425_r2,
    "ion/wx825-r1": wx825_r1,
    "ion/ax145-r4": ax145_r4,
    "ion/ax66-r1": ax66_r1,
    "ion/px467-r4": px467_r4,
    "ion/px106-r4": px106_r4,
    "ion/wx919-r1": wx919_r1,
    "ion/tx623-r2": tx623_r2,
    "ion/bx906-r3": bx906_r3,
    "ion/px958-r2": px958_r2,
    "ion/tx353-r1": tx353_r1,
    "ion/bx870-r4": bx870_r4,
    "ion/hx177-r3": hx177_r3,
    "ion/wx67-r3": wx67_r3,
    "ion/tx429-r1": tx429_r1,
    "ion/tx553-r3": tx553_r3,
    "ion/hx530-r2": hx530_r2,
    "ion/ax71-r2": ax71_r2,
    "ion/wx242-r1": wx242_r1,
    "ion/px510-r2": px510_r2,
    "ion/tx859-r2": tx859_r2,
    "ion/wx822-r4": wx822_r4,
    "ion/bx732-r1": bx732_r1,
    "ion/tx220-r1": tx220_r1,
    "ion/tx890-r1": tx890_r1,
    "ion/wx786-r1": wx786_r1,
    "ion/hx893-r4": hx893_r4,
    "ion/bx931-r4": bx931_r4,
    "ion/wx654-r3": wx654_r3,
    "ion/wx3-r4": wx3_r4,
    "ion/bx823-r4": bx823_r4,
    "ion/wx22-r1": wx22_r1,
    "ion/tx428-r2": tx428_r2,
    "ion/ax627-r4": ax627_r4,
    "ion/px602-r3": px602_r3,
    "ion/wx999-r3": wx999_r3,
    "ion/ax720-r1": ax720_r1,
    "ion/px192-r3": px192_r3,
    "ion/px565-r1": px565_r1,
    "ion/wx340-r4": wx340_r4,
    "ion/hx546-r1": hx546_r1,
    "ion/wx660-r4": wx660_r4,
    "ion/hx415-r4": hx415_r4,
    "ion/ax967-r1": ax967_r1,
    "ion/px65-r2": px65_r2,
    "ion/ax993-r4": ax993_r4,
    "ion/ax144-r3": ax144_r3,
    "ion/bx160-r4": bx160_r4,
    "ion/ax213-r1": ax213_r1,
    "ion/px817-r2": px817_r2,
    "ion/ax860-r4": ax860_r4,
    "ion/bx810-r1": bx810_r1,
    "ion/bx918-r1": bx918_r1,
    "ion/hx755-r4": hx755_r4,
    "ion/px676-r2": px676_r2,
    "ion/px371-r3": px371_r3,
    "ion/bx581-r3": bx581_r3,
    "ion/wx592-r4": wx592_r4,
    "ion/tx250-r1": tx250_r1,
    "ion/hx978-r1": hx978_r1,
    "ion/hx338-r3": hx338_r3,
    "ion/hx48-r4": hx48_r4,
    "ion/bx205-r3": bx205_r3,
    "ion/hx467-r2": hx467_r2,
    "ion/px984-r4": px984_r4,
    "ion/hx961-r3": hx961_r3,
    "ion/tx820-r4": tx820_r4,
    "ion/hx456-r2": hx456_r2,
    "ion/px906-r1": px906_r1,
    "ion/wx627-r3": wx627_r3,
    "ion/tx481-r3": tx481_r3,
    "ion/hx471-r2": hx471_r2,
    "ion/ax219-r1": ax219_r1,
    "ion/tx479-r4": tx479_r4,
    "ion/px104-r2": px104_r2,
    "ion/px766-r2": px766_r2,
    "ion/bx880-r1": bx880_r1,
    "ion/tx130-r3": tx130_r3,
    "ion/ax867-r1": ax867_r1,
    "ion/tx275-r3": tx275_r3,
    "ion/bx272-r2": bx272_r2,
    "ion/wx720-r4": wx720_r4,
    "ion/hx526-r1": hx526_r1,
    "ion/ax982-r1": ax982_r1,
    "ion/hx900-r4": hx900_r4,
    "ion/tx337-r4": tx337_r4,
    "ion/px406-r4": px406_r4,
    "ion/hx174-r3": hx174_r3,
    "ion/hx68-r4": hx68_r4,
    "ion/hx596-r4": hx596_r4,
    "ion/px124-r4": px124_r4,
    "ion/px970-r4": px970_r4,
    "ion/bx336-r3": bx336_r3,
    "ion/ax36-r4": ax36_r4,
    "ion/wx811-r3": wx811_r3,
    "ion/wx387-r2": wx387_r2,
    "ion/hx321-r3": hx321_r3,
    "ion/ax495-r2": ax495_r2,
    "ion/wx629-r3": wx629_r3,
    "ion/wx139-r4": wx139_r4,
    "ion/ax907-r1": ax907_r1,
    "ion/hx436-r2": hx436_r2,
    "ion/bx879-r1": bx879_r1,
    "ion/px568-r4": px568_r4,
    "ion/wx98-r4": wx98_r4,
    "ion/wx438-r1": wx438_r1,
    "ion/ax768-r4": ax768_r4,
    "ion/hx476-r3": hx476_r3,
    "ion/hx74-r1": hx74_r1,
    "ion/tx622-r2": tx622_r2,
    "ion/wx811-r4": wx811_r4,
    "ion/wx235-r4": wx235_r4,
    "ion/px923-r3": px923_r3,
    "ion/hx452-r4": hx452_r4,
    "ion/px185-r4": px185_r4,
    "ion/wx239-r4": wx239_r4,
    "ion/wx838-r3": wx838_r3,
    "ion/bx720-r2": bx720_r2,
    "ion/tx967-r1": tx967_r1,
    "ion/bx621-r4": bx621_r4,
    "ion/hx254-r4": hx254_r4,
    "ion/ax488-r4": ax488_r4,
    "ion/wx610-r2": wx610_r2,
    "ion/ax988-r3": ax988_r3,
    "ion/wx641-r1": wx641_r1,
    "ion/px241-r4": px241_r4,
    "ion/px691-r1": px691_r1,
    "ion/hx308-r4": hx308_r4,
    "ion/hx245-r2": hx245_r2,
    "ion/px233-r4": px233_r4,
    "ion/bx542-r3": bx542_r3,
    "ion/tx559-r1": tx559_r1,
    "ion/ax911-r3": ax911_r3,
    "ion/tx144-r1": tx144_r1,
    "ion/ax19-r3": ax19_r3,
    "ion/hx632-r3": hx632_r3,
    "ion/wx321-r2": wx321_r2,
    "ion/wx269-r2": wx269_r2,
    "ion/wx851-r1": wx851_r1,
    "ion/hx787-r3": hx787_r3,
    "ion/bx421-r3": bx421_r3,
    "ion/ax872-r4": ax872_r4,
    "ion/ax26-r4": ax26_r4,
    "ion/hx220-r1": hx220_r1,
    "ion/wx345-r2": wx345_r2,
    "ion/ax822-r3": ax822_r3,
    "ion/wx544-r2": wx544_r2,
    "ion/bx893-r3": bx893_r3,
    "ion/tx139-r3": tx139_r3,
    "ion/tx96-r1": tx96_r1,
    "ion/px374-r4": px374_r4,
    "ion/ax853-r4": ax853_r4,
    "ion/bx996-r3": bx996_r3,
})
