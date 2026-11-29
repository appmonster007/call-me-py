"""Calibration adapters for Lumen sensors.

Each adapter applies the vendor's gain and offset, then clamps the value to the range the
sensor is specified for. Models are looked up by ``"lumen/<model>"``.
"""
from __future__ import annotations

from functools import partial

from ...core import pipe
from ...models import Reading
from ..helpers import Adapter, Calibrator, bounded, calibrate, linear, scale_shift_clamp, scaled, shifted

MODELS: dict[str, Adapter] = {}


def wx333_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, 0.24), lambda r: bounded(r, -31.3, 117.5))


wx80_r3: Adapter = linear(0.9917, 0.0, -22.5, 113.2)


def wx782_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9949), -0.41), -58.6, 94.4)


px985_r1: Adapter = Calibrator(0.9926, -0.05, -37.6, 92.7)


@calibrate(MODELS, "lumen/wx268-r4")

def wx268_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9917), -0.36), -43.1, 94.1)


def bx627_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, -0.15), lambda r: bounded(r, -39.2, 91.4))


hx139_r1: Adapter = partial(scale_shift_clamp, 1.0014, 0.05, -47.9, 117.4)


def px823_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0031), -0.25), -57.1, 92.4)


px579_r3: Adapter = Calibrator(0.994, -0.1, -54.6, 104.2)


@calibrate(MODELS, "lumen/px942-r3")

def px942_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0123), -0.09), -41.8, 83.4)


def bx723_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, 0.3), lambda r: bounded(r, -29.6, 92.9))


ax470_r2: Adapter = linear(1.0091, 0.42, -47.4, 111.8)


def wx773_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0081), 0.16), -28.2, 106.1)


bx106_r3: Adapter = Calibrator(1.008, 0.57, -57.6, 93.5)


@calibrate(MODELS, "lumen/px537-r4")

def px537_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9985), 0.42), -43.6, 95.0)


def bx403_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, 0.03), lambda r: bounded(r, -32.4, 91.1))


wx3_r4: Adapter = partial(scale_shift_clamp, 1.0129, 0.44, -43.9, 84.7)


def px451_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9878), -0.24), -23.8, 90.5)


wx873_r3: Adapter = Calibrator(1.0117, -0.25, -48.9, 94.7)


@calibrate(MODELS, "lumen/tx940-r4")

def tx940_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0025), 0.53), -56.1, 107.7)


def hx502_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, 0.22), lambda r: bounded(r, -57.1, 95.9))


tx420_r3: Adapter = linear(0.9932, 0.33, -50.9, 98.8)


def bx509_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0032), -0.17), -42.7, 91.4)


tx362_r3: Adapter = Calibrator(0.991, -0.48, -39.3, 114.4)


@calibrate(MODELS, "lumen/wx683-r2")

def wx683_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0118), -0.37), -35.3, 86.3)


def hx807_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0075), lambda r: shifted(r, -0.46), lambda r: bounded(r, -55.3, 87.4))


bx594_r4: Adapter = partial(scale_shift_clamp, 0.997, -0.14, -38.5, 86.8)


def bx497_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0044), 0.34), -41.5, 95.4)


px794_r2: Adapter = Calibrator(1.0064, 0.0, -50.1, 89.2)


@calibrate(MODELS, "lumen/hx119-r3")

def hx119_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0064), 0.39), -37.5, 101.4)


def wx783_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, 0.44), lambda r: bounded(r, -47.5, 112.7))


wx488_r3: Adapter = linear(1.0033, 0.23, -34.7, 83.4)


def ax719_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9861), -0.29), -34.0, 114.5)


hx541_r3: Adapter = Calibrator(1.0066, 0.32, -46.8, 104.2)


@calibrate(MODELS, "lumen/ax218-r2")

def ax218_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0045), -0.31), -53.5, 83.6)


def wx16_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, -0.44), lambda r: bounded(r, -58.7, 89.2))


ax899_r2: Adapter = partial(scale_shift_clamp, 0.9982, -0.14, -22.6, 112.3)


def px438_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9923), 0.25), -23.3, 84.2)


tx561_r4: Adapter = Calibrator(0.9971, -0.28, -39.6, 114.9)


@calibrate(MODELS, "lumen/px532-r2")

def px532_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9875), -0.59), -55.5, 103.5)


def bx186_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, 0.22), lambda r: bounded(r, -33.2, 110.1))


bx91_r2: Adapter = linear(0.9892, 0.08, -37.1, 102.3)


def hx39_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0101), -0.17), -43.4, 101.2)


px864_r1: Adapter = Calibrator(1.0024, 0.16, -48.4, 103.1)


@calibrate(MODELS, "lumen/px363-r3")

def px363_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9995), -0.15), -37.1, 94.6)


def ax926_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, -0.3), lambda r: bounded(r, -25.9, 92.7))


tx738_r3: Adapter = partial(scale_shift_clamp, 1.0079, -0.01, -25.7, 87.1)


def px579_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.001), -0.09), -48.8, 85.9)


hx646_r2: Adapter = Calibrator(1.0127, -0.22, -41.5, 84.6)


@calibrate(MODELS, "lumen/ax765-r2")

def ax765_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9909), 0.36), -49.1, 111.1)


def px839_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, -0.25), lambda r: bounded(r, -33.4, 117.5))


bx937_r4: Adapter = linear(1.002, 0.11, -49.1, 98.0)


def ax426_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9943), -0.05), -30.7, 113.6)


hx857_r2: Adapter = Calibrator(1.0145, -0.51, -60.0, 110.6)


@calibrate(MODELS, "lumen/bx954-r2")

def bx954_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0125), 0.52), -28.0, 105.9)


def ax662_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, 0.59), lambda r: bounded(r, -35.4, 84.3))


ax896_r3: Adapter = partial(scale_shift_clamp, 1.0134, 0.51, -32.2, 112.4)


def hx268_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0138), 0.31), -56.3, 80.8)


px832_r3: Adapter = Calibrator(0.9851, -0.43, -22.7, 117.2)


@calibrate(MODELS, "lumen/tx763-r3")

def tx763_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0031), -0.09), -26.8, 98.9)


def px343_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, -0.27), lambda r: bounded(r, -45.1, 106.4))


wx307_r4: Adapter = linear(1.0148, -0.25, -44.7, 108.9)


def hx970_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0006), -0.23), -48.6, 92.4)


wx582_r3: Adapter = Calibrator(0.9969, -0.22, -35.0, 105.9)


@calibrate(MODELS, "lumen/bx549-r2")

def bx549_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9851), -0.36), -49.1, 117.3)


def wx172_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, -0.46), lambda r: bounded(r, -30.5, 117.1))


tx526_r2: Adapter = partial(scale_shift_clamp, 1.0107, 0.28, -47.7, 114.4)


def tx131_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0047), 0.16), -57.0, 110.3)


tx931_r3: Adapter = Calibrator(0.9975, -0.28, -57.2, 112.8)


@calibrate(MODELS, "lumen/wx603-r1")

def wx603_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0016), 0.33), -28.6, 84.8)


def tx686_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, 0.05), lambda r: bounded(r, -49.8, 116.5))


tx854_r2: Adapter = linear(1.0005, 0.3, -52.8, 87.3)


def wx455_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9942), 0.44), -26.1, 83.5)


bx406_r3: Adapter = Calibrator(0.9851, 0.41, -28.8, 102.1)


@calibrate(MODELS, "lumen/bx822-r2")

def bx822_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0144), 0.32), -20.3, 88.1)


def ax247_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, 0.22), lambda r: bounded(r, -57.2, 110.9))


hx774_r1: Adapter = partial(scale_shift_clamp, 1.0088, 0.25, -35.8, 112.1)


def tx971_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0109), -0.38), -23.9, 104.9)


ax811_r3: Adapter = Calibrator(1.0132, 0.31, -22.8, 100.8)


@calibrate(MODELS, "lumen/tx306-r4")

def tx306_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9965), 0.26), -46.3, 104.0)


def hx104_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.5), lambda r: bounded(r, -54.2, 81.1))


tx60_r2: Adapter = linear(0.9957, 0.41, -53.7, 114.0)


def px523_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0078), -0.59), -22.0, 117.7)


wx927_r3: Adapter = Calibrator(0.9873, 0.29, -32.2, 88.6)


@calibrate(MODELS, "lumen/ax246-r1")

def ax246_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9863), 0.11), -38.0, 114.0)


def hx34_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, -0.05), lambda r: bounded(r, -36.6, 85.1))


px795_r3: Adapter = partial(scale_shift_clamp, 1.0108, -0.09, -24.1, 103.1)


def ax219_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.99), 0.43), -46.6, 110.4)


bx425_r4: Adapter = Calibrator(0.9859, -0.13, -23.8, 86.4)


@calibrate(MODELS, "lumen/px348-r2")

def px348_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0026), 0.09), -48.3, 86.8)


def tx652_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, 0.48), lambda r: bounded(r, -50.4, 103.1))


tx231_r4: Adapter = linear(1.0084, -0.1, -41.9, 111.1)


def bx658_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9898), -0.01), -56.2, 87.0)


hx279_r4: Adapter = Calibrator(0.9935, 0.05, -49.9, 98.6)


@calibrate(MODELS, "lumen/hx661-r1")

def hx661_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0133), -0.02), -27.3, 111.9)


def wx806_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.59), lambda r: bounded(r, -41.1, 80.4))


ax665_r1: Adapter = partial(scale_shift_clamp, 1.0023, -0.21, -39.0, 114.7)


def bx929_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9925), 0.4), -41.7, 84.7)


px803_r4: Adapter = Calibrator(0.9884, -0.17, -21.7, 84.1)


@calibrate(MODELS, "lumen/ax663-r1")

def ax663_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0092), 0.5), -53.3, 112.4)


def bx236_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, -0.24), lambda r: bounded(r, -49.7, 103.4))


wx554_r2: Adapter = linear(1.0044, 0.25, -47.7, 104.2)


def px563_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0145), 0.27), -52.0, 90.0)


bx816_r1: Adapter = Calibrator(1.0121, 0.16, -35.7, 116.2)


@calibrate(MODELS, "lumen/wx383-r2")

def wx383_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9851), 0.21), -36.2, 119.9)


def px153_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.13), lambda r: bounded(r, -23.4, 104.7))


bx810_r2: Adapter = partial(scale_shift_clamp, 1.0145, 0.08, -23.8, 92.8)


def px263_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0051), -0.06), -27.3, 84.6)


wx142_r2: Adapter = Calibrator(0.9993, -0.22, -25.9, 116.7)


@calibrate(MODELS, "lumen/ax316-r4")

def ax316_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9923), -0.56), -38.7, 113.1)


def tx607_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, 0.17), lambda r: bounded(r, -42.9, 84.9))


px629_r2: Adapter = linear(0.9955, 0.09, -53.7, 90.6)


def wx282_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0134), -0.59), -58.2, 104.0)


tx735_r1: Adapter = Calibrator(1.0052, -0.57, -20.9, 115.5)


@calibrate(MODELS, "lumen/bx607-r2")

def bx607_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9907), -0.33), -40.5, 116.9)


def ax377_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, -0.36), lambda r: bounded(r, -22.6, 94.2))


px359_r3: Adapter = partial(scale_shift_clamp, 1.0111, -0.21, -34.1, 102.3)


def px253_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0062), 0.13), -28.6, 94.6)


wx217_r1: Adapter = Calibrator(1.0084, -0.37, -34.8, 118.3)


@calibrate(MODELS, "lumen/hx604-r2")

def hx604_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9862), -0.46), -31.7, 87.1)


def px189_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9915), lambda r: shifted(r, 0.02), lambda r: bounded(r, -33.4, 112.8))


bx172_r4: Adapter = linear(0.9975, -0.04, -40.7, 83.4)


def tx957_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0112), 0.58), -24.0, 85.2)


hx297_r4: Adapter = Calibrator(0.9889, 0.17, -31.9, 82.8)


@calibrate(MODELS, "lumen/px920-r2")

def px920_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0089), 0.34), -59.1, 89.1)


def px361_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, -0.17), lambda r: bounded(r, -37.4, 107.2))


px725_r1: Adapter = partial(scale_shift_clamp, 1.0016, 0.6, -56.2, 119.8)


def tx560_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9951), 0.02), -41.0, 108.1)


ax278_r1: Adapter = Calibrator(0.9895, -0.25, -46.6, 105.9)


@calibrate(MODELS, "lumen/tx87-r2")

def tx87_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.996), -0.36), -43.9, 87.8)


def px457_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, 0.22), lambda r: bounded(r, -28.3, 119.3))


px122_r3: Adapter = linear(1.0012, -0.36, -26.6, 98.3)


def hx61_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9984), 0.44), -24.2, 81.5)


ax834_r4: Adapter = Calibrator(0.9863, -0.5, -21.2, 112.6)


@calibrate(MODELS, "lumen/bx811-r1")

def bx811_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0007), -0.45), -45.2, 88.0)


def ax16_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, 0.24), lambda r: bounded(r, -45.3, 114.4))


ax615_r3: Adapter = partial(scale_shift_clamp, 0.9989, -0.06, -28.1, 103.9)


def px537_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0104), -0.05), -33.0, 104.6)


px159_r4: Adapter = Calibrator(0.9974, 0.13, -56.3, 113.2)


@calibrate(MODELS, "lumen/wx324-r4")

def wx324_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0082), 0.03), -33.2, 87.8)


def wx952_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, 0.12), lambda r: bounded(r, -55.6, 104.3))


wx59_r1: Adapter = linear(0.9862, -0.51, -40.2, 96.3)


def bx563_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9869), -0.35), -56.1, 106.4)


hx616_r3: Adapter = Calibrator(0.9916, 0.09, -57.9, 112.2)


@calibrate(MODELS, "lumen/ax622-r4")

def ax622_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9893), 0.48), -58.2, 94.5)


def bx953_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, -0.39), lambda r: bounded(r, -27.2, 96.0))


tx810_r3: Adapter = partial(scale_shift_clamp, 0.9943, -0.15, -20.4, 96.6)


def hx531_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0048), 0.36), -21.6, 94.3)


ax485_r3: Adapter = Calibrator(0.9894, -0.41, -34.8, 81.6)


@calibrate(MODELS, "lumen/bx805-r4")

def bx805_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0113), 0.12), -50.8, 88.2)


def bx357_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, 0.42), lambda r: bounded(r, -34.8, 94.1))


px340_r4: Adapter = linear(0.9955, 0.57, -43.4, 92.8)


def hx136_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9987), 0.24), -27.4, 97.9)


tx491_r2: Adapter = Calibrator(1.0126, 0.4, -49.0, 94.9)


@calibrate(MODELS, "lumen/ax439-r3")

def ax439_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.009), -0.31), -53.2, 107.4)


def hx879_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, -0.44), lambda r: bounded(r, -26.9, 102.7))


tx967_r2: Adapter = partial(scale_shift_clamp, 0.9869, -0.05, -55.3, 115.6)


def wx899_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0044), -0.02), -37.8, 118.9)


tx834_r2: Adapter = Calibrator(1.0098, 0.26, -56.3, 99.4)


@calibrate(MODELS, "lumen/px513-r4")

def px513_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9936), 0.11), -57.4, 118.5)


def tx187_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, -0.47), lambda r: bounded(r, -50.7, 80.4))


px919_r1: Adapter = linear(1.0144, -0.35, -57.5, 83.7)


def wx684_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9932), 0.09), -52.5, 81.9)


bx324_r1: Adapter = Calibrator(0.9932, -0.17, -42.4, 109.8)


@calibrate(MODELS, "lumen/ax193-r4")

def ax193_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9885), -0.05), -41.4, 116.1)


def ax814_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0021), lambda r: shifted(r, -0.14), lambda r: bounded(r, -45.0, 87.7))


wx399_r2: Adapter = partial(scale_shift_clamp, 1.0099, 0.58, -22.9, 105.3)


def bx235_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9957), 0.33), -35.4, 97.5)


bx885_r1: Adapter = Calibrator(0.989, -0.43, -55.6, 81.3)


@calibrate(MODELS, "lumen/hx172-r4")

def hx172_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.999), 0.42), -38.1, 83.0)


def wx223_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, -0.57), lambda r: bounded(r, -54.2, 94.9))


hx748_r1: Adapter = linear(0.9989, -0.48, -31.0, 94.0)


def bx608_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0097), 0.59), -29.2, 107.2)


ax769_r1: Adapter = Calibrator(1.0028, 0.59, -50.1, 87.4)


@calibrate(MODELS, "lumen/wx370-r4")

def wx370_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9866), 0.15), -34.1, 94.1)


def bx484_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, -0.16), lambda r: bounded(r, -53.3, 92.3))


px827_r4: Adapter = partial(scale_shift_clamp, 1.012, -0.11, -53.0, 85.2)


def wx81_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0028), 0.48), -38.6, 86.2)


tx829_r1: Adapter = Calibrator(0.991, 0.09, -57.0, 92.4)


@calibrate(MODELS, "lumen/px790-r3")

def px790_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0072), 0.41), -21.0, 119.0)


def ax337_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, 0.08), lambda r: bounded(r, -47.9, 119.1))


ax993_r3: Adapter = linear(1.0039, 0.06, -40.7, 90.5)


def wx550_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0021), -0.13), -44.4, 86.7)


hx104_r2: Adapter = Calibrator(1.0033, -0.06, -30.0, 83.3)


@calibrate(MODELS, "lumen/bx113-r1")

def bx113_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9856), -0.11), -42.5, 91.2)


def tx216_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, 0.15), lambda r: bounded(r, -26.7, 113.4))


ax687_r3: Adapter = partial(scale_shift_clamp, 0.9971, -0.11, -44.6, 104.4)


def wx493_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9862), -0.6), -59.0, 88.3)


ax293_r3: Adapter = Calibrator(1.0127, -0.22, -33.8, 85.2)


@calibrate(MODELS, "lumen/bx885-r2")

def bx885_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9983), -0.54), -20.5, 114.0)


def tx546_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, 0.32), lambda r: bounded(r, -41.8, 100.7))


tx608_r2: Adapter = linear(0.9945, 0.01, -30.9, 115.5)


def ax179_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9942), 0.46), -25.5, 104.5)


tx127_r3: Adapter = Calibrator(0.9879, -0.38, -58.1, 93.2)


@calibrate(MODELS, "lumen/hx733-r3")

def hx733_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0063), -0.18), -54.7, 119.1)


def ax318_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, -0.59), lambda r: bounded(r, -49.7, 91.3))


ax721_r1: Adapter = partial(scale_shift_clamp, 1.0113, 0.59, -50.3, 115.1)


def hx646_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9922), -0.02), -42.9, 90.4)


px979_r1: Adapter = Calibrator(1.0128, -0.37, -49.5, 85.9)


@calibrate(MODELS, "lumen/hx931-r1")

def hx931_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9924), -0.53), -30.9, 109.8)


def bx59_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, -0.45), lambda r: bounded(r, -58.8, 105.5))


wx631_r3: Adapter = linear(1.0044, 0.46, -59.3, 87.0)


def hx330_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.995), -0.53), -47.8, 92.5)


tx597_r1: Adapter = Calibrator(1.0053, -0.42, -39.8, 106.4)


@calibrate(MODELS, "lumen/wx831-r4")

def wx831_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0134), 0.06), -41.1, 94.1)


def wx492_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, 0.0), lambda r: bounded(r, -34.6, 87.8))


ax351_r2: Adapter = partial(scale_shift_clamp, 1.0127, -0.17, -34.9, 93.9)


def hx728_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0072), -0.01), -50.7, 106.8)


hx342_r1: Adapter = Calibrator(1.0013, 0.57, -29.9, 101.1)


@calibrate(MODELS, "lumen/bx867-r4")

def bx867_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0124), 0.49), -40.9, 112.2)


def ax882_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, 0.21), lambda r: bounded(r, -42.3, 97.2))


bx373_r1: Adapter = linear(1.0023, 0.44, -50.5, 114.0)


def ax371_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0115), 0.18), -31.6, 81.8)


px15_r3: Adapter = Calibrator(0.9936, -0.27, -57.1, 113.2)


@calibrate(MODELS, "lumen/tx845-r2")

def tx845_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9878), -0.16), -43.9, 111.2)


def ax15_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, -0.32), lambda r: bounded(r, -26.9, 108.0))


ax521_r2: Adapter = partial(scale_shift_clamp, 0.9864, 0.43, -20.0, 86.7)


def wx977_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9865), -0.01), -26.5, 113.3)


bx256_r3: Adapter = Calibrator(0.9944, -0.04, -42.1, 91.6)


@calibrate(MODELS, "lumen/hx443-r3")

def hx443_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9984), 0.18), -22.1, 98.6)


def bx17_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, -0.22), lambda r: bounded(r, -57.0, 91.0))


tx618_r1: Adapter = linear(1.0046, -0.37, -58.5, 94.7)


def tx871_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9856), 0.06), -44.7, 108.4)


ax420_r4: Adapter = Calibrator(1.0147, -0.36, -35.6, 84.5)


@calibrate(MODELS, "lumen/ax42-r4")

def ax42_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9971), 0.49), -51.5, 88.0)


def hx163_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, 0.58), lambda r: bounded(r, -46.2, 95.5))


ax130_r1: Adapter = partial(scale_shift_clamp, 1.0053, -0.4, -44.8, 91.7)


def hx815_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9874), 0.28), -44.2, 96.4)


ax246_r3: Adapter = Calibrator(1.0139, -0.11, -39.3, 101.6)


@calibrate(MODELS, "lumen/ax427-r2")

def ax427_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0025), 0.12), -55.0, 116.1)


def tx685_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, 0.15), lambda r: bounded(r, -31.1, 103.3))


wx613_r4: Adapter = linear(0.9948, 0.58, -35.0, 92.5)


def hx934_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9898), -0.58), -25.0, 91.6)


hx936_r2: Adapter = Calibrator(0.996, 0.57, -51.3, 89.7)


@calibrate(MODELS, "lumen/px569-r3")

def px569_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0055), 0.21), -55.5, 87.0)


def ax76_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, -0.55), lambda r: bounded(r, -49.1, 112.9))


hx167_r3: Adapter = partial(scale_shift_clamp, 0.995, -0.44, -21.5, 106.5)


def px118_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9992), -0.1), -55.2, 101.6)


ax598_r2: Adapter = Calibrator(0.9951, 0.25, -26.1, 85.5)


@calibrate(MODELS, "lumen/tx454-r1")

def tx454_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9857), 0.06), -48.8, 114.5)


def hx515_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.47), lambda r: bounded(r, -35.8, 96.9))


bx596_r4: Adapter = linear(1.0066, -0.36, -39.7, 97.8)


def hx757_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.995), -0.32), -34.4, 85.9)


bx825_r3: Adapter = Calibrator(0.9977, -0.46, -35.3, 101.3)


@calibrate(MODELS, "lumen/px495-r2")

def px495_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9926), 0.25), -58.8, 115.8)


def ax932_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, -0.1), lambda r: bounded(r, -38.1, 102.9))


bx758_r2: Adapter = partial(scale_shift_clamp, 1.0003, 0.32, -59.3, 99.3)


def ax872_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9921), -0.36), -23.0, 115.2)


px904_r1: Adapter = Calibrator(0.992, -0.25, -38.2, 112.9)


@calibrate(MODELS, "lumen/ax304-r4")

def ax304_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0111), 0.21), -22.0, 85.1)


def ax795_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, -0.41), lambda r: bounded(r, -56.2, 98.2))


ax190_r2: Adapter = linear(1.0134, 0.51, -23.1, 80.0)


def bx432_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9972), 0.12), -55.4, 100.1)


px898_r3: Adapter = Calibrator(1.0089, 0.29, -36.0, 96.6)


@calibrate(MODELS, "lumen/tx436-r3")

def tx436_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0122), -0.49), -34.9, 90.8)


def px527_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, 0.11), lambda r: bounded(r, -30.0, 86.0))


hx712_r4: Adapter = partial(scale_shift_clamp, 1.01, 0.39, -29.9, 114.4)


def hx188_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0149), -0.4), -52.3, 117.3)


bx701_r3: Adapter = Calibrator(1.0141, -0.05, -56.0, 91.5)


@calibrate(MODELS, "lumen/ax545-r4")

def ax545_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0014), 0.36), -51.9, 110.9)


def wx316_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, -0.29), lambda r: bounded(r, -38.6, 83.9))


wx607_r3: Adapter = linear(1.0112, -0.01, -20.9, 86.6)


def px340_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0135), 0.06), -32.3, 113.8)


px285_r1: Adapter = Calibrator(0.9891, 0.06, -36.4, 115.8)


@calibrate(MODELS, "lumen/bx103-r4")

def bx103_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.014), -0.56), -29.3, 94.2)


def tx369_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9905), lambda r: shifted(r, 0.37), lambda r: bounded(r, -31.2, 87.8))


px906_r2: Adapter = partial(scale_shift_clamp, 1.0052, 0.36, -36.7, 88.2)


def bx914_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.989), -0.27), -59.6, 111.7)


bx372_r4: Adapter = Calibrator(0.9853, -0.54, -21.0, 81.5)


@calibrate(MODELS, "lumen/tx514-r1")

def tx514_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9871), 0.53), -46.8, 103.9)


def px525_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, -0.13), lambda r: bounded(r, -42.7, 104.1))


ax1_r1: Adapter = linear(0.9952, -0.56, -51.3, 87.3)


def bx289_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9857), 0.51), -37.9, 84.5)


px578_r2: Adapter = Calibrator(0.9893, 0.37, -40.1, 92.1)


@calibrate(MODELS, "lumen/tx905-r2")

def tx905_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9935), 0.13), -20.1, 105.2)


def px414_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.09), lambda r: bounded(r, -42.3, 82.6))


wx306_r1: Adapter = partial(scale_shift_clamp, 0.9871, -0.44, -24.6, 91.2)


def ax814_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0026), -0.49), -51.8, 95.0)


tx263_r2: Adapter = Calibrator(1.0071, 0.56, -38.2, 104.2)


@calibrate(MODELS, "lumen/wx632-r4")

def wx632_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9888), 0.17), -59.9, 95.7)


def wx907_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, 0.41), lambda r: bounded(r, -39.9, 98.9))


px392_r1: Adapter = linear(0.9916, 0.17, -46.9, 94.6)


def tx308_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9895), 0.37), -47.2, 86.5)


px82_r2: Adapter = Calibrator(1.0083, -0.13, -53.7, 96.2)


@calibrate(MODELS, "lumen/ax425-r4")

def ax425_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0111), -0.18), -27.1, 115.2)


def bx818_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, -0.36), lambda r: bounded(r, -43.4, 119.3))


bx436_r2: Adapter = partial(scale_shift_clamp, 1.0138, -0.28, -43.8, 92.0)


def ax534_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0095), 0.44), -24.4, 80.5)


hx823_r2: Adapter = Calibrator(1.0007, 0.46, -38.7, 87.4)


@calibrate(MODELS, "lumen/tx674-r1")

def tx674_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9912), -0.07), -41.5, 113.7)


def tx541_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, 0.21), lambda r: bounded(r, -58.8, 110.8))


tx828_r1: Adapter = linear(1.0103, -0.52, -49.8, 108.1)


def ax738_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9947), -0.56), -45.1, 81.8)


ax137_r4: Adapter = Calibrator(1.0099, 0.14, -28.5, 98.6)


@calibrate(MODELS, "lumen/px883-r4")

def px883_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9964), -0.28), -40.6, 93.9)


def wx471_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, -0.02), lambda r: bounded(r, -46.9, 117.3))


px790_r1: Adapter = partial(scale_shift_clamp, 1.0059, -0.17, -47.0, 117.9)


def wx395_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9972), 0.32), -22.7, 96.8)


ax330_r4: Adapter = Calibrator(1.0049, 0.19, -40.2, 107.5)


@calibrate(MODELS, "lumen/wx979-r2")

def wx979_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0), -0.58), -55.7, 107.7)


def wx938_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, -0.12), lambda r: bounded(r, -23.3, 91.4))


wx318_r3: Adapter = linear(1.0063, -0.29, -35.9, 81.5)


def bx64_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.991), -0.36), -40.3, 113.6)


tx788_r3: Adapter = Calibrator(0.9891, 0.32, -31.2, 115.5)


@calibrate(MODELS, "lumen/tx353-r1")

def tx353_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9955), -0.19), -42.4, 106.8)


def px507_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, -0.15), lambda r: bounded(r, -22.2, 118.1))


bx707_r4: Adapter = partial(scale_shift_clamp, 0.9925, -0.42, -45.8, 110.4)


def hx359_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9938), -0.58), -28.8, 97.3)


ax473_r2: Adapter = Calibrator(0.9946, 0.57, -57.9, 82.2)


@calibrate(MODELS, "lumen/px703-r4")

def px703_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0072), 0.02), -43.8, 86.0)


def ax916_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, 0.13), lambda r: bounded(r, -31.9, 118.4))


hx234_r2: Adapter = linear(1.0073, 0.58, -51.5, 100.8)


def hx142_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0119), -0.18), -24.5, 91.5)


ax501_r4: Adapter = Calibrator(1.0038, 0.11, -41.1, 115.2)


@calibrate(MODELS, "lumen/px810-r4")

def px810_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0106), 0.39), -45.1, 83.1)


def ax414_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, 0.13), lambda r: bounded(r, -36.4, 108.1))


wx244_r3: Adapter = partial(scale_shift_clamp, 0.99, -0.54, -32.3, 104.1)


def bx262_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0046), -0.15), -42.5, 80.8)


bx392_r1: Adapter = Calibrator(0.9861, -0.28, -22.9, 106.3)


@calibrate(MODELS, "lumen/tx745-r2")

def tx745_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0033), 0.17), -27.5, 103.8)


def px613_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, 0.51), lambda r: bounded(r, -45.1, 92.1))


tx26_r4: Adapter = linear(1.0048, 0.45, -21.7, 118.3)


def bx901_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0018), 0.52), -26.4, 80.7)


bx15_r1: Adapter = Calibrator(1.0136, -0.15, -46.3, 117.8)


@calibrate(MODELS, "lumen/ax813-r4")

def ax813_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9861), 0.48), -28.4, 107.2)


def hx430_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, 0.53), lambda r: bounded(r, -41.5, 109.3))


wx918_r3: Adapter = partial(scale_shift_clamp, 0.9947, -0.4, -25.8, 106.1)


def bx73_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0011), 0.38), -55.9, 100.1)


px408_r3: Adapter = Calibrator(0.9968, 0.09, -50.0, 89.2)


@calibrate(MODELS, "lumen/tx491-r4")

def tx491_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9866), -0.5), -27.0, 89.1)


def px296_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, -0.24), lambda r: bounded(r, -23.6, 83.8))


bx705_r4: Adapter = linear(1.0049, -0.47, -27.6, 85.8)


def tx600_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9981), 0.04), -55.7, 86.4)


ax258_r3: Adapter = Calibrator(0.9999, -0.09, -40.8, 105.8)


@calibrate(MODELS, "lumen/wx337-r2")

def wx337_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9992), -0.38), -26.7, 102.8)


def hx669_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, 0.08), lambda r: bounded(r, -27.8, 117.9))


ax511_r1: Adapter = partial(scale_shift_clamp, 1.0006, 0.49, -26.0, 104.7)


def px77_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.99), -0.32), -46.8, 93.4)


ax141_r2: Adapter = Calibrator(0.9949, 0.48, -38.0, 98.0)


@calibrate(MODELS, "lumen/ax990-r3")

def ax990_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0106), 0.24), -26.5, 97.8)


def bx205_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, -0.32), lambda r: bounded(r, -56.4, 105.4))


hx45_r3: Adapter = linear(1.0117, -0.26, -20.7, 84.6)


def bx338_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0099), 0.22), -27.8, 114.6)


tx741_r1: Adapter = Calibrator(1.0115, -0.18, -32.9, 83.8)


@calibrate(MODELS, "lumen/px586-r2")

def px586_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9892), -0.07), -38.8, 111.4)


def ax678_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, 0.52), lambda r: bounded(r, -27.5, 90.3))


px262_r2: Adapter = partial(scale_shift_clamp, 1.0086, -0.57, -56.2, 93.9)


def wx580_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0017), 0.12), -57.9, 117.0)


bx333_r4: Adapter = Calibrator(1.007, -0.37, -33.3, 90.8)


@calibrate(MODELS, "lumen/ax232-r1")

def ax232_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0006), 0.35), -55.6, 107.5)


def hx240_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, -0.43), lambda r: bounded(r, -42.2, 102.7))


ax902_r2: Adapter = linear(0.997, -0.29, -59.8, 95.6)


def tx142_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0021), -0.46), -26.4, 108.4)


px752_r3: Adapter = Calibrator(0.9893, -0.26, -21.1, 100.1)


@calibrate(MODELS, "lumen/px893-r4")

def px893_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0101), -0.59), -58.3, 97.3)


def hx25_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9879), lambda r: shifted(r, -0.48), lambda r: bounded(r, -54.6, 82.8))


hx413_r1: Adapter = partial(scale_shift_clamp, 0.998, 0.18, -25.3, 116.8)


def wx247_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9971), -0.53), -49.5, 90.3)


wx318_r1: Adapter = Calibrator(0.9923, -0.31, -38.8, 95.9)


@calibrate(MODELS, "lumen/tx603-r1")

def tx603_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9999), -0.12), -42.7, 101.2)


def ax62_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, 0.45), lambda r: bounded(r, -33.2, 108.0))


px18_r1: Adapter = linear(0.9918, -0.47, -44.1, 117.3)


def hx979_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9994), -0.21), -48.1, 103.8)


hx550_r1: Adapter = Calibrator(1.0043, -0.23, -29.2, 119.8)


@calibrate(MODELS, "lumen/wx905-r4")

def wx905_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.009), -0.32), -36.9, 89.1)


def ax435_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0047), lambda r: shifted(r, 0.54), lambda r: bounded(r, -39.7, 84.3))


ax386_r3: Adapter = partial(scale_shift_clamp, 0.9878, -0.44, -53.3, 89.3)


def px906_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0124), 0.32), -53.2, 83.2)


bx386_r4: Adapter = Calibrator(0.9865, 0.09, -28.0, 93.4)


@calibrate(MODELS, "lumen/hx486-r3")

def hx486_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0089), -0.4), -54.5, 90.3)


def bx775_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, -0.13), lambda r: bounded(r, -39.5, 83.3))


ax683_r3: Adapter = linear(0.9858, -0.0, -44.9, 87.6)


def wx862_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0132), 0.1), -35.1, 101.5)


tx188_r2: Adapter = Calibrator(0.9949, -0.07, -41.6, 85.5)


@calibrate(MODELS, "lumen/hx264-r3")

def hx264_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9999), 0.33), -46.1, 116.4)


def bx44_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, -0.07), lambda r: bounded(r, -58.7, 86.6))


px554_r3: Adapter = partial(scale_shift_clamp, 0.9865, 0.18, -30.5, 93.0)


def hx240_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9905), -0.49), -30.2, 87.6)


wx642_r4: Adapter = Calibrator(0.9935, 0.07, -38.3, 96.1)


@calibrate(MODELS, "lumen/ax783-r1")

def ax783_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0103), -0.0), -39.5, 80.3)


def px339_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, 0.43), lambda r: bounded(r, -26.1, 86.3))


hx755_r1: Adapter = linear(0.9962, -0.27, -25.0, 86.4)


def px851_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0109), -0.11), -31.2, 97.3)


bx734_r3: Adapter = Calibrator(0.9968, 0.52, -46.1, 115.7)


@calibrate(MODELS, "lumen/ax467-r3")

def ax467_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0133), -0.41), -26.9, 103.9)


def wx425_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, 0.13), lambda r: bounded(r, -23.0, 105.6))


wx781_r1: Adapter = partial(scale_shift_clamp, 0.989, -0.34, -45.0, 86.8)


def px907_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9883), 0.29), -30.4, 113.3)


hx562_r4: Adapter = Calibrator(1.0052, 0.37, -44.7, 106.5)


@calibrate(MODELS, "lumen/wx224-r3")

def wx224_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9946), 0.08), -52.9, 103.6)


def ax442_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, -0.38), lambda r: bounded(r, -41.6, 88.7))


px7_r4: Adapter = linear(0.9973, -0.2, -58.7, 88.1)


def tx606_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0142), 0.26), -34.8, 110.3)


tx696_r1: Adapter = Calibrator(1.0009, -0.43, -45.0, 102.5)


@calibrate(MODELS, "lumen/bx739-r4")

def bx739_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0117), 0.39), -48.1, 108.2)


def ax179_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.01), lambda r: bounded(r, -35.4, 88.2))


ax743_r3: Adapter = partial(scale_shift_clamp, 1.0011, 0.08, -35.2, 97.3)


def bx380_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0044), 0.34), -34.4, 106.2)


wx825_r2: Adapter = Calibrator(1.0091, -0.57, -22.3, 107.4)


@calibrate(MODELS, "lumen/wx83-r3")

def wx83_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9971), -0.36), -31.0, 92.6)


def px175_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, 0.15), lambda r: bounded(r, -51.1, 95.7))


px623_r4: Adapter = linear(1.0076, 0.01, -57.2, 100.5)


def wx965_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9965), -0.38), -41.6, 117.1)


wx768_r3: Adapter = Calibrator(0.9885, -0.03, -29.0, 80.1)


@calibrate(MODELS, "lumen/bx92-r2")

def bx92_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0114), -0.47), -48.4, 105.1)


def bx206_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, -0.4), lambda r: bounded(r, -46.8, 92.7))


hx766_r1: Adapter = partial(scale_shift_clamp, 0.9888, 0.21, -57.9, 90.6)


def ax261_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9991), -0.32), -27.3, 101.9)


hx890_r3: Adapter = Calibrator(0.9912, 0.15, -45.2, 104.6)


@calibrate(MODELS, "lumen/wx470-r1")

def wx470_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9931), 0.16), -26.8, 92.8)


def px574_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, 0.35), lambda r: bounded(r, -55.3, 101.3))


tx332_r3: Adapter = linear(1.0124, -0.07, -57.4, 87.8)


def hx3_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9878), -0.28), -46.1, 114.6)


tx466_r4: Adapter = Calibrator(0.9888, 0.08, -52.0, 100.1)


@calibrate(MODELS, "lumen/bx552-r2")

def bx552_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0001), 0.09), -59.1, 118.6)


def ax291_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, -0.06), lambda r: bounded(r, -56.4, 115.6))


px446_r4: Adapter = partial(scale_shift_clamp, 0.9971, -0.48, -44.4, 89.0)


def tx606_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0075), -0.3), -32.6, 107.2)


ax459_r4: Adapter = Calibrator(1.0046, -0.29, -24.2, 84.2)


@calibrate(MODELS, "lumen/wx340-r2")

def wx340_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9996), 0.11), -37.2, 98.1)


def hx696_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, -0.12), lambda r: bounded(r, -54.4, 109.9))


bx878_r1: Adapter = linear(0.9974, -0.08, -29.4, 115.4)


def px152_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9901), 0.11), -42.5, 114.1)


bx728_r3: Adapter = Calibrator(0.9897, 0.09, -34.5, 114.8)


@calibrate(MODELS, "lumen/ax53-r4")

def ax53_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9954), -0.58), -23.9, 90.1)


def tx634_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, -0.55), lambda r: bounded(r, -32.5, 109.0))


ax214_r3: Adapter = partial(scale_shift_clamp, 0.9943, 0.54, -56.5, 81.7)


def wx819_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9929), -0.13), -29.6, 93.7)


bx168_r3: Adapter = Calibrator(0.9923, -0.59, -22.9, 106.0)


@calibrate(MODELS, "lumen/bx574-r4")

def bx574_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9962), 0.37), -46.5, 119.3)


def tx878_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, 0.41), lambda r: bounded(r, -53.3, 117.0))


px890_r2: Adapter = linear(0.9987, 0.02, -59.8, 88.3)


def ax666_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.991), 0.01), -42.7, 111.9)


ax911_r2: Adapter = Calibrator(0.9941, -0.29, -58.0, 92.5)


@calibrate(MODELS, "lumen/wx401-r4")

def wx401_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9942), -0.33), -45.4, 103.4)


def px901_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, 0.34), lambda r: bounded(r, -28.3, 84.7))


wx17_r3: Adapter = partial(scale_shift_clamp, 0.9985, 0.34, -34.4, 100.3)


def tx550_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0128), 0.31), -58.7, 117.5)


bx55_r2: Adapter = Calibrator(1.0107, 0.4, -53.2, 108.7)


@calibrate(MODELS, "lumen/hx805-r1")

def hx805_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.015), 0.47), -31.4, 83.2)


def px73_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, -0.5), lambda r: bounded(r, -46.3, 82.4))


wx196_r4: Adapter = linear(0.9885, -0.41, -22.2, 106.8)


def tx310_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9996), 0.41), -28.5, 88.0)


tx858_r3: Adapter = Calibrator(0.9989, 0.46, -42.3, 87.0)


@calibrate(MODELS, "lumen/ax679-r3")

def ax679_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0017), 0.16), -33.6, 111.9)


def wx251_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, 0.26), lambda r: bounded(r, -27.7, 98.0))


wx508_r4: Adapter = partial(scale_shift_clamp, 0.9941, 0.24, -48.6, 110.6)


def bx406_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0099), 0.27), -23.7, 81.9)


tx14_r4: Adapter = Calibrator(0.994, -0.33, -46.5, 119.6)


@calibrate(MODELS, "lumen/hx32-r3")

def hx32_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0125), -0.18), -38.6, 83.2)


def tx145_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, 0.57), lambda r: bounded(r, -20.0, 112.1))


wx842_r4: Adapter = linear(1.0126, 0.12, -24.4, 118.8)


def ax693_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0065), 0.37), -52.2, 98.9)


hx900_r4: Adapter = Calibrator(0.9869, 0.49, -52.7, 117.7)


@calibrate(MODELS, "lumen/tx375-r1")

def tx375_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0081), 0.28), -24.4, 104.8)


def hx244_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, 0.55), lambda r: bounded(r, -22.9, 89.8))


px798_r4: Adapter = partial(scale_shift_clamp, 1.0033, 0.06, -50.6, 84.1)


def wx729_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9858), 0.41), -54.9, 85.6)


ax443_r4: Adapter = Calibrator(0.9904, 0.21, -49.2, 95.1)


@calibrate(MODELS, "lumen/wx284-r1")

def wx284_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0081), -0.05), -58.4, 82.4)


def hx279_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0062), lambda r: shifted(r, -0.43), lambda r: bounded(r, -44.5, 105.9))


ax42_r1: Adapter = linear(0.9962, 0.28, -48.4, 90.8)


def wx602_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0117), -0.45), -38.2, 85.7)


hx408_r1: Adapter = Calibrator(1.0053, 0.07, -53.6, 85.5)


@calibrate(MODELS, "lumen/wx978-r2")

def wx978_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0001), 0.47), -30.6, 97.6)


def wx112_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, 0.37), lambda r: bounded(r, -56.2, 114.3))


tx287_r3: Adapter = partial(scale_shift_clamp, 0.9936, -0.31, -27.5, 80.6)


def ax149_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9889), -0.48), -59.4, 91.4)


wx958_r3: Adapter = Calibrator(1.002, 0.18, -57.5, 89.9)


@calibrate(MODELS, "lumen/ax588-r1")

def ax588_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0118), 0.32), -56.2, 88.7)


def bx156_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, 0.27), lambda r: bounded(r, -52.7, 98.7))


bx304_r4: Adapter = linear(0.9876, -0.56, -26.7, 82.9)


def bx665_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9963), -0.44), -52.6, 105.0)


ax899_r1: Adapter = Calibrator(0.9931, -0.04, -22.0, 109.1)


@calibrate(MODELS, "lumen/bx594-r2")

def bx594_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0018), 0.26), -59.7, 119.1)


def tx904_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, 0.24), lambda r: bounded(r, -45.0, 98.5))


bx940_r1: Adapter = partial(scale_shift_clamp, 1.0049, 0.14, -57.2, 87.8)


def px389_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9853), -0.39), -21.3, 92.1)


bx932_r1: Adapter = Calibrator(1.0123, -0.48, -52.5, 97.6)


@calibrate(MODELS, "lumen/hx301-r2")

def hx301_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9991), -0.34), -45.0, 106.7)


def px501_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, 0.32), lambda r: bounded(r, -35.6, 95.5))


wx393_r4: Adapter = linear(0.9934, 0.2, -48.8, 111.8)


def wx417_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0006), -0.11), -29.5, 102.0)


hx503_r3: Adapter = Calibrator(0.9959, -0.13, -46.6, 87.0)


@calibrate(MODELS, "lumen/ax10-r2")

def ax10_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0108), -0.45), -39.5, 90.8)


def wx675_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, 0.2), lambda r: bounded(r, -47.6, 91.0))


ax449_r1: Adapter = partial(scale_shift_clamp, 1.0125, -0.13, -52.0, 84.6)


def wx135_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0046), 0.29), -36.1, 103.0)


bx293_r3: Adapter = Calibrator(0.9883, 0.49, -51.3, 115.2)


@calibrate(MODELS, "lumen/bx221-r4")

def bx221_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0097), -0.5), -42.6, 109.7)


def tx863_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, -0.39), lambda r: bounded(r, -34.9, 119.6))


tx572_r3: Adapter = linear(0.9928, 0.37, -59.7, 98.2)


def tx138_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0066), -0.09), -45.3, 112.6)


bx644_r3: Adapter = Calibrator(1.012, 0.26, -57.3, 81.8)


@calibrate(MODELS, "lumen/wx375-r4")

def wx375_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9865), -0.54), -37.4, 105.7)


def bx105_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, 0.53), lambda r: bounded(r, -51.0, 104.8))


hx959_r4: Adapter = partial(scale_shift_clamp, 0.9989, 0.33, -51.5, 112.0)


def px484_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0032), 0.05), -46.3, 89.8)


px32_r4: Adapter = Calibrator(0.9872, 0.58, -59.4, 101.9)


@calibrate(MODELS, "lumen/hx209-r1")

def hx209_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9992), -0.46), -41.1, 84.7)


def ax937_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, -0.39), lambda r: bounded(r, -34.4, 95.0))


px193_r1: Adapter = linear(0.9967, 0.11, -20.2, 87.6)


def hx747_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0066), -0.21), -39.5, 110.4)


ax915_r3: Adapter = Calibrator(1.007, 0.07, -45.0, 83.9)


@calibrate(MODELS, "lumen/ax969-r3")

def ax969_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0147), 0.19), -21.0, 82.0)


def ax147_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, 0.28), lambda r: bounded(r, -33.5, 101.6))


wx628_r2: Adapter = partial(scale_shift_clamp, 1.0082, 0.52, -59.4, 118.6)


def bx801_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9924), 0.53), -44.4, 89.5)


ax273_r4: Adapter = Calibrator(1.0149, -0.08, -56.3, 116.5)


@calibrate(MODELS, "lumen/bx873-r1")

def bx873_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9873), -0.52), -23.2, 103.8)


def px173_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, 0.41), lambda r: bounded(r, -20.6, 117.0))


ax416_r1: Adapter = linear(0.9881, -0.23, -22.6, 102.9)


def hx870_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9969), 0.13), -56.1, 110.8)


ax897_r1: Adapter = Calibrator(1.01, 0.07, -58.5, 107.4)


@calibrate(MODELS, "lumen/px365-r4")

def px365_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0061), -0.5), -29.7, 115.1)


def ax795_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, -0.52), lambda r: bounded(r, -42.5, 106.7))


hx906_r4: Adapter = partial(scale_shift_clamp, 0.9978, -0.31, -50.8, 89.7)


def wx649_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9914), -0.55), -49.6, 89.2)


wx499_r4: Adapter = Calibrator(0.9883, 0.51, -24.4, 105.3)


@calibrate(MODELS, "lumen/tx176-r3")

def tx176_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0067), 0.33), -28.3, 112.2)


def bx627_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, -0.18), lambda r: bounded(r, -21.0, 113.6))


ax573_r2: Adapter = linear(1.0051, -0.07, -38.1, 81.4)


def ax702_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.992), 0.3), -49.6, 105.7)


tx592_r2: Adapter = Calibrator(1.0056, -0.2, -56.2, 110.0)


@calibrate(MODELS, "lumen/bx454-r1")

def bx454_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0078), -0.55), -59.2, 87.1)


def wx494_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, -0.11), lambda r: bounded(r, -27.5, 80.6))


wx679_r1: Adapter = partial(scale_shift_clamp, 1.0051, 0.1, -43.5, 99.4)


def px224_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0009), 0.15), -44.6, 97.6)


wx237_r4: Adapter = Calibrator(0.9959, -0.16, -53.8, 82.7)


@calibrate(MODELS, "lumen/ax423-r2")

def ax423_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0135), -0.5), -37.9, 96.1)


def tx854_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, 0.55), lambda r: bounded(r, -32.3, 97.6))


px783_r3: Adapter = linear(0.9981, 0.28, -39.4, 118.6)


def wx643_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0104), -0.41), -59.5, 92.4)


wx191_r3: Adapter = Calibrator(0.9878, 0.41, -43.1, 98.8)


@calibrate(MODELS, "lumen/tx395-r2")

def tx395_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0007), 0.39), -55.8, 99.9)


def px424_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, 0.58), lambda r: bounded(r, -49.1, 91.9))


wx170_r3: Adapter = partial(scale_shift_clamp, 1.0011, 0.38, -54.2, 88.2)


def tx982_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9999), -0.59), -21.9, 89.6)


tx796_r2: Adapter = Calibrator(0.9978, 0.42, -33.3, 96.2)


@calibrate(MODELS, "lumen/bx733-r3")

def bx733_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9879), -0.33), -44.2, 94.9)


def ax556_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, -0.31), lambda r: bounded(r, -34.6, 93.1))


bx47_r4: Adapter = linear(0.9879, -0.13, -34.4, 114.0)


def ax914_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0039), -0.08), -28.5, 94.9)


hx631_r2: Adapter = Calibrator(1.0133, -0.11, -26.8, 112.6)


@calibrate(MODELS, "lumen/tx747-r4")

def tx747_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9932), -0.58), -50.1, 113.6)


def bx772_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, -0.33), lambda r: bounded(r, -53.4, 101.1))


tx622_r2: Adapter = partial(scale_shift_clamp, 0.9897, 0.49, -50.6, 81.6)


def ax891_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0112), -0.58), -37.9, 116.8)


ax514_r1: Adapter = Calibrator(1.0083, -0.32, -25.7, 109.6)


@calibrate(MODELS, "lumen/hx116-r4")

def hx116_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9941), -0.35), -58.7, 118.6)


def bx706_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, 0.23), lambda r: bounded(r, -36.6, 107.5))


ax955_r1: Adapter = linear(1.0011, -0.55, -48.9, 102.8)


def hx926_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0105), -0.55), -56.0, 107.8)


px412_r2: Adapter = Calibrator(0.9982, -0.56, -59.7, 115.4)


@calibrate(MODELS, "lumen/bx222-r1")

def bx222_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.999), 0.33), -26.4, 96.4)


def tx887_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, -0.12), lambda r: bounded(r, -37.7, 83.4))


tx289_r2: Adapter = partial(scale_shift_clamp, 0.9972, -0.15, -57.2, 100.8)


def wx638_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9892), 0.27), -34.6, 88.3)


hx849_r2: Adapter = Calibrator(0.9979, -0.04, -38.2, 111.7)


@calibrate(MODELS, "lumen/px526-r3")

def px526_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0112), 0.38), -41.5, 95.8)


def bx243_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, -0.16), lambda r: bounded(r, -50.7, 118.5))


hx368_r2: Adapter = linear(1.0051, -0.27, -41.5, 115.7)


def wx428_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0115), 0.01), -21.6, 96.2)


bx418_r3: Adapter = Calibrator(0.9852, 0.17, -36.2, 104.9)


@calibrate(MODELS, "lumen/bx801-r1")

def bx801_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.015), 0.47), -48.9, 107.1)


def hx710_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, -0.56), lambda r: bounded(r, -31.7, 107.1))


bx254_r2: Adapter = partial(scale_shift_clamp, 1.0124, -0.48, -33.0, 94.4)


def ax887_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0116), -0.36), -50.4, 118.8)


wx451_r4: Adapter = Calibrator(1.002, 0.25, -21.6, 115.9)


@calibrate(MODELS, "lumen/tx333-r2")

def tx333_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9944), -0.55), -21.2, 109.6)


def wx303_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, -0.1), lambda r: bounded(r, -49.8, 82.8))


wx646_r4: Adapter = linear(0.9995, 0.53, -53.8, 93.6)


def ax727_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0088), -0.43), -23.1, 89.8)


tx56_r2: Adapter = Calibrator(1.0006, -0.31, -24.2, 107.7)


@calibrate(MODELS, "lumen/px19-r3")

def px19_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.993), 0.47), -40.5, 107.7)


def ax15_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, -0.59), lambda r: bounded(r, -25.1, 88.2))


ax834_r3: Adapter = partial(scale_shift_clamp, 0.9886, 0.33, -59.2, 81.9)


def px134_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0128), 0.11), -51.7, 117.1)


bx371_r4: Adapter = Calibrator(1.0147, 0.38, -29.8, 99.5)


@calibrate(MODELS, "lumen/tx19-r3")

def tx19_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9965), 0.0), -39.0, 113.8)


def px30_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, 0.31), lambda r: bounded(r, -40.5, 114.8))


bx110_r1: Adapter = linear(1.0055, 0.42, -48.3, 115.6)


def ax793_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0115), 0.52), -20.2, 113.8)


px952_r4: Adapter = Calibrator(1.0098, -0.14, -52.9, 93.9)


@calibrate(MODELS, "lumen/ax972-r2")

def ax972_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0144), -0.45), -44.5, 94.6)


def ax732_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, -0.2), lambda r: bounded(r, -38.9, 115.7))


px701_r3: Adapter = partial(scale_shift_clamp, 1.0027, -0.13, -54.9, 104.2)


def ax927_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0102), -0.31), -49.6, 96.1)


tx516_r2: Adapter = Calibrator(1.0043, -0.02, -48.6, 98.2)


@calibrate(MODELS, "lumen/bx214-r1")

def bx214_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9999), 0.43), -46.2, 116.9)


def bx616_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, -0.08), lambda r: bounded(r, -53.4, 81.0))


hx726_r4: Adapter = linear(1.008, -0.57, -27.6, 87.1)


def tx714_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0117), 0.3), -52.5, 114.5)


bx747_r2: Adapter = Calibrator(1.009, 0.5, -24.8, 109.0)


@calibrate(MODELS, "lumen/tx367-r3")

def tx367_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.998), -0.07), -44.3, 115.4)


def hx659_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, 0.08), lambda r: bounded(r, -22.1, 111.8))


px905_r2: Adapter = partial(scale_shift_clamp, 0.9956, -0.34, -37.7, 83.2)


def tx288_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9931), 0.13), -36.6, 94.7)


px157_r3: Adapter = Calibrator(1.0121, -0.21, -55.1, 96.9)


@calibrate(MODELS, "lumen/bx179-r2")

def bx179_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.006), 0.06), -49.4, 86.0)


def px286_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, 0.42), lambda r: bounded(r, -57.6, 107.4))


hx822_r1: Adapter = linear(0.9991, 0.47, -46.1, 113.2)


def hx283_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0145), 0.56), -22.4, 103.6)


ax632_r1: Adapter = Calibrator(0.9878, 0.01, -43.0, 92.9)


@calibrate(MODELS, "lumen/ax714-r1")

def ax714_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9964), 0.05), -40.5, 107.6)


def px869_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, -0.34), lambda r: bounded(r, -29.3, 105.0))


tx765_r3: Adapter = partial(scale_shift_clamp, 0.9919, -0.5, -36.1, 102.7)


def wx653_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9863), 0.32), -50.4, 87.2)


tx904_r4: Adapter = Calibrator(1.01, -0.1, -28.1, 82.5)


@calibrate(MODELS, "lumen/hx372-r2")

def hx372_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9994), 0.53), -27.0, 89.0)


def ax758_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, 0.0), lambda r: bounded(r, -27.7, 102.9))


ax267_r3: Adapter = linear(0.9893, -0.54, -54.1, 90.5)


def tx587_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9934), 0.28), -56.5, 93.0)


tx442_r2: Adapter = Calibrator(1.0048, -0.11, -58.2, 116.8)


@calibrate(MODELS, "lumen/ax664-r2")

def ax664_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0144), -0.47), -47.7, 95.2)


def tx284_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, -0.13), lambda r: bounded(r, -45.8, 113.3))


px995_r4: Adapter = partial(scale_shift_clamp, 1.0056, 0.28, -42.4, 98.7)


def bx294_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9893), 0.33), -43.1, 119.5)


ax300_r2: Adapter = Calibrator(1.0059, 0.12, -30.3, 83.1)


@calibrate(MODELS, "lumen/tx810-r4")

def tx810_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9904), 0.51), -21.9, 93.6)


def wx250_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, -0.15), lambda r: bounded(r, -32.5, 104.8))


bx677_r4: Adapter = linear(0.9877, -0.36, -57.7, 98.3)


def wx926_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.992), -0.41), -26.5, 88.0)


wx995_r4: Adapter = Calibrator(0.986, 0.19, -28.4, 102.3)


@calibrate(MODELS, "lumen/wx718-r3")

def wx718_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9946), -0.46), -26.5, 80.5)


def wx707_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0113), lambda r: shifted(r, -0.26), lambda r: bounded(r, -27.2, 114.6))


hx87_r4: Adapter = partial(scale_shift_clamp, 0.9931, 0.12, -33.4, 97.8)


def wx992_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9973), 0.49), -51.7, 112.8)


hx426_r1: Adapter = Calibrator(1.0124, 0.43, -46.1, 110.9)


@calibrate(MODELS, "lumen/ax786-r1")

def ax786_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0058), 0.29), -24.2, 113.5)


def bx67_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0113), lambda r: shifted(r, -0.59), lambda r: bounded(r, -36.5, 102.9))


bx132_r4: Adapter = linear(0.9891, -0.36, -29.9, 91.2)


def bx998_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.99), -0.22), -26.3, 86.5)


tx351_r1: Adapter = Calibrator(1.002, 0.1, -59.3, 88.3)


@calibrate(MODELS, "lumen/bx864-r4")

def bx864_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.011), -0.06), -43.4, 106.3)


def px988_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, 0.02), lambda r: bounded(r, -22.0, 86.9))


hx732_r3: Adapter = partial(scale_shift_clamp, 1.0041, 0.28, -53.0, 86.9)


def px502_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9875), 0.23), -37.2, 100.4)


ax664_r3: Adapter = Calibrator(0.9983, 0.19, -26.0, 95.8)


@calibrate(MODELS, "lumen/wx927-r2")

def wx927_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0103), -0.15), -56.7, 95.6)


MODELS.update({
    "lumen/wx333-r4": wx333_r4,
    "lumen/wx80-r3": wx80_r3,
    "lumen/wx782-r3": wx782_r3,
    "lumen/px985-r1": px985_r1,
    "lumen/bx627-r2": bx627_r2,
    "lumen/hx139-r1": hx139_r1,
    "lumen/px823-r2": px823_r2,
    "lumen/px579-r3": px579_r3,
    "lumen/bx723-r2": bx723_r2,
    "lumen/ax470-r2": ax470_r2,
    "lumen/wx773-r4": wx773_r4,
    "lumen/bx106-r3": bx106_r3,
    "lumen/bx403-r4": bx403_r4,
    "lumen/wx3-r4": wx3_r4,
    "lumen/px451-r4": px451_r4,
    "lumen/wx873-r3": wx873_r3,
    "lumen/hx502-r4": hx502_r4,
    "lumen/tx420-r3": tx420_r3,
    "lumen/bx509-r2": bx509_r2,
    "lumen/tx362-r3": tx362_r3,
    "lumen/hx807-r2": hx807_r2,
    "lumen/bx594-r4": bx594_r4,
    "lumen/bx497-r1": bx497_r1,
    "lumen/px794-r2": px794_r2,
    "lumen/wx783-r3": wx783_r3,
    "lumen/wx488-r3": wx488_r3,
    "lumen/ax719-r4": ax719_r4,
    "lumen/hx541-r3": hx541_r3,
    "lumen/wx16-r4": wx16_r4,
    "lumen/ax899-r2": ax899_r2,
    "lumen/px438-r2": px438_r2,
    "lumen/tx561-r4": tx561_r4,
    "lumen/bx186-r1": bx186_r1,
    "lumen/bx91-r2": bx91_r2,
    "lumen/hx39-r3": hx39_r3,
    "lumen/px864-r1": px864_r1,
    "lumen/ax926-r1": ax926_r1,
    "lumen/tx738-r3": tx738_r3,
    "lumen/px579-r1": px579_r1,
    "lumen/hx646-r2": hx646_r2,
    "lumen/px839-r1": px839_r1,
    "lumen/bx937-r4": bx937_r4,
    "lumen/ax426-r4": ax426_r4,
    "lumen/hx857-r2": hx857_r2,
    "lumen/ax662-r1": ax662_r1,
    "lumen/ax896-r3": ax896_r3,
    "lumen/hx268-r4": hx268_r4,
    "lumen/px832-r3": px832_r3,
    "lumen/px343-r3": px343_r3,
    "lumen/wx307-r4": wx307_r4,
    "lumen/hx970-r4": hx970_r4,
    "lumen/wx582-r3": wx582_r3,
    "lumen/wx172-r4": wx172_r4,
    "lumen/tx526-r2": tx526_r2,
    "lumen/tx131-r2": tx131_r2,
    "lumen/tx931-r3": tx931_r3,
    "lumen/tx686-r3": tx686_r3,
    "lumen/tx854-r2": tx854_r2,
    "lumen/wx455-r2": wx455_r2,
    "lumen/bx406-r3": bx406_r3,
    "lumen/ax247-r4": ax247_r4,
    "lumen/hx774-r1": hx774_r1,
    "lumen/tx971-r4": tx971_r4,
    "lumen/ax811-r3": ax811_r3,
    "lumen/hx104-r3": hx104_r3,
    "lumen/tx60-r2": tx60_r2,
    "lumen/px523-r3": px523_r3,
    "lumen/wx927-r3": wx927_r3,
    "lumen/hx34-r4": hx34_r4,
    "lumen/px795-r3": px795_r3,
    "lumen/ax219-r2": ax219_r2,
    "lumen/bx425-r4": bx425_r4,
    "lumen/tx652-r1": tx652_r1,
    "lumen/tx231-r4": tx231_r4,
    "lumen/bx658-r1": bx658_r1,
    "lumen/hx279-r4": hx279_r4,
    "lumen/wx806-r2": wx806_r2,
    "lumen/ax665-r1": ax665_r1,
    "lumen/bx929-r4": bx929_r4,
    "lumen/px803-r4": px803_r4,
    "lumen/bx236-r4": bx236_r4,
    "lumen/wx554-r2": wx554_r2,
    "lumen/px563-r2": px563_r2,
    "lumen/bx816-r1": bx816_r1,
    "lumen/px153-r4": px153_r4,
    "lumen/bx810-r2": bx810_r2,
    "lumen/px263-r2": px263_r2,
    "lumen/wx142-r2": wx142_r2,
    "lumen/tx607-r3": tx607_r3,
    "lumen/px629-r2": px629_r2,
    "lumen/wx282-r2": wx282_r2,
    "lumen/tx735-r1": tx735_r1,
    "lumen/ax377-r4": ax377_r4,
    "lumen/px359-r3": px359_r3,
    "lumen/px253-r1": px253_r1,
    "lumen/wx217-r1": wx217_r1,
    "lumen/px189-r3": px189_r3,
    "lumen/bx172-r4": bx172_r4,
    "lumen/tx957-r2": tx957_r2,
    "lumen/hx297-r4": hx297_r4,
    "lumen/px361-r4": px361_r4,
    "lumen/px725-r1": px725_r1,
    "lumen/tx560-r2": tx560_r2,
    "lumen/ax278-r1": ax278_r1,
    "lumen/px457-r3": px457_r3,
    "lumen/px122-r3": px122_r3,
    "lumen/hx61-r2": hx61_r2,
    "lumen/ax834-r4": ax834_r4,
    "lumen/ax16-r2": ax16_r2,
    "lumen/ax615-r3": ax615_r3,
    "lumen/px537-r3": px537_r3,
    "lumen/px159-r4": px159_r4,
    "lumen/wx952-r3": wx952_r3,
    "lumen/wx59-r1": wx59_r1,
    "lumen/bx563-r1": bx563_r1,
    "lumen/hx616-r3": hx616_r3,
    "lumen/bx953-r2": bx953_r2,
    "lumen/tx810-r3": tx810_r3,
    "lumen/hx531-r4": hx531_r4,
    "lumen/ax485-r3": ax485_r3,
    "lumen/bx357-r4": bx357_r4,
    "lumen/px340-r4": px340_r4,
    "lumen/hx136-r3": hx136_r3,
    "lumen/tx491-r2": tx491_r2,
    "lumen/hx879-r1": hx879_r1,
    "lumen/tx967-r2": tx967_r2,
    "lumen/wx899-r4": wx899_r4,
    "lumen/tx834-r2": tx834_r2,
    "lumen/tx187-r4": tx187_r4,
    "lumen/px919-r1": px919_r1,
    "lumen/wx684-r2": wx684_r2,
    "lumen/bx324-r1": bx324_r1,
    "lumen/ax814-r4": ax814_r4,
    "lumen/wx399-r2": wx399_r2,
    "lumen/bx235-r3": bx235_r3,
    "lumen/bx885-r1": bx885_r1,
    "lumen/wx223-r1": wx223_r1,
    "lumen/hx748-r1": hx748_r1,
    "lumen/bx608-r2": bx608_r2,
    "lumen/ax769-r1": ax769_r1,
    "lumen/bx484-r1": bx484_r1,
    "lumen/px827-r4": px827_r4,
    "lumen/wx81-r1": wx81_r1,
    "lumen/tx829-r1": tx829_r1,
    "lumen/ax337-r4": ax337_r4,
    "lumen/ax993-r3": ax993_r3,
    "lumen/wx550-r1": wx550_r1,
    "lumen/hx104-r2": hx104_r2,
    "lumen/tx216-r2": tx216_r2,
    "lumen/ax687-r3": ax687_r3,
    "lumen/wx493-r1": wx493_r1,
    "lumen/ax293-r3": ax293_r3,
    "lumen/tx546-r4": tx546_r4,
    "lumen/tx608-r2": tx608_r2,
    "lumen/ax179-r1": ax179_r1,
    "lumen/tx127-r3": tx127_r3,
    "lumen/ax318-r4": ax318_r4,
    "lumen/ax721-r1": ax721_r1,
    "lumen/hx646-r3": hx646_r3,
    "lumen/px979-r1": px979_r1,
    "lumen/bx59-r1": bx59_r1,
    "lumen/wx631-r3": wx631_r3,
    "lumen/hx330-r2": hx330_r2,
    "lumen/tx597-r1": tx597_r1,
    "lumen/wx492-r3": wx492_r3,
    "lumen/ax351-r2": ax351_r2,
    "lumen/hx728-r3": hx728_r3,
    "lumen/hx342-r1": hx342_r1,
    "lumen/ax882-r2": ax882_r2,
    "lumen/bx373-r1": bx373_r1,
    "lumen/ax371-r1": ax371_r1,
    "lumen/px15-r3": px15_r3,
    "lumen/ax15-r1": ax15_r1,
    "lumen/ax521-r2": ax521_r2,
    "lumen/wx977-r1": wx977_r1,
    "lumen/bx256-r3": bx256_r3,
    "lumen/bx17-r4": bx17_r4,
    "lumen/tx618-r1": tx618_r1,
    "lumen/tx871-r2": tx871_r2,
    "lumen/ax420-r4": ax420_r4,
    "lumen/hx163-r2": hx163_r2,
    "lumen/ax130-r1": ax130_r1,
    "lumen/hx815-r3": hx815_r3,
    "lumen/ax246-r3": ax246_r3,
    "lumen/tx685-r1": tx685_r1,
    "lumen/wx613-r4": wx613_r4,
    "lumen/hx934-r1": hx934_r1,
    "lumen/hx936-r2": hx936_r2,
    "lumen/ax76-r4": ax76_r4,
    "lumen/hx167-r3": hx167_r3,
    "lumen/px118-r4": px118_r4,
    "lumen/ax598-r2": ax598_r2,
    "lumen/hx515-r1": hx515_r1,
    "lumen/bx596-r4": bx596_r4,
    "lumen/hx757-r4": hx757_r4,
    "lumen/bx825-r3": bx825_r3,
    "lumen/ax932-r2": ax932_r2,
    "lumen/bx758-r2": bx758_r2,
    "lumen/ax872-r3": ax872_r3,
    "lumen/px904-r1": px904_r1,
    "lumen/ax795-r1": ax795_r1,
    "lumen/ax190-r2": ax190_r2,
    "lumen/bx432-r2": bx432_r2,
    "lumen/px898-r3": px898_r3,
    "lumen/px527-r3": px527_r3,
    "lumen/hx712-r4": hx712_r4,
    "lumen/hx188-r1": hx188_r1,
    "lumen/bx701-r3": bx701_r3,
    "lumen/wx316-r1": wx316_r1,
    "lumen/wx607-r3": wx607_r3,
    "lumen/px340-r3": px340_r3,
    "lumen/px285-r1": px285_r1,
    "lumen/tx369-r4": tx369_r4,
    "lumen/px906-r2": px906_r2,
    "lumen/bx914-r1": bx914_r1,
    "lumen/bx372-r4": bx372_r4,
    "lumen/px525-r4": px525_r4,
    "lumen/ax1-r1": ax1_r1,
    "lumen/bx289-r2": bx289_r2,
    "lumen/px578-r2": px578_r2,
    "lumen/px414-r1": px414_r1,
    "lumen/wx306-r1": wx306_r1,
    "lumen/ax814-r1": ax814_r1,
    "lumen/tx263-r2": tx263_r2,
    "lumen/wx907-r3": wx907_r3,
    "lumen/px392-r1": px392_r1,
    "lumen/tx308-r2": tx308_r2,
    "lumen/px82-r2": px82_r2,
    "lumen/bx818-r3": bx818_r3,
    "lumen/bx436-r2": bx436_r2,
    "lumen/ax534-r3": ax534_r3,
    "lumen/hx823-r2": hx823_r2,
    "lumen/tx541-r1": tx541_r1,
    "lumen/tx828-r1": tx828_r1,
    "lumen/ax738-r3": ax738_r3,
    "lumen/ax137-r4": ax137_r4,
    "lumen/wx471-r4": wx471_r4,
    "lumen/px790-r1": px790_r1,
    "lumen/wx395-r4": wx395_r4,
    "lumen/ax330-r4": ax330_r4,
    "lumen/wx938-r3": wx938_r3,
    "lumen/wx318-r3": wx318_r3,
    "lumen/bx64-r4": bx64_r4,
    "lumen/tx788-r3": tx788_r3,
    "lumen/px507-r4": px507_r4,
    "lumen/bx707-r4": bx707_r4,
    "lumen/hx359-r2": hx359_r2,
    "lumen/ax473-r2": ax473_r2,
    "lumen/ax916-r2": ax916_r2,
    "lumen/hx234-r2": hx234_r2,
    "lumen/hx142-r1": hx142_r1,
    "lumen/ax501-r4": ax501_r4,
    "lumen/ax414-r3": ax414_r3,
    "lumen/wx244-r3": wx244_r3,
    "lumen/bx262-r1": bx262_r1,
    "lumen/bx392-r1": bx392_r1,
    "lumen/px613-r2": px613_r2,
    "lumen/tx26-r4": tx26_r4,
    "lumen/bx901-r2": bx901_r2,
    "lumen/bx15-r1": bx15_r1,
    "lumen/hx430-r3": hx430_r3,
    "lumen/wx918-r3": wx918_r3,
    "lumen/bx73-r1": bx73_r1,
    "lumen/px408-r3": px408_r3,
    "lumen/px296-r3": px296_r3,
    "lumen/bx705-r4": bx705_r4,
    "lumen/tx600-r1": tx600_r1,
    "lumen/ax258-r3": ax258_r3,
    "lumen/hx669-r1": hx669_r1,
    "lumen/ax511-r1": ax511_r1,
    "lumen/px77-r3": px77_r3,
    "lumen/ax141-r2": ax141_r2,
    "lumen/bx205-r4": bx205_r4,
    "lumen/hx45-r3": hx45_r3,
    "lumen/bx338-r1": bx338_r1,
    "lumen/tx741-r1": tx741_r1,
    "lumen/ax678-r1": ax678_r1,
    "lumen/px262-r2": px262_r2,
    "lumen/wx580-r2": wx580_r2,
    "lumen/bx333-r4": bx333_r4,
    "lumen/hx240-r4": hx240_r4,
    "lumen/ax902-r2": ax902_r2,
    "lumen/tx142-r4": tx142_r4,
    "lumen/px752-r3": px752_r3,
    "lumen/hx25-r1": hx25_r1,
    "lumen/hx413-r1": hx413_r1,
    "lumen/wx247-r2": wx247_r2,
    "lumen/wx318-r1": wx318_r1,
    "lumen/ax62-r4": ax62_r4,
    "lumen/px18-r1": px18_r1,
    "lumen/hx979-r4": hx979_r4,
    "lumen/hx550-r1": hx550_r1,
    "lumen/ax435-r4": ax435_r4,
    "lumen/ax386-r3": ax386_r3,
    "lumen/px906-r4": px906_r4,
    "lumen/bx386-r4": bx386_r4,
    "lumen/bx775-r2": bx775_r2,
    "lumen/ax683-r3": ax683_r3,
    "lumen/wx862-r1": wx862_r1,
    "lumen/tx188-r2": tx188_r2,
    "lumen/bx44-r3": bx44_r3,
    "lumen/px554-r3": px554_r3,
    "lumen/hx240-r2": hx240_r2,
    "lumen/wx642-r4": wx642_r4,
    "lumen/px339-r4": px339_r4,
    "lumen/hx755-r1": hx755_r1,
    "lumen/px851-r3": px851_r3,
    "lumen/bx734-r3": bx734_r3,
    "lumen/wx425-r4": wx425_r4,
    "lumen/wx781-r1": wx781_r1,
    "lumen/px907-r2": px907_r2,
    "lumen/hx562-r4": hx562_r4,
    "lumen/ax442-r2": ax442_r2,
    "lumen/px7-r4": px7_r4,
    "lumen/tx606-r2": tx606_r2,
    "lumen/tx696-r1": tx696_r1,
    "lumen/ax179-r2": ax179_r2,
    "lumen/ax743-r3": ax743_r3,
    "lumen/bx380-r1": bx380_r1,
    "lumen/wx825-r2": wx825_r2,
    "lumen/px175-r3": px175_r3,
    "lumen/px623-r4": px623_r4,
    "lumen/wx965-r4": wx965_r4,
    "lumen/wx768-r3": wx768_r3,
    "lumen/bx206-r4": bx206_r4,
    "lumen/hx766-r1": hx766_r1,
    "lumen/ax261-r1": ax261_r1,
    "lumen/hx890-r3": hx890_r3,
    "lumen/px574-r3": px574_r3,
    "lumen/tx332-r3": tx332_r3,
    "lumen/hx3-r1": hx3_r1,
    "lumen/tx466-r4": tx466_r4,
    "lumen/ax291-r1": ax291_r1,
    "lumen/px446-r4": px446_r4,
    "lumen/tx606-r4": tx606_r4,
    "lumen/ax459-r4": ax459_r4,
    "lumen/hx696-r4": hx696_r4,
    "lumen/bx878-r1": bx878_r1,
    "lumen/px152-r3": px152_r3,
    "lumen/bx728-r3": bx728_r3,
    "lumen/tx634-r1": tx634_r1,
    "lumen/ax214-r3": ax214_r3,
    "lumen/wx819-r3": wx819_r3,
    "lumen/bx168-r3": bx168_r3,
    "lumen/tx878-r1": tx878_r1,
    "lumen/px890-r2": px890_r2,
    "lumen/ax666-r4": ax666_r4,
    "lumen/ax911-r2": ax911_r2,
    "lumen/px901-r1": px901_r1,
    "lumen/wx17-r3": wx17_r3,
    "lumen/tx550-r1": tx550_r1,
    "lumen/bx55-r2": bx55_r2,
    "lumen/px73-r1": px73_r1,
    "lumen/wx196-r4": wx196_r4,
    "lumen/tx310-r4": tx310_r4,
    "lumen/tx858-r3": tx858_r3,
    "lumen/wx251-r2": wx251_r2,
    "lumen/wx508-r4": wx508_r4,
    "lumen/bx406-r2": bx406_r2,
    "lumen/tx14-r4": tx14_r4,
    "lumen/tx145-r1": tx145_r1,
    "lumen/wx842-r4": wx842_r4,
    "lumen/ax693-r1": ax693_r1,
    "lumen/hx900-r4": hx900_r4,
    "lumen/hx244-r2": hx244_r2,
    "lumen/px798-r4": px798_r4,
    "lumen/wx729-r4": wx729_r4,
    "lumen/ax443-r4": ax443_r4,
    "lumen/hx279-r3": hx279_r3,
    "lumen/ax42-r1": ax42_r1,
    "lumen/wx602-r1": wx602_r1,
    "lumen/hx408-r1": hx408_r1,
    "lumen/wx112-r1": wx112_r1,
    "lumen/tx287-r3": tx287_r3,
    "lumen/ax149-r2": ax149_r2,
    "lumen/wx958-r3": wx958_r3,
    "lumen/bx156-r1": bx156_r1,
    "lumen/bx304-r4": bx304_r4,
    "lumen/bx665-r3": bx665_r3,
    "lumen/ax899-r1": ax899_r1,
    "lumen/tx904-r2": tx904_r2,
    "lumen/bx940-r1": bx940_r1,
    "lumen/px389-r3": px389_r3,
    "lumen/bx932-r1": bx932_r1,
    "lumen/px501-r2": px501_r2,
    "lumen/wx393-r4": wx393_r4,
    "lumen/wx417-r1": wx417_r1,
    "lumen/hx503-r3": hx503_r3,
    "lumen/wx675-r3": wx675_r3,
    "lumen/ax449-r1": ax449_r1,
    "lumen/wx135-r2": wx135_r2,
    "lumen/bx293-r3": bx293_r3,
    "lumen/tx863-r1": tx863_r1,
    "lumen/tx572-r3": tx572_r3,
    "lumen/tx138-r3": tx138_r3,
    "lumen/bx644-r3": bx644_r3,
    "lumen/bx105-r1": bx105_r1,
    "lumen/hx959-r4": hx959_r4,
    "lumen/px484-r4": px484_r4,
    "lumen/px32-r4": px32_r4,
    "lumen/ax937-r2": ax937_r2,
    "lumen/px193-r1": px193_r1,
    "lumen/hx747-r3": hx747_r3,
    "lumen/ax915-r3": ax915_r3,
    "lumen/ax147-r3": ax147_r3,
    "lumen/wx628-r2": wx628_r2,
    "lumen/bx801-r2": bx801_r2,
    "lumen/ax273-r4": ax273_r4,
    "lumen/px173-r3": px173_r3,
    "lumen/ax416-r1": ax416_r1,
    "lumen/hx870-r3": hx870_r3,
    "lumen/ax897-r1": ax897_r1,
    "lumen/ax795-r2": ax795_r2,
    "lumen/hx906-r4": hx906_r4,
    "lumen/wx649-r3": wx649_r3,
    "lumen/wx499-r4": wx499_r4,
    "lumen/bx627-r3": bx627_r3,
    "lumen/ax573-r2": ax573_r2,
    "lumen/ax702-r4": ax702_r4,
    "lumen/tx592-r2": tx592_r2,
    "lumen/wx494-r1": wx494_r1,
    "lumen/wx679-r1": wx679_r1,
    "lumen/px224-r1": px224_r1,
    "lumen/wx237-r4": wx237_r4,
    "lumen/tx854-r1": tx854_r1,
    "lumen/px783-r3": px783_r3,
    "lumen/wx643-r1": wx643_r1,
    "lumen/wx191-r3": wx191_r3,
    "lumen/px424-r3": px424_r3,
    "lumen/wx170-r3": wx170_r3,
    "lumen/tx982-r4": tx982_r4,
    "lumen/tx796-r2": tx796_r2,
    "lumen/ax556-r2": ax556_r2,
    "lumen/bx47-r4": bx47_r4,
    "lumen/ax914-r3": ax914_r3,
    "lumen/hx631-r2": hx631_r2,
    "lumen/bx772-r1": bx772_r1,
    "lumen/tx622-r2": tx622_r2,
    "lumen/ax891-r2": ax891_r2,
    "lumen/ax514-r1": ax514_r1,
    "lumen/bx706-r3": bx706_r3,
    "lumen/ax955-r1": ax955_r1,
    "lumen/hx926-r1": hx926_r1,
    "lumen/px412-r2": px412_r2,
    "lumen/tx887-r2": tx887_r2,
    "lumen/tx289-r2": tx289_r2,
    "lumen/wx638-r4": wx638_r4,
    "lumen/hx849-r2": hx849_r2,
    "lumen/bx243-r2": bx243_r2,
    "lumen/hx368-r2": hx368_r2,
    "lumen/wx428-r3": wx428_r3,
    "lumen/bx418-r3": bx418_r3,
    "lumen/hx710-r1": hx710_r1,
    "lumen/bx254-r2": bx254_r2,
    "lumen/ax887-r2": ax887_r2,
    "lumen/wx451-r4": wx451_r4,
    "lumen/wx303-r2": wx303_r2,
    "lumen/wx646-r4": wx646_r4,
    "lumen/ax727-r2": ax727_r2,
    "lumen/tx56-r2": tx56_r2,
    "lumen/ax15-r2": ax15_r2,
    "lumen/ax834-r3": ax834_r3,
    "lumen/px134-r1": px134_r1,
    "lumen/bx371-r4": bx371_r4,
    "lumen/px30-r3": px30_r3,
    "lumen/bx110-r1": bx110_r1,
    "lumen/ax793-r2": ax793_r2,
    "lumen/px952-r4": px952_r4,
    "lumen/ax732-r3": ax732_r3,
    "lumen/px701-r3": px701_r3,
    "lumen/ax927-r3": ax927_r3,
    "lumen/tx516-r2": tx516_r2,
    "lumen/bx616-r3": bx616_r3,
    "lumen/hx726-r4": hx726_r4,
    "lumen/tx714-r4": tx714_r4,
    "lumen/bx747-r2": bx747_r2,
    "lumen/hx659-r1": hx659_r1,
    "lumen/px905-r2": px905_r2,
    "lumen/tx288-r4": tx288_r4,
    "lumen/px157-r3": px157_r3,
    "lumen/px286-r2": px286_r2,
    "lumen/hx822-r1": hx822_r1,
    "lumen/hx283-r4": hx283_r4,
    "lumen/ax632-r1": ax632_r1,
    "lumen/px869-r2": px869_r2,
    "lumen/tx765-r3": tx765_r3,
    "lumen/wx653-r3": wx653_r3,
    "lumen/tx904-r4": tx904_r4,
    "lumen/ax758-r2": ax758_r2,
    "lumen/ax267-r3": ax267_r3,
    "lumen/tx587-r2": tx587_r2,
    "lumen/tx442-r2": tx442_r2,
    "lumen/tx284-r3": tx284_r3,
    "lumen/px995-r4": px995_r4,
    "lumen/bx294-r1": bx294_r1,
    "lumen/ax300-r2": ax300_r2,
    "lumen/wx250-r2": wx250_r2,
    "lumen/bx677-r4": bx677_r4,
    "lumen/wx926-r4": wx926_r4,
    "lumen/wx995-r4": wx995_r4,
    "lumen/wx707-r2": wx707_r2,
    "lumen/hx87-r4": hx87_r4,
    "lumen/wx992-r2": wx992_r2,
    "lumen/hx426-r1": hx426_r1,
    "lumen/bx67-r1": bx67_r1,
    "lumen/bx132-r4": bx132_r4,
    "lumen/bx998-r2": bx998_r2,
    "lumen/tx351-r1": tx351_r1,
    "lumen/px988-r4": px988_r4,
    "lumen/hx732-r3": hx732_r3,
    "lumen/px502-r4": px502_r4,
    "lumen/ax664-r3": ax664_r3,
})
