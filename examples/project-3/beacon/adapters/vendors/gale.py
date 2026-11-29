"""Calibration adapters for Gale sensors.

Each adapter applies the vendor's gain and offset, then clamps the value to the range the
sensor is specified for. Models are looked up by ``"gale/<model>"``.
"""
from __future__ import annotations

from functools import partial

from ...core import pipe
from ...models import Reading
from ..helpers import Adapter, Calibrator, bounded, calibrate, linear, scale_shift_clamp, scaled, shifted

MODELS: dict[str, Adapter] = {}


def hx119_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.3), lambda r: bounded(r, -29.6, 87.2))


px974_r1: Adapter = linear(0.9904, 0.27, -42.2, 111.9)


def px708_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0096), 0.48), -26.1, 118.8)


bx778_r1: Adapter = Calibrator(1.0061, -0.49, -54.2, 109.5)


@calibrate(MODELS, "gale/hx192-r3")

def hx192_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9936), -0.48), -22.7, 105.1)


def wx10_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, 0.04), lambda r: bounded(r, -55.4, 102.9))


wx375_r3: Adapter = partial(scale_shift_clamp, 1.0008, 0.41, -29.0, 116.3)


def ax139_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0087), 0.49), -55.0, 112.4)


tx142_r2: Adapter = Calibrator(1.0025, 0.04, -55.1, 110.9)


@calibrate(MODELS, "gale/bx866-r2")

def bx866_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0019), 0.08), -38.0, 80.8)


def wx391_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, 0.18), lambda r: bounded(r, -28.1, 85.3))


px586_r2: Adapter = linear(0.9914, -0.34, -24.2, 104.7)


def bx916_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0139), -0.11), -30.4, 111.7)


wx226_r3: Adapter = Calibrator(0.9959, -0.07, -44.6, 102.3)


@calibrate(MODELS, "gale/hx285-r4")

def hx285_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0141), 0.28), -22.1, 109.8)


def hx602_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, -0.04), lambda r: bounded(r, -29.5, 114.7))


bx885_r4: Adapter = partial(scale_shift_clamp, 1.0018, 0.59, -31.9, 97.8)


def ax680_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9868), -0.39), -57.9, 97.9)


bx869_r1: Adapter = Calibrator(1.0072, 0.53, -59.5, 86.8)


@calibrate(MODELS, "gale/px197-r3")

def px197_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0117), 0.4), -28.7, 116.9)


def wx922_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9973), lambda r: shifted(r, -0.31), lambda r: bounded(r, -52.7, 98.9))


px7_r3: Adapter = linear(1.0044, -0.36, -40.6, 118.8)


def tx818_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0116), -0.45), -30.2, 112.0)


hx831_r4: Adapter = Calibrator(0.9876, 0.18, -47.9, 97.0)


@calibrate(MODELS, "gale/ax744-r3")

def ax744_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0031), 0.41), -34.7, 80.3)


def bx789_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, -0.08), lambda r: bounded(r, -34.9, 94.5))


hx957_r1: Adapter = partial(scale_shift_clamp, 1.0061, 0.16, -30.2, 96.2)


def px311_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0019), -0.54), -59.9, 107.2)


ax693_r3: Adapter = Calibrator(0.9922, 0.08, -20.1, 84.3)


@calibrate(MODELS, "gale/px355-r3")

def px355_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0007), 0.1), -31.8, 83.3)


def bx560_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, -0.3), lambda r: bounded(r, -58.5, 88.5))


px519_r1: Adapter = linear(1.0069, 0.1, -44.1, 81.9)


def ax618_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.999), 0.42), -26.4, 111.4)


hx367_r3: Adapter = Calibrator(0.9858, -0.46, -30.8, 90.8)


@calibrate(MODELS, "gale/wx235-r2")

def wx235_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9925), 0.16), -28.6, 115.6)


def tx990_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, 0.17), lambda r: bounded(r, -53.8, 101.7))


wx38_r1: Adapter = partial(scale_shift_clamp, 1.0069, -0.17, -28.0, 110.5)


def hx319_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9869), -0.41), -58.0, 84.5)


bx439_r3: Adapter = Calibrator(1.0006, -0.43, -57.3, 119.5)


@calibrate(MODELS, "gale/hx159-r1")

def hx159_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0105), -0.48), -35.1, 101.4)


def hx270_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, 0.22), lambda r: bounded(r, -21.2, 96.2))


ax942_r1: Adapter = linear(1.0056, 0.52, -53.0, 115.1)


def ax986_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0037), -0.29), -58.1, 104.3)


ax730_r2: Adapter = Calibrator(1.0064, -0.27, -55.1, 92.1)


@calibrate(MODELS, "gale/tx960-r4")

def tx960_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9927), 0.07), -28.2, 82.5)


def hx402_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, -0.43), lambda r: bounded(r, -43.8, 96.5))


wx8_r3: Adapter = partial(scale_shift_clamp, 1.0015, -0.37, -43.6, 95.6)


def wx105_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0121), -0.37), -43.8, 116.8)


tx55_r4: Adapter = Calibrator(0.9879, 0.43, -55.7, 96.3)


@calibrate(MODELS, "gale/bx327-r1")

def bx327_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0084), -0.12), -37.6, 97.3)


def bx181_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, -0.29), lambda r: bounded(r, -50.6, 105.7))


wx248_r3: Adapter = linear(0.9855, 0.32, -54.6, 84.8)


def tx174_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9947), -0.28), -32.4, 111.3)


tx585_r2: Adapter = Calibrator(1.0085, -0.14, -46.7, 84.4)


@calibrate(MODELS, "gale/wx17-r2")

def wx17_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9939), -0.41), -59.9, 104.8)


def px476_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, -0.12), lambda r: bounded(r, -21.8, 118.3))


bx869_r3: Adapter = partial(scale_shift_clamp, 0.9917, 0.28, -47.6, 110.0)


def tx329_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9932), -0.38), -37.7, 92.5)


px445_r3: Adapter = Calibrator(0.9968, 0.59, -48.2, 112.8)


@calibrate(MODELS, "gale/ax656-r4")

def ax656_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0111), -0.43), -52.4, 83.3)


def px252_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.39), lambda r: bounded(r, -40.9, 116.1))


wx894_r4: Adapter = linear(0.9883, -0.56, -53.9, 81.7)


def hx331_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9915), -0.13), -47.4, 94.8)


tx252_r1: Adapter = Calibrator(1.0141, 0.23, -50.4, 110.2)


@calibrate(MODELS, "gale/wx9-r2")

def wx9_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0047), 0.09), -43.6, 96.3)


def tx705_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, 0.21), lambda r: bounded(r, -28.7, 84.7))


wx501_r4: Adapter = partial(scale_shift_clamp, 0.9937, 0.07, -24.6, 104.7)


def ax140_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9955), 0.49), -25.6, 101.2)


ax552_r2: Adapter = Calibrator(0.9903, -0.39, -27.1, 98.4)


@calibrate(MODELS, "gale/wx246-r4")

def wx246_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0076), 0.25), -34.2, 114.8)


def bx952_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, 0.19), lambda r: bounded(r, -59.4, 95.5))


hx772_r2: Adapter = linear(0.9867, 0.3, -46.4, 89.5)


def tx394_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9976), 0.32), -44.7, 107.8)


bx322_r3: Adapter = Calibrator(1.0124, -0.08, -38.7, 84.8)


@calibrate(MODELS, "gale/bx668-r4")

def bx668_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9992), -0.01), -39.1, 96.9)


def hx760_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, -0.43), lambda r: bounded(r, -30.1, 86.8))


tx573_r4: Adapter = partial(scale_shift_clamp, 1.0022, -0.29, -24.3, 102.5)


def tx604_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9871), 0.41), -52.1, 108.8)


bx133_r3: Adapter = Calibrator(1.0142, 0.1, -28.4, 98.5)


@calibrate(MODELS, "gale/tx78-r3")

def tx78_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9933), -0.49), -39.9, 109.4)


def ax437_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, -0.33), lambda r: bounded(r, -24.0, 83.6))


px889_r2: Adapter = linear(0.9896, 0.23, -44.0, 86.1)


def bx887_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9901), 0.23), -30.4, 106.9)


tx572_r4: Adapter = Calibrator(1.0118, -0.23, -24.9, 91.2)


@calibrate(MODELS, "gale/bx749-r1")

def bx749_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0092), -0.22), -23.3, 93.5)


def hx435_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, 0.08), lambda r: bounded(r, -36.2, 89.3))


tx62_r3: Adapter = partial(scale_shift_clamp, 0.988, -0.15, -26.8, 108.3)


def px209_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.011), 0.35), -37.6, 81.1)


hx774_r4: Adapter = Calibrator(0.9954, 0.42, -44.3, 100.2)


@calibrate(MODELS, "gale/bx689-r1")

def bx689_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0115), -0.06), -55.1, 104.0)


def ax844_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, -0.31), lambda r: bounded(r, -28.5, 110.9))


bx494_r2: Adapter = linear(1.0029, 0.24, -31.6, 118.6)


def px349_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0026), -0.35), -20.1, 112.4)


px262_r1: Adapter = Calibrator(1.0055, 0.38, -59.9, 100.4)


@calibrate(MODELS, "gale/ax186-r3")

def ax186_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9895), 0.49), -47.7, 117.6)


def wx778_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, -0.58), lambda r: bounded(r, -54.3, 94.6))


px829_r1: Adapter = partial(scale_shift_clamp, 1.0021, -0.04, -46.6, 94.6)


def wx705_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9928), 0.53), -36.7, 82.8)


px9_r4: Adapter = Calibrator(0.9859, -0.28, -40.7, 116.4)


@calibrate(MODELS, "gale/ax306-r2")

def ax306_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9935), 0.53), -26.4, 102.7)


def px578_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, -0.46), lambda r: bounded(r, -50.8, 85.7))


ax85_r3: Adapter = linear(0.9861, -0.59, -53.7, 97.3)


def hx562_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.987), -0.16), -53.7, 94.3)


bx701_r4: Adapter = Calibrator(1.0034, 0.58, -48.6, 116.9)


@calibrate(MODELS, "gale/hx452-r2")

def hx452_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0108), -0.22), -24.8, 108.2)


def px10_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, 0.52), lambda r: bounded(r, -49.1, 100.7))


ax429_r3: Adapter = partial(scale_shift_clamp, 1.0047, -0.53, -49.1, 91.6)


def bx187_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9883), 0.04), -47.7, 92.4)


wx862_r1: Adapter = Calibrator(1.0035, -0.2, -37.1, 88.4)


@calibrate(MODELS, "gale/tx795-r4")

def tx795_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.002), -0.01), -51.8, 111.1)


def px893_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, 0.02), lambda r: bounded(r, -20.3, 84.5))


px346_r4: Adapter = linear(0.9999, -0.28, -27.2, 97.0)


def hx279_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9906), 0.17), -28.7, 93.0)


wx722_r1: Adapter = Calibrator(1.0148, 0.54, -53.7, 117.4)


@calibrate(MODELS, "gale/wx180-r3")

def wx180_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9933), -0.15), -55.3, 110.8)


def bx80_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.01), lambda r: bounded(r, -35.1, 117.2))


ax27_r4: Adapter = partial(scale_shift_clamp, 0.987, -0.08, -39.3, 102.6)


def hx274_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9898), 0.16), -24.0, 103.9)


bx784_r4: Adapter = Calibrator(0.9871, -0.46, -38.7, 86.7)


@calibrate(MODELS, "gale/wx660-r3")

def wx660_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0083), -0.29), -57.2, 94.2)


def px686_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.14), lambda r: bounded(r, -28.0, 83.4))


px676_r2: Adapter = linear(1.0001, -0.42, -22.7, 99.6)


def wx888_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9884), 0.03), -30.7, 118.4)


bx282_r4: Adapter = Calibrator(1.011, 0.34, -29.0, 100.1)


@calibrate(MODELS, "gale/tx211-r1")

def tx211_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9877), 0.55), -21.6, 103.1)


def bx689_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, 0.22), lambda r: bounded(r, -34.9, 88.8))


bx602_r3: Adapter = partial(scale_shift_clamp, 1.0117, 0.23, -56.1, 114.8)


def hx556_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0138), 0.43), -40.3, 87.5)


hx976_r3: Adapter = Calibrator(0.9971, -0.39, -35.7, 80.0)


@calibrate(MODELS, "gale/hx89-r2")

def hx89_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0144), 0.08), -48.0, 117.8)


def wx660_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, -0.27), lambda r: bounded(r, -59.3, 103.1))


px315_r4: Adapter = linear(1.01, -0.55, -23.6, 113.2)


def wx729_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9987), -0.57), -34.2, 118.3)


ax823_r1: Adapter = Calibrator(1.0099, 0.29, -53.0, 101.3)


@calibrate(MODELS, "gale/bx166-r4")

def bx166_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9934), 0.01), -25.5, 101.3)


def bx312_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, 0.42), lambda r: bounded(r, -48.7, 89.7))


bx409_r1: Adapter = partial(scale_shift_clamp, 0.9908, 0.01, -22.0, 82.7)


def ax876_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0078), -0.16), -46.9, 107.5)


px798_r1: Adapter = Calibrator(1.0016, -0.31, -43.3, 87.8)


@calibrate(MODELS, "gale/ax902-r2")

def ax902_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9899), 0.36), -30.3, 95.2)


def hx562_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.44), lambda r: bounded(r, -35.8, 116.1))


bx297_r1: Adapter = linear(0.9949, -0.54, -47.2, 93.8)


def tx559_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0107), 0.3), -58.3, 84.2)


hx186_r4: Adapter = Calibrator(0.9898, 0.43, -48.4, 99.8)


@calibrate(MODELS, "gale/wx602-r2")

def wx602_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.99), 0.29), -42.3, 99.7)


def hx66_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0047), lambda r: shifted(r, 0.08), lambda r: bounded(r, -47.3, 112.2))


hx41_r1: Adapter = partial(scale_shift_clamp, 1.0038, 0.4, -38.9, 111.4)


def bx659_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9988), -0.42), -54.8, 104.8)


bx23_r1: Adapter = Calibrator(1.0016, -0.37, -41.6, 107.9)


@calibrate(MODELS, "gale/wx654-r3")

def wx654_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0117), 0.41), -51.9, 108.2)


def hx753_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, 0.37), lambda r: bounded(r, -51.9, 102.5))


ax654_r2: Adapter = linear(1.007, 0.42, -52.4, 111.7)


def wx672_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0135), 0.2), -36.3, 117.5)


px752_r2: Adapter = Calibrator(0.9983, -0.06, -58.1, 94.1)


@calibrate(MODELS, "gale/hx172-r3")

def hx172_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9881), -0.16), -51.6, 106.2)


def hx570_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9991), lambda r: shifted(r, -0.54), lambda r: bounded(r, -39.9, 106.8))


tx230_r3: Adapter = partial(scale_shift_clamp, 1.0001, 0.27, -26.2, 97.2)


def tx145_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.987), -0.42), -22.2, 115.5)


bx302_r4: Adapter = Calibrator(1.0099, -0.52, -31.9, 82.2)


@calibrate(MODELS, "gale/tx304-r3")

def tx304_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0059), -0.49), -20.9, 92.8)


def hx807_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, 0.26), lambda r: bounded(r, -48.3, 96.9))


hx112_r3: Adapter = linear(0.9974, 0.46, -52.5, 111.0)


def ax942_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0011), 0.42), -44.1, 113.3)


bx743_r4: Adapter = Calibrator(0.9915, -0.41, -36.1, 92.7)


@calibrate(MODELS, "gale/bx73-r2")

def bx73_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.991), -0.22), -34.5, 98.7)


def ax493_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, 0.08), lambda r: bounded(r, -33.6, 109.6))


px94_r4: Adapter = partial(scale_shift_clamp, 1.005, 0.23, -34.7, 116.0)


def px992_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9909), 0.08), -37.5, 96.4)


bx877_r1: Adapter = Calibrator(1.009, -0.03, -47.3, 100.7)


@calibrate(MODELS, "gale/bx829-r4")

def bx829_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0098), 0.23), -22.5, 97.1)


def tx69_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, -0.43), lambda r: bounded(r, -39.9, 97.8))


ax539_r3: Adapter = linear(0.9874, -0.01, -50.4, 104.5)


def bx602_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.013), -0.18), -49.7, 90.0)


ax373_r1: Adapter = Calibrator(0.9968, -0.09, -53.1, 114.7)


@calibrate(MODELS, "gale/wx196-r2")

def wx196_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9861), -0.17), -41.9, 105.7)


def wx953_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, 0.32), lambda r: bounded(r, -44.2, 101.9))


wx657_r4: Adapter = partial(scale_shift_clamp, 0.9999, 0.24, -33.1, 96.5)


def wx224_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0088), 0.5), -52.8, 88.9)


bx841_r4: Adapter = Calibrator(1.0053, 0.47, -47.0, 101.8)


@calibrate(MODELS, "gale/bx829-r1")

def bx829_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9949), 0.44), -37.5, 83.3)


def wx699_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, 0.34), lambda r: bounded(r, -41.3, 103.1))


wx41_r4: Adapter = linear(0.9869, -0.5, -43.8, 111.4)


def ax577_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0023), 0.49), -44.8, 118.5)


tx299_r1: Adapter = Calibrator(0.9984, -0.27, -55.2, 84.2)


@calibrate(MODELS, "gale/tx448-r4")

def tx448_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9986), 0.37), -24.4, 110.5)


def bx522_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, 0.56), lambda r: bounded(r, -28.5, 99.7))


hx145_r4: Adapter = partial(scale_shift_clamp, 1.0059, 0.5, -35.4, 83.7)


def hx620_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9989), 0.02), -21.4, 109.3)


tx117_r3: Adapter = Calibrator(0.9968, -0.25, -33.4, 99.8)


@calibrate(MODELS, "gale/tx90-r1")

def tx90_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9868), 0.31), -42.0, 111.9)


def hx379_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, 0.05), lambda r: bounded(r, -44.9, 106.1))


tx430_r4: Adapter = linear(0.986, 0.58, -35.8, 83.1)


def ax886_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9869), -0.32), -38.8, 101.3)


px178_r4: Adapter = Calibrator(0.9892, -0.19, -23.2, 116.5)


@calibrate(MODELS, "gale/wx43-r2")

def wx43_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9867), -0.12), -27.6, 83.8)


def bx456_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, 0.01), lambda r: bounded(r, -52.3, 103.2))


bx732_r1: Adapter = partial(scale_shift_clamp, 0.9906, -0.31, -39.9, 101.7)


def hx898_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0002), 0.57), -38.4, 103.5)


wx859_r4: Adapter = Calibrator(1.0133, 0.07, -32.5, 89.7)


@calibrate(MODELS, "gale/wx264-r3")

def wx264_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9965), -0.09), -57.7, 105.5)


def wx429_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, 0.04), lambda r: bounded(r, -49.3, 117.9))


tx50_r2: Adapter = linear(0.9978, 0.18, -41.1, 115.8)


def ax627_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0132), 0.42), -41.7, 100.6)


wx824_r1: Adapter = Calibrator(0.9888, 0.08, -34.8, 114.8)


@calibrate(MODELS, "gale/hx289-r4")

def hx289_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9935), 0.04), -27.3, 113.4)


def bx675_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.03), lambda r: bounded(r, -56.5, 103.6))


wx807_r2: Adapter = partial(scale_shift_clamp, 1.0065, 0.17, -27.5, 89.3)


def px284_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9903), 0.29), -43.1, 110.4)


tx931_r3: Adapter = Calibrator(0.9987, 0.27, -27.0, 85.8)


@calibrate(MODELS, "gale/ax507-r1")

def ax507_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0121), 0.47), -26.7, 117.8)


def hx943_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, -0.49), lambda r: bounded(r, -59.0, 92.6))


hx957_r4: Adapter = linear(0.9852, -0.45, -55.6, 82.6)


def wx237_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9934), -0.53), -51.4, 97.8)


px792_r3: Adapter = Calibrator(0.9985, -0.29, -23.8, 87.3)


@calibrate(MODELS, "gale/ax908-r4")

def ax908_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9872), 0.58), -54.1, 115.8)


def hx956_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.27), lambda r: bounded(r, -30.0, 110.9))


wx137_r3: Adapter = partial(scale_shift_clamp, 0.9966, 0.55, -27.3, 103.0)


def px459_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0107), -0.09), -48.0, 98.8)


wx296_r3: Adapter = Calibrator(0.9974, -0.52, -49.6, 115.3)


@calibrate(MODELS, "gale/tx695-r3")

def tx695_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0008), -0.23), -40.6, 112.1)


def bx667_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, -0.08), lambda r: bounded(r, -53.7, 80.9))


hx952_r3: Adapter = linear(0.9949, 0.17, -38.6, 104.0)


def tx388_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0123), 0.24), -57.7, 119.0)


hx106_r2: Adapter = Calibrator(0.9958, 0.23, -34.9, 84.8)


@calibrate(MODELS, "gale/hx188-r3")

def hx188_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0117), -0.37), -30.9, 86.8)


def hx227_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, -0.0), lambda r: bounded(r, -33.1, 109.2))


hx505_r4: Adapter = partial(scale_shift_clamp, 1.0064, 0.6, -21.9, 111.3)


def bx909_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9918), 0.53), -46.0, 113.6)


bx327_r4: Adapter = Calibrator(1.0132, -0.05, -50.7, 100.7)


@calibrate(MODELS, "gale/ax287-r1")

def ax287_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.011), -0.18), -20.5, 84.6)


def ax597_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.06), lambda r: bounded(r, -25.9, 101.8))


bx593_r1: Adapter = linear(0.9932, 0.32, -31.3, 87.2)


def wx835_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9981), 0.54), -43.9, 112.0)


ax689_r2: Adapter = Calibrator(0.995, -0.23, -58.2, 111.7)


@calibrate(MODELS, "gale/px784-r1")

def px784_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0086), 0.45), -41.4, 82.6)


def hx415_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, -0.09), lambda r: bounded(r, -56.6, 85.8))


hx867_r4: Adapter = partial(scale_shift_clamp, 0.9936, -0.34, -42.8, 80.0)


def hx86_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0089), 0.05), -44.7, 105.0)


px394_r2: Adapter = Calibrator(1.0042, -0.14, -35.4, 97.4)


@calibrate(MODELS, "gale/ax977-r4")

def ax977_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9851), 0.48), -28.9, 96.0)


def wx829_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, -0.42), lambda r: bounded(r, -42.0, 108.0))


bx944_r1: Adapter = linear(1.0066, -0.1, -25.4, 90.9)


def bx606_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9966), 0.3), -55.2, 95.2)


ax51_r1: Adapter = Calibrator(0.9952, -0.59, -47.7, 120.0)


@calibrate(MODELS, "gale/tx657-r1")

def tx657_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0139), 0.5), -33.7, 109.8)


def bx472_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, 0.48), lambda r: bounded(r, -57.9, 88.2))


px113_r2: Adapter = partial(scale_shift_clamp, 1.0131, 0.35, -32.3, 81.8)


def ax710_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.012), -0.38), -50.9, 94.4)


tx752_r4: Adapter = Calibrator(1.003, 0.11, -37.7, 114.4)


@calibrate(MODELS, "gale/ax906-r3")

def ax906_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0097), -0.59), -27.8, 97.7)


def tx658_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9995), lambda r: shifted(r, 0.12), lambda r: bounded(r, -23.2, 90.9))


ax85_r4: Adapter = linear(0.9878, 0.25, -50.7, 115.8)


def tx848_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9932), 0.5), -21.9, 116.2)


hx754_r4: Adapter = Calibrator(0.9911, -0.46, -54.4, 86.3)


@calibrate(MODELS, "gale/wx82-r2")

def wx82_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9919), -0.59), -50.2, 97.8)


def hx137_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, -0.5), lambda r: bounded(r, -50.3, 81.4))


tx580_r3: Adapter = partial(scale_shift_clamp, 0.9949, 0.05, -48.0, 116.8)


def hx658_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9966), 0.49), -35.9, 110.8)


px706_r2: Adapter = Calibrator(1.0031, -0.47, -25.8, 116.3)


@calibrate(MODELS, "gale/ax287-r4")

def ax287_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0146), -0.23), -57.7, 93.0)


def ax837_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, -0.46), lambda r: bounded(r, -50.5, 82.1))


ax561_r3: Adapter = linear(1.0136, 0.18, -54.4, 118.6)


def px698_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0136), -0.27), -44.0, 89.8)


px550_r3: Adapter = Calibrator(0.9878, -0.26, -54.4, 108.8)


@calibrate(MODELS, "gale/hx593-r2")

def hx593_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9948), -0.56), -40.0, 118.2)


def ax430_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9897), lambda r: shifted(r, -0.44), lambda r: bounded(r, -45.7, 85.1))


px397_r2: Adapter = partial(scale_shift_clamp, 1.0043, -0.33, -57.0, 105.8)


def ax575_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9988), 0.07), -20.4, 114.5)


tx729_r3: Adapter = Calibrator(0.9972, -0.36, -37.2, 112.1)


@calibrate(MODELS, "gale/wx987-r3")

def wx987_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9965), 0.25), -50.7, 94.1)


def ax570_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, -0.43), lambda r: bounded(r, -22.7, 112.9))


hx805_r2: Adapter = linear(1.007, 0.55, -44.0, 114.5)


def wx458_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9856), -0.05), -33.1, 103.2)


hx239_r3: Adapter = Calibrator(0.993, -0.2, -44.4, 102.8)


@calibrate(MODELS, "gale/tx699-r4")

def tx699_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9929), -0.06), -26.4, 119.2)


def bx963_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, -0.03), lambda r: bounded(r, -57.5, 101.5))


ax182_r3: Adapter = partial(scale_shift_clamp, 0.9952, -0.52, -23.5, 93.4)


def ax630_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9976), 0.32), -39.4, 97.4)


ax421_r3: Adapter = Calibrator(1.0108, 0.3, -21.0, 83.3)


@calibrate(MODELS, "gale/px132-r2")

def px132_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9953), 0.35), -53.6, 101.9)


def ax574_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, -0.5), lambda r: bounded(r, -41.9, 101.3))


bx191_r1: Adapter = linear(1.0007, 0.42, -52.0, 117.4)


def px187_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9973), -0.24), -38.5, 90.6)


tx485_r4: Adapter = Calibrator(0.9932, 0.47, -24.8, 118.3)


@calibrate(MODELS, "gale/hx259-r1")

def hx259_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9953), 0.06), -60.0, 92.6)


def hx560_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, 0.37), lambda r: bounded(r, -48.8, 83.6))


hx263_r3: Adapter = partial(scale_shift_clamp, 1.0028, -0.5, -53.8, 107.3)


def hx726_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9939), -0.49), -24.9, 84.0)


wx211_r3: Adapter = Calibrator(1.0032, 0.42, -20.3, 94.8)


@calibrate(MODELS, "gale/wx900-r4")

def wx900_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9907), -0.59), -38.2, 111.8)


def bx28_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, -0.42), lambda r: bounded(r, -31.7, 108.4))


ax986_r4: Adapter = linear(0.9951, -0.1, -59.4, 96.6)


def ax670_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0112), 0.59), -25.7, 82.1)


tx865_r4: Adapter = Calibrator(0.9863, 0.39, -31.1, 88.7)


@calibrate(MODELS, "gale/hx263-r1")

def hx263_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0025), 0.11), -48.2, 104.5)


def hx299_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, -0.17), lambda r: bounded(r, -43.3, 109.0))


hx879_r2: Adapter = partial(scale_shift_clamp, 0.9935, 0.24, -43.4, 93.8)


def px727_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9984), -0.55), -50.0, 119.8)


wx512_r2: Adapter = Calibrator(0.9899, 0.18, -52.3, 119.2)


@calibrate(MODELS, "gale/px803-r4")

def px803_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.988), -0.55), -59.8, 118.6)


def ax626_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, 0.27), lambda r: bounded(r, -46.0, 97.9))


hx291_r2: Adapter = linear(1.0069, 0.12, -23.5, 117.8)


def wx827_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9912), -0.35), -41.4, 81.3)


ax86_r2: Adapter = Calibrator(0.9964, -0.04, -28.5, 92.6)


@calibrate(MODELS, "gale/px356-r1")

def px356_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0126), 0.41), -33.1, 117.8)


def hx4_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, -0.39), lambda r: bounded(r, -59.2, 92.0))


ax936_r3: Adapter = partial(scale_shift_clamp, 0.9854, -0.5, -20.9, 116.9)


def px576_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9965), 0.53), -40.4, 111.0)


ax234_r4: Adapter = Calibrator(1.0148, -0.51, -33.5, 112.7)


@calibrate(MODELS, "gale/px673-r2")

def px673_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0117), 0.58), -33.1, 105.6)


def px841_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, -0.14), lambda r: bounded(r, -60.0, 117.7))


tx839_r4: Adapter = linear(1.0092, 0.03, -43.5, 107.9)


def px226_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0095), 0.35), -56.0, 95.8)


tx314_r2: Adapter = Calibrator(1.0097, 0.02, -53.9, 85.7)


@calibrate(MODELS, "gale/bx575-r1")

def bx575_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0109), -0.24), -44.6, 110.3)


def px180_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, -0.51), lambda r: bounded(r, -41.1, 83.5))


wx309_r4: Adapter = partial(scale_shift_clamp, 1.0011, 0.08, -50.2, 118.1)


def px725_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0031), -0.09), -29.9, 100.9)


tx825_r3: Adapter = Calibrator(1.01, -0.59, -42.9, 103.8)


@calibrate(MODELS, "gale/bx955-r1")

def bx955_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9876), -0.24), -25.7, 86.2)


def wx86_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, -0.01), lambda r: bounded(r, -36.7, 118.4))


tx161_r2: Adapter = linear(1.0104, 0.33, -47.5, 98.0)


def px632_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9944), -0.23), -32.5, 103.8)


bx48_r3: Adapter = Calibrator(0.9993, 0.14, -34.4, 109.2)


@calibrate(MODELS, "gale/wx919-r1")

def wx919_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0024), -0.57), -49.4, 87.7)


def px507_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, 0.57), lambda r: bounded(r, -41.8, 119.5))


ax58_r3: Adapter = partial(scale_shift_clamp, 0.9935, -0.11, -47.1, 98.1)


def hx835_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9941), -0.35), -50.9, 101.2)


wx714_r4: Adapter = Calibrator(0.9865, 0.59, -39.8, 104.2)


@calibrate(MODELS, "gale/hx965-r4")

def hx965_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0093), 0.43), -56.0, 118.7)


def px453_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, -0.08), lambda r: bounded(r, -46.3, 94.2))


hx251_r2: Adapter = linear(1.0066, 0.05, -39.6, 112.2)


def wx837_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9911), -0.14), -28.4, 95.8)


px435_r2: Adapter = Calibrator(0.9952, -0.24, -59.6, 109.5)


@calibrate(MODELS, "gale/hx126-r1")

def hx126_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0136), 0.55), -50.7, 114.0)


def px253_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, -0.4), lambda r: bounded(r, -34.1, 112.8))


px376_r3: Adapter = partial(scale_shift_clamp, 0.9948, 0.33, -48.5, 111.1)


def bx7_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9941), 0.42), -39.3, 93.1)


ax974_r2: Adapter = Calibrator(1.0111, -0.04, -26.6, 107.4)


@calibrate(MODELS, "gale/hx726-r2")

def hx726_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0144), -0.06), -21.9, 109.2)


def ax704_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, 0.52), lambda r: bounded(r, -34.1, 100.7))


tx273_r1: Adapter = linear(1.0043, 0.19, -20.3, 111.8)


def ax71_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9856), -0.1), -24.2, 99.0)


wx763_r2: Adapter = Calibrator(1.01, -0.38, -48.5, 112.8)


@calibrate(MODELS, "gale/wx489-r1")

def wx489_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0034), -0.57), -37.6, 118.4)


def px715_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, 0.24), lambda r: bounded(r, -59.9, 90.2))


bx668_r2: Adapter = partial(scale_shift_clamp, 1.0073, 0.24, -31.1, 106.9)


def ax592_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.012), -0.48), -27.2, 100.9)


wx631_r3: Adapter = Calibrator(1.0049, 0.39, -52.1, 109.4)


@calibrate(MODELS, "gale/px154-r4")

def px154_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9958), -0.27), -46.2, 95.7)


def hx141_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, -0.45), lambda r: bounded(r, -36.9, 81.7))


wx2_r3: Adapter = linear(1.0076, 0.52, -23.3, 81.9)


def px192_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9851), 0.05), -38.7, 106.6)


wx760_r3: Adapter = Calibrator(1.0071, -0.57, -36.3, 87.2)


@calibrate(MODELS, "gale/wx252-r2")

def wx252_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0143), 0.44), -25.0, 86.6)


def bx445_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, -0.33), lambda r: bounded(r, -59.7, 112.6))


ax607_r1: Adapter = partial(scale_shift_clamp, 0.985, -0.06, -30.9, 110.5)


def bx114_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9945), -0.01), -20.1, 88.3)


px264_r3: Adapter = Calibrator(0.9995, 0.08, -26.2, 103.3)


@calibrate(MODELS, "gale/bx352-r2")

def bx352_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0137), -0.08), -58.1, 91.1)


def wx443_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.26), lambda r: bounded(r, -46.4, 107.8))


px892_r1: Adapter = linear(1.0126, 0.09, -43.8, 104.9)


def hx557_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9932), -0.14), -21.4, 116.4)


hx727_r1: Adapter = Calibrator(1.001, 0.16, -46.6, 89.7)


@calibrate(MODELS, "gale/px839-r2")

def px839_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0137), -0.49), -41.9, 97.4)


def wx540_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, 0.1), lambda r: bounded(r, -45.6, 102.2))


bx638_r1: Adapter = partial(scale_shift_clamp, 1.0122, 0.31, -34.2, 92.0)


def px82_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9996), -0.54), -43.9, 119.8)


ax859_r1: Adapter = Calibrator(0.9892, -0.16, -36.6, 106.9)


@calibrate(MODELS, "gale/ax411-r4")

def ax411_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.985), 0.36), -23.8, 101.2)


def bx862_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.23), lambda r: bounded(r, -30.0, 83.3))


px264_r1: Adapter = linear(0.9898, 0.34, -37.2, 84.4)


def tx324_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0082), -0.46), -25.1, 99.0)


ax108_r1: Adapter = Calibrator(1.0105, 0.51, -24.1, 117.3)


@calibrate(MODELS, "gale/wx320-r2")

def wx320_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9982), 0.46), -51.9, 101.6)


def hx447_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, -0.24), lambda r: bounded(r, -49.6, 108.2))


hx475_r1: Adapter = partial(scale_shift_clamp, 0.9895, -0.41, -51.3, 110.1)


def px580_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0096), 0.25), -21.3, 90.9)


bx240_r2: Adapter = Calibrator(1.0039, -0.3, -57.3, 93.9)


@calibrate(MODELS, "gale/tx586-r3")

def tx586_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.993), 0.34), -31.7, 115.7)


def bx842_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, 0.51), lambda r: bounded(r, -36.0, 101.0))


px442_r1: Adapter = linear(1.0045, -0.22, -53.1, 85.4)


def tx428_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9936), 0.17), -52.1, 99.9)


bx784_r3: Adapter = Calibrator(0.9852, 0.44, -37.0, 86.2)


@calibrate(MODELS, "gale/ax997-r1")

def ax997_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9893), -0.23), -58.0, 103.8)


def px479_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, 0.52), lambda r: bounded(r, -52.8, 105.0))


bx530_r2: Adapter = partial(scale_shift_clamp, 0.9884, 0.08, -50.5, 92.2)


def px208_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0148), 0.29), -55.2, 102.4)


tx928_r3: Adapter = Calibrator(1.0085, 0.19, -46.4, 86.0)


@calibrate(MODELS, "gale/wx137-r4")

def wx137_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0009), 0.22), -47.4, 112.4)


def wx996_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, 0.24), lambda r: bounded(r, -24.1, 87.1))


ax786_r3: Adapter = linear(0.9965, 0.3, -20.7, 82.8)


def wx891_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0073), -0.51), -26.4, 108.4)


tx766_r2: Adapter = Calibrator(1.0136, 0.29, -33.0, 106.5)


@calibrate(MODELS, "gale/tx271-r4")

def tx271_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9866), -0.2), -51.3, 84.6)


def px512_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, -0.03), lambda r: bounded(r, -22.8, 84.8))


px578_r1: Adapter = partial(scale_shift_clamp, 0.9931, 0.02, -32.4, 106.5)


def tx662_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9872), -0.33), -27.8, 85.8)


wx232_r1: Adapter = Calibrator(0.9851, 0.43, -47.8, 117.9)


@calibrate(MODELS, "gale/bx425-r4")

def bx425_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0011), -0.47), -32.2, 87.2)


def px634_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, 0.59), lambda r: bounded(r, -34.0, 116.6))


hx831_r3: Adapter = linear(0.9979, 0.34, -33.4, 107.8)


def tx365_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9972), -0.05), -27.4, 84.2)


tx9_r2: Adapter = Calibrator(0.9937, 0.57, -25.5, 95.6)


@calibrate(MODELS, "gale/bx68-r4")

def bx68_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9918), -0.13), -28.1, 85.0)


def hx799_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.51), lambda r: bounded(r, -30.8, 119.8))


px304_r4: Adapter = partial(scale_shift_clamp, 0.9931, -0.33, -39.1, 82.6)


def bx865_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.006), -0.09), -47.7, 97.7)


bx114_r2: Adapter = Calibrator(0.992, -0.24, -36.3, 113.9)


@calibrate(MODELS, "gale/wx691-r2")

def wx691_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9874), 0.2), -29.9, 81.3)


def wx183_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, 0.15), lambda r: bounded(r, -33.9, 106.3))


ax869_r3: Adapter = linear(1.013, -0.36, -23.5, 89.1)


def hx525_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0025), 0.22), -39.5, 80.5)


ax843_r2: Adapter = Calibrator(1.004, 0.47, -33.1, 90.1)


@calibrate(MODELS, "gale/px575-r2")

def px575_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0109), -0.22), -34.4, 117.7)


def ax518_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, 0.11), lambda r: bounded(r, -37.9, 84.3))


bx673_r3: Adapter = partial(scale_shift_clamp, 0.9957, -0.1, -24.5, 105.9)


def ax751_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0027), 0.29), -38.1, 99.9)


px926_r3: Adapter = Calibrator(0.9982, -0.19, -50.6, 98.5)


@calibrate(MODELS, "gale/hx778-r2")

def hx778_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.99), 0.35), -21.4, 80.6)


def ax16_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.11), lambda r: bounded(r, -43.8, 118.2))


hx57_r4: Adapter = linear(0.9859, 0.34, -37.0, 104.1)


def tx846_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9955), -0.16), -51.1, 89.4)


px603_r3: Adapter = Calibrator(0.992, -0.07, -36.4, 81.2)


@calibrate(MODELS, "gale/px515-r4")

def px515_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.998), -0.31), -31.2, 102.4)


def tx11_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, 0.41), lambda r: bounded(r, -39.0, 103.2))


wx146_r2: Adapter = partial(scale_shift_clamp, 1.0128, 0.28, -27.4, 90.1)


def tx307_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.996), 0.39), -53.3, 104.9)


tx210_r3: Adapter = Calibrator(1.0121, 0.17, -40.1, 109.0)


@calibrate(MODELS, "gale/ax508-r1")

def ax508_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0057), 0.18), -26.1, 85.4)


def tx310_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, -0.6), lambda r: bounded(r, -26.5, 96.1))


hx341_r2: Adapter = linear(1.0125, -0.16, -39.3, 94.8)


def bx757_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0), 0.15), -35.1, 117.5)


ax442_r2: Adapter = Calibrator(0.9901, -0.09, -53.7, 110.8)


@calibrate(MODELS, "gale/px555-r3")

def px555_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0119), -0.42), -52.7, 98.7)


def ax195_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, 0.15), lambda r: bounded(r, -50.9, 94.3))


tx761_r3: Adapter = partial(scale_shift_clamp, 0.9883, 0.3, -42.3, 95.5)


def bx34_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0002), 0.55), -43.9, 106.7)


wx72_r2: Adapter = Calibrator(0.9908, 0.42, -54.5, 94.5)


@calibrate(MODELS, "gale/wx97-r1")

def wx97_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9932), 0.6), -33.6, 89.3)


def bx842_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, -0.12), lambda r: bounded(r, -51.6, 99.6))


wx167_r2: Adapter = linear(0.9881, -0.57, -40.8, 88.3)


def px558_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0141), -0.03), -42.7, 80.6)


wx80_r2: Adapter = Calibrator(0.9973, 0.44, -51.0, 87.9)


@calibrate(MODELS, "gale/bx661-r3")

def bx661_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0041), 0.59), -20.0, 99.6)


def bx391_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, -0.3), lambda r: bounded(r, -58.6, 110.2))


ax866_r4: Adapter = partial(scale_shift_clamp, 0.9942, -0.56, -43.2, 112.2)


def bx569_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0092), 0.09), -25.7, 109.8)


wx673_r2: Adapter = Calibrator(0.9966, -0.3, -42.3, 113.5)


@calibrate(MODELS, "gale/wx761-r1")

def wx761_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.015), 0.29), -59.8, 85.6)


def hx348_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, 0.31), lambda r: bounded(r, -51.1, 93.4))


ax261_r4: Adapter = linear(0.9976, 0.23, -49.6, 92.5)


def hx946_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.989), -0.05), -56.5, 94.4)


ax111_r4: Adapter = Calibrator(0.9931, -0.02, -46.4, 94.9)


@calibrate(MODELS, "gale/ax385-r1")

def ax385_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9914), 0.18), -26.3, 92.6)


def wx390_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, 0.48), lambda r: bounded(r, -37.0, 80.5))


px757_r1: Adapter = partial(scale_shift_clamp, 1.0057, -0.06, -39.8, 104.4)


def wx641_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0133), 0.39), -34.0, 96.9)


tx474_r2: Adapter = Calibrator(1.0117, -0.29, -40.4, 107.5)


@calibrate(MODELS, "gale/tx344-r2")

def tx344_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0101), 0.44), -28.8, 87.4)


def hx602_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, -0.43), lambda r: bounded(r, -21.3, 107.5))


hx714_r3: Adapter = linear(1.0029, 0.17, -47.1, 102.6)


def hx577_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0056), 0.44), -55.8, 118.0)


tx124_r4: Adapter = Calibrator(0.9889, -0.57, -20.5, 101.0)


@calibrate(MODELS, "gale/tx95-r2")

def tx95_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0102), 0.57), -58.3, 119.9)


def tx15_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, -0.53), lambda r: bounded(r, -44.2, 97.4))


px14_r4: Adapter = partial(scale_shift_clamp, 0.9886, 0.23, -54.2, 100.4)


def bx875_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0144), -0.13), -42.9, 113.1)


px556_r2: Adapter = Calibrator(1.0003, 0.09, -43.3, 106.6)


@calibrate(MODELS, "gale/tx106-r3")

def tx106_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0133), 0.46), -27.6, 99.4)


def ax934_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, 0.54), lambda r: bounded(r, -32.0, 114.9))


wx712_r3: Adapter = linear(1.0031, 0.14, -43.1, 105.1)


def ax222_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0044), 0.15), -31.6, 100.0)


bx443_r3: Adapter = Calibrator(0.9912, -0.27, -33.0, 107.1)


@calibrate(MODELS, "gale/px411-r2")

def px411_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9882), -0.25), -53.8, 109.2)


def px843_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, 0.17), lambda r: bounded(r, -40.8, 119.2))


wx550_r4: Adapter = partial(scale_shift_clamp, 1.0103, 0.19, -31.6, 107.1)


def hx44_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0132), 0.04), -32.0, 110.8)


wx474_r2: Adapter = Calibrator(1.0112, -0.51, -46.5, 82.0)


@calibrate(MODELS, "gale/bx947-r3")

def bx947_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0128), 0.43), -56.6, 81.7)


def ax540_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, -0.03), lambda r: bounded(r, -30.2, 104.9))


wx296_r2: Adapter = linear(0.9978, -0.55, -45.7, 81.7)


def ax590_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9858), -0.56), -21.1, 116.2)


ax854_r1: Adapter = Calibrator(1.0106, 0.1, -47.5, 105.7)


@calibrate(MODELS, "gale/px448-r2")

def px448_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9918), -0.2), -44.5, 112.7)


def ax157_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9984), lambda r: shifted(r, 0.15), lambda r: bounded(r, -52.2, 114.9))


tx968_r2: Adapter = partial(scale_shift_clamp, 1.0112, 0.13, -55.2, 80.7)


def bx723_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0066), -0.44), -39.1, 105.4)


px600_r4: Adapter = Calibrator(0.987, 0.16, -39.5, 117.4)


@calibrate(MODELS, "gale/bx139-r2")

def bx139_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0044), -0.4), -43.0, 115.8)


def hx927_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, -0.09), lambda r: bounded(r, -27.5, 80.2))


hx143_r2: Adapter = linear(0.9928, 0.26, -40.7, 84.0)


def bx764_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9982), 0.43), -26.6, 91.5)


px367_r4: Adapter = Calibrator(0.9936, 0.3, -31.5, 82.7)


@calibrate(MODELS, "gale/hx281-r2")

def hx281_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0141), 0.1), -25.1, 106.9)


def ax555_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9994), lambda r: shifted(r, 0.09), lambda r: bounded(r, -27.9, 119.9))


wx885_r2: Adapter = partial(scale_shift_clamp, 0.9994, -0.52, -49.1, 87.0)


def hx406_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9989), -0.59), -59.5, 97.9)


px973_r4: Adapter = Calibrator(1.0053, 0.11, -22.5, 104.2)


@calibrate(MODELS, "gale/hx743-r4")

def hx743_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9975), -0.07), -50.5, 103.1)


def wx482_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, -0.47), lambda r: bounded(r, -35.5, 115.6))


bx217_r1: Adapter = linear(1.0149, 0.52, -50.5, 111.7)


def hx789_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9988), -0.37), -41.8, 115.5)


tx202_r1: Adapter = Calibrator(1.0137, 0.09, -21.9, 119.8)


@calibrate(MODELS, "gale/wx153-r4")

def wx153_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0011), 0.34), -28.1, 85.5)


def hx339_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, -0.38), lambda r: bounded(r, -51.3, 89.6))


ax766_r4: Adapter = partial(scale_shift_clamp, 1.0141, -0.36, -28.6, 113.5)


def ax8_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0055), 0.59), -41.5, 116.9)


hx959_r4: Adapter = Calibrator(1.0135, 0.02, -42.0, 113.1)


@calibrate(MODELS, "gale/wx256-r3")

def wx256_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0081), -0.16), -55.5, 95.6)


def px380_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, 0.54), lambda r: bounded(r, -51.7, 119.0))


hx607_r3: Adapter = linear(1.0046, 0.0, -59.2, 116.5)


def tx3_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0033), -0.15), -49.2, 86.9)


ax424_r4: Adapter = Calibrator(0.997, 0.36, -48.0, 113.2)


@calibrate(MODELS, "gale/px532-r1")

def px532_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0127), -0.15), -25.8, 110.0)


def px526_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, 0.1), lambda r: bounded(r, -50.8, 94.6))


bx559_r1: Adapter = partial(scale_shift_clamp, 1.0113, -0.01, -28.4, 115.0)


def wx566_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0105), -0.34), -31.2, 99.7)


bx319_r4: Adapter = Calibrator(0.9945, -0.57, -34.1, 83.8)


@calibrate(MODELS, "gale/ax53-r1")

def ax53_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9949), 0.43), -39.2, 105.5)


def ax336_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, 0.58), lambda r: bounded(r, -42.4, 107.0))


bx474_r3: Adapter = linear(1.0002, -0.0, -23.5, 114.0)


def bx61_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9948), 0.23), -46.0, 93.3)


hx688_r4: Adapter = Calibrator(0.9951, -0.55, -52.4, 92.1)


@calibrate(MODELS, "gale/tx542-r3")

def tx542_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9961), 0.42), -32.4, 82.8)


def px985_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, -0.57), lambda r: bounded(r, -43.7, 86.9))


wx516_r4: Adapter = partial(scale_shift_clamp, 0.9924, -0.09, -35.1, 83.1)


def px790_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0019), -0.41), -42.2, 105.6)


tx63_r4: Adapter = Calibrator(0.9949, 0.19, -31.9, 94.7)


@calibrate(MODELS, "gale/px85-r3")

def px85_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9979), -0.1), -47.2, 92.9)


def wx621_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, -0.06), lambda r: bounded(r, -26.5, 111.7))


bx6_r2: Adapter = linear(1.0018, -0.1, -53.1, 102.1)


def ax792_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9952), 0.38), -48.2, 118.9)


wx942_r4: Adapter = Calibrator(1.0105, -0.02, -32.5, 98.0)


@calibrate(MODELS, "gale/px70-r1")

def px70_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9951), -0.07), -40.1, 117.5)


def hx707_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, -0.07), lambda r: bounded(r, -36.1, 110.3))


bx673_r4: Adapter = partial(scale_shift_clamp, 1.0065, 0.33, -53.0, 107.5)


def bx885_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0015), 0.54), -49.2, 93.9)


ax998_r4: Adapter = Calibrator(0.9984, -0.1, -32.4, 99.0)


@calibrate(MODELS, "gale/ax87-r4")

def ax87_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.997), -0.07), -48.4, 85.3)


def wx200_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, -0.44), lambda r: bounded(r, -44.7, 88.3))


ax412_r2: Adapter = linear(1.0135, -0.16, -55.5, 107.6)


def px951_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9921), -0.12), -49.0, 102.0)


px187_r1: Adapter = Calibrator(0.99, -0.17, -30.9, 113.0)


@calibrate(MODELS, "gale/tx406-r3")

def tx406_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0053), -0.13), -25.9, 102.7)


def px696_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, -0.23), lambda r: bounded(r, -25.9, 93.7))


tx264_r3: Adapter = partial(scale_shift_clamp, 0.9924, 0.26, -26.8, 89.5)


def hx529_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9929), -0.2), -56.5, 116.4)


hx380_r2: Adapter = Calibrator(0.992, -0.26, -50.4, 89.6)


@calibrate(MODELS, "gale/hx825-r3")

def hx825_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9996), 0.16), -41.4, 95.1)


def wx493_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, 0.52), lambda r: bounded(r, -38.3, 101.3))


bx837_r4: Adapter = linear(1.0011, -0.29, -46.6, 104.7)


def hx262_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9985), 0.34), -58.8, 81.7)


wx676_r3: Adapter = Calibrator(0.9888, -0.39, -50.5, 111.8)


@calibrate(MODELS, "gale/ax103-r2")

def ax103_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0088), 0.02), -44.7, 108.0)


def bx110_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, 0.31), lambda r: bounded(r, -31.3, 99.3))


hx875_r4: Adapter = partial(scale_shift_clamp, 1.0004, 0.31, -25.9, 113.1)


def bx177_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9917), -0.32), -46.1, 91.7)


hx252_r2: Adapter = Calibrator(1.0034, 0.19, -39.8, 115.9)


@calibrate(MODELS, "gale/ax143-r2")

def ax143_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0032), -0.46), -23.0, 97.0)


def px51_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.36), lambda r: bounded(r, -30.7, 90.8))


wx914_r1: Adapter = linear(1.0094, -0.14, -47.7, 107.3)


def hx493_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9886), 0.39), -26.1, 90.6)


tx603_r4: Adapter = Calibrator(1.0018, 0.45, -32.4, 115.4)


@calibrate(MODELS, "gale/wx307-r4")

def wx307_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0003), 0.04), -31.2, 120.0)


def tx552_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, 0.15), lambda r: bounded(r, -40.5, 117.5))


hx440_r2: Adapter = partial(scale_shift_clamp, 1.0029, -0.45, -50.4, 100.7)


def wx355_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0141), -0.44), -35.7, 98.4)


bx472_r2: Adapter = Calibrator(1.0117, -0.13, -36.9, 88.5)


@calibrate(MODELS, "gale/tx823-r3")

def tx823_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9946), 0.16), -30.4, 106.5)


def tx929_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, 0.36), lambda r: bounded(r, -49.8, 83.1))


wx639_r1: Adapter = linear(0.9859, 0.02, -58.7, 84.6)


def wx292_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0033), -0.08), -45.9, 98.0)


hx662_r2: Adapter = Calibrator(1.0076, 0.02, -23.0, 91.0)


@calibrate(MODELS, "gale/ax313-r1")

def ax313_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9944), -0.51), -29.4, 97.8)


def ax947_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, -0.47), lambda r: bounded(r, -42.7, 91.2))


ax489_r1: Adapter = partial(scale_shift_clamp, 0.9912, 0.01, -51.9, 94.8)


def tx327_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.014), 0.4), -51.0, 95.2)


hx208_r4: Adapter = Calibrator(0.9945, -0.49, -23.0, 95.3)


@calibrate(MODELS, "gale/wx583-r2")

def wx583_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9879), 0.42), -20.5, 97.7)


def bx623_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.35), lambda r: bounded(r, -45.9, 96.6))


ax652_r2: Adapter = linear(0.995, -0.59, -26.9, 93.0)


def px800_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9936), 0.42), -44.6, 116.4)


hx779_r2: Adapter = Calibrator(0.9969, 0.09, -46.7, 117.4)


@calibrate(MODELS, "gale/tx525-r4")

def tx525_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0093), 0.5), -57.3, 95.9)


def bx27_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, -0.32), lambda r: bounded(r, -49.1, 116.8))


px312_r3: Adapter = partial(scale_shift_clamp, 0.9895, -0.05, -41.1, 117.2)


def tx91_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9997), -0.14), -44.2, 112.5)


px171_r2: Adapter = Calibrator(1.0109, 0.22, -35.9, 92.1)


@calibrate(MODELS, "gale/hx71-r2")

def hx71_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9927), -0.05), -45.1, 101.3)


def bx182_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, -0.58), lambda r: bounded(r, -26.2, 107.2))


ax107_r4: Adapter = linear(0.9927, 0.04, -27.3, 119.9)


def bx341_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0041), 0.14), -52.1, 80.1)


px210_r4: Adapter = Calibrator(1.0052, -0.2, -23.0, 112.5)


@calibrate(MODELS, "gale/tx733-r2")

def tx733_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9937), 0.44), -53.6, 100.2)


def ax431_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, 0.2), lambda r: bounded(r, -59.2, 82.9))


hx396_r1: Adapter = partial(scale_shift_clamp, 1.0128, 0.25, -39.7, 91.0)


def tx348_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9945), 0.02), -21.5, 101.3)


hx187_r2: Adapter = Calibrator(1.0034, 0.38, -22.1, 81.4)


@calibrate(MODELS, "gale/wx189-r1")

def wx189_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0058), 0.35), -37.2, 92.9)


def tx10_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, 0.3), lambda r: bounded(r, -49.9, 112.7))


tx560_r1: Adapter = linear(0.9921, -0.51, -35.3, 114.1)


def bx136_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0133), 0.44), -38.4, 82.2)


px622_r3: Adapter = Calibrator(1.0138, 0.4, -40.3, 95.9)


@calibrate(MODELS, "gale/hx624-r4")

def hx624_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0148), -0.34), -27.9, 92.8)


def bx894_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.16), lambda r: bounded(r, -57.8, 99.1))


bx543_r2: Adapter = partial(scale_shift_clamp, 1.006, 0.38, -34.0, 82.9)


def tx809_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9902), -0.53), -21.6, 88.6)


tx985_r3: Adapter = Calibrator(1.0071, 0.03, -21.7, 104.0)


@calibrate(MODELS, "gale/px523-r2")

def px523_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9864), 0.43), -38.1, 98.9)


def wx288_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, 0.58), lambda r: bounded(r, -20.3, 114.7))


hx160_r1: Adapter = linear(1.0053, 0.41, -49.7, 106.6)


def tx786_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9995), -0.33), -44.2, 101.2)


hx979_r1: Adapter = Calibrator(0.9883, -0.57, -50.6, 84.5)


@calibrate(MODELS, "gale/px978-r3")

def px978_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0073), 0.23), -27.3, 93.8)


def px931_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, 0.05), lambda r: bounded(r, -50.3, 105.4))


bx999_r1: Adapter = partial(scale_shift_clamp, 1.0141, 0.24, -41.8, 118.4)


def ax666_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0086), 0.31), -30.9, 88.7)


hx303_r2: Adapter = Calibrator(1.0062, 0.39, -42.3, 80.2)


@calibrate(MODELS, "gale/bx378-r4")

def bx378_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0092), 0.05), -32.3, 117.7)


def tx940_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, -0.46), lambda r: bounded(r, -29.1, 119.4))


ax394_r2: Adapter = linear(0.9875, -0.58, -30.7, 113.7)


def ax301_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0135), -0.39), -50.9, 104.0)


tx811_r2: Adapter = Calibrator(0.9967, 0.07, -34.7, 98.1)


@calibrate(MODELS, "gale/hx335-r3")

def hx335_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9867), -0.55), -21.3, 114.8)


def bx626_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, -0.18), lambda r: bounded(r, -21.0, 101.7))


ax709_r3: Adapter = partial(scale_shift_clamp, 0.9941, 0.42, -55.2, 97.0)


def wx319_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0109), 0.36), -51.3, 114.0)


wx142_r2: Adapter = Calibrator(0.999, 0.06, -38.6, 115.4)


@calibrate(MODELS, "gale/px35-r4")

def px35_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9854), 0.29), -28.7, 92.2)


def px233_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.4), lambda r: bounded(r, -54.6, 97.0))


ax778_r2: Adapter = linear(1.0012, -0.16, -44.8, 112.1)


def ax868_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9944), 0.42), -43.9, 114.4)


bx430_r4: Adapter = Calibrator(1.0075, -0.26, -36.3, 100.5)


@calibrate(MODELS, "gale/bx24-r3")

def bx24_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0063), 0.18), -43.6, 116.1)


def tx633_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, 0.33), lambda r: bounded(r, -29.7, 108.1))


hx416_r3: Adapter = partial(scale_shift_clamp, 0.9896, 0.0, -32.3, 80.7)


def ax860_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9955), -0.33), -56.2, 107.1)


hx550_r3: Adapter = Calibrator(1.0085, -0.12, -56.2, 110.4)


@calibrate(MODELS, "gale/bx692-r4")

def bx692_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9861), 0.35), -46.7, 100.2)


MODELS.update({
    "gale/hx119-r3": hx119_r3,
    "gale/px974-r1": px974_r1,
    "gale/px708-r2": px708_r2,
    "gale/bx778-r1": bx778_r1,
    "gale/wx10-r2": wx10_r2,
    "gale/wx375-r3": wx375_r3,
    "gale/ax139-r3": ax139_r3,
    "gale/tx142-r2": tx142_r2,
    "gale/wx391-r1": wx391_r1,
    "gale/px586-r2": px586_r2,
    "gale/bx916-r3": bx916_r3,
    "gale/wx226-r3": wx226_r3,
    "gale/hx602-r3": hx602_r3,
    "gale/bx885-r4": bx885_r4,
    "gale/ax680-r4": ax680_r4,
    "gale/bx869-r1": bx869_r1,
    "gale/wx922-r3": wx922_r3,
    "gale/px7-r3": px7_r3,
    "gale/tx818-r4": tx818_r4,
    "gale/hx831-r4": hx831_r4,
    "gale/bx789-r4": bx789_r4,
    "gale/hx957-r1": hx957_r1,
    "gale/px311-r2": px311_r2,
    "gale/ax693-r3": ax693_r3,
    "gale/bx560-r2": bx560_r2,
    "gale/px519-r1": px519_r1,
    "gale/ax618-r1": ax618_r1,
    "gale/hx367-r3": hx367_r3,
    "gale/tx990-r3": tx990_r3,
    "gale/wx38-r1": wx38_r1,
    "gale/hx319-r3": hx319_r3,
    "gale/bx439-r3": bx439_r3,
    "gale/hx270-r1": hx270_r1,
    "gale/ax942-r1": ax942_r1,
    "gale/ax986-r3": ax986_r3,
    "gale/ax730-r2": ax730_r2,
    "gale/hx402-r2": hx402_r2,
    "gale/wx8-r3": wx8_r3,
    "gale/wx105-r3": wx105_r3,
    "gale/tx55-r4": tx55_r4,
    "gale/bx181-r3": bx181_r3,
    "gale/wx248-r3": wx248_r3,
    "gale/tx174-r1": tx174_r1,
    "gale/tx585-r2": tx585_r2,
    "gale/px476-r2": px476_r2,
    "gale/bx869-r3": bx869_r3,
    "gale/tx329-r1": tx329_r1,
    "gale/px445-r3": px445_r3,
    "gale/px252-r3": px252_r3,
    "gale/wx894-r4": wx894_r4,
    "gale/hx331-r3": hx331_r3,
    "gale/tx252-r1": tx252_r1,
    "gale/tx705-r3": tx705_r3,
    "gale/wx501-r4": wx501_r4,
    "gale/ax140-r1": ax140_r1,
    "gale/ax552-r2": ax552_r2,
    "gale/bx952-r1": bx952_r1,
    "gale/hx772-r2": hx772_r2,
    "gale/tx394-r1": tx394_r1,
    "gale/bx322-r3": bx322_r3,
    "gale/hx760-r4": hx760_r4,
    "gale/tx573-r4": tx573_r4,
    "gale/tx604-r2": tx604_r2,
    "gale/bx133-r3": bx133_r3,
    "gale/ax437-r3": ax437_r3,
    "gale/px889-r2": px889_r2,
    "gale/bx887-r2": bx887_r2,
    "gale/tx572-r4": tx572_r4,
    "gale/hx435-r3": hx435_r3,
    "gale/tx62-r3": tx62_r3,
    "gale/px209-r3": px209_r3,
    "gale/hx774-r4": hx774_r4,
    "gale/ax844-r4": ax844_r4,
    "gale/bx494-r2": bx494_r2,
    "gale/px349-r2": px349_r2,
    "gale/px262-r1": px262_r1,
    "gale/wx778-r3": wx778_r3,
    "gale/px829-r1": px829_r1,
    "gale/wx705-r3": wx705_r3,
    "gale/px9-r4": px9_r4,
    "gale/px578-r2": px578_r2,
    "gale/ax85-r3": ax85_r3,
    "gale/hx562-r1": hx562_r1,
    "gale/bx701-r4": bx701_r4,
    "gale/px10-r3": px10_r3,
    "gale/ax429-r3": ax429_r3,
    "gale/bx187-r1": bx187_r1,
    "gale/wx862-r1": wx862_r1,
    "gale/px893-r3": px893_r3,
    "gale/px346-r4": px346_r4,
    "gale/hx279-r4": hx279_r4,
    "gale/wx722-r1": wx722_r1,
    "gale/bx80-r4": bx80_r4,
    "gale/ax27-r4": ax27_r4,
    "gale/hx274-r2": hx274_r2,
    "gale/bx784-r4": bx784_r4,
    "gale/px686-r4": px686_r4,
    "gale/px676-r2": px676_r2,
    "gale/wx888-r3": wx888_r3,
    "gale/bx282-r4": bx282_r4,
    "gale/bx689-r4": bx689_r4,
    "gale/bx602-r3": bx602_r3,
    "gale/hx556-r3": hx556_r3,
    "gale/hx976-r3": hx976_r3,
    "gale/wx660-r4": wx660_r4,
    "gale/px315-r4": px315_r4,
    "gale/wx729-r4": wx729_r4,
    "gale/ax823-r1": ax823_r1,
    "gale/bx312-r2": bx312_r2,
    "gale/bx409-r1": bx409_r1,
    "gale/ax876-r4": ax876_r4,
    "gale/px798-r1": px798_r1,
    "gale/hx562-r4": hx562_r4,
    "gale/bx297-r1": bx297_r1,
    "gale/tx559-r2": tx559_r2,
    "gale/hx186-r4": hx186_r4,
    "gale/hx66-r4": hx66_r4,
    "gale/hx41-r1": hx41_r1,
    "gale/bx659-r2": bx659_r2,
    "gale/bx23-r1": bx23_r1,
    "gale/hx753-r2": hx753_r2,
    "gale/ax654-r2": ax654_r2,
    "gale/wx672-r1": wx672_r1,
    "gale/px752-r2": px752_r2,
    "gale/hx570-r3": hx570_r3,
    "gale/tx230-r3": tx230_r3,
    "gale/tx145-r3": tx145_r3,
    "gale/bx302-r4": bx302_r4,
    "gale/hx807-r2": hx807_r2,
    "gale/hx112-r3": hx112_r3,
    "gale/ax942-r2": ax942_r2,
    "gale/bx743-r4": bx743_r4,
    "gale/ax493-r3": ax493_r3,
    "gale/px94-r4": px94_r4,
    "gale/px992-r1": px992_r1,
    "gale/bx877-r1": bx877_r1,
    "gale/tx69-r3": tx69_r3,
    "gale/ax539-r3": ax539_r3,
    "gale/bx602-r4": bx602_r4,
    "gale/ax373-r1": ax373_r1,
    "gale/wx953-r2": wx953_r2,
    "gale/wx657-r4": wx657_r4,
    "gale/wx224-r2": wx224_r2,
    "gale/bx841-r4": bx841_r4,
    "gale/wx699-r4": wx699_r4,
    "gale/wx41-r4": wx41_r4,
    "gale/ax577-r4": ax577_r4,
    "gale/tx299-r1": tx299_r1,
    "gale/bx522-r2": bx522_r2,
    "gale/hx145-r4": hx145_r4,
    "gale/hx620-r3": hx620_r3,
    "gale/tx117-r3": tx117_r3,
    "gale/hx379-r3": hx379_r3,
    "gale/tx430-r4": tx430_r4,
    "gale/ax886-r1": ax886_r1,
    "gale/px178-r4": px178_r4,
    "gale/bx456-r4": bx456_r4,
    "gale/bx732-r1": bx732_r1,
    "gale/hx898-r3": hx898_r3,
    "gale/wx859-r4": wx859_r4,
    "gale/wx429-r3": wx429_r3,
    "gale/tx50-r2": tx50_r2,
    "gale/ax627-r2": ax627_r2,
    "gale/wx824-r1": wx824_r1,
    "gale/bx675-r3": bx675_r3,
    "gale/wx807-r2": wx807_r2,
    "gale/px284-r2": px284_r2,
    "gale/tx931-r3": tx931_r3,
    "gale/hx943-r1": hx943_r1,
    "gale/hx957-r4": hx957_r4,
    "gale/wx237-r2": wx237_r2,
    "gale/px792-r3": px792_r3,
    "gale/hx956-r2": hx956_r2,
    "gale/wx137-r3": wx137_r3,
    "gale/px459-r4": px459_r4,
    "gale/wx296-r3": wx296_r3,
    "gale/bx667-r2": bx667_r2,
    "gale/hx952-r3": hx952_r3,
    "gale/tx388-r1": tx388_r1,
    "gale/hx106-r2": hx106_r2,
    "gale/hx227-r4": hx227_r4,
    "gale/hx505-r4": hx505_r4,
    "gale/bx909-r2": bx909_r2,
    "gale/bx327-r4": bx327_r4,
    "gale/ax597-r4": ax597_r4,
    "gale/bx593-r1": bx593_r1,
    "gale/wx835-r3": wx835_r3,
    "gale/ax689-r2": ax689_r2,
    "gale/hx415-r4": hx415_r4,
    "gale/hx867-r4": hx867_r4,
    "gale/hx86-r2": hx86_r2,
    "gale/px394-r2": px394_r2,
    "gale/wx829-r2": wx829_r2,
    "gale/bx944-r1": bx944_r1,
    "gale/bx606-r1": bx606_r1,
    "gale/ax51-r1": ax51_r1,
    "gale/bx472-r1": bx472_r1,
    "gale/px113-r2": px113_r2,
    "gale/ax710-r1": ax710_r1,
    "gale/tx752-r4": tx752_r4,
    "gale/tx658-r3": tx658_r3,
    "gale/ax85-r4": ax85_r4,
    "gale/tx848-r3": tx848_r3,
    "gale/hx754-r4": hx754_r4,
    "gale/hx137-r4": hx137_r4,
    "gale/tx580-r3": tx580_r3,
    "gale/hx658-r4": hx658_r4,
    "gale/px706-r2": px706_r2,
    "gale/ax837-r3": ax837_r3,
    "gale/ax561-r3": ax561_r3,
    "gale/px698-r1": px698_r1,
    "gale/px550-r3": px550_r3,
    "gale/ax430-r3": ax430_r3,
    "gale/px397-r2": px397_r2,
    "gale/ax575-r2": ax575_r2,
    "gale/tx729-r3": tx729_r3,
    "gale/ax570-r1": ax570_r1,
    "gale/hx805-r2": hx805_r2,
    "gale/wx458-r3": wx458_r3,
    "gale/hx239-r3": hx239_r3,
    "gale/bx963-r2": bx963_r2,
    "gale/ax182-r3": ax182_r3,
    "gale/ax630-r2": ax630_r2,
    "gale/ax421-r3": ax421_r3,
    "gale/ax574-r4": ax574_r4,
    "gale/bx191-r1": bx191_r1,
    "gale/px187-r4": px187_r4,
    "gale/tx485-r4": tx485_r4,
    "gale/hx560-r3": hx560_r3,
    "gale/hx263-r3": hx263_r3,
    "gale/hx726-r4": hx726_r4,
    "gale/wx211-r3": wx211_r3,
    "gale/bx28-r4": bx28_r4,
    "gale/ax986-r4": ax986_r4,
    "gale/ax670-r1": ax670_r1,
    "gale/tx865-r4": tx865_r4,
    "gale/hx299-r3": hx299_r3,
    "gale/hx879-r2": hx879_r2,
    "gale/px727-r3": px727_r3,
    "gale/wx512-r2": wx512_r2,
    "gale/ax626-r2": ax626_r2,
    "gale/hx291-r2": hx291_r2,
    "gale/wx827-r2": wx827_r2,
    "gale/ax86-r2": ax86_r2,
    "gale/hx4-r1": hx4_r1,
    "gale/ax936-r3": ax936_r3,
    "gale/px576-r1": px576_r1,
    "gale/ax234-r4": ax234_r4,
    "gale/px841-r4": px841_r4,
    "gale/tx839-r4": tx839_r4,
    "gale/px226-r2": px226_r2,
    "gale/tx314-r2": tx314_r2,
    "gale/px180-r4": px180_r4,
    "gale/wx309-r4": wx309_r4,
    "gale/px725-r2": px725_r2,
    "gale/tx825-r3": tx825_r3,
    "gale/wx86-r3": wx86_r3,
    "gale/tx161-r2": tx161_r2,
    "gale/px632-r4": px632_r4,
    "gale/bx48-r3": bx48_r3,
    "gale/px507-r1": px507_r1,
    "gale/ax58-r3": ax58_r3,
    "gale/hx835-r4": hx835_r4,
    "gale/wx714-r4": wx714_r4,
    "gale/px453-r1": px453_r1,
    "gale/hx251-r2": hx251_r2,
    "gale/wx837-r1": wx837_r1,
    "gale/px435-r2": px435_r2,
    "gale/px253-r4": px253_r4,
    "gale/px376-r3": px376_r3,
    "gale/bx7-r4": bx7_r4,
    "gale/ax974-r2": ax974_r2,
    "gale/ax704-r3": ax704_r3,
    "gale/tx273-r1": tx273_r1,
    "gale/ax71-r1": ax71_r1,
    "gale/wx763-r2": wx763_r2,
    "gale/px715-r4": px715_r4,
    "gale/bx668-r2": bx668_r2,
    "gale/ax592-r4": ax592_r4,
    "gale/wx631-r3": wx631_r3,
    "gale/hx141-r2": hx141_r2,
    "gale/wx2-r3": wx2_r3,
    "gale/px192-r3": px192_r3,
    "gale/wx760-r3": wx760_r3,
    "gale/bx445-r1": bx445_r1,
    "gale/ax607-r1": ax607_r1,
    "gale/bx114-r3": bx114_r3,
    "gale/px264-r3": px264_r3,
    "gale/wx443-r1": wx443_r1,
    "gale/px892-r1": px892_r1,
    "gale/hx557-r3": hx557_r3,
    "gale/hx727-r1": hx727_r1,
    "gale/wx540-r3": wx540_r3,
    "gale/bx638-r1": bx638_r1,
    "gale/px82-r3": px82_r3,
    "gale/ax859-r1": ax859_r1,
    "gale/bx862-r3": bx862_r3,
    "gale/px264-r1": px264_r1,
    "gale/tx324-r4": tx324_r4,
    "gale/ax108-r1": ax108_r1,
    "gale/hx447-r1": hx447_r1,
    "gale/hx475-r1": hx475_r1,
    "gale/px580-r1": px580_r1,
    "gale/bx240-r2": bx240_r2,
    "gale/bx842-r1": bx842_r1,
    "gale/px442-r1": px442_r1,
    "gale/tx428-r2": tx428_r2,
    "gale/bx784-r3": bx784_r3,
    "gale/px479-r2": px479_r2,
    "gale/bx530-r2": bx530_r2,
    "gale/px208-r3": px208_r3,
    "gale/tx928-r3": tx928_r3,
    "gale/wx996-r1": wx996_r1,
    "gale/ax786-r3": ax786_r3,
    "gale/wx891-r4": wx891_r4,
    "gale/tx766-r2": tx766_r2,
    "gale/px512-r2": px512_r2,
    "gale/px578-r1": px578_r1,
    "gale/tx662-r3": tx662_r3,
    "gale/wx232-r1": wx232_r1,
    "gale/px634-r4": px634_r4,
    "gale/hx831-r3": hx831_r3,
    "gale/tx365-r4": tx365_r4,
    "gale/tx9-r2": tx9_r2,
    "gale/hx799-r1": hx799_r1,
    "gale/px304-r4": px304_r4,
    "gale/bx865-r1": bx865_r1,
    "gale/bx114-r2": bx114_r2,
    "gale/wx183-r4": wx183_r4,
    "gale/ax869-r3": ax869_r3,
    "gale/hx525-r2": hx525_r2,
    "gale/ax843-r2": ax843_r2,
    "gale/ax518-r2": ax518_r2,
    "gale/bx673-r3": bx673_r3,
    "gale/ax751-r1": ax751_r1,
    "gale/px926-r3": px926_r3,
    "gale/ax16-r1": ax16_r1,
    "gale/hx57-r4": hx57_r4,
    "gale/tx846-r2": tx846_r2,
    "gale/px603-r3": px603_r3,
    "gale/tx11-r4": tx11_r4,
    "gale/wx146-r2": wx146_r2,
    "gale/tx307-r4": tx307_r4,
    "gale/tx210-r3": tx210_r3,
    "gale/tx310-r1": tx310_r1,
    "gale/hx341-r2": hx341_r2,
    "gale/bx757-r1": bx757_r1,
    "gale/ax442-r2": ax442_r2,
    "gale/ax195-r3": ax195_r3,
    "gale/tx761-r3": tx761_r3,
    "gale/bx34-r3": bx34_r3,
    "gale/wx72-r2": wx72_r2,
    "gale/bx842-r3": bx842_r3,
    "gale/wx167-r2": wx167_r2,
    "gale/px558-r3": px558_r3,
    "gale/wx80-r2": wx80_r2,
    "gale/bx391-r1": bx391_r1,
    "gale/ax866-r4": ax866_r4,
    "gale/bx569-r2": bx569_r2,
    "gale/wx673-r2": wx673_r2,
    "gale/hx348-r2": hx348_r2,
    "gale/ax261-r4": ax261_r4,
    "gale/hx946-r2": hx946_r2,
    "gale/ax111-r4": ax111_r4,
    "gale/wx390-r1": wx390_r1,
    "gale/px757-r1": px757_r1,
    "gale/wx641-r4": wx641_r4,
    "gale/tx474-r2": tx474_r2,
    "gale/hx602-r1": hx602_r1,
    "gale/hx714-r3": hx714_r3,
    "gale/hx577-r3": hx577_r3,
    "gale/tx124-r4": tx124_r4,
    "gale/tx15-r2": tx15_r2,
    "gale/px14-r4": px14_r4,
    "gale/bx875-r4": bx875_r4,
    "gale/px556-r2": px556_r2,
    "gale/ax934-r4": ax934_r4,
    "gale/wx712-r3": wx712_r3,
    "gale/ax222-r4": ax222_r4,
    "gale/bx443-r3": bx443_r3,
    "gale/px843-r2": px843_r2,
    "gale/wx550-r4": wx550_r4,
    "gale/hx44-r1": hx44_r1,
    "gale/wx474-r2": wx474_r2,
    "gale/ax540-r1": ax540_r1,
    "gale/wx296-r2": wx296_r2,
    "gale/ax590-r1": ax590_r1,
    "gale/ax854-r1": ax854_r1,
    "gale/ax157-r3": ax157_r3,
    "gale/tx968-r2": tx968_r2,
    "gale/bx723-r4": bx723_r4,
    "gale/px600-r4": px600_r4,
    "gale/hx927-r3": hx927_r3,
    "gale/hx143-r2": hx143_r2,
    "gale/bx764-r2": bx764_r2,
    "gale/px367-r4": px367_r4,
    "gale/ax555-r1": ax555_r1,
    "gale/wx885-r2": wx885_r2,
    "gale/hx406-r4": hx406_r4,
    "gale/px973-r4": px973_r4,
    "gale/wx482-r4": wx482_r4,
    "gale/bx217-r1": bx217_r1,
    "gale/hx789-r3": hx789_r3,
    "gale/tx202-r1": tx202_r1,
    "gale/hx339-r1": hx339_r1,
    "gale/ax766-r4": ax766_r4,
    "gale/ax8-r3": ax8_r3,
    "gale/hx959-r4": hx959_r4,
    "gale/px380-r3": px380_r3,
    "gale/hx607-r3": hx607_r3,
    "gale/tx3-r1": tx3_r1,
    "gale/ax424-r4": ax424_r4,
    "gale/px526-r2": px526_r2,
    "gale/bx559-r1": bx559_r1,
    "gale/wx566-r2": wx566_r2,
    "gale/bx319-r4": bx319_r4,
    "gale/ax336-r3": ax336_r3,
    "gale/bx474-r3": bx474_r3,
    "gale/bx61-r1": bx61_r1,
    "gale/hx688-r4": hx688_r4,
    "gale/px985-r2": px985_r2,
    "gale/wx516-r4": wx516_r4,
    "gale/px790-r4": px790_r4,
    "gale/tx63-r4": tx63_r4,
    "gale/wx621-r3": wx621_r3,
    "gale/bx6-r2": bx6_r2,
    "gale/ax792-r3": ax792_r3,
    "gale/wx942-r4": wx942_r4,
    "gale/hx707-r1": hx707_r1,
    "gale/bx673-r4": bx673_r4,
    "gale/bx885-r3": bx885_r3,
    "gale/ax998-r4": ax998_r4,
    "gale/wx200-r2": wx200_r2,
    "gale/ax412-r2": ax412_r2,
    "gale/px951-r1": px951_r1,
    "gale/px187-r1": px187_r1,
    "gale/px696-r4": px696_r4,
    "gale/tx264-r3": tx264_r3,
    "gale/hx529-r3": hx529_r3,
    "gale/hx380-r2": hx380_r2,
    "gale/wx493-r1": wx493_r1,
    "gale/bx837-r4": bx837_r4,
    "gale/hx262-r1": hx262_r1,
    "gale/wx676-r3": wx676_r3,
    "gale/bx110-r2": bx110_r2,
    "gale/hx875-r4": hx875_r4,
    "gale/bx177-r4": bx177_r4,
    "gale/hx252-r2": hx252_r2,
    "gale/px51-r2": px51_r2,
    "gale/wx914-r1": wx914_r1,
    "gale/hx493-r3": hx493_r3,
    "gale/tx603-r4": tx603_r4,
    "gale/tx552-r4": tx552_r4,
    "gale/hx440-r2": hx440_r2,
    "gale/wx355-r3": wx355_r3,
    "gale/bx472-r2": bx472_r2,
    "gale/tx929-r4": tx929_r4,
    "gale/wx639-r1": wx639_r1,
    "gale/wx292-r2": wx292_r2,
    "gale/hx662-r2": hx662_r2,
    "gale/ax947-r1": ax947_r1,
    "gale/ax489-r1": ax489_r1,
    "gale/tx327-r4": tx327_r4,
    "gale/hx208-r4": hx208_r4,
    "gale/bx623-r3": bx623_r3,
    "gale/ax652-r2": ax652_r2,
    "gale/px800-r2": px800_r2,
    "gale/hx779-r2": hx779_r2,
    "gale/bx27-r1": bx27_r1,
    "gale/px312-r3": px312_r3,
    "gale/tx91-r2": tx91_r2,
    "gale/px171-r2": px171_r2,
    "gale/bx182-r4": bx182_r4,
    "gale/ax107-r4": ax107_r4,
    "gale/bx341-r4": bx341_r4,
    "gale/px210-r4": px210_r4,
    "gale/ax431-r1": ax431_r1,
    "gale/hx396-r1": hx396_r1,
    "gale/tx348-r4": tx348_r4,
    "gale/hx187-r2": hx187_r2,
    "gale/tx10-r1": tx10_r1,
    "gale/tx560-r1": tx560_r1,
    "gale/bx136-r4": bx136_r4,
    "gale/px622-r3": px622_r3,
    "gale/bx894-r1": bx894_r1,
    "gale/bx543-r2": bx543_r2,
    "gale/tx809-r2": tx809_r2,
    "gale/tx985-r3": tx985_r3,
    "gale/wx288-r3": wx288_r3,
    "gale/hx160-r1": hx160_r1,
    "gale/tx786-r4": tx786_r4,
    "gale/hx979-r1": hx979_r1,
    "gale/px931-r1": px931_r1,
    "gale/bx999-r1": bx999_r1,
    "gale/ax666-r4": ax666_r4,
    "gale/hx303-r2": hx303_r2,
    "gale/tx940-r2": tx940_r2,
    "gale/ax394-r2": ax394_r2,
    "gale/ax301-r2": ax301_r2,
    "gale/tx811-r2": tx811_r2,
    "gale/bx626-r3": bx626_r3,
    "gale/ax709-r3": ax709_r3,
    "gale/wx319-r4": wx319_r4,
    "gale/wx142-r2": wx142_r2,
    "gale/px233-r2": px233_r2,
    "gale/ax778-r2": ax778_r2,
    "gale/ax868-r2": ax868_r2,
    "gale/bx430-r4": bx430_r4,
    "gale/tx633-r1": tx633_r1,
    "gale/hx416-r3": hx416_r3,
    "gale/ax860-r3": ax860_r3,
    "gale/hx550-r3": hx550_r3,
})
