"""Calibration adapters for Fathom sensors.

Each adapter applies the vendor's gain and offset, then clamps the value to the range the
sensor is specified for. Models are looked up by ``"fathom/<model>"``.
"""
from __future__ import annotations

from ...core import pipe
from ...models import Reading
from ..helpers import Adapter, bounded, scaled, shifted


def tx694_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, 0.06), lambda r: bounded(r, -35.3, 88.7))


def px175_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, 0.17), lambda r: bounded(r, -31.1, 116.4))


def bx947_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, -0.41), lambda r: bounded(r, -24.4, 112.6))


def ax497_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, 0.24), lambda r: bounded(r, -23.2, 118.2))


def px144_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0062), lambda r: shifted(r, -0.08), lambda r: bounded(r, -30.0, 88.3))


def px300_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, -0.32), lambda r: bounded(r, -33.1, 81.6))


def bx972_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, -0.4), lambda r: bounded(r, -37.4, 110.3))


def hx731_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, -0.17), lambda r: bounded(r, -54.2, 110.6))


def px77_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.33), lambda r: bounded(r, -50.6, 86.9))


def ax598_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.3), lambda r: bounded(r, -23.2, 92.0))


def px628_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, 0.27), lambda r: bounded(r, -59.4, 82.3))


def wx806_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9893), lambda r: shifted(r, -0.03), lambda r: bounded(r, -34.8, 90.2))


def bx649_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, -0.17), lambda r: bounded(r, -26.1, 113.6))


def tx315_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.56), lambda r: bounded(r, -59.6, 112.2))


def wx189_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.27), lambda r: bounded(r, -45.3, 90.8))


def wx381_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, -0.37), lambda r: bounded(r, -29.4, 99.0))


def tx791_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, 0.25), lambda r: bounded(r, -24.4, 92.9))


def hx885_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, -0.27), lambda r: bounded(r, -49.4, 109.6))


def wx341_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, -0.16), lambda r: bounded(r, -49.9, 95.1))


def hx977_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0046), lambda r: shifted(r, 0.34), lambda r: bounded(r, -49.7, 109.2))


def hx855_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, 0.11), lambda r: bounded(r, -27.0, 118.6))


def px874_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0075), lambda r: shifted(r, -0.08), lambda r: bounded(r, -58.1, 95.7))


def ax584_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, -0.27), lambda r: bounded(r, -55.6, 87.0))


def wx887_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, -0.47), lambda r: bounded(r, -55.9, 117.5))


def px755_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, 0.39), lambda r: bounded(r, -24.0, 96.9))


def ax863_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, -0.07), lambda r: bounded(r, -46.4, 108.9))


def ax244_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, 0.24), lambda r: bounded(r, -30.7, 107.0))


def ax92_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, -0.23), lambda r: bounded(r, -40.9, 97.7))


def tx979_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, 0.15), lambda r: bounded(r, -54.2, 81.2))


def hx567_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0084), lambda r: shifted(r, -0.1), lambda r: bounded(r, -37.7, 96.0))


def bx837_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, -0.27), lambda r: bounded(r, -50.7, 119.1))


def hx817_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, -0.08), lambda r: bounded(r, -30.6, 105.9))


def wx637_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, 0.12), lambda r: bounded(r, -27.6, 84.6))


def hx702_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, -0.54), lambda r: bounded(r, -42.6, 83.9))


def bx465_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, 0.51), lambda r: bounded(r, -39.7, 93.6))


def hx101_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.44), lambda r: bounded(r, -54.1, 81.9))


def tx155_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, -0.38), lambda r: bounded(r, -24.0, 101.5))


def ax215_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, -0.24), lambda r: bounded(r, -47.3, 85.4))


def hx288_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, 0.03), lambda r: bounded(r, -31.2, 100.1))


def wx777_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, -0.13), lambda r: bounded(r, -20.6, 94.7))


def hx230_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, -0.25), lambda r: bounded(r, -37.0, 108.2))


def ax863_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, 0.21), lambda r: bounded(r, -45.4, 83.1))


def px953_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, -0.3), lambda r: bounded(r, -55.0, 104.9))


def wx978_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, -0.13), lambda r: bounded(r, -25.6, 94.3))


def ax416_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, -0.49), lambda r: bounded(r, -45.7, 81.3))


def px735_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, 0.3), lambda r: bounded(r, -38.1, 108.0))


def hx437_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, 0.32), lambda r: bounded(r, -55.0, 114.7))


def wx715_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, -0.35), lambda r: bounded(r, -52.5, 97.8))


def ax562_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, 0.36), lambda r: bounded(r, -26.4, 105.2))


def ax385_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, 0.6), lambda r: bounded(r, -22.6, 102.9))


def ax892_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, 0.39), lambda r: bounded(r, -57.7, 110.1))


def wx114_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9905), lambda r: shifted(r, -0.19), lambda r: bounded(r, -42.5, 113.1))


def ax891_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, -0.42), lambda r: bounded(r, -20.6, 86.0))


def ax52_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, 0.43), lambda r: bounded(r, -53.4, 117.8))


def tx288_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, 0.36), lambda r: bounded(r, -30.3, 86.2))


def bx147_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, 0.2), lambda r: bounded(r, -26.1, 118.3))


def px856_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, -0.44), lambda r: bounded(r, -37.7, 108.7))


def tx881_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, -0.49), lambda r: bounded(r, -42.6, 104.1))


def tx645_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, 0.56), lambda r: bounded(r, -33.8, 116.4))


def bx701_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, -0.4), lambda r: bounded(r, -45.6, 89.7))


def hx864_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, -0.17), lambda r: bounded(r, -30.5, 101.0))


def ax999_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, -0.14), lambda r: bounded(r, -33.8, 96.1))


def tx787_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, 0.21), lambda r: bounded(r, -55.1, 90.2))


def hx947_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, -0.02), lambda r: bounded(r, -51.5, 93.4))


def bx913_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, -0.55), lambda r: bounded(r, -46.1, 106.7))


def hx161_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, 0.37), lambda r: bounded(r, -25.5, 103.0))


def bx539_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.46), lambda r: bounded(r, -27.7, 107.8))


def ax476_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, -0.47), lambda r: bounded(r, -34.4, 87.2))


def px691_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, -0.09), lambda r: bounded(r, -59.6, 90.8))


def wx80_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, -0.03), lambda r: bounded(r, -36.4, 83.6))


def px438_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, -0.07), lambda r: bounded(r, -45.2, 99.4))


def px425_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0021), lambda r: shifted(r, -0.43), lambda r: bounded(r, -35.5, 104.2))


def bx136_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.41), lambda r: bounded(r, -33.6, 89.7))


def tx116_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, 0.36), lambda r: bounded(r, -41.6, 83.8))


def px919_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.07), lambda r: bounded(r, -24.6, 93.5))


def ax258_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9994), lambda r: shifted(r, -0.51), lambda r: bounded(r, -24.8, 114.1))


def wx563_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, -0.36), lambda r: bounded(r, -31.2, 95.2))


def tx994_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, -0.17), lambda r: bounded(r, -42.6, 83.0))


def hx541_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, 0.09), lambda r: bounded(r, -38.7, 94.9))


def ax314_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, -0.53), lambda r: bounded(r, -27.7, 97.1))


def px595_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, -0.21), lambda r: bounded(r, -53.6, 91.5))


def wx972_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9879), lambda r: shifted(r, 0.45), lambda r: bounded(r, -43.9, 88.0))


def bx804_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, 0.48), lambda r: bounded(r, -22.2, 101.3))


def ax125_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, 0.07), lambda r: bounded(r, -20.4, 102.3))


def hx221_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, -0.36), lambda r: bounded(r, -23.0, 109.0))


def wx754_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.5), lambda r: bounded(r, -23.9, 87.4))


def hx171_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, -0.45), lambda r: bounded(r, -55.6, 119.1))


def wx576_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, 0.26), lambda r: bounded(r, -32.7, 111.4))


def tx916_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, 0.22), lambda r: bounded(r, -47.2, 104.8))


def hx491_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, 0.12), lambda r: bounded(r, -50.1, 105.6))


def tx871_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.12), lambda r: bounded(r, -27.6, 81.5))


def bx906_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, 0.17), lambda r: bounded(r, -57.6, 111.7))


def bx761_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.1), lambda r: bounded(r, -50.9, 91.7))


def hx538_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, -0.27), lambda r: bounded(r, -57.5, 109.9))


def wx890_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, -0.0), lambda r: bounded(r, -27.5, 119.3))


def hx478_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, 0.35), lambda r: bounded(r, -55.7, 83.3))


def ax199_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, -0.09), lambda r: bounded(r, -37.1, 82.1))


def ax432_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, -0.09), lambda r: bounded(r, -44.6, 116.1))


def tx102_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0113), lambda r: shifted(r, -0.03), lambda r: bounded(r, -22.2, 90.1))


def px201_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, -0.29), lambda r: bounded(r, -59.2, 89.1))


def ax880_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, -0.1), lambda r: bounded(r, -56.6, 117.9))


def px456_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, -0.2), lambda r: bounded(r, -22.6, 107.8))


def hx619_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, -0.46), lambda r: bounded(r, -53.0, 96.2))


def wx189_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, 0.1), lambda r: bounded(r, -59.3, 98.8))


def px596_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, 0.23), lambda r: bounded(r, -38.3, 92.1))


def bx829_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.41), lambda r: bounded(r, -40.7, 97.1))


def bx151_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.33), lambda r: bounded(r, -49.4, 94.4))


def bx365_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, -0.22), lambda r: bounded(r, -51.5, 115.4))


def tx57_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, -0.12), lambda r: bounded(r, -51.1, 107.1))


def bx565_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, -0.27), lambda r: bounded(r, -45.7, 108.3))


def ax531_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, 0.36), lambda r: bounded(r, -42.9, 116.7))


def ax877_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, -0.39), lambda r: bounded(r, -27.5, 96.5))


def hx139_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, 0.18), lambda r: bounded(r, -30.9, 109.0))


def bx647_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0037), lambda r: shifted(r, -0.28), lambda r: bounded(r, -39.6, 83.4))


def px359_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, 0.4), lambda r: bounded(r, -58.5, 102.2))


def ax469_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, -0.17), lambda r: bounded(r, -43.1, 97.7))


def tx928_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.52), lambda r: bounded(r, -35.9, 104.8))


def px212_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, 0.13), lambda r: bounded(r, -38.4, 113.9))


def ax493_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.03), lambda r: bounded(r, -28.5, 81.2))


def hx320_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, 0.33), lambda r: bounded(r, -45.3, 96.8))


def wx10_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9991), lambda r: shifted(r, 0.31), lambda r: bounded(r, -55.5, 87.0))


def tx395_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, -0.41), lambda r: bounded(r, -58.9, 106.8))


def px352_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.25), lambda r: bounded(r, -30.8, 101.3))


def bx985_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, -0.26), lambda r: bounded(r, -25.6, 80.7))


def wx774_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, 0.53), lambda r: bounded(r, -42.4, 112.7))


def hx152_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, -0.18), lambda r: bounded(r, -29.4, 94.1))


def bx178_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, 0.57), lambda r: bounded(r, -43.8, 84.8))


def bx548_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, 0.41), lambda r: bounded(r, -50.1, 101.8))


def tx741_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, 0.08), lambda r: bounded(r, -47.9, 96.0))


def bx144_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, 0.35), lambda r: bounded(r, -33.3, 101.9))


def tx227_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, 0.1), lambda r: bounded(r, -29.8, 81.1))


def bx590_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, -0.5), lambda r: bounded(r, -35.3, 98.3))


def hx421_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, -0.38), lambda r: bounded(r, -58.0, 85.7))


def hx73_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, -0.28), lambda r: bounded(r, -21.8, 119.1))


def bx539_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, 0.38), lambda r: bounded(r, -53.7, 81.3))


def hx394_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, -0.1), lambda r: bounded(r, -56.2, 96.6))


def ax869_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, 0.51), lambda r: bounded(r, -54.5, 88.3))


def px824_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, -0.48), lambda r: bounded(r, -42.2, 111.0))


def px818_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, 0.05), lambda r: bounded(r, -52.1, 84.4))


def ax224_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, -0.23), lambda r: bounded(r, -31.1, 106.6))


def hx160_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, 0.31), lambda r: bounded(r, -21.0, 94.1))


def hx680_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, -0.53), lambda r: bounded(r, -41.6, 105.8))


def hx984_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, 0.51), lambda r: bounded(r, -55.2, 99.9))


def tx478_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, -0.14), lambda r: bounded(r, -43.3, 94.3))


def hx697_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, 0.12), lambda r: bounded(r, -40.7, 118.0))


def wx690_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, -0.56), lambda r: bounded(r, -30.9, 110.6))


def px938_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, 0.58), lambda r: bounded(r, -43.7, 108.0))


def wx294_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, -0.31), lambda r: bounded(r, -45.2, 117.6))


def bx878_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.45), lambda r: bounded(r, -43.9, 119.0))


def tx950_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, 0.46), lambda r: bounded(r, -36.4, 102.1))


def bx3_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, -0.58), lambda r: bounded(r, -56.9, 83.3))


def hx318_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, -0.53), lambda r: bounded(r, -43.7, 96.2))


def wx127_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, 0.27), lambda r: bounded(r, -51.8, 102.8))


def bx211_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.02), lambda r: bounded(r, -45.6, 118.7))


def px824_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, -0.19), lambda r: bounded(r, -27.2, 84.1))


def px941_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, 0.13), lambda r: bounded(r, -46.1, 100.2))


def px49_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, 0.29), lambda r: bounded(r, -44.8, 112.3))


def hx131_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, -0.14), lambda r: bounded(r, -39.3, 96.5))


def px246_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, 0.35), lambda r: bounded(r, -26.8, 116.3))


def tx988_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.1), lambda r: bounded(r, -46.8, 87.6))


def wx168_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, -0.14), lambda r: bounded(r, -22.9, 86.0))


def bx721_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, -0.35), lambda r: bounded(r, -34.6, 92.5))


def hx804_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, -0.34), lambda r: bounded(r, -31.5, 100.6))


def tx552_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, 0.12), lambda r: bounded(r, -56.7, 92.8))


def bx688_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, -0.15), lambda r: bounded(r, -59.7, 97.4))


def ax321_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, 0.48), lambda r: bounded(r, -46.6, 118.6))


def px882_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, -0.58), lambda r: bounded(r, -29.7, 97.2))


def hx72_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, 0.6), lambda r: bounded(r, -50.3, 113.2))


def tx61_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, 0.37), lambda r: bounded(r, -39.7, 92.4))


def tx240_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, 0.38), lambda r: bounded(r, -56.3, 83.7))


def hx270_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, -0.36), lambda r: bounded(r, -49.9, 82.3))


def px535_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, -0.35), lambda r: bounded(r, -27.4, 100.2))


def bx986_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9984), lambda r: shifted(r, -0.29), lambda r: bounded(r, -31.1, 85.4))


def tx436_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, 0.22), lambda r: bounded(r, -41.2, 115.4))


def ax444_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, -0.17), lambda r: bounded(r, -46.4, 111.2))


def wx838_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, 0.4), lambda r: bounded(r, -48.2, 117.9))


def ax531_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, -0.05), lambda r: bounded(r, -32.6, 106.4))


def tx195_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, 0.06), lambda r: bounded(r, -36.1, 105.6))


def tx953_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, -0.46), lambda r: bounded(r, -51.2, 110.7))


def ax928_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, 0.02), lambda r: bounded(r, -27.6, 94.0))


def wx129_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, -0.53), lambda r: bounded(r, -56.6, 94.6))


def bx827_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, 0.45), lambda r: bounded(r, -50.8, 107.9))


def px448_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, 0.24), lambda r: bounded(r, -24.5, 103.0))


def bx703_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, -0.32), lambda r: bounded(r, -49.5, 93.3))


def ax744_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, -0.18), lambda r: bounded(r, -21.8, 98.2))


def ax617_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, -0.33), lambda r: bounded(r, -28.7, 102.4))


def wx129_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, 0.6), lambda r: bounded(r, -28.8, 82.5))


def hx912_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, -0.09), lambda r: bounded(r, -57.8, 88.4))


def tx921_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, 0.49), lambda r: bounded(r, -37.7, 99.4))


def px164_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, -0.01), lambda r: bounded(r, -21.4, 86.7))


def tx279_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, -0.1), lambda r: bounded(r, -25.2, 88.5))


def tx374_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, 0.43), lambda r: bounded(r, -33.0, 110.0))


def px761_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, 0.25), lambda r: bounded(r, -21.3, 118.9))


def tx208_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, -0.52), lambda r: bounded(r, -32.2, 105.5))


def px222_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, -0.36), lambda r: bounded(r, -37.3, 117.4))


def wx943_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, -0.24), lambda r: bounded(r, -48.1, 111.3))


def tx164_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, -0.19), lambda r: bounded(r, -54.1, 108.9))


def tx668_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.23), lambda r: bounded(r, -57.2, 96.0))


def px414_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, 0.12), lambda r: bounded(r, -40.3, 99.9))


def tx706_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.32), lambda r: bounded(r, -49.4, 112.7))


def ax350_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, -0.51), lambda r: bounded(r, -37.1, 100.8))


def px569_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, -0.17), lambda r: bounded(r, -56.0, 112.2))


def hx833_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0064), lambda r: shifted(r, -0.59), lambda r: bounded(r, -35.8, 84.2))


def ax361_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, -0.08), lambda r: bounded(r, -51.8, 113.3))


def hx728_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, 0.46), lambda r: bounded(r, -55.0, 92.2))


def wx104_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, 0.25), lambda r: bounded(r, -59.7, 93.6))


def bx273_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, -0.53), lambda r: bounded(r, -35.2, 81.9))


def ax616_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.16), lambda r: bounded(r, -56.8, 89.1))


def tx219_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, 0.31), lambda r: bounded(r, -20.4, 108.2))


def wx438_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, -0.22), lambda r: bounded(r, -49.2, 91.5))


def tx548_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, 0.29), lambda r: bounded(r, -58.2, 109.8))


def hx32_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, -0.08), lambda r: bounded(r, -28.1, 106.8))


def tx905_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, 0.29), lambda r: bounded(r, -59.9, 116.6))


def ax174_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, -0.56), lambda r: bounded(r, -25.6, 95.0))


def wx959_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, -0.06), lambda r: bounded(r, -54.7, 81.3))


def wx33_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.4), lambda r: bounded(r, -40.1, 111.0))


def tx448_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, -0.18), lambda r: bounded(r, -37.3, 82.0))


def bx987_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, -0.6), lambda r: bounded(r, -46.8, 102.2))


def ax919_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.3), lambda r: bounded(r, -54.2, 101.2))


def bx181_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, -0.6), lambda r: bounded(r, -52.2, 90.2))


def ax852_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, 0.59), lambda r: bounded(r, -23.8, 81.2))


def tx37_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.29), lambda r: bounded(r, -40.0, 81.2))


def wx409_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, 0.37), lambda r: bounded(r, -33.3, 119.3))


def ax866_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, -0.08), lambda r: bounded(r, -28.6, 119.4))


def bx812_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0062), lambda r: shifted(r, -0.1), lambda r: bounded(r, -42.1, 113.5))


def ax182_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, 0.48), lambda r: bounded(r, -32.9, 105.7))


def wx109_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, 0.21), lambda r: bounded(r, -44.5, 100.9))


def hx201_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, -0.25), lambda r: bounded(r, -40.7, 80.1))


def hx55_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, -0.57), lambda r: bounded(r, -34.8, 119.7))


def wx557_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, 0.48), lambda r: bounded(r, -21.2, 91.3))


def ax268_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, 0.07), lambda r: bounded(r, -40.1, 87.3))


def bx752_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.24), lambda r: bounded(r, -52.9, 83.5))


def hx179_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0147), lambda r: shifted(r, 0.19), lambda r: bounded(r, -54.1, 95.2))


def hx672_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, 0.54), lambda r: bounded(r, -43.4, 108.9))


def bx549_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, -0.44), lambda r: bounded(r, -54.6, 94.5))


def wx233_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, 0.13), lambda r: bounded(r, -21.3, 82.8))


def hx611_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, -0.26), lambda r: bounded(r, -46.1, 93.8))


def tx142_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.5), lambda r: bounded(r, -54.6, 114.1))


def wx614_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, -0.52), lambda r: bounded(r, -43.4, 84.9))


def bx848_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, -0.14), lambda r: bounded(r, -58.9, 112.1))


def px478_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, -0.58), lambda r: bounded(r, -45.6, 102.1))


def px789_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, 0.6), lambda r: bounded(r, -38.7, 97.0))


def tx401_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9915), lambda r: shifted(r, -0.14), lambda r: bounded(r, -56.1, 104.2))


def ax543_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, -0.47), lambda r: bounded(r, -30.5, 110.6))


def wx697_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, -0.0), lambda r: bounded(r, -30.1, 88.9))


def px423_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, 0.23), lambda r: bounded(r, -45.3, 82.2))


def ax715_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, 0.24), lambda r: bounded(r, -31.3, 86.2))


def tx160_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, -0.35), lambda r: bounded(r, -39.3, 90.6))


def tx783_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, -0.47), lambda r: bounded(r, -38.6, 82.1))


def ax985_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, -0.29), lambda r: bounded(r, -20.5, 114.1))


def tx534_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, -0.51), lambda r: bounded(r, -55.4, 95.6))


def px968_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.18), lambda r: bounded(r, -58.6, 97.7))


def ax405_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, -0.38), lambda r: bounded(r, -37.7, 87.3))


def bx214_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, 0.1), lambda r: bounded(r, -37.9, 100.1))


def bx286_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, 0.2), lambda r: bounded(r, -25.1, 80.6))


def ax346_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, -0.22), lambda r: bounded(r, -56.6, 106.0))


def wx387_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, 0.42), lambda r: bounded(r, -35.6, 108.0))


def bx314_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, 0.34), lambda r: bounded(r, -48.6, 85.9))


def bx22_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, 0.36), lambda r: bounded(r, -28.2, 87.1))


def bx869_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, -0.4), lambda r: bounded(r, -50.7, 112.5))


def px688_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, -0.23), lambda r: bounded(r, -49.4, 89.9))


def tx605_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, 0.39), lambda r: bounded(r, -26.9, 115.6))


def ax370_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, -0.3), lambda r: bounded(r, -25.2, 118.9))


def wx389_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, -0.23), lambda r: bounded(r, -52.8, 85.0))


def bx64_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, -0.09), lambda r: bounded(r, -58.1, 82.8))


def wx206_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, -0.42), lambda r: bounded(r, -28.0, 103.8))


def hx968_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, -0.43), lambda r: bounded(r, -42.5, 108.9))


def bx621_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0077), lambda r: shifted(r, 0.1), lambda r: bounded(r, -36.1, 97.4))


def ax492_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0084), lambda r: shifted(r, 0.31), lambda r: bounded(r, -57.8, 87.9))


def bx238_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, -0.58), lambda r: bounded(r, -44.8, 97.0))


def px973_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, -0.34), lambda r: bounded(r, -37.0, 114.3))


def tx28_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.27), lambda r: bounded(r, -36.2, 84.5))


def wx417_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, -0.22), lambda r: bounded(r, -32.1, 112.8))


def wx102_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, -0.36), lambda r: bounded(r, -57.5, 86.2))


def wx564_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, -0.13), lambda r: bounded(r, -41.8, 108.0))


def hx631_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.23), lambda r: bounded(r, -33.6, 82.0))


def bx748_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, 0.1), lambda r: bounded(r, -37.6, 99.5))


def hx622_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, 0.02), lambda r: bounded(r, -47.0, 80.8))


def tx835_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, -0.45), lambda r: bounded(r, -51.2, 105.6))


def tx380_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, 0.26), lambda r: bounded(r, -40.4, 83.1))


def px362_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, 0.2), lambda r: bounded(r, -24.1, 104.2))


def ax543_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, -0.45), lambda r: bounded(r, -54.6, 94.3))


def wx831_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, 0.22), lambda r: bounded(r, -52.3, 111.5))


def px106_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, -0.35), lambda r: bounded(r, -25.3, 110.6))


def wx475_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, -0.12), lambda r: bounded(r, -24.6, 88.8))


def ax552_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.44), lambda r: bounded(r, -50.1, 107.4))


def bx407_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, 0.11), lambda r: bounded(r, -51.5, 99.3))


def wx114_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, 0.27), lambda r: bounded(r, -49.0, 86.8))


def hx550_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, 0.01), lambda r: bounded(r, -39.7, 111.2))


def tx762_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, -0.24), lambda r: bounded(r, -44.4, 84.4))


def wx758_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, 0.35), lambda r: bounded(r, -41.4, 115.4))


def tx920_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.25), lambda r: bounded(r, -21.7, 107.2))


def hx957_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9963), lambda r: shifted(r, 0.34), lambda r: bounded(r, -56.9, 84.5))


def wx38_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, -0.05), lambda r: bounded(r, -28.0, 82.4))


def ax156_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, -0.51), lambda r: bounded(r, -54.1, 95.6))


def ax746_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, 0.16), lambda r: bounded(r, -41.6, 80.5))


def wx652_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, 0.38), lambda r: bounded(r, -38.9, 112.2))


def hx319_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, -0.17), lambda r: bounded(r, -57.2, 111.1))


def tx956_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, -0.19), lambda r: bounded(r, -36.2, 109.4))


def ax656_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, -0.54), lambda r: bounded(r, -57.2, 99.2))


def hx53_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0075), lambda r: shifted(r, -0.31), lambda r: bounded(r, -37.7, 108.2))


def tx853_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, 0.01), lambda r: bounded(r, -24.9, 110.4))


def bx951_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.994), lambda r: shifted(r, 0.34), lambda r: bounded(r, -38.3, 98.4))


def px709_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, 0.57), lambda r: bounded(r, -34.4, 92.7))


def tx797_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9931), lambda r: shifted(r, 0.4), lambda r: bounded(r, -57.7, 84.1))


def wx735_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.42), lambda r: bounded(r, -33.5, 95.9))


def tx864_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, 0.21), lambda r: bounded(r, -59.2, 97.1))


def ax132_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, 0.35), lambda r: bounded(r, -29.6, 109.1))


def bx411_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, 0.08), lambda r: bounded(r, -43.0, 97.1))


def px772_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, -0.41), lambda r: bounded(r, -44.5, 105.9))


def bx851_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, 0.34), lambda r: bounded(r, -59.2, 118.1))


def hx192_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, 0.18), lambda r: bounded(r, -52.1, 99.2))


def hx396_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, 0.06), lambda r: bounded(r, -28.2, 112.7))


def hx971_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, 0.05), lambda r: bounded(r, -36.7, 98.6))


def tx246_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, 0.4), lambda r: bounded(r, -32.8, 88.1))


def hx272_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, -0.13), lambda r: bounded(r, -50.6, 84.5))


def wx188_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, 0.1), lambda r: bounded(r, -28.0, 117.5))


def px126_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, -0.07), lambda r: bounded(r, -32.5, 101.8))


def wx419_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, -0.12), lambda r: bounded(r, -46.9, 109.5))


def px555_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, 0.16), lambda r: bounded(r, -48.6, 109.9))


def px530_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, -0.47), lambda r: bounded(r, -48.2, 107.9))


def px350_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, 0.14), lambda r: bounded(r, -46.4, 108.6))


def ax187_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, -0.3), lambda r: bounded(r, -44.3, 80.0))


def px98_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, -0.34), lambda r: bounded(r, -36.1, 116.5))


def tx8_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.46), lambda r: bounded(r, -24.9, 111.0))


def wx574_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0139), lambda r: shifted(r, 0.23), lambda r: bounded(r, -24.8, 108.4))


def hx403_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, -0.05), lambda r: bounded(r, -40.3, 87.1))


def tx99_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, -0.09), lambda r: bounded(r, -46.8, 109.9))


def tx380_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0024), lambda r: shifted(r, 0.37), lambda r: bounded(r, -31.1, 111.2))


def wx442_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, -0.18), lambda r: bounded(r, -58.5, 93.8))


def px177_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, 0.42), lambda r: bounded(r, -33.9, 87.9))


def ax230_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0113), lambda r: shifted(r, -0.49), lambda r: bounded(r, -23.1, 113.2))


def wx599_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0077), lambda r: shifted(r, 0.57), lambda r: bounded(r, -49.0, 88.5))


def px997_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, 0.24), lambda r: bounded(r, -27.5, 108.8))


def ax490_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, -0.34), lambda r: bounded(r, -24.2, 118.9))


def px747_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, 0.26), lambda r: bounded(r, -46.9, 87.8))


def px282_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, -0.06), lambda r: bounded(r, -23.9, 83.0))


def hx265_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, 0.01), lambda r: bounded(r, -55.5, 113.0))


def px889_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, 0.08), lambda r: bounded(r, -34.7, 100.2))


def hx983_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, -0.05), lambda r: bounded(r, -53.0, 86.7))


def bx341_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, -0.13), lambda r: bounded(r, -56.4, 80.0))


def px741_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, -0.55), lambda r: bounded(r, -50.2, 87.9))


def hx157_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, -0.55), lambda r: bounded(r, -23.7, 85.3))


def px155_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, -0.27), lambda r: bounded(r, -49.4, 100.9))


def wx744_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, 0.24), lambda r: bounded(r, -39.4, 108.4))


def hx387_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, -0.49), lambda r: bounded(r, -20.1, 86.3))


def px869_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, -0.39), lambda r: bounded(r, -36.3, 103.2))


def tx507_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, 0.42), lambda r: bounded(r, -55.7, 99.3))


def tx14_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, 0.38), lambda r: bounded(r, -21.5, 109.9))


def wx236_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, -0.04), lambda r: bounded(r, -56.1, 111.2))


def wx630_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, 0.26), lambda r: bounded(r, -52.6, 110.7))


def tx554_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, -0.45), lambda r: bounded(r, -35.2, 82.2))


def bx812_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, 0.54), lambda r: bounded(r, -48.3, 85.5))


def px408_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, -0.32), lambda r: bounded(r, -55.7, 105.0))


def px782_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, -0.14), lambda r: bounded(r, -55.9, 80.7))


def ax505_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, -0.25), lambda r: bounded(r, -33.2, 117.9))


def tx319_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, 0.33), lambda r: bounded(r, -23.2, 108.4))


def ax645_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, 0.57), lambda r: bounded(r, -39.4, 103.2))


def tx206_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, 0.42), lambda r: bounded(r, -60.0, 114.5))


def px899_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, 0.06), lambda r: bounded(r, -33.1, 97.3))


def ax895_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9963), lambda r: shifted(r, -0.19), lambda r: bounded(r, -46.0, 99.6))


def tx464_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, 0.46), lambda r: bounded(r, -30.9, 109.7))


def hx598_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, -0.51), lambda r: bounded(r, -34.7, 112.2))


def wx42_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, 0.58), lambda r: bounded(r, -37.9, 84.9))


def bx492_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, 0.4), lambda r: bounded(r, -43.8, 83.6))


def bx517_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, 0.46), lambda r: bounded(r, -52.4, 107.6))


def bx635_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, -0.31), lambda r: bounded(r, -57.5, 99.6))


def hx319_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, 0.52), lambda r: bounded(r, -35.5, 108.0))


def tx9_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, 0.06), lambda r: bounded(r, -54.1, 83.1))


def tx56_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0046), lambda r: shifted(r, 0.08), lambda r: bounded(r, -53.0, 90.2))


def tx49_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, -0.48), lambda r: bounded(r, -59.9, 90.0))


def hx849_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, 0.57), lambda r: bounded(r, -42.4, 103.2))


def px633_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.51), lambda r: bounded(r, -44.5, 117.4))


def px979_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, 0.46), lambda r: bounded(r, -36.0, 103.5))


def hx601_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, 0.05), lambda r: bounded(r, -20.3, 91.7))


def hx548_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, -0.31), lambda r: bounded(r, -32.3, 101.6))


def hx367_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, -0.34), lambda r: bounded(r, -23.2, 86.1))


def wx614_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, 0.17), lambda r: bounded(r, -49.4, 80.6))


def tx727_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, -0.26), lambda r: bounded(r, -30.6, 116.8))


def px804_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, -0.25), lambda r: bounded(r, -31.4, 92.9))


def px856_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, 0.08), lambda r: bounded(r, -29.6, 98.2))


def ax425_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, 0.12), lambda r: bounded(r, -39.9, 83.4))


def wx701_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, 0.42), lambda r: bounded(r, -52.9, 84.8))


def px501_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.44), lambda r: bounded(r, -24.0, 116.9))


def wx90_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, 0.42), lambda r: bounded(r, -41.7, 115.8))


def hx555_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, -0.41), lambda r: bounded(r, -31.8, 118.4))


def hx145_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, 0.05), lambda r: bounded(r, -59.7, 81.6))


def hx959_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, 0.06), lambda r: bounded(r, -57.8, 86.4))


def bx984_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, 0.0), lambda r: bounded(r, -57.3, 114.0))


def bx347_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, -0.35), lambda r: bounded(r, -31.4, 106.6))


def px54_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, -0.5), lambda r: bounded(r, -48.1, 83.2))


def tx923_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, -0.58), lambda r: bounded(r, -23.5, 100.5))


def px546_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.07), lambda r: bounded(r, -31.9, 101.4))


def wx922_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, 0.23), lambda r: bounded(r, -30.1, 95.8))


def wx461_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, -0.46), lambda r: bounded(r, -28.4, 110.4))


def px670_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, 0.34), lambda r: bounded(r, -23.9, 89.2))


def hx51_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, 0.58), lambda r: bounded(r, -55.3, 101.6))


def wx138_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, -0.03), lambda r: bounded(r, -36.5, 90.7))


def hx559_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, 0.25), lambda r: bounded(r, -40.4, 108.2))


def px18_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.48), lambda r: bounded(r, -52.5, 96.0))


def ax155_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, -0.4), lambda r: bounded(r, -57.8, 115.9))


def bx781_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, -0.07), lambda r: bounded(r, -32.8, 105.9))


def ax226_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, 0.48), lambda r: bounded(r, -20.6, 92.7))


def bx655_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, 0.32), lambda r: bounded(r, -52.6, 100.3))


def tx799_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.32), lambda r: bounded(r, -41.4, 90.8))


def hx225_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, 0.4), lambda r: bounded(r, -26.6, 119.7))


def bx356_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, -0.39), lambda r: bounded(r, -30.7, 91.5))


def hx510_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, -0.23), lambda r: bounded(r, -31.6, 118.7))


def tx669_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, 0.5), lambda r: bounded(r, -34.8, 103.3))


def px61_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, 0.18), lambda r: bounded(r, -33.6, 108.7))


def hx298_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, 0.15), lambda r: bounded(r, -46.0, 82.3))


def bx30_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, -0.46), lambda r: bounded(r, -48.9, 96.4))


def ax563_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, -0.26), lambda r: bounded(r, -23.5, 87.7))


def wx163_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.4), lambda r: bounded(r, -23.9, 82.9))


def wx440_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, -0.4), lambda r: bounded(r, -47.2, 104.1))


def px188_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0077), lambda r: shifted(r, 0.3), lambda r: bounded(r, -40.9, 90.5))


def bx981_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, 0.57), lambda r: bounded(r, -59.1, 105.7))


def bx444_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.02), lambda r: bounded(r, -35.3, 94.2))


def px454_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, 0.54), lambda r: bounded(r, -48.3, 89.0))


def wx938_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, -0.1), lambda r: bounded(r, -25.9, 94.7))


def wx205_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, -0.5), lambda r: bounded(r, -44.4, 82.7))


def wx494_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, -0.44), lambda r: bounded(r, -21.7, 89.8))


def px439_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, -0.42), lambda r: bounded(r, -41.6, 119.9))


def bx675_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, 0.55), lambda r: bounded(r, -22.3, 85.7))


def hx382_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, 0.32), lambda r: bounded(r, -46.2, 83.6))


def wx258_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, 0.06), lambda r: bounded(r, -26.4, 97.3))


def bx482_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, 0.57), lambda r: bounded(r, -45.0, 99.6))


def ax843_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, 0.31), lambda r: bounded(r, -53.0, 97.9))


def wx548_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.24), lambda r: bounded(r, -51.6, 87.1))


def wx650_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, 0.36), lambda r: bounded(r, -55.3, 106.5))


def ax696_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9905), lambda r: shifted(r, -0.25), lambda r: bounded(r, -56.8, 86.2))


def wx820_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.47), lambda r: bounded(r, -44.7, 102.9))


def wx987_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, -0.04), lambda r: bounded(r, -33.6, 107.5))


def hx728_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, -0.34), lambda r: bounded(r, -49.6, 109.3))


def bx313_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.49), lambda r: bounded(r, -27.7, 106.9))


def hx702_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, 0.45), lambda r: bounded(r, -33.6, 105.7))


def hx970_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, 0.05), lambda r: bounded(r, -22.9, 86.3))


def px974_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, 0.59), lambda r: bounded(r, -44.6, 101.9))


def hx285_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, -0.14), lambda r: bounded(r, -43.3, 87.1))


def wx54_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, -0.31), lambda r: bounded(r, -40.5, 112.9))


def tx62_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, 0.6), lambda r: bounded(r, -24.2, 108.7))


def tx969_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, -0.05), lambda r: bounded(r, -37.9, 113.4))


def wx468_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, -0.08), lambda r: bounded(r, -25.7, 104.4))


def px467_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, -0.25), lambda r: bounded(r, -50.5, 115.6))


def px137_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, -0.02), lambda r: bounded(r, -31.1, 87.7))


def bx775_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, 0.4), lambda r: bounded(r, -54.0, 86.5))


def hx589_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0139), lambda r: shifted(r, 0.04), lambda r: bounded(r, -37.5, 85.4))


def wx305_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, -0.27), lambda r: bounded(r, -53.1, 80.4))


def wx985_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, 0.56), lambda r: bounded(r, -43.7, 103.3))


def ax365_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, 0.03), lambda r: bounded(r, -45.9, 118.5))


def bx891_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.04), lambda r: bounded(r, -46.2, 107.1))


def wx564_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, -0.07), lambda r: bounded(r, -29.5, 85.2))


def px137_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, -0.13), lambda r: bounded(r, -43.7, 94.1))


def hx798_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, -0.15), lambda r: bounded(r, -35.5, 96.4))


def ax737_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, -0.49), lambda r: bounded(r, -57.6, 87.3))


def bx600_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, -0.56), lambda r: bounded(r, -57.3, 97.9))


def ax699_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, 0.49), lambda r: bounded(r, -28.4, 83.1))


def hx834_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, -0.54), lambda r: bounded(r, -55.3, 117.3))


def px723_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, 0.38), lambda r: bounded(r, -20.4, 106.7))


def bx255_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, -0.52), lambda r: bounded(r, -35.1, 95.9))


def ax283_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, 0.34), lambda r: bounded(r, -49.3, 108.9))


def tx481_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, 0.48), lambda r: bounded(r, -57.6, 109.6))


def wx219_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, -0.3), lambda r: bounded(r, -37.0, 100.4))


def tx264_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, -0.43), lambda r: bounded(r, -36.0, 80.7))


def hx659_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, -0.16), lambda r: bounded(r, -29.0, 80.4))


def wx112_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, 0.25), lambda r: bounded(r, -23.3, 111.8))


def wx338_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, 0.1), lambda r: bounded(r, -39.6, 87.3))


def ax55_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, 0.19), lambda r: bounded(r, -24.7, 102.8))


def tx186_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, 0.36), lambda r: bounded(r, -34.7, 110.3))


def bx702_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, -0.27), lambda r: bounded(r, -47.1, 107.7))


def wx67_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.12), lambda r: bounded(r, -40.1, 91.5))


def hx812_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, 0.32), lambda r: bounded(r, -41.0, 118.7))


def wx585_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, 0.14), lambda r: bounded(r, -42.2, 88.1))


def wx415_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, 0.52), lambda r: bounded(r, -49.1, 90.2))


def ax879_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, 0.33), lambda r: bounded(r, -45.4, 85.9))


def px528_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.15), lambda r: bounded(r, -30.4, 118.2))


def ax461_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9879), lambda r: shifted(r, -0.01), lambda r: bounded(r, -45.6, 87.9))


def hx568_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, 0.02), lambda r: bounded(r, -55.1, 97.5))


def hx682_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, 0.04), lambda r: bounded(r, -30.3, 91.2))


def ax232_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, 0.19), lambda r: bounded(r, -48.0, 99.7))


def bx396_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, 0.43), lambda r: bounded(r, -40.9, 96.6))


def wx15_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, -0.0), lambda r: bounded(r, -39.9, 99.4))


def tx599_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.34), lambda r: bounded(r, -48.9, 115.2))


def hx247_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, -0.4), lambda r: bounded(r, -53.1, 91.8))


def tx763_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, -0.38), lambda r: bounded(r, -38.0, 109.6))


def bx875_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, -0.16), lambda r: bounded(r, -25.8, 103.5))


def px432_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, -0.25), lambda r: bounded(r, -26.1, 91.9))


def px894_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9931), lambda r: shifted(r, 0.37), lambda r: bounded(r, -25.4, 88.0))


def hx662_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, -0.55), lambda r: bounded(r, -27.1, 111.5))


def tx719_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, 0.6), lambda r: bounded(r, -29.5, 115.8))


def px775_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0113), lambda r: shifted(r, 0.25), lambda r: bounded(r, -21.7, 101.7))


def wx412_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, 0.28), lambda r: bounded(r, -35.5, 108.9))


def tx757_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, 0.12), lambda r: bounded(r, -21.5, 81.3))


def px843_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, 0.4), lambda r: bounded(r, -39.2, 95.0))


def px490_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, -0.15), lambda r: bounded(r, -51.1, 105.9))


def hx848_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, 0.04), lambda r: bounded(r, -41.6, 104.8))


def tx44_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, 0.11), lambda r: bounded(r, -48.6, 90.5))


def ax544_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, -0.27), lambda r: bounded(r, -53.1, 110.9))


def tx402_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, -0.58), lambda r: bounded(r, -33.6, 84.8))


def wx935_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, -0.44), lambda r: bounded(r, -25.8, 91.7))


def hx910_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, 0.39), lambda r: bounded(r, -29.6, 92.6))


def px394_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, 0.42), lambda r: bounded(r, -41.1, 94.5))


def px601_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, 0.27), lambda r: bounded(r, -43.2, 100.7))


def hx912_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, 0.59), lambda r: bounded(r, -32.0, 99.5))


def tx809_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, -0.6), lambda r: bounded(r, -45.0, 85.4))


def ax713_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, 0.41), lambda r: bounded(r, -20.1, 114.6))


def tx913_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, 0.55), lambda r: bounded(r, -39.1, 81.5))


def bx591_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, -0.58), lambda r: bounded(r, -58.5, 99.1))


def bx248_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, 0.09), lambda r: bounded(r, -29.6, 96.5))


def px756_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0082), lambda r: shifted(r, -0.22), lambda r: bounded(r, -51.0, 119.1))


def px578_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, 0.46), lambda r: bounded(r, -55.9, 84.0))


def hx588_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, 0.23), lambda r: bounded(r, -26.1, 97.7))


def px311_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9938), lambda r: shifted(r, -0.27), lambda r: bounded(r, -26.4, 112.3))


def px739_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, 0.06), lambda r: bounded(r, -57.4, 93.4))


def hx716_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9984), lambda r: shifted(r, -0.11), lambda r: bounded(r, -23.3, 86.1))


def hx995_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9995), lambda r: shifted(r, 0.19), lambda r: bounded(r, -31.4, 93.2))


def bx617_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, -0.28), lambda r: bounded(r, -32.8, 114.5))


def ax539_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, 0.14), lambda r: bounded(r, -47.4, 95.6))


def ax445_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, 0.14), lambda r: bounded(r, -33.8, 116.9))


def ax817_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, 0.15), lambda r: bounded(r, -41.2, 94.8))


def bx747_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, -0.14), lambda r: bounded(r, -42.6, 89.9))


def bx664_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, 0.08), lambda r: bounded(r, -40.6, 119.8))


def px615_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0113), lambda r: shifted(r, 0.22), lambda r: bounded(r, -41.8, 119.2))


def hx79_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0046), lambda r: shifted(r, -0.54), lambda r: bounded(r, -58.7, 110.1))


def tx447_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.0), lambda r: bounded(r, -22.2, 104.5))


def px529_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, 0.32), lambda r: bounded(r, -20.9, 98.8))


def px901_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, 0.07), lambda r: bounded(r, -52.7, 98.4))


def hx180_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, -0.51), lambda r: bounded(r, -46.4, 107.4))


def ax687_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.44), lambda r: bounded(r, -21.3, 89.0))


def hx795_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, -0.25), lambda r: bounded(r, -50.0, 106.8))


def wx580_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, -0.23), lambda r: bounded(r, -54.5, 80.5))


def bx75_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, 0.43), lambda r: bounded(r, -41.3, 94.3))


def px913_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, -0.5), lambda r: bounded(r, -55.3, 112.0))


def px434_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9905), lambda r: shifted(r, -0.34), lambda r: bounded(r, -52.8, 106.3))


def tx236_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, 0.3), lambda r: bounded(r, -54.5, 119.4))


def bx745_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, -0.01), lambda r: bounded(r, -40.0, 104.4))


def px687_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, -0.51), lambda r: bounded(r, -60.0, 83.7))


def ax700_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.19), lambda r: bounded(r, -28.4, 99.8))


def tx687_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, -0.52), lambda r: bounded(r, -54.7, 106.0))


def bx598_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, 0.08), lambda r: bounded(r, -34.2, 106.8))


def wx10_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.17), lambda r: bounded(r, -50.6, 93.8))


def tx608_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, -0.21), lambda r: bounded(r, -34.1, 92.9))


def wx575_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, 0.43), lambda r: bounded(r, -52.7, 112.1))


def ax793_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, 0.34), lambda r: bounded(r, -59.2, 117.6))


def hx918_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, -0.12), lambda r: bounded(r, -48.2, 86.1))


def tx654_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, 0.26), lambda r: bounded(r, -20.9, 94.1))


def tx507_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, -0.36), lambda r: bounded(r, -30.3, 117.3))


def tx416_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, -0.05), lambda r: bounded(r, -44.1, 87.5))


def px638_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, -0.08), lambda r: bounded(r, -34.8, 117.0))


def bx683_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, -0.16), lambda r: bounded(r, -56.8, 83.0))


def tx786_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, -0.48), lambda r: bounded(r, -32.1, 118.6))


def wx712_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, 0.25), lambda r: bounded(r, -26.4, 86.0))


def px813_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, 0.35), lambda r: bounded(r, -48.0, 87.0))


def tx659_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, 0.46), lambda r: bounded(r, -29.9, 111.9))


def ax81_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, 0.32), lambda r: bounded(r, -26.8, 102.7))


def ax258_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, -0.57), lambda r: bounded(r, -23.4, 117.2))


def bx186_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, -0.58), lambda r: bounded(r, -35.5, 107.0))


def wx461_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, -0.16), lambda r: bounded(r, -39.5, 95.2))


def hx120_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0062), lambda r: shifted(r, -0.35), lambda r: bounded(r, -25.8, 106.0))


def ax712_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9963), lambda r: shifted(r, 0.11), lambda r: bounded(r, -55.8, 93.1))


def bx454_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, -0.11), lambda r: bounded(r, -31.5, 83.3))


def ax213_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, -0.16), lambda r: bounded(r, -56.1, 89.5))


def px702_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, 0.27), lambda r: bounded(r, -55.1, 94.5))


def px335_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, -0.37), lambda r: bounded(r, -20.6, 88.7))


def hx951_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, -0.24), lambda r: bounded(r, -53.1, 84.0))


def tx389_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, -0.27), lambda r: bounded(r, -37.1, 100.0))


def px417_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, 0.41), lambda r: bounded(r, -48.7, 93.3))


def bx64_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, 0.44), lambda r: bounded(r, -58.3, 100.2))


def wx910_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, -0.26), lambda r: bounded(r, -37.3, 84.9))


def wx286_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9963), lambda r: shifted(r, 0.53), lambda r: bounded(r, -52.5, 81.9))


def px762_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, -0.35), lambda r: bounded(r, -47.2, 97.4))


def tx654_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, 0.28), lambda r: bounded(r, -29.6, 104.4))


def tx36_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, -0.25), lambda r: bounded(r, -52.1, 95.1))


def hx11_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, -0.58), lambda r: bounded(r, -23.2, 94.9))


def bx968_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, -0.33), lambda r: bounded(r, -25.9, 114.2))


def wx556_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, -0.03), lambda r: bounded(r, -51.8, 108.0))


def px177_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, 0.5), lambda r: bounded(r, -25.5, 99.8))


def px173_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, -0.5), lambda r: bounded(r, -20.6, 108.2))


def ax692_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, -0.56), lambda r: bounded(r, -48.0, 114.0))


def tx371_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, -0.16), lambda r: bounded(r, -50.1, 103.6))


def wx8_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, -0.38), lambda r: bounded(r, -52.8, 107.1))


def wx20_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, 0.21), lambda r: bounded(r, -25.3, 93.7))


def hx689_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, -0.05), lambda r: bounded(r, -55.4, 106.3))


def bx827_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, -0.56), lambda r: bounded(r, -35.6, 108.7))


def hx355_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0075), lambda r: shifted(r, -0.15), lambda r: bounded(r, -53.9, 86.3))


def hx717_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.2), lambda r: bounded(r, -35.0, 99.8))


def bx798_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, -0.18), lambda r: bounded(r, -54.9, 96.5))


def wx25_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.06), lambda r: bounded(r, -58.8, 93.3))


def wx3_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.15), lambda r: bounded(r, -29.1, 105.3))


def ax991_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, 0.14), lambda r: bounded(r, -56.8, 94.9))


def hx249_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.58), lambda r: bounded(r, -22.0, 97.1))


def tx28_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, 0.5), lambda r: bounded(r, -33.1, 94.8))


def tx354_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, -0.26), lambda r: bounded(r, -52.4, 83.8))


def wx463_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, -0.23), lambda r: bounded(r, -41.3, 95.0))


def bx306_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, -0.38), lambda r: bounded(r, -31.2, 97.6))


def tx326_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, -0.45), lambda r: bounded(r, -54.0, 94.0))


def hx191_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0032), lambda r: shifted(r, 0.38), lambda r: bounded(r, -47.3, 101.5))


def bx608_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, 0.26), lambda r: bounded(r, -21.2, 85.8))


def px409_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0062), lambda r: shifted(r, -0.12), lambda r: bounded(r, -58.8, 112.1))


def hx925_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, -0.09), lambda r: bounded(r, -21.0, 109.8))


def ax891_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, -0.07), lambda r: bounded(r, -38.4, 105.8))


def ax635_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0145), lambda r: shifted(r, -0.56), lambda r: bounded(r, -46.2, 119.3))


def px25_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, -0.37), lambda r: bounded(r, -27.7, 108.7))


def hx262_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, -0.55), lambda r: bounded(r, -28.3, 110.7))


def wx267_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, -0.41), lambda r: bounded(r, -49.6, 110.6))


def px254_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, 0.53), lambda r: bounded(r, -20.5, 90.3))


def ax440_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, -0.56), lambda r: bounded(r, -40.8, 88.7))


def ax303_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, 0.39), lambda r: bounded(r, -55.9, 91.0))


def tx824_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, 0.44), lambda r: bounded(r, -50.3, 90.6))


def ax991_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, -0.2), lambda r: bounded(r, -39.0, 117.1))


def tx156_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, -0.29), lambda r: bounded(r, -55.5, 103.1))


def wx689_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, -0.25), lambda r: bounded(r, -22.6, 114.1))


def bx326_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9984), lambda r: shifted(r, 0.53), lambda r: bounded(r, -45.4, 111.5))


def ax93_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, 0.39), lambda r: bounded(r, -44.1, 100.1))


def ax44_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, 0.56), lambda r: bounded(r, -51.6, 98.6))


def bx140_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, 0.59), lambda r: bounded(r, -21.1, 104.4))


def bx71_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, -0.26), lambda r: bounded(r, -32.4, 84.8))


def bx174_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, 0.03), lambda r: bounded(r, -39.9, 105.3))


def tx714_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, 0.57), lambda r: bounded(r, -47.9, 108.2))


def tx265_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, 0.25), lambda r: bounded(r, -57.6, 116.3))


def hx509_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, -0.57), lambda r: bounded(r, -20.3, 118.4))


def tx685_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, 0.37), lambda r: bounded(r, -45.6, 104.5))


def ax464_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.04), lambda r: bounded(r, -28.0, 91.8))


def wx604_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.48), lambda r: bounded(r, -27.7, 86.6))


def bx825_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, 0.02), lambda r: bounded(r, -50.9, 100.9))


def ax386_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, 0.25), lambda r: bounded(r, -24.1, 106.8))


def tx520_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, -0.6), lambda r: bounded(r, -57.2, 96.4))


def hx901_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, -0.29), lambda r: bounded(r, -38.6, 106.3))


def bx407_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, 0.57), lambda r: bounded(r, -38.0, 116.4))


def hx286_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, -0.14), lambda r: bounded(r, -21.8, 115.3))


def tx312_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, 0.06), lambda r: bounded(r, -35.1, 118.7))


def bx631_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, 0.29), lambda r: bounded(r, -30.7, 114.3))


def tx76_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, 0.4), lambda r: bounded(r, -50.6, 117.2))


def tx317_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, -0.39), lambda r: bounded(r, -32.4, 111.4))


def px531_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, -0.33), lambda r: bounded(r, -52.1, 92.9))


def ax958_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, -0.57), lambda r: bounded(r, -39.6, 88.7))


def bx379_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, -0.29), lambda r: bounded(r, -40.5, 111.4))


def ax618_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, -0.47), lambda r: bounded(r, -31.8, 88.9))


def px241_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, 0.12), lambda r: bounded(r, -43.0, 90.1))


def px687_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, -0.42), lambda r: bounded(r, -36.9, 92.5))


MODELS: dict[str, Adapter] = {
    "fathom/tx694-r3": tx694_r3,
    "fathom/px175-r3": px175_r3,
    "fathom/bx947-r2": bx947_r2,
    "fathom/ax497-r2": ax497_r2,
    "fathom/px144-r3": px144_r3,
    "fathom/px300-r3": px300_r3,
    "fathom/bx972-r2": bx972_r2,
    "fathom/hx731-r1": hx731_r1,
    "fathom/px77-r2": px77_r2,
    "fathom/ax598-r1": ax598_r1,
    "fathom/px628-r4": px628_r4,
    "fathom/wx806-r3": wx806_r3,
    "fathom/bx649-r3": bx649_r3,
    "fathom/tx315-r3": tx315_r3,
    "fathom/wx189-r4": wx189_r4,
    "fathom/wx381-r1": wx381_r1,
    "fathom/tx791-r4": tx791_r4,
    "fathom/hx885-r4": hx885_r4,
    "fathom/wx341-r3": wx341_r3,
    "fathom/hx977-r1": hx977_r1,
    "fathom/hx855-r4": hx855_r4,
    "fathom/px874-r3": px874_r3,
    "fathom/ax584-r4": ax584_r4,
    "fathom/wx887-r4": wx887_r4,
    "fathom/px755-r1": px755_r1,
    "fathom/ax863-r4": ax863_r4,
    "fathom/ax244-r4": ax244_r4,
    "fathom/ax92-r2": ax92_r2,
    "fathom/tx979-r1": tx979_r1,
    "fathom/hx567-r4": hx567_r4,
    "fathom/bx837-r3": bx837_r3,
    "fathom/hx817-r4": hx817_r4,
    "fathom/wx637-r3": wx637_r3,
    "fathom/hx702-r1": hx702_r1,
    "fathom/bx465-r1": bx465_r1,
    "fathom/hx101-r1": hx101_r1,
    "fathom/tx155-r4": tx155_r4,
    "fathom/ax215-r2": ax215_r2,
    "fathom/hx288-r1": hx288_r1,
    "fathom/wx777-r1": wx777_r1,
    "fathom/hx230-r1": hx230_r1,
    "fathom/ax863-r2": ax863_r2,
    "fathom/px953-r3": px953_r3,
    "fathom/wx978-r3": wx978_r3,
    "fathom/ax416-r4": ax416_r4,
    "fathom/px735-r1": px735_r1,
    "fathom/hx437-r2": hx437_r2,
    "fathom/wx715-r2": wx715_r2,
    "fathom/ax562-r3": ax562_r3,
    "fathom/ax385-r3": ax385_r3,
    "fathom/ax892-r2": ax892_r2,
    "fathom/wx114-r1": wx114_r1,
    "fathom/ax891-r3": ax891_r3,
    "fathom/ax52-r4": ax52_r4,
    "fathom/tx288-r2": tx288_r2,
    "fathom/bx147-r4": bx147_r4,
    "fathom/px856-r1": px856_r1,
    "fathom/tx881-r2": tx881_r2,
    "fathom/tx645-r4": tx645_r4,
    "fathom/bx701-r2": bx701_r2,
    "fathom/hx864-r1": hx864_r1,
    "fathom/ax999-r2": ax999_r2,
    "fathom/tx787-r1": tx787_r1,
    "fathom/hx947-r4": hx947_r4,
    "fathom/bx913-r3": bx913_r3,
    "fathom/hx161-r1": hx161_r1,
    "fathom/bx539-r1": bx539_r1,
    "fathom/ax476-r4": ax476_r4,
    "fathom/px691-r4": px691_r4,
    "fathom/wx80-r3": wx80_r3,
    "fathom/px438-r1": px438_r1,
    "fathom/px425-r4": px425_r4,
    "fathom/bx136-r4": bx136_r4,
    "fathom/tx116-r3": tx116_r3,
    "fathom/px919-r1": px919_r1,
    "fathom/ax258-r3": ax258_r3,
    "fathom/wx563-r1": wx563_r1,
    "fathom/tx994-r3": tx994_r3,
    "fathom/hx541-r3": hx541_r3,
    "fathom/ax314-r3": ax314_r3,
    "fathom/px595-r4": px595_r4,
    "fathom/wx972-r2": wx972_r2,
    "fathom/bx804-r4": bx804_r4,
    "fathom/ax125-r1": ax125_r1,
    "fathom/hx221-r2": hx221_r2,
    "fathom/wx754-r1": wx754_r1,
    "fathom/hx171-r4": hx171_r4,
    "fathom/wx576-r2": wx576_r2,
    "fathom/tx916-r1": tx916_r1,
    "fathom/hx491-r2": hx491_r2,
    "fathom/tx871-r2": tx871_r2,
    "fathom/bx906-r1": bx906_r1,
    "fathom/bx761-r3": bx761_r3,
    "fathom/hx538-r1": hx538_r1,
    "fathom/wx890-r4": wx890_r4,
    "fathom/hx478-r4": hx478_r4,
    "fathom/ax199-r2": ax199_r2,
    "fathom/ax432-r4": ax432_r4,
    "fathom/tx102-r4": tx102_r4,
    "fathom/px201-r3": px201_r3,
    "fathom/ax880-r1": ax880_r1,
    "fathom/px456-r4": px456_r4,
    "fathom/hx619-r4": hx619_r4,
    "fathom/wx189-r3": wx189_r3,
    "fathom/px596-r1": px596_r1,
    "fathom/bx829-r3": bx829_r3,
    "fathom/bx151-r2": bx151_r2,
    "fathom/bx365-r4": bx365_r4,
    "fathom/tx57-r3": tx57_r3,
    "fathom/bx565-r1": bx565_r1,
    "fathom/ax531-r4": ax531_r4,
    "fathom/ax877-r4": ax877_r4,
    "fathom/hx139-r2": hx139_r2,
    "fathom/bx647-r3": bx647_r3,
    "fathom/px359-r2": px359_r2,
    "fathom/ax469-r2": ax469_r2,
    "fathom/tx928-r3": tx928_r3,
    "fathom/px212-r4": px212_r4,
    "fathom/ax493-r1": ax493_r1,
    "fathom/hx320-r1": hx320_r1,
    "fathom/wx10-r3": wx10_r3,
    "fathom/tx395-r2": tx395_r2,
    "fathom/px352-r2": px352_r2,
    "fathom/bx985-r2": bx985_r2,
    "fathom/wx774-r3": wx774_r3,
    "fathom/hx152-r2": hx152_r2,
    "fathom/bx178-r1": bx178_r1,
    "fathom/bx548-r2": bx548_r2,
    "fathom/tx741-r3": tx741_r3,
    "fathom/bx144-r4": bx144_r4,
    "fathom/tx227-r2": tx227_r2,
    "fathom/bx590-r1": bx590_r1,
    "fathom/hx421-r2": hx421_r2,
    "fathom/hx73-r4": hx73_r4,
    "fathom/bx539-r2": bx539_r2,
    "fathom/hx394-r4": hx394_r4,
    "fathom/ax869-r3": ax869_r3,
    "fathom/px824-r3": px824_r3,
    "fathom/px818-r1": px818_r1,
    "fathom/ax224-r3": ax224_r3,
    "fathom/hx160-r3": hx160_r3,
    "fathom/hx680-r4": hx680_r4,
    "fathom/hx984-r3": hx984_r3,
    "fathom/tx478-r3": tx478_r3,
    "fathom/hx697-r1": hx697_r1,
    "fathom/wx690-r2": wx690_r2,
    "fathom/px938-r1": px938_r1,
    "fathom/wx294-r2": wx294_r2,
    "fathom/bx878-r2": bx878_r2,
    "fathom/tx950-r3": tx950_r3,
    "fathom/bx3-r3": bx3_r3,
    "fathom/hx318-r1": hx318_r1,
    "fathom/wx127-r4": wx127_r4,
    "fathom/bx211-r1": bx211_r1,
    "fathom/px824-r1": px824_r1,
    "fathom/px941-r3": px941_r3,
    "fathom/px49-r4": px49_r4,
    "fathom/hx131-r1": hx131_r1,
    "fathom/px246-r1": px246_r1,
    "fathom/tx988-r4": tx988_r4,
    "fathom/wx168-r4": wx168_r4,
    "fathom/bx721-r1": bx721_r1,
    "fathom/hx804-r4": hx804_r4,
    "fathom/tx552-r2": tx552_r2,
    "fathom/bx688-r3": bx688_r3,
    "fathom/ax321-r3": ax321_r3,
    "fathom/px882-r4": px882_r4,
    "fathom/hx72-r4": hx72_r4,
    "fathom/tx61-r4": tx61_r4,
    "fathom/tx240-r4": tx240_r4,
    "fathom/hx270-r2": hx270_r2,
    "fathom/px535-r2": px535_r2,
    "fathom/bx986-r3": bx986_r3,
    "fathom/tx436-r1": tx436_r1,
    "fathom/ax444-r4": ax444_r4,
    "fathom/wx838-r2": wx838_r2,
    "fathom/ax531-r1": ax531_r1,
    "fathom/tx195-r2": tx195_r2,
    "fathom/tx953-r3": tx953_r3,
    "fathom/ax928-r4": ax928_r4,
    "fathom/wx129-r2": wx129_r2,
    "fathom/bx827-r2": bx827_r2,
    "fathom/px448-r4": px448_r4,
    "fathom/bx703-r1": bx703_r1,
    "fathom/ax744-r3": ax744_r3,
    "fathom/ax617-r3": ax617_r3,
    "fathom/wx129-r4": wx129_r4,
    "fathom/hx912-r2": hx912_r2,
    "fathom/tx921-r4": tx921_r4,
    "fathom/px164-r3": px164_r3,
    "fathom/tx279-r1": tx279_r1,
    "fathom/tx374-r1": tx374_r1,
    "fathom/px761-r4": px761_r4,
    "fathom/tx208-r3": tx208_r3,
    "fathom/px222-r4": px222_r4,
    "fathom/wx943-r3": wx943_r3,
    "fathom/tx164-r1": tx164_r1,
    "fathom/tx668-r3": tx668_r3,
    "fathom/px414-r3": px414_r3,
    "fathom/tx706-r4": tx706_r4,
    "fathom/ax350-r4": ax350_r4,
    "fathom/px569-r3": px569_r3,
    "fathom/hx833-r2": hx833_r2,
    "fathom/ax361-r3": ax361_r3,
    "fathom/hx728-r2": hx728_r2,
    "fathom/wx104-r3": wx104_r3,
    "fathom/bx273-r1": bx273_r1,
    "fathom/ax616-r2": ax616_r2,
    "fathom/tx219-r2": tx219_r2,
    "fathom/wx438-r1": wx438_r1,
    "fathom/tx548-r1": tx548_r1,
    "fathom/hx32-r2": hx32_r2,
    "fathom/tx905-r2": tx905_r2,
    "fathom/ax174-r1": ax174_r1,
    "fathom/wx959-r3": wx959_r3,
    "fathom/wx33-r3": wx33_r3,
    "fathom/tx448-r2": tx448_r2,
    "fathom/bx987-r1": bx987_r1,
    "fathom/ax919-r2": ax919_r2,
    "fathom/bx181-r4": bx181_r4,
    "fathom/ax852-r2": ax852_r2,
    "fathom/tx37-r1": tx37_r1,
    "fathom/wx409-r3": wx409_r3,
    "fathom/ax866-r1": ax866_r1,
    "fathom/bx812-r3": bx812_r3,
    "fathom/ax182-r4": ax182_r4,
    "fathom/wx109-r2": wx109_r2,
    "fathom/hx201-r4": hx201_r4,
    "fathom/hx55-r2": hx55_r2,
    "fathom/wx557-r3": wx557_r3,
    "fathom/ax268-r4": ax268_r4,
    "fathom/bx752-r2": bx752_r2,
    "fathom/hx179-r2": hx179_r2,
    "fathom/hx672-r1": hx672_r1,
    "fathom/bx549-r4": bx549_r4,
    "fathom/wx233-r3": wx233_r3,
    "fathom/hx611-r3": hx611_r3,
    "fathom/tx142-r1": tx142_r1,
    "fathom/wx614-r2": wx614_r2,
    "fathom/bx848-r3": bx848_r3,
    "fathom/px478-r3": px478_r3,
    "fathom/px789-r3": px789_r3,
    "fathom/tx401-r2": tx401_r2,
    "fathom/ax543-r3": ax543_r3,
    "fathom/wx697-r1": wx697_r1,
    "fathom/px423-r4": px423_r4,
    "fathom/ax715-r1": ax715_r1,
    "fathom/tx160-r3": tx160_r3,
    "fathom/tx783-r1": tx783_r1,
    "fathom/ax985-r3": ax985_r3,
    "fathom/tx534-r1": tx534_r1,
    "fathom/px968-r2": px968_r2,
    "fathom/ax405-r2": ax405_r2,
    "fathom/bx214-r1": bx214_r1,
    "fathom/bx286-r4": bx286_r4,
    "fathom/ax346-r1": ax346_r1,
    "fathom/wx387-r3": wx387_r3,
    "fathom/bx314-r1": bx314_r1,
    "fathom/bx22-r3": bx22_r3,
    "fathom/bx869-r2": bx869_r2,
    "fathom/px688-r2": px688_r2,
    "fathom/tx605-r1": tx605_r1,
    "fathom/ax370-r1": ax370_r1,
    "fathom/wx389-r2": wx389_r2,
    "fathom/bx64-r1": bx64_r1,
    "fathom/wx206-r3": wx206_r3,
    "fathom/hx968-r2": hx968_r2,
    "fathom/bx621-r4": bx621_r4,
    "fathom/ax492-r1": ax492_r1,
    "fathom/bx238-r4": bx238_r4,
    "fathom/px973-r3": px973_r3,
    "fathom/tx28-r3": tx28_r3,
    "fathom/wx417-r2": wx417_r2,
    "fathom/wx102-r4": wx102_r4,
    "fathom/wx564-r2": wx564_r2,
    "fathom/hx631-r1": hx631_r1,
    "fathom/bx748-r3": bx748_r3,
    "fathom/hx622-r2": hx622_r2,
    "fathom/tx835-r2": tx835_r2,
    "fathom/tx380-r1": tx380_r1,
    "fathom/px362-r1": px362_r1,
    "fathom/ax543-r1": ax543_r1,
    "fathom/wx831-r2": wx831_r2,
    "fathom/px106-r1": px106_r1,
    "fathom/wx475-r1": wx475_r1,
    "fathom/ax552-r4": ax552_r4,
    "fathom/bx407-r1": bx407_r1,
    "fathom/wx114-r4": wx114_r4,
    "fathom/hx550-r3": hx550_r3,
    "fathom/tx762-r1": tx762_r1,
    "fathom/wx758-r3": wx758_r3,
    "fathom/tx920-r2": tx920_r2,
    "fathom/hx957-r3": hx957_r3,
    "fathom/wx38-r3": wx38_r3,
    "fathom/ax156-r1": ax156_r1,
    "fathom/ax746-r4": ax746_r4,
    "fathom/wx652-r3": wx652_r3,
    "fathom/hx319-r4": hx319_r4,
    "fathom/tx956-r2": tx956_r2,
    "fathom/ax656-r4": ax656_r4,
    "fathom/hx53-r2": hx53_r2,
    "fathom/tx853-r4": tx853_r4,
    "fathom/bx951-r1": bx951_r1,
    "fathom/px709-r4": px709_r4,
    "fathom/tx797-r3": tx797_r3,
    "fathom/wx735-r1": wx735_r1,
    "fathom/tx864-r2": tx864_r2,
    "fathom/ax132-r1": ax132_r1,
    "fathom/bx411-r1": bx411_r1,
    "fathom/px772-r1": px772_r1,
    "fathom/bx851-r1": bx851_r1,
    "fathom/hx192-r1": hx192_r1,
    "fathom/hx396-r1": hx396_r1,
    "fathom/hx971-r2": hx971_r2,
    "fathom/tx246-r1": tx246_r1,
    "fathom/hx272-r1": hx272_r1,
    "fathom/wx188-r1": wx188_r1,
    "fathom/px126-r2": px126_r2,
    "fathom/wx419-r1": wx419_r1,
    "fathom/px555-r4": px555_r4,
    "fathom/px530-r4": px530_r4,
    "fathom/px350-r1": px350_r1,
    "fathom/ax187-r2": ax187_r2,
    "fathom/px98-r2": px98_r2,
    "fathom/tx8-r4": tx8_r4,
    "fathom/wx574-r1": wx574_r1,
    "fathom/hx403-r3": hx403_r3,
    "fathom/tx99-r1": tx99_r1,
    "fathom/tx380-r2": tx380_r2,
    "fathom/wx442-r4": wx442_r4,
    "fathom/px177-r2": px177_r2,
    "fathom/ax230-r1": ax230_r1,
    "fathom/wx599-r2": wx599_r2,
    "fathom/px997-r2": px997_r2,
    "fathom/ax490-r1": ax490_r1,
    "fathom/px747-r2": px747_r2,
    "fathom/px282-r2": px282_r2,
    "fathom/hx265-r3": hx265_r3,
    "fathom/px889-r3": px889_r3,
    "fathom/hx983-r2": hx983_r2,
    "fathom/bx341-r1": bx341_r1,
    "fathom/px741-r1": px741_r1,
    "fathom/hx157-r3": hx157_r3,
    "fathom/px155-r2": px155_r2,
    "fathom/wx744-r3": wx744_r3,
    "fathom/hx387-r3": hx387_r3,
    "fathom/px869-r4": px869_r4,
    "fathom/tx507-r2": tx507_r2,
    "fathom/tx14-r4": tx14_r4,
    "fathom/wx236-r1": wx236_r1,
    "fathom/wx630-r3": wx630_r3,
    "fathom/tx554-r2": tx554_r2,
    "fathom/bx812-r2": bx812_r2,
    "fathom/px408-r3": px408_r3,
    "fathom/px782-r1": px782_r1,
    "fathom/ax505-r3": ax505_r3,
    "fathom/tx319-r3": tx319_r3,
    "fathom/ax645-r2": ax645_r2,
    "fathom/tx206-r2": tx206_r2,
    "fathom/px899-r3": px899_r3,
    "fathom/ax895-r2": ax895_r2,
    "fathom/tx464-r2": tx464_r2,
    "fathom/hx598-r1": hx598_r1,
    "fathom/wx42-r3": wx42_r3,
    "fathom/bx492-r1": bx492_r1,
    "fathom/bx517-r3": bx517_r3,
    "fathom/bx635-r2": bx635_r2,
    "fathom/hx319-r1": hx319_r1,
    "fathom/tx9-r1": tx9_r1,
    "fathom/tx56-r2": tx56_r2,
    "fathom/tx49-r2": tx49_r2,
    "fathom/hx849-r2": hx849_r2,
    "fathom/px633-r2": px633_r2,
    "fathom/px979-r1": px979_r1,
    "fathom/hx601-r3": hx601_r3,
    "fathom/hx548-r2": hx548_r2,
    "fathom/hx367-r4": hx367_r4,
    "fathom/wx614-r1": wx614_r1,
    "fathom/tx727-r3": tx727_r3,
    "fathom/px804-r3": px804_r3,
    "fathom/px856-r3": px856_r3,
    "fathom/ax425-r4": ax425_r4,
    "fathom/wx701-r3": wx701_r3,
    "fathom/px501-r1": px501_r1,
    "fathom/wx90-r3": wx90_r3,
    "fathom/hx555-r4": hx555_r4,
    "fathom/hx145-r3": hx145_r3,
    "fathom/hx959-r1": hx959_r1,
    "fathom/bx984-r3": bx984_r3,
    "fathom/bx347-r1": bx347_r1,
    "fathom/px54-r4": px54_r4,
    "fathom/tx923-r2": tx923_r2,
    "fathom/px546-r3": px546_r3,
    "fathom/wx922-r2": wx922_r2,
    "fathom/wx461-r1": wx461_r1,
    "fathom/px670-r1": px670_r1,
    "fathom/hx51-r4": hx51_r4,
    "fathom/wx138-r4": wx138_r4,
    "fathom/hx559-r2": hx559_r2,
    "fathom/px18-r2": px18_r2,
    "fathom/ax155-r4": ax155_r4,
    "fathom/bx781-r3": bx781_r3,
    "fathom/ax226-r4": ax226_r4,
    "fathom/bx655-r4": bx655_r4,
    "fathom/tx799-r3": tx799_r3,
    "fathom/hx225-r2": hx225_r2,
    "fathom/bx356-r2": bx356_r2,
    "fathom/hx510-r1": hx510_r1,
    "fathom/tx669-r4": tx669_r4,
    "fathom/px61-r4": px61_r4,
    "fathom/hx298-r2": hx298_r2,
    "fathom/bx30-r3": bx30_r3,
    "fathom/ax563-r4": ax563_r4,
    "fathom/wx163-r1": wx163_r1,
    "fathom/wx440-r4": wx440_r4,
    "fathom/px188-r2": px188_r2,
    "fathom/bx981-r2": bx981_r2,
    "fathom/bx444-r4": bx444_r4,
    "fathom/px454-r4": px454_r4,
    "fathom/wx938-r4": wx938_r4,
    "fathom/wx205-r4": wx205_r4,
    "fathom/wx494-r4": wx494_r4,
    "fathom/px439-r4": px439_r4,
    "fathom/bx675-r2": bx675_r2,
    "fathom/hx382-r1": hx382_r1,
    "fathom/wx258-r2": wx258_r2,
    "fathom/bx482-r1": bx482_r1,
    "fathom/ax843-r2": ax843_r2,
    "fathom/wx548-r4": wx548_r4,
    "fathom/wx650-r3": wx650_r3,
    "fathom/ax696-r4": ax696_r4,
    "fathom/wx820-r2": wx820_r2,
    "fathom/wx987-r1": wx987_r1,
    "fathom/hx728-r3": hx728_r3,
    "fathom/bx313-r3": bx313_r3,
    "fathom/hx702-r3": hx702_r3,
    "fathom/hx970-r2": hx970_r2,
    "fathom/px974-r1": px974_r1,
    "fathom/hx285-r2": hx285_r2,
    "fathom/wx54-r1": wx54_r1,
    "fathom/tx62-r1": tx62_r1,
    "fathom/tx969-r4": tx969_r4,
    "fathom/wx468-r4": wx468_r4,
    "fathom/px467-r2": px467_r2,
    "fathom/px137-r2": px137_r2,
    "fathom/bx775-r2": bx775_r2,
    "fathom/hx589-r3": hx589_r3,
    "fathom/wx305-r1": wx305_r1,
    "fathom/wx985-r4": wx985_r4,
    "fathom/ax365-r2": ax365_r2,
    "fathom/bx891-r3": bx891_r3,
    "fathom/wx564-r4": wx564_r4,
    "fathom/px137-r3": px137_r3,
    "fathom/hx798-r2": hx798_r2,
    "fathom/ax737-r1": ax737_r1,
    "fathom/bx600-r4": bx600_r4,
    "fathom/ax699-r1": ax699_r1,
    "fathom/hx834-r3": hx834_r3,
    "fathom/px723-r4": px723_r4,
    "fathom/bx255-r3": bx255_r3,
    "fathom/ax283-r1": ax283_r1,
    "fathom/tx481-r1": tx481_r1,
    "fathom/wx219-r4": wx219_r4,
    "fathom/tx264-r1": tx264_r1,
    "fathom/hx659-r4": hx659_r4,
    "fathom/wx112-r4": wx112_r4,
    "fathom/wx338-r4": wx338_r4,
    "fathom/ax55-r3": ax55_r3,
    "fathom/tx186-r3": tx186_r3,
    "fathom/bx702-r2": bx702_r2,
    "fathom/wx67-r3": wx67_r3,
    "fathom/hx812-r4": hx812_r4,
    "fathom/wx585-r3": wx585_r3,
    "fathom/wx415-r1": wx415_r1,
    "fathom/ax879-r3": ax879_r3,
    "fathom/px528-r3": px528_r3,
    "fathom/ax461-r4": ax461_r4,
    "fathom/hx568-r3": hx568_r3,
    "fathom/hx682-r3": hx682_r3,
    "fathom/ax232-r1": ax232_r1,
    "fathom/bx396-r1": bx396_r1,
    "fathom/wx15-r4": wx15_r4,
    "fathom/tx599-r2": tx599_r2,
    "fathom/hx247-r1": hx247_r1,
    "fathom/tx763-r3": tx763_r3,
    "fathom/bx875-r3": bx875_r3,
    "fathom/px432-r4": px432_r4,
    "fathom/px894-r3": px894_r3,
    "fathom/hx662-r2": hx662_r2,
    "fathom/tx719-r4": tx719_r4,
    "fathom/px775-r2": px775_r2,
    "fathom/wx412-r1": wx412_r1,
    "fathom/tx757-r2": tx757_r2,
    "fathom/px843-r2": px843_r2,
    "fathom/px490-r1": px490_r1,
    "fathom/hx848-r1": hx848_r1,
    "fathom/tx44-r4": tx44_r4,
    "fathom/ax544-r4": ax544_r4,
    "fathom/tx402-r3": tx402_r3,
    "fathom/wx935-r3": wx935_r3,
    "fathom/hx910-r3": hx910_r3,
    "fathom/px394-r4": px394_r4,
    "fathom/px601-r4": px601_r4,
    "fathom/hx912-r3": hx912_r3,
    "fathom/tx809-r3": tx809_r3,
    "fathom/ax713-r4": ax713_r4,
    "fathom/tx913-r2": tx913_r2,
    "fathom/bx591-r4": bx591_r4,
    "fathom/bx248-r3": bx248_r3,
    "fathom/px756-r3": px756_r3,
    "fathom/px578-r1": px578_r1,
    "fathom/hx588-r3": hx588_r3,
    "fathom/px311-r2": px311_r2,
    "fathom/px739-r1": px739_r1,
    "fathom/hx716-r4": hx716_r4,
    "fathom/hx995-r2": hx995_r2,
    "fathom/bx617-r4": bx617_r4,
    "fathom/ax539-r1": ax539_r1,
    "fathom/ax445-r1": ax445_r1,
    "fathom/ax817-r2": ax817_r2,
    "fathom/bx747-r4": bx747_r4,
    "fathom/bx664-r1": bx664_r1,
    "fathom/px615-r2": px615_r2,
    "fathom/hx79-r2": hx79_r2,
    "fathom/tx447-r3": tx447_r3,
    "fathom/px529-r3": px529_r3,
    "fathom/px901-r3": px901_r3,
    "fathom/hx180-r4": hx180_r4,
    "fathom/ax687-r4": ax687_r4,
    "fathom/hx795-r4": hx795_r4,
    "fathom/wx580-r1": wx580_r1,
    "fathom/bx75-r3": bx75_r3,
    "fathom/px913-r2": px913_r2,
    "fathom/px434-r3": px434_r3,
    "fathom/tx236-r4": tx236_r4,
    "fathom/bx745-r3": bx745_r3,
    "fathom/px687-r1": px687_r1,
    "fathom/ax700-r1": ax700_r1,
    "fathom/tx687-r2": tx687_r2,
    "fathom/bx598-r3": bx598_r3,
    "fathom/wx10-r1": wx10_r1,
    "fathom/tx608-r1": tx608_r1,
    "fathom/wx575-r4": wx575_r4,
    "fathom/ax793-r4": ax793_r4,
    "fathom/hx918-r1": hx918_r1,
    "fathom/tx654-r2": tx654_r2,
    "fathom/tx507-r1": tx507_r1,
    "fathom/tx416-r2": tx416_r2,
    "fathom/px638-r1": px638_r1,
    "fathom/bx683-r4": bx683_r4,
    "fathom/tx786-r1": tx786_r1,
    "fathom/wx712-r3": wx712_r3,
    "fathom/px813-r1": px813_r1,
    "fathom/tx659-r4": tx659_r4,
    "fathom/ax81-r2": ax81_r2,
    "fathom/ax258-r1": ax258_r1,
    "fathom/bx186-r3": bx186_r3,
    "fathom/wx461-r2": wx461_r2,
    "fathom/hx120-r1": hx120_r1,
    "fathom/ax712-r4": ax712_r4,
    "fathom/bx454-r3": bx454_r3,
    "fathom/ax213-r2": ax213_r2,
    "fathom/px702-r2": px702_r2,
    "fathom/px335-r2": px335_r2,
    "fathom/hx951-r3": hx951_r3,
    "fathom/tx389-r3": tx389_r3,
    "fathom/px417-r2": px417_r2,
    "fathom/bx64-r3": bx64_r3,
    "fathom/wx910-r1": wx910_r1,
    "fathom/wx286-r2": wx286_r2,
    "fathom/px762-r1": px762_r1,
    "fathom/tx654-r1": tx654_r1,
    "fathom/tx36-r4": tx36_r4,
    "fathom/hx11-r3": hx11_r3,
    "fathom/bx968-r4": bx968_r4,
    "fathom/wx556-r1": wx556_r1,
    "fathom/px177-r4": px177_r4,
    "fathom/px173-r3": px173_r3,
    "fathom/ax692-r1": ax692_r1,
    "fathom/tx371-r1": tx371_r1,
    "fathom/wx8-r3": wx8_r3,
    "fathom/wx20-r1": wx20_r1,
    "fathom/hx689-r1": hx689_r1,
    "fathom/bx827-r3": bx827_r3,
    "fathom/hx355-r4": hx355_r4,
    "fathom/hx717-r2": hx717_r2,
    "fathom/bx798-r2": bx798_r2,
    "fathom/wx25-r4": wx25_r4,
    "fathom/wx3-r4": wx3_r4,
    "fathom/ax991-r4": ax991_r4,
    "fathom/hx249-r2": hx249_r2,
    "fathom/tx28-r2": tx28_r2,
    "fathom/tx354-r2": tx354_r2,
    "fathom/wx463-r3": wx463_r3,
    "fathom/bx306-r4": bx306_r4,
    "fathom/tx326-r3": tx326_r3,
    "fathom/hx191-r4": hx191_r4,
    "fathom/bx608-r3": bx608_r3,
    "fathom/px409-r1": px409_r1,
    "fathom/hx925-r3": hx925_r3,
    "fathom/ax891-r1": ax891_r1,
    "fathom/ax635-r1": ax635_r1,
    "fathom/px25-r2": px25_r2,
    "fathom/hx262-r3": hx262_r3,
    "fathom/wx267-r1": wx267_r1,
    "fathom/px254-r3": px254_r3,
    "fathom/ax440-r1": ax440_r1,
    "fathom/ax303-r2": ax303_r2,
    "fathom/tx824-r2": tx824_r2,
    "fathom/ax991-r1": ax991_r1,
    "fathom/tx156-r4": tx156_r4,
    "fathom/wx689-r2": wx689_r2,
    "fathom/bx326-r4": bx326_r4,
    "fathom/ax93-r2": ax93_r2,
    "fathom/ax44-r4": ax44_r4,
    "fathom/bx140-r4": bx140_r4,
    "fathom/bx71-r4": bx71_r4,
    "fathom/bx174-r2": bx174_r2,
    "fathom/tx714-r4": tx714_r4,
    "fathom/tx265-r2": tx265_r2,
    "fathom/hx509-r4": hx509_r4,
    "fathom/tx685-r2": tx685_r2,
    "fathom/ax464-r3": ax464_r3,
    "fathom/wx604-r4": wx604_r4,
    "fathom/bx825-r3": bx825_r3,
    "fathom/ax386-r4": ax386_r4,
    "fathom/tx520-r3": tx520_r3,
    "fathom/hx901-r4": hx901_r4,
    "fathom/bx407-r4": bx407_r4,
    "fathom/hx286-r1": hx286_r1,
    "fathom/tx312-r4": tx312_r4,
    "fathom/bx631-r1": bx631_r1,
    "fathom/tx76-r4": tx76_r4,
    "fathom/tx317-r2": tx317_r2,
    "fathom/px531-r1": px531_r1,
    "fathom/ax958-r4": ax958_r4,
    "fathom/bx379-r2": bx379_r2,
    "fathom/ax618-r2": ax618_r2,
    "fathom/px241-r4": px241_r4,
    "fathom/px687-r4": px687_r4,
}
