"""Calibration adapters for Juniper sensors.

Each adapter applies the vendor's gain and offset, then clamps the value to the range the
sensor is specified for. Models are looked up by ``"juniper/<model>"``.
"""
from __future__ import annotations

from functools import partial

from ...core import pipe
from ...models import Reading
from ..helpers import Adapter, Calibrator, bounded, calibrate, linear, scale_shift_clamp, scaled, shifted

MODELS: dict[str, Adapter] = {}


def px243_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, 0.35), lambda r: bounded(r, -50.1, 95.8))


bx155_r1: Adapter = linear(1.0048, 0.35, -56.3, 113.2)


def ax706_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9863), 0.13), -22.4, 87.9)


tx867_r1: Adapter = Calibrator(1.0014, -0.49, -47.1, 117.3)


@calibrate(MODELS, "juniper/ax935-r4")

def ax935_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0053), 0.01), -38.7, 84.9)


def tx556_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, -0.52), lambda r: bounded(r, -33.1, 112.1))


px375_r3: Adapter = partial(scale_shift_clamp, 0.9974, -0.24, -32.1, 113.8)


def px805_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0083), 0.21), -43.4, 119.6)


bx707_r3: Adapter = Calibrator(1.0006, 0.41, -36.2, 110.4)


@calibrate(MODELS, "juniper/hx28-r3")

def hx28_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.012), 0.27), -47.6, 103.6)


def wx894_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, -0.35), lambda r: bounded(r, -59.7, 112.4))


hx294_r1: Adapter = linear(1.0149, -0.2, -31.3, 102.8)


def hx433_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9912), 0.45), -51.4, 118.4)


px871_r4: Adapter = Calibrator(1.0143, 0.26, -53.4, 114.5)


@calibrate(MODELS, "juniper/tx794-r1")

def tx794_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0063), 0.04), -47.1, 91.5)


def px697_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0021), lambda r: shifted(r, -0.5), lambda r: bounded(r, -43.8, 80.3))


wx619_r3: Adapter = partial(scale_shift_clamp, 1.0101, -0.33, -39.7, 91.6)


def bx154_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0006), 0.49), -47.4, 80.7)


ax555_r1: Adapter = Calibrator(1.0106, 0.49, -30.3, 116.8)


@calibrate(MODELS, "juniper/px681-r2")

def px681_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9925), -0.27), -40.6, 80.8)


def bx195_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, 0.14), lambda r: bounded(r, -20.5, 80.9))


bx499_r3: Adapter = linear(1.0005, -0.32, -40.0, 101.5)


def ax442_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9877), 0.03), -38.7, 102.6)


hx662_r1: Adapter = Calibrator(1.0095, -0.03, -57.8, 80.7)


@calibrate(MODELS, "juniper/px478-r3")

def px478_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9913), 0.4), -40.1, 108.1)


def bx654_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0046), lambda r: shifted(r, -0.05), lambda r: bounded(r, -51.3, 100.4))


wx497_r2: Adapter = partial(scale_shift_clamp, 0.9979, -0.42, -28.9, 89.0)


def wx340_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.001), 0.28), -43.5, 101.7)


ax64_r4: Adapter = Calibrator(1.0141, -0.04, -57.2, 104.5)


@calibrate(MODELS, "juniper/bx893-r1")

def bx893_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0081), -0.03), -37.9, 118.8)


def px924_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, 0.46), lambda r: bounded(r, -25.7, 91.7))


wx346_r3: Adapter = linear(0.9912, 0.35, -29.0, 111.8)


def hx814_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0018), 0.39), -41.7, 82.8)


hx964_r2: Adapter = Calibrator(1.0119, 0.35, -44.8, 88.1)


@calibrate(MODELS, "juniper/px732-r3")

def px732_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0112), 0.39), -40.7, 80.5)


def wx129_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, -0.27), lambda r: bounded(r, -43.5, 81.6))


ax604_r1: Adapter = partial(scale_shift_clamp, 1.0112, -0.3, -40.4, 118.8)


def tx95_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9904), 0.57), -52.5, 110.1)


hx662_r2: Adapter = Calibrator(1.0088, 0.43, -43.0, 86.4)


@calibrate(MODELS, "juniper/tx619-r2")

def tx619_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0089), 0.08), -44.5, 107.2)


def bx920_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, 0.37), lambda r: bounded(r, -46.6, 86.2))


px149_r3: Adapter = linear(0.9852, -0.6, -47.8, 81.8)


def tx166_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0143), 0.06), -20.3, 86.0)


ax973_r3: Adapter = Calibrator(0.9926, -0.36, -46.3, 112.1)


@calibrate(MODELS, "juniper/px844-r4")

def px844_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.003), -0.01), -21.5, 97.5)


def px651_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, -0.27), lambda r: bounded(r, -29.1, 86.3))


wx763_r4: Adapter = partial(scale_shift_clamp, 0.9863, 0.55, -55.9, 86.9)


def hx597_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0138), -0.54), -58.4, 81.3)


wx890_r1: Adapter = Calibrator(1.0082, -0.01, -48.8, 82.9)


@calibrate(MODELS, "juniper/px46-r1")

def px46_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0052), -0.38), -56.5, 84.4)


def px26_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, -0.57), lambda r: bounded(r, -25.2, 112.3))


px706_r3: Adapter = linear(0.9851, -0.23, -34.9, 115.5)


def bx938_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0048), 0.06), -51.5, 97.5)


hx268_r1: Adapter = Calibrator(0.9894, -0.21, -22.6, 102.4)


@calibrate(MODELS, "juniper/hx523-r4")

def hx523_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9935), -0.38), -57.3, 116.4)


def px288_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, -0.16), lambda r: bounded(r, -56.4, 81.8))


tx716_r4: Adapter = partial(scale_shift_clamp, 0.9924, -0.36, -32.3, 98.5)


def hx518_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0119), 0.09), -42.0, 104.3)


px160_r4: Adapter = Calibrator(1.0139, -0.04, -40.9, 104.7)


@calibrate(MODELS, "juniper/tx490-r1")

def tx490_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0001), -0.51), -54.3, 83.3)


def wx406_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, -0.2), lambda r: bounded(r, -38.8, 116.5))


tx491_r1: Adapter = linear(1.0116, -0.57, -57.6, 101.5)


def wx811_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9941), 0.19), -55.8, 110.6)


px419_r4: Adapter = Calibrator(1.0107, 0.44, -21.8, 93.8)


@calibrate(MODELS, "juniper/ax802-r2")

def ax802_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.989), -0.03), -22.2, 106.6)


def px639_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, 0.21), lambda r: bounded(r, -35.6, 108.5))


ax999_r3: Adapter = partial(scale_shift_clamp, 1.0076, -0.37, -30.5, 88.0)


def wx544_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9913), 0.0), -50.5, 116.0)


tx858_r4: Adapter = Calibrator(1.0057, 0.32, -54.5, 114.5)


@calibrate(MODELS, "juniper/px276-r4")

def px276_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0143), -0.36), -23.7, 81.8)


def wx405_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, -0.1), lambda r: bounded(r, -57.8, 103.4))


tx434_r3: Adapter = linear(0.9975, 0.35, -57.4, 89.9)


def ax373_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0052), 0.36), -50.9, 111.9)


wx923_r2: Adapter = Calibrator(0.9977, 0.29, -57.9, 94.1)


@calibrate(MODELS, "juniper/bx59-r1")

def bx59_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.989), -0.33), -54.0, 87.5)


def bx363_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, 0.29), lambda r: bounded(r, -21.2, 111.6))


bx927_r4: Adapter = partial(scale_shift_clamp, 1.006, 0.01, -44.2, 107.8)


def ax527_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9864), 0.32), -58.2, 97.2)


wx553_r1: Adapter = Calibrator(0.9926, 0.55, -27.6, 90.6)


@calibrate(MODELS, "juniper/tx596-r2")

def tx596_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0125), 0.54), -35.8, 87.7)


def ax253_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, 0.3), lambda r: bounded(r, -45.6, 117.9))


px548_r2: Adapter = linear(0.9961, 0.29, -53.1, 99.4)


def bx959_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.996), 0.17), -20.9, 111.7)


bx356_r4: Adapter = Calibrator(0.9864, -0.01, -57.4, 113.5)


@calibrate(MODELS, "juniper/hx262-r3")

def hx262_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0045), -0.22), -58.6, 109.1)


def ax47_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, 0.17), lambda r: bounded(r, -57.8, 93.5))


ax817_r3: Adapter = partial(scale_shift_clamp, 0.9892, -0.32, -45.9, 100.6)


def ax771_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0134), -0.02), -39.3, 80.6)


ax358_r3: Adapter = Calibrator(1.0031, -0.22, -47.3, 90.5)


@calibrate(MODELS, "juniper/tx371-r3")

def tx371_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0069), 0.18), -50.0, 97.6)


def tx609_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.51), lambda r: bounded(r, -46.7, 89.4))


wx58_r2: Adapter = linear(0.9943, -0.18, -25.1, 110.7)


def bx485_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0143), -0.56), -33.5, 110.5)


tx651_r1: Adapter = Calibrator(1.0092, -0.42, -55.3, 87.4)


@calibrate(MODELS, "juniper/ax857-r1")

def ax857_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0017), -0.5), -27.9, 87.1)


def ax615_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0084), lambda r: shifted(r, 0.17), lambda r: bounded(r, -20.5, 89.4))


bx722_r2: Adapter = partial(scale_shift_clamp, 1.0003, 0.48, -50.0, 110.0)


def px61_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0013), -0.41), -24.0, 88.2)


ax156_r4: Adapter = Calibrator(1.0074, 0.24, -39.1, 83.5)


@calibrate(MODELS, "juniper/ax379-r3")

def ax379_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0054), 0.5), -51.1, 89.9)


def tx591_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, 0.49), lambda r: bounded(r, -49.1, 88.1))


hx538_r2: Adapter = linear(0.9928, -0.42, -57.0, 108.0)


def wx561_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0137), -0.23), -38.0, 84.0)


tx779_r3: Adapter = Calibrator(1.0118, -0.33, -27.8, 100.9)


@calibrate(MODELS, "juniper/px889-r4")

def px889_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0098), -0.12), -52.6, 87.6)


def wx831_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, -0.52), lambda r: bounded(r, -55.8, 80.2))


hx338_r4: Adapter = partial(scale_shift_clamp, 0.9992, 0.12, -43.4, 103.4)


def tx176_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9961), -0.38), -50.2, 114.8)


wx99_r3: Adapter = Calibrator(1.0027, -0.11, -58.6, 101.7)


@calibrate(MODELS, "juniper/wx941-r2")

def wx941_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9878), 0.38), -45.3, 114.0)


def tx115_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, 0.5), lambda r: bounded(r, -46.5, 91.3))


bx830_r3: Adapter = linear(0.995, -0.57, -50.6, 86.7)


def hx866_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9974), -0.04), -48.2, 119.3)


bx372_r2: Adapter = Calibrator(1.0124, 0.58, -54.3, 112.3)


@calibrate(MODELS, "juniper/px192-r4")

def px192_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9948), 0.27), -30.7, 104.9)


def wx642_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, 0.01), lambda r: bounded(r, -23.8, 116.1))


tx768_r4: Adapter = partial(scale_shift_clamp, 0.9899, -0.43, -41.4, 91.6)


def wx905_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0002), -0.21), -50.8, 89.2)


tx92_r4: Adapter = Calibrator(1.01, 0.26, -40.1, 89.5)


@calibrate(MODELS, "juniper/hx157-r4")

def hx157_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0), -0.46), -35.2, 90.8)


def bx669_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, 0.02), lambda r: bounded(r, -21.6, 91.8))


ax475_r4: Adapter = linear(0.9913, 0.25, -57.6, 117.8)


def wx868_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0011), 0.34), -26.3, 95.7)


bx638_r3: Adapter = Calibrator(0.9861, -0.29, -54.4, 106.2)


@calibrate(MODELS, "juniper/px95-r4")

def px95_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0014), -0.58), -31.7, 100.1)


def bx509_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, 0.23), lambda r: bounded(r, -36.9, 84.0))


ax154_r2: Adapter = partial(scale_shift_clamp, 0.9877, -0.39, -33.4, 97.6)


def wx138_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0094), -0.18), -23.3, 110.3)


ax997_r4: Adapter = Calibrator(0.995, -0.55, -39.2, 82.6)


@calibrate(MODELS, "juniper/wx158-r2")

def wx158_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9916), -0.04), -24.7, 91.0)


def px103_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, -0.13), lambda r: bounded(r, -44.4, 84.8))


bx384_r2: Adapter = linear(1.0068, -0.5, -43.7, 98.7)


def tx34_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0062), -0.27), -30.8, 115.3)


px992_r3: Adapter = Calibrator(0.9951, 0.12, -52.5, 85.2)


@calibrate(MODELS, "juniper/tx955-r2")

def tx955_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0065), -0.15), -34.0, 85.9)


def px348_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, 0.58), lambda r: bounded(r, -23.1, 85.2))


px285_r3: Adapter = partial(scale_shift_clamp, 1.0058, 0.57, -47.0, 86.3)


def ax279_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9955), -0.28), -49.6, 99.9)


wx310_r1: Adapter = Calibrator(1.0095, -0.06, -52.6, 98.9)


@calibrate(MODELS, "juniper/hx211-r2")

def hx211_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9954), -0.24), -24.5, 95.0)


def hx589_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, -0.59), lambda r: bounded(r, -54.8, 91.9))


tx710_r4: Adapter = linear(1.0112, 0.05, -30.8, 118.1)


def tx335_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0115), 0.3), -34.5, 90.6)


wx768_r2: Adapter = Calibrator(1.0102, 0.43, -26.2, 119.6)


@calibrate(MODELS, "juniper/tx446-r3")

def tx446_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0068), -0.3), -27.6, 117.3)


def bx552_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, 0.18), lambda r: bounded(r, -55.0, 95.8))


tx264_r3: Adapter = partial(scale_shift_clamp, 0.9917, -0.01, -20.9, 99.1)


def hx412_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.993), -0.48), -31.5, 92.5)


wx776_r2: Adapter = Calibrator(0.9973, 0.21, -33.0, 119.9)


@calibrate(MODELS, "juniper/tx155-r4")

def tx155_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.989), -0.06), -37.9, 89.1)


def wx419_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, 0.3), lambda r: bounded(r, -58.2, 116.0))


bx592_r4: Adapter = linear(1.0096, -0.47, -30.4, 86.8)


def bx538_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0116), 0.47), -56.5, 98.7)


bx640_r3: Adapter = Calibrator(0.9908, -0.26, -25.8, 87.3)


@calibrate(MODELS, "juniper/bx974-r2")

def bx974_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9909), 0.47), -37.8, 111.6)


def bx389_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, -0.46), lambda r: bounded(r, -24.6, 103.1))


tx767_r1: Adapter = partial(scale_shift_clamp, 0.9938, 0.29, -52.1, 94.0)


def ax912_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9941), -0.07), -48.1, 97.5)


hx929_r4: Adapter = Calibrator(0.9995, -0.58, -26.4, 119.9)


@calibrate(MODELS, "juniper/ax577-r2")

def ax577_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9908), 0.53), -56.2, 94.3)


def bx210_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, 0.05), lambda r: bounded(r, -56.8, 118.1))


ax859_r2: Adapter = linear(1.0079, 0.0, -29.6, 93.0)


def ax198_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0124), -0.21), -35.1, 104.9)


tx21_r2: Adapter = Calibrator(0.9939, -0.6, -31.5, 117.5)


@calibrate(MODELS, "juniper/ax370-r3")

def ax370_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0013), -0.22), -27.5, 87.2)


def px755_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, -0.55), lambda r: bounded(r, -23.9, 110.5))


ax85_r2: Adapter = partial(scale_shift_clamp, 1.0038, 0.26, -28.0, 108.0)


def ax754_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0019), 0.17), -23.7, 95.1)


tx124_r1: Adapter = Calibrator(1.012, -0.41, -45.8, 98.3)


@calibrate(MODELS, "juniper/tx36-r2")

def tx36_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9958), -0.53), -40.7, 95.9)


def bx12_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, 0.25), lambda r: bounded(r, -39.0, 111.1))


tx435_r2: Adapter = linear(1.0102, -0.4, -21.5, 101.5)


def bx302_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0071), 0.23), -26.0, 92.8)


px732_r4: Adapter = Calibrator(1.0149, -0.18, -59.2, 112.7)


@calibrate(MODELS, "juniper/bx992-r1")

def bx992_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0127), -0.06), -23.8, 111.7)


def ax729_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, -0.23), lambda r: bounded(r, -37.4, 118.3))


tx448_r1: Adapter = partial(scale_shift_clamp, 0.995, -0.15, -49.1, 84.8)


def px920_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0092), -0.35), -47.3, 98.0)


px544_r1: Adapter = Calibrator(1.0037, 0.27, -47.8, 106.5)


@calibrate(MODELS, "juniper/px544-r3")

def px544_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9938), 0.24), -24.2, 101.5)


def ax385_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, -0.46), lambda r: bounded(r, -44.6, 84.1))


bx15_r3: Adapter = linear(1.0035, 0.58, -33.8, 88.5)


def ax518_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0067), -0.09), -22.9, 118.2)


px917_r1: Adapter = Calibrator(0.9903, -0.19, -20.3, 100.1)


@calibrate(MODELS, "juniper/bx198-r3")

def bx198_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9852), 0.1), -35.7, 89.7)


def hx550_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, 0.28), lambda r: bounded(r, -34.3, 95.6))


ax42_r2: Adapter = partial(scale_shift_clamp, 0.9897, -0.02, -38.2, 94.2)


def px245_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0068), 0.4), -28.4, 102.2)


bx827_r4: Adapter = Calibrator(1.0033, 0.25, -39.0, 86.5)


@calibrate(MODELS, "juniper/wx866-r3")

def wx866_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0101), -0.15), -39.8, 110.0)


def wx823_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, 0.15), lambda r: bounded(r, -43.9, 95.4))


tx970_r3: Adapter = linear(0.9882, 0.49, -44.5, 112.9)


def wx33_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.004), 0.09), -25.8, 101.4)


wx711_r2: Adapter = Calibrator(1.0049, 0.45, -52.5, 118.7)


@calibrate(MODELS, "juniper/bx739-r1")

def bx739_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9929), -0.24), -58.5, 89.3)


def hx919_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, -0.07), lambda r: bounded(r, -38.0, 109.1))


ax832_r3: Adapter = partial(scale_shift_clamp, 1.0104, -0.37, -42.8, 93.4)


def bx175_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9904), 0.06), -38.8, 83.9)


ax474_r1: Adapter = Calibrator(1.0057, 0.48, -44.2, 87.3)


@calibrate(MODELS, "juniper/ax413-r1")

def ax413_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9868), 0.53), -35.0, 99.0)


def ax118_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, 0.12), lambda r: bounded(r, -29.8, 101.9))


hx543_r2: Adapter = linear(1.0019, 0.41, -53.4, 100.2)


def bx164_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0057), 0.56), -20.6, 113.2)


px952_r1: Adapter = Calibrator(1.0141, 0.27, -29.3, 85.4)


@calibrate(MODELS, "juniper/hx839-r1")

def hx839_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9903), -0.35), -54.4, 96.5)


def wx515_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, 0.23), lambda r: bounded(r, -52.4, 94.0))


wx985_r1: Adapter = partial(scale_shift_clamp, 0.9858, 0.24, -56.9, 108.0)


def wx583_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0142), 0.59), -54.2, 111.4)


ax719_r2: Adapter = Calibrator(0.9884, 0.26, -24.8, 91.2)


@calibrate(MODELS, "juniper/hx730-r4")

def hx730_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0027), -0.23), -29.7, 103.9)


def tx81_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, 0.5), lambda r: bounded(r, -51.7, 91.3))


wx952_r2: Adapter = linear(1.0141, 0.39, -47.6, 112.9)


def hx72_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0033), -0.05), -30.0, 100.2)


ax952_r1: Adapter = Calibrator(0.9872, -0.27, -35.2, 115.8)


@calibrate(MODELS, "juniper/bx198-r4")

def bx198_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0093), 0.26), -46.2, 117.9)


def hx139_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, 0.18), lambda r: bounded(r, -57.3, 87.4))


bx427_r4: Adapter = partial(scale_shift_clamp, 0.9937, 0.05, -47.1, 80.1)


def px725_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.995), 0.26), -46.6, 96.7)


px236_r4: Adapter = Calibrator(0.9897, -0.43, -30.8, 118.3)


@calibrate(MODELS, "juniper/ax291-r4")

def ax291_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.009), 0.31), -37.3, 89.2)


def ax333_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, -0.01), lambda r: bounded(r, -38.2, 99.8))


wx720_r3: Adapter = linear(0.9869, -0.33, -38.4, 106.8)


def wx160_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9911), -0.48), -20.3, 116.2)


wx277_r3: Adapter = Calibrator(1.002, -0.34, -51.2, 87.9)


@calibrate(MODELS, "juniper/ax945-r3")

def ax945_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9917), -0.29), -50.8, 112.8)


def tx774_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.11), lambda r: bounded(r, -31.4, 105.0))


wx149_r2: Adapter = partial(scale_shift_clamp, 1.0062, -0.12, -44.1, 117.1)


def wx335_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9859), -0.04), -21.0, 117.8)


hx622_r2: Adapter = Calibrator(0.9921, -0.03, -24.4, 118.8)


@calibrate(MODELS, "juniper/px405-r1")

def px405_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9879), -0.29), -25.3, 114.8)


def tx688_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, -0.55), lambda r: bounded(r, -51.6, 80.0))


bx365_r2: Adapter = linear(1.0102, -0.29, -34.9, 83.3)


def tx829_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9908), -0.11), -46.2, 87.0)


wx822_r2: Adapter = Calibrator(0.9944, -0.37, -49.0, 90.3)


@calibrate(MODELS, "juniper/tx209-r1")

def tx209_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9931), -0.56), -48.9, 105.7)


def px180_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, 0.57), lambda r: bounded(r, -50.9, 98.4))


bx561_r1: Adapter = partial(scale_shift_clamp, 0.9916, 0.23, -28.9, 87.5)


def ax498_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0036), 0.12), -56.6, 82.9)


px410_r2: Adapter = Calibrator(0.9888, -0.12, -22.9, 101.7)


@calibrate(MODELS, "juniper/wx463-r2")

def wx463_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0035), 0.16), -50.1, 80.3)


def px614_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, -0.3), lambda r: bounded(r, -35.7, 105.6))


hx275_r2: Adapter = linear(1.003, -0.35, -27.1, 84.7)


def px270_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0089), 0.23), -46.7, 91.2)


wx401_r2: Adapter = Calibrator(0.9979, 0.39, -45.2, 108.2)


@calibrate(MODELS, "juniper/px315-r3")

def px315_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0124), 0.42), -32.2, 85.7)


def ax231_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, -0.1), lambda r: bounded(r, -34.8, 100.1))


px565_r2: Adapter = partial(scale_shift_clamp, 1.0097, -0.29, -35.6, 84.9)


def px156_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9926), 0.1), -47.6, 116.9)


ax15_r1: Adapter = Calibrator(0.9951, -0.15, -54.1, 103.0)


@calibrate(MODELS, "juniper/tx171-r1")

def tx171_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9956), -0.58), -47.4, 88.3)


def px571_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, 0.47), lambda r: bounded(r, -29.6, 87.5))


ax856_r4: Adapter = linear(0.9939, -0.45, -52.7, 98.9)


def bx94_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0037), -0.52), -32.2, 107.3)


bx739_r2: Adapter = Calibrator(1.0111, -0.19, -34.9, 110.2)


@calibrate(MODELS, "juniper/tx831-r3")

def tx831_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9942), 0.26), -24.2, 118.0)


def tx418_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0139), lambda r: shifted(r, -0.23), lambda r: bounded(r, -45.4, 112.6))


ax160_r4: Adapter = partial(scale_shift_clamp, 1.0027, 0.57, -20.6, 90.2)


def px913_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9916), -0.48), -37.1, 105.4)


wx569_r3: Adapter = Calibrator(0.9919, 0.5, -45.1, 110.7)


@calibrate(MODELS, "juniper/tx62-r3")

def tx62_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0008), 0.2), -29.7, 89.2)


def bx970_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, -0.27), lambda r: bounded(r, -35.9, 104.7))


ax950_r2: Adapter = linear(1.0042, -0.39, -21.0, 85.1)


def bx590_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9862), 0.29), -32.9, 80.9)


bx887_r3: Adapter = Calibrator(0.9986, -0.29, -24.5, 90.6)


@calibrate(MODELS, "juniper/ax999-r1")

def ax999_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0024), 0.3), -48.2, 117.2)


def wx261_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, 0.3), lambda r: bounded(r, -24.2, 103.4))


wx144_r4: Adapter = partial(scale_shift_clamp, 1.0032, -0.3, -57.9, 85.7)


def hx121_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9991), 0.33), -26.0, 80.9)


bx173_r3: Adapter = Calibrator(0.9885, -0.36, -48.3, 101.3)


@calibrate(MODELS, "juniper/hx123-r2")

def hx123_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0073), -0.23), -59.2, 96.9)


def ax865_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.24), lambda r: bounded(r, -52.5, 81.1))


wx53_r1: Adapter = linear(1.011, 0.44, -27.2, 119.1)


def tx742_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.011), -0.33), -26.8, 104.7)


bx21_r1: Adapter = Calibrator(1.013, -0.17, -56.1, 107.7)


@calibrate(MODELS, "juniper/px741-r1")

def px741_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9938), 0.52), -39.0, 112.4)


def wx736_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, 0.52), lambda r: bounded(r, -35.0, 108.4))


px823_r4: Adapter = partial(scale_shift_clamp, 0.9979, 0.34, -51.0, 119.2)


def bx341_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9915), -0.42), -56.2, 115.5)


hx649_r1: Adapter = Calibrator(0.9967, 0.24, -47.4, 95.5)


@calibrate(MODELS, "juniper/px846-r2")

def px846_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0089), 0.44), -48.1, 94.9)


def tx76_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, 0.43), lambda r: bounded(r, -52.4, 118.3))


hx50_r4: Adapter = linear(1.009, -0.57, -29.4, 88.7)


def ax270_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0059), 0.16), -33.0, 87.2)


hx280_r1: Adapter = Calibrator(1.0004, 0.17, -58.5, 112.0)


@calibrate(MODELS, "juniper/hx206-r4")

def hx206_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0124), -0.31), -57.0, 83.5)


def ax538_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, -0.08), lambda r: bounded(r, -52.7, 103.9))


ax420_r1: Adapter = partial(scale_shift_clamp, 0.9978, -0.09, -57.6, 90.4)


def px6_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0105), 0.1), -41.5, 105.7)


ax387_r3: Adapter = Calibrator(1.0026, 0.11, -38.7, 85.1)


@calibrate(MODELS, "juniper/ax437-r2")

def ax437_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9973), 0.4), -46.7, 98.8)


def bx130_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, 0.51), lambda r: bounded(r, -55.6, 111.2))


bx575_r1: Adapter = linear(1.0098, 0.36, -40.1, 95.8)


def ax460_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9959), 0.46), -41.8, 111.8)


px730_r3: Adapter = Calibrator(1.0012, -0.33, -53.1, 95.7)


@calibrate(MODELS, "juniper/ax515-r1")

def ax515_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0061), -0.42), -23.7, 97.0)


def bx553_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, -0.36), lambda r: bounded(r, -46.4, 93.8))


ax64_r1: Adapter = partial(scale_shift_clamp, 0.9897, 0.23, -37.3, 94.9)


def bx405_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.008), -0.3), -40.7, 91.4)


px806_r4: Adapter = Calibrator(0.9956, 0.08, -34.0, 118.1)


@calibrate(MODELS, "juniper/ax304-r1")

def ax304_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0021), 0.21), -38.1, 105.2)


def px142_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, -0.26), lambda r: bounded(r, -36.6, 99.1))


hx425_r3: Adapter = linear(1.0109, -0.31, -57.4, 80.2)


def ax774_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0084), 0.03), -34.3, 88.9)


hx442_r3: Adapter = Calibrator(0.9973, 0.6, -56.3, 109.9)


@calibrate(MODELS, "juniper/tx680-r3")

def tx680_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0132), -0.34), -27.7, 115.9)


def bx767_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, 0.39), lambda r: bounded(r, -37.9, 98.8))


bx694_r1: Adapter = partial(scale_shift_clamp, 0.9912, -0.46, -34.1, 119.3)


def wx658_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9951), -0.28), -20.0, 81.0)


px378_r4: Adapter = Calibrator(0.9936, 0.16, -22.6, 106.0)


@calibrate(MODELS, "juniper/hx103-r3")

def hx103_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9855), -0.22), -21.8, 100.4)


def tx414_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, 0.31), lambda r: bounded(r, -44.4, 118.9))


bx727_r3: Adapter = linear(0.9878, 0.32, -56.2, 99.3)


def px127_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0102), -0.43), -44.9, 111.0)


px334_r1: Adapter = Calibrator(0.9957, 0.3, -25.9, 96.8)


@calibrate(MODELS, "juniper/tx235-r3")

def tx235_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9929), -0.26), -47.3, 119.8)


def tx366_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, 0.31), lambda r: bounded(r, -52.1, 110.6))


tx52_r4: Adapter = partial(scale_shift_clamp, 0.9908, 0.16, -23.2, 90.7)


def tx511_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9902), 0.58), -58.8, 86.0)


tx196_r1: Adapter = Calibrator(0.997, -0.36, -50.3, 113.0)


@calibrate(MODELS, "juniper/wx69-r2")

def wx69_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9869), 0.01), -54.4, 105.4)


def tx237_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.35), lambda r: bounded(r, -30.3, 82.5))


tx481_r1: Adapter = linear(0.9881, -0.26, -56.5, 87.3)


def hx510_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0085), 0.25), -40.7, 115.2)


hx800_r1: Adapter = Calibrator(0.9908, 0.09, -48.8, 118.5)


@calibrate(MODELS, "juniper/hx31-r4")

def hx31_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0124), -0.35), -38.5, 112.5)


def bx846_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, -0.3), lambda r: bounded(r, -26.5, 114.3))


ax427_r3: Adapter = partial(scale_shift_clamp, 0.995, 0.4, -48.9, 113.9)


def wx327_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9924), -0.58), -47.8, 96.0)


ax430_r4: Adapter = Calibrator(1.0045, 0.12, -21.3, 80.0)


@calibrate(MODELS, "juniper/tx221-r3")

def tx221_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0109), 0.41), -28.7, 88.9)


def hx637_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, -0.09), lambda r: bounded(r, -54.8, 88.4))


ax128_r2: Adapter = linear(1.0071, 0.46, -24.1, 94.9)


def hx567_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9998), -0.06), -56.1, 96.4)


wx356_r3: Adapter = Calibrator(0.9882, 0.26, -55.1, 117.6)


@calibrate(MODELS, "juniper/ax980-r3")

def ax980_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9975), 0.49), -28.7, 103.8)


def tx425_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0036), lambda r: shifted(r, 0.02), lambda r: bounded(r, -57.1, 116.2))


px712_r2: Adapter = partial(scale_shift_clamp, 1.0039, 0.04, -26.6, 119.3)


def bx483_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0138), 0.22), -55.4, 110.5)


hx834_r1: Adapter = Calibrator(0.9922, 0.16, -44.3, 99.9)


@calibrate(MODELS, "juniper/hx436-r3")

def hx436_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0019), -0.37), -35.8, 102.7)


def px227_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, -0.07), lambda r: bounded(r, -46.0, 115.9))


wx727_r1: Adapter = linear(1.0021, -0.06, -42.1, 102.2)


def wx734_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0126), -0.27), -22.5, 83.9)


hx710_r3: Adapter = Calibrator(0.9858, -0.41, -23.0, 81.6)


@calibrate(MODELS, "juniper/ax387-r1")

def ax387_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0132), -0.51), -56.8, 89.0)


def px740_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, -0.19), lambda r: bounded(r, -43.0, 113.9))


tx523_r2: Adapter = partial(scale_shift_clamp, 0.9943, -0.25, -26.8, 119.1)


def px63_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9891), -0.13), -34.0, 83.6)


wx408_r3: Adapter = Calibrator(0.9912, -0.15, -35.2, 87.0)


@calibrate(MODELS, "juniper/bx666-r2")

def bx666_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0045), -0.46), -29.3, 96.2)


def px312_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, 0.3), lambda r: bounded(r, -27.0, 109.7))


tx485_r3: Adapter = linear(0.9875, -0.17, -39.2, 108.4)


def bx745_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.993), 0.39), -44.4, 103.2)


tx226_r1: Adapter = Calibrator(0.9936, 0.37, -28.5, 118.3)


@calibrate(MODELS, "juniper/tx82-r1")

def tx82_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.009), 0.44), -33.1, 116.4)


def px172_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, 0.31), lambda r: bounded(r, -26.3, 85.2))


bx323_r1: Adapter = partial(scale_shift_clamp, 0.9936, -0.49, -51.8, 111.5)


def hx379_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0128), 0.1), -44.7, 82.0)


tx308_r3: Adapter = Calibrator(1.0136, 0.49, -40.6, 118.0)


@calibrate(MODELS, "juniper/hx115-r4")

def hx115_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9943), -0.34), -59.8, 80.5)


def bx327_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, -0.48), lambda r: bounded(r, -38.3, 93.8))


bx67_r2: Adapter = linear(1.0139, 0.5, -58.5, 93.0)


def px694_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9903), 0.04), -45.3, 108.0)


wx94_r3: Adapter = Calibrator(0.9919, -0.45, -49.1, 114.0)


@calibrate(MODELS, "juniper/px507-r3")

def px507_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0019), 0.43), -36.4, 112.4)


def tx37_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0077), lambda r: shifted(r, 0.12), lambda r: bounded(r, -35.8, 97.2))


hx571_r2: Adapter = partial(scale_shift_clamp, 1.004, 0.45, -35.0, 89.6)


def px219_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0002), -0.3), -34.2, 103.0)


ax588_r1: Adapter = Calibrator(0.9984, -0.25, -37.0, 118.7)


@calibrate(MODELS, "juniper/ax333-r1")

def ax333_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0097), -0.58), -47.1, 117.2)


def ax546_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, 0.33), lambda r: bounded(r, -56.2, 86.7))


ax860_r4: Adapter = linear(0.9933, 0.29, -47.4, 107.9)


def ax366_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0121), -0.17), -21.0, 119.8)


hx942_r3: Adapter = Calibrator(1.0132, 0.31, -37.2, 115.3)


@calibrate(MODELS, "juniper/wx879-r4")

def wx879_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0057), -0.57), -51.5, 83.2)


def px335_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, -0.09), lambda r: bounded(r, -35.0, 114.0))


wx294_r1: Adapter = partial(scale_shift_clamp, 1.0074, 0.22, -43.9, 96.3)


def bx933_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9872), -0.0), -57.3, 100.2)


hx269_r3: Adapter = Calibrator(0.9928, -0.04, -48.3, 95.7)


@calibrate(MODELS, "juniper/px40-r1")

def px40_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0143), -0.58), -43.1, 115.3)


def wx988_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, 0.47), lambda r: bounded(r, -38.6, 100.4))


bx925_r1: Adapter = linear(0.9931, -0.39, -43.5, 105.6)


def hx460_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9886), -0.05), -26.7, 115.3)


tx102_r4: Adapter = Calibrator(0.9972, -0.03, -53.9, 115.1)


@calibrate(MODELS, "juniper/hx437-r1")

def hx437_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9967), 0.03), -46.0, 106.9)


def hx56_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.39), lambda r: bounded(r, -55.4, 119.8))


ax25_r4: Adapter = partial(scale_shift_clamp, 0.9888, 0.19, -32.5, 102.6)


def tx531_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0084), -0.49), -44.1, 113.5)


px766_r1: Adapter = Calibrator(0.9923, 0.05, -30.3, 86.6)


@calibrate(MODELS, "juniper/hx971-r2")

def hx971_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0056), -0.47), -55.3, 100.3)


def wx960_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, -0.5), lambda r: bounded(r, -59.3, 111.9))


px786_r2: Adapter = linear(0.9914, -0.41, -41.1, 114.2)


def tx239_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0099), 0.39), -44.2, 118.8)


px350_r3: Adapter = Calibrator(1.0012, -0.58, -56.8, 100.8)


@calibrate(MODELS, "juniper/bx92-r3")

def bx92_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0138), 0.56), -21.2, 118.8)


def tx316_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, 0.1), lambda r: bounded(r, -34.0, 107.1))


wx113_r3: Adapter = partial(scale_shift_clamp, 0.9933, -0.55, -51.7, 90.8)


def wx141_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9857), -0.06), -20.9, 101.5)


bx324_r3: Adapter = Calibrator(1.006, 0.02, -45.4, 94.2)


@calibrate(MODELS, "juniper/hx392-r1")

def hx392_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9952), -0.31), -35.1, 109.2)


def ax164_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, -0.24), lambda r: bounded(r, -44.0, 111.2))


wx511_r4: Adapter = linear(1.0122, -0.57, -27.2, 108.5)


def hx299_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0115), -0.42), -50.3, 110.5)


bx412_r3: Adapter = Calibrator(1.0055, -0.5, -31.9, 117.8)


@calibrate(MODELS, "juniper/ax707-r4")

def ax707_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9919), -0.04), -59.9, 96.9)


def tx763_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, 0.41), lambda r: bounded(r, -44.8, 115.4))


bx644_r4: Adapter = partial(scale_shift_clamp, 1.0114, -0.53, -25.6, 93.3)


def bx404_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9873), 0.18), -23.2, 88.1)


hx451_r3: Adapter = Calibrator(1.0, -0.31, -33.9, 92.0)


@calibrate(MODELS, "juniper/bx307-r2")

def bx307_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9926), 0.17), -47.4, 119.5)


def tx907_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0064), lambda r: shifted(r, -0.31), lambda r: bounded(r, -30.8, 95.2))


hx941_r2: Adapter = linear(1.0006, 0.05, -39.3, 83.7)


def ax980_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9996), -0.17), -32.8, 102.2)


ax928_r3: Adapter = Calibrator(1.0056, 0.3, -27.6, 118.9)


@calibrate(MODELS, "juniper/hx706-r4")

def hx706_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.994), -0.47), -35.9, 95.6)


def ax485_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.48), lambda r: bounded(r, -50.7, 109.1))


tx228_r4: Adapter = partial(scale_shift_clamp, 0.9913, 0.25, -51.4, 114.4)


def wx543_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9896), 0.5), -51.0, 83.4)


wx529_r1: Adapter = Calibrator(0.9921, -0.09, -36.9, 82.8)


@calibrate(MODELS, "juniper/wx690-r1")

def wx690_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9915), 0.42), -53.0, 103.6)


def hx465_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, -0.34), lambda r: bounded(r, -55.5, 86.6))


wx948_r1: Adapter = linear(0.9878, -0.29, -38.8, 97.4)


def bx761_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9887), -0.17), -24.5, 103.6)


bx254_r2: Adapter = Calibrator(0.9997, -0.29, -27.4, 112.4)


@calibrate(MODELS, "juniper/px636-r1")

def px636_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9874), 0.4), -44.9, 89.5)


def tx899_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, 0.14), lambda r: bounded(r, -35.6, 88.6))


ax772_r4: Adapter = partial(scale_shift_clamp, 1.0064, 0.25, -35.8, 105.9)


def tx989_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9897), -0.27), -40.9, 85.2)


px171_r3: Adapter = Calibrator(1.0119, 0.17, -32.5, 85.7)


@calibrate(MODELS, "juniper/bx252-r1")

def bx252_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9965), -0.45), -48.2, 111.0)


def ax71_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, -0.53), lambda r: bounded(r, -42.9, 118.0))


hx726_r1: Adapter = linear(1.007, 0.23, -54.4, 93.0)


def hx504_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9979), 0.24), -26.8, 101.4)


tx109_r1: Adapter = Calibrator(1.0003, 0.56, -26.3, 93.9)


@calibrate(MODELS, "juniper/ax298-r2")

def ax298_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0046), 0.35), -49.3, 101.5)


def ax184_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, -0.52), lambda r: bounded(r, -53.5, 109.1))


hx21_r4: Adapter = partial(scale_shift_clamp, 1.0067, 0.11, -21.9, 110.6)


def wx442_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9974), 0.56), -25.0, 110.4)


hx622_r3: Adapter = Calibrator(0.9935, 0.36, -30.7, 104.3)


@calibrate(MODELS, "juniper/bx30-r1")

def bx30_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.994), -0.28), -31.1, 103.4)


def px903_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, 0.56), lambda r: bounded(r, -37.8, 107.1))


wx533_r4: Adapter = linear(1.0037, -0.51, -57.3, 88.5)


def px521_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0019), 0.27), -27.1, 90.7)


ax489_r3: Adapter = Calibrator(0.9854, 0.31, -34.4, 98.4)


@calibrate(MODELS, "juniper/px156-r1")

def px156_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9955), -0.18), -54.5, 112.4)


def wx706_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, 0.12), lambda r: bounded(r, -28.8, 114.4))


ax630_r2: Adapter = partial(scale_shift_clamp, 0.9928, 0.51, -43.2, 87.5)


def ax360_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9885), -0.54), -53.4, 119.7)


hx839_r4: Adapter = Calibrator(1.0127, -0.08, -25.8, 106.2)


@calibrate(MODELS, "juniper/ax844-r2")

def ax844_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9912), 0.23), -38.8, 104.3)


def wx805_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, 0.36), lambda r: bounded(r, -59.7, 99.3))


tx287_r2: Adapter = linear(0.9918, -0.09, -41.8, 84.9)


def tx72_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0036), -0.41), -37.5, 113.2)


ax392_r3: Adapter = Calibrator(1.0051, 0.05, -59.1, 95.6)


@calibrate(MODELS, "juniper/px311-r4")

def px311_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0145), -0.38), -57.7, 92.0)


def wx323_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, 0.47), lambda r: bounded(r, -20.7, 107.2))


tx397_r3: Adapter = partial(scale_shift_clamp, 1.0095, -0.34, -56.5, 90.7)


def bx883_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0015), 0.04), -53.9, 103.3)


wx134_r3: Adapter = Calibrator(0.9984, -0.2, -31.5, 107.0)


@calibrate(MODELS, "juniper/wx96-r1")

def wx96_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0034), 0.5), -27.5, 111.5)


def hx186_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, -0.11), lambda r: bounded(r, -34.6, 87.1))


hx813_r1: Adapter = linear(0.9876, -0.45, -54.0, 83.0)


def ax873_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0006), -0.23), -22.4, 100.0)


tx983_r4: Adapter = Calibrator(0.9998, -0.17, -29.2, 118.9)


@calibrate(MODELS, "juniper/wx284-r2")

def wx284_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9995), -0.42), -44.4, 99.1)


def px436_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, 0.06), lambda r: bounded(r, -34.9, 97.7))


px980_r1: Adapter = partial(scale_shift_clamp, 0.9995, -0.12, -28.1, 99.6)


def wx994_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9943), -0.57), -49.9, 105.7)


wx755_r4: Adapter = Calibrator(0.9991, 0.25, -31.8, 95.0)


@calibrate(MODELS, "juniper/bx256-r4")

def bx256_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9989), 0.39), -28.8, 89.0)


def wx302_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9995), lambda r: shifted(r, -0.19), lambda r: bounded(r, -48.0, 89.1))


px28_r4: Adapter = linear(0.9961, -0.29, -42.5, 90.0)


def px582_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9973), 0.23), -23.8, 86.4)


hx150_r2: Adapter = Calibrator(0.9906, 0.3, -48.2, 92.9)


@calibrate(MODELS, "juniper/ax101-r3")

def ax101_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9855), 0.16), -35.8, 106.3)


def hx31_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, 0.57), lambda r: bounded(r, -54.1, 94.3))


bx636_r4: Adapter = partial(scale_shift_clamp, 1.0137, -0.56, -38.4, 81.2)


def bx798_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.001), -0.22), -20.2, 97.1)


wx1_r2: Adapter = Calibrator(1.0043, -0.51, -56.0, 100.2)


@calibrate(MODELS, "juniper/bx849-r4")

def bx849_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9934), -0.02), -49.9, 105.9)


def wx178_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, 0.5), lambda r: bounded(r, -50.9, 92.2))


tx657_r1: Adapter = linear(1.0068, 0.48, -44.1, 93.8)


def hx487_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0011), -0.55), -31.7, 104.3)


wx352_r3: Adapter = Calibrator(1.0051, 0.03, -52.1, 80.8)


@calibrate(MODELS, "juniper/bx77-r3")

def bx77_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0136), 0.48), -52.2, 118.0)


def ax351_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, -0.49), lambda r: bounded(r, -55.8, 104.9))


hx369_r3: Adapter = partial(scale_shift_clamp, 0.9935, -0.49, -34.0, 100.6)


def hx939_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0127), -0.05), -46.3, 89.1)


wx258_r1: Adapter = Calibrator(1.0031, -0.49, -41.9, 105.1)


@calibrate(MODELS, "juniper/px937-r1")

def px937_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.995), 0.12), -24.5, 103.2)


def bx285_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, 0.06), lambda r: bounded(r, -50.4, 101.6))


hx324_r3: Adapter = linear(1.0042, 0.44, -42.0, 80.6)


def wx468_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9966), 0.21), -46.7, 83.9)


wx233_r4: Adapter = Calibrator(0.9944, 0.51, -26.1, 103.6)


@calibrate(MODELS, "juniper/wx940-r2")

def wx940_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0142), 0.47), -41.6, 115.4)


def wx982_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, -0.48), lambda r: bounded(r, -47.9, 80.3))


tx303_r2: Adapter = partial(scale_shift_clamp, 0.9868, 0.15, -38.1, 94.2)


def hx183_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0122), 0.45), -48.0, 94.7)


bx913_r4: Adapter = Calibrator(1.0017, -0.59, -31.3, 89.1)


@calibrate(MODELS, "juniper/hx468-r2")

def hx468_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0028), 0.53), -32.1, 101.4)


def hx914_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.36), lambda r: bounded(r, -31.9, 118.5))


hx168_r1: Adapter = linear(1.0054, -0.19, -32.3, 114.9)


def px192_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9956), -0.53), -58.1, 84.6)


px395_r3: Adapter = Calibrator(0.9967, 0.04, -57.2, 109.1)


@calibrate(MODELS, "juniper/px976-r4")

def px976_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.995), 0.14), -50.4, 94.5)


def tx588_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, -0.51), lambda r: bounded(r, -50.6, 111.2))


px663_r2: Adapter = partial(scale_shift_clamp, 1.0146, -0.07, -34.5, 115.6)


def hx274_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0061), -0.15), -25.3, 103.8)


ax429_r4: Adapter = Calibrator(1.0098, -0.08, -47.6, 85.6)


@calibrate(MODELS, "juniper/ax770-r2")

def ax770_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9885), -0.06), -43.7, 92.0)


def ax379_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, 0.16), lambda r: bounded(r, -57.0, 81.1))


tx382_r1: Adapter = linear(0.9912, -0.49, -52.3, 97.3)


def bx344_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9899), 0.09), -21.3, 84.1)


wx709_r1: Adapter = Calibrator(0.9964, 0.32, -25.4, 91.6)


@calibrate(MODELS, "juniper/ax640-r3")

def ax640_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9989), 0.3), -23.8, 114.1)


def hx42_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0021), lambda r: shifted(r, 0.46), lambda r: bounded(r, -55.1, 81.3))


bx227_r2: Adapter = partial(scale_shift_clamp, 0.9872, 0.59, -21.5, 112.2)


def tx132_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9964), 0.4), -33.1, 115.5)


hx264_r3: Adapter = Calibrator(0.9858, -0.6, -27.2, 118.1)


@calibrate(MODELS, "juniper/hx935-r1")

def hx935_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9887), 0.03), -37.0, 100.4)


def hx626_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, 0.31), lambda r: bounded(r, -23.2, 109.7))


ax28_r1: Adapter = linear(0.9966, -0.13, -45.4, 83.4)


def bx578_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9874), 0.36), -57.2, 104.2)


ax939_r3: Adapter = Calibrator(1.0119, -0.44, -55.0, 92.3)


@calibrate(MODELS, "juniper/ax450-r3")

def ax450_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0113), -0.53), -21.9, 93.2)


def tx48_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, -0.52), lambda r: bounded(r, -59.8, 88.4))


px823_r2: Adapter = partial(scale_shift_clamp, 0.9962, -0.53, -46.6, 86.8)


def bx650_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0044), 0.08), -57.3, 91.5)


hx341_r3: Adapter = Calibrator(0.9931, 0.1, -31.0, 93.1)


@calibrate(MODELS, "juniper/tx744-r2")

def tx744_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9861), 0.08), -25.7, 118.5)


def hx51_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, 0.33), lambda r: bounded(r, -57.6, 106.0))


tx59_r1: Adapter = linear(1.0097, 0.48, -31.8, 87.7)


def bx636_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.003), 0.01), -37.3, 117.0)


wx422_r4: Adapter = Calibrator(1.0128, 0.2, -52.0, 116.9)


@calibrate(MODELS, "juniper/wx902-r3")

def wx902_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.012), -0.42), -22.6, 99.2)


def tx967_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, 0.15), lambda r: bounded(r, -20.2, 99.0))


tx953_r4: Adapter = partial(scale_shift_clamp, 0.9878, 0.58, -34.0, 115.4)


def ax435_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0097), 0.59), -52.7, 100.9)


ax953_r2: Adapter = Calibrator(1.011, -0.08, -33.9, 111.9)


@calibrate(MODELS, "juniper/wx689-r1")

def wx689_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9967), -0.18), -22.6, 94.2)


def hx625_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, 0.55), lambda r: bounded(r, -20.7, 107.4))


bx410_r2: Adapter = linear(1.008, -0.43, -31.7, 83.0)


def tx496_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0101), -0.38), -54.1, 113.3)


px515_r1: Adapter = Calibrator(1.0134, -0.36, -59.7, 113.3)


@calibrate(MODELS, "juniper/ax927-r1")

def ax927_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9976), 0.23), -36.2, 98.8)


def bx242_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, 0.4), lambda r: bounded(r, -41.1, 101.9))


wx170_r3: Adapter = partial(scale_shift_clamp, 1.0023, -0.12, -52.0, 97.1)


def tx473_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.008), -0.47), -34.2, 100.5)


wx497_r1: Adapter = Calibrator(1.0068, -0.22, -53.8, 89.1)


@calibrate(MODELS, "juniper/hx454-r2")

def hx454_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9914), -0.34), -31.2, 86.1)


def hx990_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, 0.58), lambda r: bounded(r, -41.0, 113.1))


px937_r2: Adapter = linear(0.9936, -0.39, -49.3, 91.8)


def hx469_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9965), 0.33), -26.4, 93.8)


hx111_r3: Adapter = Calibrator(0.9861, 0.26, -20.2, 101.7)


@calibrate(MODELS, "juniper/wx11-r4")

def wx11_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0028), 0.41), -40.9, 90.3)


def px489_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0113), lambda r: shifted(r, 0.15), lambda r: bounded(r, -49.7, 85.5))


hx247_r2: Adapter = partial(scale_shift_clamp, 0.9984, -0.48, -51.8, 82.2)


def wx115_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9901), -0.0), -55.9, 97.1)


px312_r3: Adapter = Calibrator(0.9893, -0.39, -20.6, 109.0)


@calibrate(MODELS, "juniper/wx462-r3")

def wx462_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9982), 0.6), -54.2, 100.3)


def wx736_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, -0.48), lambda r: bounded(r, -46.4, 93.4))


wx408_r4: Adapter = linear(0.9914, -0.28, -40.4, 89.6)


def hx535_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0006), -0.43), -20.5, 95.3)


bx305_r3: Adapter = Calibrator(0.9894, -0.09, -54.0, 102.7)


@calibrate(MODELS, "juniper/tx745-r2")

def tx745_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9854), 0.33), -41.1, 115.1)


def px525_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.1), lambda r: bounded(r, -31.0, 106.0))


ax3_r4: Adapter = partial(scale_shift_clamp, 0.9904, -0.25, -40.6, 83.2)


def tx366_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9936), -0.53), -36.8, 98.2)


hx862_r2: Adapter = Calibrator(1.0053, -0.52, -33.3, 87.7)


@calibrate(MODELS, "juniper/px512-r3")

def px512_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9982), -0.55), -38.6, 119.9)


def ax791_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, 0.48), lambda r: bounded(r, -52.2, 98.9))


ax636_r4: Adapter = linear(0.9926, -0.21, -24.7, 105.1)


def wx235_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0088), -0.41), -44.5, 94.9)


tx144_r3: Adapter = Calibrator(1.0031, 0.13, -25.4, 85.5)


@calibrate(MODELS, "juniper/ax928-r4")

def ax928_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0079), 0.32), -28.3, 83.7)


def hx246_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, -0.57), lambda r: bounded(r, -25.2, 99.7))


hx672_r3: Adapter = partial(scale_shift_clamp, 0.9939, -0.46, -41.2, 108.5)


def hx577_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9924), -0.52), -28.9, 108.7)


ax654_r1: Adapter = Calibrator(1.0131, 0.54, -40.8, 95.2)


@calibrate(MODELS, "juniper/bx964-r4")

def bx964_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0067), -0.24), -30.4, 108.1)


def px216_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, -0.49), lambda r: bounded(r, -41.6, 106.9))


ax323_r3: Adapter = linear(1.0075, 0.08, -32.7, 100.0)


def tx781_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9868), 0.28), -20.5, 105.3)


px989_r2: Adapter = Calibrator(1.0006, 0.39, -43.3, 115.6)


@calibrate(MODELS, "juniper/bx769-r3")

def bx769_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9929), -0.46), -40.1, 118.5)


def wx482_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, -0.08), lambda r: bounded(r, -32.1, 108.7))


wx423_r3: Adapter = partial(scale_shift_clamp, 0.9947, -0.33, -29.2, 113.4)


def px306_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0047), 0.21), -45.7, 108.3)


tx168_r1: Adapter = Calibrator(1.012, -0.39, -35.5, 108.3)


@calibrate(MODELS, "juniper/hx337-r3")

def hx337_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0043), 0.23), -52.0, 113.6)


def hx664_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.2), lambda r: bounded(r, -58.3, 97.5))


bx435_r2: Adapter = linear(0.9886, 0.23, -51.1, 95.6)


def bx179_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0028), -0.18), -31.7, 111.4)


tx561_r1: Adapter = Calibrator(1.0049, -0.08, -48.9, 82.3)


@calibrate(MODELS, "juniper/px87-r1")

def px87_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0135), 0.01), -25.5, 114.5)


def wx47_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, -0.19), lambda r: bounded(r, -48.4, 87.8))


tx850_r4: Adapter = partial(scale_shift_clamp, 0.9891, -0.01, -22.9, 89.3)


def ax608_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9982), -0.21), -58.2, 105.6)


ax7_r2: Adapter = Calibrator(0.9942, -0.25, -57.8, 109.6)


@calibrate(MODELS, "juniper/hx228-r3")

def hx228_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.001), 0.48), -30.1, 116.0)


def tx900_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, -0.1), lambda r: bounded(r, -40.0, 117.9))


tx223_r2: Adapter = linear(1.0041, -0.22, -57.8, 84.1)


def bx414_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9991), 0.22), -55.1, 110.9)


px339_r3: Adapter = Calibrator(0.9921, -0.53, -30.6, 111.3)


@calibrate(MODELS, "juniper/wx739-r1")

def wx739_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9994), -0.41), -56.9, 98.4)


def tx430_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, -0.27), lambda r: bounded(r, -32.5, 83.0))


tx369_r1: Adapter = partial(scale_shift_clamp, 1.0139, 0.25, -26.6, 96.9)


def bx601_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.01), -0.51), -46.5, 96.4)


wx643_r2: Adapter = Calibrator(1.0037, 0.29, -22.1, 92.0)


@calibrate(MODELS, "juniper/bx637-r2")

def bx637_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0036), 0.12), -60.0, 103.6)


def tx545_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, -0.33), lambda r: bounded(r, -57.4, 85.9))


bx331_r1: Adapter = linear(1.0038, -0.54, -29.7, 86.4)


def hx635_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9892), -0.32), -40.5, 98.1)


ax219_r1: Adapter = Calibrator(1.0062, -0.01, -24.8, 82.8)


@calibrate(MODELS, "juniper/px198-r2")

def px198_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0041), -0.42), -33.6, 113.1)


def ax488_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, -0.11), lambda r: bounded(r, -48.5, 87.8))


px953_r3: Adapter = partial(scale_shift_clamp, 0.9986, 0.6, -45.6, 94.4)


def tx441_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.003), -0.6), -41.6, 84.7)


px308_r2: Adapter = Calibrator(1.0133, -0.56, -53.6, 90.1)


@calibrate(MODELS, "juniper/ax710-r4")

def ax710_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9992), 0.46), -48.6, 105.3)


def wx112_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, 0.01), lambda r: bounded(r, -39.5, 117.3))


wx68_r3: Adapter = linear(0.9997, 0.02, -28.7, 114.9)


def ax230_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0039), 0.01), -46.7, 106.0)


px313_r2: Adapter = Calibrator(0.9902, -0.03, -45.1, 92.9)


@calibrate(MODELS, "juniper/px976-r2")

def px976_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.985), 0.31), -48.9, 113.2)


def tx65_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, -0.19), lambda r: bounded(r, -53.9, 85.9))


hx781_r4: Adapter = partial(scale_shift_clamp, 1.008, 0.41, -36.9, 96.8)


def px12_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9953), 0.24), -32.0, 100.7)


wx478_r1: Adapter = Calibrator(0.9973, 0.32, -52.0, 93.0)


@calibrate(MODELS, "juniper/ax436-r3")

def ax436_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0046), 0.4), -43.4, 102.2)


def wx817_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, 0.26), lambda r: bounded(r, -28.0, 90.5))


wx709_r4: Adapter = linear(0.9949, 0.5, -54.5, 80.7)


def hx627_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9926), 0.41), -24.5, 107.3)


hx118_r1: Adapter = Calibrator(1.0028, -0.15, -57.4, 86.2)


@calibrate(MODELS, "juniper/ax297-r2")

def ax297_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9855), -0.43), -50.5, 85.3)


def ax84_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, 0.1), lambda r: bounded(r, -51.2, 96.5))


tx829_r1: Adapter = partial(scale_shift_clamp, 0.9912, -0.1, -51.0, 82.5)


def ax135_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0028), 0.39), -59.8, 112.5)


px78_r1: Adapter = Calibrator(1.0088, 0.29, -35.6, 91.1)


@calibrate(MODELS, "juniper/ax959-r3")

def ax959_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.999), 0.36), -40.5, 100.3)


MODELS.update({
    "juniper/px243-r2": px243_r2,
    "juniper/bx155-r1": bx155_r1,
    "juniper/ax706-r1": ax706_r1,
    "juniper/tx867-r1": tx867_r1,
    "juniper/tx556-r2": tx556_r2,
    "juniper/px375-r3": px375_r3,
    "juniper/px805-r1": px805_r1,
    "juniper/bx707-r3": bx707_r3,
    "juniper/wx894-r4": wx894_r4,
    "juniper/hx294-r1": hx294_r1,
    "juniper/hx433-r3": hx433_r3,
    "juniper/px871-r4": px871_r4,
    "juniper/px697-r3": px697_r3,
    "juniper/wx619-r3": wx619_r3,
    "juniper/bx154-r4": bx154_r4,
    "juniper/ax555-r1": ax555_r1,
    "juniper/bx195-r2": bx195_r2,
    "juniper/bx499-r3": bx499_r3,
    "juniper/ax442-r3": ax442_r3,
    "juniper/hx662-r1": hx662_r1,
    "juniper/bx654-r2": bx654_r2,
    "juniper/wx497-r2": wx497_r2,
    "juniper/wx340-r1": wx340_r1,
    "juniper/ax64-r4": ax64_r4,
    "juniper/px924-r4": px924_r4,
    "juniper/wx346-r3": wx346_r3,
    "juniper/hx814-r4": hx814_r4,
    "juniper/hx964-r2": hx964_r2,
    "juniper/wx129-r4": wx129_r4,
    "juniper/ax604-r1": ax604_r1,
    "juniper/tx95-r2": tx95_r2,
    "juniper/hx662-r2": hx662_r2,
    "juniper/bx920-r3": bx920_r3,
    "juniper/px149-r3": px149_r3,
    "juniper/tx166-r1": tx166_r1,
    "juniper/ax973-r3": ax973_r3,
    "juniper/px651-r1": px651_r1,
    "juniper/wx763-r4": wx763_r4,
    "juniper/hx597-r1": hx597_r1,
    "juniper/wx890-r1": wx890_r1,
    "juniper/px26-r3": px26_r3,
    "juniper/px706-r3": px706_r3,
    "juniper/bx938-r2": bx938_r2,
    "juniper/hx268-r1": hx268_r1,
    "juniper/px288-r1": px288_r1,
    "juniper/tx716-r4": tx716_r4,
    "juniper/hx518-r1": hx518_r1,
    "juniper/px160-r4": px160_r4,
    "juniper/wx406-r4": wx406_r4,
    "juniper/tx491-r1": tx491_r1,
    "juniper/wx811-r3": wx811_r3,
    "juniper/px419-r4": px419_r4,
    "juniper/px639-r2": px639_r2,
    "juniper/ax999-r3": ax999_r3,
    "juniper/wx544-r1": wx544_r1,
    "juniper/tx858-r4": tx858_r4,
    "juniper/wx405-r1": wx405_r1,
    "juniper/tx434-r3": tx434_r3,
    "juniper/ax373-r1": ax373_r1,
    "juniper/wx923-r2": wx923_r2,
    "juniper/bx363-r1": bx363_r1,
    "juniper/bx927-r4": bx927_r4,
    "juniper/ax527-r4": ax527_r4,
    "juniper/wx553-r1": wx553_r1,
    "juniper/ax253-r2": ax253_r2,
    "juniper/px548-r2": px548_r2,
    "juniper/bx959-r4": bx959_r4,
    "juniper/bx356-r4": bx356_r4,
    "juniper/ax47-r4": ax47_r4,
    "juniper/ax817-r3": ax817_r3,
    "juniper/ax771-r1": ax771_r1,
    "juniper/ax358-r3": ax358_r3,
    "juniper/tx609-r4": tx609_r4,
    "juniper/wx58-r2": wx58_r2,
    "juniper/bx485-r2": bx485_r2,
    "juniper/tx651-r1": tx651_r1,
    "juniper/ax615-r4": ax615_r4,
    "juniper/bx722-r2": bx722_r2,
    "juniper/px61-r2": px61_r2,
    "juniper/ax156-r4": ax156_r4,
    "juniper/tx591-r4": tx591_r4,
    "juniper/hx538-r2": hx538_r2,
    "juniper/wx561-r4": wx561_r4,
    "juniper/tx779-r3": tx779_r3,
    "juniper/wx831-r2": wx831_r2,
    "juniper/hx338-r4": hx338_r4,
    "juniper/tx176-r4": tx176_r4,
    "juniper/wx99-r3": wx99_r3,
    "juniper/tx115-r1": tx115_r1,
    "juniper/bx830-r3": bx830_r3,
    "juniper/hx866-r3": hx866_r3,
    "juniper/bx372-r2": bx372_r2,
    "juniper/wx642-r4": wx642_r4,
    "juniper/tx768-r4": tx768_r4,
    "juniper/wx905-r2": wx905_r2,
    "juniper/tx92-r4": tx92_r4,
    "juniper/bx669-r1": bx669_r1,
    "juniper/ax475-r4": ax475_r4,
    "juniper/wx868-r3": wx868_r3,
    "juniper/bx638-r3": bx638_r3,
    "juniper/bx509-r3": bx509_r3,
    "juniper/ax154-r2": ax154_r2,
    "juniper/wx138-r3": wx138_r3,
    "juniper/ax997-r4": ax997_r4,
    "juniper/px103-r3": px103_r3,
    "juniper/bx384-r2": bx384_r2,
    "juniper/tx34-r2": tx34_r2,
    "juniper/px992-r3": px992_r3,
    "juniper/px348-r4": px348_r4,
    "juniper/px285-r3": px285_r3,
    "juniper/ax279-r2": ax279_r2,
    "juniper/wx310-r1": wx310_r1,
    "juniper/hx589-r2": hx589_r2,
    "juniper/tx710-r4": tx710_r4,
    "juniper/tx335-r2": tx335_r2,
    "juniper/wx768-r2": wx768_r2,
    "juniper/bx552-r1": bx552_r1,
    "juniper/tx264-r3": tx264_r3,
    "juniper/hx412-r1": hx412_r1,
    "juniper/wx776-r2": wx776_r2,
    "juniper/wx419-r3": wx419_r3,
    "juniper/bx592-r4": bx592_r4,
    "juniper/bx538-r4": bx538_r4,
    "juniper/bx640-r3": bx640_r3,
    "juniper/bx389-r2": bx389_r2,
    "juniper/tx767-r1": tx767_r1,
    "juniper/ax912-r4": ax912_r4,
    "juniper/hx929-r4": hx929_r4,
    "juniper/bx210-r1": bx210_r1,
    "juniper/ax859-r2": ax859_r2,
    "juniper/ax198-r2": ax198_r2,
    "juniper/tx21-r2": tx21_r2,
    "juniper/px755-r2": px755_r2,
    "juniper/ax85-r2": ax85_r2,
    "juniper/ax754-r1": ax754_r1,
    "juniper/tx124-r1": tx124_r1,
    "juniper/bx12-r3": bx12_r3,
    "juniper/tx435-r2": tx435_r2,
    "juniper/bx302-r1": bx302_r1,
    "juniper/px732-r4": px732_r4,
    "juniper/ax729-r3": ax729_r3,
    "juniper/tx448-r1": tx448_r1,
    "juniper/px920-r1": px920_r1,
    "juniper/px544-r1": px544_r1,
    "juniper/ax385-r1": ax385_r1,
    "juniper/bx15-r3": bx15_r3,
    "juniper/ax518-r3": ax518_r3,
    "juniper/px917-r1": px917_r1,
    "juniper/hx550-r3": hx550_r3,
    "juniper/ax42-r2": ax42_r2,
    "juniper/px245-r2": px245_r2,
    "juniper/bx827-r4": bx827_r4,
    "juniper/wx823-r4": wx823_r4,
    "juniper/tx970-r3": tx970_r3,
    "juniper/wx33-r4": wx33_r4,
    "juniper/wx711-r2": wx711_r2,
    "juniper/hx919-r4": hx919_r4,
    "juniper/ax832-r3": ax832_r3,
    "juniper/bx175-r3": bx175_r3,
    "juniper/ax474-r1": ax474_r1,
    "juniper/ax118-r4": ax118_r4,
    "juniper/hx543-r2": hx543_r2,
    "juniper/bx164-r2": bx164_r2,
    "juniper/px952-r1": px952_r1,
    "juniper/wx515-r1": wx515_r1,
    "juniper/wx985-r1": wx985_r1,
    "juniper/wx583-r2": wx583_r2,
    "juniper/ax719-r2": ax719_r2,
    "juniper/tx81-r4": tx81_r4,
    "juniper/wx952-r2": wx952_r2,
    "juniper/hx72-r2": hx72_r2,
    "juniper/ax952-r1": ax952_r1,
    "juniper/hx139-r2": hx139_r2,
    "juniper/bx427-r4": bx427_r4,
    "juniper/px725-r3": px725_r3,
    "juniper/px236-r4": px236_r4,
    "juniper/ax333-r2": ax333_r2,
    "juniper/wx720-r3": wx720_r3,
    "juniper/wx160-r4": wx160_r4,
    "juniper/wx277-r3": wx277_r3,
    "juniper/tx774-r1": tx774_r1,
    "juniper/wx149-r2": wx149_r2,
    "juniper/wx335-r2": wx335_r2,
    "juniper/hx622-r2": hx622_r2,
    "juniper/tx688-r3": tx688_r3,
    "juniper/bx365-r2": bx365_r2,
    "juniper/tx829-r2": tx829_r2,
    "juniper/wx822-r2": wx822_r2,
    "juniper/px180-r1": px180_r1,
    "juniper/bx561-r1": bx561_r1,
    "juniper/ax498-r3": ax498_r3,
    "juniper/px410-r2": px410_r2,
    "juniper/px614-r4": px614_r4,
    "juniper/hx275-r2": hx275_r2,
    "juniper/px270-r4": px270_r4,
    "juniper/wx401-r2": wx401_r2,
    "juniper/ax231-r2": ax231_r2,
    "juniper/px565-r2": px565_r2,
    "juniper/px156-r3": px156_r3,
    "juniper/ax15-r1": ax15_r1,
    "juniper/px571-r1": px571_r1,
    "juniper/ax856-r4": ax856_r4,
    "juniper/bx94-r4": bx94_r4,
    "juniper/bx739-r2": bx739_r2,
    "juniper/tx418-r1": tx418_r1,
    "juniper/ax160-r4": ax160_r4,
    "juniper/px913-r1": px913_r1,
    "juniper/wx569-r3": wx569_r3,
    "juniper/bx970-r3": bx970_r3,
    "juniper/ax950-r2": ax950_r2,
    "juniper/bx590-r1": bx590_r1,
    "juniper/bx887-r3": bx887_r3,
    "juniper/wx261-r1": wx261_r1,
    "juniper/wx144-r4": wx144_r4,
    "juniper/hx121-r4": hx121_r4,
    "juniper/bx173-r3": bx173_r3,
    "juniper/ax865-r3": ax865_r3,
    "juniper/wx53-r1": wx53_r1,
    "juniper/tx742-r3": tx742_r3,
    "juniper/bx21-r1": bx21_r1,
    "juniper/wx736-r2": wx736_r2,
    "juniper/px823-r4": px823_r4,
    "juniper/bx341-r2": bx341_r2,
    "juniper/hx649-r1": hx649_r1,
    "juniper/tx76-r4": tx76_r4,
    "juniper/hx50-r4": hx50_r4,
    "juniper/ax270-r1": ax270_r1,
    "juniper/hx280-r1": hx280_r1,
    "juniper/ax538-r1": ax538_r1,
    "juniper/ax420-r1": ax420_r1,
    "juniper/px6-r2": px6_r2,
    "juniper/ax387-r3": ax387_r3,
    "juniper/bx130-r1": bx130_r1,
    "juniper/bx575-r1": bx575_r1,
    "juniper/ax460-r4": ax460_r4,
    "juniper/px730-r3": px730_r3,
    "juniper/bx553-r3": bx553_r3,
    "juniper/ax64-r1": ax64_r1,
    "juniper/bx405-r4": bx405_r4,
    "juniper/px806-r4": px806_r4,
    "juniper/px142-r2": px142_r2,
    "juniper/hx425-r3": hx425_r3,
    "juniper/ax774-r3": ax774_r3,
    "juniper/hx442-r3": hx442_r3,
    "juniper/bx767-r4": bx767_r4,
    "juniper/bx694-r1": bx694_r1,
    "juniper/wx658-r1": wx658_r1,
    "juniper/px378-r4": px378_r4,
    "juniper/tx414-r1": tx414_r1,
    "juniper/bx727-r3": bx727_r3,
    "juniper/px127-r1": px127_r1,
    "juniper/px334-r1": px334_r1,
    "juniper/tx366-r3": tx366_r3,
    "juniper/tx52-r4": tx52_r4,
    "juniper/tx511-r4": tx511_r4,
    "juniper/tx196-r1": tx196_r1,
    "juniper/tx237-r2": tx237_r2,
    "juniper/tx481-r1": tx481_r1,
    "juniper/hx510-r3": hx510_r3,
    "juniper/hx800-r1": hx800_r1,
    "juniper/bx846-r4": bx846_r4,
    "juniper/ax427-r3": ax427_r3,
    "juniper/wx327-r1": wx327_r1,
    "juniper/ax430-r4": ax430_r4,
    "juniper/hx637-r4": hx637_r4,
    "juniper/ax128-r2": ax128_r2,
    "juniper/hx567-r2": hx567_r2,
    "juniper/wx356-r3": wx356_r3,
    "juniper/tx425-r4": tx425_r4,
    "juniper/px712-r2": px712_r2,
    "juniper/bx483-r3": bx483_r3,
    "juniper/hx834-r1": hx834_r1,
    "juniper/px227-r2": px227_r2,
    "juniper/wx727-r1": wx727_r1,
    "juniper/wx734-r3": wx734_r3,
    "juniper/hx710-r3": hx710_r3,
    "juniper/px740-r2": px740_r2,
    "juniper/tx523-r2": tx523_r2,
    "juniper/px63-r2": px63_r2,
    "juniper/wx408-r3": wx408_r3,
    "juniper/px312-r2": px312_r2,
    "juniper/tx485-r3": tx485_r3,
    "juniper/bx745-r4": bx745_r4,
    "juniper/tx226-r1": tx226_r1,
    "juniper/px172-r4": px172_r4,
    "juniper/bx323-r1": bx323_r1,
    "juniper/hx379-r3": hx379_r3,
    "juniper/tx308-r3": tx308_r3,
    "juniper/bx327-r3": bx327_r3,
    "juniper/bx67-r2": bx67_r2,
    "juniper/px694-r2": px694_r2,
    "juniper/wx94-r3": wx94_r3,
    "juniper/tx37-r4": tx37_r4,
    "juniper/hx571-r2": hx571_r2,
    "juniper/px219-r3": px219_r3,
    "juniper/ax588-r1": ax588_r1,
    "juniper/ax546-r3": ax546_r3,
    "juniper/ax860-r4": ax860_r4,
    "juniper/ax366-r2": ax366_r2,
    "juniper/hx942-r3": hx942_r3,
    "juniper/px335-r3": px335_r3,
    "juniper/wx294-r1": wx294_r1,
    "juniper/bx933-r3": bx933_r3,
    "juniper/hx269-r3": hx269_r3,
    "juniper/wx988-r4": wx988_r4,
    "juniper/bx925-r1": bx925_r1,
    "juniper/hx460-r2": hx460_r2,
    "juniper/tx102-r4": tx102_r4,
    "juniper/hx56-r2": hx56_r2,
    "juniper/ax25-r4": ax25_r4,
    "juniper/tx531-r3": tx531_r3,
    "juniper/px766-r1": px766_r1,
    "juniper/wx960-r2": wx960_r2,
    "juniper/px786-r2": px786_r2,
    "juniper/tx239-r2": tx239_r2,
    "juniper/px350-r3": px350_r3,
    "juniper/tx316-r2": tx316_r2,
    "juniper/wx113-r3": wx113_r3,
    "juniper/wx141-r2": wx141_r2,
    "juniper/bx324-r3": bx324_r3,
    "juniper/ax164-r2": ax164_r2,
    "juniper/wx511-r4": wx511_r4,
    "juniper/hx299-r4": hx299_r4,
    "juniper/bx412-r3": bx412_r3,
    "juniper/tx763-r2": tx763_r2,
    "juniper/bx644-r4": bx644_r4,
    "juniper/bx404-r4": bx404_r4,
    "juniper/hx451-r3": hx451_r3,
    "juniper/tx907-r2": tx907_r2,
    "juniper/hx941-r2": hx941_r2,
    "juniper/ax980-r1": ax980_r1,
    "juniper/ax928-r3": ax928_r3,
    "juniper/ax485-r1": ax485_r1,
    "juniper/tx228-r4": tx228_r4,
    "juniper/wx543-r4": wx543_r4,
    "juniper/wx529-r1": wx529_r1,
    "juniper/hx465-r1": hx465_r1,
    "juniper/wx948-r1": wx948_r1,
    "juniper/bx761-r3": bx761_r3,
    "juniper/bx254-r2": bx254_r2,
    "juniper/tx899-r3": tx899_r3,
    "juniper/ax772-r4": ax772_r4,
    "juniper/tx989-r2": tx989_r2,
    "juniper/px171-r3": px171_r3,
    "juniper/ax71-r2": ax71_r2,
    "juniper/hx726-r1": hx726_r1,
    "juniper/hx504-r3": hx504_r3,
    "juniper/tx109-r1": tx109_r1,
    "juniper/ax184-r4": ax184_r4,
    "juniper/hx21-r4": hx21_r4,
    "juniper/wx442-r1": wx442_r1,
    "juniper/hx622-r3": hx622_r3,
    "juniper/px903-r1": px903_r1,
    "juniper/wx533-r4": wx533_r4,
    "juniper/px521-r1": px521_r1,
    "juniper/ax489-r3": ax489_r3,
    "juniper/wx706-r3": wx706_r3,
    "juniper/ax630-r2": ax630_r2,
    "juniper/ax360-r2": ax360_r2,
    "juniper/hx839-r4": hx839_r4,
    "juniper/wx805-r2": wx805_r2,
    "juniper/tx287-r2": tx287_r2,
    "juniper/tx72-r1": tx72_r1,
    "juniper/ax392-r3": ax392_r3,
    "juniper/wx323-r3": wx323_r3,
    "juniper/tx397-r3": tx397_r3,
    "juniper/bx883-r4": bx883_r4,
    "juniper/wx134-r3": wx134_r3,
    "juniper/hx186-r2": hx186_r2,
    "juniper/hx813-r1": hx813_r1,
    "juniper/ax873-r3": ax873_r3,
    "juniper/tx983-r4": tx983_r4,
    "juniper/px436-r2": px436_r2,
    "juniper/px980-r1": px980_r1,
    "juniper/wx994-r2": wx994_r2,
    "juniper/wx755-r4": wx755_r4,
    "juniper/wx302-r1": wx302_r1,
    "juniper/px28-r4": px28_r4,
    "juniper/px582-r4": px582_r4,
    "juniper/hx150-r2": hx150_r2,
    "juniper/hx31-r2": hx31_r2,
    "juniper/bx636-r4": bx636_r4,
    "juniper/bx798-r2": bx798_r2,
    "juniper/wx1-r2": wx1_r2,
    "juniper/wx178-r1": wx178_r1,
    "juniper/tx657-r1": tx657_r1,
    "juniper/hx487-r4": hx487_r4,
    "juniper/wx352-r3": wx352_r3,
    "juniper/ax351-r2": ax351_r2,
    "juniper/hx369-r3": hx369_r3,
    "juniper/hx939-r1": hx939_r1,
    "juniper/wx258-r1": wx258_r1,
    "juniper/bx285-r1": bx285_r1,
    "juniper/hx324-r3": hx324_r3,
    "juniper/wx468-r3": wx468_r3,
    "juniper/wx233-r4": wx233_r4,
    "juniper/wx982-r4": wx982_r4,
    "juniper/tx303-r2": tx303_r2,
    "juniper/hx183-r1": hx183_r1,
    "juniper/bx913-r4": bx913_r4,
    "juniper/hx914-r1": hx914_r1,
    "juniper/hx168-r1": hx168_r1,
    "juniper/px192-r1": px192_r1,
    "juniper/px395-r3": px395_r3,
    "juniper/tx588-r3": tx588_r3,
    "juniper/px663-r2": px663_r2,
    "juniper/hx274-r2": hx274_r2,
    "juniper/ax429-r4": ax429_r4,
    "juniper/ax379-r2": ax379_r2,
    "juniper/tx382-r1": tx382_r1,
    "juniper/bx344-r3": bx344_r3,
    "juniper/wx709-r1": wx709_r1,
    "juniper/hx42-r1": hx42_r1,
    "juniper/bx227-r2": bx227_r2,
    "juniper/tx132-r3": tx132_r3,
    "juniper/hx264-r3": hx264_r3,
    "juniper/hx626-r2": hx626_r2,
    "juniper/ax28-r1": ax28_r1,
    "juniper/bx578-r4": bx578_r4,
    "juniper/ax939-r3": ax939_r3,
    "juniper/tx48-r3": tx48_r3,
    "juniper/px823-r2": px823_r2,
    "juniper/bx650-r1": bx650_r1,
    "juniper/hx341-r3": hx341_r3,
    "juniper/hx51-r4": hx51_r4,
    "juniper/tx59-r1": tx59_r1,
    "juniper/bx636-r2": bx636_r2,
    "juniper/wx422-r4": wx422_r4,
    "juniper/tx967-r2": tx967_r2,
    "juniper/tx953-r4": tx953_r4,
    "juniper/ax435-r4": ax435_r4,
    "juniper/ax953-r2": ax953_r2,
    "juniper/hx625-r3": hx625_r3,
    "juniper/bx410-r2": bx410_r2,
    "juniper/tx496-r1": tx496_r1,
    "juniper/px515-r1": px515_r1,
    "juniper/bx242-r4": bx242_r4,
    "juniper/wx170-r3": wx170_r3,
    "juniper/tx473-r3": tx473_r3,
    "juniper/wx497-r1": wx497_r1,
    "juniper/hx990-r1": hx990_r1,
    "juniper/px937-r2": px937_r2,
    "juniper/hx469-r4": hx469_r4,
    "juniper/hx111-r3": hx111_r3,
    "juniper/px489-r3": px489_r3,
    "juniper/hx247-r2": hx247_r2,
    "juniper/wx115-r4": wx115_r4,
    "juniper/px312-r3": px312_r3,
    "juniper/wx736-r4": wx736_r4,
    "juniper/wx408-r4": wx408_r4,
    "juniper/hx535-r2": hx535_r2,
    "juniper/bx305-r3": bx305_r3,
    "juniper/px525-r2": px525_r2,
    "juniper/ax3-r4": ax3_r4,
    "juniper/tx366-r4": tx366_r4,
    "juniper/hx862-r2": hx862_r2,
    "juniper/ax791-r4": ax791_r4,
    "juniper/ax636-r4": ax636_r4,
    "juniper/wx235-r3": wx235_r3,
    "juniper/tx144-r3": tx144_r3,
    "juniper/hx246-r1": hx246_r1,
    "juniper/hx672-r3": hx672_r3,
    "juniper/hx577-r1": hx577_r1,
    "juniper/ax654-r1": ax654_r1,
    "juniper/px216-r1": px216_r1,
    "juniper/ax323-r3": ax323_r3,
    "juniper/tx781-r4": tx781_r4,
    "juniper/px989-r2": px989_r2,
    "juniper/wx482-r2": wx482_r2,
    "juniper/wx423-r3": wx423_r3,
    "juniper/px306-r3": px306_r3,
    "juniper/tx168-r1": tx168_r1,
    "juniper/hx664-r2": hx664_r2,
    "juniper/bx435-r2": bx435_r2,
    "juniper/bx179-r3": bx179_r3,
    "juniper/tx561-r1": tx561_r1,
    "juniper/wx47-r1": wx47_r1,
    "juniper/tx850-r4": tx850_r4,
    "juniper/ax608-r2": ax608_r2,
    "juniper/ax7-r2": ax7_r2,
    "juniper/tx900-r1": tx900_r1,
    "juniper/tx223-r2": tx223_r2,
    "juniper/bx414-r2": bx414_r2,
    "juniper/px339-r3": px339_r3,
    "juniper/tx430-r4": tx430_r4,
    "juniper/tx369-r1": tx369_r1,
    "juniper/bx601-r3": bx601_r3,
    "juniper/wx643-r2": wx643_r2,
    "juniper/tx545-r2": tx545_r2,
    "juniper/bx331-r1": bx331_r1,
    "juniper/hx635-r2": hx635_r2,
    "juniper/ax219-r1": ax219_r1,
    "juniper/ax488-r1": ax488_r1,
    "juniper/px953-r3": px953_r3,
    "juniper/tx441-r1": tx441_r1,
    "juniper/px308-r2": px308_r2,
    "juniper/wx112-r3": wx112_r3,
    "juniper/wx68-r3": wx68_r3,
    "juniper/ax230-r3": ax230_r3,
    "juniper/px313-r2": px313_r2,
    "juniper/tx65-r3": tx65_r3,
    "juniper/hx781-r4": hx781_r4,
    "juniper/px12-r4": px12_r4,
    "juniper/wx478-r1": wx478_r1,
    "juniper/wx817-r4": wx817_r4,
    "juniper/wx709-r4": wx709_r4,
    "juniper/hx627-r1": hx627_r1,
    "juniper/hx118-r1": hx118_r1,
    "juniper/ax84-r1": ax84_r1,
    "juniper/tx829-r1": tx829_r1,
    "juniper/ax135-r3": ax135_r3,
    "juniper/px78-r1": px78_r1,
})
