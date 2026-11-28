"""Calibration adapters for Echo sensors.

Each adapter applies the vendor's gain and offset, then clamps the value to the range the
sensor is specified for. Models are looked up by ``"echo/<model>"``.
"""
from __future__ import annotations

from ...core import pipe
from ...models import Reading
from ..helpers import Adapter, bounded, scaled, shifted


def ax43_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, 0.29), lambda r: bounded(r, -25.3, 103.3))


def wx620_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, -0.59), lambda r: bounded(r, -41.7, 93.9))


def tx629_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, 0.31), lambda r: bounded(r, -38.1, 104.3))


def bx529_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, -0.24), lambda r: bounded(r, -38.5, 86.6))


def ax249_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, -0.16), lambda r: bounded(r, -23.8, 117.5))


def bx954_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.3), lambda r: bounded(r, -32.9, 91.1))


def tx711_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, -0.06), lambda r: bounded(r, -50.0, 109.1))


def px979_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.49), lambda r: bounded(r, -58.0, 80.8))


def wx656_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, -0.47), lambda r: bounded(r, -40.6, 96.9))


def bx128_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, -0.5), lambda r: bounded(r, -32.9, 85.0))


def ax241_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, -0.36), lambda r: bounded(r, -33.4, 97.3))


def ax248_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, -0.02), lambda r: bounded(r, -21.2, 98.8))


def bx243_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, -0.32), lambda r: bounded(r, -50.8, 101.8))


def wx81_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, -0.22), lambda r: bounded(r, -47.6, 85.5))


def px311_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, 0.52), lambda r: bounded(r, -47.2, 115.4))


def bx995_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9984), lambda r: shifted(r, 0.09), lambda r: bounded(r, -52.3, 88.7))


def bx278_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, 0.58), lambda r: bounded(r, -37.9, 110.4))


def ax761_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, -0.46), lambda r: bounded(r, -39.0, 114.1))


def px652_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, 0.53), lambda r: bounded(r, -50.6, 100.5))


def wx162_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, -0.24), lambda r: bounded(r, -57.2, 87.9))


def wx25_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, 0.1), lambda r: bounded(r, -54.9, 103.2))


def bx368_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, 0.15), lambda r: bounded(r, -34.1, 106.5))


def hx516_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9897), lambda r: shifted(r, 0.39), lambda r: bounded(r, -52.6, 96.5))


def px471_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0036), lambda r: shifted(r, 0.29), lambda r: bounded(r, -39.6, 80.3))


def bx876_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, -0.23), lambda r: bounded(r, -56.5, 105.7))


def px348_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.15), lambda r: bounded(r, -42.8, 115.2))


def tx490_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, 0.22), lambda r: bounded(r, -32.6, 86.0))


def wx709_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, 0.4), lambda r: bounded(r, -46.0, 109.6))


def px919_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, 0.21), lambda r: bounded(r, -24.3, 95.9))


def ax573_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, 0.35), lambda r: bounded(r, -46.8, 97.9))


def tx238_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, -0.01), lambda r: bounded(r, -22.1, 108.4))


def bx148_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, -0.14), lambda r: bounded(r, -27.6, 90.3))


def px523_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, -0.01), lambda r: bounded(r, -46.9, 101.4))


def px32_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, -0.22), lambda r: bounded(r, -57.6, 113.9))


def ax47_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, -0.31), lambda r: bounded(r, -38.2, 107.3))


def bx79_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, -0.52), lambda r: bounded(r, -34.8, 89.3))


def tx756_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, 0.44), lambda r: bounded(r, -32.0, 105.5))


def bx798_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, 0.1), lambda r: bounded(r, -33.6, 88.4))


def wx850_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, 0.28), lambda r: bounded(r, -35.6, 114.8))


def px99_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, -0.16), lambda r: bounded(r, -38.8, 84.0))


def hx584_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9915), lambda r: shifted(r, 0.5), lambda r: bounded(r, -29.3, 109.9))


def ax594_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, -0.16), lambda r: bounded(r, -46.3, 82.2))


def bx470_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, 0.17), lambda r: bounded(r, -42.8, 118.5))


def wx909_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.24), lambda r: bounded(r, -20.3, 108.1))


def bx176_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, -0.42), lambda r: bounded(r, -47.4, 108.6))


def hx350_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, -0.14), lambda r: bounded(r, -41.0, 83.7))


def wx85_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, 0.47), lambda r: bounded(r, -32.3, 101.1))


def bx737_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.35), lambda r: bounded(r, -21.8, 118.7))


def hx238_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, 0.12), lambda r: bounded(r, -57.4, 81.0))


def bx134_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, -0.02), lambda r: bounded(r, -36.4, 115.9))


def tx212_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, 0.42), lambda r: bounded(r, -51.9, 84.6))


def bx122_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.21), lambda r: bounded(r, -56.0, 91.9))


def ax44_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, -0.44), lambda r: bounded(r, -36.6, 90.2))


def bx18_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9928), lambda r: shifted(r, 0.6), lambda r: bounded(r, -42.9, 101.7))


def ax460_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, 0.1), lambda r: bounded(r, -56.4, 81.6))


def ax654_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, 0.12), lambda r: bounded(r, -39.0, 89.5))


def wx468_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, 0.27), lambda r: bounded(r, -56.8, 107.8))


def px614_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, -0.56), lambda r: bounded(r, -28.7, 106.2))


def hx434_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0047), lambda r: shifted(r, -0.16), lambda r: bounded(r, -32.8, 115.0))


def hx403_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, 0.53), lambda r: bounded(r, -52.0, 81.6))


def ax363_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, -0.33), lambda r: bounded(r, -59.3, 83.5))


def tx195_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, 0.38), lambda r: bounded(r, -52.6, 90.7))


def px397_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, 0.53), lambda r: bounded(r, -34.3, 103.1))


def wx28_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.56), lambda r: bounded(r, -24.1, 97.0))


def wx886_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, -0.24), lambda r: bounded(r, -26.6, 85.0))


def tx376_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, -0.48), lambda r: bounded(r, -56.7, 116.1))


def bx363_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, -0.21), lambda r: bounded(r, -21.6, 102.1))


def bx372_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.994), lambda r: shifted(r, 0.13), lambda r: bounded(r, -53.6, 104.2))


def bx670_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, -0.32), lambda r: bounded(r, -37.2, 114.4))


def ax202_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, -0.27), lambda r: bounded(r, -29.7, 120.0))


def bx258_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.31), lambda r: bounded(r, -52.9, 92.7))


def px739_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, 0.36), lambda r: bounded(r, -46.2, 91.9))


def px979_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, -0.54), lambda r: bounded(r, -57.5, 99.9))


def ax758_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, -0.38), lambda r: bounded(r, -57.7, 98.0))


def hx884_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, -0.42), lambda r: bounded(r, -53.6, 93.6))


def tx278_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, 0.15), lambda r: bounded(r, -42.5, 91.1))


def bx981_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, -0.3), lambda r: bounded(r, -30.7, 81.2))


def wx215_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, 0.48), lambda r: bounded(r, -30.0, 113.9))


def tx217_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, -0.43), lambda r: bounded(r, -39.8, 87.7))


def bx397_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.25), lambda r: bounded(r, -38.1, 112.0))


def px277_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, 0.21), lambda r: bounded(r, -39.9, 91.3))


def hx342_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, 0.29), lambda r: bounded(r, -20.6, 87.7))


def px618_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, -0.26), lambda r: bounded(r, -40.8, 110.6))


def bx569_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.53), lambda r: bounded(r, -31.4, 115.8))


def ax443_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, -0.21), lambda r: bounded(r, -50.1, 87.4))


def hx560_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, 0.06), lambda r: bounded(r, -33.4, 86.5))


def hx449_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, -0.47), lambda r: bounded(r, -22.2, 100.7))


def bx383_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, 0.01), lambda r: bounded(r, -26.3, 95.3))


def tx762_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, -0.55), lambda r: bounded(r, -28.6, 82.7))


def wx714_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0062), lambda r: shifted(r, 0.05), lambda r: bounded(r, -56.7, 84.2))


def px407_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, 0.17), lambda r: bounded(r, -39.4, 92.9))


def hx108_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, 0.04), lambda r: bounded(r, -38.2, 108.6))


def hx632_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, 0.47), lambda r: bounded(r, -43.3, 93.6))


def hx465_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0113), lambda r: shifted(r, 0.24), lambda r: bounded(r, -22.9, 103.2))


def tx419_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, -0.4), lambda r: bounded(r, -40.9, 83.7))


def wx567_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, -0.5), lambda r: bounded(r, -24.5, 93.0))


def wx885_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, -0.13), lambda r: bounded(r, -40.3, 99.4))


def tx546_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, 0.58), lambda r: bounded(r, -44.8, 102.7))


def bx663_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, -0.55), lambda r: bounded(r, -43.0, 81.3))


def bx576_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, -0.6), lambda r: bounded(r, -57.6, 103.7))


def hx782_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, -0.08), lambda r: bounded(r, -31.2, 100.4))


def ax138_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, -0.5), lambda r: bounded(r, -27.7, 87.2))


def tx254_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, -0.53), lambda r: bounded(r, -47.5, 100.3))


def tx660_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.21), lambda r: bounded(r, -57.0, 82.1))


def tx358_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.32), lambda r: bounded(r, -49.7, 107.0))


def wx278_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, -0.41), lambda r: bounded(r, -21.1, 86.3))


def wx646_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, 0.31), lambda r: bounded(r, -45.9, 91.0))


def ax707_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, -0.45), lambda r: bounded(r, -25.6, 113.6))


def px931_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, 0.59), lambda r: bounded(r, -25.7, 116.0))


def ax757_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, 0.36), lambda r: bounded(r, -27.5, 115.5))


def tx912_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, -0.02), lambda r: bounded(r, -37.7, 85.5))


def ax624_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, -0.47), lambda r: bounded(r, -48.7, 101.4))


def px494_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, -0.14), lambda r: bounded(r, -51.7, 98.7))


def wx822_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, 0.45), lambda r: bounded(r, -46.9, 94.0))


def bx476_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, 0.1), lambda r: bounded(r, -52.7, 105.0))


def hx296_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, -0.15), lambda r: bounded(r, -31.2, 100.0))


def wx183_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, 0.24), lambda r: bounded(r, -43.9, 103.0))


def wx879_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.1), lambda r: bounded(r, -23.6, 90.1))


def ax313_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, 0.41), lambda r: bounded(r, -55.7, 111.2))


def hx154_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, 0.34), lambda r: bounded(r, -59.1, 113.0))


def wx383_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.18), lambda r: bounded(r, -50.1, 92.1))


def hx737_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, 0.49), lambda r: bounded(r, -43.8, 114.4))


def px649_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, 0.14), lambda r: bounded(r, -23.6, 82.8))


def bx211_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, 0.57), lambda r: bounded(r, -53.1, 112.3))


def px674_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, 0.58), lambda r: bounded(r, -27.2, 97.0))


def ax737_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, -0.45), lambda r: bounded(r, -57.0, 80.3))


def wx70_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, 0.08), lambda r: bounded(r, -29.1, 111.2))


def ax635_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, -0.56), lambda r: bounded(r, -27.6, 106.0))


def px838_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, -0.36), lambda r: bounded(r, -27.7, 113.7))


def hx155_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, 0.18), lambda r: bounded(r, -21.8, 99.9))


def ax406_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, 0.48), lambda r: bounded(r, -28.1, 92.9))


def px701_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, 0.31), lambda r: bounded(r, -41.1, 113.9))


def ax344_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, -0.26), lambda r: bounded(r, -29.0, 119.7))


def px724_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, 0.2), lambda r: bounded(r, -26.9, 109.8))


def wx445_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, 0.35), lambda r: bounded(r, -45.0, 95.6))


def bx955_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, -0.23), lambda r: bounded(r, -43.8, 95.1))


def bx781_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9984), lambda r: shifted(r, -0.33), lambda r: bounded(r, -49.8, 110.3))


def hx607_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, -0.19), lambda r: bounded(r, -21.1, 83.1))


def wx365_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, 0.44), lambda r: bounded(r, -54.2, 110.4))


def ax797_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, -0.49), lambda r: bounded(r, -43.9, 94.1))


def ax791_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, 0.47), lambda r: bounded(r, -42.8, 86.8))


def ax716_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, -0.52), lambda r: bounded(r, -24.2, 117.2))


def wx39_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, 0.57), lambda r: bounded(r, -40.6, 117.9))


def hx813_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, 0.03), lambda r: bounded(r, -36.6, 81.5))


def px234_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, 0.01), lambda r: bounded(r, -22.7, 103.5))


def bx325_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, 0.54), lambda r: bounded(r, -58.2, 86.7))


def px457_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.26), lambda r: bounded(r, -31.4, 110.3))


def ax883_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, 0.15), lambda r: bounded(r, -58.6, 117.1))


def bx804_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, -0.49), lambda r: bounded(r, -47.3, 118.0))


def bx957_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, 0.38), lambda r: bounded(r, -24.7, 104.3))


def hx549_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, 0.29), lambda r: bounded(r, -41.7, 87.5))


def px814_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, -0.22), lambda r: bounded(r, -28.8, 102.7))


def wx825_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, 0.42), lambda r: bounded(r, -23.4, 98.3))


def tx365_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, 0.5), lambda r: bounded(r, -59.7, 80.1))


def px28_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, -0.42), lambda r: bounded(r, -59.7, 97.9))


def bx390_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, 0.08), lambda r: bounded(r, -27.9, 114.8))


def wx598_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, -0.43), lambda r: bounded(r, -47.8, 103.2))


def bx580_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, 0.05), lambda r: bounded(r, -48.3, 115.3))


def wx911_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.15), lambda r: bounded(r, -33.1, 86.8))


def ax647_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, 0.5), lambda r: bounded(r, -58.9, 100.3))


def bx599_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, -0.49), lambda r: bounded(r, -24.8, 108.4))


def tx681_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, -0.25), lambda r: bounded(r, -22.6, 86.0))


def wx540_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, 0.15), lambda r: bounded(r, -26.3, 112.3))


def px112_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, -0.48), lambda r: bounded(r, -53.2, 90.3))


def tx560_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, -0.29), lambda r: bounded(r, -31.3, 83.0))


def hx834_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, -0.28), lambda r: bounded(r, -31.0, 83.7))


def bx110_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, 0.36), lambda r: bounded(r, -44.6, 95.1))


def px897_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, -0.16), lambda r: bounded(r, -37.5, 106.4))


def bx541_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, 0.53), lambda r: bounded(r, -43.2, 108.1))


def bx828_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, 0.41), lambda r: bounded(r, -40.7, 113.3))


def ax790_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, 0.04), lambda r: bounded(r, -56.2, 87.3))


def hx809_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, 0.47), lambda r: bounded(r, -32.2, 106.5))


def ax810_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, -0.54), lambda r: bounded(r, -23.4, 80.4))


def tx301_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, 0.46), lambda r: bounded(r, -44.7, 102.7))


def wx407_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, 0.59), lambda r: bounded(r, -42.3, 82.1))


def hx625_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.01), lambda r: bounded(r, -34.9, 99.1))


def hx44_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, 0.14), lambda r: bounded(r, -36.8, 83.4))


def bx567_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, -0.38), lambda r: bounded(r, -52.5, 117.9))


def px587_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, 0.3), lambda r: bounded(r, -46.8, 101.5))


def wx793_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, -0.3), lambda r: bounded(r, -43.0, 106.1))


def tx909_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, -0.46), lambda r: bounded(r, -28.2, 90.3))


def bx372_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, -0.31), lambda r: bounded(r, -36.1, 116.1))


def ax796_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, 0.15), lambda r: bounded(r, -22.6, 114.7))


def hx890_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, -0.1), lambda r: bounded(r, -47.4, 90.8))


def tx791_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, -0.1), lambda r: bounded(r, -51.5, 82.4))


def bx822_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, 0.08), lambda r: bounded(r, -25.9, 81.7))


def ax869_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, -0.11), lambda r: bounded(r, -43.7, 92.1))


def tx673_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, -0.32), lambda r: bounded(r, -33.1, 104.4))


def bx150_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, 0.4), lambda r: bounded(r, -43.6, 109.9))


def hx67_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.13), lambda r: bounded(r, -39.8, 103.9))


def tx974_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, 0.15), lambda r: bounded(r, -37.2, 88.3))


def tx2_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, -0.48), lambda r: bounded(r, -54.4, 87.3))


def hx578_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, -0.38), lambda r: bounded(r, -48.9, 99.3))


def wx618_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, 0.09), lambda r: bounded(r, -51.2, 92.7))


def hx740_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, -0.43), lambda r: bounded(r, -49.2, 89.0))


def bx344_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, 0.28), lambda r: bounded(r, -30.9, 108.1))


def bx564_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.994), lambda r: shifted(r, 0.34), lambda r: bounded(r, -26.2, 92.0))


def tx202_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, 0.34), lambda r: bounded(r, -52.9, 98.6))


def hx766_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, -0.41), lambda r: bounded(r, -49.8, 104.6))


def px442_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, 0.44), lambda r: bounded(r, -20.4, 113.0))


def px20_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, 0.25), lambda r: bounded(r, -39.5, 118.0))


def wx359_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.19), lambda r: bounded(r, -34.6, 87.5))


def wx909_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, -0.51), lambda r: bounded(r, -30.1, 94.6))


def px922_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, 0.55), lambda r: bounded(r, -26.2, 95.3))


def wx161_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, 0.44), lambda r: bounded(r, -41.2, 91.6))


def bx403_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, 0.27), lambda r: bounded(r, -36.7, 98.5))


def hx252_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, -0.54), lambda r: bounded(r, -59.6, 107.2))


def tx214_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, -0.53), lambda r: bounded(r, -41.0, 109.4))


def ax816_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.56), lambda r: bounded(r, -59.0, 114.0))


def hx602_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, -0.16), lambda r: bounded(r, -41.1, 95.7))


def ax431_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, -0.52), lambda r: bounded(r, -21.9, 94.3))


def ax486_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.01), lambda r: bounded(r, -47.9, 109.2))


def tx71_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, -0.19), lambda r: bounded(r, -43.3, 109.1))


def hx698_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, -0.24), lambda r: bounded(r, -26.7, 116.1))


def bx999_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, -0.11), lambda r: bounded(r, -43.6, 96.3))


def bx764_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, 0.29), lambda r: bounded(r, -26.6, 110.2))


def tx73_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, -0.0), lambda r: bounded(r, -59.9, 88.6))


def hx790_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, 0.15), lambda r: bounded(r, -49.2, 114.3))


def bx727_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, 0.2), lambda r: bounded(r, -54.6, 106.6))


def wx26_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, -0.34), lambda r: bounded(r, -55.6, 101.3))


def tx886_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, -0.41), lambda r: bounded(r, -53.5, 86.0))


def hx149_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, -0.06), lambda r: bounded(r, -26.3, 105.2))


def px879_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0113), lambda r: shifted(r, -0.16), lambda r: bounded(r, -39.6, 106.5))


def bx560_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, -0.02), lambda r: bounded(r, -35.8, 99.7))


def ax506_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, -0.4), lambda r: bounded(r, -30.4, 112.7))


def wx219_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, 0.49), lambda r: bounded(r, -21.6, 112.3))


def bx198_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, 0.39), lambda r: bounded(r, -35.5, 119.8))


def hx826_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, 0.32), lambda r: bounded(r, -21.1, 96.4))


def wx352_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, 0.51), lambda r: bounded(r, -29.2, 80.1))


def tx700_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, 0.19), lambda r: bounded(r, -51.7, 82.3))


def wx308_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0047), lambda r: shifted(r, -0.6), lambda r: bounded(r, -50.1, 112.7))


def wx921_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.42), lambda r: bounded(r, -21.8, 110.1))


def bx141_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, 0.22), lambda r: bounded(r, -23.4, 87.6))


def px133_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.54), lambda r: bounded(r, -36.4, 86.5))


def ax839_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.01), lambda r: bounded(r, -33.5, 99.4))


def wx161_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, 0.43), lambda r: bounded(r, -40.3, 101.6))


def px94_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, 0.11), lambda r: bounded(r, -37.2, 91.7))


def hx249_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.09), lambda r: bounded(r, -31.7, 115.1))


def bx393_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, -0.25), lambda r: bounded(r, -28.2, 115.4))


def wx448_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, -0.43), lambda r: bounded(r, -46.3, 86.5))


def ax220_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, -0.35), lambda r: bounded(r, -59.0, 101.2))


def tx959_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, -0.43), lambda r: bounded(r, -34.6, 102.4))


def tx582_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.45), lambda r: bounded(r, -28.6, 118.6))


def ax716_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, 0.18), lambda r: bounded(r, -33.9, 118.6))


def bx505_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, 0.39), lambda r: bounded(r, -56.9, 110.7))


def wx316_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, -0.12), lambda r: bounded(r, -33.1, 117.0))


def hx265_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, -0.48), lambda r: bounded(r, -24.7, 109.1))


def px910_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, 0.34), lambda r: bounded(r, -41.1, 112.0))


def wx564_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, -0.48), lambda r: bounded(r, -22.9, 109.5))


def bx868_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, 0.48), lambda r: bounded(r, -39.3, 82.4))


def bx656_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, 0.49), lambda r: bounded(r, -21.9, 99.7))


def ax926_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, 0.16), lambda r: bounded(r, -30.2, 115.6))


def wx452_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, -0.49), lambda r: bounded(r, -36.9, 101.3))


def tx26_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, -0.58), lambda r: bounded(r, -21.8, 80.2))


def hx985_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, -0.34), lambda r: bounded(r, -25.6, 116.0))


def hx258_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, 0.48), lambda r: bounded(r, -29.9, 93.9))


def hx892_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, -0.06), lambda r: bounded(r, -25.5, 88.1))


def ax182_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, -0.05), lambda r: bounded(r, -57.6, 99.0))


def wx141_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9994), lambda r: shifted(r, -0.53), lambda r: bounded(r, -44.4, 93.1))


def hx803_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, 0.38), lambda r: bounded(r, -26.5, 92.2))


def ax748_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.58), lambda r: bounded(r, -50.3, 91.5))


def tx26_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, 0.46), lambda r: bounded(r, -25.3, 91.8))


def wx486_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, -0.58), lambda r: bounded(r, -30.8, 107.5))


def tx811_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, 0.2), lambda r: bounded(r, -43.4, 118.6))


def px823_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.16), lambda r: bounded(r, -56.8, 93.8))


def bx301_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, -0.18), lambda r: bounded(r, -41.0, 107.0))


def tx753_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.29), lambda r: bounded(r, -57.6, 106.1))


def tx79_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, 0.09), lambda r: bounded(r, -55.0, 90.9))


def px742_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, -0.13), lambda r: bounded(r, -37.4, 80.7))


def hx447_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, -0.59), lambda r: bounded(r, -59.2, 95.1))


def hx280_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, 0.34), lambda r: bounded(r, -55.8, 97.3))


def px574_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, -0.09), lambda r: bounded(r, -40.8, 118.7))


def px835_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, 0.07), lambda r: bounded(r, -51.9, 114.1))


def wx612_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, 0.39), lambda r: bounded(r, -54.7, 84.8))


def tx616_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, -0.38), lambda r: bounded(r, -51.7, 83.6))


def ax32_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, 0.53), lambda r: bounded(r, -51.4, 92.9))


def bx342_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, 0.33), lambda r: bounded(r, -39.0, 102.1))


def ax168_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, 0.03), lambda r: bounded(r, -31.8, 103.0))


def bx931_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, 0.32), lambda r: bounded(r, -45.8, 80.5))


def bx282_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, 0.4), lambda r: bounded(r, -30.3, 96.7))


def hx276_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, -0.03), lambda r: bounded(r, -31.5, 103.1))


def px270_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, -0.09), lambda r: bounded(r, -41.4, 83.1))


def hx559_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, 0.36), lambda r: bounded(r, -41.9, 107.6))


def tx101_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, 0.04), lambda r: bounded(r, -42.9, 98.6))


def px413_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, -0.52), lambda r: bounded(r, -57.0, 82.8))


def wx75_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, 0.42), lambda r: bounded(r, -35.2, 87.7))


def px350_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, 0.12), lambda r: bounded(r, -46.4, 100.8))


def ax390_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, 0.39), lambda r: bounded(r, -22.0, 87.2))


def wx57_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, 0.36), lambda r: bounded(r, -58.6, 99.5))


def ax943_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, 0.38), lambda r: bounded(r, -41.7, 85.7))


def px970_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, 0.19), lambda r: bounded(r, -50.5, 87.5))


def wx838_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.21), lambda r: bounded(r, -52.4, 88.2))


def px681_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, -0.53), lambda r: bounded(r, -21.0, 106.1))


def bx549_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, 0.26), lambda r: bounded(r, -44.4, 81.4))


def wx235_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, -0.17), lambda r: bounded(r, -56.7, 113.2))


def wx587_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, -0.24), lambda r: bounded(r, -26.7, 117.8))


def bx244_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0032), lambda r: shifted(r, -0.01), lambda r: bounded(r, -23.1, 117.9))


def ax756_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, -0.13), lambda r: bounded(r, -49.3, 89.1))


def tx425_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, -0.36), lambda r: bounded(r, -46.1, 95.4))


def bx291_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.23), lambda r: bounded(r, -51.8, 112.8))


def ax22_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, -0.21), lambda r: bounded(r, -51.5, 105.8))


def tx269_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.07), lambda r: bounded(r, -29.7, 109.3))


def px150_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, -0.38), lambda r: bounded(r, -44.5, 94.7))


def wx362_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0037), lambda r: shifted(r, 0.5), lambda r: bounded(r, -27.6, 81.2))


def hx629_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, -0.13), lambda r: bounded(r, -55.4, 81.3))


def px795_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, -0.34), lambda r: bounded(r, -51.5, 115.2))


def px120_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, -0.06), lambda r: bounded(r, -26.5, 107.7))


def hx179_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0021), lambda r: shifted(r, 0.37), lambda r: bounded(r, -25.4, 81.5))


def px81_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.03), lambda r: bounded(r, -35.4, 108.1))


def bx401_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, 0.11), lambda r: bounded(r, -33.0, 84.3))


def ax215_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, -0.2), lambda r: bounded(r, -30.1, 113.6))


def ax557_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, 0.59), lambda r: bounded(r, -21.3, 107.0))


def ax116_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, 0.2), lambda r: bounded(r, -36.0, 115.4))


def px474_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, -0.1), lambda r: bounded(r, -42.0, 116.2))


def ax736_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, 0.35), lambda r: bounded(r, -55.5, 93.8))


def bx481_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, 0.01), lambda r: bounded(r, -56.4, 88.2))


def px887_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, -0.48), lambda r: bounded(r, -20.5, 90.2))


def hx878_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, 0.06), lambda r: bounded(r, -23.7, 91.8))


def bx3_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, -0.54), lambda r: bounded(r, -59.7, 80.3))


def tx414_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, -0.58), lambda r: bounded(r, -51.5, 88.6))


def px904_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.58), lambda r: bounded(r, -44.7, 109.0))


def hx649_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, 0.11), lambda r: bounded(r, -45.1, 81.4))


def wx170_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0062), lambda r: shifted(r, -0.48), lambda r: bounded(r, -36.5, 81.4))


def ax444_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, 0.19), lambda r: bounded(r, -22.4, 115.8))


def wx832_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.37), lambda r: bounded(r, -53.9, 114.3))


def tx325_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, -0.29), lambda r: bounded(r, -49.2, 98.9))


def px879_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, 0.43), lambda r: bounded(r, -57.3, 96.2))


def tx613_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, 0.47), lambda r: bounded(r, -43.4, 87.8))


def wx887_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, 0.16), lambda r: bounded(r, -50.9, 83.3))


def bx517_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, 0.38), lambda r: bounded(r, -50.7, 105.5))


def ax702_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, -0.33), lambda r: bounded(r, -51.0, 91.6))


def bx306_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, 0.44), lambda r: bounded(r, -33.4, 87.9))


def px910_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, -0.16), lambda r: bounded(r, -37.9, 91.2))


def hx112_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, -0.22), lambda r: bounded(r, -32.6, 118.3))


def hx531_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, -0.27), lambda r: bounded(r, -52.2, 115.3))


def wx340_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, 0.05), lambda r: bounded(r, -42.1, 91.9))


def ax310_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, -0.39), lambda r: bounded(r, -54.8, 116.6))


def tx68_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, -0.25), lambda r: bounded(r, -52.2, 109.9))


def tx155_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, -0.08), lambda r: bounded(r, -35.8, 88.6))


def wx255_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, -0.15), lambda r: bounded(r, -51.5, 108.4))


def ax831_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, -0.03), lambda r: bounded(r, -54.9, 102.2))


def tx429_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, -0.45), lambda r: bounded(r, -28.1, 113.9))


def px46_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.05), lambda r: bounded(r, -56.1, 116.9))


def wx243_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, -0.4), lambda r: bounded(r, -20.1, 81.0))


def bx248_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, 0.25), lambda r: bounded(r, -24.2, 97.9))


def wx12_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9928), lambda r: shifted(r, -0.09), lambda r: bounded(r, -59.2, 81.0))


def wx347_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, -0.43), lambda r: bounded(r, -42.8, 92.9))


def bx594_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.02), lambda r: bounded(r, -20.3, 113.9))


def tx421_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, -0.01), lambda r: bounded(r, -29.6, 96.8))


def wx270_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, 0.08), lambda r: bounded(r, -37.3, 91.3))


def ax212_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, -0.07), lambda r: bounded(r, -49.6, 109.3))


def hx713_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, -0.25), lambda r: bounded(r, -23.4, 98.5))


def hx948_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9915), lambda r: shifted(r, -0.25), lambda r: bounded(r, -29.7, 102.0))


def ax96_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, 0.51), lambda r: bounded(r, -31.8, 86.4))


def ax569_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, 0.48), lambda r: bounded(r, -52.6, 103.5))


def bx184_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0084), lambda r: shifted(r, -0.6), lambda r: bounded(r, -47.2, 86.7))


def px447_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, -0.42), lambda r: bounded(r, -45.1, 91.0))


def bx67_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, -0.51), lambda r: bounded(r, -58.8, 92.0))


def ax16_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.09), lambda r: bounded(r, -24.2, 92.3))


def wx512_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0135), lambda r: shifted(r, -0.27), lambda r: bounded(r, -47.7, 94.8))


def wx791_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, -0.41), lambda r: bounded(r, -40.9, 105.1))


def ax46_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, -0.07), lambda r: bounded(r, -20.2, 95.6))


def bx461_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, 0.41), lambda r: bounded(r, -37.0, 113.0))


def tx88_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, -0.47), lambda r: bounded(r, -36.9, 112.0))


def ax388_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.41), lambda r: bounded(r, -28.9, 97.6))


def wx773_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, -0.21), lambda r: bounded(r, -49.2, 100.0))


def px490_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0147), lambda r: shifted(r, 0.03), lambda r: bounded(r, -28.4, 95.8))


def wx99_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.54), lambda r: bounded(r, -52.1, 108.7))


def hx574_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, -0.1), lambda r: bounded(r, -24.9, 90.8))


def px539_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, -0.31), lambda r: bounded(r, -47.7, 103.3))


def hx157_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, -0.47), lambda r: bounded(r, -47.3, 91.1))


def hx993_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, 0.24), lambda r: bounded(r, -21.1, 113.8))


def wx228_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, 0.09), lambda r: bounded(r, -59.4, 83.3))


def px27_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.0), lambda r: bounded(r, -48.9, 102.9))


def bx559_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, -0.46), lambda r: bounded(r, -28.7, 88.9))


def ax362_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, 0.46), lambda r: bounded(r, -54.3, 88.9))


def bx261_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, -0.27), lambda r: bounded(r, -33.0, 83.5))


def wx353_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.3), lambda r: bounded(r, -34.2, 80.9))


def tx944_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, -0.06), lambda r: bounded(r, -36.9, 86.0))


def hx325_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, -0.53), lambda r: bounded(r, -41.0, 102.9))


def px728_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, 0.19), lambda r: bounded(r, -28.5, 95.5))


def ax45_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.4), lambda r: bounded(r, -22.3, 101.0))


def px728_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, 0.26), lambda r: bounded(r, -53.5, 119.2))


def ax364_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0077), lambda r: shifted(r, 0.48), lambda r: bounded(r, -38.7, 108.8))


def tx874_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, -0.04), lambda r: bounded(r, -58.2, 98.1))


def hx294_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, -0.06), lambda r: bounded(r, -30.3, 105.8))


def tx165_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, -0.49), lambda r: bounded(r, -20.6, 90.2))


def bx43_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, -0.15), lambda r: bounded(r, -49.4, 89.0))


def hx981_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, 0.57), lambda r: bounded(r, -36.1, 97.8))


def ax823_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, -0.36), lambda r: bounded(r, -28.6, 103.4))


def tx256_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, -0.05), lambda r: bounded(r, -57.6, 88.9))


def hx875_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0139), lambda r: shifted(r, 0.46), lambda r: bounded(r, -35.7, 112.5))


def px360_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, 0.19), lambda r: bounded(r, -42.0, 113.9))


def wx20_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, 0.14), lambda r: bounded(r, -26.6, 99.3))


def wx915_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, -0.12), lambda r: bounded(r, -43.3, 95.5))


def ax713_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, -0.41), lambda r: bounded(r, -22.2, 119.8))


def bx582_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, 0.47), lambda r: bounded(r, -29.6, 104.4))


def ax163_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, 0.12), lambda r: bounded(r, -47.4, 81.2))


def wx117_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.51), lambda r: bounded(r, -56.9, 89.4))


def bx277_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, 0.11), lambda r: bounded(r, -44.0, 113.7))


def bx270_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, 0.38), lambda r: bounded(r, -43.3, 94.2))


def hx375_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, 0.43), lambda r: bounded(r, -33.6, 106.4))


def tx254_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, 0.42), lambda r: bounded(r, -25.3, 85.8))


def wx132_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, 0.56), lambda r: bounded(r, -24.1, 85.7))


def px801_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, 0.53), lambda r: bounded(r, -42.2, 104.5))


def tx485_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, 0.5), lambda r: bounded(r, -38.9, 90.7))


def px865_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, 0.3), lambda r: bounded(r, -29.1, 92.6))


def px86_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, -0.02), lambda r: bounded(r, -39.4, 96.1))


def tx736_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, -0.22), lambda r: bounded(r, -58.8, 117.3))


def hx975_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, 0.55), lambda r: bounded(r, -52.8, 100.0))


def tx820_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, 0.09), lambda r: bounded(r, -36.7, 89.1))


def bx282_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, -0.5), lambda r: bounded(r, -53.1, 84.5))


def tx957_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, -0.37), lambda r: bounded(r, -20.1, 92.8))


def bx539_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, 0.49), lambda r: bounded(r, -55.7, 104.4))


def hx266_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, 0.59), lambda r: bounded(r, -51.2, 85.2))


def tx551_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, -0.43), lambda r: bounded(r, -34.9, 118.5))


def bx455_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, -0.17), lambda r: bounded(r, -24.9, 106.5))


def px974_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, -0.38), lambda r: bounded(r, -23.1, 105.6))


def tx560_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, 0.51), lambda r: bounded(r, -41.2, 107.1))


def tx763_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, -0.18), lambda r: bounded(r, -34.6, 93.0))


def hx197_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, -0.32), lambda r: bounded(r, -28.6, 101.2))


def hx298_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, 0.31), lambda r: bounded(r, -46.0, 118.4))


def px852_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, -0.57), lambda r: bounded(r, -43.6, 102.0))


def px428_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, -0.48), lambda r: bounded(r, -49.8, 87.6))


def ax631_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9928), lambda r: shifted(r, 0.55), lambda r: bounded(r, -23.5, 119.4))


def tx240_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, 0.5), lambda r: bounded(r, -41.7, 90.3))


def px229_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, 0.16), lambda r: bounded(r, -27.3, 80.8))


def wx92_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, 0.18), lambda r: bounded(r, -37.9, 108.6))


def ax321_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, -0.21), lambda r: bounded(r, -43.1, 101.8))


def bx865_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, 0.34), lambda r: bounded(r, -31.2, 83.1))


def px623_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, 0.02), lambda r: bounded(r, -35.7, 86.9))


def ax746_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, 0.55), lambda r: bounded(r, -30.2, 113.2))


def wx115_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0064), lambda r: shifted(r, -0.21), lambda r: bounded(r, -54.5, 105.9))


def bx621_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, 0.33), lambda r: bounded(r, -52.1, 96.0))


def tx574_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, -0.32), lambda r: bounded(r, -54.8, 107.9))


def bx99_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, 0.05), lambda r: bounded(r, -41.9, 89.2))


def ax755_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, -0.44), lambda r: bounded(r, -58.6, 99.9))


def ax66_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, 0.22), lambda r: bounded(r, -59.2, 99.8))


def ax300_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, -0.48), lambda r: bounded(r, -26.0, 94.5))


def bx353_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, -0.22), lambda r: bounded(r, -57.6, 98.6))


def wx3_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, 0.3), lambda r: bounded(r, -24.6, 115.4))


def wx470_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, -0.22), lambda r: bounded(r, -32.3, 103.9))


def tx225_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, -0.3), lambda r: bounded(r, -50.4, 112.8))


def tx250_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, -0.14), lambda r: bounded(r, -54.4, 102.0))


def bx529_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, -0.44), lambda r: bounded(r, -39.6, 110.5))


def wx657_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, 0.34), lambda r: bounded(r, -30.0, 115.8))


def hx643_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0113), lambda r: shifted(r, 0.47), lambda r: bounded(r, -22.7, 95.6))


def ax628_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, -0.55), lambda r: bounded(r, -35.4, 119.6))


def bx780_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, -0.08), lambda r: bounded(r, -54.9, 107.0))


def hx297_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, 0.23), lambda r: bounded(r, -40.0, 108.8))


def bx710_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, 0.06), lambda r: bounded(r, -58.7, 101.0))


def wx615_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9931), lambda r: shifted(r, -0.19), lambda r: bounded(r, -27.4, 89.9))


def hx965_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, 0.59), lambda r: bounded(r, -38.6, 108.7))


def wx37_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.15), lambda r: bounded(r, -58.2, 92.5))


def hx481_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, 0.41), lambda r: bounded(r, -48.0, 80.3))


def bx219_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, -0.31), lambda r: bounded(r, -28.5, 117.2))


def px761_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, 0.27), lambda r: bounded(r, -36.2, 81.6))


def hx593_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, -0.24), lambda r: bounded(r, -48.8, 82.1))


def hx544_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, -0.31), lambda r: bounded(r, -49.8, 113.9))


def ax530_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, 0.03), lambda r: bounded(r, -46.5, 109.5))


def hx963_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, 0.42), lambda r: bounded(r, -30.9, 118.2))


def hx307_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, -0.42), lambda r: bounded(r, -48.8, 105.5))


def ax612_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, -0.52), lambda r: bounded(r, -55.5, 93.0))


def tx800_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, 0.43), lambda r: bounded(r, -40.6, 103.2))


def hx366_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, -0.5), lambda r: bounded(r, -53.3, 117.3))


def bx557_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, -0.08), lambda r: bounded(r, -50.2, 94.1))


def tx973_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, 0.23), lambda r: bounded(r, -47.2, 99.1))


def tx428_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, 0.35), lambda r: bounded(r, -37.7, 117.2))


def px224_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0062), lambda r: shifted(r, 0.24), lambda r: bounded(r, -59.3, 92.5))


def px90_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, -0.53), lambda r: bounded(r, -55.2, 106.8))


def hx83_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, -0.12), lambda r: bounded(r, -53.4, 108.6))


def bx964_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, -0.28), lambda r: bounded(r, -48.1, 88.8))


def bx382_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, 0.59), lambda r: bounded(r, -38.5, 81.1))


def hx198_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, 0.41), lambda r: bounded(r, -54.2, 87.5))


def hx739_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, 0.13), lambda r: bounded(r, -51.7, 102.4))


def ax933_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, 0.3), lambda r: bounded(r, -37.4, 104.0))


def px461_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, -0.49), lambda r: bounded(r, -35.1, 91.4))


def tx955_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.2), lambda r: bounded(r, -34.2, 84.8))


def tx36_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.02), lambda r: bounded(r, -36.9, 108.6))


def bx864_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, -0.54), lambda r: bounded(r, -56.8, 110.3))


def bx62_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, -0.28), lambda r: bounded(r, -30.5, 114.6))


def wx466_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, 0.6), lambda r: bounded(r, -27.9, 94.3))


def tx596_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, -0.33), lambda r: bounded(r, -53.3, 116.6))


def hx250_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, 0.41), lambda r: bounded(r, -45.9, 98.9))


def bx539_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, -0.58), lambda r: bounded(r, -27.7, 92.4))


def tx186_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, 0.42), lambda r: bounded(r, -43.8, 81.1))


def wx298_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, -0.47), lambda r: bounded(r, -51.2, 94.4))


def px635_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, -0.4), lambda r: bounded(r, -37.3, 99.0))


def ax87_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.01), lambda r: bounded(r, -26.5, 114.9))


def tx508_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, -0.18), lambda r: bounded(r, -55.9, 105.1))


def px923_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, -0.5), lambda r: bounded(r, -42.3, 80.6))


def wx254_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, 0.11), lambda r: bounded(r, -34.6, 89.7))


def bx157_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, 0.56), lambda r: bounded(r, -32.8, 86.2))


def tx749_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.48), lambda r: bounded(r, -42.4, 111.1))


def px5_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, 0.59), lambda r: bounded(r, -31.6, 113.0))


def hx564_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, 0.38), lambda r: bounded(r, -47.3, 106.3))


def hx482_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, -0.22), lambda r: bounded(r, -58.9, 91.4))


def px291_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, 0.54), lambda r: bounded(r, -55.8, 92.8))


def tx387_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, -0.54), lambda r: bounded(r, -29.9, 84.6))


def ax860_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, -0.05), lambda r: bounded(r, -28.4, 95.2))


def bx809_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, -0.12), lambda r: bounded(r, -57.4, 109.0))


def bx355_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, 0.26), lambda r: bounded(r, -43.6, 108.8))


def bx281_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, -0.56), lambda r: bounded(r, -32.6, 112.9))


def bx924_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, -0.51), lambda r: bounded(r, -30.0, 98.2))


def px590_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, 0.47), lambda r: bounded(r, -27.9, 85.5))


def ax918_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, 0.04), lambda r: bounded(r, -31.1, 116.2))


def ax486_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, 0.46), lambda r: bounded(r, -38.1, 95.9))


def hx263_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, 0.37), lambda r: bounded(r, -59.0, 108.8))


def ax110_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, -0.37), lambda r: bounded(r, -20.3, 119.9))


def ax592_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, 0.13), lambda r: bounded(r, -41.9, 95.5))


def ax993_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, 0.28), lambda r: bounded(r, -30.6, 106.7))


def wx959_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, -0.09), lambda r: bounded(r, -32.6, 84.0))


def px918_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, 0.1), lambda r: bounded(r, -50.3, 89.0))


def px280_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, -0.56), lambda r: bounded(r, -21.2, 111.7))


def tx245_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, -0.47), lambda r: bounded(r, -54.3, 107.4))


def bx143_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, 0.33), lambda r: bounded(r, -22.3, 109.7))


def px41_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.13), lambda r: bounded(r, -30.7, 119.2))


def px83_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, 0.24), lambda r: bounded(r, -44.6, 91.8))


def bx606_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, -0.49), lambda r: bounded(r, -34.3, 119.1))


def tx187_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, -0.53), lambda r: bounded(r, -22.4, 90.8))


def wx664_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0135), lambda r: shifted(r, 0.17), lambda r: bounded(r, -47.3, 104.4))


def hx481_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, -0.31), lambda r: bounded(r, -38.6, 82.5))


def ax995_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, 0.09), lambda r: bounded(r, -24.3, 88.2))


def hx646_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, 0.34), lambda r: bounded(r, -25.6, 118.8))


def px975_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9938), lambda r: shifted(r, 0.05), lambda r: bounded(r, -43.6, 91.2))


def bx678_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0064), lambda r: shifted(r, -0.16), lambda r: bounded(r, -56.2, 89.0))


def ax44_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, 0.09), lambda r: bounded(r, -43.6, 112.6))


def ax965_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, 0.11), lambda r: bounded(r, -41.8, 84.2))


def tx860_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, -0.14), lambda r: bounded(r, -40.6, 89.9))


def px709_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, -0.31), lambda r: bounded(r, -42.7, 114.0))


def wx240_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0147), lambda r: shifted(r, 0.23), lambda r: bounded(r, -46.0, 87.2))


def tx745_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, -0.47), lambda r: bounded(r, -48.9, 118.4))


def px686_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9897), lambda r: shifted(r, 0.23), lambda r: bounded(r, -52.1, 90.8))


def px40_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, 0.26), lambda r: bounded(r, -40.7, 111.8))


def wx882_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.46), lambda r: bounded(r, -40.0, 104.3))


def px545_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, 0.16), lambda r: bounded(r, -38.3, 87.9))


def wx700_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, -0.28), lambda r: bounded(r, -57.0, 106.4))


def wx948_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, -0.2), lambda r: bounded(r, -30.4, 112.1))


def wx262_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, -0.6), lambda r: bounded(r, -31.0, 99.9))


def ax159_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, 0.16), lambda r: bounded(r, -27.3, 83.3))


def bx610_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, 0.49), lambda r: bounded(r, -33.4, 109.0))


def ax629_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, 0.44), lambda r: bounded(r, -39.1, 115.7))


def bx227_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, 0.07), lambda r: bounded(r, -39.6, 110.6))


def px529_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.3), lambda r: bounded(r, -30.3, 99.5))


def wx529_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, 0.37), lambda r: bounded(r, -41.5, 90.1))


def wx4_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, -0.54), lambda r: bounded(r, -49.3, 90.3))


def hx362_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, 0.37), lambda r: bounded(r, -42.3, 101.4))


def ax280_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, -0.47), lambda r: bounded(r, -53.6, 85.6))


def wx875_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, -0.28), lambda r: bounded(r, -25.0, 92.2))


def bx602_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, 0.5), lambda r: bounded(r, -57.1, 113.3))


def hx291_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.41), lambda r: bounded(r, -39.2, 85.8))


def bx243_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, 0.5), lambda r: bounded(r, -57.6, 119.5))


def px888_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9994), lambda r: shifted(r, 0.3), lambda r: bounded(r, -31.2, 92.2))


def ax162_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0047), lambda r: shifted(r, 0.21), lambda r: bounded(r, -25.1, 90.4))


def px4_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, -0.13), lambda r: bounded(r, -48.9, 86.0))


def tx743_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, -0.15), lambda r: bounded(r, -53.4, 83.1))


def hx314_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, -0.33), lambda r: bounded(r, -20.7, 115.9))


def ax14_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, 0.39), lambda r: bounded(r, -37.6, 82.6))


def px813_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, -0.12), lambda r: bounded(r, -49.4, 92.1))


def hx413_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, 0.48), lambda r: bounded(r, -30.3, 101.9))


def hx662_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, -0.29), lambda r: bounded(r, -30.2, 84.6))


def ax668_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, -0.3), lambda r: bounded(r, -21.0, 91.6))


def tx820_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, 0.42), lambda r: bounded(r, -30.2, 88.7))


def ax38_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, -0.52), lambda r: bounded(r, -58.8, 105.4))


def tx375_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, -0.06), lambda r: bounded(r, -53.5, 93.5))


def bx556_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, 0.26), lambda r: bounded(r, -33.8, 104.0))


def wx475_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, 0.12), lambda r: bounded(r, -24.5, 102.0))


def wx24_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9864), lambda r: shifted(r, -0.55), lambda r: bounded(r, -50.7, 101.1))


def wx624_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, -0.37), lambda r: bounded(r, -58.1, 103.3))


def px829_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, 0.57), lambda r: bounded(r, -22.6, 96.8))


def tx946_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, 0.18), lambda r: bounded(r, -32.5, 102.0))


def tx996_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, -0.29), lambda r: bounded(r, -34.4, 86.7))


def hx753_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.26), lambda r: bounded(r, -49.6, 105.9))


def bx921_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, 0.29), lambda r: bounded(r, -20.7, 95.9))


def hx182_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, 0.37), lambda r: bounded(r, -43.7, 107.2))


def ax381_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, -0.52), lambda r: bounded(r, -50.4, 82.3))


def bx614_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, 0.19), lambda r: bounded(r, -34.5, 106.0))


def tx408_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, 0.09), lambda r: bounded(r, -33.6, 99.7))


def hx223_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, 0.54), lambda r: bounded(r, -44.5, 100.8))


def px47_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, -0.53), lambda r: bounded(r, -54.1, 88.1))


def ax713_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, -0.11), lambda r: bounded(r, -49.0, 100.9))


def ax981_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, 0.11), lambda r: bounded(r, -52.7, 84.1))


def ax802_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.22), lambda r: bounded(r, -23.8, 88.5))


def tx909_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, 0.01), lambda r: bounded(r, -38.5, 97.6))


def px262_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, -0.04), lambda r: bounded(r, -45.6, 107.8))


def hx474_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, -0.12), lambda r: bounded(r, -43.7, 105.4))


def hx717_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, -0.34), lambda r: bounded(r, -26.0, 95.2))


def px597_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, -0.42), lambda r: bounded(r, -31.9, 86.5))


def px517_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, -0.53), lambda r: bounded(r, -48.2, 113.2))


def ax694_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, -0.34), lambda r: bounded(r, -50.8, 115.6))


def bx421_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, -0.45), lambda r: bounded(r, -45.1, 103.6))


def wx939_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, -0.22), lambda r: bounded(r, -24.7, 87.2))


def hx127_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, 0.54), lambda r: bounded(r, -41.2, 90.4))


def bx46_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9963), lambda r: shifted(r, 0.33), lambda r: bounded(r, -57.0, 106.8))


def wx589_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, 0.46), lambda r: bounded(r, -45.9, 96.7))


def wx641_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, 0.25), lambda r: bounded(r, -32.8, 119.8))


def tx978_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, -0.3), lambda r: bounded(r, -28.5, 95.3))


def hx733_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, 0.3), lambda r: bounded(r, -55.7, 81.2))


def wx805_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, 0.59), lambda r: bounded(r, -20.8, 105.4))


def wx911_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, 0.08), lambda r: bounded(r, -57.5, 87.4))


def ax648_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, -0.37), lambda r: bounded(r, -21.8, 111.7))


def bx851_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, -0.18), lambda r: bounded(r, -45.5, 113.6))


def tx944_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, -0.43), lambda r: bounded(r, -33.8, 91.4))


def ax125_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9893), lambda r: shifted(r, -0.26), lambda r: bounded(r, -20.7, 102.2))


def px143_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, -0.26), lambda r: bounded(r, -23.3, 82.1))


def px26_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, -0.41), lambda r: bounded(r, -57.8, 119.6))


def px453_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, -0.46), lambda r: bounded(r, -40.7, 87.6))


def tx122_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, -0.58), lambda r: bounded(r, -35.3, 93.9))


def tx679_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, 0.16), lambda r: bounded(r, -41.0, 109.5))


def hx848_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, -0.34), lambda r: bounded(r, -55.6, 111.3))


def tx140_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, -0.55), lambda r: bounded(r, -43.5, 85.1))


def ax540_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, -0.03), lambda r: bounded(r, -47.1, 90.7))


def tx449_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, -0.46), lambda r: bounded(r, -58.1, 109.1))


def tx23_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, -0.49), lambda r: bounded(r, -23.5, 84.9))


def ax305_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, -0.28), lambda r: bounded(r, -50.7, 102.3))


def ax283_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, 0.14), lambda r: bounded(r, -33.0, 87.8))


def px942_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, -0.38), lambda r: bounded(r, -47.0, 115.8))


def tx298_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, 0.17), lambda r: bounded(r, -53.0, 105.7))


def tx281_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, 0.08), lambda r: bounded(r, -44.4, 91.7))


def px593_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, -0.48), lambda r: bounded(r, -26.4, 94.9))


def ax205_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, 0.46), lambda r: bounded(r, -42.5, 116.7))


def hx839_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, 0.02), lambda r: bounded(r, -26.8, 105.5))


def px261_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, -0.49), lambda r: bounded(r, -29.0, 110.0))


def ax646_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, -0.44), lambda r: bounded(r, -43.2, 98.6))


def ax69_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, 0.2), lambda r: bounded(r, -58.7, 108.6))


def ax345_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, 0.2), lambda r: bounded(r, -55.4, 93.0))


def px572_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, -0.22), lambda r: bounded(r, -55.9, 82.8))


def ax826_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, 0.5), lambda r: bounded(r, -54.3, 104.8))


def bx955_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, 0.57), lambda r: bounded(r, -55.9, 82.3))


def tx804_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, 0.52), lambda r: bounded(r, -22.5, 96.5))


def ax870_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, -0.48), lambda r: bounded(r, -22.0, 103.1))


def wx836_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, 0.51), lambda r: bounded(r, -39.6, 108.2))


def wx679_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0135), lambda r: shifted(r, -0.21), lambda r: bounded(r, -30.3, 118.0))


def ax108_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, -0.48), lambda r: bounded(r, -23.7, 92.5))


def wx165_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, -0.5), lambda r: bounded(r, -35.5, 103.8))


def px842_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.06), lambda r: bounded(r, -33.9, 109.6))


def tx201_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, 0.12), lambda r: bounded(r, -21.5, 94.7))


def bx934_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, -0.29), lambda r: bounded(r, -23.9, 100.0))


def ax673_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, -0.33), lambda r: bounded(r, -27.3, 99.1))


def ax288_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, 0.18), lambda r: bounded(r, -26.2, 92.7))


MODELS: dict[str, Adapter] = {
    "echo/ax43-r4": ax43_r4,
    "echo/wx620-r1": wx620_r1,
    "echo/tx629-r4": tx629_r4,
    "echo/bx529-r1": bx529_r1,
    "echo/ax249-r3": ax249_r3,
    "echo/bx954-r4": bx954_r4,
    "echo/tx711-r3": tx711_r3,
    "echo/px979-r1": px979_r1,
    "echo/wx656-r3": wx656_r3,
    "echo/bx128-r3": bx128_r3,
    "echo/ax241-r4": ax241_r4,
    "echo/ax248-r1": ax248_r1,
    "echo/bx243-r1": bx243_r1,
    "echo/wx81-r4": wx81_r4,
    "echo/px311-r2": px311_r2,
    "echo/bx995-r3": bx995_r3,
    "echo/bx278-r3": bx278_r3,
    "echo/ax761-r4": ax761_r4,
    "echo/px652-r2": px652_r2,
    "echo/wx162-r1": wx162_r1,
    "echo/wx25-r3": wx25_r3,
    "echo/bx368-r1": bx368_r1,
    "echo/hx516-r4": hx516_r4,
    "echo/px471-r2": px471_r2,
    "echo/bx876-r1": bx876_r1,
    "echo/px348-r4": px348_r4,
    "echo/tx490-r2": tx490_r2,
    "echo/wx709-r3": wx709_r3,
    "echo/px919-r1": px919_r1,
    "echo/ax573-r2": ax573_r2,
    "echo/tx238-r1": tx238_r1,
    "echo/bx148-r1": bx148_r1,
    "echo/px523-r2": px523_r2,
    "echo/px32-r3": px32_r3,
    "echo/ax47-r4": ax47_r4,
    "echo/bx79-r2": bx79_r2,
    "echo/tx756-r1": tx756_r1,
    "echo/bx798-r2": bx798_r2,
    "echo/wx850-r1": wx850_r1,
    "echo/px99-r3": px99_r3,
    "echo/hx584-r4": hx584_r4,
    "echo/ax594-r4": ax594_r4,
    "echo/bx470-r3": bx470_r3,
    "echo/wx909-r4": wx909_r4,
    "echo/bx176-r3": bx176_r3,
    "echo/hx350-r1": hx350_r1,
    "echo/wx85-r1": wx85_r1,
    "echo/bx737-r4": bx737_r4,
    "echo/hx238-r4": hx238_r4,
    "echo/bx134-r4": bx134_r4,
    "echo/tx212-r2": tx212_r2,
    "echo/bx122-r1": bx122_r1,
    "echo/ax44-r2": ax44_r2,
    "echo/bx18-r1": bx18_r1,
    "echo/ax460-r2": ax460_r2,
    "echo/ax654-r1": ax654_r1,
    "echo/wx468-r3": wx468_r3,
    "echo/px614-r2": px614_r2,
    "echo/hx434-r2": hx434_r2,
    "echo/hx403-r3": hx403_r3,
    "echo/ax363-r4": ax363_r4,
    "echo/tx195-r1": tx195_r1,
    "echo/px397-r4": px397_r4,
    "echo/wx28-r3": wx28_r3,
    "echo/wx886-r3": wx886_r3,
    "echo/tx376-r4": tx376_r4,
    "echo/bx363-r2": bx363_r2,
    "echo/bx372-r4": bx372_r4,
    "echo/bx670-r2": bx670_r2,
    "echo/ax202-r2": ax202_r2,
    "echo/bx258-r1": bx258_r1,
    "echo/px739-r3": px739_r3,
    "echo/px979-r2": px979_r2,
    "echo/ax758-r2": ax758_r2,
    "echo/hx884-r3": hx884_r3,
    "echo/tx278-r4": tx278_r4,
    "echo/bx981-r1": bx981_r1,
    "echo/wx215-r3": wx215_r3,
    "echo/tx217-r1": tx217_r1,
    "echo/bx397-r1": bx397_r1,
    "echo/px277-r2": px277_r2,
    "echo/hx342-r3": hx342_r3,
    "echo/px618-r4": px618_r4,
    "echo/bx569-r1": bx569_r1,
    "echo/ax443-r4": ax443_r4,
    "echo/hx560-r4": hx560_r4,
    "echo/hx449-r3": hx449_r3,
    "echo/bx383-r1": bx383_r1,
    "echo/tx762-r2": tx762_r2,
    "echo/wx714-r3": wx714_r3,
    "echo/px407-r4": px407_r4,
    "echo/hx108-r3": hx108_r3,
    "echo/hx632-r1": hx632_r1,
    "echo/hx465-r1": hx465_r1,
    "echo/tx419-r4": tx419_r4,
    "echo/wx567-r4": wx567_r4,
    "echo/wx885-r3": wx885_r3,
    "echo/tx546-r3": tx546_r3,
    "echo/bx663-r3": bx663_r3,
    "echo/bx576-r4": bx576_r4,
    "echo/hx782-r4": hx782_r4,
    "echo/ax138-r2": ax138_r2,
    "echo/tx254-r2": tx254_r2,
    "echo/tx660-r3": tx660_r3,
    "echo/tx358-r4": tx358_r4,
    "echo/wx278-r4": wx278_r4,
    "echo/wx646-r1": wx646_r1,
    "echo/ax707-r1": ax707_r1,
    "echo/px931-r4": px931_r4,
    "echo/ax757-r3": ax757_r3,
    "echo/tx912-r4": tx912_r4,
    "echo/ax624-r2": ax624_r2,
    "echo/px494-r4": px494_r4,
    "echo/wx822-r4": wx822_r4,
    "echo/bx476-r2": bx476_r2,
    "echo/hx296-r3": hx296_r3,
    "echo/wx183-r3": wx183_r3,
    "echo/wx879-r1": wx879_r1,
    "echo/ax313-r3": ax313_r3,
    "echo/hx154-r3": hx154_r3,
    "echo/wx383-r3": wx383_r3,
    "echo/hx737-r4": hx737_r4,
    "echo/px649-r4": px649_r4,
    "echo/bx211-r2": bx211_r2,
    "echo/px674-r3": px674_r3,
    "echo/ax737-r2": ax737_r2,
    "echo/wx70-r1": wx70_r1,
    "echo/ax635-r3": ax635_r3,
    "echo/px838-r4": px838_r4,
    "echo/hx155-r2": hx155_r2,
    "echo/ax406-r2": ax406_r2,
    "echo/px701-r2": px701_r2,
    "echo/ax344-r4": ax344_r4,
    "echo/px724-r2": px724_r2,
    "echo/wx445-r1": wx445_r1,
    "echo/bx955-r4": bx955_r4,
    "echo/bx781-r3": bx781_r3,
    "echo/hx607-r2": hx607_r2,
    "echo/wx365-r4": wx365_r4,
    "echo/ax797-r1": ax797_r1,
    "echo/ax791-r3": ax791_r3,
    "echo/ax716-r2": ax716_r2,
    "echo/wx39-r3": wx39_r3,
    "echo/hx813-r4": hx813_r4,
    "echo/px234-r2": px234_r2,
    "echo/bx325-r2": bx325_r2,
    "echo/px457-r4": px457_r4,
    "echo/ax883-r2": ax883_r2,
    "echo/bx804-r2": bx804_r2,
    "echo/bx957-r4": bx957_r4,
    "echo/hx549-r3": hx549_r3,
    "echo/px814-r1": px814_r1,
    "echo/wx825-r3": wx825_r3,
    "echo/tx365-r4": tx365_r4,
    "echo/px28-r2": px28_r2,
    "echo/bx390-r1": bx390_r1,
    "echo/wx598-r2": wx598_r2,
    "echo/bx580-r3": bx580_r3,
    "echo/wx911-r2": wx911_r2,
    "echo/ax647-r4": ax647_r4,
    "echo/bx599-r2": bx599_r2,
    "echo/tx681-r3": tx681_r3,
    "echo/wx540-r4": wx540_r4,
    "echo/px112-r4": px112_r4,
    "echo/tx560-r2": tx560_r2,
    "echo/hx834-r3": hx834_r3,
    "echo/bx110-r1": bx110_r1,
    "echo/px897-r3": px897_r3,
    "echo/bx541-r3": bx541_r3,
    "echo/bx828-r4": bx828_r4,
    "echo/ax790-r4": ax790_r4,
    "echo/hx809-r4": hx809_r4,
    "echo/ax810-r3": ax810_r3,
    "echo/tx301-r2": tx301_r2,
    "echo/wx407-r1": wx407_r1,
    "echo/hx625-r4": hx625_r4,
    "echo/hx44-r2": hx44_r2,
    "echo/bx567-r2": bx567_r2,
    "echo/px587-r3": px587_r3,
    "echo/wx793-r2": wx793_r2,
    "echo/tx909-r4": tx909_r4,
    "echo/bx372-r2": bx372_r2,
    "echo/ax796-r3": ax796_r3,
    "echo/hx890-r4": hx890_r4,
    "echo/tx791-r2": tx791_r2,
    "echo/bx822-r1": bx822_r1,
    "echo/ax869-r2": ax869_r2,
    "echo/tx673-r3": tx673_r3,
    "echo/bx150-r1": bx150_r1,
    "echo/hx67-r2": hx67_r2,
    "echo/tx974-r4": tx974_r4,
    "echo/tx2-r4": tx2_r4,
    "echo/hx578-r3": hx578_r3,
    "echo/wx618-r2": wx618_r2,
    "echo/hx740-r4": hx740_r4,
    "echo/bx344-r4": bx344_r4,
    "echo/bx564-r1": bx564_r1,
    "echo/tx202-r1": tx202_r1,
    "echo/hx766-r2": hx766_r2,
    "echo/px442-r2": px442_r2,
    "echo/px20-r4": px20_r4,
    "echo/wx359-r3": wx359_r3,
    "echo/wx909-r2": wx909_r2,
    "echo/px922-r1": px922_r1,
    "echo/wx161-r2": wx161_r2,
    "echo/bx403-r1": bx403_r1,
    "echo/hx252-r2": hx252_r2,
    "echo/tx214-r2": tx214_r2,
    "echo/ax816-r3": ax816_r3,
    "echo/hx602-r2": hx602_r2,
    "echo/ax431-r3": ax431_r3,
    "echo/ax486-r3": ax486_r3,
    "echo/tx71-r4": tx71_r4,
    "echo/hx698-r4": hx698_r4,
    "echo/bx999-r4": bx999_r4,
    "echo/bx764-r2": bx764_r2,
    "echo/tx73-r3": tx73_r3,
    "echo/hx790-r1": hx790_r1,
    "echo/bx727-r1": bx727_r1,
    "echo/wx26-r3": wx26_r3,
    "echo/tx886-r2": tx886_r2,
    "echo/hx149-r3": hx149_r3,
    "echo/px879-r2": px879_r2,
    "echo/bx560-r2": bx560_r2,
    "echo/ax506-r2": ax506_r2,
    "echo/wx219-r2": wx219_r2,
    "echo/bx198-r1": bx198_r1,
    "echo/hx826-r2": hx826_r2,
    "echo/wx352-r3": wx352_r3,
    "echo/tx700-r3": tx700_r3,
    "echo/wx308-r4": wx308_r4,
    "echo/wx921-r1": wx921_r1,
    "echo/bx141-r4": bx141_r4,
    "echo/px133-r1": px133_r1,
    "echo/ax839-r3": ax839_r3,
    "echo/wx161-r3": wx161_r3,
    "echo/px94-r3": px94_r3,
    "echo/hx249-r2": hx249_r2,
    "echo/bx393-r2": bx393_r2,
    "echo/wx448-r1": wx448_r1,
    "echo/ax220-r3": ax220_r3,
    "echo/tx959-r2": tx959_r2,
    "echo/tx582-r4": tx582_r4,
    "echo/ax716-r1": ax716_r1,
    "echo/bx505-r3": bx505_r3,
    "echo/wx316-r4": wx316_r4,
    "echo/hx265-r1": hx265_r1,
    "echo/px910-r1": px910_r1,
    "echo/wx564-r3": wx564_r3,
    "echo/bx868-r1": bx868_r1,
    "echo/bx656-r3": bx656_r3,
    "echo/ax926-r3": ax926_r3,
    "echo/wx452-r1": wx452_r1,
    "echo/tx26-r1": tx26_r1,
    "echo/hx985-r3": hx985_r3,
    "echo/hx258-r2": hx258_r2,
    "echo/hx892-r4": hx892_r4,
    "echo/ax182-r1": ax182_r1,
    "echo/wx141-r2": wx141_r2,
    "echo/hx803-r1": hx803_r1,
    "echo/ax748-r1": ax748_r1,
    "echo/tx26-r4": tx26_r4,
    "echo/wx486-r4": wx486_r4,
    "echo/tx811-r2": tx811_r2,
    "echo/px823-r2": px823_r2,
    "echo/bx301-r2": bx301_r2,
    "echo/tx753-r2": tx753_r2,
    "echo/tx79-r1": tx79_r1,
    "echo/px742-r3": px742_r3,
    "echo/hx447-r1": hx447_r1,
    "echo/hx280-r2": hx280_r2,
    "echo/px574-r1": px574_r1,
    "echo/px835-r2": px835_r2,
    "echo/wx612-r2": wx612_r2,
    "echo/tx616-r1": tx616_r1,
    "echo/ax32-r1": ax32_r1,
    "echo/bx342-r3": bx342_r3,
    "echo/ax168-r2": ax168_r2,
    "echo/bx931-r4": bx931_r4,
    "echo/bx282-r2": bx282_r2,
    "echo/hx276-r2": hx276_r2,
    "echo/px270-r3": px270_r3,
    "echo/hx559-r4": hx559_r4,
    "echo/tx101-r1": tx101_r1,
    "echo/px413-r4": px413_r4,
    "echo/wx75-r1": wx75_r1,
    "echo/px350-r3": px350_r3,
    "echo/ax390-r2": ax390_r2,
    "echo/wx57-r4": wx57_r4,
    "echo/ax943-r3": ax943_r3,
    "echo/px970-r3": px970_r3,
    "echo/wx838-r4": wx838_r4,
    "echo/px681-r1": px681_r1,
    "echo/bx549-r2": bx549_r2,
    "echo/wx235-r2": wx235_r2,
    "echo/wx587-r4": wx587_r4,
    "echo/bx244-r2": bx244_r2,
    "echo/ax756-r1": ax756_r1,
    "echo/tx425-r3": tx425_r3,
    "echo/bx291-r2": bx291_r2,
    "echo/ax22-r1": ax22_r1,
    "echo/tx269-r3": tx269_r3,
    "echo/px150-r4": px150_r4,
    "echo/wx362-r4": wx362_r4,
    "echo/hx629-r1": hx629_r1,
    "echo/px795-r1": px795_r1,
    "echo/px120-r4": px120_r4,
    "echo/hx179-r3": hx179_r3,
    "echo/px81-r3": px81_r3,
    "echo/bx401-r3": bx401_r3,
    "echo/ax215-r4": ax215_r4,
    "echo/ax557-r4": ax557_r4,
    "echo/ax116-r2": ax116_r2,
    "echo/px474-r1": px474_r1,
    "echo/ax736-r1": ax736_r1,
    "echo/bx481-r4": bx481_r4,
    "echo/px887-r2": px887_r2,
    "echo/hx878-r3": hx878_r3,
    "echo/bx3-r1": bx3_r1,
    "echo/tx414-r3": tx414_r3,
    "echo/px904-r1": px904_r1,
    "echo/hx649-r2": hx649_r2,
    "echo/wx170-r3": wx170_r3,
    "echo/ax444-r3": ax444_r3,
    "echo/wx832-r4": wx832_r4,
    "echo/tx325-r2": tx325_r2,
    "echo/px879-r4": px879_r4,
    "echo/tx613-r1": tx613_r1,
    "echo/wx887-r4": wx887_r4,
    "echo/bx517-r3": bx517_r3,
    "echo/ax702-r2": ax702_r2,
    "echo/bx306-r4": bx306_r4,
    "echo/px910-r4": px910_r4,
    "echo/hx112-r2": hx112_r2,
    "echo/hx531-r4": hx531_r4,
    "echo/wx340-r4": wx340_r4,
    "echo/ax310-r2": ax310_r2,
    "echo/tx68-r4": tx68_r4,
    "echo/tx155-r3": tx155_r3,
    "echo/wx255-r1": wx255_r1,
    "echo/ax831-r4": ax831_r4,
    "echo/tx429-r1": tx429_r1,
    "echo/px46-r4": px46_r4,
    "echo/wx243-r2": wx243_r2,
    "echo/bx248-r4": bx248_r4,
    "echo/wx12-r2": wx12_r2,
    "echo/wx347-r1": wx347_r1,
    "echo/bx594-r2": bx594_r2,
    "echo/tx421-r2": tx421_r2,
    "echo/wx270-r1": wx270_r1,
    "echo/ax212-r4": ax212_r4,
    "echo/hx713-r2": hx713_r2,
    "echo/hx948-r3": hx948_r3,
    "echo/ax96-r2": ax96_r2,
    "echo/ax569-r1": ax569_r1,
    "echo/bx184-r3": bx184_r3,
    "echo/px447-r2": px447_r2,
    "echo/bx67-r1": bx67_r1,
    "echo/ax16-r2": ax16_r2,
    "echo/wx512-r1": wx512_r1,
    "echo/wx791-r3": wx791_r3,
    "echo/ax46-r3": ax46_r3,
    "echo/bx461-r4": bx461_r4,
    "echo/tx88-r2": tx88_r2,
    "echo/ax388-r2": ax388_r2,
    "echo/wx773-r2": wx773_r2,
    "echo/px490-r1": px490_r1,
    "echo/wx99-r1": wx99_r1,
    "echo/hx574-r1": hx574_r1,
    "echo/px539-r1": px539_r1,
    "echo/hx157-r3": hx157_r3,
    "echo/hx993-r2": hx993_r2,
    "echo/wx228-r1": wx228_r1,
    "echo/px27-r4": px27_r4,
    "echo/bx559-r1": bx559_r1,
    "echo/ax362-r1": ax362_r1,
    "echo/bx261-r4": bx261_r4,
    "echo/wx353-r4": wx353_r4,
    "echo/tx944-r3": tx944_r3,
    "echo/hx325-r1": hx325_r1,
    "echo/px728-r3": px728_r3,
    "echo/ax45-r4": ax45_r4,
    "echo/px728-r4": px728_r4,
    "echo/ax364-r3": ax364_r3,
    "echo/tx874-r4": tx874_r4,
    "echo/hx294-r1": hx294_r1,
    "echo/tx165-r4": tx165_r4,
    "echo/bx43-r3": bx43_r3,
    "echo/hx981-r1": hx981_r1,
    "echo/ax823-r3": ax823_r3,
    "echo/tx256-r1": tx256_r1,
    "echo/hx875-r2": hx875_r2,
    "echo/px360-r2": px360_r2,
    "echo/wx20-r2": wx20_r2,
    "echo/wx915-r2": wx915_r2,
    "echo/ax713-r4": ax713_r4,
    "echo/bx582-r2": bx582_r2,
    "echo/ax163-r4": ax163_r4,
    "echo/wx117-r4": wx117_r4,
    "echo/bx277-r3": bx277_r3,
    "echo/bx270-r1": bx270_r1,
    "echo/hx375-r1": hx375_r1,
    "echo/tx254-r3": tx254_r3,
    "echo/wx132-r4": wx132_r4,
    "echo/px801-r2": px801_r2,
    "echo/tx485-r2": tx485_r2,
    "echo/px865-r1": px865_r1,
    "echo/px86-r2": px86_r2,
    "echo/tx736-r3": tx736_r3,
    "echo/hx975-r4": hx975_r4,
    "echo/tx820-r2": tx820_r2,
    "echo/bx282-r3": bx282_r3,
    "echo/tx957-r3": tx957_r3,
    "echo/bx539-r1": bx539_r1,
    "echo/hx266-r4": hx266_r4,
    "echo/tx551-r1": tx551_r1,
    "echo/bx455-r2": bx455_r2,
    "echo/px974-r2": px974_r2,
    "echo/tx560-r4": tx560_r4,
    "echo/tx763-r2": tx763_r2,
    "echo/hx197-r1": hx197_r1,
    "echo/hx298-r3": hx298_r3,
    "echo/px852-r3": px852_r3,
    "echo/px428-r4": px428_r4,
    "echo/ax631-r1": ax631_r1,
    "echo/tx240-r4": tx240_r4,
    "echo/px229-r2": px229_r2,
    "echo/wx92-r3": wx92_r3,
    "echo/ax321-r3": ax321_r3,
    "echo/bx865-r2": bx865_r2,
    "echo/px623-r1": px623_r1,
    "echo/ax746-r1": ax746_r1,
    "echo/wx115-r3": wx115_r3,
    "echo/bx621-r1": bx621_r1,
    "echo/tx574-r1": tx574_r1,
    "echo/bx99-r4": bx99_r4,
    "echo/ax755-r4": ax755_r4,
    "echo/ax66-r3": ax66_r3,
    "echo/ax300-r1": ax300_r1,
    "echo/bx353-r1": bx353_r1,
    "echo/wx3-r3": wx3_r3,
    "echo/wx470-r1": wx470_r1,
    "echo/tx225-r2": tx225_r2,
    "echo/tx250-r3": tx250_r3,
    "echo/bx529-r4": bx529_r4,
    "echo/wx657-r2": wx657_r2,
    "echo/hx643-r1": hx643_r1,
    "echo/ax628-r4": ax628_r4,
    "echo/bx780-r1": bx780_r1,
    "echo/hx297-r3": hx297_r3,
    "echo/bx710-r3": bx710_r3,
    "echo/wx615-r3": wx615_r3,
    "echo/hx965-r2": hx965_r2,
    "echo/wx37-r3": wx37_r3,
    "echo/hx481-r3": hx481_r3,
    "echo/bx219-r3": bx219_r3,
    "echo/px761-r1": px761_r1,
    "echo/hx593-r1": hx593_r1,
    "echo/hx544-r1": hx544_r1,
    "echo/ax530-r3": ax530_r3,
    "echo/hx963-r4": hx963_r4,
    "echo/hx307-r3": hx307_r3,
    "echo/ax612-r4": ax612_r4,
    "echo/tx800-r4": tx800_r4,
    "echo/hx366-r1": hx366_r1,
    "echo/bx557-r1": bx557_r1,
    "echo/tx973-r2": tx973_r2,
    "echo/tx428-r2": tx428_r2,
    "echo/px224-r3": px224_r3,
    "echo/px90-r3": px90_r3,
    "echo/hx83-r1": hx83_r1,
    "echo/bx964-r2": bx964_r2,
    "echo/bx382-r4": bx382_r4,
    "echo/hx198-r3": hx198_r3,
    "echo/hx739-r2": hx739_r2,
    "echo/ax933-r3": ax933_r3,
    "echo/px461-r3": px461_r3,
    "echo/tx955-r2": tx955_r2,
    "echo/tx36-r3": tx36_r3,
    "echo/bx864-r1": bx864_r1,
    "echo/bx62-r2": bx62_r2,
    "echo/wx466-r4": wx466_r4,
    "echo/tx596-r1": tx596_r1,
    "echo/hx250-r2": hx250_r2,
    "echo/bx539-r3": bx539_r3,
    "echo/tx186-r4": tx186_r4,
    "echo/wx298-r3": wx298_r3,
    "echo/px635-r4": px635_r4,
    "echo/ax87-r2": ax87_r2,
    "echo/tx508-r2": tx508_r2,
    "echo/px923-r4": px923_r4,
    "echo/wx254-r1": wx254_r1,
    "echo/bx157-r3": bx157_r3,
    "echo/tx749-r3": tx749_r3,
    "echo/px5-r2": px5_r2,
    "echo/hx564-r2": hx564_r2,
    "echo/hx482-r1": hx482_r1,
    "echo/px291-r1": px291_r1,
    "echo/tx387-r1": tx387_r1,
    "echo/ax860-r2": ax860_r2,
    "echo/bx809-r2": bx809_r2,
    "echo/bx355-r2": bx355_r2,
    "echo/bx281-r4": bx281_r4,
    "echo/bx924-r3": bx924_r3,
    "echo/px590-r2": px590_r2,
    "echo/ax918-r1": ax918_r1,
    "echo/ax486-r1": ax486_r1,
    "echo/hx263-r4": hx263_r4,
    "echo/ax110-r3": ax110_r3,
    "echo/ax592-r4": ax592_r4,
    "echo/ax993-r3": ax993_r3,
    "echo/wx959-r1": wx959_r1,
    "echo/px918-r4": px918_r4,
    "echo/px280-r2": px280_r2,
    "echo/tx245-r2": tx245_r2,
    "echo/bx143-r2": bx143_r2,
    "echo/px41-r3": px41_r3,
    "echo/px83-r3": px83_r3,
    "echo/bx606-r1": bx606_r1,
    "echo/tx187-r1": tx187_r1,
    "echo/wx664-r1": wx664_r1,
    "echo/hx481-r2": hx481_r2,
    "echo/ax995-r2": ax995_r2,
    "echo/hx646-r1": hx646_r1,
    "echo/px975-r4": px975_r4,
    "echo/bx678-r3": bx678_r3,
    "echo/ax44-r4": ax44_r4,
    "echo/ax965-r4": ax965_r4,
    "echo/tx860-r1": tx860_r1,
    "echo/px709-r4": px709_r4,
    "echo/wx240-r3": wx240_r3,
    "echo/tx745-r1": tx745_r1,
    "echo/px686-r3": px686_r3,
    "echo/px40-r1": px40_r1,
    "echo/wx882-r3": wx882_r3,
    "echo/px545-r3": px545_r3,
    "echo/wx700-r1": wx700_r1,
    "echo/wx948-r4": wx948_r4,
    "echo/wx262-r3": wx262_r3,
    "echo/ax159-r3": ax159_r3,
    "echo/bx610-r2": bx610_r2,
    "echo/ax629-r3": ax629_r3,
    "echo/bx227-r4": bx227_r4,
    "echo/px529-r2": px529_r2,
    "echo/wx529-r4": wx529_r4,
    "echo/wx4-r3": wx4_r3,
    "echo/hx362-r1": hx362_r1,
    "echo/ax280-r4": ax280_r4,
    "echo/wx875-r3": wx875_r3,
    "echo/bx602-r3": bx602_r3,
    "echo/hx291-r2": hx291_r2,
    "echo/bx243-r3": bx243_r3,
    "echo/px888-r4": px888_r4,
    "echo/ax162-r2": ax162_r2,
    "echo/px4-r2": px4_r2,
    "echo/tx743-r1": tx743_r1,
    "echo/hx314-r1": hx314_r1,
    "echo/ax14-r1": ax14_r1,
    "echo/px813-r1": px813_r1,
    "echo/hx413-r1": hx413_r1,
    "echo/hx662-r2": hx662_r2,
    "echo/ax668-r2": ax668_r2,
    "echo/tx820-r4": tx820_r4,
    "echo/ax38-r3": ax38_r3,
    "echo/tx375-r3": tx375_r3,
    "echo/bx556-r4": bx556_r4,
    "echo/wx475-r2": wx475_r2,
    "echo/wx24-r3": wx24_r3,
    "echo/wx624-r3": wx624_r3,
    "echo/px829-r4": px829_r4,
    "echo/tx946-r2": tx946_r2,
    "echo/tx996-r1": tx996_r1,
    "echo/hx753-r3": hx753_r3,
    "echo/bx921-r4": bx921_r4,
    "echo/hx182-r4": hx182_r4,
    "echo/ax381-r1": ax381_r1,
    "echo/bx614-r2": bx614_r2,
    "echo/tx408-r1": tx408_r1,
    "echo/hx223-r2": hx223_r2,
    "echo/px47-r1": px47_r1,
    "echo/ax713-r2": ax713_r2,
    "echo/ax981-r1": ax981_r1,
    "echo/ax802-r1": ax802_r1,
    "echo/tx909-r2": tx909_r2,
    "echo/px262-r4": px262_r4,
    "echo/hx474-r1": hx474_r1,
    "echo/hx717-r1": hx717_r1,
    "echo/px597-r4": px597_r4,
    "echo/px517-r4": px517_r4,
    "echo/ax694-r3": ax694_r3,
    "echo/bx421-r1": bx421_r1,
    "echo/wx939-r4": wx939_r4,
    "echo/hx127-r2": hx127_r2,
    "echo/bx46-r3": bx46_r3,
    "echo/wx589-r4": wx589_r4,
    "echo/wx641-r2": wx641_r2,
    "echo/tx978-r3": tx978_r3,
    "echo/hx733-r2": hx733_r2,
    "echo/wx805-r3": wx805_r3,
    "echo/wx911-r3": wx911_r3,
    "echo/ax648-r4": ax648_r4,
    "echo/bx851-r4": bx851_r4,
    "echo/tx944-r4": tx944_r4,
    "echo/ax125-r2": ax125_r2,
    "echo/px143-r3": px143_r3,
    "echo/px26-r4": px26_r4,
    "echo/px453-r1": px453_r1,
    "echo/tx122-r3": tx122_r3,
    "echo/tx679-r4": tx679_r4,
    "echo/hx848-r1": hx848_r1,
    "echo/tx140-r2": tx140_r2,
    "echo/ax540-r4": ax540_r4,
    "echo/tx449-r3": tx449_r3,
    "echo/tx23-r1": tx23_r1,
    "echo/ax305-r1": ax305_r1,
    "echo/ax283-r1": ax283_r1,
    "echo/px942-r4": px942_r4,
    "echo/tx298-r1": tx298_r1,
    "echo/tx281-r3": tx281_r3,
    "echo/px593-r1": px593_r1,
    "echo/ax205-r1": ax205_r1,
    "echo/hx839-r4": hx839_r4,
    "echo/px261-r3": px261_r3,
    "echo/ax646-r2": ax646_r2,
    "echo/ax69-r2": ax69_r2,
    "echo/ax345-r2": ax345_r2,
    "echo/px572-r2": px572_r2,
    "echo/ax826-r1": ax826_r1,
    "echo/bx955-r2": bx955_r2,
    "echo/tx804-r3": tx804_r3,
    "echo/ax870-r1": ax870_r1,
    "echo/wx836-r3": wx836_r3,
    "echo/wx679-r3": wx679_r3,
    "echo/ax108-r3": ax108_r3,
    "echo/wx165-r3": wx165_r3,
    "echo/px842-r1": px842_r1,
    "echo/tx201-r1": tx201_r1,
    "echo/bx934-r1": bx934_r1,
    "echo/ax673-r1": ax673_r1,
    "echo/ax288-r4": ax288_r4,
}
