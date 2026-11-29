"""Calibration adapters for Cirrus sensors.

Each adapter applies the vendor's gain and offset, then clamps the value to the range the
sensor is specified for. Models are looked up by ``"cirrus/<model>"``.
"""
from __future__ import annotations

from functools import partial

from ...core import pipe
from ...models import Reading
from ..helpers import Adapter, Calibrator, bounded, calibrate, linear, scale_shift_clamp, scaled, shifted

MODELS: dict[str, Adapter] = {}


def hx711_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, 0.15), lambda r: bounded(r, -40.6, 91.5))


tx734_r2: Adapter = linear(1.0137, 0.1, -43.8, 86.2)


def hx877_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0073), -0.08), -59.9, 105.4)


bx230_r1: Adapter = Calibrator(1.0107, -0.58, -51.6, 100.1)


@calibrate(MODELS, "cirrus/tx681-r4")

def tx681_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9888), 0.09), -40.9, 118.3)


def wx475_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, -0.12), lambda r: bounded(r, -31.2, 96.7))


px105_r2: Adapter = partial(scale_shift_clamp, 1.0069, -0.55, -44.9, 104.0)


def ax352_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9894), -0.35), -20.4, 96.8)


bx122_r4: Adapter = Calibrator(1.0022, 0.19, -33.9, 90.7)


@calibrate(MODELS, "cirrus/tx31-r4")

def tx31_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9931), 0.53), -39.3, 96.1)


def tx191_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, -0.22), lambda r: bounded(r, -53.2, 84.8))


px307_r4: Adapter = linear(0.9941, 0.19, -27.6, 119.1)


def tx486_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0131), 0.29), -32.3, 108.5)


ax627_r4: Adapter = Calibrator(0.989, -0.13, -47.5, 81.1)


@calibrate(MODELS, "cirrus/ax399-r1")

def ax399_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0059), -0.16), -22.0, 104.8)


def bx82_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, -0.48), lambda r: bounded(r, -34.0, 90.1))


bx769_r1: Adapter = partial(scale_shift_clamp, 0.9871, 0.27, -54.9, 117.0)


def bx368_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9869), -0.47), -39.0, 89.7)


bx14_r3: Adapter = Calibrator(0.9939, 0.25, -35.0, 99.4)


@calibrate(MODELS, "cirrus/wx947-r1")

def wx947_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9921), -0.41), -51.3, 95.9)


def wx226_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, -0.24), lambda r: bounded(r, -33.3, 94.6))


tx189_r2: Adapter = linear(1.0085, -0.57, -52.3, 114.5)


def ax163_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0111), -0.24), -45.1, 90.0)


ax232_r4: Adapter = Calibrator(1.002, 0.5, -53.0, 98.3)


@calibrate(MODELS, "cirrus/tx427-r1")

def tx427_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0108), 0.43), -45.2, 101.0)


def tx886_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, -0.47), lambda r: bounded(r, -32.8, 90.1))


ax542_r3: Adapter = partial(scale_shift_clamp, 0.9937, 0.14, -26.1, 102.7)


def px975_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0104), 0.52), -31.2, 93.9)


bx227_r1: Adapter = Calibrator(0.9947, 0.49, -32.4, 95.1)


@calibrate(MODELS, "cirrus/hx805-r4")

def hx805_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0125), -0.37), -32.7, 91.2)


def px338_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, -0.35), lambda r: bounded(r, -33.1, 89.0))


px577_r2: Adapter = linear(0.9873, -0.45, -59.5, 113.0)


def bx500_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0044), -0.29), -25.9, 86.6)


ax486_r1: Adapter = Calibrator(1.0055, 0.36, -55.8, 81.3)


@calibrate(MODELS, "cirrus/hx633-r4")

def hx633_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9931), -0.17), -57.3, 112.5)


def px291_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, 0.02), lambda r: bounded(r, -36.1, 101.0))


tx562_r3: Adapter = partial(scale_shift_clamp, 0.9892, -0.14, -40.1, 95.9)


def hx751_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.014), 0.13), -41.3, 93.1)


px359_r3: Adapter = Calibrator(0.9914, 0.28, -55.9, 87.2)


@calibrate(MODELS, "cirrus/ax262-r2")

def ax262_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9879), -0.06), -45.4, 114.2)


def wx122_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, -0.54), lambda r: bounded(r, -23.2, 93.4))


wx48_r4: Adapter = linear(0.9902, 0.24, -41.2, 89.4)


def hx421_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0095), 0.15), -35.4, 91.0)


ax572_r2: Adapter = Calibrator(1.0099, -0.11, -36.9, 90.5)


@calibrate(MODELS, "cirrus/hx851-r1")

def hx851_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0124), -0.37), -43.7, 91.2)


def wx523_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, 0.48), lambda r: bounded(r, -42.8, 115.3))


wx943_r2: Adapter = partial(scale_shift_clamp, 1.0115, -0.51, -32.0, 90.5)


def wx350_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0054), -0.02), -28.1, 94.0)


ax954_r2: Adapter = Calibrator(0.9902, 0.6, -55.2, 105.2)


@calibrate(MODELS, "cirrus/tx754-r1")

def tx754_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9956), 0.42), -36.9, 81.9)


def tx419_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, 0.58), lambda r: bounded(r, -35.1, 91.6))


px422_r2: Adapter = linear(1.0043, -0.39, -47.8, 95.4)


def tx818_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0041), -0.48), -33.1, 105.5)


wx551_r1: Adapter = Calibrator(1.0145, -0.51, -41.8, 93.7)


@calibrate(MODELS, "cirrus/tx690-r3")

def tx690_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9979), 0.12), -43.8, 87.7)


def wx52_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, -0.55), lambda r: bounded(r, -38.2, 92.7))


tx121_r3: Adapter = partial(scale_shift_clamp, 0.9933, -0.26, -29.3, 87.5)


def wx629_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9951), -0.19), -34.7, 113.1)


bx892_r3: Adapter = Calibrator(0.9958, 0.04, -43.0, 85.5)


@calibrate(MODELS, "cirrus/px571-r3")

def px571_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9945), 0.35), -30.2, 101.3)


def hx844_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, -0.04), lambda r: bounded(r, -51.3, 80.5))


hx369_r2: Adapter = linear(1.0094, -0.37, -55.9, 87.0)


def px232_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0041), -0.25), -53.8, 92.5)


ax805_r1: Adapter = Calibrator(1.0143, 0.46, -37.9, 103.6)


@calibrate(MODELS, "cirrus/wx423-r4")

def wx423_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9948), -0.27), -28.1, 104.4)


def ax66_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.27), lambda r: bounded(r, -23.2, 87.6))


wx569_r1: Adapter = partial(scale_shift_clamp, 0.994, 0.49, -55.3, 109.9)


def wx39_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0051), -0.31), -36.4, 91.7)


bx354_r4: Adapter = Calibrator(0.9903, 0.43, -28.2, 98.6)


@calibrate(MODELS, "cirrus/wx580-r4")

def wx580_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.013), 0.11), -44.2, 95.8)


def wx332_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, -0.19), lambda r: bounded(r, -53.0, 103.3))


bx807_r3: Adapter = linear(0.9951, 0.09, -23.9, 105.7)


def hx623_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0005), 0.01), -36.4, 102.9)


ax134_r1: Adapter = Calibrator(0.9885, -0.26, -28.5, 83.0)


@calibrate(MODELS, "cirrus/wx977-r4")

def wx977_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0095), -0.32), -38.7, 110.2)


def px830_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, 0.42), lambda r: bounded(r, -49.1, 86.9))


ax496_r2: Adapter = partial(scale_shift_clamp, 0.9913, -0.3, -55.7, 97.8)


def ax365_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0122), -0.33), -22.7, 101.8)


tx754_r3: Adapter = Calibrator(1.0042, -0.5, -56.1, 111.4)


@calibrate(MODELS, "cirrus/bx317-r2")

def bx317_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9899), -0.17), -55.9, 87.2)


def bx338_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9991), lambda r: shifted(r, -0.56), lambda r: bounded(r, -28.5, 108.2))


tx607_r1: Adapter = linear(1.0125, 0.59, -36.9, 82.0)


def hx348_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.008), 0.59), -33.7, 109.5)


hx251_r4: Adapter = Calibrator(0.998, 0.26, -29.9, 97.9)


@calibrate(MODELS, "cirrus/tx586-r2")

def tx586_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9864), -0.46), -38.6, 92.5)


def px90_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, 0.33), lambda r: bounded(r, -40.8, 105.9))


tx152_r2: Adapter = partial(scale_shift_clamp, 0.9979, -0.2, -51.0, 117.0)


def ax417_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9942), -0.14), -51.5, 115.2)


ax62_r1: Adapter = Calibrator(0.9896, -0.19, -20.4, 98.7)


@calibrate(MODELS, "cirrus/ax382-r4")

def ax382_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9924), 0.47), -52.6, 115.0)


def hx511_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.59), lambda r: bounded(r, -45.1, 82.6))


bx555_r3: Adapter = linear(0.9893, -0.54, -31.7, 95.7)


def px234_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0104), -0.04), -28.4, 94.7)


ax644_r1: Adapter = Calibrator(1.0129, 0.54, -54.7, 91.8)


@calibrate(MODELS, "cirrus/wx355-r1")

def wx355_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9881), -0.21), -42.9, 112.2)


def px426_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, 0.11), lambda r: bounded(r, -41.9, 99.9))


px318_r4: Adapter = partial(scale_shift_clamp, 0.9851, 0.26, -31.1, 99.0)


def tx593_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9927), -0.29), -48.6, 91.4)


ax696_r2: Adapter = Calibrator(0.9851, -0.01, -40.1, 109.9)


@calibrate(MODELS, "cirrus/wx854-r1")

def wx854_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9979), 0.38), -55.1, 106.5)


def ax795_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, -0.43), lambda r: bounded(r, -55.6, 94.2))


wx751_r3: Adapter = linear(0.9875, -0.05, -45.6, 87.9)


def bx339_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9953), -0.11), -38.2, 86.8)


tx835_r4: Adapter = Calibrator(0.996, -0.33, -34.7, 108.0)


@calibrate(MODELS, "cirrus/tx773-r4")

def tx773_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9922), -0.06), -25.5, 118.7)


def ax804_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, 0.23), lambda r: bounded(r, -40.6, 110.5))


wx312_r2: Adapter = partial(scale_shift_clamp, 1.0106, 0.23, -52.2, 86.0)


def tx651_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0048), -0.55), -54.9, 82.7)


bx702_r4: Adapter = Calibrator(1.0093, -0.09, -40.9, 104.0)


@calibrate(MODELS, "cirrus/bx17-r2")

def bx17_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9983), 0.46), -53.7, 93.1)


def tx945_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9928), lambda r: shifted(r, -0.38), lambda r: bounded(r, -33.0, 88.3))


ax32_r4: Adapter = linear(0.9911, -0.58, -36.8, 101.0)


def bx27_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9895), -0.2), -30.9, 110.6)


hx366_r2: Adapter = Calibrator(0.9917, -0.28, -49.6, 94.5)


@calibrate(MODELS, "cirrus/px266-r3")

def px266_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9894), -0.41), -37.4, 108.8)


def px94_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, 0.36), lambda r: bounded(r, -27.1, 102.7))


bx639_r2: Adapter = partial(scale_shift_clamp, 0.999, 0.47, -48.7, 104.1)


def px952_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0063), -0.05), -33.4, 86.1)


tx424_r1: Adapter = Calibrator(0.9872, 0.44, -42.3, 106.9)


@calibrate(MODELS, "cirrus/px342-r2")

def px342_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9996), 0.3), -32.3, 82.7)


def tx363_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0021), lambda r: shifted(r, -0.41), lambda r: bounded(r, -52.2, 115.4))


bx761_r1: Adapter = linear(1.013, 0.07, -22.0, 81.3)


def hx656_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9901), 0.13), -46.7, 118.5)


bx137_r1: Adapter = Calibrator(0.9939, -0.12, -47.3, 101.0)


@calibrate(MODELS, "cirrus/px140-r3")

def px140_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9998), -0.38), -35.9, 111.8)


def ax358_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, -0.22), lambda r: bounded(r, -42.2, 86.2))


hx500_r2: Adapter = partial(scale_shift_clamp, 1.0061, 0.45, -40.2, 115.3)


def tx307_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9962), 0.12), -31.0, 97.7)


bx686_r1: Adapter = Calibrator(0.9926, -0.22, -20.8, 111.6)


@calibrate(MODELS, "cirrus/hx659-r2")

def hx659_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9894), -0.04), -56.5, 89.1)


def tx128_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, 0.1), lambda r: bounded(r, -43.0, 83.8))


hx919_r2: Adapter = linear(0.9892, -0.31, -23.6, 87.5)


def tx987_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0046), 0.44), -51.7, 93.3)


bx400_r2: Adapter = Calibrator(1.0076, -0.36, -57.6, 103.6)


@calibrate(MODELS, "cirrus/ax654-r4")

def ax654_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0041), -0.26), -31.6, 116.1)


def px927_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, 0.05), lambda r: bounded(r, -21.8, 115.7))


tx334_r1: Adapter = partial(scale_shift_clamp, 1.0071, -0.09, -35.1, 112.0)


def tx638_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0111), 0.58), -45.6, 107.3)


tx538_r1: Adapter = Calibrator(0.9946, -0.48, -53.1, 108.4)


@calibrate(MODELS, "cirrus/ax492-r4")

def ax492_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0135), -0.48), -41.3, 89.0)


def ax797_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, -0.12), lambda r: bounded(r, -21.0, 101.2))


bx642_r3: Adapter = linear(0.9852, 0.58, -52.1, 93.0)


def wx208_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0031), 0.47), -34.0, 111.7)


hx649_r2: Adapter = Calibrator(1.0114, 0.35, -21.8, 94.3)


@calibrate(MODELS, "cirrus/ax858-r1")

def ax858_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.996), 0.08), -41.1, 87.7)


def hx395_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, -0.55), lambda r: bounded(r, -45.0, 108.3))


tx791_r4: Adapter = partial(scale_shift_clamp, 0.9868, 0.49, -40.3, 111.8)


def ax884_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0048), -0.1), -39.8, 82.7)


hx725_r2: Adapter = Calibrator(0.9891, -0.24, -24.3, 119.5)


@calibrate(MODELS, "cirrus/bx171-r2")

def bx171_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0046), -0.56), -39.9, 119.1)


def tx920_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, -0.14), lambda r: bounded(r, -42.8, 89.1))


wx124_r2: Adapter = linear(0.9863, -0.0, -57.4, 92.8)


def tx675_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9875), -0.34), -46.0, 96.3)


px332_r1: Adapter = Calibrator(0.9857, 0.58, -45.9, 119.6)


@calibrate(MODELS, "cirrus/tx407-r4")

def tx407_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9865), -0.42), -22.5, 99.2)


def wx75_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, 0.25), lambda r: bounded(r, -47.7, 96.3))


hx306_r2: Adapter = partial(scale_shift_clamp, 0.9927, 0.4, -57.3, 94.9)


def bx72_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0014), 0.3), -23.7, 94.1)


bx93_r1: Adapter = Calibrator(0.989, 0.48, -56.6, 97.5)


@calibrate(MODELS, "cirrus/ax484-r4")

def ax484_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9988), -0.32), -54.2, 83.3)


def wx228_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, 0.07), lambda r: bounded(r, -58.0, 98.8))


px313_r2: Adapter = linear(1.0131, -0.44, -31.4, 80.4)


def ax217_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9859), -0.49), -23.5, 91.2)


ax185_r1: Adapter = Calibrator(0.9908, 0.05, -50.1, 109.1)


@calibrate(MODELS, "cirrus/px857-r1")

def px857_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9912), 0.28), -29.7, 112.8)


def wx422_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, 0.3), lambda r: bounded(r, -55.0, 81.6))


wx41_r3: Adapter = partial(scale_shift_clamp, 1.014, 0.45, -32.4, 86.0)


def px188_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9933), -0.1), -28.1, 105.4)


bx672_r2: Adapter = Calibrator(0.99, 0.21, -37.3, 85.4)


@calibrate(MODELS, "cirrus/tx466-r1")

def tx466_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9899), 0.29), -47.7, 80.9)


def px560_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, -0.26), lambda r: bounded(r, -43.7, 83.6))


ax164_r2: Adapter = linear(0.9889, -0.45, -28.4, 108.2)


def tx215_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9881), 0.34), -27.6, 105.7)


bx854_r2: Adapter = Calibrator(0.9959, 0.39, -52.4, 102.3)


@calibrate(MODELS, "cirrus/px647-r4")

def px647_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0002), 0.38), -52.6, 116.4)


def px451_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, -0.12), lambda r: bounded(r, -25.1, 83.2))


tx527_r1: Adapter = partial(scale_shift_clamp, 1.0029, 0.11, -59.2, 114.6)


def bx940_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0117), -0.29), -52.5, 97.5)


bx954_r1: Adapter = Calibrator(1.0011, -0.07, -22.2, 116.6)


@calibrate(MODELS, "cirrus/wx332-r2")

def wx332_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9902), -0.46), -42.7, 87.7)


def tx189_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, 0.34), lambda r: bounded(r, -41.4, 116.1))


bx743_r2: Adapter = linear(0.9875, 0.21, -58.3, 103.5)


def tx681_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9874), -0.04), -57.0, 99.9)


wx574_r2: Adapter = Calibrator(0.9873, 0.55, -43.2, 111.9)


@calibrate(MODELS, "cirrus/ax703-r2")

def ax703_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9891), 0.01), -45.7, 102.8)


def tx786_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, 0.36), lambda r: bounded(r, -46.8, 80.1))


tx757_r3: Adapter = partial(scale_shift_clamp, 0.9928, -0.11, -35.0, 97.6)


def bx39_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9889), -0.28), -48.4, 93.5)


bx561_r2: Adapter = Calibrator(1.0135, -0.24, -53.5, 100.7)


@calibrate(MODELS, "cirrus/ax512-r1")

def ax512_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0131), 0.13), -32.7, 119.1)


def wx194_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, -0.32), lambda r: bounded(r, -32.2, 87.4))


px842_r2: Adapter = linear(0.9887, 0.32, -21.1, 90.2)


def wx992_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9958), 0.46), -35.8, 95.3)


ax884_r2: Adapter = Calibrator(1.0125, -0.05, -30.1, 99.1)


@calibrate(MODELS, "cirrus/bx698-r1")

def bx698_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9991), 0.44), -44.6, 109.9)


def ax446_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, -0.35), lambda r: bounded(r, -48.2, 92.5))


wx553_r3: Adapter = partial(scale_shift_clamp, 0.9944, 0.49, -38.2, 92.5)


def wx538_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.008), -0.24), -31.2, 103.4)


hx404_r4: Adapter = Calibrator(1.0052, 0.14, -27.7, 112.5)


@calibrate(MODELS, "cirrus/px381-r4")

def px381_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9991), -0.15), -58.7, 118.4)


def hx549_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, -0.01), lambda r: bounded(r, -50.9, 115.0))


px707_r2: Adapter = linear(0.9892, -0.08, -31.0, 116.3)


def tx602_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9958), 0.34), -54.8, 86.0)


ax71_r4: Adapter = Calibrator(1.01, -0.04, -58.5, 86.1)


@calibrate(MODELS, "cirrus/bx947-r1")

def bx947_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0089), -0.17), -56.8, 118.1)


def wx958_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, -0.56), lambda r: bounded(r, -53.0, 91.1))


tx138_r3: Adapter = partial(scale_shift_clamp, 0.9938, -0.26, -46.0, 80.7)


def bx368_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0089), -0.2), -26.4, 112.8)


wx494_r2: Adapter = Calibrator(1.0037, -0.43, -38.4, 90.3)


@calibrate(MODELS, "cirrus/hx115-r2")

def hx115_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.996), 0.15), -53.1, 84.9)


def px443_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, -0.17), lambda r: bounded(r, -32.2, 114.0))


bx10_r3: Adapter = linear(0.9994, 0.52, -35.8, 100.5)


def ax828_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.007), 0.06), -27.2, 106.7)


hx720_r1: Adapter = Calibrator(0.9938, -0.05, -40.7, 104.5)


@calibrate(MODELS, "cirrus/hx80-r4")

def hx80_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.986), 0.2), -50.8, 116.2)


def tx41_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, 0.44), lambda r: bounded(r, -59.5, 99.5))


ax853_r2: Adapter = partial(scale_shift_clamp, 1.0099, -0.2, -30.7, 101.1)


def hx468_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0109), 0.31), -54.9, 116.8)


hx929_r1: Adapter = Calibrator(1.006, 0.13, -39.0, 115.3)


@calibrate(MODELS, "cirrus/ax155-r3")

def ax155_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0115), -0.4), -58.0, 93.3)


def tx508_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, -0.33), lambda r: bounded(r, -30.0, 81.3))


tx586_r3: Adapter = linear(0.9917, -0.42, -38.9, 107.7)


def ax807_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9997), 0.35), -40.8, 103.6)


bx462_r4: Adapter = Calibrator(1.0062, -0.49, -42.7, 98.7)


@calibrate(MODELS, "cirrus/wx265-r3")

def wx265_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9869), -0.29), -42.3, 80.0)


def bx247_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, 0.19), lambda r: bounded(r, -34.0, 110.3))


bx439_r3: Adapter = partial(scale_shift_clamp, 0.9862, -0.07, -41.0, 94.6)


def tx249_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0084), -0.49), -50.0, 97.8)


tx753_r1: Adapter = Calibrator(0.9922, -0.59, -55.5, 101.1)


@calibrate(MODELS, "cirrus/ax765-r3")

def ax765_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0075), -0.39), -51.7, 114.3)


def ax137_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, -0.32), lambda r: bounded(r, -49.1, 102.5))


px639_r3: Adapter = linear(1.0011, -0.05, -37.4, 103.5)


def hx445_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0042), -0.53), -23.3, 87.3)


bx100_r3: Adapter = Calibrator(0.9874, 0.49, -46.0, 103.6)


@calibrate(MODELS, "cirrus/px865-r4")

def px865_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0015), -0.16), -32.4, 93.8)


def bx581_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, 0.39), lambda r: bounded(r, -54.2, 113.7))


bx652_r2: Adapter = partial(scale_shift_clamp, 0.9897, -0.08, -24.4, 100.4)


def bx357_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0048), 0.08), -33.8, 90.3)


hx357_r3: Adapter = Calibrator(0.9872, 0.16, -51.6, 102.9)


@calibrate(MODELS, "cirrus/hx764-r1")

def hx764_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9948), -0.07), -55.5, 108.7)


def bx538_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, -0.29), lambda r: bounded(r, -54.4, 105.8))


px789_r2: Adapter = linear(0.9854, 0.34, -23.9, 108.0)


def bx24_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9988), -0.03), -21.5, 86.1)


tx846_r2: Adapter = Calibrator(1.006, 0.12, -34.1, 106.3)


@calibrate(MODELS, "cirrus/hx785-r4")

def hx785_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9992), 0.0), -21.7, 117.7)


def hx505_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, -0.56), lambda r: bounded(r, -40.3, 91.0))


tx855_r1: Adapter = partial(scale_shift_clamp, 1.0055, 0.33, -57.2, 119.8)


def hx466_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0096), 0.47), -43.6, 88.3)


wx382_r2: Adapter = Calibrator(1.0025, 0.5, -41.4, 93.0)


@calibrate(MODELS, "cirrus/hx149-r2")

def hx149_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9891), 0.52), -50.8, 109.5)


def ax768_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, -0.49), lambda r: bounded(r, -57.8, 106.6))


ax482_r2: Adapter = linear(0.9948, -0.1, -39.8, 83.9)


def hx648_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0018), 0.34), -36.8, 85.6)


ax662_r4: Adapter = Calibrator(1.0039, -0.24, -22.0, 89.6)


@calibrate(MODELS, "cirrus/px827-r4")

def px827_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9961), -0.59), -47.6, 87.5)


def wx894_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.04), lambda r: bounded(r, -32.9, 95.1))


px276_r1: Adapter = partial(scale_shift_clamp, 1.0111, 0.12, -54.3, 114.8)


def ax195_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9864), -0.1), -33.5, 81.0)


wx36_r1: Adapter = Calibrator(1.0039, 0.19, -51.0, 94.0)


@calibrate(MODELS, "cirrus/ax620-r1")

def ax620_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0006), -0.42), -45.6, 81.1)


def ax454_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, -0.3), lambda r: bounded(r, -30.9, 110.5))


px432_r1: Adapter = linear(1.0114, -0.08, -42.8, 114.1)


def hx42_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.994), -0.2), -43.4, 98.6)


ax880_r4: Adapter = Calibrator(1.0132, -0.28, -56.2, 87.0)


@calibrate(MODELS, "cirrus/px998-r1")

def px998_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.997), 0.13), -32.0, 114.5)


def tx264_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, -0.25), lambda r: bounded(r, -20.2, 91.0))


bx8_r2: Adapter = partial(scale_shift_clamp, 0.9934, -0.02, -52.5, 88.5)


def wx362_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9921), -0.25), -47.1, 90.2)


ax29_r1: Adapter = Calibrator(0.9992, 0.12, -34.5, 92.8)


@calibrate(MODELS, "cirrus/ax331-r3")

def ax331_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0126), 0.42), -59.0, 109.5)


def px523_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, 0.3), lambda r: bounded(r, -46.4, 93.2))


px787_r4: Adapter = linear(0.9933, 0.54, -30.4, 97.7)


def bx346_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9873), 0.42), -39.0, 83.9)


bx951_r4: Adapter = Calibrator(1.0147, 0.41, -26.2, 118.8)


@calibrate(MODELS, "cirrus/tx379-r2")

def tx379_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0132), -0.34), -54.5, 90.5)


def px972_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, -0.57), lambda r: bounded(r, -27.9, 106.3))


tx995_r3: Adapter = partial(scale_shift_clamp, 1.0083, 0.27, -44.1, 94.5)


def wx325_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0072), -0.51), -52.6, 98.8)


px608_r1: Adapter = Calibrator(0.9991, -0.28, -38.1, 81.0)


@calibrate(MODELS, "cirrus/ax693-r4")

def ax693_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9889), -0.32), -23.6, 101.4)


def px532_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, -0.03), lambda r: bounded(r, -50.2, 85.2))


tx379_r4: Adapter = linear(1.0007, 0.08, -47.1, 113.7)


def hx286_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9989), -0.52), -56.2, 109.4)


ax297_r2: Adapter = Calibrator(0.9963, -0.32, -23.8, 105.0)


@calibrate(MODELS, "cirrus/ax712-r4")

def ax712_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9894), 0.57), -52.2, 99.4)


def bx438_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, 0.37), lambda r: bounded(r, -57.6, 116.1))


bx705_r3: Adapter = partial(scale_shift_clamp, 0.9987, 0.15, -42.7, 86.6)


def wx688_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0049), 0.33), -50.6, 116.0)


px112_r4: Adapter = Calibrator(1.0079, -0.43, -31.9, 87.0)


@calibrate(MODELS, "cirrus/px928-r3")

def px928_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9924), -0.45), -33.7, 90.6)


def ax573_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, -0.49), lambda r: bounded(r, -36.7, 101.5))


wx49_r4: Adapter = linear(1.001, 0.01, -50.3, 106.1)


def hx88_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.003), 0.1), -47.9, 106.4)


tx576_r1: Adapter = Calibrator(1.01, -0.5, -58.0, 118.9)


@calibrate(MODELS, "cirrus/bx908-r4")

def bx908_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9859), 0.06), -44.0, 111.6)


def px388_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, -0.44), lambda r: bounded(r, -42.4, 85.8))


bx840_r2: Adapter = partial(scale_shift_clamp, 1.0112, -0.45, -55.4, 104.5)


def px109_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0037), 0.58), -59.9, 101.3)


tx664_r3: Adapter = Calibrator(1.0138, 0.2, -31.5, 112.1)


@calibrate(MODELS, "cirrus/px405-r4")

def px405_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9966), 0.16), -48.5, 93.6)


def px342_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, 0.51), lambda r: bounded(r, -28.6, 119.3))


tx217_r1: Adapter = linear(0.9885, 0.03, -22.9, 110.3)


def hx652_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9917), -0.27), -51.7, 89.8)


ax911_r4: Adapter = Calibrator(1.0022, -0.55, -52.8, 80.9)


@calibrate(MODELS, "cirrus/hx915-r4")

def hx915_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9908), 0.2), -24.9, 100.4)


def bx625_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, -0.59), lambda r: bounded(r, -35.1, 118.5))


hx267_r2: Adapter = partial(scale_shift_clamp, 0.9995, 0.16, -41.0, 103.6)


def wx149_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0101), 0.03), -55.9, 88.0)


px295_r4: Adapter = Calibrator(1.0092, 0.04, -59.4, 115.8)


@calibrate(MODELS, "cirrus/tx968-r1")

def tx968_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9992), -0.04), -54.8, 80.4)


def bx545_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, 0.45), lambda r: bounded(r, -40.0, 82.1))


ax187_r1: Adapter = linear(1.0083, 0.02, -22.3, 100.5)


def tx884_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0109), -0.58), -57.3, 89.4)


tx492_r4: Adapter = Calibrator(1.0147, -0.42, -45.7, 103.9)


@calibrate(MODELS, "cirrus/ax14-r3")

def ax14_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0008), -0.33), -20.4, 116.5)


def tx359_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, -0.26), lambda r: bounded(r, -43.5, 100.0))


hx201_r1: Adapter = partial(scale_shift_clamp, 1.0024, 0.34, -33.6, 103.4)


def ax609_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9953), -0.42), -56.3, 92.5)


ax147_r4: Adapter = Calibrator(0.9872, -0.51, -42.2, 104.1)


@calibrate(MODELS, "cirrus/bx58-r2")

def bx58_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.004), -0.19), -33.7, 113.2)


def wx218_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, 0.34), lambda r: bounded(r, -43.4, 115.9))


px991_r3: Adapter = linear(0.9859, 0.49, -36.8, 84.1)


def bx29_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9933), 0.47), -45.8, 86.5)


px511_r3: Adapter = Calibrator(1.0049, -0.02, -34.3, 104.9)


@calibrate(MODELS, "cirrus/wx677-r4")

def wx677_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0055), 0.36), -39.7, 105.3)


def hx607_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, 0.22), lambda r: bounded(r, -56.7, 103.4))


bx642_r1: Adapter = partial(scale_shift_clamp, 0.9876, -0.25, -41.0, 86.9)


def wx107_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9879), -0.11), -22.7, 84.7)


px961_r2: Adapter = Calibrator(0.9866, 0.1, -57.1, 109.6)


@calibrate(MODELS, "cirrus/bx373-r1")

def bx373_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0057), 0.13), -43.6, 96.5)


def px784_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, -0.57), lambda r: bounded(r, -55.1, 93.4))


px123_r4: Adapter = linear(1.0106, -0.09, -25.6, 83.2)


def bx42_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9981), 0.01), -55.4, 82.5)


tx865_r3: Adapter = Calibrator(0.9987, -0.31, -20.7, 94.3)


@calibrate(MODELS, "cirrus/wx38-r3")

def wx38_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0028), -0.0), -31.6, 101.4)


def hx42_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.59), lambda r: bounded(r, -44.2, 86.6))


bx184_r4: Adapter = partial(scale_shift_clamp, 1.0095, -0.44, -51.6, 105.8)


def wx393_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.989), -0.05), -32.1, 113.4)


px822_r4: Adapter = Calibrator(1.0016, 0.35, -29.6, 96.8)


@calibrate(MODELS, "cirrus/ax90-r3")

def ax90_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.002), -0.53), -46.7, 95.5)


def px19_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, 0.17), lambda r: bounded(r, -20.3, 101.7))


px402_r3: Adapter = linear(1.0028, -0.3, -22.4, 98.7)


def px268_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0067), -0.05), -40.8, 82.3)


wx661_r1: Adapter = Calibrator(0.9982, 0.03, -36.2, 102.6)


@calibrate(MODELS, "cirrus/bx476-r1")

def bx476_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9953), 0.06), -22.0, 84.4)


def ax705_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, -0.5), lambda r: bounded(r, -28.9, 112.0))


ax42_r2: Adapter = partial(scale_shift_clamp, 1.0023, -0.1, -24.7, 103.7)


def tx575_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9972), 0.11), -36.4, 96.2)


tx504_r3: Adapter = Calibrator(1.0107, -0.0, -51.6, 101.9)


@calibrate(MODELS, "cirrus/tx486-r1")

def tx486_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9874), -0.32), -58.5, 92.5)


def tx227_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, 0.16), lambda r: bounded(r, -56.4, 90.7))


hx544_r1: Adapter = linear(0.9882, 0.14, -29.6, 80.5)


def wx170_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9965), 0.03), -54.3, 109.4)


hx595_r1: Adapter = Calibrator(1.0124, 0.43, -36.4, 118.9)


@calibrate(MODELS, "cirrus/tx803-r4")

def tx803_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0038), -0.53), -21.8, 81.7)


def tx580_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, 0.58), lambda r: bounded(r, -26.9, 92.6))


hx818_r4: Adapter = partial(scale_shift_clamp, 0.9932, 0.07, -41.6, 115.0)


def px142_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0005), -0.09), -28.2, 88.0)


wx119_r1: Adapter = Calibrator(0.992, -0.47, -47.0, 119.7)


@calibrate(MODELS, "cirrus/tx439-r4")

def tx439_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9869), 0.11), -26.4, 88.3)


def px952_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, 0.6), lambda r: bounded(r, -32.9, 91.2))


wx183_r1: Adapter = linear(0.9889, 0.18, -27.8, 88.5)


def wx394_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9878), -0.31), -22.0, 103.1)


wx524_r1: Adapter = Calibrator(1.0065, -0.43, -56.8, 111.8)


@calibrate(MODELS, "cirrus/bx474-r1")

def bx474_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0024), 0.44), -37.5, 108.3)


def hx282_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, 0.41), lambda r: bounded(r, -28.0, 111.0))


tx477_r2: Adapter = partial(scale_shift_clamp, 1.0034, 0.3, -31.2, 106.6)


def ax395_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9989), 0.14), -41.0, 85.7)


ax59_r1: Adapter = Calibrator(0.9865, -0.14, -40.3, 109.5)


@calibrate(MODELS, "cirrus/ax941-r3")

def ax941_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9981), -0.6), -40.3, 112.4)


def px198_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, 0.41), lambda r: bounded(r, -44.4, 106.7))


ax347_r1: Adapter = linear(0.9955, -0.45, -41.3, 115.2)


def ax516_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9966), 0.37), -59.8, 84.9)


hx804_r4: Adapter = Calibrator(0.9942, 0.35, -36.6, 80.1)


@calibrate(MODELS, "cirrus/tx536-r1")

def tx536_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0083), -0.12), -46.5, 101.7)


def bx105_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.09), lambda r: bounded(r, -59.0, 92.1))


px642_r1: Adapter = partial(scale_shift_clamp, 1.0135, -0.19, -31.0, 107.9)


def wx616_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0016), 0.6), -38.3, 86.5)


ax925_r4: Adapter = Calibrator(1.0149, 0.46, -36.6, 85.6)


@calibrate(MODELS, "cirrus/bx249-r4")

def bx249_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9918), -0.21), -27.2, 88.2)


def px133_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, 0.03), lambda r: bounded(r, -52.9, 117.4))


hx687_r1: Adapter = linear(1.0049, -0.45, -28.9, 113.5)


def bx199_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0003), 0.45), -42.7, 104.9)


tx985_r4: Adapter = Calibrator(1.0074, -0.14, -54.0, 105.5)


@calibrate(MODELS, "cirrus/ax157-r3")

def ax157_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9898), -0.33), -20.4, 105.1)


def ax838_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, 0.37), lambda r: bounded(r, -36.0, 103.5))


wx542_r4: Adapter = partial(scale_shift_clamp, 0.9985, -0.16, -58.0, 117.1)


def bx418_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0091), -0.45), -54.3, 87.2)


bx970_r2: Adapter = Calibrator(0.987, 0.03, -28.0, 110.7)


@calibrate(MODELS, "cirrus/bx753-r4")

def bx753_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0097), 0.34), -59.2, 114.5)


def tx203_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, -0.01), lambda r: bounded(r, -44.0, 109.6))


ax312_r1: Adapter = linear(1.0018, -0.09, -53.8, 119.3)


def ax861_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9906), -0.1), -57.1, 82.5)


tx441_r4: Adapter = Calibrator(0.9866, 0.24, -39.1, 94.9)


@calibrate(MODELS, "cirrus/wx621-r2")

def wx621_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9912), -0.21), -51.8, 87.7)


def ax213_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, -0.09), lambda r: bounded(r, -54.6, 115.5))


px215_r4: Adapter = partial(scale_shift_clamp, 1.0103, 0.28, -31.4, 95.6)


def tx209_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0022), -0.5), -22.1, 82.6)


ax254_r1: Adapter = Calibrator(1.002, -0.31, -53.8, 116.5)


@calibrate(MODELS, "cirrus/tx402-r2")

def tx402_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0022), -0.35), -36.3, 91.3)


def hx174_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, -0.29), lambda r: bounded(r, -24.8, 111.3))


bx560_r1: Adapter = linear(0.9942, -0.53, -57.9, 87.4)


def px572_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9953), -0.58), -20.6, 117.0)


hx400_r3: Adapter = Calibrator(1.0142, -0.55, -59.4, 98.6)


@calibrate(MODELS, "cirrus/wx302-r2")

def wx302_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0017), -0.47), -40.7, 113.7)


def wx462_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, -0.51), lambda r: bounded(r, -55.3, 104.7))


hx515_r4: Adapter = partial(scale_shift_clamp, 0.9926, -0.58, -53.5, 108.9)


def tx350_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0019), -0.1), -28.0, 114.7)


wx800_r3: Adapter = Calibrator(1.0101, -0.03, -52.7, 100.4)


@calibrate(MODELS, "cirrus/bx601-r3")

def bx601_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.995), -0.13), -21.1, 109.7)


def ax703_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, -0.07), lambda r: bounded(r, -43.2, 88.1))


wx644_r3: Adapter = linear(1.0133, 0.16, -25.0, 103.4)


def wx975_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9939), 0.59), -49.2, 81.7)


hx65_r3: Adapter = Calibrator(0.9929, -0.16, -20.9, 119.3)


@calibrate(MODELS, "cirrus/wx334-r3")

def wx334_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9886), 0.29), -31.0, 98.5)


def px844_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, -0.28), lambda r: bounded(r, -47.8, 94.8))


wx741_r1: Adapter = partial(scale_shift_clamp, 1.0065, -0.3, -45.2, 99.7)


def wx579_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0062), -0.57), -52.0, 94.6)


hx304_r1: Adapter = Calibrator(0.989, 0.11, -36.6, 119.5)


@calibrate(MODELS, "cirrus/bx506-r4")

def bx506_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0122), 0.56), -20.4, 115.3)


def hx551_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, -0.35), lambda r: bounded(r, -50.7, 96.8))


ax152_r4: Adapter = linear(1.0069, -0.17, -48.5, 114.3)


def ax779_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0045), -0.02), -44.8, 86.6)


wx306_r1: Adapter = Calibrator(0.9966, -0.58, -34.3, 95.2)


@calibrate(MODELS, "cirrus/bx502-r3")

def bx502_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0127), -0.53), -33.5, 90.6)


def px529_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, 0.46), lambda r: bounded(r, -51.0, 105.7))


tx50_r4: Adapter = partial(scale_shift_clamp, 1.008, 0.02, -44.3, 95.5)


def tx678_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0058), -0.29), -40.2, 96.1)


tx970_r1: Adapter = Calibrator(0.9959, 0.25, -46.7, 88.9)


@calibrate(MODELS, "cirrus/tx756-r2")

def tx756_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9959), -0.04), -22.4, 104.7)


def hx977_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, -0.18), lambda r: bounded(r, -33.1, 102.0))


bx738_r3: Adapter = linear(1.0138, -0.52, -21.1, 92.9)


def hx133_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9953), -0.12), -50.4, 91.8)


bx460_r2: Adapter = Calibrator(1.005, -0.06, -56.3, 96.2)


@calibrate(MODELS, "cirrus/px671-r4")

def px671_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0001), 0.54), -49.4, 91.8)


def hx507_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, 0.17), lambda r: bounded(r, -48.6, 97.2))


hx499_r4: Adapter = partial(scale_shift_clamp, 0.9982, -0.29, -40.9, 80.8)


def ax283_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0051), -0.5), -53.4, 93.6)


ax654_r3: Adapter = Calibrator(0.9854, -0.53, -58.6, 102.8)


@calibrate(MODELS, "cirrus/wx746-r2")

def wx746_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9953), -0.27), -60.0, 87.8)


def tx460_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, 0.17), lambda r: bounded(r, -56.7, 80.7))


ax986_r1: Adapter = linear(0.9909, -0.59, -21.4, 97.4)


def ax729_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0108), -0.1), -56.8, 103.6)


hx696_r3: Adapter = Calibrator(1.0104, -0.59, -59.6, 119.5)


@calibrate(MODELS, "cirrus/hx254-r1")

def hx254_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.986), 0.04), -38.6, 116.0)


def tx807_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, 0.22), lambda r: bounded(r, -22.1, 110.1))


px625_r1: Adapter = partial(scale_shift_clamp, 0.9911, -0.42, -47.5, 101.0)


def bx921_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0104), -0.43), -51.8, 92.5)


px243_r2: Adapter = Calibrator(0.9989, 0.36, -25.0, 84.5)


@calibrate(MODELS, "cirrus/bx554-r2")

def bx554_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9911), -0.21), -58.4, 111.8)


def ax692_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, -0.58), lambda r: bounded(r, -33.2, 111.2))


wx550_r4: Adapter = linear(0.9913, 0.59, -32.7, 102.3)


def wx142_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9999), 0.48), -22.9, 105.1)


bx666_r3: Adapter = Calibrator(1.0143, -0.1, -29.7, 94.3)


@calibrate(MODELS, "cirrus/px104-r3")

def px104_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0021), 0.04), -24.5, 84.4)


def tx997_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, 0.38), lambda r: bounded(r, -33.6, 114.6))


tx771_r3: Adapter = partial(scale_shift_clamp, 0.9871, -0.0, -35.2, 81.5)


def tx504_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0084), 0.34), -32.8, 102.8)


tx71_r1: Adapter = Calibrator(0.9969, -0.42, -22.0, 112.5)


@calibrate(MODELS, "cirrus/wx358-r4")

def wx358_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9927), -0.15), -44.2, 82.9)


def bx493_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, 0.16), lambda r: bounded(r, -52.0, 112.4))


bx146_r1: Adapter = linear(1.0039, -0.54, -40.7, 104.8)


def ax603_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0015), -0.4), -43.7, 118.2)


wx380_r2: Adapter = Calibrator(1.0087, 0.05, -56.5, 116.8)


@calibrate(MODELS, "cirrus/ax51-r2")

def ax51_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0026), -0.11), -26.7, 105.2)


def hx75_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, 0.27), lambda r: bounded(r, -29.9, 115.1))


bx813_r3: Adapter = partial(scale_shift_clamp, 1.0044, -0.39, -58.0, 115.0)


def hx406_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9997), 0.42), -51.9, 93.1)


hx642_r3: Adapter = Calibrator(1.0048, 0.2, -25.1, 114.7)


@calibrate(MODELS, "cirrus/ax357-r2")

def ax357_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0054), -0.08), -26.7, 119.7)


def px893_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, 0.53), lambda r: bounded(r, -49.8, 104.1))


px563_r3: Adapter = linear(1.0071, 0.33, -29.7, 112.8)


def px985_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0108), 0.57), -23.4, 106.5)


px722_r1: Adapter = Calibrator(1.0131, 0.28, -53.5, 103.1)


@calibrate(MODELS, "cirrus/ax28-r1")

def ax28_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0096), 0.48), -34.9, 103.6)


def hx302_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, -0.16), lambda r: bounded(r, -20.7, 110.7))


px357_r1: Adapter = partial(scale_shift_clamp, 1.0049, -0.12, -20.3, 105.0)


def ax687_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9949), 0.06), -51.9, 80.3)


wx901_r4: Adapter = Calibrator(1.0004, 0.41, -57.8, 107.3)


@calibrate(MODELS, "cirrus/wx979-r1")

def wx979_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.999), 0.16), -55.7, 81.8)


def px202_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, -0.49), lambda r: bounded(r, -23.5, 97.3))


wx543_r1: Adapter = linear(0.9872, -0.54, -26.3, 98.0)


def bx119_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9935), -0.24), -36.8, 90.0)


bx739_r4: Adapter = Calibrator(0.9942, -0.18, -33.4, 83.0)


@calibrate(MODELS, "cirrus/bx554-r4")

def bx554_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0044), -0.25), -50.2, 113.5)


def wx662_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, 0.1), lambda r: bounded(r, -21.3, 87.2))


tx849_r3: Adapter = partial(scale_shift_clamp, 1.0024, -0.29, -30.1, 104.3)


def hx549_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0136), 0.21), -44.3, 110.8)


tx950_r1: Adapter = Calibrator(1.007, 0.54, -30.2, 98.8)


@calibrate(MODELS, "cirrus/tx358-r2")

def tx358_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9889), -0.39), -48.6, 97.3)


def wx506_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, -0.06), lambda r: bounded(r, -28.2, 98.2))


ax844_r4: Adapter = linear(1.0126, 0.02, -32.7, 104.8)


def tx364_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9872), -0.55), -50.2, 93.9)


wx786_r2: Adapter = Calibrator(0.9862, 0.2, -34.6, 109.2)


@calibrate(MODELS, "cirrus/hx955-r3")

def hx955_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0096), -0.12), -21.5, 83.1)


def tx96_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.985), lambda r: shifted(r, 0.51), lambda r: bounded(r, -29.4, 106.4))


hx77_r4: Adapter = partial(scale_shift_clamp, 0.9925, -0.3, -37.1, 110.4)


def ax850_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9927), -0.07), -28.4, 98.4)


hx973_r1: Adapter = Calibrator(0.9914, 0.2, -48.0, 102.1)


@calibrate(MODELS, "cirrus/ax954-r3")

def ax954_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0049), 0.46), -29.8, 94.6)


def ax233_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, -0.01), lambda r: bounded(r, -32.5, 96.9))


ax407_r3: Adapter = linear(0.9906, -0.45, -39.8, 107.7)


def wx161_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0034), 0.51), -45.7, 110.7)


px463_r3: Adapter = Calibrator(0.99, -0.55, -46.3, 86.9)


@calibrate(MODELS, "cirrus/wx933-r1")

def wx933_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0086), 0.3), -26.6, 97.5)


def ax491_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, -0.48), lambda r: bounded(r, -59.3, 114.7))


bx699_r3: Adapter = partial(scale_shift_clamp, 0.9873, -0.21, -40.0, 99.5)


def wx142_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0124), 0.36), -56.4, 84.0)


ax444_r4: Adapter = Calibrator(0.9895, -0.33, -59.8, 108.0)


@calibrate(MODELS, "cirrus/px733-r4")

def px733_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0142), -0.28), -57.1, 83.8)


def bx659_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, -0.53), lambda r: bounded(r, -45.5, 117.9))


ax928_r2: Adapter = linear(0.9949, -0.25, -46.0, 102.7)


def bx41_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9868), -0.1), -24.4, 99.7)


wx455_r4: Adapter = Calibrator(1.0145, -0.56, -54.5, 89.8)


@calibrate(MODELS, "cirrus/wx673-r3")

def wx673_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0027), -0.29), -57.5, 108.0)


def tx937_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, 0.19), lambda r: bounded(r, -29.3, 100.8))


wx968_r1: Adapter = partial(scale_shift_clamp, 1.0048, 0.12, -41.1, 116.6)


def tx400_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0094), 0.52), -56.0, 112.4)


wx961_r1: Adapter = Calibrator(1.0024, 0.09, -40.1, 113.8)


@calibrate(MODELS, "cirrus/hx937-r4")

def hx937_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9856), 0.6), -37.7, 116.2)


def hx603_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, -0.24), lambda r: bounded(r, -30.8, 99.2))


px687_r1: Adapter = linear(1.0066, 0.35, -49.7, 99.7)


def wx469_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0033), 0.45), -58.3, 84.8)


ax629_r2: Adapter = Calibrator(1.0012, -0.49, -32.9, 90.3)


@calibrate(MODELS, "cirrus/wx258-r2")

def wx258_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0068), 0.23), -31.1, 119.7)


def bx912_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, 0.3), lambda r: bounded(r, -43.8, 94.1))


bx323_r2: Adapter = partial(scale_shift_clamp, 0.9941, -0.43, -57.1, 115.5)


def bx284_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9968), 0.3), -29.7, 96.7)


bx395_r1: Adapter = Calibrator(0.9934, -0.49, -33.2, 91.2)


@calibrate(MODELS, "cirrus/ax45-r1")

def ax45_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0048), 0.28), -35.7, 101.5)


def ax16_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, 0.58), lambda r: bounded(r, -54.9, 115.9))


tx965_r4: Adapter = linear(1.0029, 0.16, -24.4, 84.2)


def px554_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9988), 0.2), -53.7, 82.5)


hx711_r2: Adapter = Calibrator(0.9952, 0.21, -33.1, 105.3)


@calibrate(MODELS, "cirrus/ax5-r1")

def ax5_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0089), -0.46), -31.8, 91.7)


def ax903_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.15), lambda r: bounded(r, -33.4, 80.6))


px12_r4: Adapter = partial(scale_shift_clamp, 1.011, -0.34, -37.3, 99.6)


def bx869_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0112), 0.27), -59.0, 81.6)


tx603_r3: Adapter = Calibrator(0.9922, 0.26, -36.4, 84.6)


@calibrate(MODELS, "cirrus/ax546-r3")

def ax546_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.997), 0.22), -29.9, 82.7)


def ax332_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.47), lambda r: bounded(r, -42.7, 115.3))


bx186_r1: Adapter = linear(1.0019, 0.56, -55.0, 103.1)


def ax44_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0054), -0.48), -36.0, 112.0)


ax154_r3: Adapter = Calibrator(0.9997, 0.17, -53.1, 99.4)


@calibrate(MODELS, "cirrus/wx11-r1")

def wx11_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.004), -0.46), -56.9, 88.0)


def tx922_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, -0.55), lambda r: bounded(r, -50.3, 99.3))


wx136_r2: Adapter = partial(scale_shift_clamp, 0.9876, -0.28, -59.8, 111.3)


def hx73_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0001), 0.1), -48.8, 85.1)


ax789_r1: Adapter = Calibrator(0.986, 0.55, -38.6, 119.1)


@calibrate(MODELS, "cirrus/ax807-r1")

def ax807_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.991), 0.04), -26.0, 111.6)


def ax169_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, -0.42), lambda r: bounded(r, -51.4, 84.3))


tx943_r1: Adapter = linear(0.9903, 0.01, -39.8, 108.7)


def px385_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0092), -0.37), -34.5, 85.3)


tx372_r4: Adapter = Calibrator(1.0104, -0.34, -45.9, 97.1)


@calibrate(MODELS, "cirrus/wx669-r4")

def wx669_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9992), -0.58), -51.6, 80.1)


def tx291_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, 0.39), lambda r: bounded(r, -23.1, 119.4))


px441_r1: Adapter = partial(scale_shift_clamp, 0.9957, 0.17, -51.6, 105.2)


def hx479_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0032), 0.29), -47.7, 114.8)


px224_r4: Adapter = Calibrator(0.9992, -0.48, -30.7, 90.9)


@calibrate(MODELS, "cirrus/px847-r3")

def px847_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9999), -0.46), -55.9, 82.7)


def wx444_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, 0.35), lambda r: bounded(r, -26.7, 100.5))


bx227_r2: Adapter = linear(1.0042, -0.36, -56.2, 112.6)


def ax130_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0109), 0.18), -57.9, 90.5)


tx813_r3: Adapter = Calibrator(1.0119, -0.15, -29.3, 82.5)


@calibrate(MODELS, "cirrus/px636-r1")

def px636_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0143), -0.25), -25.6, 110.1)


def px515_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, -0.17), lambda r: bounded(r, -40.8, 106.5))


bx851_r3: Adapter = partial(scale_shift_clamp, 1.0131, -0.07, -50.6, 100.4)


def hx509_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0014), 0.37), -48.5, 115.2)


wx279_r4: Adapter = Calibrator(1.0008, 0.57, -23.9, 117.7)


@calibrate(MODELS, "cirrus/px839-r4")

def px839_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0016), 0.18), -55.7, 104.1)


def tx239_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.22), lambda r: bounded(r, -49.1, 82.7))


tx722_r3: Adapter = linear(1.0143, -0.57, -40.2, 93.9)


def bx952_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0129), 0.46), -51.4, 98.3)


px715_r2: Adapter = Calibrator(1.0, -0.16, -37.5, 103.0)


@calibrate(MODELS, "cirrus/px731-r4")

def px731_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0057), -0.55), -20.9, 83.1)


def tx530_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.27), lambda r: bounded(r, -32.4, 119.7))


px819_r1: Adapter = partial(scale_shift_clamp, 1.0117, -0.47, -36.7, 97.3)


def wx936_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9854), -0.44), -44.5, 110.5)


px127_r4: Adapter = Calibrator(0.99, -0.59, -52.8, 112.6)


@calibrate(MODELS, "cirrus/bx434-r4")

def bx434_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9908), -0.04), -48.3, 84.3)


def ax971_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, -0.37), lambda r: bounded(r, -41.2, 96.0))


tx295_r4: Adapter = linear(1.0069, -0.16, -36.1, 86.3)


def px774_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.011), 0.21), -22.4, 107.1)


bx940_r4: Adapter = Calibrator(0.9851, -0.04, -21.0, 92.8)


@calibrate(MODELS, "cirrus/ax944-r1")

def ax944_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9945), 0.12), -40.3, 95.4)


def px273_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, -0.34), lambda r: bounded(r, -42.0, 91.7))


ax726_r2: Adapter = partial(scale_shift_clamp, 0.9855, -0.01, -24.8, 111.5)


def px860_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9938), 0.07), -52.7, 103.9)


ax440_r4: Adapter = Calibrator(1.0039, -0.26, -30.6, 80.9)


@calibrate(MODELS, "cirrus/bx113-r2")

def bx113_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9907), 0.15), -47.9, 86.2)


def wx303_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, -0.58), lambda r: bounded(r, -56.8, 90.6))


wx381_r2: Adapter = linear(0.9907, -0.47, -27.5, 104.7)


def wx47_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9911), -0.1), -20.9, 81.9)


px190_r3: Adapter = Calibrator(0.9992, 0.03, -51.4, 111.8)


@calibrate(MODELS, "cirrus/wx491-r3")

def wx491_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9899), -0.08), -26.6, 89.0)


def px32_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, 0.58), lambda r: bounded(r, -50.4, 109.8))


wx837_r2: Adapter = partial(scale_shift_clamp, 0.9909, -0.16, -41.5, 97.9)


def bx714_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9937), 0.19), -32.5, 118.5)


bx181_r2: Adapter = Calibrator(1.0122, -0.37, -35.5, 103.3)


@calibrate(MODELS, "cirrus/bx329-r3")

def bx329_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.001), 0.16), -54.8, 100.9)


def hx766_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, 0.08), lambda r: bounded(r, -24.5, 111.5))


bx935_r3: Adapter = linear(0.9859, -0.28, -28.9, 111.3)


def wx692_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9957), 0.57), -47.2, 85.7)


bx283_r4: Adapter = Calibrator(0.9851, 0.41, -43.7, 98.5)


@calibrate(MODELS, "cirrus/px604-r3")

def px604_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0118), 0.34), -49.9, 92.5)


def wx831_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, 0.06), lambda r: bounded(r, -21.3, 109.7))


tx161_r1: Adapter = partial(scale_shift_clamp, 1.0143, -0.2, -42.6, 110.8)


def ax728_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9994), -0.43), -27.2, 110.2)


wx573_r4: Adapter = Calibrator(1.0033, -0.23, -52.3, 90.1)


@calibrate(MODELS, "cirrus/wx445-r3")

def wx445_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9916), -0.53), -35.6, 103.3)


def ax15_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, 0.32), lambda r: bounded(r, -41.3, 90.1))


tx4_r2: Adapter = linear(0.9862, -0.51, -44.6, 108.6)


def bx564_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0118), -0.26), -34.2, 82.0)


hx924_r4: Adapter = Calibrator(1.0104, -0.32, -20.9, 95.3)


@calibrate(MODELS, "cirrus/ax980-r2")

def ax980_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0054), 0.56), -39.3, 115.3)


def ax829_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, 0.32), lambda r: bounded(r, -56.8, 111.9))


hx997_r2: Adapter = partial(scale_shift_clamp, 0.9945, 0.11, -49.6, 89.8)


def hx676_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0127), 0.11), -34.6, 104.5)


tx206_r1: Adapter = Calibrator(1.0086, 0.22, -44.6, 108.9)


@calibrate(MODELS, "cirrus/ax370-r4")

def ax370_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0062), -0.57), -51.1, 88.8)


def ax112_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9893), lambda r: shifted(r, 0.13), lambda r: bounded(r, -53.9, 109.0))


hx359_r1: Adapter = linear(0.9879, -0.49, -40.2, 82.7)


def bx529_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9973), 0.41), -30.7, 83.6)


tx164_r4: Adapter = Calibrator(0.9918, -0.45, -54.4, 111.5)


@calibrate(MODELS, "cirrus/ax651-r1")

def ax651_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9945), 0.53), -28.1, 86.2)


def bx231_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, -0.37), lambda r: bounded(r, -24.1, 103.6))


wx864_r3: Adapter = partial(scale_shift_clamp, 1.0124, -0.0, -25.7, 101.0)


def ax47_r1(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9986), -0.11), -50.2, 97.8)


wx461_r4: Adapter = Calibrator(1.0099, -0.25, -45.4, 108.3)


@calibrate(MODELS, "cirrus/wx92-r3")

def wx92_r3(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9957), -0.11), -29.0, 113.3)


def wx865_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.59), lambda r: bounded(r, -24.1, 115.7))


ax677_r2: Adapter = linear(0.9974, 0.44, -20.6, 96.1)


def tx226_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0064), 0.1), -49.9, 110.9)


tx371_r2: Adapter = Calibrator(1.0076, -0.37, -35.1, 89.9)


@calibrate(MODELS, "cirrus/px799-r4")

def px799_r4(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.9872), -0.42), -21.4, 84.8)


def bx5_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, -0.36), lambda r: bounded(r, -21.2, 117.6))


tx255_r4: Adapter = partial(scale_shift_clamp, 1.0004, 0.58, -49.1, 103.2)


def bx978_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 0.985), -0.56), -24.3, 84.6)


px745_r1: Adapter = Calibrator(1.0103, -0.13, -20.5, 107.3)


@calibrate(MODELS, "cirrus/wx130-r2")

def wx130_r2(reading: Reading) -> Reading:
    return bounded(shifted(scaled(reading, 1.0052), -0.19), -43.4, 88.2)


MODELS.update({
    "cirrus/hx711-r1": hx711_r1,
    "cirrus/tx734-r2": tx734_r2,
    "cirrus/hx877-r3": hx877_r3,
    "cirrus/bx230-r1": bx230_r1,
    "cirrus/wx475-r4": wx475_r4,
    "cirrus/px105-r2": px105_r2,
    "cirrus/ax352-r3": ax352_r3,
    "cirrus/bx122-r4": bx122_r4,
    "cirrus/tx191-r1": tx191_r1,
    "cirrus/px307-r4": px307_r4,
    "cirrus/tx486-r2": tx486_r2,
    "cirrus/ax627-r4": ax627_r4,
    "cirrus/bx82-r3": bx82_r3,
    "cirrus/bx769-r1": bx769_r1,
    "cirrus/bx368-r1": bx368_r1,
    "cirrus/bx14-r3": bx14_r3,
    "cirrus/wx226-r3": wx226_r3,
    "cirrus/tx189-r2": tx189_r2,
    "cirrus/ax163-r3": ax163_r3,
    "cirrus/ax232-r4": ax232_r4,
    "cirrus/tx886-r3": tx886_r3,
    "cirrus/ax542-r3": ax542_r3,
    "cirrus/px975-r2": px975_r2,
    "cirrus/bx227-r1": bx227_r1,
    "cirrus/px338-r2": px338_r2,
    "cirrus/px577-r2": px577_r2,
    "cirrus/bx500-r3": bx500_r3,
    "cirrus/ax486-r1": ax486_r1,
    "cirrus/px291-r3": px291_r3,
    "cirrus/tx562-r3": tx562_r3,
    "cirrus/hx751-r4": hx751_r4,
    "cirrus/px359-r3": px359_r3,
    "cirrus/wx122-r1": wx122_r1,
    "cirrus/wx48-r4": wx48_r4,
    "cirrus/hx421-r1": hx421_r1,
    "cirrus/ax572-r2": ax572_r2,
    "cirrus/wx523-r1": wx523_r1,
    "cirrus/wx943-r2": wx943_r2,
    "cirrus/wx350-r3": wx350_r3,
    "cirrus/ax954-r2": ax954_r2,
    "cirrus/tx419-r3": tx419_r3,
    "cirrus/px422-r2": px422_r2,
    "cirrus/tx818-r4": tx818_r4,
    "cirrus/wx551-r1": wx551_r1,
    "cirrus/wx52-r4": wx52_r4,
    "cirrus/tx121-r3": tx121_r3,
    "cirrus/wx629-r2": wx629_r2,
    "cirrus/bx892-r3": bx892_r3,
    "cirrus/hx844-r3": hx844_r3,
    "cirrus/hx369-r2": hx369_r2,
    "cirrus/px232-r3": px232_r3,
    "cirrus/ax805-r1": ax805_r1,
    "cirrus/ax66-r4": ax66_r4,
    "cirrus/wx569-r1": wx569_r1,
    "cirrus/wx39-r3": wx39_r3,
    "cirrus/bx354-r4": bx354_r4,
    "cirrus/wx332-r3": wx332_r3,
    "cirrus/bx807-r3": bx807_r3,
    "cirrus/hx623-r2": hx623_r2,
    "cirrus/ax134-r1": ax134_r1,
    "cirrus/px830-r2": px830_r2,
    "cirrus/ax496-r2": ax496_r2,
    "cirrus/ax365-r2": ax365_r2,
    "cirrus/tx754-r3": tx754_r3,
    "cirrus/bx338-r2": bx338_r2,
    "cirrus/tx607-r1": tx607_r1,
    "cirrus/hx348-r1": hx348_r1,
    "cirrus/hx251-r4": hx251_r4,
    "cirrus/px90-r1": px90_r1,
    "cirrus/tx152-r2": tx152_r2,
    "cirrus/ax417-r1": ax417_r1,
    "cirrus/ax62-r1": ax62_r1,
    "cirrus/hx511-r4": hx511_r4,
    "cirrus/bx555-r3": bx555_r3,
    "cirrus/px234-r1": px234_r1,
    "cirrus/ax644-r1": ax644_r1,
    "cirrus/px426-r3": px426_r3,
    "cirrus/px318-r4": px318_r4,
    "cirrus/tx593-r1": tx593_r1,
    "cirrus/ax696-r2": ax696_r2,
    "cirrus/ax795-r3": ax795_r3,
    "cirrus/wx751-r3": wx751_r3,
    "cirrus/bx339-r2": bx339_r2,
    "cirrus/tx835-r4": tx835_r4,
    "cirrus/ax804-r2": ax804_r2,
    "cirrus/wx312-r2": wx312_r2,
    "cirrus/tx651-r2": tx651_r2,
    "cirrus/bx702-r4": bx702_r4,
    "cirrus/tx945-r1": tx945_r1,
    "cirrus/ax32-r4": ax32_r4,
    "cirrus/bx27-r4": bx27_r4,
    "cirrus/hx366-r2": hx366_r2,
    "cirrus/px94-r4": px94_r4,
    "cirrus/bx639-r2": bx639_r2,
    "cirrus/px952-r4": px952_r4,
    "cirrus/tx424-r1": tx424_r1,
    "cirrus/tx363-r2": tx363_r2,
    "cirrus/bx761-r1": bx761_r1,
    "cirrus/hx656-r1": hx656_r1,
    "cirrus/bx137-r1": bx137_r1,
    "cirrus/ax358-r1": ax358_r1,
    "cirrus/hx500-r2": hx500_r2,
    "cirrus/tx307-r1": tx307_r1,
    "cirrus/bx686-r1": bx686_r1,
    "cirrus/tx128-r1": tx128_r1,
    "cirrus/hx919-r2": hx919_r2,
    "cirrus/tx987-r1": tx987_r1,
    "cirrus/bx400-r2": bx400_r2,
    "cirrus/px927-r4": px927_r4,
    "cirrus/tx334-r1": tx334_r1,
    "cirrus/tx638-r4": tx638_r4,
    "cirrus/tx538-r1": tx538_r1,
    "cirrus/ax797-r1": ax797_r1,
    "cirrus/bx642-r3": bx642_r3,
    "cirrus/wx208-r1": wx208_r1,
    "cirrus/hx649-r2": hx649_r2,
    "cirrus/hx395-r4": hx395_r4,
    "cirrus/tx791-r4": tx791_r4,
    "cirrus/ax884-r3": ax884_r3,
    "cirrus/hx725-r2": hx725_r2,
    "cirrus/tx920-r1": tx920_r1,
    "cirrus/wx124-r2": wx124_r2,
    "cirrus/tx675-r1": tx675_r1,
    "cirrus/px332-r1": px332_r1,
    "cirrus/wx75-r1": wx75_r1,
    "cirrus/hx306-r2": hx306_r2,
    "cirrus/bx72-r4": bx72_r4,
    "cirrus/bx93-r1": bx93_r1,
    "cirrus/wx228-r3": wx228_r3,
    "cirrus/px313-r2": px313_r2,
    "cirrus/ax217-r2": ax217_r2,
    "cirrus/ax185-r1": ax185_r1,
    "cirrus/wx422-r3": wx422_r3,
    "cirrus/wx41-r3": wx41_r3,
    "cirrus/px188-r4": px188_r4,
    "cirrus/bx672-r2": bx672_r2,
    "cirrus/px560-r4": px560_r4,
    "cirrus/ax164-r2": ax164_r2,
    "cirrus/tx215-r3": tx215_r3,
    "cirrus/bx854-r2": bx854_r2,
    "cirrus/px451-r2": px451_r2,
    "cirrus/tx527-r1": tx527_r1,
    "cirrus/bx940-r3": bx940_r3,
    "cirrus/bx954-r1": bx954_r1,
    "cirrus/tx189-r4": tx189_r4,
    "cirrus/bx743-r2": bx743_r2,
    "cirrus/tx681-r3": tx681_r3,
    "cirrus/wx574-r2": wx574_r2,
    "cirrus/tx786-r4": tx786_r4,
    "cirrus/tx757-r3": tx757_r3,
    "cirrus/bx39-r4": bx39_r4,
    "cirrus/bx561-r2": bx561_r2,
    "cirrus/wx194-r3": wx194_r3,
    "cirrus/px842-r2": px842_r2,
    "cirrus/wx992-r4": wx992_r4,
    "cirrus/ax884-r2": ax884_r2,
    "cirrus/ax446-r1": ax446_r1,
    "cirrus/wx553-r3": wx553_r3,
    "cirrus/wx538-r3": wx538_r3,
    "cirrus/hx404-r4": hx404_r4,
    "cirrus/hx549-r3": hx549_r3,
    "cirrus/px707-r2": px707_r2,
    "cirrus/tx602-r2": tx602_r2,
    "cirrus/ax71-r4": ax71_r4,
    "cirrus/wx958-r2": wx958_r2,
    "cirrus/tx138-r3": tx138_r3,
    "cirrus/bx368-r4": bx368_r4,
    "cirrus/wx494-r2": wx494_r2,
    "cirrus/px443-r3": px443_r3,
    "cirrus/bx10-r3": bx10_r3,
    "cirrus/ax828-r3": ax828_r3,
    "cirrus/hx720-r1": hx720_r1,
    "cirrus/tx41-r2": tx41_r2,
    "cirrus/ax853-r2": ax853_r2,
    "cirrus/hx468-r4": hx468_r4,
    "cirrus/hx929-r1": hx929_r1,
    "cirrus/tx508-r4": tx508_r4,
    "cirrus/tx586-r3": tx586_r3,
    "cirrus/ax807-r4": ax807_r4,
    "cirrus/bx462-r4": bx462_r4,
    "cirrus/bx247-r4": bx247_r4,
    "cirrus/bx439-r3": bx439_r3,
    "cirrus/tx249-r4": tx249_r4,
    "cirrus/tx753-r1": tx753_r1,
    "cirrus/ax137-r1": ax137_r1,
    "cirrus/px639-r3": px639_r3,
    "cirrus/hx445-r2": hx445_r2,
    "cirrus/bx100-r3": bx100_r3,
    "cirrus/bx581-r3": bx581_r3,
    "cirrus/bx652-r2": bx652_r2,
    "cirrus/bx357-r4": bx357_r4,
    "cirrus/hx357-r3": hx357_r3,
    "cirrus/bx538-r2": bx538_r2,
    "cirrus/px789-r2": px789_r2,
    "cirrus/bx24-r2": bx24_r2,
    "cirrus/tx846-r2": tx846_r2,
    "cirrus/hx505-r4": hx505_r4,
    "cirrus/tx855-r1": tx855_r1,
    "cirrus/hx466-r3": hx466_r3,
    "cirrus/wx382-r2": wx382_r2,
    "cirrus/ax768-r1": ax768_r1,
    "cirrus/ax482-r2": ax482_r2,
    "cirrus/hx648-r1": hx648_r1,
    "cirrus/ax662-r4": ax662_r4,
    "cirrus/wx894-r3": wx894_r3,
    "cirrus/px276-r1": px276_r1,
    "cirrus/ax195-r4": ax195_r4,
    "cirrus/wx36-r1": wx36_r1,
    "cirrus/ax454-r2": ax454_r2,
    "cirrus/px432-r1": px432_r1,
    "cirrus/hx42-r4": hx42_r4,
    "cirrus/ax880-r4": ax880_r4,
    "cirrus/tx264-r1": tx264_r1,
    "cirrus/bx8-r2": bx8_r2,
    "cirrus/wx362-r3": wx362_r3,
    "cirrus/ax29-r1": ax29_r1,
    "cirrus/px523-r4": px523_r4,
    "cirrus/px787-r4": px787_r4,
    "cirrus/bx346-r3": bx346_r3,
    "cirrus/bx951-r4": bx951_r4,
    "cirrus/px972-r1": px972_r1,
    "cirrus/tx995-r3": tx995_r3,
    "cirrus/wx325-r1": wx325_r1,
    "cirrus/px608-r1": px608_r1,
    "cirrus/px532-r1": px532_r1,
    "cirrus/tx379-r4": tx379_r4,
    "cirrus/hx286-r2": hx286_r2,
    "cirrus/ax297-r2": ax297_r2,
    "cirrus/bx438-r2": bx438_r2,
    "cirrus/bx705-r3": bx705_r3,
    "cirrus/wx688-r3": wx688_r3,
    "cirrus/px112-r4": px112_r4,
    "cirrus/ax573-r4": ax573_r4,
    "cirrus/wx49-r4": wx49_r4,
    "cirrus/hx88-r2": hx88_r2,
    "cirrus/tx576-r1": tx576_r1,
    "cirrus/px388-r2": px388_r2,
    "cirrus/bx840-r2": bx840_r2,
    "cirrus/px109-r4": px109_r4,
    "cirrus/tx664-r3": tx664_r3,
    "cirrus/px342-r1": px342_r1,
    "cirrus/tx217-r1": tx217_r1,
    "cirrus/hx652-r1": hx652_r1,
    "cirrus/ax911-r4": ax911_r4,
    "cirrus/bx625-r4": bx625_r4,
    "cirrus/hx267-r2": hx267_r2,
    "cirrus/wx149-r1": wx149_r1,
    "cirrus/px295-r4": px295_r4,
    "cirrus/bx545-r4": bx545_r4,
    "cirrus/ax187-r1": ax187_r1,
    "cirrus/tx884-r1": tx884_r1,
    "cirrus/tx492-r4": tx492_r4,
    "cirrus/tx359-r3": tx359_r3,
    "cirrus/hx201-r1": hx201_r1,
    "cirrus/ax609-r2": ax609_r2,
    "cirrus/ax147-r4": ax147_r4,
    "cirrus/wx218-r4": wx218_r4,
    "cirrus/px991-r3": px991_r3,
    "cirrus/bx29-r2": bx29_r2,
    "cirrus/px511-r3": px511_r3,
    "cirrus/hx607-r1": hx607_r1,
    "cirrus/bx642-r1": bx642_r1,
    "cirrus/wx107-r4": wx107_r4,
    "cirrus/px961-r2": px961_r2,
    "cirrus/px784-r4": px784_r4,
    "cirrus/px123-r4": px123_r4,
    "cirrus/bx42-r1": bx42_r1,
    "cirrus/tx865-r3": tx865_r3,
    "cirrus/hx42-r3": hx42_r3,
    "cirrus/bx184-r4": bx184_r4,
    "cirrus/wx393-r1": wx393_r1,
    "cirrus/px822-r4": px822_r4,
    "cirrus/px19-r3": px19_r3,
    "cirrus/px402-r3": px402_r3,
    "cirrus/px268-r2": px268_r2,
    "cirrus/wx661-r1": wx661_r1,
    "cirrus/ax705-r4": ax705_r4,
    "cirrus/ax42-r2": ax42_r2,
    "cirrus/tx575-r4": tx575_r4,
    "cirrus/tx504-r3": tx504_r3,
    "cirrus/tx227-r2": tx227_r2,
    "cirrus/hx544-r1": hx544_r1,
    "cirrus/wx170-r1": wx170_r1,
    "cirrus/hx595-r1": hx595_r1,
    "cirrus/tx580-r3": tx580_r3,
    "cirrus/hx818-r4": hx818_r4,
    "cirrus/px142-r1": px142_r1,
    "cirrus/wx119-r1": wx119_r1,
    "cirrus/px952-r2": px952_r2,
    "cirrus/wx183-r1": wx183_r1,
    "cirrus/wx394-r3": wx394_r3,
    "cirrus/wx524-r1": wx524_r1,
    "cirrus/hx282-r4": hx282_r4,
    "cirrus/tx477-r2": tx477_r2,
    "cirrus/ax395-r3": ax395_r3,
    "cirrus/ax59-r1": ax59_r1,
    "cirrus/px198-r2": px198_r2,
    "cirrus/ax347-r1": ax347_r1,
    "cirrus/ax516-r1": ax516_r1,
    "cirrus/hx804-r4": hx804_r4,
    "cirrus/bx105-r4": bx105_r4,
    "cirrus/px642-r1": px642_r1,
    "cirrus/wx616-r3": wx616_r3,
    "cirrus/ax925-r4": ax925_r4,
    "cirrus/px133-r3": px133_r3,
    "cirrus/hx687-r1": hx687_r1,
    "cirrus/bx199-r2": bx199_r2,
    "cirrus/tx985-r4": tx985_r4,
    "cirrus/ax838-r4": ax838_r4,
    "cirrus/wx542-r4": wx542_r4,
    "cirrus/bx418-r2": bx418_r2,
    "cirrus/bx970-r2": bx970_r2,
    "cirrus/tx203-r1": tx203_r1,
    "cirrus/ax312-r1": ax312_r1,
    "cirrus/ax861-r3": ax861_r3,
    "cirrus/tx441-r4": tx441_r4,
    "cirrus/ax213-r4": ax213_r4,
    "cirrus/px215-r4": px215_r4,
    "cirrus/tx209-r2": tx209_r2,
    "cirrus/ax254-r1": ax254_r1,
    "cirrus/hx174-r4": hx174_r4,
    "cirrus/bx560-r1": bx560_r1,
    "cirrus/px572-r4": px572_r4,
    "cirrus/hx400-r3": hx400_r3,
    "cirrus/wx462-r1": wx462_r1,
    "cirrus/hx515-r4": hx515_r4,
    "cirrus/tx350-r4": tx350_r4,
    "cirrus/wx800-r3": wx800_r3,
    "cirrus/ax703-r1": ax703_r1,
    "cirrus/wx644-r3": wx644_r3,
    "cirrus/wx975-r3": wx975_r3,
    "cirrus/hx65-r3": hx65_r3,
    "cirrus/px844-r4": px844_r4,
    "cirrus/wx741-r1": wx741_r1,
    "cirrus/wx579-r1": wx579_r1,
    "cirrus/hx304-r1": hx304_r1,
    "cirrus/hx551-r3": hx551_r3,
    "cirrus/ax152-r4": ax152_r4,
    "cirrus/ax779-r2": ax779_r2,
    "cirrus/wx306-r1": wx306_r1,
    "cirrus/px529-r2": px529_r2,
    "cirrus/tx50-r4": tx50_r4,
    "cirrus/tx678-r4": tx678_r4,
    "cirrus/tx970-r1": tx970_r1,
    "cirrus/hx977-r4": hx977_r4,
    "cirrus/bx738-r3": bx738_r3,
    "cirrus/hx133-r4": hx133_r4,
    "cirrus/bx460-r2": bx460_r2,
    "cirrus/hx507-r1": hx507_r1,
    "cirrus/hx499-r4": hx499_r4,
    "cirrus/ax283-r3": ax283_r3,
    "cirrus/ax654-r3": ax654_r3,
    "cirrus/tx460-r3": tx460_r3,
    "cirrus/ax986-r1": ax986_r1,
    "cirrus/ax729-r1": ax729_r1,
    "cirrus/hx696-r3": hx696_r3,
    "cirrus/tx807-r3": tx807_r3,
    "cirrus/px625-r1": px625_r1,
    "cirrus/bx921-r1": bx921_r1,
    "cirrus/px243-r2": px243_r2,
    "cirrus/ax692-r2": ax692_r2,
    "cirrus/wx550-r4": wx550_r4,
    "cirrus/wx142-r4": wx142_r4,
    "cirrus/bx666-r3": bx666_r3,
    "cirrus/tx997-r1": tx997_r1,
    "cirrus/tx771-r3": tx771_r3,
    "cirrus/tx504-r4": tx504_r4,
    "cirrus/tx71-r1": tx71_r1,
    "cirrus/bx493-r1": bx493_r1,
    "cirrus/bx146-r1": bx146_r1,
    "cirrus/ax603-r1": ax603_r1,
    "cirrus/wx380-r2": wx380_r2,
    "cirrus/hx75-r3": hx75_r3,
    "cirrus/bx813-r3": bx813_r3,
    "cirrus/hx406-r2": hx406_r2,
    "cirrus/hx642-r3": hx642_r3,
    "cirrus/px893-r1": px893_r1,
    "cirrus/px563-r3": px563_r3,
    "cirrus/px985-r2": px985_r2,
    "cirrus/px722-r1": px722_r1,
    "cirrus/hx302-r3": hx302_r3,
    "cirrus/px357-r1": px357_r1,
    "cirrus/ax687-r3": ax687_r3,
    "cirrus/wx901-r4": wx901_r4,
    "cirrus/px202-r4": px202_r4,
    "cirrus/wx543-r1": wx543_r1,
    "cirrus/bx119-r1": bx119_r1,
    "cirrus/bx739-r4": bx739_r4,
    "cirrus/wx662-r2": wx662_r2,
    "cirrus/tx849-r3": tx849_r3,
    "cirrus/hx549-r1": hx549_r1,
    "cirrus/tx950-r1": tx950_r1,
    "cirrus/wx506-r2": wx506_r2,
    "cirrus/ax844-r4": ax844_r4,
    "cirrus/tx364-r2": tx364_r2,
    "cirrus/wx786-r2": wx786_r2,
    "cirrus/tx96-r4": tx96_r4,
    "cirrus/hx77-r4": hx77_r4,
    "cirrus/ax850-r1": ax850_r1,
    "cirrus/hx973-r1": hx973_r1,
    "cirrus/ax233-r4": ax233_r4,
    "cirrus/ax407-r3": ax407_r3,
    "cirrus/wx161-r2": wx161_r2,
    "cirrus/px463-r3": px463_r3,
    "cirrus/ax491-r2": ax491_r2,
    "cirrus/bx699-r3": bx699_r3,
    "cirrus/wx142-r3": wx142_r3,
    "cirrus/ax444-r4": ax444_r4,
    "cirrus/bx659-r3": bx659_r3,
    "cirrus/ax928-r2": ax928_r2,
    "cirrus/bx41-r4": bx41_r4,
    "cirrus/wx455-r4": wx455_r4,
    "cirrus/tx937-r4": tx937_r4,
    "cirrus/wx968-r1": wx968_r1,
    "cirrus/tx400-r3": tx400_r3,
    "cirrus/wx961-r1": wx961_r1,
    "cirrus/hx603-r1": hx603_r1,
    "cirrus/px687-r1": px687_r1,
    "cirrus/wx469-r4": wx469_r4,
    "cirrus/ax629-r2": ax629_r2,
    "cirrus/bx912-r3": bx912_r3,
    "cirrus/bx323-r2": bx323_r2,
    "cirrus/bx284-r1": bx284_r1,
    "cirrus/bx395-r1": bx395_r1,
    "cirrus/ax16-r2": ax16_r2,
    "cirrus/tx965-r4": tx965_r4,
    "cirrus/px554-r4": px554_r4,
    "cirrus/hx711-r2": hx711_r2,
    "cirrus/ax903-r2": ax903_r2,
    "cirrus/px12-r4": px12_r4,
    "cirrus/bx869-r3": bx869_r3,
    "cirrus/tx603-r3": tx603_r3,
    "cirrus/ax332-r1": ax332_r1,
    "cirrus/bx186-r1": bx186_r1,
    "cirrus/ax44-r2": ax44_r2,
    "cirrus/ax154-r3": ax154_r3,
    "cirrus/tx922-r2": tx922_r2,
    "cirrus/wx136-r2": wx136_r2,
    "cirrus/hx73-r3": hx73_r3,
    "cirrus/ax789-r1": ax789_r1,
    "cirrus/ax169-r2": ax169_r2,
    "cirrus/tx943-r1": tx943_r1,
    "cirrus/px385-r2": px385_r2,
    "cirrus/tx372-r4": tx372_r4,
    "cirrus/tx291-r4": tx291_r4,
    "cirrus/px441-r1": px441_r1,
    "cirrus/hx479-r2": hx479_r2,
    "cirrus/px224-r4": px224_r4,
    "cirrus/wx444-r3": wx444_r3,
    "cirrus/bx227-r2": bx227_r2,
    "cirrus/ax130-r3": ax130_r3,
    "cirrus/tx813-r3": tx813_r3,
    "cirrus/px515-r4": px515_r4,
    "cirrus/bx851-r3": bx851_r3,
    "cirrus/hx509-r2": hx509_r2,
    "cirrus/wx279-r4": wx279_r4,
    "cirrus/tx239-r3": tx239_r3,
    "cirrus/tx722-r3": tx722_r3,
    "cirrus/bx952-r4": bx952_r4,
    "cirrus/px715-r2": px715_r2,
    "cirrus/tx530-r3": tx530_r3,
    "cirrus/px819-r1": px819_r1,
    "cirrus/wx936-r3": wx936_r3,
    "cirrus/px127-r4": px127_r4,
    "cirrus/ax971-r1": ax971_r1,
    "cirrus/tx295-r4": tx295_r4,
    "cirrus/px774-r2": px774_r2,
    "cirrus/bx940-r4": bx940_r4,
    "cirrus/px273-r4": px273_r4,
    "cirrus/ax726-r2": ax726_r2,
    "cirrus/px860-r4": px860_r4,
    "cirrus/ax440-r4": ax440_r4,
    "cirrus/wx303-r3": wx303_r3,
    "cirrus/wx381-r2": wx381_r2,
    "cirrus/wx47-r4": wx47_r4,
    "cirrus/px190-r3": px190_r3,
    "cirrus/px32-r3": px32_r3,
    "cirrus/wx837-r2": wx837_r2,
    "cirrus/bx714-r4": bx714_r4,
    "cirrus/bx181-r2": bx181_r2,
    "cirrus/hx766-r2": hx766_r2,
    "cirrus/bx935-r3": bx935_r3,
    "cirrus/wx692-r3": wx692_r3,
    "cirrus/bx283-r4": bx283_r4,
    "cirrus/wx831-r2": wx831_r2,
    "cirrus/tx161-r1": tx161_r1,
    "cirrus/ax728-r4": ax728_r4,
    "cirrus/wx573-r4": wx573_r4,
    "cirrus/ax15-r3": ax15_r3,
    "cirrus/tx4-r2": tx4_r2,
    "cirrus/bx564-r2": bx564_r2,
    "cirrus/hx924-r4": hx924_r4,
    "cirrus/ax829-r2": ax829_r2,
    "cirrus/hx997-r2": hx997_r2,
    "cirrus/hx676-r4": hx676_r4,
    "cirrus/tx206-r1": tx206_r1,
    "cirrus/ax112-r4": ax112_r4,
    "cirrus/hx359-r1": hx359_r1,
    "cirrus/bx529-r3": bx529_r3,
    "cirrus/tx164-r4": tx164_r4,
    "cirrus/bx231-r4": bx231_r4,
    "cirrus/wx864-r3": wx864_r3,
    "cirrus/ax47-r1": ax47_r1,
    "cirrus/wx461-r4": wx461_r4,
    "cirrus/wx865-r4": wx865_r4,
    "cirrus/ax677-r2": ax677_r2,
    "cirrus/tx226-r2": tx226_r2,
    "cirrus/tx371-r2": tx371_r2,
    "cirrus/bx5-r4": bx5_r4,
    "cirrus/tx255-r4": tx255_r4,
    "cirrus/bx978-r2": bx978_r2,
    "cirrus/px745-r1": px745_r1,
})
