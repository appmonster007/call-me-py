"""Calibration adapters for Cirrus sensors.

Each adapter applies the vendor's gain and offset, then clamps the value to the range the
sensor is specified for. Models are looked up by ``"cirrus/<model>"``.
"""
from __future__ import annotations

from ...core import pipe
from ...models import Reading
from ..helpers import Adapter, bounded, scaled, shifted


def hx711_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, 0.15), lambda r: bounded(r, -40.6, 91.5))


def tx734_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, 0.1), lambda r: bounded(r, -43.8, 86.2))


def hx877_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, -0.08), lambda r: bounded(r, -59.9, 105.4))


def bx230_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, -0.58), lambda r: bounded(r, -51.6, 100.1))


def tx681_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, 0.09), lambda r: bounded(r, -40.9, 118.3))


def wx475_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, -0.12), lambda r: bounded(r, -31.2, 96.7))


def px105_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, -0.55), lambda r: bounded(r, -44.9, 104.0))


def ax352_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, -0.35), lambda r: bounded(r, -20.4, 96.8))


def bx122_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, 0.19), lambda r: bounded(r, -33.9, 90.7))


def tx31_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9931), lambda r: shifted(r, 0.53), lambda r: bounded(r, -39.3, 96.1))


def tx191_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, -0.22), lambda r: bounded(r, -53.2, 84.8))


def px307_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, 0.19), lambda r: bounded(r, -27.6, 119.1))


def tx486_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, 0.29), lambda r: bounded(r, -32.3, 108.5))


def ax627_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, -0.13), lambda r: bounded(r, -47.5, 81.1))


def ax399_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, -0.16), lambda r: bounded(r, -22.0, 104.8))


def bx82_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, -0.48), lambda r: bounded(r, -34.0, 90.1))


def bx769_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, 0.27), lambda r: bounded(r, -54.9, 117.0))


def bx368_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, -0.47), lambda r: bounded(r, -39.0, 89.7))


def bx14_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, 0.25), lambda r: bounded(r, -35.0, 99.4))


def wx947_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, -0.41), lambda r: bounded(r, -51.3, 95.9))


def wx226_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, -0.24), lambda r: bounded(r, -33.3, 94.6))


def tx189_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.57), lambda r: bounded(r, -52.3, 114.5))


def ax163_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, -0.24), lambda r: bounded(r, -45.1, 90.0))


def ax232_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, 0.5), lambda r: bounded(r, -53.0, 98.3))


def tx427_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.43), lambda r: bounded(r, -45.2, 101.0))


def tx886_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, -0.47), lambda r: bounded(r, -32.8, 90.1))


def ax542_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, 0.14), lambda r: bounded(r, -26.1, 102.7))


def px975_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, 0.52), lambda r: bounded(r, -31.2, 93.9))


def bx227_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, 0.49), lambda r: bounded(r, -32.4, 95.1))


def hx805_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, -0.37), lambda r: bounded(r, -32.7, 91.2))


def px338_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, -0.35), lambda r: bounded(r, -33.1, 89.0))


def px577_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, -0.45), lambda r: bounded(r, -59.5, 113.0))


def bx500_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.29), lambda r: bounded(r, -25.9, 86.6))


def ax486_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, 0.36), lambda r: bounded(r, -55.8, 81.3))


def hx633_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9931), lambda r: shifted(r, -0.17), lambda r: bounded(r, -57.3, 112.5))


def px291_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, 0.02), lambda r: bounded(r, -36.1, 101.0))


def tx562_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, -0.14), lambda r: bounded(r, -40.1, 95.9))


def hx751_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, 0.13), lambda r: bounded(r, -41.3, 93.1))


def px359_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, 0.28), lambda r: bounded(r, -55.9, 87.2))


def ax262_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9879), lambda r: shifted(r, -0.06), lambda r: bounded(r, -45.4, 114.2))


def wx122_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, -0.54), lambda r: bounded(r, -23.2, 93.4))


def wx48_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, 0.24), lambda r: bounded(r, -41.2, 89.4))


def hx421_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, 0.15), lambda r: bounded(r, -35.4, 91.0))


def ax572_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, -0.11), lambda r: bounded(r, -36.9, 90.5))


def hx851_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, -0.37), lambda r: bounded(r, -43.7, 91.2))


def wx523_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, 0.48), lambda r: bounded(r, -42.8, 115.3))


def wx943_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, -0.51), lambda r: bounded(r, -32.0, 90.5))


def wx350_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, -0.02), lambda r: bounded(r, -28.1, 94.0))


def ax954_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, 0.6), lambda r: bounded(r, -55.2, 105.2))


def tx754_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, 0.42), lambda r: bounded(r, -36.9, 81.9))


def tx419_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, 0.58), lambda r: bounded(r, -35.1, 91.6))


def px422_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, -0.39), lambda r: bounded(r, -47.8, 95.4))


def tx818_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, -0.48), lambda r: bounded(r, -33.1, 105.5))


def wx551_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, -0.51), lambda r: bounded(r, -41.8, 93.7))


def tx690_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, 0.12), lambda r: bounded(r, -43.8, 87.7))


def wx52_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, -0.55), lambda r: bounded(r, -38.2, 92.7))


def tx121_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.26), lambda r: bounded(r, -29.3, 87.5))


def wx629_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, -0.19), lambda r: bounded(r, -34.7, 113.1))


def bx892_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, 0.04), lambda r: bounded(r, -43.0, 85.5))


def px571_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, 0.35), lambda r: bounded(r, -30.2, 101.3))


def hx844_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, -0.04), lambda r: bounded(r, -51.3, 80.5))


def hx369_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, -0.37), lambda r: bounded(r, -55.9, 87.0))


def px232_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, -0.25), lambda r: bounded(r, -53.8, 92.5))


def ax805_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, 0.46), lambda r: bounded(r, -37.9, 103.6))


def wx423_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, -0.27), lambda r: bounded(r, -28.1, 104.4))


def ax66_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.27), lambda r: bounded(r, -23.2, 87.6))


def wx569_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.994), lambda r: shifted(r, 0.49), lambda r: bounded(r, -55.3, 109.9))


def wx39_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, -0.31), lambda r: bounded(r, -36.4, 91.7))


def bx354_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, 0.43), lambda r: bounded(r, -28.2, 98.6))


def wx580_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, 0.11), lambda r: bounded(r, -44.2, 95.8))


def wx332_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, -0.19), lambda r: bounded(r, -53.0, 103.3))


def bx807_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, 0.09), lambda r: bounded(r, -23.9, 105.7))


def hx623_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, 0.01), lambda r: bounded(r, -36.4, 102.9))


def ax134_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.26), lambda r: bounded(r, -28.5, 83.0))


def wx977_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, -0.32), lambda r: bounded(r, -38.7, 110.2))


def px830_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, 0.42), lambda r: bounded(r, -49.1, 86.9))


def ax496_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, -0.3), lambda r: bounded(r, -55.7, 97.8))


def ax365_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, -0.33), lambda r: bounded(r, -22.7, 101.8))


def tx754_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, -0.5), lambda r: bounded(r, -56.1, 111.4))


def bx317_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, -0.17), lambda r: bounded(r, -55.9, 87.2))


def bx338_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9991), lambda r: shifted(r, -0.56), lambda r: bounded(r, -28.5, 108.2))


def tx607_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, 0.59), lambda r: bounded(r, -36.9, 82.0))


def hx348_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, 0.59), lambda r: bounded(r, -33.7, 109.5))


def hx251_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, 0.26), lambda r: bounded(r, -29.9, 97.9))


def tx586_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9864), lambda r: shifted(r, -0.46), lambda r: bounded(r, -38.6, 92.5))


def px90_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, 0.33), lambda r: bounded(r, -40.8, 105.9))


def tx152_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, -0.2), lambda r: bounded(r, -51.0, 117.0))


def ax417_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, -0.14), lambda r: bounded(r, -51.5, 115.2))


def ax62_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, -0.19), lambda r: bounded(r, -20.4, 98.7))


def ax382_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, 0.47), lambda r: bounded(r, -52.6, 115.0))


def hx511_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.59), lambda r: bounded(r, -45.1, 82.6))


def bx555_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9893), lambda r: shifted(r, -0.54), lambda r: bounded(r, -31.7, 95.7))


def px234_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.04), lambda r: bounded(r, -28.4, 94.7))


def ax644_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, 0.54), lambda r: bounded(r, -54.7, 91.8))


def wx355_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, -0.21), lambda r: bounded(r, -42.9, 112.2))


def px426_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, 0.11), lambda r: bounded(r, -41.9, 99.9))


def px318_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, 0.26), lambda r: bounded(r, -31.1, 99.0))


def tx593_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, -0.29), lambda r: bounded(r, -48.6, 91.4))


def ax696_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, -0.01), lambda r: bounded(r, -40.1, 109.9))


def wx854_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, 0.38), lambda r: bounded(r, -55.1, 106.5))


def ax795_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, -0.43), lambda r: bounded(r, -55.6, 94.2))


def wx751_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, -0.05), lambda r: bounded(r, -45.6, 87.9))


def bx339_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, -0.11), lambda r: bounded(r, -38.2, 86.8))


def tx835_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, -0.33), lambda r: bounded(r, -34.7, 108.0))


def tx773_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, -0.06), lambda r: bounded(r, -25.5, 118.7))


def ax804_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, 0.23), lambda r: bounded(r, -40.6, 110.5))


def wx312_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, 0.23), lambda r: bounded(r, -52.2, 86.0))


def tx651_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.55), lambda r: bounded(r, -54.9, 82.7))


def bx702_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, -0.09), lambda r: bounded(r, -40.9, 104.0))


def bx17_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, 0.46), lambda r: bounded(r, -53.7, 93.1))


def tx945_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9928), lambda r: shifted(r, -0.38), lambda r: bounded(r, -33.0, 88.3))


def ax32_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, -0.58), lambda r: bounded(r, -36.8, 101.0))


def bx27_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, -0.2), lambda r: bounded(r, -30.9, 110.6))


def hx366_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, -0.28), lambda r: bounded(r, -49.6, 94.5))


def px266_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, -0.41), lambda r: bounded(r, -37.4, 108.8))


def px94_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, 0.36), lambda r: bounded(r, -27.1, 102.7))


def bx639_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, 0.47), lambda r: bounded(r, -48.7, 104.1))


def px952_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, -0.05), lambda r: bounded(r, -33.4, 86.1))


def tx424_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, 0.44), lambda r: bounded(r, -42.3, 106.9))


def px342_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.3), lambda r: bounded(r, -32.3, 82.7))


def tx363_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0021), lambda r: shifted(r, -0.41), lambda r: bounded(r, -52.2, 115.4))


def bx761_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, 0.07), lambda r: bounded(r, -22.0, 81.3))


def hx656_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, 0.13), lambda r: bounded(r, -46.7, 118.5))


def bx137_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, -0.12), lambda r: bounded(r, -47.3, 101.0))


def px140_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, -0.38), lambda r: bounded(r, -35.9, 111.8))


def ax358_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, -0.22), lambda r: bounded(r, -42.2, 86.2))


def hx500_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, 0.45), lambda r: bounded(r, -40.2, 115.3))


def tx307_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, 0.12), lambda r: bounded(r, -31.0, 97.7))


def bx686_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, -0.22), lambda r: bounded(r, -20.8, 111.6))


def hx659_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, -0.04), lambda r: bounded(r, -56.5, 89.1))


def tx128_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, 0.1), lambda r: bounded(r, -43.0, 83.8))


def hx919_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, -0.31), lambda r: bounded(r, -23.6, 87.5))


def tx987_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0046), lambda r: shifted(r, 0.44), lambda r: bounded(r, -51.7, 93.3))


def bx400_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, -0.36), lambda r: bounded(r, -57.6, 103.6))


def ax654_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, -0.26), lambda r: bounded(r, -31.6, 116.1))


def px927_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, 0.05), lambda r: bounded(r, -21.8, 115.7))


def tx334_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, -0.09), lambda r: bounded(r, -35.1, 112.0))


def tx638_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, 0.58), lambda r: bounded(r, -45.6, 107.3))


def tx538_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, -0.48), lambda r: bounded(r, -53.1, 108.4))


def ax492_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0135), lambda r: shifted(r, -0.48), lambda r: bounded(r, -41.3, 89.0))


def ax797_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, -0.12), lambda r: bounded(r, -21.0, 101.2))


def bx642_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.58), lambda r: bounded(r, -52.1, 93.0))


def wx208_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, 0.47), lambda r: bounded(r, -34.0, 111.7))


def hx649_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, 0.35), lambda r: bounded(r, -21.8, 94.3))


def ax858_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.08), lambda r: bounded(r, -41.1, 87.7))


def hx395_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, -0.55), lambda r: bounded(r, -45.0, 108.3))


def tx791_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, 0.49), lambda r: bounded(r, -40.3, 111.8))


def ax884_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.1), lambda r: bounded(r, -39.8, 82.7))


def hx725_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, -0.24), lambda r: bounded(r, -24.3, 119.5))


def bx171_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0046), lambda r: shifted(r, -0.56), lambda r: bounded(r, -39.9, 119.1))


def tx920_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, -0.14), lambda r: bounded(r, -42.8, 89.1))


def wx124_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, -0.0), lambda r: bounded(r, -57.4, 92.8))


def tx675_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, -0.34), lambda r: bounded(r, -46.0, 96.3))


def px332_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, 0.58), lambda r: bounded(r, -45.9, 119.6))


def tx407_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, -0.42), lambda r: bounded(r, -22.5, 99.2))


def wx75_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, 0.25), lambda r: bounded(r, -47.7, 96.3))


def hx306_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.4), lambda r: bounded(r, -57.3, 94.9))


def bx72_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, 0.3), lambda r: bounded(r, -23.7, 94.1))


def bx93_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, 0.48), lambda r: bounded(r, -56.6, 97.5))


def ax484_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, -0.32), lambda r: bounded(r, -54.2, 83.3))


def wx228_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, 0.07), lambda r: bounded(r, -58.0, 98.8))


def px313_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, -0.44), lambda r: bounded(r, -31.4, 80.4))


def ax217_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, -0.49), lambda r: bounded(r, -23.5, 91.2))


def ax185_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, 0.05), lambda r: bounded(r, -50.1, 109.1))


def px857_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, 0.28), lambda r: bounded(r, -29.7, 112.8))


def wx422_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, 0.3), lambda r: bounded(r, -55.0, 81.6))


def wx41_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, 0.45), lambda r: bounded(r, -32.4, 86.0))


def px188_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.1), lambda r: bounded(r, -28.1, 105.4))


def bx672_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, 0.21), lambda r: bounded(r, -37.3, 85.4))


def tx466_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, 0.29), lambda r: bounded(r, -47.7, 80.9))


def px560_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, -0.26), lambda r: bounded(r, -43.7, 83.6))


def ax164_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, -0.45), lambda r: bounded(r, -28.4, 108.2))


def tx215_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, 0.34), lambda r: bounded(r, -27.6, 105.7))


def bx854_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, 0.39), lambda r: bounded(r, -52.4, 102.3))


def px647_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, 0.38), lambda r: bounded(r, -52.6, 116.4))


def px451_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, -0.12), lambda r: bounded(r, -25.1, 83.2))


def tx527_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, 0.11), lambda r: bounded(r, -59.2, 114.6))


def bx940_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, -0.29), lambda r: bounded(r, -52.5, 97.5))


def bx954_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, -0.07), lambda r: bounded(r, -22.2, 116.6))


def wx332_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, -0.46), lambda r: bounded(r, -42.7, 87.7))


def tx189_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, 0.34), lambda r: bounded(r, -41.4, 116.1))


def bx743_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, 0.21), lambda r: bounded(r, -58.3, 103.5))


def tx681_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.04), lambda r: bounded(r, -57.0, 99.9))


def wx574_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, 0.55), lambda r: bounded(r, -43.2, 111.9))


def ax703_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, 0.01), lambda r: bounded(r, -45.7, 102.8))


def tx786_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, 0.36), lambda r: bounded(r, -46.8, 80.1))


def tx757_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9928), lambda r: shifted(r, -0.11), lambda r: bounded(r, -35.0, 97.6))


def bx39_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, -0.28), lambda r: bounded(r, -48.4, 93.5))


def bx561_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0135), lambda r: shifted(r, -0.24), lambda r: bounded(r, -53.5, 100.7))


def ax512_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, 0.13), lambda r: bounded(r, -32.7, 119.1))


def wx194_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, -0.32), lambda r: bounded(r, -32.2, 87.4))


def px842_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.32), lambda r: bounded(r, -21.1, 90.2))


def wx992_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, 0.46), lambda r: bounded(r, -35.8, 95.3))


def ax884_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, -0.05), lambda r: bounded(r, -30.1, 99.1))


def bx698_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9991), lambda r: shifted(r, 0.44), lambda r: bounded(r, -44.6, 109.9))


def ax446_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, -0.35), lambda r: bounded(r, -48.2, 92.5))


def wx553_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, 0.49), lambda r: bounded(r, -38.2, 92.5))


def wx538_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, -0.24), lambda r: bounded(r, -31.2, 103.4))


def hx404_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, 0.14), lambda r: bounded(r, -27.7, 112.5))


def px381_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9991), lambda r: shifted(r, -0.15), lambda r: bounded(r, -58.7, 118.4))


def hx549_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, -0.01), lambda r: bounded(r, -50.9, 115.0))


def px707_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, -0.08), lambda r: bounded(r, -31.0, 116.3))


def tx602_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, 0.34), lambda r: bounded(r, -54.8, 86.0))


def ax71_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, -0.04), lambda r: bounded(r, -58.5, 86.1))


def bx947_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, -0.17), lambda r: bounded(r, -56.8, 118.1))


def wx958_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, -0.56), lambda r: bounded(r, -53.0, 91.1))


def tx138_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9938), lambda r: shifted(r, -0.26), lambda r: bounded(r, -46.0, 80.7))


def bx368_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, -0.2), lambda r: bounded(r, -26.4, 112.8))


def wx494_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0037), lambda r: shifted(r, -0.43), lambda r: bounded(r, -38.4, 90.3))


def hx115_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.15), lambda r: bounded(r, -53.1, 84.9))


def px443_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, -0.17), lambda r: bounded(r, -32.2, 114.0))


def bx10_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9994), lambda r: shifted(r, 0.52), lambda r: bounded(r, -35.8, 100.5))


def ax828_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, 0.06), lambda r: bounded(r, -27.2, 106.7))


def hx720_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9938), lambda r: shifted(r, -0.05), lambda r: bounded(r, -40.7, 104.5))


def hx80_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, 0.2), lambda r: bounded(r, -50.8, 116.2))


def tx41_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, 0.44), lambda r: bounded(r, -59.5, 99.5))


def ax853_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, -0.2), lambda r: bounded(r, -30.7, 101.1))


def hx468_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, 0.31), lambda r: bounded(r, -54.9, 116.8))


def hx929_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, 0.13), lambda r: bounded(r, -39.0, 115.3))


def ax155_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, -0.4), lambda r: bounded(r, -58.0, 93.3))


def tx508_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, -0.33), lambda r: bounded(r, -30.0, 81.3))


def tx586_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, -0.42), lambda r: bounded(r, -38.9, 107.7))


def ax807_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, 0.35), lambda r: bounded(r, -40.8, 103.6))


def bx462_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0062), lambda r: shifted(r, -0.49), lambda r: bounded(r, -42.7, 98.7))


def wx265_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, -0.29), lambda r: bounded(r, -42.3, 80.0))


def bx247_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, 0.19), lambda r: bounded(r, -34.0, 110.3))


def bx439_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, -0.07), lambda r: bounded(r, -41.0, 94.6))


def tx249_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0084), lambda r: shifted(r, -0.49), lambda r: bounded(r, -50.0, 97.8))


def tx753_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, -0.59), lambda r: bounded(r, -55.5, 101.1))


def ax765_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0075), lambda r: shifted(r, -0.39), lambda r: bounded(r, -51.7, 114.3))


def ax137_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, -0.32), lambda r: bounded(r, -49.1, 102.5))


def px639_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, -0.05), lambda r: bounded(r, -37.4, 103.5))


def hx445_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, -0.53), lambda r: bounded(r, -23.3, 87.3))


def bx100_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, 0.49), lambda r: bounded(r, -46.0, 103.6))


def px865_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, -0.16), lambda r: bounded(r, -32.4, 93.8))


def bx581_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, 0.39), lambda r: bounded(r, -54.2, 113.7))


def bx652_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9897), lambda r: shifted(r, -0.08), lambda r: bounded(r, -24.4, 100.4))


def bx357_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, 0.08), lambda r: bounded(r, -33.8, 90.3))


def hx357_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, 0.16), lambda r: bounded(r, -51.6, 102.9))


def hx764_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, -0.07), lambda r: bounded(r, -55.5, 108.7))


def bx538_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, -0.29), lambda r: bounded(r, -54.4, 105.8))


def px789_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, 0.34), lambda r: bounded(r, -23.9, 108.0))


def bx24_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, -0.03), lambda r: bounded(r, -21.5, 86.1))


def tx846_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, 0.12), lambda r: bounded(r, -34.1, 106.3))


def hx785_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.0), lambda r: bounded(r, -21.7, 117.7))


def hx505_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, -0.56), lambda r: bounded(r, -40.3, 91.0))


def tx855_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, 0.33), lambda r: bounded(r, -57.2, 119.8))


def hx466_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.47), lambda r: bounded(r, -43.6, 88.3))


def wx382_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, 0.5), lambda r: bounded(r, -41.4, 93.0))


def hx149_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, 0.52), lambda r: bounded(r, -50.8, 109.5))


def ax768_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, -0.49), lambda r: bounded(r, -57.8, 106.6))


def ax482_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, -0.1), lambda r: bounded(r, -39.8, 83.9))


def hx648_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, 0.34), lambda r: bounded(r, -36.8, 85.6))


def ax662_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, -0.24), lambda r: bounded(r, -22.0, 89.6))


def px827_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, -0.59), lambda r: bounded(r, -47.6, 87.5))


def wx894_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.04), lambda r: bounded(r, -32.9, 95.1))


def px276_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, 0.12), lambda r: bounded(r, -54.3, 114.8))


def ax195_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9864), lambda r: shifted(r, -0.1), lambda r: bounded(r, -33.5, 81.0))


def wx36_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, 0.19), lambda r: bounded(r, -51.0, 94.0))


def ax620_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, -0.42), lambda r: bounded(r, -45.6, 81.1))


def ax454_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, -0.3), lambda r: bounded(r, -30.9, 110.5))


def px432_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, -0.08), lambda r: bounded(r, -42.8, 114.1))


def hx42_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.994), lambda r: shifted(r, -0.2), lambda r: bounded(r, -43.4, 98.6))


def ax880_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.28), lambda r: bounded(r, -56.2, 87.0))


def px998_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, 0.13), lambda r: bounded(r, -32.0, 114.5))


def tx264_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, -0.25), lambda r: bounded(r, -20.2, 91.0))


def bx8_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, -0.02), lambda r: bounded(r, -52.5, 88.5))


def wx362_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, -0.25), lambda r: bounded(r, -47.1, 90.2))


def ax29_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.12), lambda r: bounded(r, -34.5, 92.8))


def ax331_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.42), lambda r: bounded(r, -59.0, 109.5))


def px523_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, 0.3), lambda r: bounded(r, -46.4, 93.2))


def px787_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, 0.54), lambda r: bounded(r, -30.4, 97.7))


def bx346_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, 0.42), lambda r: bounded(r, -39.0, 83.9))


def bx951_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0147), lambda r: shifted(r, 0.41), lambda r: bounded(r, -26.2, 118.8))


def tx379_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.34), lambda r: bounded(r, -54.5, 90.5))


def px972_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, -0.57), lambda r: bounded(r, -27.9, 106.3))


def tx995_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, 0.27), lambda r: bounded(r, -44.1, 94.5))


def wx325_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, -0.51), lambda r: bounded(r, -52.6, 98.8))


def px608_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9991), lambda r: shifted(r, -0.28), lambda r: bounded(r, -38.1, 81.0))


def ax693_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, -0.32), lambda r: bounded(r, -23.6, 101.4))


def px532_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, -0.03), lambda r: bounded(r, -50.2, 85.2))


def tx379_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, 0.08), lambda r: bounded(r, -47.1, 113.7))


def hx286_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, -0.52), lambda r: bounded(r, -56.2, 109.4))


def ax297_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9963), lambda r: shifted(r, -0.32), lambda r: bounded(r, -23.8, 105.0))


def ax712_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, 0.57), lambda r: bounded(r, -52.2, 99.4))


def bx438_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, 0.37), lambda r: bounded(r, -57.6, 116.1))


def bx705_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, 0.15), lambda r: bounded(r, -42.7, 86.6))


def wx688_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, 0.33), lambda r: bounded(r, -50.6, 116.0))


def px112_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, -0.43), lambda r: bounded(r, -31.9, 87.0))


def px928_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, -0.45), lambda r: bounded(r, -33.7, 90.6))


def ax573_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, -0.49), lambda r: bounded(r, -36.7, 101.5))


def wx49_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, 0.01), lambda r: bounded(r, -50.3, 106.1))


def hx88_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, 0.1), lambda r: bounded(r, -47.9, 106.4))


def tx576_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, -0.5), lambda r: bounded(r, -58.0, 118.9))


def bx908_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, 0.06), lambda r: bounded(r, -44.0, 111.6))


def px388_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, -0.44), lambda r: bounded(r, -42.4, 85.8))


def bx840_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, -0.45), lambda r: bounded(r, -55.4, 104.5))


def px109_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0037), lambda r: shifted(r, 0.58), lambda r: bounded(r, -59.9, 101.3))


def tx664_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.2), lambda r: bounded(r, -31.5, 112.1))


def px405_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, 0.16), lambda r: bounded(r, -48.5, 93.6))


def px342_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, 0.51), lambda r: bounded(r, -28.6, 119.3))


def tx217_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, 0.03), lambda r: bounded(r, -22.9, 110.3))


def hx652_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, -0.27), lambda r: bounded(r, -51.7, 89.8))


def ax911_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.55), lambda r: bounded(r, -52.8, 80.9))


def hx915_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, 0.2), lambda r: bounded(r, -24.9, 100.4))


def bx625_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, -0.59), lambda r: bounded(r, -35.1, 118.5))


def hx267_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9995), lambda r: shifted(r, 0.16), lambda r: bounded(r, -41.0, 103.6))


def wx149_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, 0.03), lambda r: bounded(r, -55.9, 88.0))


def px295_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, 0.04), lambda r: bounded(r, -59.4, 115.8))


def tx968_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.04), lambda r: bounded(r, -54.8, 80.4))


def bx545_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, 0.45), lambda r: bounded(r, -40.0, 82.1))


def ax187_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, 0.02), lambda r: bounded(r, -22.3, 100.5))


def tx884_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.58), lambda r: bounded(r, -57.3, 89.4))


def tx492_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0147), lambda r: shifted(r, -0.42), lambda r: bounded(r, -45.7, 103.9))


def ax14_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, -0.33), lambda r: bounded(r, -20.4, 116.5))


def tx359_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, -0.26), lambda r: bounded(r, -43.5, 100.0))


def hx201_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0024), lambda r: shifted(r, 0.34), lambda r: bounded(r, -33.6, 103.4))


def ax609_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, -0.42), lambda r: bounded(r, -56.3, 92.5))


def ax147_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, -0.51), lambda r: bounded(r, -42.2, 104.1))


def bx58_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, -0.19), lambda r: bounded(r, -33.7, 113.2))


def wx218_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, 0.34), lambda r: bounded(r, -43.4, 115.9))


def px991_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, 0.49), lambda r: bounded(r, -36.8, 84.1))


def bx29_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, 0.47), lambda r: bounded(r, -45.8, 86.5))


def px511_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, -0.02), lambda r: bounded(r, -34.3, 104.9))


def wx677_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, 0.36), lambda r: bounded(r, -39.7, 105.3))


def hx607_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, 0.22), lambda r: bounded(r, -56.7, 103.4))


def bx642_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, -0.25), lambda r: bounded(r, -41.0, 86.9))


def wx107_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9879), lambda r: shifted(r, -0.11), lambda r: bounded(r, -22.7, 84.7))


def px961_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, 0.1), lambda r: bounded(r, -57.1, 109.6))


def bx373_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, 0.13), lambda r: bounded(r, -43.6, 96.5))


def px784_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, -0.57), lambda r: bounded(r, -55.1, 93.4))


def px123_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, -0.09), lambda r: bounded(r, -25.6, 83.2))


def bx42_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, 0.01), lambda r: bounded(r, -55.4, 82.5))


def tx865_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, -0.31), lambda r: bounded(r, -20.7, 94.3))


def wx38_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, -0.0), lambda r: bounded(r, -31.6, 101.4))


def hx42_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.59), lambda r: bounded(r, -44.2, 86.6))


def bx184_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, -0.44), lambda r: bounded(r, -51.6, 105.8))


def wx393_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, -0.05), lambda r: bounded(r, -32.1, 113.4))


def px822_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, 0.35), lambda r: bounded(r, -29.6, 96.8))


def ax90_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.53), lambda r: bounded(r, -46.7, 95.5))


def px19_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, 0.17), lambda r: bounded(r, -20.3, 101.7))


def px402_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, -0.3), lambda r: bounded(r, -22.4, 98.7))


def px268_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, -0.05), lambda r: bounded(r, -40.8, 82.3))


def wx661_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, 0.03), lambda r: bounded(r, -36.2, 102.6))


def bx476_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.06), lambda r: bounded(r, -22.0, 84.4))


def ax705_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, -0.5), lambda r: bounded(r, -28.9, 112.0))


def ax42_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, -0.1), lambda r: bounded(r, -24.7, 103.7))


def tx575_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, 0.11), lambda r: bounded(r, -36.4, 96.2))


def tx504_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, -0.0), lambda r: bounded(r, -51.6, 101.9))


def tx486_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.32), lambda r: bounded(r, -58.5, 92.5))


def tx227_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, 0.16), lambda r: bounded(r, -56.4, 90.7))


def hx544_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, 0.14), lambda r: bounded(r, -29.6, 80.5))


def wx170_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, 0.03), lambda r: bounded(r, -54.3, 109.4))


def hx595_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, 0.43), lambda r: bounded(r, -36.4, 118.9))


def tx803_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, -0.53), lambda r: bounded(r, -21.8, 81.7))


def tx580_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, 0.58), lambda r: bounded(r, -26.9, 92.6))


def hx818_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, 0.07), lambda r: bounded(r, -41.6, 115.0))


def px142_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, -0.09), lambda r: bounded(r, -28.2, 88.0))


def wx119_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, -0.47), lambda r: bounded(r, -47.0, 119.7))


def tx439_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, 0.11), lambda r: bounded(r, -26.4, 88.3))


def px952_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, 0.6), lambda r: bounded(r, -32.9, 91.2))


def wx183_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, 0.18), lambda r: bounded(r, -27.8, 88.5))


def wx394_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, -0.31), lambda r: bounded(r, -22.0, 103.1))


def wx524_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, -0.43), lambda r: bounded(r, -56.8, 111.8))


def bx474_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0024), lambda r: shifted(r, 0.44), lambda r: bounded(r, -37.5, 108.3))


def hx282_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, 0.41), lambda r: bounded(r, -28.0, 111.0))


def tx477_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, 0.3), lambda r: bounded(r, -31.2, 106.6))


def ax395_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, 0.14), lambda r: bounded(r, -41.0, 85.7))


def ax59_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, -0.14), lambda r: bounded(r, -40.3, 109.5))


def ax941_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, -0.6), lambda r: bounded(r, -40.3, 112.4))


def px198_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, 0.41), lambda r: bounded(r, -44.4, 106.7))


def ax347_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, -0.45), lambda r: bounded(r, -41.3, 115.2))


def ax516_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, 0.37), lambda r: bounded(r, -59.8, 84.9))


def hx804_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, 0.35), lambda r: bounded(r, -36.6, 80.1))


def tx536_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, -0.12), lambda r: bounded(r, -46.5, 101.7))


def bx105_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.09), lambda r: bounded(r, -59.0, 92.1))


def px642_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0135), lambda r: shifted(r, -0.19), lambda r: bounded(r, -31.0, 107.9))


def wx616_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, 0.6), lambda r: bounded(r, -38.3, 86.5))


def ax925_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, 0.46), lambda r: bounded(r, -36.6, 85.6))


def bx249_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, -0.21), lambda r: bounded(r, -27.2, 88.2))


def px133_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, 0.03), lambda r: bounded(r, -52.9, 117.4))


def hx687_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, -0.45), lambda r: bounded(r, -28.9, 113.5))


def bx199_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, 0.45), lambda r: bounded(r, -42.7, 104.9))


def tx985_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, -0.14), lambda r: bounded(r, -54.0, 105.5))


def ax157_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, -0.33), lambda r: bounded(r, -20.4, 105.1))


def ax838_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, 0.37), lambda r: bounded(r, -36.0, 103.5))


def wx542_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, -0.16), lambda r: bounded(r, -58.0, 117.1))


def bx418_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, -0.45), lambda r: bounded(r, -54.3, 87.2))


def bx970_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, 0.03), lambda r: bounded(r, -28.0, 110.7))


def bx753_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, 0.34), lambda r: bounded(r, -59.2, 114.5))


def tx203_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, -0.01), lambda r: bounded(r, -44.0, 109.6))


def ax312_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.09), lambda r: bounded(r, -53.8, 119.3))


def ax861_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, -0.1), lambda r: bounded(r, -57.1, 82.5))


def tx441_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, 0.24), lambda r: bounded(r, -39.1, 94.9))


def wx621_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, -0.21), lambda r: bounded(r, -51.8, 87.7))


def ax213_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, -0.09), lambda r: bounded(r, -54.6, 115.5))


def px215_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.28), lambda r: bounded(r, -31.4, 95.6))


def tx209_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.5), lambda r: bounded(r, -22.1, 82.6))


def ax254_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.31), lambda r: bounded(r, -53.8, 116.5))


def tx402_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.35), lambda r: bounded(r, -36.3, 91.3))


def hx174_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, -0.29), lambda r: bounded(r, -24.8, 111.3))


def bx560_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, -0.53), lambda r: bounded(r, -57.9, 87.4))


def px572_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, -0.58), lambda r: bounded(r, -20.6, 117.0))


def hx400_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, -0.55), lambda r: bounded(r, -59.4, 98.6))


def wx302_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, -0.47), lambda r: bounded(r, -40.7, 113.7))


def wx462_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, -0.51), lambda r: bounded(r, -55.3, 104.7))


def hx515_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, -0.58), lambda r: bounded(r, -53.5, 108.9))


def tx350_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, -0.1), lambda r: bounded(r, -28.0, 114.7))


def wx800_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, -0.03), lambda r: bounded(r, -52.7, 100.4))


def bx601_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, -0.13), lambda r: bounded(r, -21.1, 109.7))


def ax703_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, -0.07), lambda r: bounded(r, -43.2, 88.1))


def wx644_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, 0.16), lambda r: bounded(r, -25.0, 103.4))


def wx975_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, 0.59), lambda r: bounded(r, -49.2, 81.7))


def hx65_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, -0.16), lambda r: bounded(r, -20.9, 119.3))


def wx334_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, 0.29), lambda r: bounded(r, -31.0, 98.5))


def px844_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, -0.28), lambda r: bounded(r, -47.8, 94.8))


def wx741_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, -0.3), lambda r: bounded(r, -45.2, 99.7))


def wx579_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0062), lambda r: shifted(r, -0.57), lambda r: bounded(r, -52.0, 94.6))


def hx304_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, 0.11), lambda r: bounded(r, -36.6, 119.5))


def bx506_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, 0.56), lambda r: bounded(r, -20.4, 115.3))


def hx551_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, -0.35), lambda r: bounded(r, -50.7, 96.8))


def ax152_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, -0.17), lambda r: bounded(r, -48.5, 114.3))


def ax779_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, -0.02), lambda r: bounded(r, -44.8, 86.6))


def wx306_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, -0.58), lambda r: bounded(r, -34.3, 95.2))


def bx502_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, -0.53), lambda r: bounded(r, -33.5, 90.6))


def px529_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, 0.46), lambda r: bounded(r, -51.0, 105.7))


def tx50_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, 0.02), lambda r: bounded(r, -44.3, 95.5))


def tx678_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, -0.29), lambda r: bounded(r, -40.2, 96.1))


def tx970_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, 0.25), lambda r: bounded(r, -46.7, 88.9))


def tx756_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, -0.04), lambda r: bounded(r, -22.4, 104.7))


def hx977_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, -0.18), lambda r: bounded(r, -33.1, 102.0))


def bx738_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, -0.52), lambda r: bounded(r, -21.1, 92.9))


def hx133_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, -0.12), lambda r: bounded(r, -50.4, 91.8))


def bx460_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, -0.06), lambda r: bounded(r, -56.3, 96.2))


def px671_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, 0.54), lambda r: bounded(r, -49.4, 91.8))


def hx507_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, 0.17), lambda r: bounded(r, -48.6, 97.2))


def hx499_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, -0.29), lambda r: bounded(r, -40.9, 80.8))


def ax283_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, -0.5), lambda r: bounded(r, -53.4, 93.6))


def ax654_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, -0.53), lambda r: bounded(r, -58.6, 102.8))


def wx746_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, -0.27), lambda r: bounded(r, -60.0, 87.8))


def tx460_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, 0.17), lambda r: bounded(r, -56.7, 80.7))


def ax986_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, -0.59), lambda r: bounded(r, -21.4, 97.4))


def ax729_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, -0.1), lambda r: bounded(r, -56.8, 103.6))


def hx696_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.59), lambda r: bounded(r, -59.6, 119.5))


def hx254_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, 0.04), lambda r: bounded(r, -38.6, 116.0))


def tx807_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, 0.22), lambda r: bounded(r, -22.1, 110.1))


def px625_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, -0.42), lambda r: bounded(r, -47.5, 101.0))


def bx921_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.43), lambda r: bounded(r, -51.8, 92.5))


def px243_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, 0.36), lambda r: bounded(r, -25.0, 84.5))


def bx554_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, -0.21), lambda r: bounded(r, -58.4, 111.8))


def ax692_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, -0.58), lambda r: bounded(r, -33.2, 111.2))


def wx550_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, 0.59), lambda r: bounded(r, -32.7, 102.3))


def wx142_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, 0.48), lambda r: bounded(r, -22.9, 105.1))


def bx666_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, -0.1), lambda r: bounded(r, -29.7, 94.3))


def px104_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0021), lambda r: shifted(r, 0.04), lambda r: bounded(r, -24.5, 84.4))


def tx997_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, 0.38), lambda r: bounded(r, -33.6, 114.6))


def tx771_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, -0.0), lambda r: bounded(r, -35.2, 81.5))


def tx504_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0084), lambda r: shifted(r, 0.34), lambda r: bounded(r, -32.8, 102.8))


def tx71_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, -0.42), lambda r: bounded(r, -22.0, 112.5))


def wx358_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, -0.15), lambda r: bounded(r, -44.2, 82.9))


def bx493_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, 0.16), lambda r: bounded(r, -52.0, 112.4))


def bx146_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, -0.54), lambda r: bounded(r, -40.7, 104.8))


def ax603_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, -0.4), lambda r: bounded(r, -43.7, 118.2))


def wx380_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, 0.05), lambda r: bounded(r, -56.5, 116.8))


def ax51_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, -0.11), lambda r: bounded(r, -26.7, 105.2))


def hx75_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, 0.27), lambda r: bounded(r, -29.9, 115.1))


def bx813_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.39), lambda r: bounded(r, -58.0, 115.0))


def hx406_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, 0.42), lambda r: bounded(r, -51.9, 93.1))


def hx642_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, 0.2), lambda r: bounded(r, -25.1, 114.7))


def ax357_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, -0.08), lambda r: bounded(r, -26.7, 119.7))


def px893_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, 0.53), lambda r: bounded(r, -49.8, 104.1))


def px563_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, 0.33), lambda r: bounded(r, -29.7, 112.8))


def px985_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.57), lambda r: bounded(r, -23.4, 106.5))


def px722_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, 0.28), lambda r: bounded(r, -53.5, 103.1))


def ax28_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.48), lambda r: bounded(r, -34.9, 103.6))


def hx302_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, -0.16), lambda r: bounded(r, -20.7, 110.7))


def px357_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, -0.12), lambda r: bounded(r, -20.3, 105.0))


def ax687_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.06), lambda r: bounded(r, -51.9, 80.3))


def wx901_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, 0.41), lambda r: bounded(r, -57.8, 107.3))


def wx979_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, 0.16), lambda r: bounded(r, -55.7, 81.8))


def px202_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, -0.49), lambda r: bounded(r, -23.5, 97.3))


def wx543_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, -0.54), lambda r: bounded(r, -26.3, 98.0))


def bx119_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, -0.24), lambda r: bounded(r, -36.8, 90.0))


def bx739_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, -0.18), lambda r: bounded(r, -33.4, 83.0))


def bx554_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.25), lambda r: bounded(r, -50.2, 113.5))


def wx662_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, 0.1), lambda r: bounded(r, -21.3, 87.2))


def tx849_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0024), lambda r: shifted(r, -0.29), lambda r: bounded(r, -30.1, 104.3))


def hx549_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, 0.21), lambda r: bounded(r, -44.3, 110.8))


def tx950_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, 0.54), lambda r: bounded(r, -30.2, 98.8))


def tx358_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, -0.39), lambda r: bounded(r, -48.6, 97.3))


def wx506_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, -0.06), lambda r: bounded(r, -28.2, 98.2))


def ax844_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.02), lambda r: bounded(r, -32.7, 104.8))


def tx364_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, -0.55), lambda r: bounded(r, -50.2, 93.9))


def wx786_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, 0.2), lambda r: bounded(r, -34.6, 109.2))


def hx955_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, -0.12), lambda r: bounded(r, -21.5, 83.1))


def tx96_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.985), lambda r: shifted(r, 0.51), lambda r: bounded(r, -29.4, 106.4))


def hx77_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, -0.3), lambda r: bounded(r, -37.1, 110.4))


def ax850_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, -0.07), lambda r: bounded(r, -28.4, 98.4))


def hx973_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, 0.2), lambda r: bounded(r, -48.0, 102.1))


def ax954_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, 0.46), lambda r: bounded(r, -29.8, 94.6))


def ax233_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, -0.01), lambda r: bounded(r, -32.5, 96.9))


def ax407_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, -0.45), lambda r: bounded(r, -39.8, 107.7))


def wx161_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, 0.51), lambda r: bounded(r, -45.7, 110.7))


def px463_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, -0.55), lambda r: bounded(r, -46.3, 86.9))


def wx933_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, 0.3), lambda r: bounded(r, -26.6, 97.5))


def ax491_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, -0.48), lambda r: bounded(r, -59.3, 114.7))


def bx699_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, -0.21), lambda r: bounded(r, -40.0, 99.5))


def wx142_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, 0.36), lambda r: bounded(r, -56.4, 84.0))


def ax444_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, -0.33), lambda r: bounded(r, -59.8, 108.0))


def px733_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, -0.28), lambda r: bounded(r, -57.1, 83.8))


def bx659_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, -0.53), lambda r: bounded(r, -45.5, 117.9))


def ax928_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, -0.25), lambda r: bounded(r, -46.0, 102.7))


def bx41_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, -0.1), lambda r: bounded(r, -24.4, 99.7))


def wx455_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, -0.56), lambda r: bounded(r, -54.5, 89.8))


def wx673_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, -0.29), lambda r: bounded(r, -57.5, 108.0))


def tx937_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, 0.19), lambda r: bounded(r, -29.3, 100.8))


def wx968_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, 0.12), lambda r: bounded(r, -41.1, 116.6))


def tx400_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, 0.52), lambda r: bounded(r, -56.0, 112.4))


def wx961_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0024), lambda r: shifted(r, 0.09), lambda r: bounded(r, -40.1, 113.8))


def hx937_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, 0.6), lambda r: bounded(r, -37.7, 116.2))


def hx603_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, -0.24), lambda r: bounded(r, -30.8, 99.2))


def px687_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, 0.35), lambda r: bounded(r, -49.7, 99.7))


def wx469_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, 0.45), lambda r: bounded(r, -58.3, 84.8))


def ax629_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, -0.49), lambda r: bounded(r, -32.9, 90.3))


def wx258_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, 0.23), lambda r: bounded(r, -31.1, 119.7))


def bx912_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, 0.3), lambda r: bounded(r, -43.8, 94.1))


def bx323_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, -0.43), lambda r: bounded(r, -57.1, 115.5))


def bx284_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, 0.3), lambda r: bounded(r, -29.7, 96.7))


def bx395_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, -0.49), lambda r: bounded(r, -33.2, 91.2))


def ax45_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, 0.28), lambda r: bounded(r, -35.7, 101.5))


def ax16_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, 0.58), lambda r: bounded(r, -54.9, 115.9))


def tx965_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, 0.16), lambda r: bounded(r, -24.4, 84.2))


def px554_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, 0.2), lambda r: bounded(r, -53.7, 82.5))


def hx711_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, 0.21), lambda r: bounded(r, -33.1, 105.3))


def ax5_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, -0.46), lambda r: bounded(r, -31.8, 91.7))


def ax903_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.15), lambda r: bounded(r, -33.4, 80.6))


def px12_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, -0.34), lambda r: bounded(r, -37.3, 99.6))


def bx869_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, 0.27), lambda r: bounded(r, -59.0, 81.6))


def tx603_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.26), lambda r: bounded(r, -36.4, 84.6))


def ax546_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, 0.22), lambda r: bounded(r, -29.9, 82.7))


def ax332_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.47), lambda r: bounded(r, -42.7, 115.3))


def bx186_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, 0.56), lambda r: bounded(r, -55.0, 103.1))


def ax44_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, -0.48), lambda r: bounded(r, -36.0, 112.0))


def ax154_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, 0.17), lambda r: bounded(r, -53.1, 99.4))


def wx11_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, -0.46), lambda r: bounded(r, -56.9, 88.0))


def tx922_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, -0.55), lambda r: bounded(r, -50.3, 99.3))


def wx136_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, -0.28), lambda r: bounded(r, -59.8, 111.3))


def hx73_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, 0.1), lambda r: bounded(r, -48.8, 85.1))


def ax789_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, 0.55), lambda r: bounded(r, -38.6, 119.1))


def ax807_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, 0.04), lambda r: bounded(r, -26.0, 111.6))


def ax169_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, -0.42), lambda r: bounded(r, -51.4, 84.3))


def tx943_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, 0.01), lambda r: bounded(r, -39.8, 108.7))


def px385_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, -0.37), lambda r: bounded(r, -34.5, 85.3))


def tx372_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.34), lambda r: bounded(r, -45.9, 97.1))


def wx669_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.58), lambda r: bounded(r, -51.6, 80.1))


def tx291_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, 0.39), lambda r: bounded(r, -23.1, 119.4))


def px441_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, 0.17), lambda r: bounded(r, -51.6, 105.2))


def hx479_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0032), lambda r: shifted(r, 0.29), lambda r: bounded(r, -47.7, 114.8))


def px224_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.48), lambda r: bounded(r, -30.7, 90.9))


def px847_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, -0.46), lambda r: bounded(r, -55.9, 82.7))


def wx444_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, 0.35), lambda r: bounded(r, -26.7, 100.5))


def bx227_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, -0.36), lambda r: bounded(r, -56.2, 112.6))


def ax130_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, 0.18), lambda r: bounded(r, -57.9, 90.5))


def tx813_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, -0.15), lambda r: bounded(r, -29.3, 82.5))


def px636_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, -0.25), lambda r: bounded(r, -25.6, 110.1))


def px515_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, -0.17), lambda r: bounded(r, -40.8, 106.5))


def bx851_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, -0.07), lambda r: bounded(r, -50.6, 100.4))


def hx509_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, 0.37), lambda r: bounded(r, -48.5, 115.2))


def wx279_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, 0.57), lambda r: bounded(r, -23.9, 117.7))


def px839_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, 0.18), lambda r: bounded(r, -55.7, 104.1))


def tx239_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.22), lambda r: bounded(r, -49.1, 82.7))


def tx722_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, -0.57), lambda r: bounded(r, -40.2, 93.9))


def bx952_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, 0.46), lambda r: bounded(r, -51.4, 98.3))


def px715_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, -0.16), lambda r: bounded(r, -37.5, 103.0))


def px731_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, -0.55), lambda r: bounded(r, -20.9, 83.1))


def tx530_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.27), lambda r: bounded(r, -32.4, 119.7))


def px819_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, -0.47), lambda r: bounded(r, -36.7, 97.3))


def wx936_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, -0.44), lambda r: bounded(r, -44.5, 110.5))


def px127_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, -0.59), lambda r: bounded(r, -52.8, 112.6))


def bx434_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, -0.04), lambda r: bounded(r, -48.3, 84.3))


def ax971_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, -0.37), lambda r: bounded(r, -41.2, 96.0))


def tx295_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, -0.16), lambda r: bounded(r, -36.1, 86.3))


def px774_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, 0.21), lambda r: bounded(r, -22.4, 107.1))


def bx940_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, -0.04), lambda r: bounded(r, -21.0, 92.8))


def ax944_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, 0.12), lambda r: bounded(r, -40.3, 95.4))


def px273_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, -0.34), lambda r: bounded(r, -42.0, 91.7))


def ax726_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, -0.01), lambda r: bounded(r, -24.8, 111.5))


def px860_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9938), lambda r: shifted(r, 0.07), lambda r: bounded(r, -52.7, 103.9))


def ax440_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, -0.26), lambda r: bounded(r, -30.6, 80.9))


def bx113_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, 0.15), lambda r: bounded(r, -47.9, 86.2))


def wx303_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, -0.58), lambda r: bounded(r, -56.8, 90.6))


def wx381_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, -0.47), lambda r: bounded(r, -27.5, 104.7))


def wx47_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, -0.1), lambda r: bounded(r, -20.9, 81.9))


def px190_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.03), lambda r: bounded(r, -51.4, 111.8))


def wx491_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, -0.08), lambda r: bounded(r, -26.6, 89.0))


def px32_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, 0.58), lambda r: bounded(r, -50.4, 109.8))


def wx837_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, -0.16), lambda r: bounded(r, -41.5, 97.9))


def bx714_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, 0.19), lambda r: bounded(r, -32.5, 118.5))


def bx181_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, -0.37), lambda r: bounded(r, -35.5, 103.3))


def bx329_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, 0.16), lambda r: bounded(r, -54.8, 100.9))


def hx766_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, 0.08), lambda r: bounded(r, -24.5, 111.5))


def bx935_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, -0.28), lambda r: bounded(r, -28.9, 111.3))


def wx692_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, 0.57), lambda r: bounded(r, -47.2, 85.7))


def bx283_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, 0.41), lambda r: bounded(r, -43.7, 98.5))


def px604_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, 0.34), lambda r: bounded(r, -49.9, 92.5))


def wx831_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, 0.06), lambda r: bounded(r, -21.3, 109.7))


def tx161_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, -0.2), lambda r: bounded(r, -42.6, 110.8))


def ax728_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9994), lambda r: shifted(r, -0.43), lambda r: bounded(r, -27.2, 110.2))


def wx573_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, -0.23), lambda r: bounded(r, -52.3, 90.1))


def wx445_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, -0.53), lambda r: bounded(r, -35.6, 103.3))


def ax15_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, 0.32), lambda r: bounded(r, -41.3, 90.1))


def tx4_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, -0.51), lambda r: bounded(r, -44.6, 108.6))


def bx564_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, -0.26), lambda r: bounded(r, -34.2, 82.0))


def hx924_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.32), lambda r: bounded(r, -20.9, 95.3))


def ax980_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, 0.56), lambda r: bounded(r, -39.3, 115.3))


def ax829_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, 0.32), lambda r: bounded(r, -56.8, 111.9))


def hx997_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, 0.11), lambda r: bounded(r, -49.6, 89.8))


def hx676_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, 0.11), lambda r: bounded(r, -34.6, 104.5))


def tx206_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, 0.22), lambda r: bounded(r, -44.6, 108.9))


def ax370_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0062), lambda r: shifted(r, -0.57), lambda r: bounded(r, -51.1, 88.8))


def ax112_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9893), lambda r: shifted(r, 0.13), lambda r: bounded(r, -53.9, 109.0))


def hx359_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9879), lambda r: shifted(r, -0.49), lambda r: bounded(r, -40.2, 82.7))


def bx529_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9973), lambda r: shifted(r, 0.41), lambda r: bounded(r, -30.7, 83.6))


def tx164_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, -0.45), lambda r: bounded(r, -54.4, 111.5))


def ax651_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, 0.53), lambda r: bounded(r, -28.1, 86.2))


def bx231_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, -0.37), lambda r: bounded(r, -24.1, 103.6))


def wx864_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, -0.0), lambda r: bounded(r, -25.7, 101.0))


def ax47_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, -0.11), lambda r: bounded(r, -50.2, 97.8))


def wx461_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, -0.25), lambda r: bounded(r, -45.4, 108.3))


def wx92_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.11), lambda r: bounded(r, -29.0, 113.3))


def wx865_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.59), lambda r: bounded(r, -24.1, 115.7))


def ax677_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, 0.44), lambda r: bounded(r, -20.6, 96.1))


def tx226_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0064), lambda r: shifted(r, 0.1), lambda r: bounded(r, -49.9, 110.9))


def tx371_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, -0.37), lambda r: bounded(r, -35.1, 89.9))


def px799_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, -0.42), lambda r: bounded(r, -21.4, 84.8))


def bx5_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, -0.36), lambda r: bounded(r, -21.2, 117.6))


def tx255_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, 0.58), lambda r: bounded(r, -49.1, 103.2))


def bx978_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.985), lambda r: shifted(r, -0.56), lambda r: bounded(r, -24.3, 84.6))


def px745_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, -0.13), lambda r: bounded(r, -20.5, 107.3))


def wx130_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, -0.19), lambda r: bounded(r, -43.4, 88.2))


MODELS: dict[str, Adapter] = {
    "cirrus/hx711-r1": hx711_r1,
    "cirrus/tx734-r2": tx734_r2,
    "cirrus/hx877-r3": hx877_r3,
    "cirrus/bx230-r1": bx230_r1,
    "cirrus/tx681-r4": tx681_r4,
    "cirrus/wx475-r4": wx475_r4,
    "cirrus/px105-r2": px105_r2,
    "cirrus/ax352-r3": ax352_r3,
    "cirrus/bx122-r4": bx122_r4,
    "cirrus/tx31-r4": tx31_r4,
    "cirrus/tx191-r1": tx191_r1,
    "cirrus/px307-r4": px307_r4,
    "cirrus/tx486-r2": tx486_r2,
    "cirrus/ax627-r4": ax627_r4,
    "cirrus/ax399-r1": ax399_r1,
    "cirrus/bx82-r3": bx82_r3,
    "cirrus/bx769-r1": bx769_r1,
    "cirrus/bx368-r1": bx368_r1,
    "cirrus/bx14-r3": bx14_r3,
    "cirrus/wx947-r1": wx947_r1,
    "cirrus/wx226-r3": wx226_r3,
    "cirrus/tx189-r2": tx189_r2,
    "cirrus/ax163-r3": ax163_r3,
    "cirrus/ax232-r4": ax232_r4,
    "cirrus/tx427-r1": tx427_r1,
    "cirrus/tx886-r3": tx886_r3,
    "cirrus/ax542-r3": ax542_r3,
    "cirrus/px975-r2": px975_r2,
    "cirrus/bx227-r1": bx227_r1,
    "cirrus/hx805-r4": hx805_r4,
    "cirrus/px338-r2": px338_r2,
    "cirrus/px577-r2": px577_r2,
    "cirrus/bx500-r3": bx500_r3,
    "cirrus/ax486-r1": ax486_r1,
    "cirrus/hx633-r4": hx633_r4,
    "cirrus/px291-r3": px291_r3,
    "cirrus/tx562-r3": tx562_r3,
    "cirrus/hx751-r4": hx751_r4,
    "cirrus/px359-r3": px359_r3,
    "cirrus/ax262-r2": ax262_r2,
    "cirrus/wx122-r1": wx122_r1,
    "cirrus/wx48-r4": wx48_r4,
    "cirrus/hx421-r1": hx421_r1,
    "cirrus/ax572-r2": ax572_r2,
    "cirrus/hx851-r1": hx851_r1,
    "cirrus/wx523-r1": wx523_r1,
    "cirrus/wx943-r2": wx943_r2,
    "cirrus/wx350-r3": wx350_r3,
    "cirrus/ax954-r2": ax954_r2,
    "cirrus/tx754-r1": tx754_r1,
    "cirrus/tx419-r3": tx419_r3,
    "cirrus/px422-r2": px422_r2,
    "cirrus/tx818-r4": tx818_r4,
    "cirrus/wx551-r1": wx551_r1,
    "cirrus/tx690-r3": tx690_r3,
    "cirrus/wx52-r4": wx52_r4,
    "cirrus/tx121-r3": tx121_r3,
    "cirrus/wx629-r2": wx629_r2,
    "cirrus/bx892-r3": bx892_r3,
    "cirrus/px571-r3": px571_r3,
    "cirrus/hx844-r3": hx844_r3,
    "cirrus/hx369-r2": hx369_r2,
    "cirrus/px232-r3": px232_r3,
    "cirrus/ax805-r1": ax805_r1,
    "cirrus/wx423-r4": wx423_r4,
    "cirrus/ax66-r4": ax66_r4,
    "cirrus/wx569-r1": wx569_r1,
    "cirrus/wx39-r3": wx39_r3,
    "cirrus/bx354-r4": bx354_r4,
    "cirrus/wx580-r4": wx580_r4,
    "cirrus/wx332-r3": wx332_r3,
    "cirrus/bx807-r3": bx807_r3,
    "cirrus/hx623-r2": hx623_r2,
    "cirrus/ax134-r1": ax134_r1,
    "cirrus/wx977-r4": wx977_r4,
    "cirrus/px830-r2": px830_r2,
    "cirrus/ax496-r2": ax496_r2,
    "cirrus/ax365-r2": ax365_r2,
    "cirrus/tx754-r3": tx754_r3,
    "cirrus/bx317-r2": bx317_r2,
    "cirrus/bx338-r2": bx338_r2,
    "cirrus/tx607-r1": tx607_r1,
    "cirrus/hx348-r1": hx348_r1,
    "cirrus/hx251-r4": hx251_r4,
    "cirrus/tx586-r2": tx586_r2,
    "cirrus/px90-r1": px90_r1,
    "cirrus/tx152-r2": tx152_r2,
    "cirrus/ax417-r1": ax417_r1,
    "cirrus/ax62-r1": ax62_r1,
    "cirrus/ax382-r4": ax382_r4,
    "cirrus/hx511-r4": hx511_r4,
    "cirrus/bx555-r3": bx555_r3,
    "cirrus/px234-r1": px234_r1,
    "cirrus/ax644-r1": ax644_r1,
    "cirrus/wx355-r1": wx355_r1,
    "cirrus/px426-r3": px426_r3,
    "cirrus/px318-r4": px318_r4,
    "cirrus/tx593-r1": tx593_r1,
    "cirrus/ax696-r2": ax696_r2,
    "cirrus/wx854-r1": wx854_r1,
    "cirrus/ax795-r3": ax795_r3,
    "cirrus/wx751-r3": wx751_r3,
    "cirrus/bx339-r2": bx339_r2,
    "cirrus/tx835-r4": tx835_r4,
    "cirrus/tx773-r4": tx773_r4,
    "cirrus/ax804-r2": ax804_r2,
    "cirrus/wx312-r2": wx312_r2,
    "cirrus/tx651-r2": tx651_r2,
    "cirrus/bx702-r4": bx702_r4,
    "cirrus/bx17-r2": bx17_r2,
    "cirrus/tx945-r1": tx945_r1,
    "cirrus/ax32-r4": ax32_r4,
    "cirrus/bx27-r4": bx27_r4,
    "cirrus/hx366-r2": hx366_r2,
    "cirrus/px266-r3": px266_r3,
    "cirrus/px94-r4": px94_r4,
    "cirrus/bx639-r2": bx639_r2,
    "cirrus/px952-r4": px952_r4,
    "cirrus/tx424-r1": tx424_r1,
    "cirrus/px342-r2": px342_r2,
    "cirrus/tx363-r2": tx363_r2,
    "cirrus/bx761-r1": bx761_r1,
    "cirrus/hx656-r1": hx656_r1,
    "cirrus/bx137-r1": bx137_r1,
    "cirrus/px140-r3": px140_r3,
    "cirrus/ax358-r1": ax358_r1,
    "cirrus/hx500-r2": hx500_r2,
    "cirrus/tx307-r1": tx307_r1,
    "cirrus/bx686-r1": bx686_r1,
    "cirrus/hx659-r2": hx659_r2,
    "cirrus/tx128-r1": tx128_r1,
    "cirrus/hx919-r2": hx919_r2,
    "cirrus/tx987-r1": tx987_r1,
    "cirrus/bx400-r2": bx400_r2,
    "cirrus/ax654-r4": ax654_r4,
    "cirrus/px927-r4": px927_r4,
    "cirrus/tx334-r1": tx334_r1,
    "cirrus/tx638-r4": tx638_r4,
    "cirrus/tx538-r1": tx538_r1,
    "cirrus/ax492-r4": ax492_r4,
    "cirrus/ax797-r1": ax797_r1,
    "cirrus/bx642-r3": bx642_r3,
    "cirrus/wx208-r1": wx208_r1,
    "cirrus/hx649-r2": hx649_r2,
    "cirrus/ax858-r1": ax858_r1,
    "cirrus/hx395-r4": hx395_r4,
    "cirrus/tx791-r4": tx791_r4,
    "cirrus/ax884-r3": ax884_r3,
    "cirrus/hx725-r2": hx725_r2,
    "cirrus/bx171-r2": bx171_r2,
    "cirrus/tx920-r1": tx920_r1,
    "cirrus/wx124-r2": wx124_r2,
    "cirrus/tx675-r1": tx675_r1,
    "cirrus/px332-r1": px332_r1,
    "cirrus/tx407-r4": tx407_r4,
    "cirrus/wx75-r1": wx75_r1,
    "cirrus/hx306-r2": hx306_r2,
    "cirrus/bx72-r4": bx72_r4,
    "cirrus/bx93-r1": bx93_r1,
    "cirrus/ax484-r4": ax484_r4,
    "cirrus/wx228-r3": wx228_r3,
    "cirrus/px313-r2": px313_r2,
    "cirrus/ax217-r2": ax217_r2,
    "cirrus/ax185-r1": ax185_r1,
    "cirrus/px857-r1": px857_r1,
    "cirrus/wx422-r3": wx422_r3,
    "cirrus/wx41-r3": wx41_r3,
    "cirrus/px188-r4": px188_r4,
    "cirrus/bx672-r2": bx672_r2,
    "cirrus/tx466-r1": tx466_r1,
    "cirrus/px560-r4": px560_r4,
    "cirrus/ax164-r2": ax164_r2,
    "cirrus/tx215-r3": tx215_r3,
    "cirrus/bx854-r2": bx854_r2,
    "cirrus/px647-r4": px647_r4,
    "cirrus/px451-r2": px451_r2,
    "cirrus/tx527-r1": tx527_r1,
    "cirrus/bx940-r3": bx940_r3,
    "cirrus/bx954-r1": bx954_r1,
    "cirrus/wx332-r2": wx332_r2,
    "cirrus/tx189-r4": tx189_r4,
    "cirrus/bx743-r2": bx743_r2,
    "cirrus/tx681-r3": tx681_r3,
    "cirrus/wx574-r2": wx574_r2,
    "cirrus/ax703-r2": ax703_r2,
    "cirrus/tx786-r4": tx786_r4,
    "cirrus/tx757-r3": tx757_r3,
    "cirrus/bx39-r4": bx39_r4,
    "cirrus/bx561-r2": bx561_r2,
    "cirrus/ax512-r1": ax512_r1,
    "cirrus/wx194-r3": wx194_r3,
    "cirrus/px842-r2": px842_r2,
    "cirrus/wx992-r4": wx992_r4,
    "cirrus/ax884-r2": ax884_r2,
    "cirrus/bx698-r1": bx698_r1,
    "cirrus/ax446-r1": ax446_r1,
    "cirrus/wx553-r3": wx553_r3,
    "cirrus/wx538-r3": wx538_r3,
    "cirrus/hx404-r4": hx404_r4,
    "cirrus/px381-r4": px381_r4,
    "cirrus/hx549-r3": hx549_r3,
    "cirrus/px707-r2": px707_r2,
    "cirrus/tx602-r2": tx602_r2,
    "cirrus/ax71-r4": ax71_r4,
    "cirrus/bx947-r1": bx947_r1,
    "cirrus/wx958-r2": wx958_r2,
    "cirrus/tx138-r3": tx138_r3,
    "cirrus/bx368-r4": bx368_r4,
    "cirrus/wx494-r2": wx494_r2,
    "cirrus/hx115-r2": hx115_r2,
    "cirrus/px443-r3": px443_r3,
    "cirrus/bx10-r3": bx10_r3,
    "cirrus/ax828-r3": ax828_r3,
    "cirrus/hx720-r1": hx720_r1,
    "cirrus/hx80-r4": hx80_r4,
    "cirrus/tx41-r2": tx41_r2,
    "cirrus/ax853-r2": ax853_r2,
    "cirrus/hx468-r4": hx468_r4,
    "cirrus/hx929-r1": hx929_r1,
    "cirrus/ax155-r3": ax155_r3,
    "cirrus/tx508-r4": tx508_r4,
    "cirrus/tx586-r3": tx586_r3,
    "cirrus/ax807-r4": ax807_r4,
    "cirrus/bx462-r4": bx462_r4,
    "cirrus/wx265-r3": wx265_r3,
    "cirrus/bx247-r4": bx247_r4,
    "cirrus/bx439-r3": bx439_r3,
    "cirrus/tx249-r4": tx249_r4,
    "cirrus/tx753-r1": tx753_r1,
    "cirrus/ax765-r3": ax765_r3,
    "cirrus/ax137-r1": ax137_r1,
    "cirrus/px639-r3": px639_r3,
    "cirrus/hx445-r2": hx445_r2,
    "cirrus/bx100-r3": bx100_r3,
    "cirrus/px865-r4": px865_r4,
    "cirrus/bx581-r3": bx581_r3,
    "cirrus/bx652-r2": bx652_r2,
    "cirrus/bx357-r4": bx357_r4,
    "cirrus/hx357-r3": hx357_r3,
    "cirrus/hx764-r1": hx764_r1,
    "cirrus/bx538-r2": bx538_r2,
    "cirrus/px789-r2": px789_r2,
    "cirrus/bx24-r2": bx24_r2,
    "cirrus/tx846-r2": tx846_r2,
    "cirrus/hx785-r4": hx785_r4,
    "cirrus/hx505-r4": hx505_r4,
    "cirrus/tx855-r1": tx855_r1,
    "cirrus/hx466-r3": hx466_r3,
    "cirrus/wx382-r2": wx382_r2,
    "cirrus/hx149-r2": hx149_r2,
    "cirrus/ax768-r1": ax768_r1,
    "cirrus/ax482-r2": ax482_r2,
    "cirrus/hx648-r1": hx648_r1,
    "cirrus/ax662-r4": ax662_r4,
    "cirrus/px827-r4": px827_r4,
    "cirrus/wx894-r3": wx894_r3,
    "cirrus/px276-r1": px276_r1,
    "cirrus/ax195-r4": ax195_r4,
    "cirrus/wx36-r1": wx36_r1,
    "cirrus/ax620-r1": ax620_r1,
    "cirrus/ax454-r2": ax454_r2,
    "cirrus/px432-r1": px432_r1,
    "cirrus/hx42-r4": hx42_r4,
    "cirrus/ax880-r4": ax880_r4,
    "cirrus/px998-r1": px998_r1,
    "cirrus/tx264-r1": tx264_r1,
    "cirrus/bx8-r2": bx8_r2,
    "cirrus/wx362-r3": wx362_r3,
    "cirrus/ax29-r1": ax29_r1,
    "cirrus/ax331-r3": ax331_r3,
    "cirrus/px523-r4": px523_r4,
    "cirrus/px787-r4": px787_r4,
    "cirrus/bx346-r3": bx346_r3,
    "cirrus/bx951-r4": bx951_r4,
    "cirrus/tx379-r2": tx379_r2,
    "cirrus/px972-r1": px972_r1,
    "cirrus/tx995-r3": tx995_r3,
    "cirrus/wx325-r1": wx325_r1,
    "cirrus/px608-r1": px608_r1,
    "cirrus/ax693-r4": ax693_r4,
    "cirrus/px532-r1": px532_r1,
    "cirrus/tx379-r4": tx379_r4,
    "cirrus/hx286-r2": hx286_r2,
    "cirrus/ax297-r2": ax297_r2,
    "cirrus/ax712-r4": ax712_r4,
    "cirrus/bx438-r2": bx438_r2,
    "cirrus/bx705-r3": bx705_r3,
    "cirrus/wx688-r3": wx688_r3,
    "cirrus/px112-r4": px112_r4,
    "cirrus/px928-r3": px928_r3,
    "cirrus/ax573-r4": ax573_r4,
    "cirrus/wx49-r4": wx49_r4,
    "cirrus/hx88-r2": hx88_r2,
    "cirrus/tx576-r1": tx576_r1,
    "cirrus/bx908-r4": bx908_r4,
    "cirrus/px388-r2": px388_r2,
    "cirrus/bx840-r2": bx840_r2,
    "cirrus/px109-r4": px109_r4,
    "cirrus/tx664-r3": tx664_r3,
    "cirrus/px405-r4": px405_r4,
    "cirrus/px342-r1": px342_r1,
    "cirrus/tx217-r1": tx217_r1,
    "cirrus/hx652-r1": hx652_r1,
    "cirrus/ax911-r4": ax911_r4,
    "cirrus/hx915-r4": hx915_r4,
    "cirrus/bx625-r4": bx625_r4,
    "cirrus/hx267-r2": hx267_r2,
    "cirrus/wx149-r1": wx149_r1,
    "cirrus/px295-r4": px295_r4,
    "cirrus/tx968-r1": tx968_r1,
    "cirrus/bx545-r4": bx545_r4,
    "cirrus/ax187-r1": ax187_r1,
    "cirrus/tx884-r1": tx884_r1,
    "cirrus/tx492-r4": tx492_r4,
    "cirrus/ax14-r3": ax14_r3,
    "cirrus/tx359-r3": tx359_r3,
    "cirrus/hx201-r1": hx201_r1,
    "cirrus/ax609-r2": ax609_r2,
    "cirrus/ax147-r4": ax147_r4,
    "cirrus/bx58-r2": bx58_r2,
    "cirrus/wx218-r4": wx218_r4,
    "cirrus/px991-r3": px991_r3,
    "cirrus/bx29-r2": bx29_r2,
    "cirrus/px511-r3": px511_r3,
    "cirrus/wx677-r4": wx677_r4,
    "cirrus/hx607-r1": hx607_r1,
    "cirrus/bx642-r1": bx642_r1,
    "cirrus/wx107-r4": wx107_r4,
    "cirrus/px961-r2": px961_r2,
    "cirrus/bx373-r1": bx373_r1,
    "cirrus/px784-r4": px784_r4,
    "cirrus/px123-r4": px123_r4,
    "cirrus/bx42-r1": bx42_r1,
    "cirrus/tx865-r3": tx865_r3,
    "cirrus/wx38-r3": wx38_r3,
    "cirrus/hx42-r3": hx42_r3,
    "cirrus/bx184-r4": bx184_r4,
    "cirrus/wx393-r1": wx393_r1,
    "cirrus/px822-r4": px822_r4,
    "cirrus/ax90-r3": ax90_r3,
    "cirrus/px19-r3": px19_r3,
    "cirrus/px402-r3": px402_r3,
    "cirrus/px268-r2": px268_r2,
    "cirrus/wx661-r1": wx661_r1,
    "cirrus/bx476-r1": bx476_r1,
    "cirrus/ax705-r4": ax705_r4,
    "cirrus/ax42-r2": ax42_r2,
    "cirrus/tx575-r4": tx575_r4,
    "cirrus/tx504-r3": tx504_r3,
    "cirrus/tx486-r1": tx486_r1,
    "cirrus/tx227-r2": tx227_r2,
    "cirrus/hx544-r1": hx544_r1,
    "cirrus/wx170-r1": wx170_r1,
    "cirrus/hx595-r1": hx595_r1,
    "cirrus/tx803-r4": tx803_r4,
    "cirrus/tx580-r3": tx580_r3,
    "cirrus/hx818-r4": hx818_r4,
    "cirrus/px142-r1": px142_r1,
    "cirrus/wx119-r1": wx119_r1,
    "cirrus/tx439-r4": tx439_r4,
    "cirrus/px952-r2": px952_r2,
    "cirrus/wx183-r1": wx183_r1,
    "cirrus/wx394-r3": wx394_r3,
    "cirrus/wx524-r1": wx524_r1,
    "cirrus/bx474-r1": bx474_r1,
    "cirrus/hx282-r4": hx282_r4,
    "cirrus/tx477-r2": tx477_r2,
    "cirrus/ax395-r3": ax395_r3,
    "cirrus/ax59-r1": ax59_r1,
    "cirrus/ax941-r3": ax941_r3,
    "cirrus/px198-r2": px198_r2,
    "cirrus/ax347-r1": ax347_r1,
    "cirrus/ax516-r1": ax516_r1,
    "cirrus/hx804-r4": hx804_r4,
    "cirrus/tx536-r1": tx536_r1,
    "cirrus/bx105-r4": bx105_r4,
    "cirrus/px642-r1": px642_r1,
    "cirrus/wx616-r3": wx616_r3,
    "cirrus/ax925-r4": ax925_r4,
    "cirrus/bx249-r4": bx249_r4,
    "cirrus/px133-r3": px133_r3,
    "cirrus/hx687-r1": hx687_r1,
    "cirrus/bx199-r2": bx199_r2,
    "cirrus/tx985-r4": tx985_r4,
    "cirrus/ax157-r3": ax157_r3,
    "cirrus/ax838-r4": ax838_r4,
    "cirrus/wx542-r4": wx542_r4,
    "cirrus/bx418-r2": bx418_r2,
    "cirrus/bx970-r2": bx970_r2,
    "cirrus/bx753-r4": bx753_r4,
    "cirrus/tx203-r1": tx203_r1,
    "cirrus/ax312-r1": ax312_r1,
    "cirrus/ax861-r3": ax861_r3,
    "cirrus/tx441-r4": tx441_r4,
    "cirrus/wx621-r2": wx621_r2,
    "cirrus/ax213-r4": ax213_r4,
    "cirrus/px215-r4": px215_r4,
    "cirrus/tx209-r2": tx209_r2,
    "cirrus/ax254-r1": ax254_r1,
    "cirrus/tx402-r2": tx402_r2,
    "cirrus/hx174-r4": hx174_r4,
    "cirrus/bx560-r1": bx560_r1,
    "cirrus/px572-r4": px572_r4,
    "cirrus/hx400-r3": hx400_r3,
    "cirrus/wx302-r2": wx302_r2,
    "cirrus/wx462-r1": wx462_r1,
    "cirrus/hx515-r4": hx515_r4,
    "cirrus/tx350-r4": tx350_r4,
    "cirrus/wx800-r3": wx800_r3,
    "cirrus/bx601-r3": bx601_r3,
    "cirrus/ax703-r1": ax703_r1,
    "cirrus/wx644-r3": wx644_r3,
    "cirrus/wx975-r3": wx975_r3,
    "cirrus/hx65-r3": hx65_r3,
    "cirrus/wx334-r3": wx334_r3,
    "cirrus/px844-r4": px844_r4,
    "cirrus/wx741-r1": wx741_r1,
    "cirrus/wx579-r1": wx579_r1,
    "cirrus/hx304-r1": hx304_r1,
    "cirrus/bx506-r4": bx506_r4,
    "cirrus/hx551-r3": hx551_r3,
    "cirrus/ax152-r4": ax152_r4,
    "cirrus/ax779-r2": ax779_r2,
    "cirrus/wx306-r1": wx306_r1,
    "cirrus/bx502-r3": bx502_r3,
    "cirrus/px529-r2": px529_r2,
    "cirrus/tx50-r4": tx50_r4,
    "cirrus/tx678-r4": tx678_r4,
    "cirrus/tx970-r1": tx970_r1,
    "cirrus/tx756-r2": tx756_r2,
    "cirrus/hx977-r4": hx977_r4,
    "cirrus/bx738-r3": bx738_r3,
    "cirrus/hx133-r4": hx133_r4,
    "cirrus/bx460-r2": bx460_r2,
    "cirrus/px671-r4": px671_r4,
    "cirrus/hx507-r1": hx507_r1,
    "cirrus/hx499-r4": hx499_r4,
    "cirrus/ax283-r3": ax283_r3,
    "cirrus/ax654-r3": ax654_r3,
    "cirrus/wx746-r2": wx746_r2,
    "cirrus/tx460-r3": tx460_r3,
    "cirrus/ax986-r1": ax986_r1,
    "cirrus/ax729-r1": ax729_r1,
    "cirrus/hx696-r3": hx696_r3,
    "cirrus/hx254-r1": hx254_r1,
    "cirrus/tx807-r3": tx807_r3,
    "cirrus/px625-r1": px625_r1,
    "cirrus/bx921-r1": bx921_r1,
    "cirrus/px243-r2": px243_r2,
    "cirrus/bx554-r2": bx554_r2,
    "cirrus/ax692-r2": ax692_r2,
    "cirrus/wx550-r4": wx550_r4,
    "cirrus/wx142-r4": wx142_r4,
    "cirrus/bx666-r3": bx666_r3,
    "cirrus/px104-r3": px104_r3,
    "cirrus/tx997-r1": tx997_r1,
    "cirrus/tx771-r3": tx771_r3,
    "cirrus/tx504-r4": tx504_r4,
    "cirrus/tx71-r1": tx71_r1,
    "cirrus/wx358-r4": wx358_r4,
    "cirrus/bx493-r1": bx493_r1,
    "cirrus/bx146-r1": bx146_r1,
    "cirrus/ax603-r1": ax603_r1,
    "cirrus/wx380-r2": wx380_r2,
    "cirrus/ax51-r2": ax51_r2,
    "cirrus/hx75-r3": hx75_r3,
    "cirrus/bx813-r3": bx813_r3,
    "cirrus/hx406-r2": hx406_r2,
    "cirrus/hx642-r3": hx642_r3,
    "cirrus/ax357-r2": ax357_r2,
    "cirrus/px893-r1": px893_r1,
    "cirrus/px563-r3": px563_r3,
    "cirrus/px985-r2": px985_r2,
    "cirrus/px722-r1": px722_r1,
    "cirrus/ax28-r1": ax28_r1,
    "cirrus/hx302-r3": hx302_r3,
    "cirrus/px357-r1": px357_r1,
    "cirrus/ax687-r3": ax687_r3,
    "cirrus/wx901-r4": wx901_r4,
    "cirrus/wx979-r1": wx979_r1,
    "cirrus/px202-r4": px202_r4,
    "cirrus/wx543-r1": wx543_r1,
    "cirrus/bx119-r1": bx119_r1,
    "cirrus/bx739-r4": bx739_r4,
    "cirrus/bx554-r4": bx554_r4,
    "cirrus/wx662-r2": wx662_r2,
    "cirrus/tx849-r3": tx849_r3,
    "cirrus/hx549-r1": hx549_r1,
    "cirrus/tx950-r1": tx950_r1,
    "cirrus/tx358-r2": tx358_r2,
    "cirrus/wx506-r2": wx506_r2,
    "cirrus/ax844-r4": ax844_r4,
    "cirrus/tx364-r2": tx364_r2,
    "cirrus/wx786-r2": wx786_r2,
    "cirrus/hx955-r3": hx955_r3,
    "cirrus/tx96-r4": tx96_r4,
    "cirrus/hx77-r4": hx77_r4,
    "cirrus/ax850-r1": ax850_r1,
    "cirrus/hx973-r1": hx973_r1,
    "cirrus/ax954-r3": ax954_r3,
    "cirrus/ax233-r4": ax233_r4,
    "cirrus/ax407-r3": ax407_r3,
    "cirrus/wx161-r2": wx161_r2,
    "cirrus/px463-r3": px463_r3,
    "cirrus/wx933-r1": wx933_r1,
    "cirrus/ax491-r2": ax491_r2,
    "cirrus/bx699-r3": bx699_r3,
    "cirrus/wx142-r3": wx142_r3,
    "cirrus/ax444-r4": ax444_r4,
    "cirrus/px733-r4": px733_r4,
    "cirrus/bx659-r3": bx659_r3,
    "cirrus/ax928-r2": ax928_r2,
    "cirrus/bx41-r4": bx41_r4,
    "cirrus/wx455-r4": wx455_r4,
    "cirrus/wx673-r3": wx673_r3,
    "cirrus/tx937-r4": tx937_r4,
    "cirrus/wx968-r1": wx968_r1,
    "cirrus/tx400-r3": tx400_r3,
    "cirrus/wx961-r1": wx961_r1,
    "cirrus/hx937-r4": hx937_r4,
    "cirrus/hx603-r1": hx603_r1,
    "cirrus/px687-r1": px687_r1,
    "cirrus/wx469-r4": wx469_r4,
    "cirrus/ax629-r2": ax629_r2,
    "cirrus/wx258-r2": wx258_r2,
    "cirrus/bx912-r3": bx912_r3,
    "cirrus/bx323-r2": bx323_r2,
    "cirrus/bx284-r1": bx284_r1,
    "cirrus/bx395-r1": bx395_r1,
    "cirrus/ax45-r1": ax45_r1,
    "cirrus/ax16-r2": ax16_r2,
    "cirrus/tx965-r4": tx965_r4,
    "cirrus/px554-r4": px554_r4,
    "cirrus/hx711-r2": hx711_r2,
    "cirrus/ax5-r1": ax5_r1,
    "cirrus/ax903-r2": ax903_r2,
    "cirrus/px12-r4": px12_r4,
    "cirrus/bx869-r3": bx869_r3,
    "cirrus/tx603-r3": tx603_r3,
    "cirrus/ax546-r3": ax546_r3,
    "cirrus/ax332-r1": ax332_r1,
    "cirrus/bx186-r1": bx186_r1,
    "cirrus/ax44-r2": ax44_r2,
    "cirrus/ax154-r3": ax154_r3,
    "cirrus/wx11-r1": wx11_r1,
    "cirrus/tx922-r2": tx922_r2,
    "cirrus/wx136-r2": wx136_r2,
    "cirrus/hx73-r3": hx73_r3,
    "cirrus/ax789-r1": ax789_r1,
    "cirrus/ax807-r1": ax807_r1,
    "cirrus/ax169-r2": ax169_r2,
    "cirrus/tx943-r1": tx943_r1,
    "cirrus/px385-r2": px385_r2,
    "cirrus/tx372-r4": tx372_r4,
    "cirrus/wx669-r4": wx669_r4,
    "cirrus/tx291-r4": tx291_r4,
    "cirrus/px441-r1": px441_r1,
    "cirrus/hx479-r2": hx479_r2,
    "cirrus/px224-r4": px224_r4,
    "cirrus/px847-r3": px847_r3,
    "cirrus/wx444-r3": wx444_r3,
    "cirrus/bx227-r2": bx227_r2,
    "cirrus/ax130-r3": ax130_r3,
    "cirrus/tx813-r3": tx813_r3,
    "cirrus/px636-r1": px636_r1,
    "cirrus/px515-r4": px515_r4,
    "cirrus/bx851-r3": bx851_r3,
    "cirrus/hx509-r2": hx509_r2,
    "cirrus/wx279-r4": wx279_r4,
    "cirrus/px839-r4": px839_r4,
    "cirrus/tx239-r3": tx239_r3,
    "cirrus/tx722-r3": tx722_r3,
    "cirrus/bx952-r4": bx952_r4,
    "cirrus/px715-r2": px715_r2,
    "cirrus/px731-r4": px731_r4,
    "cirrus/tx530-r3": tx530_r3,
    "cirrus/px819-r1": px819_r1,
    "cirrus/wx936-r3": wx936_r3,
    "cirrus/px127-r4": px127_r4,
    "cirrus/bx434-r4": bx434_r4,
    "cirrus/ax971-r1": ax971_r1,
    "cirrus/tx295-r4": tx295_r4,
    "cirrus/px774-r2": px774_r2,
    "cirrus/bx940-r4": bx940_r4,
    "cirrus/ax944-r1": ax944_r1,
    "cirrus/px273-r4": px273_r4,
    "cirrus/ax726-r2": ax726_r2,
    "cirrus/px860-r4": px860_r4,
    "cirrus/ax440-r4": ax440_r4,
    "cirrus/bx113-r2": bx113_r2,
    "cirrus/wx303-r3": wx303_r3,
    "cirrus/wx381-r2": wx381_r2,
    "cirrus/wx47-r4": wx47_r4,
    "cirrus/px190-r3": px190_r3,
    "cirrus/wx491-r3": wx491_r3,
    "cirrus/px32-r3": px32_r3,
    "cirrus/wx837-r2": wx837_r2,
    "cirrus/bx714-r4": bx714_r4,
    "cirrus/bx181-r2": bx181_r2,
    "cirrus/bx329-r3": bx329_r3,
    "cirrus/hx766-r2": hx766_r2,
    "cirrus/bx935-r3": bx935_r3,
    "cirrus/wx692-r3": wx692_r3,
    "cirrus/bx283-r4": bx283_r4,
    "cirrus/px604-r3": px604_r3,
    "cirrus/wx831-r2": wx831_r2,
    "cirrus/tx161-r1": tx161_r1,
    "cirrus/ax728-r4": ax728_r4,
    "cirrus/wx573-r4": wx573_r4,
    "cirrus/wx445-r3": wx445_r3,
    "cirrus/ax15-r3": ax15_r3,
    "cirrus/tx4-r2": tx4_r2,
    "cirrus/bx564-r2": bx564_r2,
    "cirrus/hx924-r4": hx924_r4,
    "cirrus/ax980-r2": ax980_r2,
    "cirrus/ax829-r2": ax829_r2,
    "cirrus/hx997-r2": hx997_r2,
    "cirrus/hx676-r4": hx676_r4,
    "cirrus/tx206-r1": tx206_r1,
    "cirrus/ax370-r4": ax370_r4,
    "cirrus/ax112-r4": ax112_r4,
    "cirrus/hx359-r1": hx359_r1,
    "cirrus/bx529-r3": bx529_r3,
    "cirrus/tx164-r4": tx164_r4,
    "cirrus/ax651-r1": ax651_r1,
    "cirrus/bx231-r4": bx231_r4,
    "cirrus/wx864-r3": wx864_r3,
    "cirrus/ax47-r1": ax47_r1,
    "cirrus/wx461-r4": wx461_r4,
    "cirrus/wx92-r3": wx92_r3,
    "cirrus/wx865-r4": wx865_r4,
    "cirrus/ax677-r2": ax677_r2,
    "cirrus/tx226-r2": tx226_r2,
    "cirrus/tx371-r2": tx371_r2,
    "cirrus/px799-r4": px799_r4,
    "cirrus/bx5-r4": bx5_r4,
    "cirrus/tx255-r4": tx255_r4,
    "cirrus/bx978-r2": bx978_r2,
    "cirrus/px745-r1": px745_r1,
    "cirrus/wx130-r2": wx130_r2,
}
