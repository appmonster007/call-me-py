"""Calibration adapters for Delta sensors.

Each adapter applies the vendor's gain and offset, then clamps the value to the range the
sensor is specified for. Models are looked up by ``"delta/<model>"``.
"""
from __future__ import annotations

from functools import partial

from ...core import pipe
from ...models import Reading
from ..helpers import Adapter, Calibrator, bounded, calibrate, linear, scale_shift_clamp, scaled, shifted

MODELS: dict[str, Adapter] = {}


def wx637_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, -0.12), lambda r: bounded(r, -34.6, 112.3))


hx427_r4: Adapter = linear(0.9895, 0.49, -55.7, 90.4)


def ax412_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9919), 0.57), -27.1, 117.8)


tx413_r3: Adapter = Calibrator(0.9865, 0.13, -28.8, 110.5)


@calibrate(MODELS, "delta/tx662-r3")

def tx662_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0083), -0.36), -58.3, 115.3)


def ax120_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, 0.15), lambda r: bounded(r, -42.8, 94.0))


wx742_r4: Adapter = partial(scale_shift_clamp, 0.9978, -0.1, -49.0, 101.3)


def px690_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9889), -0.48), -54.0, 119.5)


bx196_r4: Adapter = Calibrator(1.0123, -0.06, -51.4, 91.0)


@calibrate(MODELS, "delta/ax947-r3")

def ax947_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0036), -0.31), -55.4, 110.6)


def bx643_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, -0.39), lambda r: bounded(r, -21.5, 107.9))


hx531_r1: Adapter = linear(0.9905, -0.47, -28.8, 92.1)


def hx628_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0116), 0.06), -54.5, 97.0)


hx944_r3: Adapter = Calibrator(0.9971, 0.15, -33.4, 119.4)


@calibrate(MODELS, "delta/px559-r3")

def px559_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9927), -0.12), -42.8, 99.7)


def wx286_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, -0.11), lambda r: bounded(r, -27.3, 101.4))


px920_r3: Adapter = partial(scale_shift_clamp, 1.0086, -0.58, -26.5, 115.8)


def ax302_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9892), 0.04), -34.8, 84.0)


ax33_r3: Adapter = Calibrator(0.9935, 0.46, -45.8, 106.9)


@calibrate(MODELS, "delta/tx333-r1")

def tx333_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0033), -0.12), -36.9, 86.5)


def tx839_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, -0.09), lambda r: bounded(r, -59.6, 89.6))


wx478_r3: Adapter = linear(0.99, 0.39, -47.3, 104.9)


def px408_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9902), -0.11), -34.8, 92.0)


px391_r1: Adapter = Calibrator(0.9976, 0.02, -57.2, 95.1)


@calibrate(MODELS, "delta/tx136-r4")

def tx136_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0141), -0.57), -29.8, 119.2)


def wx565_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, -0.15), lambda r: bounded(r, -38.1, 97.7))


hx430_r3: Adapter = partial(scale_shift_clamp, 0.9896, -0.28, -45.9, 106.4)


def px333_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0069), 0.44), -40.0, 116.3)


bx149_r3: Adapter = Calibrator(0.9964, 0.15, -49.1, 109.8)


@calibrate(MODELS, "delta/hx151-r3")

def hx151_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9893), -0.26), -43.9, 119.7)


def ax863_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, 0.3), lambda r: bounded(r, -55.1, 87.9))


hx18_r2: Adapter = linear(0.9875, 0.27, -31.0, 101.5)


def bx457_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0051), -0.55), -24.1, 102.4)


px25_r2: Adapter = Calibrator(0.9982, -0.4, -55.5, 119.8)


@calibrate(MODELS, "delta/wx934-r2")

def wx934_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0134), 0.1), -50.8, 90.0)


def ax379_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, -0.21), lambda r: bounded(r, -44.9, 114.8))


px762_r3: Adapter = partial(scale_shift_clamp, 0.9875, -0.59, -55.0, 88.0)


def px859_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0085), -0.11), -23.1, 118.4)


hx875_r3: Adapter = Calibrator(0.993, 0.49, -20.8, 90.5)


@calibrate(MODELS, "delta/ax573-r4")

def ax573_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9974), 0.13), -30.2, 116.3)


def bx323_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, 0.53), lambda r: bounded(r, -20.2, 99.1))


ax430_r3: Adapter = linear(1.0008, 0.45, -26.4, 93.7)


def ax796_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9935), 0.0), -42.6, 86.9)


ax716_r3: Adapter = Calibrator(1.0004, 0.27, -51.5, 111.3)


@calibrate(MODELS, "delta/ax851-r1")

def ax851_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9996), 0.22), -57.3, 110.9)


def px11_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, -0.31), lambda r: bounded(r, -52.3, 87.2))


ax80_r1: Adapter = partial(scale_shift_clamp, 1.0036, -0.02, -30.1, 107.8)


def bx281_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0002), -0.06), -44.8, 118.3)


bx96_r3: Adapter = Calibrator(1.0071, -0.49, -31.5, 83.6)


@calibrate(MODELS, "delta/ax958-r1")

def ax958_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9888), 0.02), -38.1, 117.1)


def wx456_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, 0.07), lambda r: bounded(r, -51.7, 111.5))


ax950_r3: Adapter = linear(1.0061, -0.42, -40.9, 99.5)


def hx776_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0057), 0.02), -33.5, 104.6)


bx831_r3: Adapter = Calibrator(1.0065, -0.2, -26.3, 107.4)


@calibrate(MODELS, "delta/wx137-r1")

def wx137_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0053), 0.35), -27.1, 111.8)


def wx544_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, 0.32), lambda r: bounded(r, -30.7, 109.1))


bx497_r3: Adapter = partial(scale_shift_clamp, 1.0108, -0.03, -37.1, 114.4)


def px375_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9961), 0.35), -46.1, 90.5)


ax879_r2: Adapter = Calibrator(1.0114, -0.58, -33.5, 82.5)


@calibrate(MODELS, "delta/ax545-r3")

def ax545_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0135), 0.37), -23.8, 81.3)


def ax984_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, 0.5), lambda r: bounded(r, -24.2, 116.4))


wx587_r1: Adapter = linear(1.0013, -0.04, -21.7, 96.9)


def ax157_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.008), 0.19), -57.9, 111.6)


tx499_r4: Adapter = Calibrator(0.9898, 0.07, -24.4, 81.5)


@calibrate(MODELS, "delta/bx328-r3")

def bx328_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0046), -0.08), -51.2, 84.4)


def ax526_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, 0.32), lambda r: bounded(r, -30.6, 103.7))


ax700_r3: Adapter = partial(scale_shift_clamp, 1.0021, 0.21, -26.5, 85.2)


def px233_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0058), -0.07), -20.6, 98.2)


px291_r3: Adapter = Calibrator(1.0034, 0.18, -28.8, 112.1)


@calibrate(MODELS, "delta/wx38-r3")

def wx38_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0043), 0.32), -20.0, 95.2)


def px561_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, 0.44), lambda r: bounded(r, -49.3, 84.8))


ax430_r2: Adapter = linear(1.0004, -0.52, -39.9, 110.2)


def px999_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9906), 0.46), -25.0, 107.1)


bx85_r4: Adapter = Calibrator(1.011, 0.35, -35.3, 106.5)


@calibrate(MODELS, "delta/hx386-r1")

def hx386_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0055), -0.37), -29.7, 82.9)


def tx233_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.35), lambda r: bounded(r, -43.7, 80.2))


ax721_r1: Adapter = partial(scale_shift_clamp, 0.9951, 0.55, -30.9, 82.7)


def wx412_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9946), 0.04), -21.6, 117.8)


hx157_r2: Adapter = Calibrator(1.0047, -0.42, -56.5, 116.0)


@calibrate(MODELS, "delta/tx173-r1")

def tx173_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.002), 0.19), -47.1, 119.6)


def bx701_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.08), lambda r: bounded(r, -41.0, 81.6))


ax272_r4: Adapter = linear(1.0064, 0.37, -24.3, 118.7)


def ax912_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0083), -0.56), -24.7, 113.2)


tx235_r4: Adapter = Calibrator(0.996, -0.07, -24.6, 99.2)


@calibrate(MODELS, "delta/ax78-r4")

def ax78_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9972), 0.02), -35.7, 117.3)


def hx153_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, 0.6), lambda r: bounded(r, -49.1, 102.7))


wx957_r4: Adapter = partial(scale_shift_clamp, 0.9956, 0.57, -42.2, 87.0)


def px105_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0103), 0.54), -38.0, 114.8)


hx234_r2: Adapter = Calibrator(1.0106, -0.02, -23.3, 100.0)


@calibrate(MODELS, "delta/wx12-r2")

def wx12_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0048), 0.53), -27.7, 82.9)


def px880_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, 0.17), lambda r: bounded(r, -51.9, 88.7))


hx813_r4: Adapter = linear(0.9953, 0.2, -46.5, 82.7)


def ax198_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9944), -0.46), -35.7, 105.0)


px756_r2: Adapter = Calibrator(1.0094, 0.1, -39.1, 99.4)


@calibrate(MODELS, "delta/tx15-r4")

def tx15_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.999), 0.59), -32.9, 118.2)


def tx769_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.33), lambda r: bounded(r, -30.7, 116.1))


ax610_r1: Adapter = partial(scale_shift_clamp, 1.0087, -0.47, -47.8, 107.0)


def px36_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0088), -0.08), -59.8, 102.9)


hx73_r3: Adapter = Calibrator(0.9908, -0.15, -59.6, 114.8)


@calibrate(MODELS, "delta/wx982-r1")

def wx982_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9917), -0.31), -44.5, 82.6)


def tx139_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.18), lambda r: bounded(r, -31.6, 92.0))


px650_r4: Adapter = linear(1.0112, 0.54, -21.1, 82.3)


def wx215_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0007), -0.26), -29.1, 104.7)


wx978_r1: Adapter = Calibrator(1.0115, 0.2, -23.6, 83.5)


@calibrate(MODELS, "delta/ax751-r3")

def ax751_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0132), 0.43), -21.7, 80.7)


def hx393_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0075), lambda r: shifted(r, 0.4), lambda r: bounded(r, -37.1, 86.9))


px632_r3: Adapter = partial(scale_shift_clamp, 0.9864, -0.54, -30.7, 117.2)


def hx224_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.014), -0.43), -21.3, 93.6)


tx507_r1: Adapter = Calibrator(1.0047, -0.44, -45.9, 112.3)


@calibrate(MODELS, "delta/tx362-r2")

def tx362_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0124), -0.54), -57.2, 96.1)


def ax327_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.01), lambda r: bounded(r, -41.5, 110.4))


hx112_r2: Adapter = linear(1.0037, -0.12, -55.2, 111.1)


def wx737_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0123), -0.27), -40.2, 91.7)


hx339_r1: Adapter = Calibrator(0.9901, -0.08, -54.0, 118.6)


@calibrate(MODELS, "delta/tx269-r4")

def tx269_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9975), 0.59), -26.1, 93.2)


def bx797_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, 0.25), lambda r: bounded(r, -59.5, 108.5))


hx666_r1: Adapter = partial(scale_shift_clamp, 0.999, 0.56, -52.9, 115.6)


def ax398_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9989), -0.2), -22.8, 114.5)


px405_r3: Adapter = Calibrator(0.9908, 0.12, -34.2, 85.3)


@calibrate(MODELS, "delta/ax283-r2")

def ax283_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9879), 0.55), -59.9, 104.7)


def wx720_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, 0.08), lambda r: bounded(r, -48.8, 91.7))


wx743_r4: Adapter = linear(0.9988, 0.1, -28.7, 92.6)


def tx634_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0007), 0.51), -29.5, 119.4)


tx25_r1: Adapter = Calibrator(1.0029, 0.5, -30.1, 119.4)


@calibrate(MODELS, "delta/ax853-r3")

def ax853_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0068), -0.27), -23.4, 89.3)


def ax587_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, 0.15), lambda r: bounded(r, -59.2, 116.1))


tx845_r1: Adapter = partial(scale_shift_clamp, 1.0009, -0.34, -44.7, 99.8)


def bx155_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0), -0.18), -56.0, 99.2)


bx6_r2: Adapter = Calibrator(0.9947, -0.5, -25.8, 94.2)


@calibrate(MODELS, "delta/tx185-r3")

def tx185_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.014), -0.04), -58.3, 90.9)


def wx3_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.48), lambda r: bounded(r, -32.0, 96.5))


hx283_r4: Adapter = linear(1.0132, 0.11, -58.1, 96.7)


def tx682_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9986), -0.6), -28.5, 95.5)


hx836_r1: Adapter = Calibrator(0.9917, 0.03, -58.6, 99.1)


@calibrate(MODELS, "delta/tx409-r1")

def tx409_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0088), 0.23), -31.9, 92.7)


def tx912_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, -0.23), lambda r: bounded(r, -39.1, 96.5))


wx318_r1: Adapter = partial(scale_shift_clamp, 1.0069, -0.17, -24.2, 86.3)


def px208_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0019), -0.29), -37.7, 89.0)


wx857_r2: Adapter = Calibrator(0.9978, 0.02, -41.4, 88.9)


@calibrate(MODELS, "delta/ax339-r3")

def ax339_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0108), -0.03), -37.5, 118.2)


def ax879_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, -0.28), lambda r: bounded(r, -43.7, 94.4))


tx943_r2: Adapter = linear(1.0086, -0.14, -32.8, 96.9)


def px503_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9986), 0.14), -54.0, 93.3)


bx836_r2: Adapter = Calibrator(0.9957, 0.13, -20.4, 87.7)


@calibrate(MODELS, "delta/bx551-r1")

def bx551_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0116), -0.3), -51.9, 89.0)


def ax508_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, -0.29), lambda r: bounded(r, -48.0, 89.2))


px717_r3: Adapter = partial(scale_shift_clamp, 0.9871, 0.23, -27.8, 97.3)


def wx114_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.99), -0.35), -51.8, 112.1)


bx526_r3: Adapter = Calibrator(0.9993, -0.24, -58.3, 104.1)


@calibrate(MODELS, "delta/px135-r3")

def px135_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9925), 0.44), -37.7, 109.7)


def wx963_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.18), lambda r: bounded(r, -28.7, 109.6))


wx490_r2: Adapter = linear(1.0131, -0.5, -49.7, 109.5)


def ax583_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9956), 0.28), -48.9, 117.9)


hx262_r4: Adapter = Calibrator(1.0093, -0.21, -40.9, 93.4)


@calibrate(MODELS, "delta/ax766-r3")

def ax766_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9946), -0.19), -30.9, 96.6)


def bx983_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, -0.42), lambda r: bounded(r, -59.1, 81.8))


wx960_r4: Adapter = partial(scale_shift_clamp, 1.0048, -0.48, -21.3, 83.5)


def hx226_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0104), 0.24), -55.9, 82.6)


bx911_r3: Adapter = Calibrator(0.9857, -0.33, -43.0, 107.4)


@calibrate(MODELS, "delta/hx816-r3")

def hx816_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.998), 0.47), -53.4, 91.8)


def tx577_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, 0.02), lambda r: bounded(r, -45.4, 116.6))


tx413_r2: Adapter = linear(1.0029, 0.23, -53.9, 106.0)


def ax70_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9882), 0.24), -25.4, 88.9)


ax181_r4: Adapter = Calibrator(0.9866, -0.24, -34.8, 100.0)


@calibrate(MODELS, "delta/wx80-r2")

def wx80_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0137), 0.1), -54.9, 90.8)


def hx876_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, 0.12), lambda r: bounded(r, -32.5, 82.4))


ax36_r2: Adapter = partial(scale_shift_clamp, 1.0064, 0.15, -39.9, 96.2)


def bx288_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0105), 0.56), -28.3, 100.0)


tx914_r1: Adapter = Calibrator(1.005, 0.11, -25.0, 95.5)


@calibrate(MODELS, "delta/tx566-r3")

def tx566_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.987), 0.12), -28.6, 94.3)


def hx306_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, -0.0), lambda r: bounded(r, -39.5, 114.9))


hx278_r3: Adapter = linear(1.0013, 0.5, -29.2, 109.8)


def ax167_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0099), -0.17), -49.5, 109.1)


ax911_r4: Adapter = Calibrator(1.0087, -0.17, -59.4, 82.1)


@calibrate(MODELS, "delta/bx372-r3")

def bx372_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9853), -0.59), -24.2, 113.2)


def px553_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, 0.08), lambda r: bounded(r, -47.5, 81.5))


ax852_r1: Adapter = partial(scale_shift_clamp, 1.0073, -0.09, -55.0, 115.1)


def px870_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.989), -0.22), -28.7, 105.0)


tx469_r1: Adapter = Calibrator(0.9912, 0.26, -39.8, 94.6)


@calibrate(MODELS, "delta/bx670-r3")

def bx670_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.993), 0.58), -26.9, 114.0)


def bx478_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, 0.43), lambda r: bounded(r, -49.9, 105.3))


tx418_r2: Adapter = linear(0.9956, 0.28, -25.7, 103.8)


def ax439_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0133), 0.4), -20.4, 102.1)


px259_r3: Adapter = Calibrator(0.9957, -0.39, -47.6, 116.6)


@calibrate(MODELS, "delta/px926-r2")

def px926_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9907), 0.54), -38.8, 107.0)


def wx686_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, -0.07), lambda r: bounded(r, -20.9, 83.9))


px222_r3: Adapter = partial(scale_shift_clamp, 1.0087, 0.46, -31.1, 86.5)


def hx203_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9993), 0.42), -54.6, 115.9)


hx133_r4: Adapter = Calibrator(0.9916, 0.31, -37.9, 99.8)


@calibrate(MODELS, "delta/hx693-r2")

def hx693_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9986), 0.01), -27.4, 115.1)


def wx932_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, -0.56), lambda r: bounded(r, -53.4, 105.1))


wx956_r1: Adapter = linear(1.0054, 0.25, -40.8, 101.4)


def hx297_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9929), -0.09), -48.4, 116.1)


ax497_r3: Adapter = Calibrator(0.9852, -0.36, -40.6, 94.4)


@calibrate(MODELS, "delta/hx119-r4")

def hx119_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0143), 0.28), -24.9, 98.5)


def wx248_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, 0.46), lambda r: bounded(r, -36.8, 109.5))


px566_r1: Adapter = partial(scale_shift_clamp, 1.0103, -0.07, -39.3, 108.7)


def ax750_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9901), -0.19), -50.1, 83.2)


tx368_r3: Adapter = Calibrator(1.0072, -0.39, -40.9, 118.1)


@calibrate(MODELS, "delta/bx29-r4")

def bx29_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0095), 0.5), -53.0, 97.8)


def hx403_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.02), lambda r: bounded(r, -55.7, 115.1))


bx915_r1: Adapter = linear(0.9871, -0.16, -44.9, 90.5)


def ax228_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9906), -0.47), -52.7, 90.6)


px281_r3: Adapter = Calibrator(0.9895, 0.22, -21.3, 88.9)


@calibrate(MODELS, "delta/tx14-r1")

def tx14_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.014), 0.16), -50.9, 119.4)


def hx735_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, 0.3), lambda r: bounded(r, -37.2, 88.6))


bx41_r2: Adapter = partial(scale_shift_clamp, 1.006, 0.52, -41.2, 116.2)


def ax220_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9994), 0.37), -42.9, 109.5)


tx588_r4: Adapter = Calibrator(0.9913, -0.06, -25.4, 89.4)


@calibrate(MODELS, "delta/bx995-r4")

def bx995_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9983), 0.06), -41.9, 101.3)


def bx652_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.47), lambda r: bounded(r, -21.1, 86.4))


tx531_r1: Adapter = linear(1.0127, -0.54, -48.8, 84.0)


def wx602_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.01), 0.39), -37.2, 113.7)


ax201_r1: Adapter = Calibrator(0.9892, 0.48, -40.3, 102.8)


@calibrate(MODELS, "delta/ax488-r1")

def ax488_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0119), 0.19), -26.4, 92.4)


def ax314_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, -0.1), lambda r: bounded(r, -25.9, 92.5))


wx636_r2: Adapter = partial(scale_shift_clamp, 0.993, -0.59, -21.4, 81.4)


def ax325_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0057), 0.13), -58.2, 115.5)


hx475_r3: Adapter = Calibrator(1.0124, 0.15, -32.9, 100.0)


@calibrate(MODELS, "delta/px782-r3")

def px782_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0092), -0.12), -42.2, 90.8)


def bx339_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, -0.4), lambda r: bounded(r, -37.1, 85.4))


px99_r3: Adapter = linear(1.0083, 0.01, -39.8, 113.2)


def wx670_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.988), -0.49), -28.2, 117.9)


ax614_r2: Adapter = Calibrator(1.0008, 0.46, -36.1, 100.8)


@calibrate(MODELS, "delta/bx661-r2")

def bx661_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9948), -0.25), -20.0, 82.4)


def ax884_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, -0.25), lambda r: bounded(r, -29.4, 100.0))


hx572_r1: Adapter = partial(scale_shift_clamp, 1.0118, 0.36, -39.3, 94.0)


def px541_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0041), -0.1), -58.3, 86.7)


ax546_r4: Adapter = Calibrator(1.0102, -0.16, -23.3, 91.5)


@calibrate(MODELS, "delta/ax841-r1")

def ax841_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0089), 0.03), -40.7, 118.2)


def ax627_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, -0.25), lambda r: bounded(r, -36.0, 100.4))


wx134_r2: Adapter = linear(1.006, 0.52, -54.1, 115.8)


def ax786_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0092), -0.34), -46.9, 100.8)


px330_r4: Adapter = Calibrator(1.0149, -0.01, -22.5, 89.8)


@calibrate(MODELS, "delta/tx39-r4")

def tx39_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0052), 0.26), -37.9, 113.6)


def hx23_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.985), lambda r: shifted(r, 0.31), lambda r: bounded(r, -30.4, 113.9))


bx813_r2: Adapter = partial(scale_shift_clamp, 1.0019, -0.24, -32.1, 106.9)


def px211_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9937), -0.04), -40.8, 113.0)


px631_r2: Adapter = Calibrator(0.9951, 0.03, -55.4, 88.8)


@calibrate(MODELS, "delta/ax558-r3")

def ax558_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9939), 0.26), -55.4, 110.2)


def hx215_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, -0.47), lambda r: bounded(r, -24.1, 104.1))


tx113_r4: Adapter = linear(1.0114, 0.42, -59.3, 88.4)


def px62_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0138), 0.38), -37.9, 94.0)


tx766_r3: Adapter = Calibrator(0.9894, -0.59, -55.6, 97.6)


@calibrate(MODELS, "delta/tx512-r4")

def tx512_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.988), -0.5), -26.7, 102.7)


def ax463_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.14), lambda r: bounded(r, -46.4, 97.6))


px713_r4: Adapter = partial(scale_shift_clamp, 0.9917, 0.12, -38.0, 91.2)


def px928_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.01), 0.03), -59.4, 91.3)


ax715_r4: Adapter = Calibrator(0.9885, -0.52, -39.1, 87.1)


@calibrate(MODELS, "delta/ax742-r3")

def ax742_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0114), 0.11), -60.0, 83.1)


def tx361_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, -0.44), lambda r: bounded(r, -48.8, 119.0))


bx852_r2: Adapter = linear(1.0148, -0.48, -21.1, 104.7)


def px349_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0056), -0.55), -23.3, 111.1)


px188_r2: Adapter = Calibrator(0.9916, 0.02, -47.5, 96.7)


@calibrate(MODELS, "delta/bx15-r2")

def bx15_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0048), -0.2), -43.1, 97.4)


def bx74_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, -0.36), lambda r: bounded(r, -20.7, 93.8))


bx907_r2: Adapter = partial(scale_shift_clamp, 0.9987, -0.14, -56.5, 102.4)


def tx870_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9885), -0.55), -59.2, 110.2)


tx290_r1: Adapter = Calibrator(1.0101, 0.58, -53.6, 90.8)


@calibrate(MODELS, "delta/wx88-r4")

def wx88_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9855), 0.29), -36.2, 116.3)


def tx989_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, 0.43), lambda r: bounded(r, -25.3, 104.8))


tx755_r4: Adapter = linear(0.9865, -0.27, -49.2, 87.8)


def ax927_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9969), -0.32), -24.1, 85.3)


tx306_r1: Adapter = Calibrator(0.9922, -0.01, -40.6, 115.2)


@calibrate(MODELS, "delta/tx116-r1")

def tx116_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9877), -0.22), -28.2, 88.5)


def bx42_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, -0.21), lambda r: bounded(r, -42.6, 118.1))


wx939_r4: Adapter = partial(scale_shift_clamp, 1.0126, 0.57, -22.2, 109.8)


def hx290_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9919), 0.35), -50.6, 109.3)


wx423_r4: Adapter = Calibrator(0.9997, 0.38, -32.5, 113.5)


@calibrate(MODELS, "delta/bx706-r2")

def bx706_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9906), -0.12), -37.0, 118.2)


def bx980_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, -0.0), lambda r: bounded(r, -25.1, 115.5))


px248_r3: Adapter = linear(1.0124, -0.53, -25.7, 100.3)


def px865_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.01), -0.51), -32.6, 102.3)


ax762_r3: Adapter = Calibrator(1.0102, -0.06, -21.1, 92.4)


@calibrate(MODELS, "delta/wx167-r1")

def wx167_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9894), 0.27), -32.2, 98.1)


def px301_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, -0.56), lambda r: bounded(r, -38.1, 106.3))


wx213_r4: Adapter = partial(scale_shift_clamp, 1.005, 0.11, -29.7, 85.2)


def tx115_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9855), 0.21), -47.6, 98.0)


px494_r2: Adapter = Calibrator(0.987, -0.1, -25.1, 90.1)


@calibrate(MODELS, "delta/ax124-r1")

def ax124_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0055), 0.13), -34.7, 106.9)


def wx1_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, 0.03), lambda r: bounded(r, -47.5, 102.4))


wx594_r3: Adapter = linear(0.9914, -0.52, -20.9, 94.4)


def wx375_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0065), 0.06), -49.4, 119.4)


wx971_r2: Adapter = Calibrator(0.9866, -0.15, -24.4, 88.0)


@calibrate(MODELS, "delta/hx842-r4")

def hx842_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9877), -0.05), -23.8, 80.4)


def tx22_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, -0.48), lambda r: bounded(r, -25.6, 112.5))


hx113_r3: Adapter = partial(scale_shift_clamp, 1.0142, -0.56, -39.6, 112.7)


def ax903_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0133), -0.38), -23.4, 111.1)


hx215_r3: Adapter = Calibrator(0.9963, 0.2, -59.6, 92.7)


@calibrate(MODELS, "delta/bx558-r1")

def bx558_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.997), 0.04), -54.9, 114.1)


def ax216_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.55), lambda r: bounded(r, -25.4, 95.7))


wx279_r1: Adapter = linear(1.0008, 0.5, -36.7, 82.1)


def tx61_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9991), 0.23), -44.8, 82.2)


wx5_r2: Adapter = Calibrator(1.0068, 0.2, -33.6, 81.6)


@calibrate(MODELS, "delta/px662-r4")

def px662_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.011), 0.01), -23.8, 106.0)


def bx378_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, -0.24), lambda r: bounded(r, -49.1, 107.0))


px555_r3: Adapter = partial(scale_shift_clamp, 1.0125, -0.25, -46.3, 117.6)


def bx900_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0052), 0.15), -46.7, 93.2)


wx701_r4: Adapter = Calibrator(0.9898, -0.43, -59.9, 108.7)


@calibrate(MODELS, "delta/hx672-r3")

def hx672_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0104), -0.0), -20.7, 102.1)


def tx656_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.994), lambda r: shifted(r, -0.49), lambda r: bounded(r, -49.1, 103.2))


px436_r4: Adapter = linear(1.0146, -0.03, -47.6, 81.4)


def hx914_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0068), -0.32), -26.1, 100.4)


px115_r2: Adapter = Calibrator(1.0118, 0.29, -21.8, 106.4)


@calibrate(MODELS, "delta/hx662-r2")

def hx662_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9963), -0.38), -20.0, 110.2)


def wx354_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, 0.5), lambda r: bounded(r, -48.6, 109.6))


tx487_r4: Adapter = partial(scale_shift_clamp, 1.0015, 0.32, -50.2, 117.1)


def px852_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0071), 0.19), -41.0, 88.7)


ax188_r3: Adapter = Calibrator(0.9957, -0.44, -57.9, 91.2)


@calibrate(MODELS, "delta/wx21-r1")

def wx21_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0025), 0.12), -27.3, 87.6)


def hx890_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, 0.54), lambda r: bounded(r, -55.4, 92.7))


bx443_r2: Adapter = linear(1.0009, 0.38, -39.2, 110.6)


def tx730_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0039), -0.37), -41.4, 87.5)


tx939_r1: Adapter = Calibrator(0.9946, -0.13, -42.2, 93.0)


@calibrate(MODELS, "delta/bx721-r3")

def bx721_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0091), -0.11), -49.2, 85.5)


def bx518_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, -0.44), lambda r: bounded(r, -23.5, 105.7))


tx871_r1: Adapter = partial(scale_shift_clamp, 0.991, 0.59, -41.5, 91.5)


def hx348_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.004), -0.26), -59.7, 105.9)


bx134_r2: Adapter = Calibrator(1.0078, 0.28, -46.4, 118.5)


@calibrate(MODELS, "delta/hx552-r2")

def hx552_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9981), 0.34), -38.3, 105.0)


def hx625_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, -0.48), lambda r: bounded(r, -59.9, 81.8))


hx579_r3: Adapter = linear(0.9887, -0.34, -23.0, 96.5)


def tx505_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9931), -0.28), -35.4, 106.9)


hx478_r1: Adapter = Calibrator(0.9966, 0.3, -58.4, 112.3)


@calibrate(MODELS, "delta/ax209-r2")

def ax209_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.006), 0.52), -38.4, 94.1)


def px973_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, -0.43), lambda r: bounded(r, -44.2, 117.4))


ax775_r1: Adapter = partial(scale_shift_clamp, 1.0045, 0.04, -58.9, 106.3)


def hx930_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.989), -0.13), -54.3, 90.1)


bx406_r2: Adapter = Calibrator(0.9853, -0.24, -58.4, 82.9)


@calibrate(MODELS, "delta/px669-r4")

def px669_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9929), 0.04), -53.4, 98.1)


def px229_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0024), lambda r: shifted(r, -0.08), lambda r: bounded(r, -47.8, 99.2))


bx43_r3: Adapter = linear(1.004, 0.06, -55.8, 105.8)


def tx879_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9987), 0.06), -48.7, 115.1)


wx678_r3: Adapter = Calibrator(0.9957, 0.58, -28.6, 117.6)


@calibrate(MODELS, "delta/bx536-r1")

def bx536_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0035), -0.19), -54.1, 88.8)


def tx189_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, -0.19), lambda r: bounded(r, -59.9, 112.2))


bx751_r2: Adapter = partial(scale_shift_clamp, 0.9969, -0.24, -24.0, 101.4)


def tx98_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0104), -0.6), -32.8, 101.7)


ax103_r1: Adapter = Calibrator(0.9861, -0.02, -26.1, 115.8)


@calibrate(MODELS, "delta/hx619-r4")

def hx619_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9928), -0.13), -40.4, 114.9)


def px19_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, 0.25), lambda r: bounded(r, -48.5, 101.8))


tx408_r4: Adapter = linear(1.0111, 0.13, -48.4, 104.1)


def tx168_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0043), -0.36), -40.7, 105.1)


bx253_r3: Adapter = Calibrator(0.9912, 0.38, -37.7, 108.7)


@calibrate(MODELS, "delta/ax528-r4")

def ax528_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.998), 0.2), -25.4, 102.9)


def px591_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, -0.57), lambda r: bounded(r, -59.7, 117.5))


bx183_r2: Adapter = partial(scale_shift_clamp, 0.9913, 0.5, -24.3, 82.0)


def tx599_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9868), 0.58), -27.7, 106.0)


wx452_r3: Adapter = Calibrator(1.0016, -0.37, -53.4, 98.9)


@calibrate(MODELS, "delta/ax980-r3")

def ax980_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9901), 0.31), -53.1, 89.0)


def wx318_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, 0.53), lambda r: bounded(r, -58.5, 83.3))


px514_r4: Adapter = linear(1.0088, -0.48, -22.6, 118.6)


def px216_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9953), 0.23), -22.2, 99.3)


ax995_r3: Adapter = Calibrator(1.0028, -0.52, -41.5, 111.7)


@calibrate(MODELS, "delta/wx271-r1")

def wx271_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9932), 0.3), -35.5, 91.9)


def tx869_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, -0.24), lambda r: bounded(r, -48.7, 104.7))


ax232_r3: Adapter = partial(scale_shift_clamp, 1.0124, 0.05, -29.6, 107.7)


def wx596_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0056), -0.18), -50.6, 98.1)


bx928_r3: Adapter = Calibrator(0.9947, -0.2, -55.9, 93.9)


@calibrate(MODELS, "delta/hx207-r3")

def hx207_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9861), 0.25), -23.2, 92.1)


def wx931_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9905), lambda r: shifted(r, -0.24), lambda r: bounded(r, -38.7, 111.3))


tx849_r2: Adapter = linear(0.9865, -0.02, -27.8, 117.5)


def bx438_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9859), -0.35), -21.4, 103.6)


bx881_r1: Adapter = Calibrator(0.9932, 0.05, -23.8, 84.6)


@calibrate(MODELS, "delta/hx967-r1")

def hx967_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0071), -0.51), -56.6, 86.4)


def hx422_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, -0.35), lambda r: bounded(r, -25.8, 83.1))


ax549_r4: Adapter = partial(scale_shift_clamp, 1.0, 0.11, -25.9, 106.2)


def ax661_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9872), -0.04), -20.9, 86.0)


tx219_r1: Adapter = Calibrator(1.0085, -0.36, -37.5, 115.0)


@calibrate(MODELS, "delta/px582-r1")

def px582_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9987), -0.52), -38.5, 113.9)


def tx498_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0032), lambda r: shifted(r, -0.45), lambda r: bounded(r, -38.5, 94.5))


hx618_r4: Adapter = linear(1.0094, 0.19, -37.1, 95.2)


def bx217_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.009), 0.32), -28.0, 87.8)


ax948_r2: Adapter = Calibrator(1.0126, 0.14, -50.9, 102.7)


@calibrate(MODELS, "delta/bx992-r4")

def bx992_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9889), -0.38), -38.1, 91.5)


def hx671_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, -0.27), lambda r: bounded(r, -54.9, 83.7))


bx475_r2: Adapter = partial(scale_shift_clamp, 0.9985, -0.13, -52.2, 111.8)


def tx970_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9945), 0.16), -47.6, 90.5)


hx634_r3: Adapter = Calibrator(0.9882, -0.48, -44.6, 106.1)


@calibrate(MODELS, "delta/ax671-r3")

def ax671_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0052), -0.19), -46.7, 85.1)


def px979_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, 0.44), lambda r: bounded(r, -59.6, 97.7))


tx414_r4: Adapter = linear(0.9882, -0.11, -56.9, 81.7)


def tx812_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.006), 0.44), -52.2, 101.7)


tx434_r3: Adapter = Calibrator(0.9865, 0.44, -45.9, 100.0)


@calibrate(MODELS, "delta/wx297-r3")

def wx297_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0074), 0.0), -28.9, 108.7)


def wx193_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, 0.29), lambda r: bounded(r, -23.8, 113.2))


tx912_r4: Adapter = partial(scale_shift_clamp, 1.0089, 0.14, -54.2, 113.1)


def ax295_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0018), -0.21), -48.2, 105.9)


ax43_r1: Adapter = Calibrator(1.0039, -0.35, -51.0, 99.5)


@calibrate(MODELS, "delta/bx491-r1")

def bx491_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9902), -0.45), -21.9, 80.9)


def tx591_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9893), lambda r: shifted(r, -0.01), lambda r: bounded(r, -20.8, 101.5))


wx885_r2: Adapter = linear(0.9993, -0.45, -32.8, 97.1)


def px304_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9925), 0.02), -29.4, 108.2)


ax800_r3: Adapter = Calibrator(1.0064, -0.26, -47.0, 111.1)


@calibrate(MODELS, "delta/tx215-r4")

def tx215_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9958), -0.28), -37.5, 98.6)


def hx230_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, -0.04), lambda r: bounded(r, -57.9, 105.5))


hx98_r3: Adapter = partial(scale_shift_clamp, 1.0029, -0.58, -21.7, 102.0)


def ax348_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9905), 0.36), -23.4, 102.3)


hx40_r1: Adapter = Calibrator(0.9923, 0.22, -51.2, 89.3)


@calibrate(MODELS, "delta/px702-r1")

def px702_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9941), 0.5), -22.6, 89.9)


def hx104_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, -0.09), lambda r: bounded(r, -20.7, 96.0))


hx999_r1: Adapter = linear(0.9908, -0.2, -56.4, 94.1)


def px453_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9917), 0.56), -22.9, 83.0)


px653_r3: Adapter = Calibrator(0.9936, 0.03, -51.1, 119.4)


@calibrate(MODELS, "delta/ax886-r1")

def ax886_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9905), 0.43), -26.6, 110.6)


def hx262_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, -0.4), lambda r: bounded(r, -34.1, 108.9))


px341_r3: Adapter = partial(scale_shift_clamp, 1.015, -0.23, -46.9, 94.2)


def px149_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9958), -0.51), -28.8, 109.6)


wx489_r4: Adapter = Calibrator(0.9967, 0.03, -29.9, 107.2)


@calibrate(MODELS, "delta/bx732-r2")

def bx732_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9875), -0.59), -55.9, 102.2)


def tx989_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, -0.4), lambda r: bounded(r, -52.9, 85.9))


ax76_r3: Adapter = linear(1.0045, 0.32, -52.7, 87.0)


def wx704_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9896), -0.53), -32.0, 88.5)


px553_r2: Adapter = Calibrator(0.9959, 0.36, -30.0, 89.4)


@calibrate(MODELS, "delta/bx786-r3")

def bx786_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0094), 0.55), -47.9, 90.6)


def bx429_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, 0.41), lambda r: bounded(r, -56.2, 91.1))


ax197_r1: Adapter = partial(scale_shift_clamp, 0.9876, 0.21, -54.4, 115.2)


def tx791_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0046), -0.52), -43.3, 90.5)


wx515_r4: Adapter = Calibrator(0.998, -0.15, -50.0, 88.6)


@calibrate(MODELS, "delta/px610-r2")

def px610_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9987), -0.13), -36.7, 90.5)


def tx900_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.44), lambda r: bounded(r, -55.6, 110.2))


hx526_r2: Adapter = linear(1.0095, -0.4, -56.0, 83.3)


def tx305_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9946), 0.49), -24.5, 88.3)


bx299_r2: Adapter = Calibrator(0.9981, -0.56, -32.2, 89.7)


@calibrate(MODELS, "delta/px915-r3")

def px915_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9904), -0.28), -33.6, 81.7)


def bx359_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, -0.14), lambda r: bounded(r, -25.0, 119.9))


wx326_r1: Adapter = partial(scale_shift_clamp, 0.991, 0.04, -21.8, 113.1)


def wx205_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9936), -0.58), -28.7, 108.9)


wx504_r3: Adapter = Calibrator(1.0056, -0.58, -28.1, 94.6)


@calibrate(MODELS, "delta/wx398-r4")

def wx398_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0129), 0.56), -39.0, 106.1)


def tx159_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, 0.25), lambda r: bounded(r, -25.3, 84.6))


px728_r4: Adapter = linear(1.0023, -0.04, -37.0, 89.6)


def ax965_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9937), -0.0), -57.8, 90.4)


tx488_r4: Adapter = Calibrator(0.9932, -0.46, -37.8, 96.9)


@calibrate(MODELS, "delta/wx886-r3")

def wx886_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9922), 0.45), -58.7, 91.3)


def ax326_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0075), lambda r: shifted(r, -0.58), lambda r: bounded(r, -41.7, 96.5))


tx114_r2: Adapter = partial(scale_shift_clamp, 1.0118, 0.12, -25.2, 110.1)


def hx507_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0118), -0.39), -41.8, 98.9)


tx844_r2: Adapter = Calibrator(1.0128, -0.03, -28.4, 87.9)


@calibrate(MODELS, "delta/ax682-r3")

def ax682_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0117), -0.21), -31.4, 80.1)


def tx388_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, -0.15), lambda r: bounded(r, -43.8, 103.6))


hx488_r2: Adapter = linear(0.9934, -0.46, -32.9, 114.1)


def tx500_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9907), 0.22), -27.2, 97.7)


hx365_r1: Adapter = Calibrator(0.9972, -0.53, -39.5, 89.6)


@calibrate(MODELS, "delta/tx145-r2")

def tx145_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.008), 0.58), -50.2, 86.5)


def tx595_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, 0.14), lambda r: bounded(r, -39.6, 90.8))


wx437_r4: Adapter = partial(scale_shift_clamp, 0.9937, 0.31, -58.6, 113.2)


def hx73_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.99), 0.19), -29.6, 104.9)


hx260_r2: Adapter = Calibrator(0.9919, -0.07, -47.0, 118.9)


@calibrate(MODELS, "delta/tx492-r2")

def tx492_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0147), -0.59), -36.6, 117.2)


def bx113_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9915), lambda r: shifted(r, 0.6), lambda r: bounded(r, -52.7, 85.5))


tx976_r4: Adapter = linear(0.9904, -0.36, -37.7, 91.3)


def px527_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0051), -0.26), -38.5, 117.8)


tx264_r2: Adapter = Calibrator(1.0007, -0.19, -44.4, 86.2)


@calibrate(MODELS, "delta/hx503-r3")

def hx503_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9979), 0.09), -49.2, 117.1)


def px215_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, -0.04), lambda r: bounded(r, -37.8, 103.1))


px790_r2: Adapter = partial(scale_shift_clamp, 0.9865, 0.46, -56.0, 95.6)


def px267_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0056), 0.16), -35.7, 85.3)


bx815_r1: Adapter = Calibrator(0.9884, -0.43, -40.4, 107.8)


@calibrate(MODELS, "delta/px287-r3")

def px287_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9948), 0.43), -47.9, 84.6)


def tx891_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, 0.07), lambda r: bounded(r, -55.3, 108.0))


hx21_r4: Adapter = linear(1.0147, 0.38, -20.8, 83.7)


def px51_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0059), -0.42), -47.0, 85.0)


tx373_r1: Adapter = Calibrator(1.0125, -0.2, -33.1, 105.3)


@calibrate(MODELS, "delta/px946-r1")

def px946_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0132), -0.41), -32.4, 87.8)


def bx365_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, 0.17), lambda r: bounded(r, -37.4, 111.8))


hx280_r4: Adapter = partial(scale_shift_clamp, 1.0108, -0.49, -32.3, 90.0)


def tx815_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0049), 0.44), -52.3, 119.4)


wx252_r4: Adapter = Calibrator(1.0023, 0.31, -30.6, 111.0)


@calibrate(MODELS, "delta/px587-r1")

def px587_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0069), -0.31), -20.2, 85.6)


def wx615_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, 0.54), lambda r: bounded(r, -46.1, 111.5))


wx703_r2: Adapter = linear(1.0084, 0.15, -52.5, 93.9)


def hx836_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.987), 0.33), -20.9, 88.0)


tx93_r3: Adapter = Calibrator(1.01, 0.28, -52.7, 93.1)


@calibrate(MODELS, "delta/tx481-r3")

def tx481_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.002), -0.46), -55.4, 86.0)


def px794_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.02), lambda r: bounded(r, -35.1, 84.0))


hx527_r3: Adapter = partial(scale_shift_clamp, 0.9951, 0.45, -36.8, 85.6)


def ax586_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0124), -0.59), -56.1, 106.0)


px556_r2: Adapter = Calibrator(1.0086, 0.06, -28.2, 84.9)


@calibrate(MODELS, "delta/wx534-r4")

def wx534_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0118), 0.26), -47.4, 109.8)


def ax980_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, 0.07), lambda r: bounded(r, -48.7, 80.4))


bx652_r1: Adapter = linear(1.011, -0.51, -47.6, 88.1)


def tx4_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0034), -0.38), -35.9, 90.2)


hx42_r1: Adapter = Calibrator(1.0138, 0.35, -50.4, 89.8)


@calibrate(MODELS, "delta/px145-r4")

def px145_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9993), 0.41), -47.7, 95.2)


def hx11_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9931), lambda r: shifted(r, -0.26), lambda r: bounded(r, -24.4, 101.1))


bx503_r4: Adapter = partial(scale_shift_clamp, 0.9871, 0.53, -28.5, 98.3)


def bx271_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0141), -0.26), -33.7, 116.0)


ax502_r3: Adapter = Calibrator(0.9929, -0.36, -56.0, 108.1)


@calibrate(MODELS, "delta/tx77-r3")

def tx77_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0087), -0.39), -44.2, 90.5)


def px378_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, 0.2), lambda r: bounded(r, -54.4, 115.4))


tx933_r2: Adapter = linear(0.9858, -0.15, -37.7, 117.7)


def wx457_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0019), -0.04), -36.7, 97.8)


bx796_r1: Adapter = Calibrator(1.0068, -0.08, -59.8, 94.2)


@calibrate(MODELS, "delta/wx23-r2")

def wx23_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9938), 0.56), -22.7, 89.0)


def ax995_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.49), lambda r: bounded(r, -22.7, 104.5))


hx291_r2: Adapter = partial(scale_shift_clamp, 1.012, -0.04, -35.5, 91.8)


def ax771_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.99), 0.05), -47.4, 111.5)


ax505_r3: Adapter = Calibrator(1.0123, 0.51, -49.3, 117.5)


@calibrate(MODELS, "delta/tx897-r3")

def tx897_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9955), -0.14), -44.1, 82.0)


def tx141_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, 0.25), lambda r: bounded(r, -24.1, 109.9))


wx813_r1: Adapter = linear(0.9978, 0.22, -33.3, 102.6)


def bx457_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9911), 0.09), -45.1, 83.3)


wx723_r4: Adapter = Calibrator(0.999, -0.08, -24.3, 113.6)


@calibrate(MODELS, "delta/hx334-r2")

def hx334_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9854), 0.5), -49.7, 99.3)


def ax616_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, -0.47), lambda r: bounded(r, -34.4, 91.2))


ax650_r3: Adapter = partial(scale_shift_clamp, 0.9947, -0.13, -26.3, 84.4)


def ax337_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9892), -0.19), -35.9, 116.9)


bx704_r1: Adapter = Calibrator(0.9993, -0.38, -25.8, 104.1)


@calibrate(MODELS, "delta/tx655-r1")

def tx655_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0022), 0.11), -52.2, 118.3)


def wx293_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, 0.14), lambda r: bounded(r, -54.9, 81.6))


px809_r4: Adapter = linear(0.9904, -0.21, -37.9, 85.9)


def wx403_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0033), 0.59), -39.7, 87.1)


ax944_r3: Adapter = Calibrator(0.9886, -0.48, -38.7, 98.0)


@calibrate(MODELS, "delta/tx456-r4")

def tx456_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0087), -0.38), -44.0, 103.9)


def ax433_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, 0.02), lambda r: bounded(r, -56.4, 111.8))


px325_r1: Adapter = partial(scale_shift_clamp, 1.0102, -0.6, -57.1, 94.8)


def hx372_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9995), -0.43), -21.5, 82.0)


px9_r4: Adapter = Calibrator(1.0061, 0.43, -23.5, 97.5)


@calibrate(MODELS, "delta/ax544-r3")

def ax544_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0059), -0.57), -29.9, 100.7)


def tx973_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, -0.32), lambda r: bounded(r, -34.1, 98.5))


px683_r2: Adapter = linear(1.0141, 0.54, -47.6, 98.4)


def tx238_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.993), -0.25), -24.0, 87.6)


ax657_r3: Adapter = Calibrator(0.9902, -0.14, -51.0, 100.9)


@calibrate(MODELS, "delta/bx247-r2")

def bx247_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9983), -0.58), -54.8, 115.6)


def tx428_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, -0.27), lambda r: bounded(r, -52.3, 82.4))


ax294_r3: Adapter = partial(scale_shift_clamp, 1.012, 0.38, -27.2, 113.5)


def wx860_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9873), -0.42), -45.8, 100.4)


hx57_r2: Adapter = Calibrator(1.0074, -0.09, -30.8, 86.6)


@calibrate(MODELS, "delta/ax967-r4")

def ax967_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9861), -0.26), -48.4, 112.4)


def px805_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, -0.15), lambda r: bounded(r, -34.4, 89.6))


px946_r3: Adapter = linear(1.0138, 0.16, -45.4, 88.6)


def wx970_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9908), -0.06), -42.1, 113.0)


tx858_r2: Adapter = Calibrator(0.9911, 0.57, -25.5, 81.6)


@calibrate(MODELS, "delta/px369-r3")

def px369_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9968), 0.39), -21.9, 103.2)


def wx88_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, 0.37), lambda r: bounded(r, -42.8, 94.5))


wx328_r3: Adapter = partial(scale_shift_clamp, 0.9897, -0.58, -30.7, 99.8)


def wx562_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9937), 0.35), -60.0, 115.6)


wx164_r3: Adapter = Calibrator(0.9952, -0.49, -36.4, 118.4)


@calibrate(MODELS, "delta/px641-r4")

def px641_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9994), 0.2), -47.2, 112.3)


def px41_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, 0.17), lambda r: bounded(r, -33.5, 114.5))


wx806_r3: Adapter = linear(0.9982, -0.28, -26.3, 87.3)


def ax100_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9957), 0.46), -23.4, 109.2)


wx252_r3: Adapter = Calibrator(0.9958, -0.35, -37.8, 97.9)


@calibrate(MODELS, "delta/wx501-r1")

def wx501_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9937), -0.37), -23.0, 87.9)


def ax754_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, 0.39), lambda r: bounded(r, -47.6, 115.7))


tx565_r3: Adapter = partial(scale_shift_clamp, 0.9873, -0.06, -37.0, 97.7)


def bx807_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0033), 0.13), -29.7, 119.1)


ax658_r2: Adapter = Calibrator(0.9908, -0.52, -31.6, 117.6)


@calibrate(MODELS, "delta/bx327-r3")

def bx327_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.997), 0.48), -54.3, 86.9)


def ax133_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.38), lambda r: bounded(r, -53.3, 119.4))


hx540_r1: Adapter = linear(0.9863, 0.2, -55.2, 92.3)


def bx513_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0046), -0.06), -45.4, 98.9)


bx155_r2: Adapter = Calibrator(1.0018, -0.48, -45.6, 118.0)


@calibrate(MODELS, "delta/tx476-r3")

def tx476_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9863), 0.31), -21.6, 104.1)


def wx817_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, -0.02), lambda r: bounded(r, -22.7, 116.1))


px975_r3: Adapter = partial(scale_shift_clamp, 1.0028, 0.14, -34.3, 98.9)


def tx995_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.01), 0.25), -53.2, 109.8)


tx769_r2: Adapter = Calibrator(1.0019, 0.19, -31.8, 82.9)


@calibrate(MODELS, "delta/px232-r3")

def px232_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.01), -0.5), -32.3, 82.9)


def wx355_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, 0.58), lambda r: bounded(r, -54.7, 107.3))


px808_r2: Adapter = linear(0.993, -0.06, -55.7, 87.9)


def bx363_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0035), -0.49), -42.8, 102.7)


ax933_r1: Adapter = Calibrator(1.004, -0.49, -58.6, 97.5)


@calibrate(MODELS, "delta/hx26-r2")

def hx26_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.992), 0.51), -55.6, 98.2)


def hx584_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.56), lambda r: bounded(r, -53.3, 103.7))


ax881_r2: Adapter = partial(scale_shift_clamp, 0.9926, -0.34, -40.6, 110.5)


def px936_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0085), 0.09), -53.7, 88.6)


px269_r2: Adapter = Calibrator(0.9891, 0.0, -20.1, 97.0)


@calibrate(MODELS, "delta/px617-r4")

def px617_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9945), -0.28), -21.2, 117.7)


def bx488_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, 0.07), lambda r: bounded(r, -59.9, 99.3))


px63_r3: Adapter = linear(1.0081, -0.28, -58.3, 82.5)


def tx814_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9896), -0.03), -52.3, 93.4)


tx257_r4: Adapter = Calibrator(0.9853, -0.48, -20.7, 114.4)


@calibrate(MODELS, "delta/wx274-r1")

def wx274_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.996), 0.16), -50.7, 100.0)


def tx271_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, -0.06), lambda r: bounded(r, -53.6, 80.1))


px899_r4: Adapter = partial(scale_shift_clamp, 1.0126, 0.13, -45.9, 106.9)


def ax950_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9914), 0.17), -29.1, 105.2)


wx65_r4: Adapter = Calibrator(1.0097, -0.49, -46.9, 86.8)


@calibrate(MODELS, "delta/tx878-r4")

def tx878_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9853), -0.39), -50.0, 95.8)


def hx898_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, 0.37), lambda r: bounded(r, -59.5, 92.7))


wx202_r1: Adapter = linear(1.0014, -0.53, -24.2, 94.5)


def tx331_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9894), 0.1), -42.0, 108.4)


px157_r1: Adapter = Calibrator(1.0109, 0.32, -35.7, 89.0)


@calibrate(MODELS, "delta/bx952-r2")

def bx952_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0112), 0.31), -41.0, 110.5)


def tx248_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, 0.05), lambda r: bounded(r, -22.3, 100.8))


bx162_r3: Adapter = partial(scale_shift_clamp, 1.0125, 0.15, -39.2, 112.1)


def bx330_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9895), -0.16), -57.7, 114.0)


px664_r4: Adapter = Calibrator(0.9901, -0.49, -30.2, 98.3)


@calibrate(MODELS, "delta/px981-r3")

def px981_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9871), -0.58), -28.9, 104.1)


def px164_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, 0.55), lambda r: bounded(r, -35.7, 91.3))


px113_r4: Adapter = linear(0.9882, 0.51, -59.2, 107.1)


def hx798_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.009), -0.56), -39.6, 106.4)


tx587_r3: Adapter = Calibrator(1.0023, 0.28, -43.1, 85.5)


@calibrate(MODELS, "delta/px326-r3")

def px326_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0057), -0.05), -35.5, 114.3)


def px293_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.24), lambda r: bounded(r, -51.5, 99.1))


bx570_r4: Adapter = partial(scale_shift_clamp, 0.9854, -0.35, -24.6, 80.8)


def tx935_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0136), 0.22), -29.3, 87.2)


bx161_r3: Adapter = Calibrator(0.9982, 0.2, -50.8, 107.2)


@calibrate(MODELS, "delta/ax506-r4")

def ax506_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9971), -0.42), -21.1, 106.2)


def px812_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, -0.19), lambda r: bounded(r, -29.3, 86.0))


ax854_r3: Adapter = linear(0.9879, 0.15, -20.0, 87.8)


def bx798_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0138), -0.55), -28.3, 111.8)


px500_r4: Adapter = Calibrator(1.0017, -0.22, -56.0, 91.6)


@calibrate(MODELS, "delta/px689-r2")

def px689_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0031), -0.45), -34.3, 89.9)


def hx453_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, 0.03), lambda r: bounded(r, -41.5, 116.7))


ax848_r1: Adapter = partial(scale_shift_clamp, 1.0068, 0.42, -44.6, 114.7)


def tx474_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0142), 0.32), -26.2, 101.0)


hx654_r3: Adapter = Calibrator(1.001, 0.43, -54.2, 101.2)


@calibrate(MODELS, "delta/wx967-r4")

def wx967_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9956), -0.5), -26.4, 91.7)


def wx589_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, -0.28), lambda r: bounded(r, -55.3, 117.5))


tx150_r2: Adapter = linear(0.9945, -0.26, -42.0, 116.6)


def hx354_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0017), 0.42), -53.9, 101.0)


wx138_r2: Adapter = Calibrator(0.986, -0.01, -55.4, 99.5)


@calibrate(MODELS, "delta/ax524-r3")

def ax524_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9982), 0.0), -29.9, 89.0)


def bx37_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, -0.54), lambda r: bounded(r, -26.4, 80.8))


tx974_r3: Adapter = partial(scale_shift_clamp, 0.9937, -0.13, -49.8, 118.9)


def tx457_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0034), 0.51), -58.8, 114.8)


bx507_r2: Adapter = Calibrator(1.0043, -0.3, -55.3, 105.4)


@calibrate(MODELS, "delta/px141-r2")

def px141_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9952), 0.2), -35.6, 93.9)


def px795_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, 0.15), lambda r: bounded(r, -50.1, 95.9))


ax550_r4: Adapter = linear(1.0123, -0.25, -38.4, 89.7)


def ax481_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0041), -0.37), -41.9, 96.1)


hx753_r2: Adapter = Calibrator(0.9863, -0.07, -49.8, 86.5)


@calibrate(MODELS, "delta/ax350-r2")

def ax350_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0016), 0.55), -52.7, 106.0)


def ax322_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, -0.45), lambda r: bounded(r, -36.4, 90.6))


ax67_r2: Adapter = partial(scale_shift_clamp, 0.995, 0.01, -38.3, 117.7)


def px706_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0014), -0.11), -35.4, 89.2)


ax226_r3: Adapter = Calibrator(1.0124, 0.51, -28.5, 89.4)


@calibrate(MODELS, "delta/tx43-r2")

def tx43_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0085), -0.01), -30.5, 83.2)


def hx926_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, 0.44), lambda r: bounded(r, -53.1, 98.1))


ax772_r4: Adapter = linear(0.9921, 0.18, -50.8, 84.1)


def wx828_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0008), 0.27), -28.6, 99.6)


ax202_r3: Adapter = Calibrator(1.0079, 0.37, -27.3, 110.4)


@calibrate(MODELS, "delta/ax695-r2")

def ax695_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9976), 0.31), -46.6, 90.7)


def bx127_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.12), lambda r: bounded(r, -45.6, 89.4))


wx480_r3: Adapter = partial(scale_shift_clamp, 1.0103, 0.43, -47.3, 98.4)


def tx60_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.991), 0.25), -36.3, 96.6)


hx181_r4: Adapter = Calibrator(1.0015, -0.23, -22.4, 118.7)


@calibrate(MODELS, "delta/bx21-r1")

def bx21_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.987), -0.56), -40.0, 116.0)


MODELS.update({
    "delta/wx637-r2": wx637_r2,
    "delta/hx427-r4": hx427_r4,
    "delta/ax412-r2": ax412_r2,
    "delta/tx413-r3": tx413_r3,
    "delta/ax120-r3": ax120_r3,
    "delta/wx742-r4": wx742_r4,
    "delta/px690-r1": px690_r1,
    "delta/bx196-r4": bx196_r4,
    "delta/bx643-r2": bx643_r2,
    "delta/hx531-r1": hx531_r1,
    "delta/hx628-r4": hx628_r4,
    "delta/hx944-r3": hx944_r3,
    "delta/wx286-r2": wx286_r2,
    "delta/px920-r3": px920_r3,
    "delta/ax302-r1": ax302_r1,
    "delta/ax33-r3": ax33_r3,
    "delta/tx839-r2": tx839_r2,
    "delta/wx478-r3": wx478_r3,
    "delta/px408-r2": px408_r2,
    "delta/px391-r1": px391_r1,
    "delta/wx565-r3": wx565_r3,
    "delta/hx430-r3": hx430_r3,
    "delta/px333-r1": px333_r1,
    "delta/bx149-r3": bx149_r3,
    "delta/ax863-r4": ax863_r4,
    "delta/hx18-r2": hx18_r2,
    "delta/bx457-r3": bx457_r3,
    "delta/px25-r2": px25_r2,
    "delta/ax379-r1": ax379_r1,
    "delta/px762-r3": px762_r3,
    "delta/px859-r4": px859_r4,
    "delta/hx875-r3": hx875_r3,
    "delta/bx323-r3": bx323_r3,
    "delta/ax430-r3": ax430_r3,
    "delta/ax796-r1": ax796_r1,
    "delta/ax716-r3": ax716_r3,
    "delta/px11-r1": px11_r1,
    "delta/ax80-r1": ax80_r1,
    "delta/bx281-r1": bx281_r1,
    "delta/bx96-r3": bx96_r3,
    "delta/wx456-r4": wx456_r4,
    "delta/ax950-r3": ax950_r3,
    "delta/hx776-r3": hx776_r3,
    "delta/bx831-r3": bx831_r3,
    "delta/wx544-r4": wx544_r4,
    "delta/bx497-r3": bx497_r3,
    "delta/px375-r3": px375_r3,
    "delta/ax879-r2": ax879_r2,
    "delta/ax984-r2": ax984_r2,
    "delta/wx587-r1": wx587_r1,
    "delta/ax157-r1": ax157_r1,
    "delta/tx499-r4": tx499_r4,
    "delta/ax526-r2": ax526_r2,
    "delta/ax700-r3": ax700_r3,
    "delta/px233-r2": px233_r2,
    "delta/px291-r3": px291_r3,
    "delta/px561-r2": px561_r2,
    "delta/ax430-r2": ax430_r2,
    "delta/px999-r1": px999_r1,
    "delta/bx85-r4": bx85_r4,
    "delta/tx233-r4": tx233_r4,
    "delta/ax721-r1": ax721_r1,
    "delta/wx412-r2": wx412_r2,
    "delta/hx157-r2": hx157_r2,
    "delta/bx701-r3": bx701_r3,
    "delta/ax272-r4": ax272_r4,
    "delta/ax912-r3": ax912_r3,
    "delta/tx235-r4": tx235_r4,
    "delta/hx153-r4": hx153_r4,
    "delta/wx957-r4": wx957_r4,
    "delta/px105-r3": px105_r3,
    "delta/hx234-r2": hx234_r2,
    "delta/px880-r1": px880_r1,
    "delta/hx813-r4": hx813_r4,
    "delta/ax198-r4": ax198_r4,
    "delta/px756-r2": px756_r2,
    "delta/tx769-r4": tx769_r4,
    "delta/ax610-r1": ax610_r1,
    "delta/px36-r2": px36_r2,
    "delta/hx73-r3": hx73_r3,
    "delta/tx139-r3": tx139_r3,
    "delta/px650-r4": px650_r4,
    "delta/wx215-r4": wx215_r4,
    "delta/wx978-r1": wx978_r1,
    "delta/hx393-r4": hx393_r4,
    "delta/px632-r3": px632_r3,
    "delta/hx224-r2": hx224_r2,
    "delta/tx507-r1": tx507_r1,
    "delta/ax327-r4": ax327_r4,
    "delta/hx112-r2": hx112_r2,
    "delta/wx737-r3": wx737_r3,
    "delta/hx339-r1": hx339_r1,
    "delta/bx797-r3": bx797_r3,
    "delta/hx666-r1": hx666_r1,
    "delta/ax398-r1": ax398_r1,
    "delta/px405-r3": px405_r3,
    "delta/wx720-r4": wx720_r4,
    "delta/wx743-r4": wx743_r4,
    "delta/tx634-r1": tx634_r1,
    "delta/tx25-r1": tx25_r1,
    "delta/ax587-r2": ax587_r2,
    "delta/tx845-r1": tx845_r1,
    "delta/bx155-r1": bx155_r1,
    "delta/bx6-r2": bx6_r2,
    "delta/wx3-r4": wx3_r4,
    "delta/hx283-r4": hx283_r4,
    "delta/tx682-r4": tx682_r4,
    "delta/hx836-r1": hx836_r1,
    "delta/tx912-r1": tx912_r1,
    "delta/wx318-r1": wx318_r1,
    "delta/px208-r4": px208_r4,
    "delta/wx857-r2": wx857_r2,
    "delta/ax879-r1": ax879_r1,
    "delta/tx943-r2": tx943_r2,
    "delta/px503-r3": px503_r3,
    "delta/bx836-r2": bx836_r2,
    "delta/ax508-r2": ax508_r2,
    "delta/px717-r3": px717_r3,
    "delta/wx114-r4": wx114_r4,
    "delta/bx526-r3": bx526_r3,
    "delta/wx963-r3": wx963_r3,
    "delta/wx490-r2": wx490_r2,
    "delta/ax583-r4": ax583_r4,
    "delta/hx262-r4": hx262_r4,
    "delta/bx983-r1": bx983_r1,
    "delta/wx960-r4": wx960_r4,
    "delta/hx226-r4": hx226_r4,
    "delta/bx911-r3": bx911_r3,
    "delta/tx577-r3": tx577_r3,
    "delta/tx413-r2": tx413_r2,
    "delta/ax70-r1": ax70_r1,
    "delta/ax181-r4": ax181_r4,
    "delta/hx876-r4": hx876_r4,
    "delta/ax36-r2": ax36_r2,
    "delta/bx288-r2": bx288_r2,
    "delta/tx914-r1": tx914_r1,
    "delta/hx306-r3": hx306_r3,
    "delta/hx278-r3": hx278_r3,
    "delta/ax167-r4": ax167_r4,
    "delta/ax911-r4": ax911_r4,
    "delta/px553-r1": px553_r1,
    "delta/ax852-r1": ax852_r1,
    "delta/px870-r1": px870_r1,
    "delta/tx469-r1": tx469_r1,
    "delta/bx478-r4": bx478_r4,
    "delta/tx418-r2": tx418_r2,
    "delta/ax439-r1": ax439_r1,
    "delta/px259-r3": px259_r3,
    "delta/wx686-r1": wx686_r1,
    "delta/px222-r3": px222_r3,
    "delta/hx203-r1": hx203_r1,
    "delta/hx133-r4": hx133_r4,
    "delta/wx932-r1": wx932_r1,
    "delta/wx956-r1": wx956_r1,
    "delta/hx297-r2": hx297_r2,
    "delta/ax497-r3": ax497_r3,
    "delta/wx248-r1": wx248_r1,
    "delta/px566-r1": px566_r1,
    "delta/ax750-r4": ax750_r4,
    "delta/tx368-r3": tx368_r3,
    "delta/hx403-r3": hx403_r3,
    "delta/bx915-r1": bx915_r1,
    "delta/ax228-r3": ax228_r3,
    "delta/px281-r3": px281_r3,
    "delta/hx735-r3": hx735_r3,
    "delta/bx41-r2": bx41_r2,
    "delta/ax220-r2": ax220_r2,
    "delta/tx588-r4": tx588_r4,
    "delta/bx652-r4": bx652_r4,
    "delta/tx531-r1": tx531_r1,
    "delta/wx602-r2": wx602_r2,
    "delta/ax201-r1": ax201_r1,
    "delta/ax314-r2": ax314_r2,
    "delta/wx636-r2": wx636_r2,
    "delta/ax325-r2": ax325_r2,
    "delta/hx475-r3": hx475_r3,
    "delta/bx339-r4": bx339_r4,
    "delta/px99-r3": px99_r3,
    "delta/wx670-r3": wx670_r3,
    "delta/ax614-r2": ax614_r2,
    "delta/ax884-r3": ax884_r3,
    "delta/hx572-r1": hx572_r1,
    "delta/px541-r3": px541_r3,
    "delta/ax546-r4": ax546_r4,
    "delta/ax627-r3": ax627_r3,
    "delta/wx134-r2": wx134_r2,
    "delta/ax786-r2": ax786_r2,
    "delta/px330-r4": px330_r4,
    "delta/hx23-r1": hx23_r1,
    "delta/bx813-r2": bx813_r2,
    "delta/px211-r2": px211_r2,
    "delta/px631-r2": px631_r2,
    "delta/hx215-r4": hx215_r4,
    "delta/tx113-r4": tx113_r4,
    "delta/px62-r1": px62_r1,
    "delta/tx766-r3": tx766_r3,
    "delta/ax463-r3": ax463_r3,
    "delta/px713-r4": px713_r4,
    "delta/px928-r2": px928_r2,
    "delta/ax715-r4": ax715_r4,
    "delta/tx361-r1": tx361_r1,
    "delta/bx852-r2": bx852_r2,
    "delta/px349-r2": px349_r2,
    "delta/px188-r2": px188_r2,
    "delta/bx74-r3": bx74_r3,
    "delta/bx907-r2": bx907_r2,
    "delta/tx870-r3": tx870_r3,
    "delta/tx290-r1": tx290_r1,
    "delta/tx989-r4": tx989_r4,
    "delta/tx755-r4": tx755_r4,
    "delta/ax927-r4": ax927_r4,
    "delta/tx306-r1": tx306_r1,
    "delta/bx42-r2": bx42_r2,
    "delta/wx939-r4": wx939_r4,
    "delta/hx290-r2": hx290_r2,
    "delta/wx423-r4": wx423_r4,
    "delta/bx980-r2": bx980_r2,
    "delta/px248-r3": px248_r3,
    "delta/px865-r4": px865_r4,
    "delta/ax762-r3": ax762_r3,
    "delta/px301-r2": px301_r2,
    "delta/wx213-r4": wx213_r4,
    "delta/tx115-r4": tx115_r4,
    "delta/px494-r2": px494_r2,
    "delta/wx1-r1": wx1_r1,
    "delta/wx594-r3": wx594_r3,
    "delta/wx375-r4": wx375_r4,
    "delta/wx971-r2": wx971_r2,
    "delta/tx22-r4": tx22_r4,
    "delta/hx113-r3": hx113_r3,
    "delta/ax903-r3": ax903_r3,
    "delta/hx215-r3": hx215_r3,
    "delta/ax216-r2": ax216_r2,
    "delta/wx279-r1": wx279_r1,
    "delta/tx61-r4": tx61_r4,
    "delta/wx5-r2": wx5_r2,
    "delta/bx378-r4": bx378_r4,
    "delta/px555-r3": px555_r3,
    "delta/bx900-r4": bx900_r4,
    "delta/wx701-r4": wx701_r4,
    "delta/tx656-r2": tx656_r2,
    "delta/px436-r4": px436_r4,
    "delta/hx914-r3": hx914_r3,
    "delta/px115-r2": px115_r2,
    "delta/wx354-r3": wx354_r3,
    "delta/tx487-r4": tx487_r4,
    "delta/px852-r3": px852_r3,
    "delta/ax188-r3": ax188_r3,
    "delta/hx890-r4": hx890_r4,
    "delta/bx443-r2": bx443_r2,
    "delta/tx730-r4": tx730_r4,
    "delta/tx939-r1": tx939_r1,
    "delta/bx518-r1": bx518_r1,
    "delta/tx871-r1": tx871_r1,
    "delta/hx348-r2": hx348_r2,
    "delta/bx134-r2": bx134_r2,
    "delta/hx625-r2": hx625_r2,
    "delta/hx579-r3": hx579_r3,
    "delta/tx505-r1": tx505_r1,
    "delta/hx478-r1": hx478_r1,
    "delta/px973-r1": px973_r1,
    "delta/ax775-r1": ax775_r1,
    "delta/hx930-r4": hx930_r4,
    "delta/bx406-r2": bx406_r2,
    "delta/px229-r1": px229_r1,
    "delta/bx43-r3": bx43_r3,
    "delta/tx879-r4": tx879_r4,
    "delta/wx678-r3": wx678_r3,
    "delta/tx189-r2": tx189_r2,
    "delta/bx751-r2": bx751_r2,
    "delta/tx98-r3": tx98_r3,
    "delta/ax103-r1": ax103_r1,
    "delta/px19-r2": px19_r2,
    "delta/tx408-r4": tx408_r4,
    "delta/tx168-r3": tx168_r3,
    "delta/bx253-r3": bx253_r3,
    "delta/px591-r4": px591_r4,
    "delta/bx183-r2": bx183_r2,
    "delta/tx599-r3": tx599_r3,
    "delta/wx452-r3": wx452_r3,
    "delta/wx318-r3": wx318_r3,
    "delta/px514-r4": px514_r4,
    "delta/px216-r4": px216_r4,
    "delta/ax995-r3": ax995_r3,
    "delta/tx869-r1": tx869_r1,
    "delta/ax232-r3": ax232_r3,
    "delta/wx596-r4": wx596_r4,
    "delta/bx928-r3": bx928_r3,
    "delta/wx931-r3": wx931_r3,
    "delta/tx849-r2": tx849_r2,
    "delta/bx438-r1": bx438_r1,
    "delta/bx881-r1": bx881_r1,
    "delta/hx422-r1": hx422_r1,
    "delta/ax549-r4": ax549_r4,
    "delta/ax661-r3": ax661_r3,
    "delta/tx219-r1": tx219_r1,
    "delta/tx498-r3": tx498_r3,
    "delta/hx618-r4": hx618_r4,
    "delta/bx217-r4": bx217_r4,
    "delta/ax948-r2": ax948_r2,
    "delta/hx671-r2": hx671_r2,
    "delta/bx475-r2": bx475_r2,
    "delta/tx970-r1": tx970_r1,
    "delta/hx634-r3": hx634_r3,
    "delta/px979-r2": px979_r2,
    "delta/tx414-r4": tx414_r4,
    "delta/tx812-r3": tx812_r3,
    "delta/tx434-r3": tx434_r3,
    "delta/wx193-r1": wx193_r1,
    "delta/tx912-r4": tx912_r4,
    "delta/ax295-r1": ax295_r1,
    "delta/ax43-r1": ax43_r1,
    "delta/tx591-r2": tx591_r2,
    "delta/wx885-r2": wx885_r2,
    "delta/px304-r2": px304_r2,
    "delta/ax800-r3": ax800_r3,
    "delta/hx230-r2": hx230_r2,
    "delta/hx98-r3": hx98_r3,
    "delta/ax348-r2": ax348_r2,
    "delta/hx40-r1": hx40_r1,
    "delta/hx104-r2": hx104_r2,
    "delta/hx999-r1": hx999_r1,
    "delta/px453-r4": px453_r4,
    "delta/px653-r3": px653_r3,
    "delta/hx262-r1": hx262_r1,
    "delta/px341-r3": px341_r3,
    "delta/px149-r1": px149_r1,
    "delta/wx489-r4": wx489_r4,
    "delta/tx989-r3": tx989_r3,
    "delta/ax76-r3": ax76_r3,
    "delta/wx704-r1": wx704_r1,
    "delta/px553-r2": px553_r2,
    "delta/bx429-r3": bx429_r3,
    "delta/ax197-r1": ax197_r1,
    "delta/tx791-r3": tx791_r3,
    "delta/wx515-r4": wx515_r4,
    "delta/tx900-r2": tx900_r2,
    "delta/hx526-r2": hx526_r2,
    "delta/tx305-r4": tx305_r4,
    "delta/bx299-r2": bx299_r2,
    "delta/bx359-r2": bx359_r2,
    "delta/wx326-r1": wx326_r1,
    "delta/wx205-r2": wx205_r2,
    "delta/wx504-r3": wx504_r3,
    "delta/tx159-r4": tx159_r4,
    "delta/px728-r4": px728_r4,
    "delta/ax965-r3": ax965_r3,
    "delta/tx488-r4": tx488_r4,
    "delta/ax326-r1": ax326_r1,
    "delta/tx114-r2": tx114_r2,
    "delta/hx507-r1": hx507_r1,
    "delta/tx844-r2": tx844_r2,
    "delta/tx388-r3": tx388_r3,
    "delta/hx488-r2": hx488_r2,
    "delta/tx500-r1": tx500_r1,
    "delta/hx365-r1": hx365_r1,
    "delta/tx595-r4": tx595_r4,
    "delta/wx437-r4": wx437_r4,
    "delta/hx73-r2": hx73_r2,
    "delta/hx260-r2": hx260_r2,
    "delta/bx113-r3": bx113_r3,
    "delta/tx976-r4": tx976_r4,
    "delta/px527-r1": px527_r1,
    "delta/tx264-r2": tx264_r2,
    "delta/px215-r3": px215_r3,
    "delta/px790-r2": px790_r2,
    "delta/px267-r1": px267_r1,
    "delta/bx815-r1": bx815_r1,
    "delta/tx891-r3": tx891_r3,
    "delta/hx21-r4": hx21_r4,
    "delta/px51-r4": px51_r4,
    "delta/tx373-r1": tx373_r1,
    "delta/bx365-r4": bx365_r4,
    "delta/hx280-r4": hx280_r4,
    "delta/tx815-r3": tx815_r3,
    "delta/wx252-r4": wx252_r4,
    "delta/wx615-r4": wx615_r4,
    "delta/wx703-r2": wx703_r2,
    "delta/hx836-r3": hx836_r3,
    "delta/tx93-r3": tx93_r3,
    "delta/px794-r1": px794_r1,
    "delta/hx527-r3": hx527_r3,
    "delta/ax586-r4": ax586_r4,
    "delta/px556-r2": px556_r2,
    "delta/ax980-r2": ax980_r2,
    "delta/bx652-r1": bx652_r1,
    "delta/tx4-r4": tx4_r4,
    "delta/hx42-r1": hx42_r1,
    "delta/hx11-r3": hx11_r3,
    "delta/bx503-r4": bx503_r4,
    "delta/bx271-r1": bx271_r1,
    "delta/ax502-r3": ax502_r3,
    "delta/px378-r2": px378_r2,
    "delta/tx933-r2": tx933_r2,
    "delta/wx457-r2": wx457_r2,
    "delta/bx796-r1": bx796_r1,
    "delta/ax995-r4": ax995_r4,
    "delta/hx291-r2": hx291_r2,
    "delta/ax771-r3": ax771_r3,
    "delta/ax505-r3": ax505_r3,
    "delta/tx141-r4": tx141_r4,
    "delta/wx813-r1": wx813_r1,
    "delta/bx457-r4": bx457_r4,
    "delta/wx723-r4": wx723_r4,
    "delta/ax616-r3": ax616_r3,
    "delta/ax650-r3": ax650_r3,
    "delta/ax337-r4": ax337_r4,
    "delta/bx704-r1": bx704_r1,
    "delta/wx293-r3": wx293_r3,
    "delta/px809-r4": px809_r4,
    "delta/wx403-r3": wx403_r3,
    "delta/ax944-r3": ax944_r3,
    "delta/ax433-r1": ax433_r1,
    "delta/px325-r1": px325_r1,
    "delta/hx372-r3": hx372_r3,
    "delta/px9-r4": px9_r4,
    "delta/tx973-r3": tx973_r3,
    "delta/px683-r2": px683_r2,
    "delta/tx238-r2": tx238_r2,
    "delta/ax657-r3": ax657_r3,
    "delta/tx428-r4": tx428_r4,
    "delta/ax294-r3": ax294_r3,
    "delta/wx860-r3": wx860_r3,
    "delta/hx57-r2": hx57_r2,
    "delta/px805-r3": px805_r3,
    "delta/px946-r3": px946_r3,
    "delta/wx970-r4": wx970_r4,
    "delta/tx858-r2": tx858_r2,
    "delta/wx88-r1": wx88_r1,
    "delta/wx328-r3": wx328_r3,
    "delta/wx562-r1": wx562_r1,
    "delta/wx164-r3": wx164_r3,
    "delta/px41-r3": px41_r3,
    "delta/wx806-r3": wx806_r3,
    "delta/ax100-r1": ax100_r1,
    "delta/wx252-r3": wx252_r3,
    "delta/ax754-r4": ax754_r4,
    "delta/tx565-r3": tx565_r3,
    "delta/bx807-r2": bx807_r2,
    "delta/ax658-r2": ax658_r2,
    "delta/ax133-r4": ax133_r4,
    "delta/hx540-r1": hx540_r1,
    "delta/bx513-r1": bx513_r1,
    "delta/bx155-r2": bx155_r2,
    "delta/wx817-r1": wx817_r1,
    "delta/px975-r3": px975_r3,
    "delta/tx995-r4": tx995_r4,
    "delta/tx769-r2": tx769_r2,
    "delta/wx355-r4": wx355_r4,
    "delta/px808-r2": px808_r2,
    "delta/bx363-r2": bx363_r2,
    "delta/ax933-r1": ax933_r1,
    "delta/hx584-r4": hx584_r4,
    "delta/ax881-r2": ax881_r2,
    "delta/px936-r1": px936_r1,
    "delta/px269-r2": px269_r2,
    "delta/bx488-r3": bx488_r3,
    "delta/px63-r3": px63_r3,
    "delta/tx814-r4": tx814_r4,
    "delta/tx257-r4": tx257_r4,
    "delta/tx271-r4": tx271_r4,
    "delta/px899-r4": px899_r4,
    "delta/ax950-r1": ax950_r1,
    "delta/wx65-r4": wx65_r4,
    "delta/hx898-r4": hx898_r4,
    "delta/wx202-r1": wx202_r1,
    "delta/tx331-r1": tx331_r1,
    "delta/px157-r1": px157_r1,
    "delta/tx248-r1": tx248_r1,
    "delta/bx162-r3": bx162_r3,
    "delta/bx330-r3": bx330_r3,
    "delta/px664-r4": px664_r4,
    "delta/px164-r2": px164_r2,
    "delta/px113-r4": px113_r4,
    "delta/hx798-r1": hx798_r1,
    "delta/tx587-r3": tx587_r3,
    "delta/px293-r4": px293_r4,
    "delta/bx570-r4": bx570_r4,
    "delta/tx935-r1": tx935_r1,
    "delta/bx161-r3": bx161_r3,
    "delta/px812-r4": px812_r4,
    "delta/ax854-r3": ax854_r3,
    "delta/bx798-r4": bx798_r4,
    "delta/px500-r4": px500_r4,
    "delta/hx453-r2": hx453_r2,
    "delta/ax848-r1": ax848_r1,
    "delta/tx474-r3": tx474_r3,
    "delta/hx654-r3": hx654_r3,
    "delta/wx589-r1": wx589_r1,
    "delta/tx150-r2": tx150_r2,
    "delta/hx354-r4": hx354_r4,
    "delta/wx138-r2": wx138_r2,
    "delta/bx37-r4": bx37_r4,
    "delta/tx974-r3": tx974_r3,
    "delta/tx457-r2": tx457_r2,
    "delta/bx507-r2": bx507_r2,
    "delta/px795-r4": px795_r4,
    "delta/ax550-r4": ax550_r4,
    "delta/ax481-r1": ax481_r1,
    "delta/hx753-r2": hx753_r2,
    "delta/ax322-r4": ax322_r4,
    "delta/ax67-r2": ax67_r2,
    "delta/px706-r1": px706_r1,
    "delta/ax226-r3": ax226_r3,
    "delta/hx926-r3": hx926_r3,
    "delta/ax772-r4": ax772_r4,
    "delta/wx828-r3": wx828_r3,
    "delta/ax202-r3": ax202_r3,
    "delta/bx127-r3": bx127_r3,
    "delta/wx480-r3": wx480_r3,
    "delta/tx60-r2": tx60_r2,
    "delta/hx181-r4": hx181_r4,
})
