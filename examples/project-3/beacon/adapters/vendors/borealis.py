"""Calibration adapters for Borealis sensors.

Each adapter applies the vendor's gain and offset, then clamps the value to the range the
sensor is specified for. Models are looked up by ``"borealis/<model>"``.
"""
from __future__ import annotations

from functools import partial

from ...core import pipe
from ...models import Reading
from ..helpers import Adapter, Calibrator, bounded, calibrate, linear, scale_shift_clamp, scaled, shifted

MODELS: dict[str, Adapter] = {}


def wx752_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, 0.19), lambda r: bounded(r, -38.4, 92.1))


hx300_r2: Adapter = linear(0.9919, -0.4, -37.3, 82.1)


def wx122_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9902), -0.4), -51.3, 93.7)


ax678_r3: Adapter = Calibrator(1.0063, -0.48, -51.4, 96.6)


@calibrate(MODELS, "borealis/px489-r3")

def px489_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0099), 0.03), -51.9, 94.1)


def ax281_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, 0.53), lambda r: bounded(r, -40.7, 88.7))


wx240_r3: Adapter = partial(scale_shift_clamp, 0.9936, -0.17, -32.4, 119.4)


def wx415_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9871), 0.56), -54.3, 109.2)


tx236_r4: Adapter = Calibrator(1.0088, 0.4, -40.5, 115.5)


@calibrate(MODELS, "borealis/bx619-r2")

def bx619_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9901), -0.1), -59.4, 102.6)


def wx409_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.32), lambda r: bounded(r, -32.3, 99.0))


px349_r3: Adapter = linear(1.0025, -0.19, -33.4, 102.5)


def bx741_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0022), -0.37), -23.9, 106.8)


hx807_r3: Adapter = Calibrator(1.0074, -0.38, -21.4, 81.5)


@calibrate(MODELS, "borealis/wx528-r4")

def wx528_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9989), -0.58), -27.1, 98.5)


def wx619_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, 0.45), lambda r: bounded(r, -36.4, 90.3))


px282_r1: Adapter = partial(scale_shift_clamp, 0.9997, 0.23, -53.1, 114.8)


def hx619_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0005), -0.19), -48.8, 86.1)


hx344_r3: Adapter = Calibrator(1.0031, 0.56, -43.7, 94.7)


@calibrate(MODELS, "borealis/px463-r4")

def px463_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0023), 0.54), -24.3, 99.4)


def wx483_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, 0.15), lambda r: bounded(r, -28.5, 110.8))


ax276_r3: Adapter = linear(0.9992, 0.34, -26.8, 115.8)


def ax733_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9929), -0.56), -24.3, 97.2)


bx380_r4: Adapter = Calibrator(1.0073, -0.18, -56.5, 89.0)


@calibrate(MODELS, "borealis/bx713-r1")

def bx713_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9894), 0.04), -25.2, 105.9)


def px299_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, -0.04), lambda r: bounded(r, -54.8, 115.1))


px658_r3: Adapter = partial(scale_shift_clamp, 1.0136, -0.59, -46.1, 85.1)


def px298_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9937), -0.56), -30.1, 107.8)


wx836_r3: Adapter = Calibrator(1.0116, 0.04, -54.0, 118.0)


@calibrate(MODELS, "borealis/ax989-r2")

def ax989_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9939), -0.55), -40.2, 119.9)


def wx294_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, 0.14), lambda r: bounded(r, -55.4, 115.9))


px745_r1: Adapter = linear(0.9965, 0.51, -25.3, 110.9)


def px147_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0106), 0.22), -51.5, 99.3)


hx653_r3: Adapter = Calibrator(0.9922, 0.26, -20.6, 100.9)


@calibrate(MODELS, "borealis/bx898-r2")

def bx898_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0019), -0.21), -31.8, 89.1)


def hx83_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, -0.04), lambda r: bounded(r, -23.8, 116.1))


wx387_r3: Adapter = partial(scale_shift_clamp, 1.0043, -0.24, -52.9, 93.2)


def hx671_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9933), -0.18), -29.8, 117.5)


hx972_r1: Adapter = Calibrator(1.0008, 0.27, -25.3, 108.9)


@calibrate(MODELS, "borealis/tx694-r2")

def tx694_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9852), 0.55), -34.0, 104.1)


def bx523_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, 0.35), lambda r: bounded(r, -36.3, 99.5))


tx295_r4: Adapter = linear(1.0113, 0.38, -26.1, 101.2)


def bx221_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0087), 0.29), -31.6, 107.9)


wx80_r1: Adapter = Calibrator(0.9996, 0.25, -30.7, 115.5)


@calibrate(MODELS, "borealis/ax903-r2")

def ax903_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9914), -0.02), -41.9, 102.2)


def bx305_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, 0.11), lambda r: bounded(r, -44.9, 81.2))


hx120_r3: Adapter = partial(scale_shift_clamp, 1.001, -0.26, -49.8, 92.4)


def bx869_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9895), 0.35), -44.1, 115.9)


bx463_r2: Adapter = Calibrator(0.9851, -0.54, -39.9, 107.2)


@calibrate(MODELS, "borealis/wx465-r2")

def wx465_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0108), -0.28), -25.8, 114.3)


def wx902_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, 0.27), lambda r: bounded(r, -35.3, 93.5))


bx24_r3: Adapter = linear(0.9851, -0.04, -26.5, 83.9)


def tx533_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9942), 0.31), -36.4, 99.2)


ax248_r2: Adapter = Calibrator(1.0083, -0.49, -39.1, 112.9)


@calibrate(MODELS, "borealis/bx76-r3")

def bx76_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0025), -0.39), -22.9, 82.9)


def px55_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, 0.42), lambda r: bounded(r, -31.0, 103.7))


wx996_r3: Adapter = partial(scale_shift_clamp, 1.0023, -0.54, -26.2, 115.2)


def px569_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9923), -0.15), -52.6, 115.4)


ax381_r2: Adapter = Calibrator(0.9971, 0.52, -26.4, 106.0)


@calibrate(MODELS, "borealis/hx810-r2")

def hx810_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9916), -0.04), -49.4, 93.7)


def wx491_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.41), lambda r: bounded(r, -58.3, 92.9))


hx865_r4: Adapter = linear(0.9934, -0.16, -23.1, 119.6)


def tx371_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0001), -0.17), -29.0, 80.2)


wx606_r3: Adapter = Calibrator(1.001, 0.46, -45.5, 110.4)


@calibrate(MODELS, "borealis/px651-r2")

def px651_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9881), -0.12), -36.5, 110.7)


def hx855_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, -0.16), lambda r: bounded(r, -26.6, 109.4))


ax666_r2: Adapter = partial(scale_shift_clamp, 1.0097, 0.55, -31.0, 91.7)


def wx305_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0003), -0.16), -32.2, 87.4)


wx944_r2: Adapter = Calibrator(0.9858, 0.49, -35.9, 87.2)


@calibrate(MODELS, "borealis/hx819-r3")

def hx819_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0123), 0.43), -27.8, 90.5)


def ax280_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, -0.01), lambda r: bounded(r, -51.4, 110.4))


hx816_r1: Adapter = linear(0.9939, 0.16, -24.5, 93.6)


def wx381_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0059), -0.38), -51.8, 81.1)


px297_r3: Adapter = Calibrator(0.999, 0.49, -28.7, 107.5)


@calibrate(MODELS, "borealis/wx234-r1")

def wx234_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9925), 0.26), -30.8, 112.9)


def bx23_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, 0.43), lambda r: bounded(r, -30.3, 106.4))


wx671_r4: Adapter = partial(scale_shift_clamp, 0.9961, -0.53, -54.2, 88.9)


def tx313_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9878), 0.46), -56.1, 99.2)


ax521_r2: Adapter = Calibrator(0.9934, 0.12, -20.8, 95.4)


@calibrate(MODELS, "borealis/bx705-r1")

def bx705_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0124), -0.26), -32.2, 103.8)


def wx865_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, -0.48), lambda r: bounded(r, -51.2, 115.6))


bx431_r2: Adapter = linear(0.9997, -0.5, -44.6, 89.6)


def tx196_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9894), -0.29), -23.7, 108.4)


ax560_r1: Adapter = Calibrator(0.9951, 0.32, -52.0, 116.7)


@calibrate(MODELS, "borealis/ax106-r2")

def ax106_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0011), 0.05), -50.3, 88.7)


def px508_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.05), lambda r: bounded(r, -51.0, 98.7))


bx645_r3: Adapter = partial(scale_shift_clamp, 1.0062, 0.04, -38.3, 101.9)


def px162_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.014), -0.52), -49.5, 110.9)


wx771_r4: Adapter = Calibrator(1.0029, -0.29, -58.6, 109.8)


@calibrate(MODELS, "borealis/hx135-r1")

def hx135_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0027), -0.56), -59.1, 96.0)


def hx903_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, 0.27), lambda r: bounded(r, -59.8, 83.3))


ax658_r1: Adapter = linear(0.9974, -0.05, -22.7, 111.3)


def ax750_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9915), 0.54), -21.4, 117.1)


ax766_r1: Adapter = Calibrator(0.9937, -0.52, -29.8, 97.2)


@calibrate(MODELS, "borealis/tx98-r1")

def tx98_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0028), -0.26), -30.8, 96.6)


def px708_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, -0.22), lambda r: bounded(r, -47.7, 94.5))


wx594_r4: Adapter = partial(scale_shift_clamp, 0.9957, 0.24, -34.2, 89.2)


def px894_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9923), -0.49), -43.5, 85.6)


tx429_r4: Adapter = Calibrator(0.9859, -0.59, -27.3, 89.5)


@calibrate(MODELS, "borealis/tx645-r4")

def tx645_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9868), -0.53), -26.2, 92.2)


def ax95_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, 0.16), lambda r: bounded(r, -30.3, 80.1))


wx427_r1: Adapter = linear(1.0006, 0.41, -43.0, 108.0)


def bx523_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9999), -0.51), -20.5, 107.4)


wx536_r3: Adapter = Calibrator(0.9998, -0.21, -39.7, 85.1)


@calibrate(MODELS, "borealis/ax552-r3")

def ax552_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0045), -0.21), -58.6, 92.3)


def px199_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.22), lambda r: bounded(r, -54.6, 89.8))


ax271_r3: Adapter = partial(scale_shift_clamp, 1.0107, -0.59, -55.2, 104.4)


def bx272_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0057), -0.09), -38.1, 88.2)


px727_r3: Adapter = Calibrator(1.0128, -0.07, -56.9, 85.0)


@calibrate(MODELS, "borealis/tx606-r3")

def tx606_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0116), -0.34), -42.1, 97.2)


def bx706_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, 0.34), lambda r: bounded(r, -41.7, 100.8))


hx109_r2: Adapter = linear(1.0106, -0.47, -31.5, 108.2)


def wx599_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0062), 0.34), -34.5, 100.0)


px773_r1: Adapter = Calibrator(1.0147, 0.4, -45.3, 99.2)


@calibrate(MODELS, "borealis/ax606-r4")

def ax606_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9955), -0.46), -58.6, 94.5)


def bx176_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, 0.29), lambda r: bounded(r, -26.3, 103.2))


ax124_r1: Adapter = partial(scale_shift_clamp, 0.9994, 0.09, -43.2, 111.8)


def bx884_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0116), -0.14), -24.1, 102.5)


ax665_r1: Adapter = Calibrator(0.9983, 0.35, -37.0, 101.0)


@calibrate(MODELS, "borealis/ax237-r3")

def ax237_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0087), -0.2), -23.1, 81.8)


def hx422_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.28), lambda r: bounded(r, -29.5, 93.0))


hx132_r3: Adapter = linear(0.9979, -0.3, -27.1, 118.6)


def tx493_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0081), 0.05), -45.3, 101.5)


hx798_r2: Adapter = Calibrator(0.9938, 0.12, -38.2, 91.4)


@calibrate(MODELS, "borealis/hx99-r4")

def hx99_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9961), 0.2), -20.0, 107.2)


def wx57_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.14), lambda r: bounded(r, -29.8, 115.5))


bx31_r4: Adapter = partial(scale_shift_clamp, 1.0084, -0.49, -23.4, 84.0)


def ax426_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0088), -0.48), -49.7, 83.3)


wx149_r3: Adapter = Calibrator(0.9972, 0.54, -51.4, 109.9)


@calibrate(MODELS, "borealis/bx903-r2")

def bx903_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9866), 0.08), -44.5, 117.9)


def tx120_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.03), lambda r: bounded(r, -32.2, 117.2))


px904_r2: Adapter = linear(1.0, -0.03, -23.2, 94.4)


def wx771_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0092), 0.1), -34.8, 115.8)


px691_r2: Adapter = Calibrator(0.999, -0.52, -45.8, 93.6)


@calibrate(MODELS, "borealis/bx510-r1")

def bx510_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0142), 0.5), -30.1, 119.1)


def bx38_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.56), lambda r: bounded(r, -50.4, 82.2))


bx388_r4: Adapter = partial(scale_shift_clamp, 0.9924, 0.12, -48.3, 91.2)


def px977_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0096), 0.36), -55.6, 107.4)


hx849_r3: Adapter = Calibrator(0.9961, 0.59, -38.9, 108.6)


@calibrate(MODELS, "borealis/tx421-r4")

def tx421_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9865), -0.42), -46.8, 109.6)


def tx233_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.35), lambda r: bounded(r, -50.6, 88.0))


tx561_r4: Adapter = linear(0.9927, 0.55, -21.3, 81.1)


def hx992_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9919), 0.25), -56.0, 97.0)


px605_r4: Adapter = Calibrator(1.0032, -0.15, -53.9, 80.3)


@calibrate(MODELS, "borealis/ax123-r2")

def ax123_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9992), 0.41), -46.6, 95.3)


def wx520_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, -0.45), lambda r: bounded(r, -51.4, 95.5))


tx561_r3: Adapter = partial(scale_shift_clamp, 0.9991, -0.39, -41.6, 101.8)


def hx136_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0056), -0.5), -22.0, 84.7)


px412_r2: Adapter = Calibrator(1.0144, 0.33, -55.8, 107.4)


@calibrate(MODELS, "borealis/wx254-r3")

def wx254_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9883), 0.06), -40.0, 87.9)


def tx472_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, -0.18), lambda r: bounded(r, -47.1, 90.5))


wx580_r4: Adapter = linear(1.0035, 0.34, -25.0, 98.1)


def ax863_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0126), 0.02), -43.4, 88.7)


tx158_r4: Adapter = Calibrator(0.9986, 0.53, -58.8, 83.3)


@calibrate(MODELS, "borealis/px227-r2")

def px227_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0148), -0.29), -56.1, 86.9)


def bx310_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, 0.19), lambda r: bounded(r, -58.2, 96.9))


wx854_r4: Adapter = partial(scale_shift_clamp, 1.0004, 0.09, -50.7, 81.5)


def hx816_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0018), -0.26), -43.0, 103.5)


bx984_r1: Adapter = Calibrator(0.9947, -0.48, -52.2, 115.4)


@calibrate(MODELS, "borealis/tx915-r3")

def tx915_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0109), 0.42), -30.3, 112.0)


def bx760_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, -0.19), lambda r: bounded(r, -24.1, 88.9))


px216_r1: Adapter = linear(0.9977, -0.42, -33.7, 88.0)


def wx195_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9964), -0.04), -20.1, 106.2)


bx178_r2: Adapter = Calibrator(0.9954, 0.37, -29.0, 91.2)


@calibrate(MODELS, "borealis/tx960-r1")

def tx960_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9874), -0.12), -59.1, 107.6)


def bx440_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, -0.43), lambda r: bounded(r, -34.8, 103.6))


tx771_r1: Adapter = partial(scale_shift_clamp, 1.0146, -0.0, -37.3, 98.1)


def wx85_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0117), -0.33), -31.9, 83.6)


hx393_r1: Adapter = Calibrator(1.0055, -0.32, -51.1, 103.1)


@calibrate(MODELS, "borealis/px835-r1")

def px835_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9938), -0.01), -56.4, 105.5)


def wx347_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.42), lambda r: bounded(r, -40.5, 108.6))


wx851_r2: Adapter = linear(0.9983, 0.56, -55.7, 95.1)


def tx218_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0076), -0.16), -45.2, 110.6)


tx93_r4: Adapter = Calibrator(0.9973, 0.35, -36.8, 92.5)


@calibrate(MODELS, "borealis/px871-r3")

def px871_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0117), -0.43), -41.4, 86.6)


def tx698_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, 0.22), lambda r: bounded(r, -29.3, 112.8))


tx954_r4: Adapter = partial(scale_shift_clamp, 0.9975, 0.49, -42.7, 118.7)


def bx253_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0058), -0.49), -36.1, 119.6)


tx734_r2: Adapter = Calibrator(0.9943, 0.14, -56.2, 88.1)


@calibrate(MODELS, "borealis/hx634-r3")

def hx634_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9975), 0.49), -39.3, 109.3)


def tx387_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, 0.15), lambda r: bounded(r, -51.6, 101.1))


wx474_r2: Adapter = linear(1.0148, 0.58, -46.1, 88.2)


def bx276_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9971), 0.52), -28.3, 115.4)


px74_r2: Adapter = Calibrator(1.0003, -0.17, -35.4, 114.7)


@calibrate(MODELS, "borealis/px449-r1")

def px449_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9855), 0.12), -30.3, 80.9)


def ax47_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, -0.05), lambda r: bounded(r, -56.0, 115.6))


px602_r1: Adapter = partial(scale_shift_clamp, 1.0068, -0.12, -56.7, 108.6)


def bx690_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0036), -0.44), -29.1, 95.1)


ax257_r3: Adapter = Calibrator(1.0024, -0.43, -27.8, 113.3)


@calibrate(MODELS, "borealis/wx449-r4")

def wx449_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0078), -0.37), -29.0, 119.5)


def bx907_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, -0.33), lambda r: bounded(r, -22.6, 95.0))


hx761_r3: Adapter = linear(1.0066, -0.19, -25.7, 82.3)


def hx681_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0071), 0.46), -26.7, 89.4)


bx875_r3: Adapter = Calibrator(1.0088, 0.4, -50.2, 109.0)


@calibrate(MODELS, "borealis/bx794-r2")

def bx794_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9873), -0.2), -35.6, 85.3)


def wx999_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, -0.42), lambda r: bounded(r, -27.8, 117.0))


hx162_r1: Adapter = partial(scale_shift_clamp, 0.9889, -0.31, -55.4, 81.3)


def ax727_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0141), -0.46), -24.0, 84.5)


bx383_r4: Adapter = Calibrator(1.0062, -0.19, -50.8, 94.6)


@calibrate(MODELS, "borealis/bx365-r1")

def bx365_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0112), 0.23), -28.8, 81.0)


def wx318_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, 0.22), lambda r: bounded(r, -26.0, 102.6))


tx319_r3: Adapter = linear(0.9935, 0.24, -30.8, 106.0)


def wx852_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0044), -0.5), -28.1, 114.7)


ax544_r4: Adapter = Calibrator(0.9872, 0.09, -41.5, 112.2)


@calibrate(MODELS, "borealis/ax762-r3")

def ax762_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9884), -0.39), -25.6, 108.9)


def hx212_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, 0.55), lambda r: bounded(r, -47.8, 112.8))


wx851_r3: Adapter = partial(scale_shift_clamp, 1.0042, -0.56, -24.0, 112.2)


def hx129_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0136), -0.34), -32.0, 116.6)


hx308_r4: Adapter = Calibrator(0.9912, -0.36, -45.7, 116.3)


@calibrate(MODELS, "borealis/wx337-r2")

def wx337_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.013), 0.37), -25.3, 102.2)


def ax310_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, 0.2), lambda r: bounded(r, -57.9, 84.2))


px914_r2: Adapter = linear(1.0018, -0.18, -32.5, 95.0)


def wx297_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0134), 0.34), -21.9, 92.5)


bx6_r2: Adapter = Calibrator(1.0118, -0.2, -47.0, 110.9)


@calibrate(MODELS, "borealis/tx110-r1")

def tx110_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0136), 0.5), -59.2, 90.9)


def tx886_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, -0.25), lambda r: bounded(r, -34.7, 91.2))


tx695_r3: Adapter = partial(scale_shift_clamp, 0.9902, -0.51, -55.3, 118.8)


def ax6_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0144), -0.13), -43.3, 80.5)


hx410_r1: Adapter = Calibrator(1.0049, -0.06, -25.6, 115.4)


@calibrate(MODELS, "borealis/wx199-r2")

def wx199_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9917), 0.05), -40.8, 100.3)


def px993_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, 0.18), lambda r: bounded(r, -27.5, 118.7))


bx397_r4: Adapter = linear(0.9874, 0.51, -29.5, 107.1)


def ax222_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9979), -0.32), -50.5, 99.7)


ax923_r1: Adapter = Calibrator(1.009, 0.44, -42.3, 114.4)


@calibrate(MODELS, "borealis/px606-r4")

def px606_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0131), -0.25), -45.9, 115.5)


def px88_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.04), lambda r: bounded(r, -50.0, 114.9))


wx87_r3: Adapter = partial(scale_shift_clamp, 1.0126, -0.03, -40.6, 91.7)


def tx495_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9999), -0.55), -50.4, 94.1)


ax964_r3: Adapter = Calibrator(0.9885, 0.07, -42.1, 114.9)


@calibrate(MODELS, "borealis/bx192-r1")

def bx192_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0012), 0.26), -38.8, 86.0)


def px131_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, -0.05), lambda r: bounded(r, -29.0, 111.9))


tx78_r4: Adapter = linear(1.0022, -0.22, -35.0, 99.6)


def bx467_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0085), -0.46), -33.9, 113.5)


wx820_r3: Adapter = Calibrator(0.9998, 0.21, -58.3, 114.1)


@calibrate(MODELS, "borealis/ax534-r1")

def ax534_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0103), 0.47), -31.6, 96.9)


def tx40_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, -0.4), lambda r: bounded(r, -31.3, 116.0))


ax826_r3: Adapter = partial(scale_shift_clamp, 0.9992, -0.49, -44.1, 116.2)


def ax422_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9971), -0.02), -42.0, 96.4)


bx562_r4: Adapter = Calibrator(0.9956, -0.58, -37.2, 117.8)


@calibrate(MODELS, "borealis/px354-r1")

def px354_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9959), 0.59), -22.6, 117.9)


def tx543_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, -0.36), lambda r: bounded(r, -37.7, 99.4))


px336_r4: Adapter = linear(1.0033, 0.55, -24.8, 106.8)


def hx210_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0053), -0.17), -32.6, 83.4)


hx444_r2: Adapter = Calibrator(1.0097, -0.53, -27.3, 103.5)


@calibrate(MODELS, "borealis/wx198-r2")

def wx198_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0055), -0.26), -26.9, 90.3)


def tx246_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.44), lambda r: bounded(r, -20.2, 110.4))


bx534_r3: Adapter = partial(scale_shift_clamp, 0.9974, 0.59, -55.2, 93.9)


def bx699_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9957), 0.51), -40.1, 118.7)


ax638_r2: Adapter = Calibrator(1.0139, -0.1, -59.8, 117.6)


@calibrate(MODELS, "borealis/bx113-r2")

def bx113_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9924), -0.36), -45.3, 99.4)


def hx88_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.33), lambda r: bounded(r, -56.4, 118.1))


ax573_r2: Adapter = linear(0.9938, -0.09, -37.0, 109.4)


def px811_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9874), 0.18), -28.7, 92.9)


bx7_r2: Adapter = Calibrator(0.9994, 0.35, -54.8, 110.2)


@calibrate(MODELS, "borealis/ax932-r2")

def ax932_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.991), 0.44), -31.3, 110.1)


def tx456_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, -0.36), lambda r: bounded(r, -44.4, 100.7))


px368_r1: Adapter = partial(scale_shift_clamp, 0.9904, -0.12, -36.8, 100.1)


def px655_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0116), 0.03), -21.7, 89.7)


hx830_r3: Adapter = Calibrator(1.0146, -0.09, -57.3, 112.2)


@calibrate(MODELS, "borealis/wx975-r4")

def wx975_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0053), 0.32), -58.9, 99.0)


def px330_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.3), lambda r: bounded(r, -44.5, 88.1))


ax490_r2: Adapter = linear(1.0022, 0.43, -45.0, 93.7)


def wx325_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0101), 0.11), -52.7, 104.1)


px630_r2: Adapter = Calibrator(0.9954, -0.22, -37.7, 83.8)


@calibrate(MODELS, "borealis/bx897-r3")

def bx897_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0109), -0.45), -45.9, 113.0)


def ax507_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9893), lambda r: shifted(r, -0.21), lambda r: bounded(r, -40.2, 116.5))


wx85_r2: Adapter = partial(scale_shift_clamp, 0.9909, 0.21, -32.8, 92.8)


def wx704_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9964), -0.24), -38.8, 82.9)


hx713_r2: Adapter = Calibrator(1.0034, -0.44, -33.3, 113.1)


@calibrate(MODELS, "borealis/tx665-r4")

def tx665_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0134), 0.47), -29.8, 116.7)


def wx200_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, -0.4), lambda r: bounded(r, -59.5, 119.1))


tx760_r1: Adapter = linear(0.9967, -0.1, -45.7, 88.7)


def hx918_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0149), 0.31), -26.8, 95.5)


hx314_r2: Adapter = Calibrator(1.0009, -0.54, -57.0, 112.0)


@calibrate(MODELS, "borealis/bx452-r3")

def bx452_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9942), 0.18), -39.8, 117.3)


def hx453_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.4), lambda r: bounded(r, -24.8, 98.7))


wx995_r1: Adapter = partial(scale_shift_clamp, 1.0011, 0.48, -56.9, 105.7)


def tx382_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9929), -0.54), -24.5, 106.8)


tx289_r4: Adapter = Calibrator(0.9883, -0.59, -40.6, 109.5)


@calibrate(MODELS, "borealis/wx288-r2")

def wx288_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0021), 0.13), -30.2, 114.4)


def tx904_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, -0.16), lambda r: bounded(r, -43.8, 86.7))


hx794_r2: Adapter = linear(1.0002, 0.16, -26.1, 109.7)


def bx140_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0148), 0.45), -47.4, 96.5)


px694_r4: Adapter = Calibrator(1.0016, -0.06, -54.6, 115.4)


@calibrate(MODELS, "borealis/wx990-r4")

def wx990_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9955), 0.44), -27.0, 114.2)


def px331_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, -0.34), lambda r: bounded(r, -25.6, 104.4))


bx839_r4: Adapter = partial(scale_shift_clamp, 1.0035, 0.34, -46.9, 80.8)


def hx814_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0014), -0.55), -35.8, 103.7)


wx707_r1: Adapter = Calibrator(0.9972, -0.31, -24.8, 85.1)


@calibrate(MODELS, "borealis/ax192-r1")

def ax192_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0009), -0.21), -22.9, 99.5)


def wx718_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, -0.41), lambda r: bounded(r, -27.4, 95.7))


wx339_r2: Adapter = linear(0.9914, -0.42, -24.3, 95.9)


def wx226_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9883), -0.56), -25.6, 118.2)


bx797_r1: Adapter = Calibrator(1.0042, -0.16, -23.9, 115.2)


@calibrate(MODELS, "borealis/ax362-r1")

def ax362_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0142), -0.18), -43.6, 118.9)


def bx839_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0082), lambda r: shifted(r, -0.34), lambda r: bounded(r, -40.7, 81.5))


ax236_r1: Adapter = partial(scale_shift_clamp, 0.9956, -0.13, -26.0, 108.4)


def bx719_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9873), -0.42), -53.9, 119.3)


px505_r2: Adapter = Calibrator(1.0139, 0.04, -52.0, 93.1)


@calibrate(MODELS, "borealis/px917-r4")

def px917_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9969), -0.24), -39.1, 100.0)


def tx761_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, 0.5), lambda r: bounded(r, -27.8, 107.4))


hx499_r1: Adapter = linear(0.9894, 0.54, -31.1, 110.9)


def tx60_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9899), 0.08), -54.3, 117.2)


bx961_r1: Adapter = Calibrator(0.9906, -0.39, -58.1, 104.6)


@calibrate(MODELS, "borealis/tx885-r2")

def tx885_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0103), 0.05), -49.9, 103.6)


def bx161_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, -0.31), lambda r: bounded(r, -59.7, 95.5))


bx382_r3: Adapter = partial(scale_shift_clamp, 1.0107, -0.29, -20.2, 113.1)


def bx866_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0092), -0.33), -20.2, 110.9)


bx236_r1: Adapter = Calibrator(0.9909, -0.42, -41.7, 87.4)


@calibrate(MODELS, "borealis/px970-r4")

def px970_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0138), 0.46), -43.5, 84.2)


def bx198_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, 0.32), lambda r: bounded(r, -44.0, 112.2))


hx775_r1: Adapter = linear(0.989, -0.1, -28.7, 112.7)


def tx980_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0146), 0.15), -30.1, 110.9)


tx841_r4: Adapter = Calibrator(0.9892, 0.08, -46.3, 87.2)


@calibrate(MODELS, "borealis/hx45-r1")

def hx45_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0047), 0.38), -26.4, 103.1)


def px293_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, 0.15), lambda r: bounded(r, -30.1, 91.5))


hx624_r1: Adapter = partial(scale_shift_clamp, 1.0097, -0.02, -32.1, 117.9)


def hx817_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9981), -0.02), -41.3, 83.4)


hx271_r3: Adapter = Calibrator(0.991, 0.56, -46.4, 114.6)


@calibrate(MODELS, "borealis/hx120-r1")

def hx120_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9978), 0.22), -36.3, 101.8)


def px182_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, 0.33), lambda r: bounded(r, -46.9, 83.3))


bx141_r4: Adapter = linear(1.0085, -0.36, -56.3, 88.2)


def px190_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0093), -0.06), -43.7, 84.9)


hx81_r4: Adapter = Calibrator(0.9906, -0.29, -35.7, 119.4)


@calibrate(MODELS, "borealis/px722-r3")

def px722_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9923), 0.11), -45.6, 95.4)


def hx47_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, 0.37), lambda r: bounded(r, -25.9, 112.4))


ax797_r2: Adapter = partial(scale_shift_clamp, 1.0013, 0.07, -27.5, 80.6)


def hx709_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0045), -0.42), -46.4, 80.7)


hx976_r3: Adapter = Calibrator(0.9931, 0.27, -47.3, 112.1)


@calibrate(MODELS, "borealis/px180-r1")

def px180_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9971), 0.08), -52.1, 100.4)


def px223_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, 0.54), lambda r: bounded(r, -22.5, 94.4))


bx881_r2: Adapter = linear(1.0092, -0.19, -43.1, 103.4)


def tx81_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.006), -0.59), -37.1, 106.0)


tx587_r3: Adapter = Calibrator(1.0039, 0.05, -44.4, 104.4)


@calibrate(MODELS, "borealis/ax46-r1")

def ax46_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9887), -0.35), -25.7, 102.6)


def wx21_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, -0.43), lambda r: bounded(r, -25.7, 81.3))


tx689_r3: Adapter = partial(scale_shift_clamp, 1.013, 0.35, -22.9, 83.7)


def wx567_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0141), 0.1), -39.5, 81.9)


bx800_r2: Adapter = Calibrator(1.0047, 0.57, -28.5, 90.9)


@calibrate(MODELS, "borealis/ax472-r4")

def ax472_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0072), -0.16), -24.1, 88.3)


def tx815_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, 0.29), lambda r: bounded(r, -47.9, 100.6))


ax964_r4: Adapter = linear(1.0085, -0.26, -45.3, 85.1)


def wx48_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0012), -0.19), -49.6, 84.2)


wx323_r3: Adapter = Calibrator(0.9887, 0.06, -44.7, 83.1)


@calibrate(MODELS, "borealis/hx689-r1")

def hx689_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9863), 0.59), -56.1, 80.6)


def wx470_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.19), lambda r: bounded(r, -45.9, 85.6))


bx323_r3: Adapter = partial(scale_shift_clamp, 1.0047, -0.07, -21.0, 98.5)


def hx511_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0058), -0.19), -49.5, 116.5)


tx829_r4: Adapter = Calibrator(0.9911, 0.33, -33.1, 89.0)


@calibrate(MODELS, "borealis/px857-r4")

def px857_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0149), 0.0), -46.7, 84.2)


def px257_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, -0.49), lambda r: bounded(r, -26.3, 102.5))


hx584_r1: Adapter = linear(1.0144, 0.38, -32.5, 107.7)


def wx367_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9857), 0.58), -56.0, 94.3)


wx640_r3: Adapter = Calibrator(0.9912, 0.49, -48.0, 115.1)


@calibrate(MODELS, "borealis/tx663-r3")

def tx663_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9864), -0.31), -21.8, 110.7)


def wx110_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, -0.44), lambda r: bounded(r, -59.8, 93.5))


px10_r4: Adapter = partial(scale_shift_clamp, 0.9944, 0.19, -35.2, 110.1)


def bx193_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.997), -0.04), -42.6, 108.8)


wx855_r1: Adapter = Calibrator(0.9969, 0.04, -57.3, 85.9)


@calibrate(MODELS, "borealis/bx441-r2")

def bx441_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0109), 0.34), -58.8, 111.6)


def bx140_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, 0.1), lambda r: bounded(r, -38.5, 91.2))


hx792_r4: Adapter = linear(1.0108, 0.45, -24.9, 87.1)


def tx707_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0115), -0.09), -54.9, 89.0)


bx604_r2: Adapter = Calibrator(0.9874, 0.59, -21.1, 101.8)


@calibrate(MODELS, "borealis/ax90-r4")

def ax90_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0005), -0.17), -52.2, 109.1)


def hx627_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, -0.32), lambda r: bounded(r, -44.4, 111.3))


tx433_r4: Adapter = partial(scale_shift_clamp, 0.9986, 0.1, -56.4, 92.3)


def bx522_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0049), 0.4), -29.4, 85.3)


px565_r1: Adapter = Calibrator(1.0065, -0.1, -48.2, 109.4)


@calibrate(MODELS, "borealis/px420-r4")

def px420_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9942), 0.32), -54.9, 109.5)


def ax974_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, -0.08), lambda r: bounded(r, -32.7, 119.7))


hx875_r3: Adapter = linear(1.0031, -0.06, -48.1, 99.8)


def hx717_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.99), -0.44), -54.8, 97.4)


ax265_r3: Adapter = Calibrator(1.0143, 0.56, -24.5, 97.4)


@calibrate(MODELS, "borealis/px358-r1")

def px358_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9997), 0.51), -20.0, 105.6)


def ax966_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, 0.27), lambda r: bounded(r, -29.6, 105.2))


bx191_r4: Adapter = partial(scale_shift_clamp, 0.9878, 0.06, -55.9, 86.9)


def wx969_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0042), -0.18), -48.5, 87.2)


hx930_r4: Adapter = Calibrator(1.0011, 0.51, -42.4, 80.7)


@calibrate(MODELS, "borealis/hx239-r4")

def hx239_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0012), 0.54), -37.7, 99.0)


def ax933_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, 0.43), lambda r: bounded(r, -37.3, 115.5))


wx736_r1: Adapter = linear(1.0087, -0.2, -57.3, 119.2)


def ax406_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9939), 0.24), -57.5, 98.5)


ax138_r2: Adapter = Calibrator(1.008, 0.54, -25.8, 91.5)


@calibrate(MODELS, "borealis/hx320-r3")

def hx320_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0077), 0.26), -43.7, 88.1)


def px612_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, -0.37), lambda r: bounded(r, -46.3, 96.6))


wx964_r3: Adapter = partial(scale_shift_clamp, 0.988, -0.17, -59.6, 93.7)


def ax998_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9858), -0.18), -33.8, 82.3)


px312_r1: Adapter = Calibrator(1.0044, 0.15, -39.9, 93.1)


@calibrate(MODELS, "borealis/ax870-r4")

def ax870_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0001), -0.14), -52.1, 93.9)


def ax42_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, 0.2), lambda r: bounded(r, -25.0, 85.4))


ax17_r4: Adapter = linear(0.986, -0.29, -55.6, 98.1)


def hx888_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0022), 0.29), -30.3, 107.3)


ax820_r3: Adapter = Calibrator(0.994, -0.52, -28.3, 89.5)


@calibrate(MODELS, "borealis/tx700-r4")

def tx700_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9997), -0.21), -27.0, 89.5)


def ax643_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, 0.33), lambda r: bounded(r, -36.8, 96.0))


wx420_r3: Adapter = partial(scale_shift_clamp, 1.0131, 0.05, -46.4, 83.8)


def wx992_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9892), 0.32), -54.8, 98.2)


hx560_r2: Adapter = Calibrator(1.0015, 0.54, -31.7, 96.9)


@calibrate(MODELS, "borealis/hx456-r3")

def hx456_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.99), -0.21), -45.0, 109.9)


def wx963_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, 0.51), lambda r: bounded(r, -24.3, 114.6))


wx993_r4: Adapter = linear(1.0096, 0.13, -36.6, 92.9)


def wx997_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0103), 0.12), -45.2, 89.8)


bx271_r1: Adapter = Calibrator(1.0033, -0.12, -52.4, 103.5)


@calibrate(MODELS, "borealis/px409-r3")

def px409_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9993), -0.23), -27.6, 91.4)


def wx183_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, 0.23), lambda r: bounded(r, -39.8, 80.8))


wx267_r3: Adapter = partial(scale_shift_clamp, 0.9883, 0.21, -57.6, 86.7)


def px45_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0058), -0.18), -35.3, 86.8)


tx152_r2: Adapter = Calibrator(0.9947, -0.02, -32.3, 107.6)


@calibrate(MODELS, "borealis/tx105-r3")

def tx105_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0125), -0.29), -39.0, 114.2)


def wx11_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, -0.0), lambda r: bounded(r, -28.4, 96.3))


tx261_r4: Adapter = linear(1.0079, 0.09, -40.7, 102.5)


def tx282_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9979), -0.32), -21.0, 114.5)


px329_r2: Adapter = Calibrator(1.0006, -0.31, -29.7, 96.8)


@calibrate(MODELS, "borealis/px369-r1")

def px369_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9884), -0.04), -36.4, 86.9)


def px899_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9905), lambda r: shifted(r, 0.42), lambda r: bounded(r, -34.1, 80.6))


hx866_r3: Adapter = partial(scale_shift_clamp, 1.0107, -0.06, -21.7, 94.9)


def wx76_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0142), 0.4), -58.1, 85.2)


hx315_r3: Adapter = Calibrator(0.9905, 0.26, -41.5, 112.9)


@calibrate(MODELS, "borealis/px587-r1")

def px587_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0004), 0.58), -52.5, 112.2)


def bx349_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, -0.26), lambda r: bounded(r, -34.9, 111.8))


wx615_r2: Adapter = linear(1.0066, 0.25, -55.0, 109.0)


def wx212_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9859), -0.55), -46.9, 85.7)


ax707_r1: Adapter = Calibrator(1.0011, 0.32, -27.2, 111.4)


@calibrate(MODELS, "borealis/wx654-r1")

def wx654_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9871), 0.48), -57.1, 106.5)


def ax125_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, -0.07), lambda r: bounded(r, -47.2, 90.4))


bx595_r3: Adapter = partial(scale_shift_clamp, 1.0023, -0.21, -51.7, 118.4)


def tx427_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9851), -0.06), -27.4, 86.8)


tx305_r4: Adapter = Calibrator(0.9881, 0.15, -24.0, 108.3)


@calibrate(MODELS, "borealis/wx456-r3")

def wx456_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0111), -0.26), -58.3, 93.5)


def wx660_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, -0.4), lambda r: bounded(r, -51.4, 96.0))


px837_r1: Adapter = linear(1.0111, 0.58, -44.6, 94.5)


def hx737_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0132), 0.11), -44.3, 103.5)


bx756_r3: Adapter = Calibrator(1.0041, 0.14, -27.6, 109.1)


@calibrate(MODELS, "borealis/ax296-r4")

def ax296_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0041), 0.11), -58.9, 116.8)


def wx185_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, 0.18), lambda r: bounded(r, -26.2, 106.2))


hx963_r2: Adapter = partial(scale_shift_clamp, 1.0006, -0.27, -32.2, 89.5)


def bx421_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0084), -0.06), -36.8, 100.4)


bx38_r1: Adapter = Calibrator(0.9916, 0.47, -48.5, 81.4)


@calibrate(MODELS, "borealis/hx296-r3")

def hx296_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0007), 0.05), -42.8, 91.4)


def hx673_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, -0.41), lambda r: bounded(r, -38.9, 104.4))


hx480_r2: Adapter = linear(1.0147, 0.3, -34.6, 108.9)


def wx422_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0115), -0.25), -35.4, 91.9)


px115_r1: Adapter = Calibrator(0.9986, 0.37, -24.9, 114.7)


@calibrate(MODELS, "borealis/px153-r1")

def px153_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9969), 0.1), -36.0, 82.8)


def ax800_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.02), lambda r: bounded(r, -30.0, 119.4))


hx77_r4: Adapter = partial(scale_shift_clamp, 1.0054, 0.09, -34.2, 119.6)


def tx149_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0047), 0.26), -24.7, 119.4)


wx37_r1: Adapter = Calibrator(0.9994, -0.54, -21.7, 92.1)


@calibrate(MODELS, "borealis/hx101-r3")

def hx101_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9987), 0.28), -51.4, 102.8)


def px380_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, 0.6), lambda r: bounded(r, -32.4, 107.2))


wx207_r3: Adapter = linear(1.013, 0.06, -33.7, 89.1)


def wx496_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9932), 0.28), -50.8, 91.3)


bx597_r4: Adapter = Calibrator(1.0005, -0.04, -24.2, 107.7)


@calibrate(MODELS, "borealis/tx986-r3")

def tx986_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0094), 0.09), -41.4, 98.9)


def ax400_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, 0.17), lambda r: bounded(r, -30.0, 89.1))


wx597_r3: Adapter = partial(scale_shift_clamp, 0.9931, -0.16, -21.5, 103.9)


def hx795_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9997), -0.41), -44.5, 103.1)


bx499_r1: Adapter = Calibrator(0.9869, -0.29, -21.7, 111.2)


@calibrate(MODELS, "borealis/hx556-r2")

def hx556_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9974), -0.09), -56.8, 112.4)


def hx458_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, -0.38), lambda r: bounded(r, -24.4, 97.5))


ax205_r2: Adapter = linear(1.0031, 0.45, -59.0, 90.1)


def px362_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9869), -0.55), -37.5, 98.7)


wx512_r4: Adapter = Calibrator(1.0059, -0.37, -37.6, 83.8)


@calibrate(MODELS, "borealis/tx990-r4")

def tx990_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9923), -0.5), -56.1, 87.0)


def ax408_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, -0.19), lambda r: bounded(r, -22.8, 95.4))


px18_r3: Adapter = partial(scale_shift_clamp, 0.9862, 0.25, -22.3, 90.9)


def tx551_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9868), -0.51), -24.2, 119.0)


ax757_r4: Adapter = Calibrator(0.9859, -0.38, -32.8, 112.6)


@calibrate(MODELS, "borealis/tx136-r3")

def tx136_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0149), -0.56), -56.1, 109.7)


def wx728_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, 0.4), lambda r: bounded(r, -29.4, 104.5))


ax608_r1: Adapter = linear(1.0018, -0.53, -25.6, 89.5)


def hx197_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0109), -0.51), -39.5, 86.3)


bx638_r4: Adapter = Calibrator(0.9962, -0.49, -37.7, 118.8)


@calibrate(MODELS, "borealis/tx88-r2")

def tx88_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0121), 0.19), -26.3, 87.0)


def ax600_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, -0.31), lambda r: bounded(r, -59.8, 95.9))


px930_r1: Adapter = partial(scale_shift_clamp, 1.0047, -0.3, -50.6, 99.4)


def bx135_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9923), -0.06), -23.0, 103.8)


px823_r4: Adapter = Calibrator(0.9911, 0.44, -47.8, 89.1)


@calibrate(MODELS, "borealis/wx653-r2")

def wx653_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9882), 0.42), -21.3, 81.3)


def bx621_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, -0.04), lambda r: bounded(r, -44.9, 87.7))


px404_r4: Adapter = linear(0.9895, 0.21, -28.0, 96.3)


def tx102_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0044), 0.27), -47.8, 101.3)


tx185_r1: Adapter = Calibrator(1.0061, 0.16, -37.0, 92.3)


@calibrate(MODELS, "borealis/tx540-r3")

def tx540_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0119), -0.24), -22.9, 93.0)


def hx856_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, 0.57), lambda r: bounded(r, -57.1, 105.4))


px473_r4: Adapter = partial(scale_shift_clamp, 1.0083, -0.3, -24.9, 89.0)


def bx781_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9956), 0.16), -28.5, 118.0)


ax432_r2: Adapter = Calibrator(0.9901, 0.21, -35.2, 82.2)


@calibrate(MODELS, "borealis/hx176-r3")

def hx176_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.986), 0.33), -49.8, 92.8)


def px434_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, 0.45), lambda r: bounded(r, -29.8, 90.6))


wx423_r4: Adapter = linear(1.0133, -0.43, -37.5, 84.7)


def tx531_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0148), -0.46), -28.0, 100.3)


hx486_r1: Adapter = Calibrator(0.9992, -0.57, -24.1, 100.2)


@calibrate(MODELS, "borealis/tx91-r3")

def tx91_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0097), 0.22), -46.7, 106.8)


def bx414_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.02), lambda r: bounded(r, -32.0, 112.0))


hx107_r1: Adapter = partial(scale_shift_clamp, 1.0, -0.48, -27.4, 106.4)


def px360_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0076), -0.16), -59.9, 94.0)


wx674_r2: Adapter = Calibrator(0.9979, -0.46, -21.9, 111.6)


@calibrate(MODELS, "borealis/px555-r2")

def px555_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9978), 0.19), -23.4, 116.9)


def hx313_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, -0.55), lambda r: bounded(r, -37.4, 100.1))


wx285_r3: Adapter = linear(0.9916, -0.21, -21.9, 110.2)


def bx588_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9883), 0.25), -59.5, 99.1)


bx261_r4: Adapter = Calibrator(0.9893, -0.06, -56.9, 94.7)


@calibrate(MODELS, "borealis/hx568-r4")

def hx568_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9865), 0.19), -48.5, 93.6)


def ax392_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, 0.52), lambda r: bounded(r, -59.3, 84.1))


wx724_r3: Adapter = partial(scale_shift_clamp, 0.9916, 0.08, -39.0, 101.8)


def bx900_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9955), 0.33), -31.2, 116.4)


px936_r2: Adapter = Calibrator(0.9954, 0.21, -36.2, 100.5)


@calibrate(MODELS, "borealis/tx129-r1")

def tx129_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0063), -0.54), -22.0, 103.4)


def bx491_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, 0.13), lambda r: bounded(r, -36.1, 84.1))


hx660_r2: Adapter = linear(1.0023, 0.2, -43.8, 81.6)


def wx849_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0046), -0.53), -33.1, 114.2)


bx816_r2: Adapter = Calibrator(1.0066, -0.48, -30.0, 83.3)


@calibrate(MODELS, "borealis/px620-r3")

def px620_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0073), 0.33), -44.8, 119.3)


def bx250_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, -0.15), lambda r: bounded(r, -48.1, 93.0))


px835_r3: Adapter = partial(scale_shift_clamp, 1.011, -0.21, -36.8, 85.8)


def wx608_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9992), -0.26), -55.0, 101.5)


bx770_r3: Adapter = Calibrator(0.9946, 0.12, -44.2, 113.3)


@calibrate(MODELS, "borealis/ax20-r2")

def ax20_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9852), -0.0), -25.0, 84.9)


def bx128_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.07), lambda r: bounded(r, -26.2, 108.5))


ax574_r1: Adapter = linear(1.0052, 0.13, -35.3, 84.3)


def tx323_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.009), 0.5), -20.7, 83.3)


bx998_r1: Adapter = Calibrator(0.9998, -0.29, -44.1, 112.0)


@calibrate(MODELS, "borealis/ax910-r2")

def ax910_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9968), 0.15), -22.7, 113.1)


def px649_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, -0.31), lambda r: bounded(r, -34.4, 85.3))


px397_r4: Adapter = partial(scale_shift_clamp, 1.0056, -0.46, -34.5, 111.0)


def tx798_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9929), -0.05), -43.5, 112.2)


ax75_r2: Adapter = Calibrator(1.0107, 0.43, -46.3, 88.6)


@calibrate(MODELS, "borealis/bx404-r4")

def bx404_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.013), 0.4), -57.6, 112.7)


def tx76_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, 0.19), lambda r: bounded(r, -47.7, 100.2))


wx541_r4: Adapter = linear(1.0122, -0.46, -57.0, 115.1)


def ax935_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9886), -0.6), -56.1, 86.9)


wx508_r3: Adapter = Calibrator(1.0086, 0.31, -27.4, 95.0)


@calibrate(MODELS, "borealis/px810-r2")

def px810_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0146), -0.24), -45.9, 95.7)


def tx54_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.47), lambda r: bounded(r, -42.3, 98.5))


px242_r2: Adapter = partial(scale_shift_clamp, 1.0051, 0.05, -20.2, 112.8)


def wx980_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0102), 0.41), -46.8, 112.0)


tx801_r3: Adapter = Calibrator(0.9986, 0.37, -46.8, 103.3)


@calibrate(MODELS, "borealis/ax989-r4")

def ax989_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9869), -0.17), -35.4, 112.7)


def tx111_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, -0.45), lambda r: bounded(r, -22.2, 102.2))


px933_r4: Adapter = linear(1.0044, 0.26, -53.5, 80.2)


def wx35_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0108), -0.22), -35.7, 110.0)


tx835_r4: Adapter = Calibrator(1.013, 0.49, -56.0, 110.7)


@calibrate(MODELS, "borealis/ax733-r4")

def ax733_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0131), 0.12), -27.4, 116.5)


def ax453_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, -0.36), lambda r: bounded(r, -56.0, 89.4))


px519_r1: Adapter = partial(scale_shift_clamp, 0.9953, 0.57, -24.6, 101.2)


def bx949_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.005), -0.37), -56.0, 113.0)


wx546_r3: Adapter = Calibrator(0.9893, -0.38, -27.6, 95.1)


@calibrate(MODELS, "borealis/hx835-r3")

def hx835_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0001), -0.05), -34.4, 82.9)


def wx704_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, 0.16), lambda r: bounded(r, -56.7, 99.8))


ax283_r3: Adapter = linear(1.0013, 0.07, -35.2, 93.4)


def wx627_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9996), 0.49), -50.7, 91.3)


ax455_r3: Adapter = Calibrator(0.9932, -0.16, -33.4, 101.1)


@calibrate(MODELS, "borealis/wx257-r1")

def wx257_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0092), -0.48), -45.1, 115.7)


def bx745_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.4), lambda r: bounded(r, -44.4, 100.2))


ax677_r3: Adapter = partial(scale_shift_clamp, 0.9964, -0.54, -56.7, 92.2)


def tx933_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0148), 0.36), -43.4, 108.5)


hx504_r2: Adapter = Calibrator(0.9894, -0.59, -33.0, 80.7)


@calibrate(MODELS, "borealis/ax359-r3")

def ax359_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0063), -0.17), -55.5, 95.5)


def px57_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, 0.35), lambda r: bounded(r, -20.3, 82.8))


px32_r4: Adapter = linear(1.0016, -0.03, -58.3, 105.0)


def hx583_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9897), 0.49), -52.6, 111.7)


ax153_r1: Adapter = Calibrator(0.9985, 0.39, -23.7, 109.6)


@calibrate(MODELS, "borealis/px662-r4")

def px662_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9942), 0.31), -28.0, 119.7)


def ax753_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0036), lambda r: shifted(r, 0.08), lambda r: bounded(r, -48.9, 80.8))


tx149_r3: Adapter = partial(scale_shift_clamp, 1.014, -0.32, -44.8, 91.4)


def hx323_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0046), 0.21), -54.5, 80.0)


ax166_r2: Adapter = Calibrator(1.0008, -0.2, -42.6, 111.8)


@calibrate(MODELS, "borealis/px212-r4")

def px212_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9853), -0.22), -55.6, 113.5)


def px975_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, 0.45), lambda r: bounded(r, -43.6, 87.7))


px677_r2: Adapter = linear(0.9908, 0.47, -22.5, 119.8)


def tx725_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0067), -0.27), -40.4, 99.9)


bx146_r3: Adapter = Calibrator(0.9976, 0.29, -51.4, 80.2)


@calibrate(MODELS, "borealis/px829-r4")

def px829_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9875), -0.16), -55.5, 90.5)


def hx435_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.54), lambda r: bounded(r, -24.8, 114.9))


tx168_r4: Adapter = partial(scale_shift_clamp, 1.0074, 0.09, -59.8, 117.4)


def wx193_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9852), -0.55), -28.3, 81.9)


tx775_r1: Adapter = Calibrator(1.0, 0.58, -51.6, 102.2)


@calibrate(MODELS, "borealis/hx870-r2")

def hx870_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.99), 0.36), -24.4, 119.4)


def tx525_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, -0.33), lambda r: bounded(r, -28.0, 82.1))


wx200_r3: Adapter = linear(1.0103, 0.4, -59.0, 96.3)


def px629_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.012), -0.48), -21.9, 93.7)


ax521_r1: Adapter = Calibrator(1.0018, 0.17, -26.1, 117.1)


@calibrate(MODELS, "borealis/ax213-r4")

def ax213_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0037), -0.36), -39.3, 83.4)


def bx254_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, -0.11), lambda r: bounded(r, -39.0, 109.3))


bx584_r3: Adapter = partial(scale_shift_clamp, 1.0093, -0.43, -59.6, 93.2)


def ax314_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0038), 0.52), -28.1, 117.0)


px686_r2: Adapter = Calibrator(0.9876, 0.39, -20.3, 92.3)


@calibrate(MODELS, "borealis/hx512-r3")

def hx512_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9928), 0.0), -55.9, 88.9)


def ax539_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, -0.43), lambda r: bounded(r, -36.9, 83.4))


px686_r3: Adapter = linear(0.9951, -0.58, -51.6, 112.4)


def hx890_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0019), -0.26), -55.8, 90.0)


px911_r1: Adapter = Calibrator(1.0042, -0.59, -31.7, 106.6)


@calibrate(MODELS, "borealis/bx159-r3")

def bx159_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9899), -0.35), -37.8, 100.0)


def wx245_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, 0.15), lambda r: bounded(r, -58.0, 103.4))


bx564_r4: Adapter = partial(scale_shift_clamp, 1.0136, 0.15, -25.3, 109.5)


def px864_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9899), 0.47), -27.9, 82.6)


wx700_r3: Adapter = Calibrator(0.992, -0.56, -30.4, 98.8)


@calibrate(MODELS, "borealis/hx671-r3")

def hx671_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0034), -0.1), -37.8, 110.6)


def hx508_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, 0.3), lambda r: bounded(r, -40.7, 94.1))


hx212_r1: Adapter = linear(1.0129, -0.19, -36.6, 92.2)


def bx345_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0127), 0.58), -24.0, 86.9)


px360_r1: Adapter = Calibrator(0.9902, 0.3, -21.4, 93.6)


@calibrate(MODELS, "borealis/ax92-r2")

def ax92_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0095), 0.36), -33.3, 94.3)


def bx728_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, -0.2), lambda r: bounded(r, -43.5, 109.6))


hx142_r4: Adapter = partial(scale_shift_clamp, 1.0129, 0.54, -52.9, 112.0)


def tx951_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9883), 0.15), -57.3, 102.9)


hx796_r2: Adapter = Calibrator(1.0004, -0.02, -53.2, 94.6)


@calibrate(MODELS, "borealis/hx716-r1")

def hx716_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9914), -0.27), -56.6, 95.9)


def tx588_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, 0.28), lambda r: bounded(r, -41.9, 107.9))


tx524_r4: Adapter = linear(0.9897, -0.36, -33.3, 110.8)


def px442_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0104), -0.35), -58.5, 101.8)


bx763_r4: Adapter = Calibrator(0.9998, 0.04, -40.4, 118.1)


@calibrate(MODELS, "borealis/hx911-r2")

def hx911_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9997), -0.2), -49.7, 117.0)


def ax298_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, -0.09), lambda r: bounded(r, -42.3, 116.9))


bx114_r1: Adapter = partial(scale_shift_clamp, 1.0064, 0.09, -22.2, 93.1)


def bx523_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.995), 0.18), -57.8, 85.5)


hx450_r1: Adapter = Calibrator(0.9961, -0.1, -55.9, 111.7)


@calibrate(MODELS, "borealis/ax940-r2")

def ax940_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0132), -0.38), -21.8, 94.2)


def px179_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, -0.4), lambda r: bounded(r, -54.5, 95.3))


tx525_r4: Adapter = linear(1.0054, -0.3, -37.5, 102.6)


def tx880_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9902), 0.54), -56.2, 85.2)


px843_r1: Adapter = Calibrator(0.9851, -0.29, -21.2, 117.9)


@calibrate(MODELS, "borealis/wx498-r1")

def wx498_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9864), 0.26), -21.2, 106.3)


def ax701_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, -0.13), lambda r: bounded(r, -54.0, 99.2))


hx385_r2: Adapter = partial(scale_shift_clamp, 0.9902, 0.53, -34.0, 89.9)


def tx970_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0003), -0.05), -27.1, 108.7)


px556_r2: Adapter = Calibrator(1.0006, 0.3, -38.4, 82.0)


@calibrate(MODELS, "borealis/px604-r4")

def px604_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.992), 0.18), -27.9, 84.1)


def px657_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, 0.13), lambda r: bounded(r, -28.0, 105.9))


ax160_r2: Adapter = linear(0.9876, 0.34, -29.1, 89.1)


def tx952_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0075), -0.56), -28.5, 83.6)


px381_r4: Adapter = Calibrator(0.9975, -0.31, -32.3, 115.4)


@calibrate(MODELS, "borealis/wx589-r3")

def wx589_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9884), -0.54), -27.6, 98.9)


def tx592_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.44), lambda r: bounded(r, -27.9, 115.6))


hx506_r3: Adapter = partial(scale_shift_clamp, 1.0137, -0.49, -42.4, 110.3)


def hx248_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.992), 0.38), -30.1, 109.6)


bx679_r1: Adapter = Calibrator(0.9908, -0.35, -31.6, 90.8)


@calibrate(MODELS, "borealis/px260-r3")

def px260_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0002), 0.14), -31.9, 118.4)


MODELS.update({
    "borealis/wx752-r2": wx752_r2,
    "borealis/hx300-r2": hx300_r2,
    "borealis/wx122-r3": wx122_r3,
    "borealis/ax678-r3": ax678_r3,
    "borealis/ax281-r4": ax281_r4,
    "borealis/wx240-r3": wx240_r3,
    "borealis/wx415-r3": wx415_r3,
    "borealis/tx236-r4": tx236_r4,
    "borealis/wx409-r4": wx409_r4,
    "borealis/px349-r3": px349_r3,
    "borealis/bx741-r1": bx741_r1,
    "borealis/hx807-r3": hx807_r3,
    "borealis/wx619-r2": wx619_r2,
    "borealis/px282-r1": px282_r1,
    "borealis/hx619-r4": hx619_r4,
    "borealis/hx344-r3": hx344_r3,
    "borealis/wx483-r4": wx483_r4,
    "borealis/ax276-r3": ax276_r3,
    "borealis/ax733-r3": ax733_r3,
    "borealis/bx380-r4": bx380_r4,
    "borealis/px299-r2": px299_r2,
    "borealis/px658-r3": px658_r3,
    "borealis/px298-r3": px298_r3,
    "borealis/wx836-r3": wx836_r3,
    "borealis/wx294-r2": wx294_r2,
    "borealis/px745-r1": px745_r1,
    "borealis/px147-r4": px147_r4,
    "borealis/hx653-r3": hx653_r3,
    "borealis/hx83-r1": hx83_r1,
    "borealis/wx387-r3": wx387_r3,
    "borealis/hx671-r2": hx671_r2,
    "borealis/hx972-r1": hx972_r1,
    "borealis/bx523-r3": bx523_r3,
    "borealis/tx295-r4": tx295_r4,
    "borealis/bx221-r2": bx221_r2,
    "borealis/wx80-r1": wx80_r1,
    "borealis/bx305-r1": bx305_r1,
    "borealis/hx120-r3": hx120_r3,
    "borealis/bx869-r4": bx869_r4,
    "borealis/bx463-r2": bx463_r2,
    "borealis/wx902-r2": wx902_r2,
    "borealis/bx24-r3": bx24_r3,
    "borealis/tx533-r2": tx533_r2,
    "borealis/ax248-r2": ax248_r2,
    "borealis/px55-r4": px55_r4,
    "borealis/wx996-r3": wx996_r3,
    "borealis/px569-r1": px569_r1,
    "borealis/ax381-r2": ax381_r2,
    "borealis/wx491-r4": wx491_r4,
    "borealis/hx865-r4": hx865_r4,
    "borealis/tx371-r4": tx371_r4,
    "borealis/wx606-r3": wx606_r3,
    "borealis/hx855-r3": hx855_r3,
    "borealis/ax666-r2": ax666_r2,
    "borealis/wx305-r1": wx305_r1,
    "borealis/wx944-r2": wx944_r2,
    "borealis/ax280-r4": ax280_r4,
    "borealis/hx816-r1": hx816_r1,
    "borealis/wx381-r1": wx381_r1,
    "borealis/px297-r3": px297_r3,
    "borealis/bx23-r2": bx23_r2,
    "borealis/wx671-r4": wx671_r4,
    "borealis/tx313-r1": tx313_r1,
    "borealis/ax521-r2": ax521_r2,
    "borealis/wx865-r4": wx865_r4,
    "borealis/bx431-r2": bx431_r2,
    "borealis/tx196-r1": tx196_r1,
    "borealis/ax560-r1": ax560_r1,
    "borealis/px508-r4": px508_r4,
    "borealis/bx645-r3": bx645_r3,
    "borealis/px162-r1": px162_r1,
    "borealis/wx771-r4": wx771_r4,
    "borealis/hx903-r4": hx903_r4,
    "borealis/ax658-r1": ax658_r1,
    "borealis/ax750-r1": ax750_r1,
    "borealis/ax766-r1": ax766_r1,
    "borealis/px708-r4": px708_r4,
    "borealis/wx594-r4": wx594_r4,
    "borealis/px894-r4": px894_r4,
    "borealis/tx429-r4": tx429_r4,
    "borealis/ax95-r2": ax95_r2,
    "borealis/wx427-r1": wx427_r1,
    "borealis/bx523-r4": bx523_r4,
    "borealis/wx536-r3": wx536_r3,
    "borealis/px199-r4": px199_r4,
    "borealis/ax271-r3": ax271_r3,
    "borealis/bx272-r3": bx272_r3,
    "borealis/px727-r3": px727_r3,
    "borealis/bx706-r1": bx706_r1,
    "borealis/hx109-r2": hx109_r2,
    "borealis/wx599-r3": wx599_r3,
    "borealis/px773-r1": px773_r1,
    "borealis/bx176-r4": bx176_r4,
    "borealis/ax124-r1": ax124_r1,
    "borealis/bx884-r1": bx884_r1,
    "borealis/ax665-r1": ax665_r1,
    "borealis/hx422-r2": hx422_r2,
    "borealis/hx132-r3": hx132_r3,
    "borealis/tx493-r4": tx493_r4,
    "borealis/hx798-r2": hx798_r2,
    "borealis/wx57-r1": wx57_r1,
    "borealis/bx31-r4": bx31_r4,
    "borealis/ax426-r1": ax426_r1,
    "borealis/wx149-r3": wx149_r3,
    "borealis/tx120-r1": tx120_r1,
    "borealis/px904-r2": px904_r2,
    "borealis/wx771-r3": wx771_r3,
    "borealis/px691-r2": px691_r2,
    "borealis/bx38-r4": bx38_r4,
    "borealis/bx388-r4": bx388_r4,
    "borealis/px977-r2": px977_r2,
    "borealis/hx849-r3": hx849_r3,
    "borealis/tx233-r4": tx233_r4,
    "borealis/tx561-r4": tx561_r4,
    "borealis/hx992-r1": hx992_r1,
    "borealis/px605-r4": px605_r4,
    "borealis/wx520-r2": wx520_r2,
    "borealis/tx561-r3": tx561_r3,
    "borealis/hx136-r1": hx136_r1,
    "borealis/px412-r2": px412_r2,
    "borealis/tx472-r1": tx472_r1,
    "borealis/wx580-r4": wx580_r4,
    "borealis/ax863-r1": ax863_r1,
    "borealis/tx158-r4": tx158_r4,
    "borealis/bx310-r3": bx310_r3,
    "borealis/wx854-r4": wx854_r4,
    "borealis/hx816-r2": hx816_r2,
    "borealis/bx984-r1": bx984_r1,
    "borealis/bx760-r2": bx760_r2,
    "borealis/px216-r1": px216_r1,
    "borealis/wx195-r3": wx195_r3,
    "borealis/bx178-r2": bx178_r2,
    "borealis/bx440-r3": bx440_r3,
    "borealis/tx771-r1": tx771_r1,
    "borealis/wx85-r4": wx85_r4,
    "borealis/hx393-r1": hx393_r1,
    "borealis/wx347-r2": wx347_r2,
    "borealis/wx851-r2": wx851_r2,
    "borealis/tx218-r3": tx218_r3,
    "borealis/tx93-r4": tx93_r4,
    "borealis/tx698-r3": tx698_r3,
    "borealis/tx954-r4": tx954_r4,
    "borealis/bx253-r4": bx253_r4,
    "borealis/tx734-r2": tx734_r2,
    "borealis/tx387-r3": tx387_r3,
    "borealis/wx474-r2": wx474_r2,
    "borealis/bx276-r4": bx276_r4,
    "borealis/px74-r2": px74_r2,
    "borealis/ax47-r2": ax47_r2,
    "borealis/px602-r1": px602_r1,
    "borealis/bx690-r1": bx690_r1,
    "borealis/ax257-r3": ax257_r3,
    "borealis/bx907-r2": bx907_r2,
    "borealis/hx761-r3": hx761_r3,
    "borealis/hx681-r4": hx681_r4,
    "borealis/bx875-r3": bx875_r3,
    "borealis/wx999-r3": wx999_r3,
    "borealis/hx162-r1": hx162_r1,
    "borealis/ax727-r3": ax727_r3,
    "borealis/bx383-r4": bx383_r4,
    "borealis/wx318-r4": wx318_r4,
    "borealis/tx319-r3": tx319_r3,
    "borealis/wx852-r4": wx852_r4,
    "borealis/ax544-r4": ax544_r4,
    "borealis/hx212-r4": hx212_r4,
    "borealis/wx851-r3": wx851_r3,
    "borealis/hx129-r1": hx129_r1,
    "borealis/hx308-r4": hx308_r4,
    "borealis/ax310-r3": ax310_r3,
    "borealis/px914-r2": px914_r2,
    "borealis/wx297-r2": wx297_r2,
    "borealis/bx6-r2": bx6_r2,
    "borealis/tx886-r3": tx886_r3,
    "borealis/tx695-r3": tx695_r3,
    "borealis/ax6-r4": ax6_r4,
    "borealis/hx410-r1": hx410_r1,
    "borealis/px993-r1": px993_r1,
    "borealis/bx397-r4": bx397_r4,
    "borealis/ax222-r4": ax222_r4,
    "borealis/ax923-r1": ax923_r1,
    "borealis/px88-r1": px88_r1,
    "borealis/wx87-r3": wx87_r3,
    "borealis/tx495-r1": tx495_r1,
    "borealis/ax964-r3": ax964_r3,
    "borealis/px131-r3": px131_r3,
    "borealis/tx78-r4": tx78_r4,
    "borealis/bx467-r3": bx467_r3,
    "borealis/wx820-r3": wx820_r3,
    "borealis/tx40-r3": tx40_r3,
    "borealis/ax826-r3": ax826_r3,
    "borealis/ax422-r3": ax422_r3,
    "borealis/bx562-r4": bx562_r4,
    "borealis/tx543-r4": tx543_r4,
    "borealis/px336-r4": px336_r4,
    "borealis/hx210-r2": hx210_r2,
    "borealis/hx444-r2": hx444_r2,
    "borealis/tx246-r3": tx246_r3,
    "borealis/bx534-r3": bx534_r3,
    "borealis/bx699-r3": bx699_r3,
    "borealis/ax638-r2": ax638_r2,
    "borealis/hx88-r2": hx88_r2,
    "borealis/ax573-r2": ax573_r2,
    "borealis/px811-r1": px811_r1,
    "borealis/bx7-r2": bx7_r2,
    "borealis/tx456-r1": tx456_r1,
    "borealis/px368-r1": px368_r1,
    "borealis/px655-r3": px655_r3,
    "borealis/hx830-r3": hx830_r3,
    "borealis/px330-r2": px330_r2,
    "borealis/ax490-r2": ax490_r2,
    "borealis/wx325-r2": wx325_r2,
    "borealis/px630-r2": px630_r2,
    "borealis/ax507-r1": ax507_r1,
    "borealis/wx85-r2": wx85_r2,
    "borealis/wx704-r3": wx704_r3,
    "borealis/hx713-r2": hx713_r2,
    "borealis/wx200-r2": wx200_r2,
    "borealis/tx760-r1": tx760_r1,
    "borealis/hx918-r2": hx918_r2,
    "borealis/hx314-r2": hx314_r2,
    "borealis/hx453-r1": hx453_r1,
    "borealis/wx995-r1": wx995_r1,
    "borealis/tx382-r3": tx382_r3,
    "borealis/tx289-r4": tx289_r4,
    "borealis/tx904-r1": tx904_r1,
    "borealis/hx794-r2": hx794_r2,
    "borealis/bx140-r1": bx140_r1,
    "borealis/px694-r4": px694_r4,
    "borealis/px331-r3": px331_r3,
    "borealis/bx839-r4": bx839_r4,
    "borealis/hx814-r2": hx814_r2,
    "borealis/wx707-r1": wx707_r1,
    "borealis/wx718-r1": wx718_r1,
    "borealis/wx339-r2": wx339_r2,
    "borealis/wx226-r1": wx226_r1,
    "borealis/bx797-r1": bx797_r1,
    "borealis/bx839-r2": bx839_r2,
    "borealis/ax236-r1": ax236_r1,
    "borealis/bx719-r1": bx719_r1,
    "borealis/px505-r2": px505_r2,
    "borealis/tx761-r2": tx761_r2,
    "borealis/hx499-r1": hx499_r1,
    "borealis/tx60-r4": tx60_r4,
    "borealis/bx961-r1": bx961_r1,
    "borealis/bx161-r2": bx161_r2,
    "borealis/bx382-r3": bx382_r3,
    "borealis/bx866-r1": bx866_r1,
    "borealis/bx236-r1": bx236_r1,
    "borealis/bx198-r3": bx198_r3,
    "borealis/hx775-r1": hx775_r1,
    "borealis/tx980-r1": tx980_r1,
    "borealis/tx841-r4": tx841_r4,
    "borealis/px293-r4": px293_r4,
    "borealis/hx624-r1": hx624_r1,
    "borealis/hx817-r1": hx817_r1,
    "borealis/hx271-r3": hx271_r3,
    "borealis/px182-r1": px182_r1,
    "borealis/bx141-r4": bx141_r4,
    "borealis/px190-r2": px190_r2,
    "borealis/hx81-r4": hx81_r4,
    "borealis/hx47-r3": hx47_r3,
    "borealis/ax797-r2": ax797_r2,
    "borealis/hx709-r4": hx709_r4,
    "borealis/hx976-r3": hx976_r3,
    "borealis/px223-r4": px223_r4,
    "borealis/bx881-r2": bx881_r2,
    "borealis/tx81-r1": tx81_r1,
    "borealis/tx587-r3": tx587_r3,
    "borealis/wx21-r3": wx21_r3,
    "borealis/tx689-r3": tx689_r3,
    "borealis/wx567-r2": wx567_r2,
    "borealis/bx800-r2": bx800_r2,
    "borealis/tx815-r3": tx815_r3,
    "borealis/ax964-r4": ax964_r4,
    "borealis/wx48-r1": wx48_r1,
    "borealis/wx323-r3": wx323_r3,
    "borealis/wx470-r2": wx470_r2,
    "borealis/bx323-r3": bx323_r3,
    "borealis/hx511-r4": hx511_r4,
    "borealis/tx829-r4": tx829_r4,
    "borealis/px257-r2": px257_r2,
    "borealis/hx584-r1": hx584_r1,
    "borealis/wx367-r1": wx367_r1,
    "borealis/wx640-r3": wx640_r3,
    "borealis/wx110-r2": wx110_r2,
    "borealis/px10-r4": px10_r4,
    "borealis/bx193-r3": bx193_r3,
    "borealis/wx855-r1": wx855_r1,
    "borealis/bx140-r4": bx140_r4,
    "borealis/hx792-r4": hx792_r4,
    "borealis/tx707-r1": tx707_r1,
    "borealis/bx604-r2": bx604_r2,
    "borealis/hx627-r3": hx627_r3,
    "borealis/tx433-r4": tx433_r4,
    "borealis/bx522-r4": bx522_r4,
    "borealis/px565-r1": px565_r1,
    "borealis/ax974-r2": ax974_r2,
    "borealis/hx875-r3": hx875_r3,
    "borealis/hx717-r1": hx717_r1,
    "borealis/ax265-r3": ax265_r3,
    "borealis/ax966-r3": ax966_r3,
    "borealis/bx191-r4": bx191_r4,
    "borealis/wx969-r3": wx969_r3,
    "borealis/hx930-r4": hx930_r4,
    "borealis/ax933-r4": ax933_r4,
    "borealis/wx736-r1": wx736_r1,
    "borealis/ax406-r2": ax406_r2,
    "borealis/ax138-r2": ax138_r2,
    "borealis/px612-r1": px612_r1,
    "borealis/wx964-r3": wx964_r3,
    "borealis/ax998-r1": ax998_r1,
    "borealis/px312-r1": px312_r1,
    "borealis/ax42-r2": ax42_r2,
    "borealis/ax17-r4": ax17_r4,
    "borealis/hx888-r3": hx888_r3,
    "borealis/ax820-r3": ax820_r3,
    "borealis/ax643-r1": ax643_r1,
    "borealis/wx420-r3": wx420_r3,
    "borealis/wx992-r1": wx992_r1,
    "borealis/hx560-r2": hx560_r2,
    "borealis/wx963-r3": wx963_r3,
    "borealis/wx993-r4": wx993_r4,
    "borealis/wx997-r2": wx997_r2,
    "borealis/bx271-r1": bx271_r1,
    "borealis/wx183-r3": wx183_r3,
    "borealis/wx267-r3": wx267_r3,
    "borealis/px45-r1": px45_r1,
    "borealis/tx152-r2": tx152_r2,
    "borealis/wx11-r2": wx11_r2,
    "borealis/tx261-r4": tx261_r4,
    "borealis/tx282-r3": tx282_r3,
    "borealis/px329-r2": px329_r2,
    "borealis/px899-r1": px899_r1,
    "borealis/hx866-r3": hx866_r3,
    "borealis/wx76-r1": wx76_r1,
    "borealis/hx315-r3": hx315_r3,
    "borealis/bx349-r3": bx349_r3,
    "borealis/wx615-r2": wx615_r2,
    "borealis/wx212-r2": wx212_r2,
    "borealis/ax707-r1": ax707_r1,
    "borealis/ax125-r3": ax125_r3,
    "borealis/bx595-r3": bx595_r3,
    "borealis/tx427-r2": tx427_r2,
    "borealis/tx305-r4": tx305_r4,
    "borealis/wx660-r4": wx660_r4,
    "borealis/px837-r1": px837_r1,
    "borealis/hx737-r3": hx737_r3,
    "borealis/bx756-r3": bx756_r3,
    "borealis/wx185-r2": wx185_r2,
    "borealis/hx963-r2": hx963_r2,
    "borealis/bx421-r3": bx421_r3,
    "borealis/bx38-r1": bx38_r1,
    "borealis/hx673-r4": hx673_r4,
    "borealis/hx480-r2": hx480_r2,
    "borealis/wx422-r2": wx422_r2,
    "borealis/px115-r1": px115_r1,
    "borealis/ax800-r4": ax800_r4,
    "borealis/hx77-r4": hx77_r4,
    "borealis/tx149-r2": tx149_r2,
    "borealis/wx37-r1": wx37_r1,
    "borealis/px380-r2": px380_r2,
    "borealis/wx207-r3": wx207_r3,
    "borealis/wx496-r4": wx496_r4,
    "borealis/bx597-r4": bx597_r4,
    "borealis/ax400-r4": ax400_r4,
    "borealis/wx597-r3": wx597_r3,
    "borealis/hx795-r1": hx795_r1,
    "borealis/bx499-r1": bx499_r1,
    "borealis/hx458-r1": hx458_r1,
    "borealis/ax205-r2": ax205_r2,
    "borealis/px362-r3": px362_r3,
    "borealis/wx512-r4": wx512_r4,
    "borealis/ax408-r4": ax408_r4,
    "borealis/px18-r3": px18_r3,
    "borealis/tx551-r1": tx551_r1,
    "borealis/ax757-r4": ax757_r4,
    "borealis/wx728-r1": wx728_r1,
    "borealis/ax608-r1": ax608_r1,
    "borealis/hx197-r1": hx197_r1,
    "borealis/bx638-r4": bx638_r4,
    "borealis/ax600-r3": ax600_r3,
    "borealis/px930-r1": px930_r1,
    "borealis/bx135-r2": bx135_r2,
    "borealis/px823-r4": px823_r4,
    "borealis/bx621-r1": bx621_r1,
    "borealis/px404-r4": px404_r4,
    "borealis/tx102-r4": tx102_r4,
    "borealis/tx185-r1": tx185_r1,
    "borealis/hx856-r1": hx856_r1,
    "borealis/px473-r4": px473_r4,
    "borealis/bx781-r2": bx781_r2,
    "borealis/ax432-r2": ax432_r2,
    "borealis/px434-r4": px434_r4,
    "borealis/wx423-r4": wx423_r4,
    "borealis/tx531-r4": tx531_r4,
    "borealis/hx486-r1": hx486_r1,
    "borealis/bx414-r4": bx414_r4,
    "borealis/hx107-r1": hx107_r1,
    "borealis/px360-r4": px360_r4,
    "borealis/wx674-r2": wx674_r2,
    "borealis/hx313-r1": hx313_r1,
    "borealis/wx285-r3": wx285_r3,
    "borealis/bx588-r3": bx588_r3,
    "borealis/bx261-r4": bx261_r4,
    "borealis/ax392-r2": ax392_r2,
    "borealis/wx724-r3": wx724_r3,
    "borealis/bx900-r4": bx900_r4,
    "borealis/px936-r2": px936_r2,
    "borealis/bx491-r4": bx491_r4,
    "borealis/hx660-r2": hx660_r2,
    "borealis/wx849-r3": wx849_r3,
    "borealis/bx816-r2": bx816_r2,
    "borealis/bx250-r3": bx250_r3,
    "borealis/px835-r3": px835_r3,
    "borealis/wx608-r3": wx608_r3,
    "borealis/bx770-r3": bx770_r3,
    "borealis/bx128-r2": bx128_r2,
    "borealis/ax574-r1": ax574_r1,
    "borealis/tx323-r3": tx323_r3,
    "borealis/bx998-r1": bx998_r1,
    "borealis/px649-r2": px649_r2,
    "borealis/px397-r4": px397_r4,
    "borealis/tx798-r1": tx798_r1,
    "borealis/ax75-r2": ax75_r2,
    "borealis/tx76-r4": tx76_r4,
    "borealis/wx541-r4": wx541_r4,
    "borealis/ax935-r2": ax935_r2,
    "borealis/wx508-r3": wx508_r3,
    "borealis/tx54-r2": tx54_r2,
    "borealis/px242-r2": px242_r2,
    "borealis/wx980-r4": wx980_r4,
    "borealis/tx801-r3": tx801_r3,
    "borealis/tx111-r2": tx111_r2,
    "borealis/px933-r4": px933_r4,
    "borealis/wx35-r4": wx35_r4,
    "borealis/tx835-r4": tx835_r4,
    "borealis/ax453-r1": ax453_r1,
    "borealis/px519-r1": px519_r1,
    "borealis/bx949-r4": bx949_r4,
    "borealis/wx546-r3": wx546_r3,
    "borealis/wx704-r1": wx704_r1,
    "borealis/ax283-r3": ax283_r3,
    "borealis/wx627-r3": wx627_r3,
    "borealis/ax455-r3": ax455_r3,
    "borealis/bx745-r4": bx745_r4,
    "borealis/ax677-r3": ax677_r3,
    "borealis/tx933-r1": tx933_r1,
    "borealis/hx504-r2": hx504_r2,
    "borealis/px57-r4": px57_r4,
    "borealis/px32-r4": px32_r4,
    "borealis/hx583-r4": hx583_r4,
    "borealis/ax153-r1": ax153_r1,
    "borealis/ax753-r4": ax753_r4,
    "borealis/tx149-r3": tx149_r3,
    "borealis/hx323-r2": hx323_r2,
    "borealis/ax166-r2": ax166_r2,
    "borealis/px975-r2": px975_r2,
    "borealis/px677-r2": px677_r2,
    "borealis/tx725-r4": tx725_r4,
    "borealis/bx146-r3": bx146_r3,
    "borealis/hx435-r3": hx435_r3,
    "borealis/tx168-r4": tx168_r4,
    "borealis/wx193-r2": wx193_r2,
    "borealis/tx775-r1": tx775_r1,
    "borealis/tx525-r1": tx525_r1,
    "borealis/wx200-r3": wx200_r3,
    "borealis/px629-r3": px629_r3,
    "borealis/ax521-r1": ax521_r1,
    "borealis/bx254-r3": bx254_r3,
    "borealis/bx584-r3": bx584_r3,
    "borealis/ax314-r2": ax314_r2,
    "borealis/px686-r2": px686_r2,
    "borealis/ax539-r4": ax539_r4,
    "borealis/px686-r3": px686_r3,
    "borealis/hx890-r3": hx890_r3,
    "borealis/px911-r1": px911_r1,
    "borealis/wx245-r1": wx245_r1,
    "borealis/bx564-r4": bx564_r4,
    "borealis/px864-r2": px864_r2,
    "borealis/wx700-r3": wx700_r3,
    "borealis/hx508-r3": hx508_r3,
    "borealis/hx212-r1": hx212_r1,
    "borealis/bx345-r3": bx345_r3,
    "borealis/px360-r1": px360_r1,
    "borealis/bx728-r1": bx728_r1,
    "borealis/hx142-r4": hx142_r4,
    "borealis/tx951-r2": tx951_r2,
    "borealis/hx796-r2": hx796_r2,
    "borealis/tx588-r3": tx588_r3,
    "borealis/tx524-r4": tx524_r4,
    "borealis/px442-r1": px442_r1,
    "borealis/bx763-r4": bx763_r4,
    "borealis/ax298-r1": ax298_r1,
    "borealis/bx114-r1": bx114_r1,
    "borealis/bx523-r1": bx523_r1,
    "borealis/hx450-r1": hx450_r1,
    "borealis/px179-r1": px179_r1,
    "borealis/tx525-r4": tx525_r4,
    "borealis/tx880-r3": tx880_r3,
    "borealis/px843-r1": px843_r1,
    "borealis/ax701-r1": ax701_r1,
    "borealis/hx385-r2": hx385_r2,
    "borealis/tx970-r3": tx970_r3,
    "borealis/px556-r2": px556_r2,
    "borealis/px657-r1": px657_r1,
    "borealis/ax160-r2": ax160_r2,
    "borealis/tx952-r2": tx952_r2,
    "borealis/px381-r4": px381_r4,
    "borealis/tx592-r3": tx592_r3,
    "borealis/hx506-r3": hx506_r3,
    "borealis/hx248-r2": hx248_r2,
    "borealis/bx679-r1": bx679_r1,
})
