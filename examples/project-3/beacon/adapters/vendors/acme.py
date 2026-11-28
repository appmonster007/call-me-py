"""Calibration adapters for Acme sensors.

Each adapter applies the vendor's gain and offset, then clamps the value to the range the
sensor is specified for. Models are looked up by ``"acme/<model>"``.
"""
from __future__ import annotations

from ...core import pipe
from ...models import Reading
from ..helpers import Adapter, bounded, scaled, shifted


def bx297_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, -0.42), lambda r: bounded(r, -24.8, 98.7))


def bx408_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0064), lambda r: shifted(r, 0.51), lambda r: bounded(r, -33.9, 90.2))


def ax178_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, -0.38), lambda r: bounded(r, -47.0, 116.6))


def hx160_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.27), lambda r: bounded(r, -42.6, 116.9))


def ax735_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, 0.33), lambda r: bounded(r, -39.4, 84.4))


def ax603_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, -0.39), lambda r: bounded(r, -34.8, 109.2))


def hx137_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0139), lambda r: shifted(r, -0.09), lambda r: bounded(r, -34.0, 98.0))


def hx683_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, -0.12), lambda r: bounded(r, -30.3, 119.2))


def hx844_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, 0.4), lambda r: bounded(r, -40.9, 107.4))


def tx815_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0139), lambda r: shifted(r, 0.5), lambda r: bounded(r, -46.2, 108.1))


def px955_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.4), lambda r: bounded(r, -49.7, 97.8))


def px313_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, 0.58), lambda r: bounded(r, -48.0, 116.9))


def wx970_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, 0.48), lambda r: bounded(r, -31.2, 116.4))


def px376_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, -0.09), lambda r: bounded(r, -24.7, 90.3))


def bx927_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, 0.16), lambda r: bounded(r, -38.3, 90.5))


def px444_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, -0.46), lambda r: bounded(r, -31.7, 118.6))


def bx351_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.39), lambda r: bounded(r, -51.4, 109.7))


def ax764_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, 0.56), lambda r: bounded(r, -49.9, 97.0))


def wx747_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, 0.39), lambda r: bounded(r, -56.2, 107.7))


def tx795_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, 0.25), lambda r: bounded(r, -22.1, 97.3))


def tx982_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, 0.6), lambda r: bounded(r, -56.2, 92.8))


def tx966_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, -0.35), lambda r: bounded(r, -54.7, 87.7))


def bx561_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, -0.52), lambda r: bounded(r, -57.0, 93.5))


def bx78_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, 0.36), lambda r: bounded(r, -56.5, 106.3))


def bx948_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, -0.52), lambda r: bounded(r, -27.9, 84.5))


def px553_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, 0.57), lambda r: bounded(r, -56.9, 118.9))


def ax343_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, 0.16), lambda r: bounded(r, -51.2, 118.2))


def hx132_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, -0.31), lambda r: bounded(r, -47.2, 96.9))


def ax826_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, 0.44), lambda r: bounded(r, -56.6, 114.3))


def wx117_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, 0.33), lambda r: bounded(r, -26.4, 90.7))


def bx213_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, -0.26), lambda r: bounded(r, -43.7, 95.6))


def tx390_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9973), lambda r: shifted(r, 0.39), lambda r: bounded(r, -54.9, 100.1))


def ax915_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, -0.51), lambda r: bounded(r, -25.4, 89.7))


def ax448_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, -0.03), lambda r: bounded(r, -56.9, 112.3))


def ax535_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.41), lambda r: bounded(r, -26.0, 91.5))


def tx990_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, -0.54), lambda r: bounded(r, -26.2, 110.0))


def wx831_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, -0.02), lambda r: bounded(r, -28.7, 92.2))


def bx541_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, 0.54), lambda r: bounded(r, -22.9, 83.0))


def ax430_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, 0.12), lambda r: bounded(r, -59.5, 103.8))


def wx734_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, 0.26), lambda r: bounded(r, -22.4, 95.7))


def hx123_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.45), lambda r: bounded(r, -34.7, 85.7))


def px26_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.39), lambda r: bounded(r, -53.9, 93.5))


def hx534_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, -0.19), lambda r: bounded(r, -31.2, 116.4))


def ax120_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, -0.24), lambda r: bounded(r, -30.4, 116.5))


def wx286_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, -0.29), lambda r: bounded(r, -40.1, 94.0))


def px436_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, 0.36), lambda r: bounded(r, -48.2, 82.0))


def wx729_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.26), lambda r: bounded(r, -44.3, 115.7))


def ax824_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, -0.03), lambda r: bounded(r, -39.1, 106.1))


def bx749_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, -0.21), lambda r: bounded(r, -22.2, 102.9))


def tx921_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, -0.34), lambda r: bounded(r, -57.5, 108.9))


def bx300_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, -0.32), lambda r: bounded(r, -35.1, 106.4))


def bx921_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.985), lambda r: shifted(r, 0.5), lambda r: bounded(r, -28.2, 111.1))


def px724_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, 0.05), lambda r: bounded(r, -37.1, 81.2))


def ax188_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, 0.22), lambda r: bounded(r, -32.9, 114.0))


def wx44_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, 0.55), lambda r: bounded(r, -33.5, 88.2))


def tx111_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, 0.43), lambda r: bounded(r, -33.8, 114.1))


def px188_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.2), lambda r: bounded(r, -34.6, 107.1))


def tx393_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.48), lambda r: bounded(r, -58.2, 92.2))


def px961_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, 0.54), lambda r: bounded(r, -21.2, 86.1))


def bx236_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, -0.1), lambda r: bounded(r, -40.9, 111.4))


def ax264_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, 0.34), lambda r: bounded(r, -48.9, 93.8))


def bx402_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, 0.1), lambda r: bounded(r, -40.4, 101.1))


def wx714_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9931), lambda r: shifted(r, 0.48), lambda r: bounded(r, -47.3, 90.1))


def tx731_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, -0.27), lambda r: bounded(r, -48.1, 102.2))


def wx145_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, -0.34), lambda r: bounded(r, -55.2, 113.6))


def hx25_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, -0.16), lambda r: bounded(r, -44.8, 106.9))


def ax152_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, -0.56), lambda r: bounded(r, -45.6, 92.2))


def wx95_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, -0.56), lambda r: bounded(r, -40.2, 99.9))


def bx973_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, -0.27), lambda r: bounded(r, -59.2, 109.8))


def px463_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, 0.19), lambda r: bounded(r, -26.8, 116.6))


def px28_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, 0.18), lambda r: bounded(r, -46.3, 86.3))


def bx810_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, 0.29), lambda r: bounded(r, -58.8, 113.2))


def ax345_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, 0.26), lambda r: bounded(r, -40.2, 92.6))


def hx813_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9973), lambda r: shifted(r, 0.12), lambda r: bounded(r, -28.9, 100.5))


def bx63_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, -0.6), lambda r: bounded(r, -29.9, 111.9))


def wx715_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, -0.28), lambda r: bounded(r, -32.9, 82.6))


def ax513_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, -0.56), lambda r: bounded(r, -42.2, 109.5))


def bx141_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, -0.56), lambda r: bounded(r, -41.5, 110.7))


def tx797_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, 0.11), lambda r: bounded(r, -42.9, 118.2))


def px811_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, 0.37), lambda r: bounded(r, -26.9, 102.9))


def tx905_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, -0.07), lambda r: bounded(r, -53.9, 116.1))


def px707_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0082), lambda r: shifted(r, -0.32), lambda r: bounded(r, -38.7, 111.1))


def px719_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.12), lambda r: bounded(r, -58.1, 110.1))


def px349_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, 0.43), lambda r: bounded(r, -44.9, 89.8))


def hx810_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, -0.02), lambda r: bounded(r, -31.2, 107.5))


def wx6_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, 0.32), lambda r: bounded(r, -21.8, 119.9))


def bx63_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, 0.04), lambda r: bounded(r, -21.0, 100.6))


def px391_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, 0.58), lambda r: bounded(r, -53.6, 92.5))


def ax223_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, -0.27), lambda r: bounded(r, -37.5, 91.3))


def px632_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, -0.3), lambda r: bounded(r, -59.6, 94.8))


def wx632_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, -0.54), lambda r: bounded(r, -56.4, 111.3))


def tx667_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, 0.41), lambda r: bounded(r, -39.7, 80.0))


def px316_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, -0.39), lambda r: bounded(r, -35.5, 85.3))


def px136_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, 0.04), lambda r: bounded(r, -48.9, 104.4))


def wx209_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, -0.22), lambda r: bounded(r, -41.4, 108.7))


def hx621_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, -0.46), lambda r: bounded(r, -59.3, 99.0))


def hx114_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.21), lambda r: bounded(r, -21.0, 83.1))


def wx947_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, -0.19), lambda r: bounded(r, -35.8, 115.6))


def wx422_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.09), lambda r: bounded(r, -24.1, 81.9))


def bx920_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, 0.34), lambda r: bounded(r, -41.4, 100.3))


def tx608_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.13), lambda r: bounded(r, -32.8, 93.9))


def bx244_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, 0.29), lambda r: bounded(r, -25.6, 111.3))


def ax418_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, -0.25), lambda r: bounded(r, -37.1, 109.7))


def tx722_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, 0.18), lambda r: bounded(r, -45.5, 96.2))


def hx36_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, -0.41), lambda r: bounded(r, -39.7, 105.6))


def wx453_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, -0.23), lambda r: bounded(r, -49.9, 97.5))


def wx100_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.29), lambda r: bounded(r, -51.9, 83.4))


def px125_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.31), lambda r: bounded(r, -28.6, 108.1))


def px985_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, -0.25), lambda r: bounded(r, -47.7, 113.5))


def ax401_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.31), lambda r: bounded(r, -43.4, 111.9))


def hx494_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, 0.02), lambda r: bounded(r, -51.2, 83.7))


def px63_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, 0.09), lambda r: bounded(r, -43.2, 90.4))


def wx467_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, -0.17), lambda r: bounded(r, -59.3, 106.9))


def px156_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, -0.02), lambda r: bounded(r, -20.7, 86.7))


def bx119_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, -0.38), lambda r: bounded(r, -46.8, 83.7))


def ax969_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, 0.19), lambda r: bounded(r, -25.0, 109.8))


def hx368_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.015), lambda r: shifted(r, 0.08), lambda r: bounded(r, -54.4, 109.9))


def hx624_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, -0.32), lambda r: bounded(r, -36.3, 89.0))


def bx754_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, 0.25), lambda r: bounded(r, -50.7, 83.0))


def tx932_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, -0.46), lambda r: bounded(r, -57.8, 113.6))


def wx413_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.51), lambda r: bounded(r, -47.2, 108.4))


def hx809_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, 0.47), lambda r: bounded(r, -28.8, 95.6))


def hx263_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, 0.53), lambda r: bounded(r, -44.3, 91.2))


def tx985_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, 0.16), lambda r: bounded(r, -24.5, 80.7))


def tx920_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.3), lambda r: bounded(r, -33.6, 86.2))


def ax310_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, 0.36), lambda r: bounded(r, -53.0, 93.9))


def wx416_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, 0.41), lambda r: bounded(r, -34.8, 85.4))


def tx80_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, 0.42), lambda r: bounded(r, -52.5, 92.1))


def bx10_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, -0.41), lambda r: bounded(r, -32.2, 108.4))


def px696_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, 0.27), lambda r: bounded(r, -35.8, 97.8))


def wx35_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, -0.31), lambda r: bounded(r, -40.3, 105.0))


def px443_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, -0.35), lambda r: bounded(r, -32.0, 107.2))


def hx333_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, -0.05), lambda r: bounded(r, -45.0, 103.1))


def wx219_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, 0.46), lambda r: bounded(r, -33.9, 89.9))


def wx236_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9995), lambda r: shifted(r, 0.11), lambda r: bounded(r, -20.7, 87.3))


def ax663_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, -0.04), lambda r: bounded(r, -47.0, 98.0))


def bx247_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.39), lambda r: bounded(r, -21.5, 107.2))


def ax735_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, -0.41), lambda r: bounded(r, -25.9, 108.0))


def hx620_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, 0.27), lambda r: bounded(r, -48.3, 92.9))


def tx871_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, 0.53), lambda r: bounded(r, -32.9, 111.9))


def tx385_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.16), lambda r: bounded(r, -52.3, 110.2))


def px434_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, -0.32), lambda r: bounded(r, -30.9, 118.4))


def hx848_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, 0.39), lambda r: bounded(r, -42.9, 110.7))


def tx517_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.05), lambda r: bounded(r, -45.2, 110.1))


def wx725_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, -0.16), lambda r: bounded(r, -44.4, 103.4))


def hx911_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, -0.48), lambda r: bounded(r, -29.6, 81.7))


def px815_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9864), lambda r: shifted(r, 0.24), lambda r: bounded(r, -53.1, 102.4))


def tx56_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, -0.51), lambda r: bounded(r, -52.6, 88.2))


def wx811_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0037), lambda r: shifted(r, -0.12), lambda r: bounded(r, -32.3, 118.0))


def bx490_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, -0.52), lambda r: bounded(r, -25.6, 83.7))


def tx160_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, 0.44), lambda r: bounded(r, -23.7, 112.6))


def tx238_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, -0.45), lambda r: bounded(r, -36.0, 85.9))


def bx837_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, 0.45), lambda r: bounded(r, -26.1, 96.1))


def wx335_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, 0.14), lambda r: bounded(r, -43.9, 92.2))


def bx234_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, 0.35), lambda r: bounded(r, -50.1, 90.9))


def bx430_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.52), lambda r: bounded(r, -25.8, 84.9))


def tx507_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, -0.48), lambda r: bounded(r, -38.5, 114.8))


def ax976_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, -0.09), lambda r: bounded(r, -48.5, 106.1))


def hx190_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, -0.08), lambda r: bounded(r, -52.0, 85.0))


def bx612_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, 0.33), lambda r: bounded(r, -54.7, 99.4))


def wx107_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.38), lambda r: bounded(r, -33.8, 94.5))


def ax874_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, 0.43), lambda r: bounded(r, -54.0, 98.5))


def tx655_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, -0.09), lambda r: bounded(r, -54.7, 102.3))


def ax444_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0082), lambda r: shifted(r, 0.26), lambda r: bounded(r, -49.2, 90.7))


def px498_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, -0.46), lambda r: bounded(r, -57.9, 97.0))


def ax182_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, 0.4), lambda r: bounded(r, -36.8, 111.0))


def ax670_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, 0.47), lambda r: bounded(r, -22.4, 108.4))


def wx320_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0037), lambda r: shifted(r, -0.29), lambda r: bounded(r, -49.6, 83.8))


def ax979_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, 0.21), lambda r: bounded(r, -40.3, 92.4))


def hx600_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, 0.06), lambda r: bounded(r, -36.2, 117.8))


def px416_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, 0.33), lambda r: bounded(r, -45.8, 102.9))


def px181_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, 0.22), lambda r: bounded(r, -39.0, 109.9))


def ax229_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, 0.24), lambda r: bounded(r, -36.0, 117.7))


def tx247_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, 0.31), lambda r: bounded(r, -42.4, 84.6))


def wx690_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, -0.49), lambda r: bounded(r, -51.3, 106.4))


def ax955_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, 0.13), lambda r: bounded(r, -22.4, 102.1))


def ax103_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, -0.6), lambda r: bounded(r, -32.2, 105.1))


def bx380_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, 0.32), lambda r: bounded(r, -45.0, 108.3))


def tx598_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, 0.56), lambda r: bounded(r, -37.5, 91.2))


def ax263_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, -0.06), lambda r: bounded(r, -33.8, 102.0))


def px464_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, 0.02), lambda r: bounded(r, -37.0, 92.5))


def hx424_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, 0.03), lambda r: bounded(r, -39.9, 93.9))


def tx783_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, -0.31), lambda r: bounded(r, -30.4, 108.4))


def ax248_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, 0.02), lambda r: bounded(r, -55.0, 96.4))


def px339_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, 0.52), lambda r: bounded(r, -45.0, 99.3))


def bx800_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, -0.44), lambda r: bounded(r, -43.8, 112.1))


def wx648_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, 0.23), lambda r: bounded(r, -43.7, 102.5))


def wx640_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, -0.51), lambda r: bounded(r, -35.4, 86.1))


def wx414_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, 0.52), lambda r: bounded(r, -25.3, 109.5))


def px780_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, 0.08), lambda r: bounded(r, -54.9, 81.7))


def px555_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, 0.44), lambda r: bounded(r, -26.8, 104.4))


def hx705_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, -0.34), lambda r: bounded(r, -20.7, 90.3))


def px724_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, 0.18), lambda r: bounded(r, -40.7, 92.0))


def bx358_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, 0.13), lambda r: bounded(r, -57.6, 119.7))


def hx517_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, 0.35), lambda r: bounded(r, -31.2, 103.0))


def px989_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, -0.13), lambda r: bounded(r, -37.1, 119.9))


def wx62_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, 0.06), lambda r: bounded(r, -57.6, 86.5))


def tx646_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0135), lambda r: shifted(r, -0.56), lambda r: bounded(r, -33.8, 86.3))


def hx638_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, -0.13), lambda r: bounded(r, -36.3, 87.6))


def hx74_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, -0.31), lambda r: bounded(r, -34.0, 108.2))


def ax548_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, 0.57), lambda r: bounded(r, -25.0, 116.5))


def hx824_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, 0.22), lambda r: bounded(r, -42.5, 97.7))


def ax654_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, 0.19), lambda r: bounded(r, -32.1, 96.1))


def tx504_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.09), lambda r: bounded(r, -50.4, 84.5))


def bx708_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, -0.58), lambda r: bounded(r, -51.5, 90.0))


def ax518_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, 0.28), lambda r: bounded(r, -43.3, 101.7))


def px542_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, -0.08), lambda r: bounded(r, -41.8, 100.9))


def wx275_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, 0.54), lambda r: bounded(r, -58.8, 106.1))


def bx435_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.4), lambda r: bounded(r, -49.7, 99.3))


def hx598_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9879), lambda r: shifted(r, 0.15), lambda r: bounded(r, -24.7, 111.1))


def px623_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, -0.51), lambda r: bounded(r, -37.1, 95.1))


def bx342_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, 0.42), lambda r: bounded(r, -51.3, 84.7))


def ax246_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, 0.43), lambda r: bounded(r, -46.1, 103.8))


def wx706_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, 0.52), lambda r: bounded(r, -22.6, 95.5))


def ax132_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, -0.16), lambda r: bounded(r, -30.4, 114.4))


def bx16_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, -0.33), lambda r: bounded(r, -53.1, 110.6))


def px946_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, 0.31), lambda r: bounded(r, -50.7, 107.3))


def ax937_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, 0.07), lambda r: bounded(r, -50.8, 104.0))


def hx308_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, -0.06), lambda r: bounded(r, -57.9, 114.7))


def tx700_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0082), lambda r: shifted(r, -0.2), lambda r: bounded(r, -57.5, 82.4))


def tx456_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, 0.38), lambda r: bounded(r, -57.0, 83.8))


def ax802_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, 0.28), lambda r: bounded(r, -47.6, 95.1))


def bx61_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.14), lambda r: bounded(r, -51.9, 91.8))


def ax35_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, -0.19), lambda r: bounded(r, -38.3, 83.8))


def tx249_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, 0.26), lambda r: bounded(r, -35.0, 117.9))


def ax819_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, 0.24), lambda r: bounded(r, -22.0, 84.7))


def tx614_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, 0.1), lambda r: bounded(r, -42.1, 117.6))


def px749_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, 0.33), lambda r: bounded(r, -58.6, 86.6))


def ax890_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, -0.04), lambda r: bounded(r, -39.1, 104.1))


def ax519_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, 0.53), lambda r: bounded(r, -37.2, 91.2))


def tx200_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, -0.44), lambda r: bounded(r, -58.8, 81.3))


def tx851_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, -0.53), lambda r: bounded(r, -22.0, 104.0))


def wx360_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, 0.44), lambda r: bounded(r, -41.9, 114.7))


def hx601_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0082), lambda r: shifted(r, -0.38), lambda r: bounded(r, -25.3, 94.4))


def wx868_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, 0.25), lambda r: bounded(r, -42.1, 114.9))


def px94_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, -0.09), lambda r: bounded(r, -57.6, 104.7))


def tx178_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, 0.25), lambda r: bounded(r, -47.4, 81.5))


def tx946_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, 0.47), lambda r: bounded(r, -43.2, 114.1))


def ax251_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, -0.53), lambda r: bounded(r, -46.7, 119.5))


def wx503_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.05), lambda r: bounded(r, -55.7, 105.5))


def wx556_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, -0.49), lambda r: bounded(r, -33.4, 108.6))


def ax563_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, -0.21), lambda r: bounded(r, -38.2, 88.3))


def ax961_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, 0.6), lambda r: bounded(r, -34.9, 94.5))


def ax830_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9905), lambda r: shifted(r, 0.3), lambda r: bounded(r, -26.2, 112.7))


def ax163_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, -0.04), lambda r: bounded(r, -38.1, 106.0))


def bx291_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9963), lambda r: shifted(r, -0.48), lambda r: bounded(r, -40.5, 102.3))


def hx180_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, -0.3), lambda r: bounded(r, -40.7, 105.7))


def tx859_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, 0.13), lambda r: bounded(r, -32.3, 96.7))


def bx83_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, 0.17), lambda r: bounded(r, -35.0, 97.7))


def wx91_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, 0.38), lambda r: bounded(r, -44.7, 117.9))


def tx569_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, 0.07), lambda r: bounded(r, -59.6, 93.9))


def tx235_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, 0.07), lambda r: bounded(r, -40.9, 103.0))


def bx282_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, -0.16), lambda r: bounded(r, -23.7, 102.7))


def tx675_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, -0.28), lambda r: bounded(r, -36.7, 90.3))


def tx704_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, -0.16), lambda r: bounded(r, -42.7, 103.4))


def hx389_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, 0.52), lambda r: bounded(r, -47.4, 112.8))


def px308_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, -0.55), lambda r: bounded(r, -48.3, 91.7))


def hx646_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, 0.12), lambda r: bounded(r, -52.3, 95.9))


def tx706_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, 0.36), lambda r: bounded(r, -29.9, 115.1))


def wx61_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, 0.11), lambda r: bounded(r, -48.6, 91.9))


def px613_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, 0.52), lambda r: bounded(r, -42.8, 110.8))


def px714_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, -0.35), lambda r: bounded(r, -53.3, 110.1))


def bx528_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, 0.55), lambda r: bounded(r, -36.9, 115.7))


def ax321_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, -0.36), lambda r: bounded(r, -41.5, 104.1))


def hx538_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, -0.14), lambda r: bounded(r, -41.6, 98.2))


def tx482_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, 0.08), lambda r: bounded(r, -43.4, 86.8))


def bx473_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, -0.6), lambda r: bounded(r, -42.1, 117.2))


def ax126_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, -0.23), lambda r: bounded(r, -47.3, 84.6))


def hx913_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, 0.18), lambda r: bounded(r, -40.6, 85.9))


def hx131_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, 0.17), lambda r: bounded(r, -37.4, 109.9))


def hx659_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, 0.32), lambda r: bounded(r, -52.8, 103.6))


def px926_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, 0.39), lambda r: bounded(r, -56.4, 90.7))


def bx552_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, 0.28), lambda r: bounded(r, -57.6, 99.0))


def ax191_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, -0.14), lambda r: bounded(r, -53.4, 119.8))


def ax618_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, 0.1), lambda r: bounded(r, -49.9, 101.4))


def tx737_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, -0.41), lambda r: bounded(r, -35.1, 114.1))


def ax177_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, -0.51), lambda r: bounded(r, -39.9, 90.8))


def bx744_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, -0.2), lambda r: bounded(r, -24.9, 102.4))


def tx461_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, 0.32), lambda r: bounded(r, -55.7, 93.4))


def tx85_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, 0.18), lambda r: bounded(r, -39.7, 83.7))


def hx73_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, -0.36), lambda r: bounded(r, -57.5, 110.6))


def hx930_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, -0.36), lambda r: bounded(r, -39.5, 106.9))


def hx463_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, 0.08), lambda r: bounded(r, -48.2, 106.8))


def tx282_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, -0.03), lambda r: bounded(r, -41.8, 118.9))


def px454_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, -0.14), lambda r: bounded(r, -52.4, 112.2))


def hx247_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, 0.27), lambda r: bounded(r, -39.4, 87.8))


def px913_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, -0.46), lambda r: bounded(r, -51.0, 103.5))


def tx148_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, 0.58), lambda r: bounded(r, -27.3, 97.8))


def bx937_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, -0.31), lambda r: bounded(r, -32.9, 83.1))


def hx703_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, -0.47), lambda r: bounded(r, -35.2, 96.1))


def px647_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, 0.55), lambda r: bounded(r, -46.2, 119.5))


def ax52_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, 0.43), lambda r: bounded(r, -53.6, 90.3))


def hx653_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, -0.53), lambda r: bounded(r, -55.2, 82.1))


def bx691_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, -0.09), lambda r: bounded(r, -40.3, 99.4))


def ax173_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, 0.44), lambda r: bounded(r, -27.0, 119.6))


def bx425_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, 0.1), lambda r: bounded(r, -22.3, 115.6))


def wx229_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, -0.32), lambda r: bounded(r, -23.9, 98.5))


def wx740_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, -0.03), lambda r: bounded(r, -38.7, 117.6))


def hx480_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, 0.53), lambda r: bounded(r, -53.8, 112.8))


def hx113_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.985), lambda r: shifted(r, -0.4), lambda r: bounded(r, -26.9, 99.6))


def wx652_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, -0.3), lambda r: bounded(r, -33.7, 97.4))


def bx409_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, -0.09), lambda r: bounded(r, -30.8, 90.6))


def tx120_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, 0.27), lambda r: bounded(r, -34.7, 90.7))


def tx328_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, 0.31), lambda r: bounded(r, -55.9, 101.1))


def px625_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, 0.32), lambda r: bounded(r, -37.3, 84.9))


def ax219_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, -0.56), lambda r: bounded(r, -32.5, 99.1))


def bx115_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, 0.59), lambda r: bounded(r, -38.4, 99.9))


def ax95_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, 0.57), lambda r: bounded(r, -22.3, 81.9))


def tx271_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, 0.54), lambda r: bounded(r, -58.6, 89.6))


def hx397_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, -0.05), lambda r: bounded(r, -41.7, 111.2))


def tx627_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, 0.07), lambda r: bounded(r, -25.7, 91.0))


def hx192_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, 0.19), lambda r: bounded(r, -29.8, 96.8))


def hx178_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, -0.15), lambda r: bounded(r, -47.8, 119.9))


def tx440_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, 0.1), lambda r: bounded(r, -25.4, 91.3))


def px927_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, 0.52), lambda r: bounded(r, -58.6, 88.3))


def wx420_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.43), lambda r: bounded(r, -58.2, 113.8))


def hx197_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, 0.59), lambda r: bounded(r, -57.0, 118.0))


def px122_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, 0.36), lambda r: bounded(r, -34.5, 106.3))


def px506_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, -0.23), lambda r: bounded(r, -29.8, 84.8))


def ax773_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, -0.57), lambda r: bounded(r, -50.2, 116.2))


def px769_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, -0.55), lambda r: bounded(r, -23.7, 87.6))


def ax575_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, -0.3), lambda r: bounded(r, -44.5, 105.4))


def hx426_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, -0.24), lambda r: bounded(r, -38.2, 104.0))


def wx499_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, 0.27), lambda r: bounded(r, -43.4, 89.7))


def wx887_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, -0.22), lambda r: bounded(r, -46.9, 120.0))


def bx536_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, -0.45), lambda r: bounded(r, -27.8, 118.4))


def px153_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, 0.18), lambda r: bounded(r, -57.0, 111.6))


def hx553_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, 0.52), lambda r: bounded(r, -40.1, 99.3))


def hx829_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9984), lambda r: shifted(r, 0.1), lambda r: bounded(r, -24.0, 105.8))


def wx266_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, -0.59), lambda r: bounded(r, -57.3, 97.1))


def wx95_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, -0.58), lambda r: bounded(r, -55.5, 91.8))


def bx95_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, 0.01), lambda r: bounded(r, -41.7, 114.0))


def wx138_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, 0.4), lambda r: bounded(r, -22.1, 104.2))


def px590_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, 0.53), lambda r: bounded(r, -38.8, 99.3))


def wx123_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, 0.14), lambda r: bounded(r, -38.9, 94.4))


def tx136_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, 0.53), lambda r: bounded(r, -20.9, 83.3))


def tx326_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, 0.13), lambda r: bounded(r, -48.0, 101.4))


def bx567_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, -0.27), lambda r: bounded(r, -48.3, 82.1))


def ax501_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, 0.28), lambda r: bounded(r, -31.8, 100.3))


def hx859_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, 0.01), lambda r: bounded(r, -39.6, 84.8))


def bx160_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, 0.09), lambda r: bounded(r, -38.9, 106.1))


def bx246_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, -0.07), lambda r: bounded(r, -46.1, 85.9))


def bx265_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.54), lambda r: bounded(r, -50.7, 88.8))


def ax616_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, -0.4), lambda r: bounded(r, -25.4, 82.2))


def tx86_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, 0.16), lambda r: bounded(r, -43.6, 119.1))


def tx410_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, 0.52), lambda r: bounded(r, -46.6, 80.3))


def hx433_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0021), lambda r: shifted(r, 0.34), lambda r: bounded(r, -44.5, 108.3))


def bx505_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, -0.18), lambda r: bounded(r, -35.9, 113.9))


def hx136_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, 0.47), lambda r: bounded(r, -48.1, 95.9))


def hx34_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, 0.18), lambda r: bounded(r, -57.4, 94.1))


def bx661_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, -0.4), lambda r: bounded(r, -37.1, 86.4))


def wx945_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0062), lambda r: shifted(r, 0.24), lambda r: bounded(r, -26.1, 111.8))


def wx874_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.49), lambda r: bounded(r, -55.9, 115.5))


def bx622_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, -0.6), lambda r: bounded(r, -48.6, 93.1))


def hx60_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, -0.53), lambda r: bounded(r, -20.4, 103.8))


def tx768_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, -0.27), lambda r: bounded(r, -50.3, 96.4))


def tx732_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, 0.05), lambda r: bounded(r, -38.6, 111.3))


def tx732_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, 0.53), lambda r: bounded(r, -45.4, 115.4))


def px916_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, -0.46), lambda r: bounded(r, -57.6, 103.0))


def px681_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, -0.05), lambda r: bounded(r, -25.0, 90.9))


def bx32_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, -0.18), lambda r: bounded(r, -56.0, 119.5))


def tx723_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, -0.27), lambda r: bounded(r, -22.9, 90.4))


def tx896_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.01), lambda r: bounded(r, -52.9, 83.2))


def bx171_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, -0.33), lambda r: bounded(r, -56.5, 89.2))


def ax619_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, 0.15), lambda r: bounded(r, -39.1, 112.7))


def bx454_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, -0.31), lambda r: bounded(r, -56.8, 92.0))


def ax155_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.09), lambda r: bounded(r, -33.9, 83.1))


def tx25_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, 0.33), lambda r: bounded(r, -49.8, 91.6))


def bx834_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, -0.08), lambda r: bounded(r, -37.5, 86.7))


def tx622_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, 0.08), lambda r: bounded(r, -31.8, 118.5))


def ax693_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, -0.22), lambda r: bounded(r, -39.1, 93.8))


def wx341_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.46), lambda r: bounded(r, -40.3, 82.9))


def px89_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, 0.06), lambda r: bounded(r, -51.2, 90.0))


def tx53_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, -0.47), lambda r: bounded(r, -43.5, 105.2))


def wx578_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9864), lambda r: shifted(r, -0.5), lambda r: bounded(r, -20.5, 105.4))


def bx799_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0024), lambda r: shifted(r, -0.54), lambda r: bounded(r, -48.8, 95.2))


def bx745_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, 0.42), lambda r: bounded(r, -34.5, 118.4))


def bx523_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, -0.36), lambda r: bounded(r, -47.6, 100.2))


def hx48_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.01), lambda r: bounded(r, -35.7, 100.6))


def px206_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0047), lambda r: shifted(r, -0.14), lambda r: bounded(r, -51.2, 88.0))


def wx277_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.49), lambda r: bounded(r, -53.9, 92.6))


def bx791_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, 0.28), lambda r: bounded(r, -27.6, 106.8))


def bx697_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, 0.39), lambda r: bounded(r, -46.1, 90.5))


def wx647_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, -0.46), lambda r: bounded(r, -40.9, 80.6))


def ax960_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, -0.45), lambda r: bounded(r, -23.7, 83.1))


def ax449_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, -0.23), lambda r: bounded(r, -21.0, 103.8))


def tx464_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.37), lambda r: bounded(r, -54.5, 92.5))


def wx378_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, 0.3), lambda r: bounded(r, -58.5, 80.9))


def hx862_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.18), lambda r: bounded(r, -44.4, 109.2))


def hx341_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, -0.14), lambda r: bounded(r, -27.4, 112.1))


def px476_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, -0.01), lambda r: bounded(r, -35.4, 107.6))


def tx515_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, 0.01), lambda r: bounded(r, -21.7, 112.7))


def wx963_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, 0.17), lambda r: bounded(r, -41.1, 90.4))


def px615_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, -0.12), lambda r: bounded(r, -38.8, 85.8))


def px850_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, -0.3), lambda r: bounded(r, -47.7, 110.4))


def ax564_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, 0.49), lambda r: bounded(r, -39.0, 95.3))


def px59_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, -0.55), lambda r: bounded(r, -40.9, 98.7))


def tx812_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, -0.16), lambda r: bounded(r, -44.2, 117.9))


def tx341_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, -0.08), lambda r: bounded(r, -25.1, 101.1))


def wx962_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9938), lambda r: shifted(r, 0.5), lambda r: bounded(r, -54.7, 82.3))


def tx16_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, -0.23), lambda r: bounded(r, -39.6, 88.8))


def bx824_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, 0.34), lambda r: bounded(r, -59.0, 94.6))


def bx994_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, 0.17), lambda r: bounded(r, -47.5, 115.8))


def bx447_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0075), lambda r: shifted(r, -0.13), lambda r: bounded(r, -34.6, 97.2))


def px801_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, 0.31), lambda r: bounded(r, -49.4, 110.3))


def px49_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, 0.03), lambda r: bounded(r, -59.7, 83.2))


def ax284_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, -0.58), lambda r: bounded(r, -35.2, 85.1))


def wx269_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, -0.07), lambda r: bounded(r, -30.5, 89.9))


def wx188_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, 0.43), lambda r: bounded(r, -43.1, 88.5))


def hx981_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, -0.31), lambda r: bounded(r, -40.8, 93.4))


def wx717_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, 0.1), lambda r: bounded(r, -34.8, 102.3))


def tx268_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.31), lambda r: bounded(r, -47.5, 91.0))


def px681_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, 0.48), lambda r: bounded(r, -54.9, 118.8))


def tx618_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, -0.28), lambda r: bounded(r, -30.0, 96.1))


def px391_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, -0.09), lambda r: bounded(r, -59.6, 89.7))


def ax158_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.15), lambda r: bounded(r, -45.8, 107.0))


def tx47_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, -0.29), lambda r: bounded(r, -50.4, 107.4))


def tx951_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, 0.19), lambda r: bounded(r, -22.5, 114.2))


def wx184_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, 0.39), lambda r: bounded(r, -45.0, 80.2))


def ax837_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, 0.57), lambda r: bounded(r, -49.3, 91.9))


def ax944_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, -0.22), lambda r: bounded(r, -32.3, 109.9))


def px884_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, 0.26), lambda r: bounded(r, -35.7, 114.7))


def px879_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.31), lambda r: bounded(r, -47.0, 89.8))


def px869_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, 0.29), lambda r: bounded(r, -56.4, 107.5))


def wx499_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9893), lambda r: shifted(r, 0.08), lambda r: bounded(r, -51.8, 112.7))


def hx672_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.38), lambda r: bounded(r, -50.2, 89.3))


def wx813_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, 0.39), lambda r: bounded(r, -48.8, 119.8))


def px201_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, -0.08), lambda r: bounded(r, -29.1, 85.7))


def tx218_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, -0.33), lambda r: bounded(r, -38.3, 86.9))


def hx246_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, 0.4), lambda r: bounded(r, -28.3, 93.0))


def wx264_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, -0.04), lambda r: bounded(r, -29.7, 106.5))


def hx978_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, -0.59), lambda r: bounded(r, -38.6, 111.0))


def px831_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9984), lambda r: shifted(r, 0.13), lambda r: bounded(r, -31.3, 98.2))


def wx986_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9915), lambda r: shifted(r, 0.34), lambda r: bounded(r, -37.1, 110.9))


def hx186_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, -0.22), lambda r: bounded(r, -47.2, 88.4))


def px711_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, -0.12), lambda r: bounded(r, -56.7, 97.4))


def tx599_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, -0.24), lambda r: bounded(r, -54.5, 91.0))


def bx886_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, 0.09), lambda r: bounded(r, -31.6, 91.2))


def tx258_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, 0.29), lambda r: bounded(r, -21.2, 96.9))


def bx406_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, -0.22), lambda r: bounded(r, -21.5, 103.4))


def tx925_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, -0.58), lambda r: bounded(r, -28.9, 80.5))


def wx773_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, 0.36), lambda r: bounded(r, -50.5, 95.8))


def px661_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, 0.58), lambda r: bounded(r, -28.6, 117.2))


def hx870_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.31), lambda r: bounded(r, -40.5, 119.0))


def ax258_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9864), lambda r: shifted(r, 0.48), lambda r: bounded(r, -41.5, 93.1))


def tx183_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0036), lambda r: shifted(r, 0.11), lambda r: bounded(r, -42.1, 82.9))


def px702_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, 0.47), lambda r: bounded(r, -44.9, 97.5))


def hx884_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, -0.5), lambda r: bounded(r, -43.0, 113.2))


def tx706_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, 0.23), lambda r: bounded(r, -51.3, 99.7))


def px620_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, -0.27), lambda r: bounded(r, -24.2, 91.3))


def bx727_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, 0.5), lambda r: bounded(r, -45.5, 95.8))


def wx764_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.13), lambda r: bounded(r, -27.2, 111.8))


def tx84_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, 0.39), lambda r: bounded(r, -34.0, 106.9))


def hx805_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.11), lambda r: bounded(r, -40.8, 88.4))


def bx443_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, -0.26), lambda r: bounded(r, -55.5, 117.1))


def ax360_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.32), lambda r: bounded(r, -46.3, 84.7))


def ax497_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, -0.17), lambda r: bounded(r, -42.2, 97.2))


def px269_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, 0.17), lambda r: bounded(r, -26.8, 93.3))


def hx29_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, 0.23), lambda r: bounded(r, -53.4, 112.3))


def tx1_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, -0.42), lambda r: bounded(r, -48.2, 96.7))


def tx64_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, 0.39), lambda r: bounded(r, -25.3, 116.9))


def ax897_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, -0.44), lambda r: bounded(r, -31.3, 105.6))


def bx400_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, 0.29), lambda r: bounded(r, -48.7, 82.7))


def tx490_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, 0.43), lambda r: bounded(r, -38.4, 92.2))


def wx570_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, 0.44), lambda r: bounded(r, -22.5, 108.2))


def hx146_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, -0.55), lambda r: bounded(r, -20.8, 118.1))


def bx118_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, -0.19), lambda r: bounded(r, -56.2, 117.6))


def hx903_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.45), lambda r: bounded(r, -29.7, 118.5))


def ax738_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, 0.54), lambda r: bounded(r, -55.5, 112.4))


def tx719_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, -0.21), lambda r: bounded(r, -40.7, 107.8))


def tx983_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, 0.22), lambda r: bounded(r, -46.3, 87.5))


def ax198_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, -0.25), lambda r: bounded(r, -46.1, 87.5))


def px28_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, -0.59), lambda r: bounded(r, -36.0, 101.8))


def ax805_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, -0.14), lambda r: bounded(r, -45.8, 103.3))


def wx883_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.1), lambda r: bounded(r, -27.9, 111.2))


def bx274_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.51), lambda r: bounded(r, -40.7, 98.1))


def hx267_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, 0.13), lambda r: bounded(r, -38.9, 100.6))


def hx81_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, -0.09), lambda r: bounded(r, -25.2, 114.5))


def hx729_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, 0.52), lambda r: bounded(r, -57.9, 83.9))


def hx340_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, 0.42), lambda r: bounded(r, -21.0, 100.6))


def bx96_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, 0.34), lambda r: bounded(r, -35.8, 99.2))


def px408_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, -0.49), lambda r: bounded(r, -26.5, 100.1))


def wx748_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, 0.55), lambda r: bounded(r, -27.0, 80.6))


def wx353_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, -0.45), lambda r: bounded(r, -46.5, 92.5))


def hx67_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, -0.17), lambda r: bounded(r, -53.7, 94.1))


def px274_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, -0.31), lambda r: bounded(r, -31.9, 88.6))


def wx271_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, 0.4), lambda r: bounded(r, -44.5, 85.1))


def hx513_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, -0.39), lambda r: bounded(r, -55.8, 106.8))


def wx427_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0064), lambda r: shifted(r, -0.19), lambda r: bounded(r, -58.8, 111.9))


def hx294_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.51), lambda r: bounded(r, -46.0, 96.8))


def tx520_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, 0.26), lambda r: bounded(r, -45.1, 102.6))


def hx264_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.02), lambda r: bounded(r, -57.5, 111.6))


def hx153_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.24), lambda r: bounded(r, -57.9, 95.9))


def tx547_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, 0.3), lambda r: bounded(r, -24.1, 92.0))


def bx573_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, 0.02), lambda r: bounded(r, -27.1, 98.0))


def px416_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, 0.02), lambda r: bounded(r, -47.3, 81.4))


def bx917_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, -0.33), lambda r: bounded(r, -53.8, 106.1))


def bx657_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, 0.04), lambda r: bounded(r, -45.6, 84.0))


def ax627_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, 0.41), lambda r: bounded(r, -42.0, 87.2))


def tx717_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, 0.41), lambda r: bounded(r, -40.9, 92.7))


def ax358_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0037), lambda r: shifted(r, 0.11), lambda r: bounded(r, -45.0, 103.6))


def tx53_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, 0.01), lambda r: bounded(r, -25.2, 88.8))


def bx94_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9897), lambda r: shifted(r, -0.15), lambda r: bounded(r, -20.2, 109.3))


def hx883_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, 0.1), lambda r: bounded(r, -52.6, 102.9))


def bx237_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.45), lambda r: bounded(r, -57.9, 86.5))


def ax591_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, -0.19), lambda r: bounded(r, -36.6, 90.0))


def px243_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.59), lambda r: bounded(r, -41.4, 84.9))


def tx540_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, 0.4), lambda r: bounded(r, -43.8, 96.6))


def tx416_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, 0.56), lambda r: bounded(r, -57.6, 89.4))


def px571_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, -0.54), lambda r: bounded(r, -43.3, 90.6))


def px764_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.2), lambda r: bounded(r, -27.6, 119.1))


def hx634_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, -0.29), lambda r: bounded(r, -43.7, 119.1))


def bx897_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, 0.26), lambda r: bounded(r, -28.6, 93.2))


def ax546_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, -0.59), lambda r: bounded(r, -37.5, 94.6))


def ax301_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, -0.23), lambda r: bounded(r, -21.0, 91.5))


def px692_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, -0.08), lambda r: bounded(r, -32.2, 87.4))


def ax492_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, -0.02), lambda r: bounded(r, -51.4, 90.7))


def bx879_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, -0.28), lambda r: bounded(r, -28.5, 82.3))


def tx216_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.994), lambda r: shifted(r, -0.53), lambda r: bounded(r, -42.4, 87.3))


def tx286_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.58), lambda r: bounded(r, -26.9, 112.2))


def px976_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, 0.56), lambda r: bounded(r, -46.2, 82.8))


def wx532_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, 0.31), lambda r: bounded(r, -59.9, 91.8))


def px497_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, -0.04), lambda r: bounded(r, -36.2, 84.3))


def tx455_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, -0.49), lambda r: bounded(r, -41.9, 95.9))


def wx135_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, 0.15), lambda r: bounded(r, -51.9, 106.9))


def tx766_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, 0.59), lambda r: bounded(r, -47.5, 110.6))


def ax108_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, -0.07), lambda r: bounded(r, -56.5, 100.7))


def ax489_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, -0.19), lambda r: bounded(r, -21.4, 102.8))


def bx206_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, -0.05), lambda r: bounded(r, -47.5, 86.9))


def tx932_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, -0.45), lambda r: bounded(r, -44.0, 86.5))


def bx544_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9984), lambda r: shifted(r, -0.21), lambda r: bounded(r, -47.8, 103.1))


def tx373_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, -0.32), lambda r: bounded(r, -21.9, 86.8))


def bx318_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, -0.01), lambda r: bounded(r, -41.9, 85.9))


def tx74_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, -0.17), lambda r: bounded(r, -43.5, 107.6))


def bx88_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, 0.51), lambda r: bounded(r, -37.1, 81.1))


def px165_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, 0.44), lambda r: bounded(r, -25.5, 108.7))


def ax566_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, -0.21), lambda r: bounded(r, -23.2, 89.9))


def wx514_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, -0.13), lambda r: bounded(r, -31.1, 99.4))


def wx742_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, -0.27), lambda r: bounded(r, -43.7, 108.9))


def ax281_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, 0.02), lambda r: bounded(r, -32.7, 88.4))


def hx424_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, -0.36), lambda r: bounded(r, -51.0, 117.5))


def tx581_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, -0.6), lambda r: bounded(r, -41.6, 111.0))


def tx997_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, 0.25), lambda r: bounded(r, -52.6, 82.8))


def bx7_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, 0.34), lambda r: bounded(r, -46.1, 82.2))


def bx479_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, 0.51), lambda r: bounded(r, -25.0, 84.4))


def tx36_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9864), lambda r: shifted(r, 0.19), lambda r: bounded(r, -54.1, 104.8))


def ax128_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, -0.22), lambda r: bounded(r, -29.2, 109.6))


def wx962_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0147), lambda r: shifted(r, 0.26), lambda r: bounded(r, -50.3, 102.4))


def wx538_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.07), lambda r: bounded(r, -34.4, 87.5))


def bx657_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, -0.27), lambda r: bounded(r, -32.0, 110.4))


def bx776_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.25), lambda r: bounded(r, -22.6, 86.7))


def wx882_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, -0.42), lambda r: bounded(r, -22.5, 111.7))


def bx66_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, -0.13), lambda r: bounded(r, -38.8, 111.9))


def px339_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, 0.21), lambda r: bounded(r, -53.8, 90.7))


def bx756_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, -0.07), lambda r: bounded(r, -26.9, 84.7))


def px548_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0113), lambda r: shifted(r, -0.49), lambda r: bounded(r, -24.7, 98.1))


def tx411_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, 0.17), lambda r: bounded(r, -29.1, 84.6))


def ax953_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, 0.54), lambda r: bounded(r, -56.1, 98.4))


def bx260_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, -0.5), lambda r: bounded(r, -27.7, 85.9))


def hx715_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, 0.04), lambda r: bounded(r, -43.3, 82.3))


def px679_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, 0.32), lambda r: bounded(r, -59.7, 96.5))


def bx341_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, -0.18), lambda r: bounded(r, -54.7, 111.3))


def bx786_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, 0.23), lambda r: bounded(r, -44.5, 89.9))


def px392_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0077), lambda r: shifted(r, 0.38), lambda r: bounded(r, -26.0, 110.6))


def wx226_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, -0.2), lambda r: bounded(r, -22.1, 110.3))


def tx447_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, 0.24), lambda r: bounded(r, -48.7, 99.6))


def hx423_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, 0.03), lambda r: bounded(r, -32.2, 88.6))


def tx264_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9938), lambda r: shifted(r, -0.04), lambda r: bounded(r, -46.8, 94.5))


def bx948_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9864), lambda r: shifted(r, -0.08), lambda r: bounded(r, -52.4, 98.3))


def hx55_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, 0.15), lambda r: bounded(r, -53.0, 110.8))


def bx841_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, 0.58), lambda r: bounded(r, -38.6, 86.4))


def tx82_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, -0.27), lambda r: bounded(r, -37.2, 104.7))


def bx771_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, 0.2), lambda r: bounded(r, -26.0, 92.4))


def px659_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, -0.04), lambda r: bounded(r, -35.9, 98.9))


def px823_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, -0.51), lambda r: bounded(r, -41.5, 95.0))


def wx34_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9928), lambda r: shifted(r, 0.14), lambda r: bounded(r, -25.9, 103.6))


def px387_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, 0.33), lambda r: bounded(r, -55.2, 116.7))


def px646_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9864), lambda r: shifted(r, 0.58), lambda r: bounded(r, -44.4, 114.0))


def ax342_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.14), lambda r: bounded(r, -46.5, 95.5))


def tx3_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, 0.4), lambda r: bounded(r, -30.3, 80.3))


def bx461_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, -0.38), lambda r: bounded(r, -24.4, 111.0))


def wx243_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, 0.56), lambda r: bounded(r, -39.9, 100.8))


def ax906_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, -0.37), lambda r: bounded(r, -51.3, 89.4))


def px290_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, -0.38), lambda r: bounded(r, -47.0, 91.2))


def tx772_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, -0.19), lambda r: bounded(r, -58.0, 83.4))


def bx491_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, 0.27), lambda r: bounded(r, -42.9, 98.2))


def px800_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.52), lambda r: bounded(r, -44.3, 88.5))


def bx787_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0147), lambda r: shifted(r, -0.13), lambda r: bounded(r, -39.8, 112.6))


def ax870_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, -0.55), lambda r: bounded(r, -24.9, 84.8))


def bx680_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, -0.09), lambda r: bounded(r, -50.5, 106.4))


def px220_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, 0.57), lambda r: bounded(r, -37.6, 114.6))


def bx724_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.29), lambda r: bounded(r, -41.3, 98.8))


def bx981_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, -0.12), lambda r: bounded(r, -25.8, 119.3))


def ax864_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, 0.1), lambda r: bounded(r, -32.1, 87.7))


def ax859_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, 0.11), lambda r: bounded(r, -24.8, 96.4))


def hx919_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, -0.03), lambda r: bounded(r, -52.3, 94.6))


def hx134_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, -0.01), lambda r: bounded(r, -57.2, 98.0))


def bx305_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, -0.13), lambda r: bounded(r, -53.9, 83.4))


def hx879_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0032), lambda r: shifted(r, 0.01), lambda r: bounded(r, -44.8, 93.8))


def wx924_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, -0.03), lambda r: bounded(r, -31.3, 116.2))


def ax269_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, -0.32), lambda r: bounded(r, -38.1, 101.5))


def px17_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, 0.45), lambda r: bounded(r, -55.7, 110.2))


def ax220_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, 0.12), lambda r: bounded(r, -36.8, 98.3))


def px35_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, -0.27), lambda r: bounded(r, -51.5, 87.4))


def bx902_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9879), lambda r: shifted(r, -0.48), lambda r: bounded(r, -39.4, 105.7))


def wx500_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.52), lambda r: bounded(r, -38.0, 114.2))


def bx933_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, -0.13), lambda r: bounded(r, -20.1, 113.3))


def px513_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.14), lambda r: bounded(r, -57.8, 107.2))


def ax245_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, 0.06), lambda r: bounded(r, -38.8, 81.5))


def hx428_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, 0.56), lambda r: bounded(r, -32.0, 95.0))


def ax86_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, 0.43), lambda r: bounded(r, -54.9, 91.9))


def px856_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, 0.26), lambda r: bounded(r, -24.5, 87.1))


def bx686_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, -0.02), lambda r: bounded(r, -49.6, 88.4))


def wx725_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, 0.34), lambda r: bounded(r, -28.4, 104.8))


def wx994_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, -0.32), lambda r: bounded(r, -52.7, 118.3))


def px919_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, -0.06), lambda r: bounded(r, -29.3, 83.0))


def ax43_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, -0.13), lambda r: bounded(r, -43.0, 95.7))


def wx826_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9879), lambda r: shifted(r, 0.03), lambda r: bounded(r, -36.6, 103.4))


def tx406_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, -0.44), lambda r: bounded(r, -23.4, 116.0))


def bx823_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.39), lambda r: bounded(r, -39.3, 104.5))


def wx108_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, -0.02), lambda r: bounded(r, -33.6, 102.7))


def hx966_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, -0.3), lambda r: bounded(r, -41.9, 97.1))


def bx949_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.06), lambda r: bounded(r, -49.9, 97.9))


def px842_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, 0.17), lambda r: bounded(r, -20.4, 89.7))


def bx182_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, -0.3), lambda r: bounded(r, -29.2, 83.6))


def hx403_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, 0.14), lambda r: bounded(r, -38.0, 105.5))


def bx255_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.29), lambda r: bounded(r, -33.3, 105.3))


def tx185_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, -0.55), lambda r: bounded(r, -34.5, 111.6))


def wx625_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, 0.24), lambda r: bounded(r, -28.9, 80.4))


def bx731_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, 0.07), lambda r: bounded(r, -36.5, 98.8))


def px971_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, -0.36), lambda r: bounded(r, -34.2, 80.3))


def wx7_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, 0.48), lambda r: bounded(r, -57.9, 85.5))


def ax447_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, -0.13), lambda r: bounded(r, -30.9, 84.5))


def tx80_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, -0.35), lambda r: bounded(r, -30.8, 93.8))


def ax149_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, 0.08), lambda r: bounded(r, -58.9, 105.0))


def tx745_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, -0.34), lambda r: bounded(r, -48.5, 117.9))


def px80_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.59), lambda r: bounded(r, -44.1, 109.8))


def hx468_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.57), lambda r: bounded(r, -49.6, 82.7))


def tx962_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9973), lambda r: shifted(r, -0.1), lambda r: bounded(r, -39.0, 119.6))


def hx367_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, -0.57), lambda r: bounded(r, -27.5, 86.7))


MODELS: dict[str, Adapter] = {
    "acme/bx297-r1": bx297_r1,
    "acme/bx408-r3": bx408_r3,
    "acme/ax178-r2": ax178_r2,
    "acme/hx160-r1": hx160_r1,
    "acme/ax735-r1": ax735_r1,
    "acme/ax603-r3": ax603_r3,
    "acme/hx137-r4": hx137_r4,
    "acme/hx683-r4": hx683_r4,
    "acme/hx844-r3": hx844_r3,
    "acme/tx815-r3": tx815_r3,
    "acme/px955-r3": px955_r3,
    "acme/px313-r2": px313_r2,
    "acme/wx970-r2": wx970_r2,
    "acme/px376-r2": px376_r2,
    "acme/bx927-r1": bx927_r1,
    "acme/px444-r3": px444_r3,
    "acme/bx351-r2": bx351_r2,
    "acme/ax764-r4": ax764_r4,
    "acme/wx747-r3": wx747_r3,
    "acme/tx795-r1": tx795_r1,
    "acme/tx982-r2": tx982_r2,
    "acme/tx966-r2": tx966_r2,
    "acme/bx561-r2": bx561_r2,
    "acme/bx78-r2": bx78_r2,
    "acme/bx948-r2": bx948_r2,
    "acme/px553-r2": px553_r2,
    "acme/ax343-r1": ax343_r1,
    "acme/hx132-r3": hx132_r3,
    "acme/ax826-r4": ax826_r4,
    "acme/wx117-r2": wx117_r2,
    "acme/bx213-r2": bx213_r2,
    "acme/tx390-r3": tx390_r3,
    "acme/ax915-r3": ax915_r3,
    "acme/ax448-r4": ax448_r4,
    "acme/ax535-r4": ax535_r4,
    "acme/tx990-r3": tx990_r3,
    "acme/wx831-r2": wx831_r2,
    "acme/bx541-r3": bx541_r3,
    "acme/ax430-r3": ax430_r3,
    "acme/wx734-r2": wx734_r2,
    "acme/hx123-r2": hx123_r2,
    "acme/px26-r2": px26_r2,
    "acme/hx534-r2": hx534_r2,
    "acme/ax120-r4": ax120_r4,
    "acme/wx286-r2": wx286_r2,
    "acme/px436-r4": px436_r4,
    "acme/wx729-r2": wx729_r2,
    "acme/ax824-r1": ax824_r1,
    "acme/bx749-r4": bx749_r4,
    "acme/tx921-r3": tx921_r3,
    "acme/bx300-r3": bx300_r3,
    "acme/bx921-r1": bx921_r1,
    "acme/px724-r3": px724_r3,
    "acme/ax188-r4": ax188_r4,
    "acme/wx44-r3": wx44_r3,
    "acme/tx111-r3": tx111_r3,
    "acme/px188-r3": px188_r3,
    "acme/tx393-r4": tx393_r4,
    "acme/px961-r1": px961_r1,
    "acme/bx236-r2": bx236_r2,
    "acme/ax264-r2": ax264_r2,
    "acme/bx402-r3": bx402_r3,
    "acme/wx714-r4": wx714_r4,
    "acme/tx731-r2": tx731_r2,
    "acme/wx145-r4": wx145_r4,
    "acme/hx25-r1": hx25_r1,
    "acme/ax152-r4": ax152_r4,
    "acme/wx95-r4": wx95_r4,
    "acme/bx973-r2": bx973_r2,
    "acme/px463-r2": px463_r2,
    "acme/px28-r4": px28_r4,
    "acme/bx810-r2": bx810_r2,
    "acme/ax345-r3": ax345_r3,
    "acme/hx813-r2": hx813_r2,
    "acme/bx63-r2": bx63_r2,
    "acme/wx715-r2": wx715_r2,
    "acme/ax513-r4": ax513_r4,
    "acme/bx141-r1": bx141_r1,
    "acme/tx797-r2": tx797_r2,
    "acme/px811-r2": px811_r2,
    "acme/tx905-r4": tx905_r4,
    "acme/px707-r2": px707_r2,
    "acme/px719-r2": px719_r2,
    "acme/px349-r3": px349_r3,
    "acme/hx810-r2": hx810_r2,
    "acme/wx6-r3": wx6_r3,
    "acme/bx63-r1": bx63_r1,
    "acme/px391-r4": px391_r4,
    "acme/ax223-r3": ax223_r3,
    "acme/px632-r2": px632_r2,
    "acme/wx632-r3": wx632_r3,
    "acme/tx667-r1": tx667_r1,
    "acme/px316-r4": px316_r4,
    "acme/px136-r1": px136_r1,
    "acme/wx209-r2": wx209_r2,
    "acme/hx621-r1": hx621_r1,
    "acme/hx114-r1": hx114_r1,
    "acme/wx947-r1": wx947_r1,
    "acme/wx422-r3": wx422_r3,
    "acme/bx920-r2": bx920_r2,
    "acme/tx608-r2": tx608_r2,
    "acme/bx244-r1": bx244_r1,
    "acme/ax418-r2": ax418_r2,
    "acme/tx722-r4": tx722_r4,
    "acme/hx36-r1": hx36_r1,
    "acme/wx453-r2": wx453_r2,
    "acme/wx100-r4": wx100_r4,
    "acme/px125-r1": px125_r1,
    "acme/px985-r2": px985_r2,
    "acme/ax401-r4": ax401_r4,
    "acme/hx494-r2": hx494_r2,
    "acme/px63-r1": px63_r1,
    "acme/wx467-r3": wx467_r3,
    "acme/px156-r2": px156_r2,
    "acme/bx119-r3": bx119_r3,
    "acme/ax969-r1": ax969_r1,
    "acme/hx368-r3": hx368_r3,
    "acme/hx624-r2": hx624_r2,
    "acme/bx754-r3": bx754_r3,
    "acme/tx932-r4": tx932_r4,
    "acme/wx413-r4": wx413_r4,
    "acme/hx809-r3": hx809_r3,
    "acme/hx263-r3": hx263_r3,
    "acme/tx985-r3": tx985_r3,
    "acme/tx920-r3": tx920_r3,
    "acme/ax310-r1": ax310_r1,
    "acme/wx416-r2": wx416_r2,
    "acme/tx80-r3": tx80_r3,
    "acme/bx10-r3": bx10_r3,
    "acme/px696-r1": px696_r1,
    "acme/wx35-r2": wx35_r2,
    "acme/px443-r2": px443_r2,
    "acme/hx333-r2": hx333_r2,
    "acme/wx219-r4": wx219_r4,
    "acme/wx236-r2": wx236_r2,
    "acme/ax663-r2": ax663_r2,
    "acme/bx247-r3": bx247_r3,
    "acme/ax735-r3": ax735_r3,
    "acme/hx620-r2": hx620_r2,
    "acme/tx871-r4": tx871_r4,
    "acme/tx385-r4": tx385_r4,
    "acme/px434-r1": px434_r1,
    "acme/hx848-r4": hx848_r4,
    "acme/tx517-r4": tx517_r4,
    "acme/wx725-r3": wx725_r3,
    "acme/hx911-r4": hx911_r4,
    "acme/px815-r3": px815_r3,
    "acme/tx56-r4": tx56_r4,
    "acme/wx811-r4": wx811_r4,
    "acme/bx490-r3": bx490_r3,
    "acme/tx160-r1": tx160_r1,
    "acme/tx238-r1": tx238_r1,
    "acme/bx837-r1": bx837_r1,
    "acme/wx335-r2": wx335_r2,
    "acme/bx234-r2": bx234_r2,
    "acme/bx430-r1": bx430_r1,
    "acme/tx507-r3": tx507_r3,
    "acme/ax976-r1": ax976_r1,
    "acme/hx190-r1": hx190_r1,
    "acme/bx612-r2": bx612_r2,
    "acme/wx107-r3": wx107_r3,
    "acme/ax874-r1": ax874_r1,
    "acme/tx655-r4": tx655_r4,
    "acme/ax444-r3": ax444_r3,
    "acme/px498-r2": px498_r2,
    "acme/ax182-r1": ax182_r1,
    "acme/ax670-r2": ax670_r2,
    "acme/wx320-r1": wx320_r1,
    "acme/ax979-r3": ax979_r3,
    "acme/hx600-r4": hx600_r4,
    "acme/px416-r1": px416_r1,
    "acme/px181-r3": px181_r3,
    "acme/ax229-r3": ax229_r3,
    "acme/tx247-r3": tx247_r3,
    "acme/wx690-r4": wx690_r4,
    "acme/ax955-r2": ax955_r2,
    "acme/ax103-r1": ax103_r1,
    "acme/bx380-r3": bx380_r3,
    "acme/tx598-r4": tx598_r4,
    "acme/ax263-r3": ax263_r3,
    "acme/px464-r1": px464_r1,
    "acme/hx424-r4": hx424_r4,
    "acme/tx783-r4": tx783_r4,
    "acme/ax248-r3": ax248_r3,
    "acme/px339-r4": px339_r4,
    "acme/bx800-r1": bx800_r1,
    "acme/wx648-r4": wx648_r4,
    "acme/wx640-r4": wx640_r4,
    "acme/wx414-r3": wx414_r3,
    "acme/px780-r3": px780_r3,
    "acme/px555-r4": px555_r4,
    "acme/hx705-r1": hx705_r1,
    "acme/px724-r1": px724_r1,
    "acme/bx358-r3": bx358_r3,
    "acme/hx517-r3": hx517_r3,
    "acme/px989-r3": px989_r3,
    "acme/wx62-r4": wx62_r4,
    "acme/tx646-r2": tx646_r2,
    "acme/hx638-r3": hx638_r3,
    "acme/hx74-r3": hx74_r3,
    "acme/ax548-r2": ax548_r2,
    "acme/hx824-r3": hx824_r3,
    "acme/ax654-r3": ax654_r3,
    "acme/tx504-r4": tx504_r4,
    "acme/bx708-r3": bx708_r3,
    "acme/ax518-r3": ax518_r3,
    "acme/px542-r4": px542_r4,
    "acme/wx275-r1": wx275_r1,
    "acme/bx435-r3": bx435_r3,
    "acme/hx598-r3": hx598_r3,
    "acme/px623-r3": px623_r3,
    "acme/bx342-r1": bx342_r1,
    "acme/ax246-r3": ax246_r3,
    "acme/wx706-r2": wx706_r2,
    "acme/ax132-r2": ax132_r2,
    "acme/bx16-r3": bx16_r3,
    "acme/px946-r2": px946_r2,
    "acme/ax937-r1": ax937_r1,
    "acme/hx308-r1": hx308_r1,
    "acme/tx700-r2": tx700_r2,
    "acme/tx456-r3": tx456_r3,
    "acme/ax802-r4": ax802_r4,
    "acme/bx61-r3": bx61_r3,
    "acme/ax35-r1": ax35_r1,
    "acme/tx249-r3": tx249_r3,
    "acme/ax819-r3": ax819_r3,
    "acme/tx614-r4": tx614_r4,
    "acme/px749-r4": px749_r4,
    "acme/ax890-r4": ax890_r4,
    "acme/ax519-r3": ax519_r3,
    "acme/tx200-r2": tx200_r2,
    "acme/tx851-r4": tx851_r4,
    "acme/wx360-r1": wx360_r1,
    "acme/hx601-r1": hx601_r1,
    "acme/wx868-r4": wx868_r4,
    "acme/px94-r3": px94_r3,
    "acme/tx178-r1": tx178_r1,
    "acme/tx946-r1": tx946_r1,
    "acme/ax251-r3": ax251_r3,
    "acme/wx503-r2": wx503_r2,
    "acme/wx556-r3": wx556_r3,
    "acme/ax563-r3": ax563_r3,
    "acme/ax961-r1": ax961_r1,
    "acme/ax830-r3": ax830_r3,
    "acme/ax163-r2": ax163_r2,
    "acme/bx291-r1": bx291_r1,
    "acme/hx180-r1": hx180_r1,
    "acme/tx859-r1": tx859_r1,
    "acme/bx83-r4": bx83_r4,
    "acme/wx91-r2": wx91_r2,
    "acme/tx569-r1": tx569_r1,
    "acme/tx235-r4": tx235_r4,
    "acme/bx282-r2": bx282_r2,
    "acme/tx675-r1": tx675_r1,
    "acme/tx704-r2": tx704_r2,
    "acme/hx389-r4": hx389_r4,
    "acme/px308-r2": px308_r2,
    "acme/hx646-r3": hx646_r3,
    "acme/tx706-r4": tx706_r4,
    "acme/wx61-r2": wx61_r2,
    "acme/px613-r1": px613_r1,
    "acme/px714-r2": px714_r2,
    "acme/bx528-r3": bx528_r3,
    "acme/ax321-r2": ax321_r2,
    "acme/hx538-r1": hx538_r1,
    "acme/tx482-r3": tx482_r3,
    "acme/bx473-r1": bx473_r1,
    "acme/ax126-r4": ax126_r4,
    "acme/hx913-r4": hx913_r4,
    "acme/hx131-r1": hx131_r1,
    "acme/hx659-r4": hx659_r4,
    "acme/px926-r2": px926_r2,
    "acme/bx552-r1": bx552_r1,
    "acme/ax191-r3": ax191_r3,
    "acme/ax618-r1": ax618_r1,
    "acme/tx737-r4": tx737_r4,
    "acme/ax177-r2": ax177_r2,
    "acme/bx744-r2": bx744_r2,
    "acme/tx461-r2": tx461_r2,
    "acme/tx85-r1": tx85_r1,
    "acme/hx73-r3": hx73_r3,
    "acme/hx930-r4": hx930_r4,
    "acme/hx463-r1": hx463_r1,
    "acme/tx282-r2": tx282_r2,
    "acme/px454-r2": px454_r2,
    "acme/hx247-r3": hx247_r3,
    "acme/px913-r1": px913_r1,
    "acme/tx148-r2": tx148_r2,
    "acme/bx937-r4": bx937_r4,
    "acme/hx703-r2": hx703_r2,
    "acme/px647-r4": px647_r4,
    "acme/ax52-r2": ax52_r2,
    "acme/hx653-r2": hx653_r2,
    "acme/bx691-r2": bx691_r2,
    "acme/ax173-r1": ax173_r1,
    "acme/bx425-r3": bx425_r3,
    "acme/wx229-r2": wx229_r2,
    "acme/wx740-r1": wx740_r1,
    "acme/hx480-r3": hx480_r3,
    "acme/hx113-r1": hx113_r1,
    "acme/wx652-r2": wx652_r2,
    "acme/bx409-r2": bx409_r2,
    "acme/tx120-r4": tx120_r4,
    "acme/tx328-r2": tx328_r2,
    "acme/px625-r1": px625_r1,
    "acme/ax219-r3": ax219_r3,
    "acme/bx115-r4": bx115_r4,
    "acme/ax95-r3": ax95_r3,
    "acme/tx271-r2": tx271_r2,
    "acme/hx397-r2": hx397_r2,
    "acme/tx627-r2": tx627_r2,
    "acme/hx192-r3": hx192_r3,
    "acme/hx178-r4": hx178_r4,
    "acme/tx440-r2": tx440_r2,
    "acme/px927-r2": px927_r2,
    "acme/wx420-r4": wx420_r4,
    "acme/hx197-r1": hx197_r1,
    "acme/px122-r4": px122_r4,
    "acme/px506-r2": px506_r2,
    "acme/ax773-r3": ax773_r3,
    "acme/px769-r1": px769_r1,
    "acme/ax575-r2": ax575_r2,
    "acme/hx426-r3": hx426_r3,
    "acme/wx499-r2": wx499_r2,
    "acme/wx887-r1": wx887_r1,
    "acme/bx536-r3": bx536_r3,
    "acme/px153-r1": px153_r1,
    "acme/hx553-r1": hx553_r1,
    "acme/hx829-r2": hx829_r2,
    "acme/wx266-r4": wx266_r4,
    "acme/wx95-r3": wx95_r3,
    "acme/bx95-r1": bx95_r1,
    "acme/wx138-r2": wx138_r2,
    "acme/px590-r4": px590_r4,
    "acme/wx123-r4": wx123_r4,
    "acme/tx136-r1": tx136_r1,
    "acme/tx326-r4": tx326_r4,
    "acme/bx567-r4": bx567_r4,
    "acme/ax501-r1": ax501_r1,
    "acme/hx859-r4": hx859_r4,
    "acme/bx160-r1": bx160_r1,
    "acme/bx246-r3": bx246_r3,
    "acme/bx265-r2": bx265_r2,
    "acme/ax616-r3": ax616_r3,
    "acme/tx86-r2": tx86_r2,
    "acme/tx410-r3": tx410_r3,
    "acme/hx433-r3": hx433_r3,
    "acme/bx505-r3": bx505_r3,
    "acme/hx136-r1": hx136_r1,
    "acme/hx34-r1": hx34_r1,
    "acme/bx661-r1": bx661_r1,
    "acme/wx945-r1": wx945_r1,
    "acme/wx874-r1": wx874_r1,
    "acme/bx622-r1": bx622_r1,
    "acme/hx60-r2": hx60_r2,
    "acme/tx768-r1": tx768_r1,
    "acme/tx732-r1": tx732_r1,
    "acme/tx732-r2": tx732_r2,
    "acme/px916-r1": px916_r1,
    "acme/px681-r2": px681_r2,
    "acme/bx32-r2": bx32_r2,
    "acme/tx723-r2": tx723_r2,
    "acme/tx896-r4": tx896_r4,
    "acme/bx171-r4": bx171_r4,
    "acme/ax619-r3": ax619_r3,
    "acme/bx454-r2": bx454_r2,
    "acme/ax155-r2": ax155_r2,
    "acme/tx25-r1": tx25_r1,
    "acme/bx834-r4": bx834_r4,
    "acme/tx622-r2": tx622_r2,
    "acme/ax693-r1": ax693_r1,
    "acme/wx341-r3": wx341_r3,
    "acme/px89-r2": px89_r2,
    "acme/tx53-r4": tx53_r4,
    "acme/wx578-r3": wx578_r3,
    "acme/bx799-r1": bx799_r1,
    "acme/bx745-r2": bx745_r2,
    "acme/bx523-r1": bx523_r1,
    "acme/hx48-r2": hx48_r2,
    "acme/px206-r1": px206_r1,
    "acme/wx277-r2": wx277_r2,
    "acme/bx791-r3": bx791_r3,
    "acme/bx697-r4": bx697_r4,
    "acme/wx647-r4": wx647_r4,
    "acme/ax960-r1": ax960_r1,
    "acme/ax449-r4": ax449_r4,
    "acme/tx464-r3": tx464_r3,
    "acme/wx378-r4": wx378_r4,
    "acme/hx862-r1": hx862_r1,
    "acme/hx341-r2": hx341_r2,
    "acme/px476-r4": px476_r4,
    "acme/tx515-r4": tx515_r4,
    "acme/wx963-r4": wx963_r4,
    "acme/px615-r3": px615_r3,
    "acme/px850-r3": px850_r3,
    "acme/ax564-r3": ax564_r3,
    "acme/px59-r2": px59_r2,
    "acme/tx812-r3": tx812_r3,
    "acme/tx341-r2": tx341_r2,
    "acme/wx962-r4": wx962_r4,
    "acme/tx16-r4": tx16_r4,
    "acme/bx824-r4": bx824_r4,
    "acme/bx994-r4": bx994_r4,
    "acme/bx447-r1": bx447_r1,
    "acme/px801-r2": px801_r2,
    "acme/px49-r4": px49_r4,
    "acme/ax284-r4": ax284_r4,
    "acme/wx269-r2": wx269_r2,
    "acme/wx188-r1": wx188_r1,
    "acme/hx981-r3": hx981_r3,
    "acme/wx717-r2": wx717_r2,
    "acme/tx268-r3": tx268_r3,
    "acme/px681-r3": px681_r3,
    "acme/tx618-r2": tx618_r2,
    "acme/px391-r1": px391_r1,
    "acme/ax158-r4": ax158_r4,
    "acme/tx47-r3": tx47_r3,
    "acme/tx951-r1": tx951_r1,
    "acme/wx184-r2": wx184_r2,
    "acme/ax837-r1": ax837_r1,
    "acme/ax944-r2": ax944_r2,
    "acme/px884-r4": px884_r4,
    "acme/px879-r4": px879_r4,
    "acme/px869-r1": px869_r1,
    "acme/wx499-r4": wx499_r4,
    "acme/hx672-r2": hx672_r2,
    "acme/wx813-r4": wx813_r4,
    "acme/px201-r1": px201_r1,
    "acme/tx218-r1": tx218_r1,
    "acme/hx246-r1": hx246_r1,
    "acme/wx264-r1": wx264_r1,
    "acme/hx978-r4": hx978_r4,
    "acme/px831-r2": px831_r2,
    "acme/wx986-r1": wx986_r1,
    "acme/hx186-r1": hx186_r1,
    "acme/px711-r1": px711_r1,
    "acme/tx599-r3": tx599_r3,
    "acme/bx886-r1": bx886_r1,
    "acme/tx258-r2": tx258_r2,
    "acme/bx406-r1": bx406_r1,
    "acme/tx925-r1": tx925_r1,
    "acme/wx773-r4": wx773_r4,
    "acme/px661-r3": px661_r3,
    "acme/hx870-r2": hx870_r2,
    "acme/ax258-r1": ax258_r1,
    "acme/tx183-r1": tx183_r1,
    "acme/px702-r3": px702_r3,
    "acme/hx884-r4": hx884_r4,
    "acme/tx706-r1": tx706_r1,
    "acme/px620-r2": px620_r2,
    "acme/bx727-r4": bx727_r4,
    "acme/wx764-r1": wx764_r1,
    "acme/tx84-r1": tx84_r1,
    "acme/hx805-r3": hx805_r3,
    "acme/bx443-r1": bx443_r1,
    "acme/ax360-r2": ax360_r2,
    "acme/ax497-r2": ax497_r2,
    "acme/px269-r4": px269_r4,
    "acme/hx29-r4": hx29_r4,
    "acme/tx1-r3": tx1_r3,
    "acme/tx64-r3": tx64_r3,
    "acme/ax897-r4": ax897_r4,
    "acme/bx400-r4": bx400_r4,
    "acme/tx490-r4": tx490_r4,
    "acme/wx570-r1": wx570_r1,
    "acme/hx146-r3": hx146_r3,
    "acme/bx118-r3": bx118_r3,
    "acme/hx903-r2": hx903_r2,
    "acme/ax738-r1": ax738_r1,
    "acme/tx719-r1": tx719_r1,
    "acme/tx983-r4": tx983_r4,
    "acme/ax198-r2": ax198_r2,
    "acme/px28-r1": px28_r1,
    "acme/ax805-r4": ax805_r4,
    "acme/wx883-r4": wx883_r4,
    "acme/bx274-r4": bx274_r4,
    "acme/hx267-r1": hx267_r1,
    "acme/hx81-r4": hx81_r4,
    "acme/hx729-r3": hx729_r3,
    "acme/hx340-r1": hx340_r1,
    "acme/bx96-r1": bx96_r1,
    "acme/px408-r4": px408_r4,
    "acme/wx748-r2": wx748_r2,
    "acme/wx353-r1": wx353_r1,
    "acme/hx67-r3": hx67_r3,
    "acme/px274-r2": px274_r2,
    "acme/wx271-r2": wx271_r2,
    "acme/hx513-r3": hx513_r3,
    "acme/wx427-r1": wx427_r1,
    "acme/hx294-r3": hx294_r3,
    "acme/tx520-r2": tx520_r2,
    "acme/hx264-r1": hx264_r1,
    "acme/hx153-r4": hx153_r4,
    "acme/tx547-r1": tx547_r1,
    "acme/bx573-r2": bx573_r2,
    "acme/px416-r3": px416_r3,
    "acme/bx917-r4": bx917_r4,
    "acme/bx657-r3": bx657_r3,
    "acme/ax627-r1": ax627_r1,
    "acme/tx717-r4": tx717_r4,
    "acme/ax358-r2": ax358_r2,
    "acme/tx53-r3": tx53_r3,
    "acme/bx94-r4": bx94_r4,
    "acme/hx883-r1": hx883_r1,
    "acme/bx237-r2": bx237_r2,
    "acme/ax591-r1": ax591_r1,
    "acme/px243-r3": px243_r3,
    "acme/tx540-r1": tx540_r1,
    "acme/tx416-r2": tx416_r2,
    "acme/px571-r3": px571_r3,
    "acme/px764-r1": px764_r1,
    "acme/hx634-r1": hx634_r1,
    "acme/bx897-r4": bx897_r4,
    "acme/ax546-r4": ax546_r4,
    "acme/ax301-r4": ax301_r4,
    "acme/px692-r2": px692_r2,
    "acme/ax492-r2": ax492_r2,
    "acme/bx879-r1": bx879_r1,
    "acme/tx216-r4": tx216_r4,
    "acme/tx286-r1": tx286_r1,
    "acme/px976-r1": px976_r1,
    "acme/wx532-r1": wx532_r1,
    "acme/px497-r4": px497_r4,
    "acme/tx455-r4": tx455_r4,
    "acme/wx135-r4": wx135_r4,
    "acme/tx766-r3": tx766_r3,
    "acme/ax108-r2": ax108_r2,
    "acme/ax489-r4": ax489_r4,
    "acme/bx206-r3": bx206_r3,
    "acme/tx932-r3": tx932_r3,
    "acme/bx544-r4": bx544_r4,
    "acme/tx373-r3": tx373_r3,
    "acme/bx318-r4": bx318_r4,
    "acme/tx74-r2": tx74_r2,
    "acme/bx88-r4": bx88_r4,
    "acme/px165-r3": px165_r3,
    "acme/ax566-r1": ax566_r1,
    "acme/wx514-r2": wx514_r2,
    "acme/wx742-r1": wx742_r1,
    "acme/ax281-r4": ax281_r4,
    "acme/hx424-r1": hx424_r1,
    "acme/tx581-r4": tx581_r4,
    "acme/tx997-r2": tx997_r2,
    "acme/bx7-r2": bx7_r2,
    "acme/bx479-r4": bx479_r4,
    "acme/tx36-r1": tx36_r1,
    "acme/ax128-r2": ax128_r2,
    "acme/wx962-r1": wx962_r1,
    "acme/wx538-r4": wx538_r4,
    "acme/bx657-r2": bx657_r2,
    "acme/bx776-r4": bx776_r4,
    "acme/wx882-r2": wx882_r2,
    "acme/bx66-r1": bx66_r1,
    "acme/px339-r2": px339_r2,
    "acme/bx756-r1": bx756_r1,
    "acme/px548-r2": px548_r2,
    "acme/tx411-r3": tx411_r3,
    "acme/ax953-r1": ax953_r1,
    "acme/bx260-r4": bx260_r4,
    "acme/hx715-r3": hx715_r3,
    "acme/px679-r2": px679_r2,
    "acme/bx341-r1": bx341_r1,
    "acme/bx786-r4": bx786_r4,
    "acme/px392-r2": px392_r2,
    "acme/wx226-r1": wx226_r1,
    "acme/tx447-r3": tx447_r3,
    "acme/hx423-r3": hx423_r3,
    "acme/tx264-r1": tx264_r1,
    "acme/bx948-r4": bx948_r4,
    "acme/hx55-r3": hx55_r3,
    "acme/bx841-r4": bx841_r4,
    "acme/tx82-r1": tx82_r1,
    "acme/bx771-r4": bx771_r4,
    "acme/px659-r4": px659_r4,
    "acme/px823-r1": px823_r1,
    "acme/wx34-r3": wx34_r3,
    "acme/px387-r3": px387_r3,
    "acme/px646-r1": px646_r1,
    "acme/ax342-r1": ax342_r1,
    "acme/tx3-r3": tx3_r3,
    "acme/bx461-r3": bx461_r3,
    "acme/wx243-r1": wx243_r1,
    "acme/ax906-r4": ax906_r4,
    "acme/px290-r3": px290_r3,
    "acme/tx772-r3": tx772_r3,
    "acme/bx491-r4": bx491_r4,
    "acme/px800-r2": px800_r2,
    "acme/bx787-r3": bx787_r3,
    "acme/ax870-r3": ax870_r3,
    "acme/bx680-r1": bx680_r1,
    "acme/px220-r1": px220_r1,
    "acme/bx724-r2": bx724_r2,
    "acme/bx981-r3": bx981_r3,
    "acme/ax864-r3": ax864_r3,
    "acme/ax859-r2": ax859_r2,
    "acme/hx919-r2": hx919_r2,
    "acme/hx134-r1": hx134_r1,
    "acme/bx305-r4": bx305_r4,
    "acme/hx879-r3": hx879_r3,
    "acme/wx924-r3": wx924_r3,
    "acme/ax269-r3": ax269_r3,
    "acme/px17-r3": px17_r3,
    "acme/ax220-r1": ax220_r1,
    "acme/px35-r4": px35_r4,
    "acme/bx902-r1": bx902_r1,
    "acme/wx500-r1": wx500_r1,
    "acme/bx933-r1": bx933_r1,
    "acme/px513-r4": px513_r4,
    "acme/ax245-r1": ax245_r1,
    "acme/hx428-r1": hx428_r1,
    "acme/ax86-r3": ax86_r3,
    "acme/px856-r1": px856_r1,
    "acme/bx686-r4": bx686_r4,
    "acme/wx725-r4": wx725_r4,
    "acme/wx994-r3": wx994_r3,
    "acme/px919-r3": px919_r3,
    "acme/ax43-r4": ax43_r4,
    "acme/wx826-r4": wx826_r4,
    "acme/tx406-r2": tx406_r2,
    "acme/bx823-r1": bx823_r1,
    "acme/wx108-r1": wx108_r1,
    "acme/hx966-r3": hx966_r3,
    "acme/bx949-r2": bx949_r2,
    "acme/px842-r3": px842_r3,
    "acme/bx182-r1": bx182_r1,
    "acme/hx403-r2": hx403_r2,
    "acme/bx255-r4": bx255_r4,
    "acme/tx185-r4": tx185_r4,
    "acme/wx625-r4": wx625_r4,
    "acme/bx731-r2": bx731_r2,
    "acme/px971-r4": px971_r4,
    "acme/wx7-r3": wx7_r3,
    "acme/ax447-r3": ax447_r3,
    "acme/tx80-r1": tx80_r1,
    "acme/ax149-r3": ax149_r3,
    "acme/tx745-r1": tx745_r1,
    "acme/px80-r4": px80_r4,
    "acme/hx468-r3": hx468_r3,
    "acme/tx962-r3": tx962_r3,
    "acme/hx367-r3": hx367_r3,
}
