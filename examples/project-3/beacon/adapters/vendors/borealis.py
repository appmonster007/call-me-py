"""Calibration adapters for Borealis sensors.

Each adapter applies the vendor's gain and offset, then clamps the value to the range the
sensor is specified for. Models are looked up by ``"borealis/<model>"``.
"""
from __future__ import annotations

from ...core import pipe
from ...models import Reading
from ..helpers import Adapter, bounded, scaled, shifted


def wx752_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, 0.19), lambda r: bounded(r, -38.4, 92.1))


def hx300_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, -0.4), lambda r: bounded(r, -37.3, 82.1))


def wx122_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, -0.4), lambda r: bounded(r, -51.3, 93.7))


def ax678_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, -0.48), lambda r: bounded(r, -51.4, 96.6))


def px489_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, 0.03), lambda r: bounded(r, -51.9, 94.1))


def ax281_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, 0.53), lambda r: bounded(r, -40.7, 88.7))


def wx240_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, -0.17), lambda r: bounded(r, -32.4, 119.4))


def wx415_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, 0.56), lambda r: bounded(r, -54.3, 109.2))


def tx236_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, 0.4), lambda r: bounded(r, -40.5, 115.5))


def bx619_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, -0.1), lambda r: bounded(r, -59.4, 102.6))


def wx409_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.32), lambda r: bounded(r, -32.3, 99.0))


def px349_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, -0.19), lambda r: bounded(r, -33.4, 102.5))


def bx741_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.37), lambda r: bounded(r, -23.9, 106.8))


def hx807_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, -0.38), lambda r: bounded(r, -21.4, 81.5))


def wx528_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, -0.58), lambda r: bounded(r, -27.1, 98.5))


def wx619_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, 0.45), lambda r: bounded(r, -36.4, 90.3))


def px282_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, 0.23), lambda r: bounded(r, -53.1, 114.8))


def hx619_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, -0.19), lambda r: bounded(r, -48.8, 86.1))


def hx344_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, 0.56), lambda r: bounded(r, -43.7, 94.7))


def px463_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, 0.54), lambda r: bounded(r, -24.3, 99.4))


def wx483_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, 0.15), lambda r: bounded(r, -28.5, 110.8))


def ax276_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.34), lambda r: bounded(r, -26.8, 115.8))


def ax733_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, -0.56), lambda r: bounded(r, -24.3, 97.2))


def bx380_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, -0.18), lambda r: bounded(r, -56.5, 89.0))


def bx713_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, 0.04), lambda r: bounded(r, -25.2, 105.9))


def px299_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, -0.04), lambda r: bounded(r, -54.8, 115.1))


def px658_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, -0.59), lambda r: bounded(r, -46.1, 85.1))


def px298_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, -0.56), lambda r: bounded(r, -30.1, 107.8))


def wx836_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, 0.04), lambda r: bounded(r, -54.0, 118.0))


def ax989_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, -0.55), lambda r: bounded(r, -40.2, 119.9))


def wx294_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, 0.14), lambda r: bounded(r, -55.4, 115.9))


def px745_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, 0.51), lambda r: bounded(r, -25.3, 110.9))


def px147_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, 0.22), lambda r: bounded(r, -51.5, 99.3))


def hx653_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.26), lambda r: bounded(r, -20.6, 100.9))


def bx898_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, -0.21), lambda r: bounded(r, -31.8, 89.1))


def hx83_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, -0.04), lambda r: bounded(r, -23.8, 116.1))


def wx387_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, -0.24), lambda r: bounded(r, -52.9, 93.2))


def hx671_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.18), lambda r: bounded(r, -29.8, 117.5))


def hx972_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, 0.27), lambda r: bounded(r, -25.3, 108.9))


def tx694_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.55), lambda r: bounded(r, -34.0, 104.1))


def bx523_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, 0.35), lambda r: bounded(r, -36.3, 99.5))


def tx295_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0113), lambda r: shifted(r, 0.38), lambda r: bounded(r, -26.1, 101.2))


def bx221_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, 0.29), lambda r: bounded(r, -31.6, 107.9))


def wx80_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.25), lambda r: bounded(r, -30.7, 115.5))


def ax903_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, -0.02), lambda r: bounded(r, -41.9, 102.2))


def bx305_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, 0.11), lambda r: bounded(r, -44.9, 81.2))


def hx120_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, -0.26), lambda r: bounded(r, -49.8, 92.4))


def bx869_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, 0.35), lambda r: bounded(r, -44.1, 115.9))


def bx463_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, -0.54), lambda r: bounded(r, -39.9, 107.2))


def wx465_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, -0.28), lambda r: bounded(r, -25.8, 114.3))


def wx902_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, 0.27), lambda r: bounded(r, -35.3, 93.5))


def bx24_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, -0.04), lambda r: bounded(r, -26.5, 83.9))


def tx533_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, 0.31), lambda r: bounded(r, -36.4, 99.2))


def ax248_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, -0.49), lambda r: bounded(r, -39.1, 112.9))


def bx76_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, -0.39), lambda r: bounded(r, -22.9, 82.9))


def px55_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, 0.42), lambda r: bounded(r, -31.0, 103.7))


def wx996_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, -0.54), lambda r: bounded(r, -26.2, 115.2))


def px569_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, -0.15), lambda r: bounded(r, -52.6, 115.4))


def ax381_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, 0.52), lambda r: bounded(r, -26.4, 106.0))


def hx810_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, -0.04), lambda r: bounded(r, -49.4, 93.7))


def wx491_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.41), lambda r: bounded(r, -58.3, 92.9))


def hx865_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, -0.16), lambda r: bounded(r, -23.1, 119.6))


def tx371_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, -0.17), lambda r: bounded(r, -29.0, 80.2))


def wx606_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, 0.46), lambda r: bounded(r, -45.5, 110.4))


def px651_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, -0.12), lambda r: bounded(r, -36.5, 110.7))


def hx855_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, -0.16), lambda r: bounded(r, -26.6, 109.4))


def ax666_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, 0.55), lambda r: bounded(r, -31.0, 91.7))


def wx305_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, -0.16), lambda r: bounded(r, -32.2, 87.4))


def wx944_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, 0.49), lambda r: bounded(r, -35.9, 87.2))


def hx819_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.43), lambda r: bounded(r, -27.8, 90.5))


def ax280_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, -0.01), lambda r: bounded(r, -51.4, 110.4))


def hx816_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, 0.16), lambda r: bounded(r, -24.5, 93.6))


def wx381_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, -0.38), lambda r: bounded(r, -51.8, 81.1))


def px297_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, 0.49), lambda r: bounded(r, -28.7, 107.5))


def wx234_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, 0.26), lambda r: bounded(r, -30.8, 112.9))


def bx23_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, 0.43), lambda r: bounded(r, -30.3, 106.4))


def wx671_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, -0.53), lambda r: bounded(r, -54.2, 88.9))


def tx313_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, 0.46), lambda r: bounded(r, -56.1, 99.2))


def ax521_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, 0.12), lambda r: bounded(r, -20.8, 95.4))


def bx705_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, -0.26), lambda r: bounded(r, -32.2, 103.8))


def wx865_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, -0.48), lambda r: bounded(r, -51.2, 115.6))


def bx431_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, -0.5), lambda r: bounded(r, -44.6, 89.6))


def tx196_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, -0.29), lambda r: bounded(r, -23.7, 108.4))


def ax560_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, 0.32), lambda r: bounded(r, -52.0, 116.7))


def ax106_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, 0.05), lambda r: bounded(r, -50.3, 88.7))


def px508_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.05), lambda r: bounded(r, -51.0, 98.7))


def bx645_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0062), lambda r: shifted(r, 0.04), lambda r: bounded(r, -38.3, 101.9))


def px162_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, -0.52), lambda r: bounded(r, -49.5, 110.9))


def wx771_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, -0.29), lambda r: bounded(r, -58.6, 109.8))


def hx135_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, -0.56), lambda r: bounded(r, -59.1, 96.0))


def hx903_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, 0.27), lambda r: bounded(r, -59.8, 83.3))


def ax658_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, -0.05), lambda r: bounded(r, -22.7, 111.3))


def ax750_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9915), lambda r: shifted(r, 0.54), lambda r: bounded(r, -21.4, 117.1))


def ax766_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, -0.52), lambda r: bounded(r, -29.8, 97.2))


def tx98_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, -0.26), lambda r: bounded(r, -30.8, 96.6))


def px708_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, -0.22), lambda r: bounded(r, -47.7, 94.5))


def wx594_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, 0.24), lambda r: bounded(r, -34.2, 89.2))


def px894_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, -0.49), lambda r: bounded(r, -43.5, 85.6))


def tx429_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, -0.59), lambda r: bounded(r, -27.3, 89.5))


def tx645_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, -0.53), lambda r: bounded(r, -26.2, 92.2))


def ax95_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, 0.16), lambda r: bounded(r, -30.3, 80.1))


def wx427_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, 0.41), lambda r: bounded(r, -43.0, 108.0))


def bx523_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, -0.51), lambda r: bounded(r, -20.5, 107.4))


def wx536_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, -0.21), lambda r: bounded(r, -39.7, 85.1))


def ax552_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, -0.21), lambda r: bounded(r, -58.6, 92.3))


def px199_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.22), lambda r: bounded(r, -54.6, 89.8))


def ax271_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, -0.59), lambda r: bounded(r, -55.2, 104.4))


def bx272_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, -0.09), lambda r: bounded(r, -38.1, 88.2))


def px727_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, -0.07), lambda r: bounded(r, -56.9, 85.0))


def tx606_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, -0.34), lambda r: bounded(r, -42.1, 97.2))


def bx706_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, 0.34), lambda r: bounded(r, -41.7, 100.8))


def hx109_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, -0.47), lambda r: bounded(r, -31.5, 108.2))


def wx599_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0062), lambda r: shifted(r, 0.34), lambda r: bounded(r, -34.5, 100.0))


def px773_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0147), lambda r: shifted(r, 0.4), lambda r: bounded(r, -45.3, 99.2))


def ax606_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, -0.46), lambda r: bounded(r, -58.6, 94.5))


def bx176_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, 0.29), lambda r: bounded(r, -26.3, 103.2))


def ax124_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9994), lambda r: shifted(r, 0.09), lambda r: bounded(r, -43.2, 111.8))


def bx884_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, -0.14), lambda r: bounded(r, -24.1, 102.5))


def ax665_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, 0.35), lambda r: bounded(r, -37.0, 101.0))


def ax237_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, -0.2), lambda r: bounded(r, -23.1, 81.8))


def hx422_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.28), lambda r: bounded(r, -29.5, 93.0))


def hx132_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, -0.3), lambda r: bounded(r, -27.1, 118.6))


def tx493_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, 0.05), lambda r: bounded(r, -45.3, 101.5))


def hx798_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9938), lambda r: shifted(r, 0.12), lambda r: bounded(r, -38.2, 91.4))


def hx99_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, 0.2), lambda r: bounded(r, -20.0, 107.2))


def wx57_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.14), lambda r: bounded(r, -29.8, 115.5))


def bx31_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0084), lambda r: shifted(r, -0.49), lambda r: bounded(r, -23.4, 84.0))


def ax426_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, -0.48), lambda r: bounded(r, -49.7, 83.3))


def wx149_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, 0.54), lambda r: bounded(r, -51.4, 109.9))


def bx903_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, 0.08), lambda r: bounded(r, -44.5, 117.9))


def tx120_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.03), lambda r: bounded(r, -32.2, 117.2))


def px904_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, -0.03), lambda r: bounded(r, -23.2, 94.4))


def wx771_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, 0.1), lambda r: bounded(r, -34.8, 115.8))


def px691_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, -0.52), lambda r: bounded(r, -45.8, 93.6))


def bx510_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, 0.5), lambda r: bounded(r, -30.1, 119.1))


def bx38_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.56), lambda r: bounded(r, -50.4, 82.2))


def bx388_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, 0.12), lambda r: bounded(r, -48.3, 91.2))


def px977_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.36), lambda r: bounded(r, -55.6, 107.4))


def hx849_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, 0.59), lambda r: bounded(r, -38.9, 108.6))


def tx421_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, -0.42), lambda r: bounded(r, -46.8, 109.6))


def tx233_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.35), lambda r: bounded(r, -50.6, 88.0))


def tx561_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.55), lambda r: bounded(r, -21.3, 81.1))


def hx992_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, 0.25), lambda r: bounded(r, -56.0, 97.0))


def px605_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0032), lambda r: shifted(r, -0.15), lambda r: bounded(r, -53.9, 80.3))


def ax123_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, 0.41), lambda r: bounded(r, -46.6, 95.3))


def wx520_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, -0.45), lambda r: bounded(r, -51.4, 95.5))


def tx561_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9991), lambda r: shifted(r, -0.39), lambda r: bounded(r, -41.6, 101.8))


def hx136_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, -0.5), lambda r: bounded(r, -22.0, 84.7))


def px412_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, 0.33), lambda r: bounded(r, -55.8, 107.4))


def wx254_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, 0.06), lambda r: bounded(r, -40.0, 87.9))


def tx472_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, -0.18), lambda r: bounded(r, -47.1, 90.5))


def wx580_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, 0.34), lambda r: bounded(r, -25.0, 98.1))


def ax863_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.02), lambda r: bounded(r, -43.4, 88.7))


def tx158_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, 0.53), lambda r: bounded(r, -58.8, 83.3))


def px227_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, -0.29), lambda r: bounded(r, -56.1, 86.9))


def bx310_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, 0.19), lambda r: bounded(r, -58.2, 96.9))


def wx854_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, 0.09), lambda r: bounded(r, -50.7, 81.5))


def hx816_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.26), lambda r: bounded(r, -43.0, 103.5))


def bx984_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, -0.48), lambda r: bounded(r, -52.2, 115.4))


def tx915_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, 0.42), lambda r: bounded(r, -30.3, 112.0))


def bx760_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, -0.19), lambda r: bounded(r, -24.1, 88.9))


def px216_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, -0.42), lambda r: bounded(r, -33.7, 88.0))


def wx195_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, -0.04), lambda r: bounded(r, -20.1, 106.2))


def bx178_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, 0.37), lambda r: bounded(r, -29.0, 91.2))


def tx960_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.12), lambda r: bounded(r, -59.1, 107.6))


def bx440_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, -0.43), lambda r: bounded(r, -34.8, 103.6))


def tx771_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, -0.0), lambda r: bounded(r, -37.3, 98.1))


def wx85_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, -0.33), lambda r: bounded(r, -31.9, 83.6))


def hx393_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, -0.32), lambda r: bounded(r, -51.1, 103.1))


def px835_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9938), lambda r: shifted(r, -0.01), lambda r: bounded(r, -56.4, 105.5))


def wx347_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.42), lambda r: bounded(r, -40.5, 108.6))


def wx851_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, 0.56), lambda r: bounded(r, -55.7, 95.1))


def tx218_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, -0.16), lambda r: bounded(r, -45.2, 110.6))


def tx93_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9973), lambda r: shifted(r, 0.35), lambda r: bounded(r, -36.8, 92.5))


def px871_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, -0.43), lambda r: bounded(r, -41.4, 86.6))


def tx698_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, 0.22), lambda r: bounded(r, -29.3, 112.8))


def tx954_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, 0.49), lambda r: bounded(r, -42.7, 118.7))


def bx253_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, -0.49), lambda r: bounded(r, -36.1, 119.6))


def tx734_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, 0.14), lambda r: bounded(r, -56.2, 88.1))


def hx634_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, 0.49), lambda r: bounded(r, -39.3, 109.3))


def tx387_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, 0.15), lambda r: bounded(r, -51.6, 101.1))


def wx474_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, 0.58), lambda r: bounded(r, -46.1, 88.2))


def bx276_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, 0.52), lambda r: bounded(r, -28.3, 115.4))


def px74_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, -0.17), lambda r: bounded(r, -35.4, 114.7))


def px449_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.12), lambda r: bounded(r, -30.3, 80.9))


def ax47_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, -0.05), lambda r: bounded(r, -56.0, 115.6))


def px602_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, -0.12), lambda r: bounded(r, -56.7, 108.6))


def bx690_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0036), lambda r: shifted(r, -0.44), lambda r: bounded(r, -29.1, 95.1))


def ax257_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0024), lambda r: shifted(r, -0.43), lambda r: bounded(r, -27.8, 113.3))


def wx449_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, -0.37), lambda r: bounded(r, -29.0, 119.5))


def bx907_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, -0.33), lambda r: bounded(r, -22.6, 95.0))


def hx761_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, -0.19), lambda r: bounded(r, -25.7, 82.3))


def hx681_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, 0.46), lambda r: bounded(r, -26.7, 89.4))


def bx875_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, 0.4), lambda r: bounded(r, -50.2, 109.0))


def bx794_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, -0.2), lambda r: bounded(r, -35.6, 85.3))


def wx999_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, -0.42), lambda r: bounded(r, -27.8, 117.0))


def hx162_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, -0.31), lambda r: bounded(r, -55.4, 81.3))


def ax727_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, -0.46), lambda r: bounded(r, -24.0, 84.5))


def bx383_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0062), lambda r: shifted(r, -0.19), lambda r: bounded(r, -50.8, 94.6))


def bx365_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, 0.23), lambda r: bounded(r, -28.8, 81.0))


def wx318_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, 0.22), lambda r: bounded(r, -26.0, 102.6))


def tx319_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, 0.24), lambda r: bounded(r, -30.8, 106.0))


def wx852_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.5), lambda r: bounded(r, -28.1, 114.7))


def ax544_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, 0.09), lambda r: bounded(r, -41.5, 112.2))


def ax762_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, -0.39), lambda r: bounded(r, -25.6, 108.9))


def hx212_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, 0.55), lambda r: bounded(r, -47.8, 112.8))


def wx851_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, -0.56), lambda r: bounded(r, -24.0, 112.2))


def hx129_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, -0.34), lambda r: bounded(r, -32.0, 116.6))


def hx308_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, -0.36), lambda r: bounded(r, -45.7, 116.3))


def wx337_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, 0.37), lambda r: bounded(r, -25.3, 102.2))


def ax310_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, 0.2), lambda r: bounded(r, -57.9, 84.2))


def px914_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.18), lambda r: bounded(r, -32.5, 95.0))


def wx297_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, 0.34), lambda r: bounded(r, -21.9, 92.5))


def bx6_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, -0.2), lambda r: bounded(r, -47.0, 110.9))


def tx110_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, 0.5), lambda r: bounded(r, -59.2, 90.9))


def tx886_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, -0.25), lambda r: bounded(r, -34.7, 91.2))


def tx695_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, -0.51), lambda r: bounded(r, -55.3, 118.8))


def ax6_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, -0.13), lambda r: bounded(r, -43.3, 80.5))


def hx410_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, -0.06), lambda r: bounded(r, -25.6, 115.4))


def wx199_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, 0.05), lambda r: bounded(r, -40.8, 100.3))


def px993_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, 0.18), lambda r: bounded(r, -27.5, 118.7))


def bx397_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, 0.51), lambda r: bounded(r, -29.5, 107.1))


def ax222_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, -0.32), lambda r: bounded(r, -50.5, 99.7))


def ax923_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, 0.44), lambda r: bounded(r, -42.3, 114.4))


def px606_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, -0.25), lambda r: bounded(r, -45.9, 115.5))


def px88_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.04), lambda r: bounded(r, -50.0, 114.9))


def wx87_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, -0.03), lambda r: bounded(r, -40.6, 91.7))


def tx495_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, -0.55), lambda r: bounded(r, -50.4, 94.1))


def ax964_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, 0.07), lambda r: bounded(r, -42.1, 114.9))


def bx192_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, 0.26), lambda r: bounded(r, -38.8, 86.0))


def px131_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, -0.05), lambda r: bounded(r, -29.0, 111.9))


def tx78_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.22), lambda r: bounded(r, -35.0, 99.6))


def bx467_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.46), lambda r: bounded(r, -33.9, 113.5))


def wx820_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, 0.21), lambda r: bounded(r, -58.3, 114.1))


def ax534_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.47), lambda r: bounded(r, -31.6, 96.9))


def tx40_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, -0.4), lambda r: bounded(r, -31.3, 116.0))


def ax826_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.49), lambda r: bounded(r, -44.1, 116.2))


def ax422_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, -0.02), lambda r: bounded(r, -42.0, 96.4))


def bx562_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, -0.58), lambda r: bounded(r, -37.2, 117.8))


def px354_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, 0.59), lambda r: bounded(r, -22.6, 117.9))


def tx543_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, -0.36), lambda r: bounded(r, -37.7, 99.4))


def px336_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, 0.55), lambda r: bounded(r, -24.8, 106.8))


def hx210_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, -0.17), lambda r: bounded(r, -32.6, 83.4))


def hx444_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, -0.53), lambda r: bounded(r, -27.3, 103.5))


def wx198_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, -0.26), lambda r: bounded(r, -26.9, 90.3))


def tx246_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.44), lambda r: bounded(r, -20.2, 110.4))


def bx534_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, 0.59), lambda r: bounded(r, -55.2, 93.9))


def bx699_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, 0.51), lambda r: bounded(r, -40.1, 118.7))


def ax638_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0139), lambda r: shifted(r, -0.1), lambda r: bounded(r, -59.8, 117.6))


def bx113_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, -0.36), lambda r: bounded(r, -45.3, 99.4))


def hx88_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.33), lambda r: bounded(r, -56.4, 118.1))


def ax573_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9938), lambda r: shifted(r, -0.09), lambda r: bounded(r, -37.0, 109.4))


def px811_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, 0.18), lambda r: bounded(r, -28.7, 92.9))


def bx7_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9994), lambda r: shifted(r, 0.35), lambda r: bounded(r, -54.8, 110.2))


def ax932_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, 0.44), lambda r: bounded(r, -31.3, 110.1))


def tx456_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, -0.36), lambda r: bounded(r, -44.4, 100.7))


def px368_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, -0.12), lambda r: bounded(r, -36.8, 100.1))


def px655_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, 0.03), lambda r: bounded(r, -21.7, 89.7))


def hx830_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, -0.09), lambda r: bounded(r, -57.3, 112.2))


def wx975_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, 0.32), lambda r: bounded(r, -58.9, 99.0))


def px330_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.3), lambda r: bounded(r, -44.5, 88.1))


def ax490_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, 0.43), lambda r: bounded(r, -45.0, 93.7))


def wx325_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, 0.11), lambda r: bounded(r, -52.7, 104.1))


def px630_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, -0.22), lambda r: bounded(r, -37.7, 83.8))


def bx897_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.45), lambda r: bounded(r, -45.9, 113.0))


def ax507_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9893), lambda r: shifted(r, -0.21), lambda r: bounded(r, -40.2, 116.5))


def wx85_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, 0.21), lambda r: bounded(r, -32.8, 92.8))


def wx704_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, -0.24), lambda r: bounded(r, -38.8, 82.9))


def hx713_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, -0.44), lambda r: bounded(r, -33.3, 113.1))


def tx665_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, 0.47), lambda r: bounded(r, -29.8, 116.7))


def wx200_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, -0.4), lambda r: bounded(r, -59.5, 119.1))


def tx760_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, -0.1), lambda r: bounded(r, -45.7, 88.7))


def hx918_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, 0.31), lambda r: bounded(r, -26.8, 95.5))


def hx314_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, -0.54), lambda r: bounded(r, -57.0, 112.0))


def bx452_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, 0.18), lambda r: bounded(r, -39.8, 117.3))


def hx453_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.4), lambda r: bounded(r, -24.8, 98.7))


def wx995_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, 0.48), lambda r: bounded(r, -56.9, 105.7))


def tx382_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, -0.54), lambda r: bounded(r, -24.5, 106.8))


def tx289_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, -0.59), lambda r: bounded(r, -40.6, 109.5))


def wx288_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0021), lambda r: shifted(r, 0.13), lambda r: bounded(r, -30.2, 114.4))


def tx904_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, -0.16), lambda r: bounded(r, -43.8, 86.7))


def hx794_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, 0.16), lambda r: bounded(r, -26.1, 109.7))


def bx140_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, 0.45), lambda r: bounded(r, -47.4, 96.5))


def px694_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, -0.06), lambda r: bounded(r, -54.6, 115.4))


def wx990_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, 0.44), lambda r: bounded(r, -27.0, 114.2))


def px331_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, -0.34), lambda r: bounded(r, -25.6, 104.4))


def bx839_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, 0.34), lambda r: bounded(r, -46.9, 80.8))


def hx814_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, -0.55), lambda r: bounded(r, -35.8, 103.7))


def wx707_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, -0.31), lambda r: bounded(r, -24.8, 85.1))


def ax192_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, -0.21), lambda r: bounded(r, -22.9, 99.5))


def wx718_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, -0.41), lambda r: bounded(r, -27.4, 95.7))


def wx339_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, -0.42), lambda r: bounded(r, -24.3, 95.9))


def wx226_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, -0.56), lambda r: bounded(r, -25.6, 118.2))


def bx797_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, -0.16), lambda r: bounded(r, -23.9, 115.2))


def ax362_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, -0.18), lambda r: bounded(r, -43.6, 118.9))


def bx839_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0082), lambda r: shifted(r, -0.34), lambda r: bounded(r, -40.7, 81.5))


def ax236_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, -0.13), lambda r: bounded(r, -26.0, 108.4))


def bx719_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, -0.42), lambda r: bounded(r, -53.9, 119.3))


def px505_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0139), lambda r: shifted(r, 0.04), lambda r: bounded(r, -52.0, 93.1))


def px917_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, -0.24), lambda r: bounded(r, -39.1, 100.0))


def tx761_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, 0.5), lambda r: bounded(r, -27.8, 107.4))


def hx499_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, 0.54), lambda r: bounded(r, -31.1, 110.9))


def tx60_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, 0.08), lambda r: bounded(r, -54.3, 117.2))


def bx961_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, -0.39), lambda r: bounded(r, -58.1, 104.6))


def tx885_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.05), lambda r: bounded(r, -49.9, 103.6))


def bx161_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, -0.31), lambda r: bounded(r, -59.7, 95.5))


def bx382_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, -0.29), lambda r: bounded(r, -20.2, 113.1))


def bx866_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, -0.33), lambda r: bounded(r, -20.2, 110.9))


def bx236_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, -0.42), lambda r: bounded(r, -41.7, 87.4))


def px970_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.46), lambda r: bounded(r, -43.5, 84.2))


def bx198_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, 0.32), lambda r: bounded(r, -44.0, 112.2))


def hx775_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, -0.1), lambda r: bounded(r, -28.7, 112.7))


def tx980_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, 0.15), lambda r: bounded(r, -30.1, 110.9))


def tx841_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, 0.08), lambda r: bounded(r, -46.3, 87.2))


def hx45_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0047), lambda r: shifted(r, 0.38), lambda r: bounded(r, -26.4, 103.1))


def px293_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, 0.15), lambda r: bounded(r, -30.1, 91.5))


def hx624_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, -0.02), lambda r: bounded(r, -32.1, 117.9))


def hx817_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, -0.02), lambda r: bounded(r, -41.3, 83.4))


def hx271_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, 0.56), lambda r: bounded(r, -46.4, 114.6))


def hx120_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, 0.22), lambda r: bounded(r, -36.3, 101.8))


def px182_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, 0.33), lambda r: bounded(r, -46.9, 83.3))


def bx141_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.36), lambda r: bounded(r, -56.3, 88.2))


def px190_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, -0.06), lambda r: bounded(r, -43.7, 84.9))


def hx81_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, -0.29), lambda r: bounded(r, -35.7, 119.4))


def px722_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, 0.11), lambda r: bounded(r, -45.6, 95.4))


def hx47_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, 0.37), lambda r: bounded(r, -25.9, 112.4))


def ax797_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, 0.07), lambda r: bounded(r, -27.5, 80.6))


def hx709_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, -0.42), lambda r: bounded(r, -46.4, 80.7))


def hx976_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9931), lambda r: shifted(r, 0.27), lambda r: bounded(r, -47.3, 112.1))


def px180_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, 0.08), lambda r: bounded(r, -52.1, 100.4))


def px223_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, 0.54), lambda r: bounded(r, -22.5, 94.4))


def bx881_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, -0.19), lambda r: bounded(r, -43.1, 103.4))


def tx81_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, -0.59), lambda r: bounded(r, -37.1, 106.0))


def tx587_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, 0.05), lambda r: bounded(r, -44.4, 104.4))


def ax46_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, -0.35), lambda r: bounded(r, -25.7, 102.6))


def wx21_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, -0.43), lambda r: bounded(r, -25.7, 81.3))


def tx689_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, 0.35), lambda r: bounded(r, -22.9, 83.7))


def wx567_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, 0.1), lambda r: bounded(r, -39.5, 81.9))


def bx800_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0047), lambda r: shifted(r, 0.57), lambda r: bounded(r, -28.5, 90.9))


def ax472_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, -0.16), lambda r: bounded(r, -24.1, 88.3))


def tx815_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, 0.29), lambda r: bounded(r, -47.9, 100.6))


def ax964_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.26), lambda r: bounded(r, -45.3, 85.1))


def wx48_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, -0.19), lambda r: bounded(r, -49.6, 84.2))


def wx323_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.06), lambda r: bounded(r, -44.7, 83.1))


def hx689_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, 0.59), lambda r: bounded(r, -56.1, 80.6))


def wx470_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.19), lambda r: bounded(r, -45.9, 85.6))


def bx323_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0047), lambda r: shifted(r, -0.07), lambda r: bounded(r, -21.0, 98.5))


def hx511_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, -0.19), lambda r: bounded(r, -49.5, 116.5))


def tx829_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, 0.33), lambda r: bounded(r, -33.1, 89.0))


def px857_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, 0.0), lambda r: bounded(r, -46.7, 84.2))


def px257_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, -0.49), lambda r: bounded(r, -26.3, 102.5))


def hx584_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, 0.38), lambda r: bounded(r, -32.5, 107.7))


def wx367_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, 0.58), lambda r: bounded(r, -56.0, 94.3))


def wx640_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, 0.49), lambda r: bounded(r, -48.0, 115.1))


def tx663_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9864), lambda r: shifted(r, -0.31), lambda r: bounded(r, -21.8, 110.7))


def wx110_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, -0.44), lambda r: bounded(r, -59.8, 93.5))


def px10_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, 0.19), lambda r: bounded(r, -35.2, 110.1))


def bx193_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, -0.04), lambda r: bounded(r, -42.6, 108.8))


def wx855_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, 0.04), lambda r: bounded(r, -57.3, 85.9))


def bx441_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, 0.34), lambda r: bounded(r, -58.8, 111.6))


def bx140_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, 0.1), lambda r: bounded(r, -38.5, 91.2))


def hx792_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.45), lambda r: bounded(r, -24.9, 87.1))


def tx707_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, -0.09), lambda r: bounded(r, -54.9, 89.0))


def bx604_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, 0.59), lambda r: bounded(r, -21.1, 101.8))


def ax90_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, -0.17), lambda r: bounded(r, -52.2, 109.1))


def hx627_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, -0.32), lambda r: bounded(r, -44.4, 111.3))


def tx433_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, 0.1), lambda r: bounded(r, -56.4, 92.3))


def bx522_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, 0.4), lambda r: bounded(r, -29.4, 85.3))


def px565_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, -0.1), lambda r: bounded(r, -48.2, 109.4))


def px420_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, 0.32), lambda r: bounded(r, -54.9, 109.5))


def ax974_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, -0.08), lambda r: bounded(r, -32.7, 119.7))


def hx875_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, -0.06), lambda r: bounded(r, -48.1, 99.8))


def hx717_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, -0.44), lambda r: bounded(r, -54.8, 97.4))


def ax265_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, 0.56), lambda r: bounded(r, -24.5, 97.4))


def px358_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, 0.51), lambda r: bounded(r, -20.0, 105.6))


def ax966_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, 0.27), lambda r: bounded(r, -29.6, 105.2))


def bx191_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, 0.06), lambda r: bounded(r, -55.9, 86.9))


def wx969_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, -0.18), lambda r: bounded(r, -48.5, 87.2))


def hx930_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, 0.51), lambda r: bounded(r, -42.4, 80.7))


def hx239_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, 0.54), lambda r: bounded(r, -37.7, 99.0))


def ax933_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, 0.43), lambda r: bounded(r, -37.3, 115.5))


def wx736_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, -0.2), lambda r: bounded(r, -57.3, 119.2))


def ax406_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, 0.24), lambda r: bounded(r, -57.5, 98.5))


def ax138_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, 0.54), lambda r: bounded(r, -25.8, 91.5))


def hx320_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0077), lambda r: shifted(r, 0.26), lambda r: bounded(r, -43.7, 88.1))


def px612_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, -0.37), lambda r: bounded(r, -46.3, 96.6))


def wx964_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.17), lambda r: bounded(r, -59.6, 93.7))


def ax998_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, -0.18), lambda r: bounded(r, -33.8, 82.3))


def px312_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, 0.15), lambda r: bounded(r, -39.9, 93.1))


def ax870_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, -0.14), lambda r: bounded(r, -52.1, 93.9))


def ax42_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, 0.2), lambda r: bounded(r, -25.0, 85.4))


def ax17_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, -0.29), lambda r: bounded(r, -55.6, 98.1))


def hx888_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, 0.29), lambda r: bounded(r, -30.3, 107.3))


def ax820_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.994), lambda r: shifted(r, -0.52), lambda r: bounded(r, -28.3, 89.5))


def tx700_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, -0.21), lambda r: bounded(r, -27.0, 89.5))


def ax643_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, 0.33), lambda r: bounded(r, -36.8, 96.0))


def wx420_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, 0.05), lambda r: bounded(r, -46.4, 83.8))


def wx992_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, 0.32), lambda r: bounded(r, -54.8, 98.2))


def hx560_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, 0.54), lambda r: bounded(r, -31.7, 96.9))


def hx456_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, -0.21), lambda r: bounded(r, -45.0, 109.9))


def wx963_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, 0.51), lambda r: bounded(r, -24.3, 114.6))


def wx993_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.13), lambda r: bounded(r, -36.6, 92.9))


def wx997_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.12), lambda r: bounded(r, -45.2, 89.8))


def bx271_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, -0.12), lambda r: bounded(r, -52.4, 103.5))


def px409_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, -0.23), lambda r: bounded(r, -27.6, 91.4))


def wx183_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, 0.23), lambda r: bounded(r, -39.8, 80.8))


def wx267_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, 0.21), lambda r: bounded(r, -57.6, 86.7))


def px45_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, -0.18), lambda r: bounded(r, -35.3, 86.8))


def tx152_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, -0.02), lambda r: bounded(r, -32.3, 107.6))


def tx105_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, -0.29), lambda r: bounded(r, -39.0, 114.2))


def wx11_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, -0.0), lambda r: bounded(r, -28.4, 96.3))


def tx261_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, 0.09), lambda r: bounded(r, -40.7, 102.5))


def tx282_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, -0.32), lambda r: bounded(r, -21.0, 114.5))


def px329_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, -0.31), lambda r: bounded(r, -29.7, 96.8))


def px369_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, -0.04), lambda r: bounded(r, -36.4, 86.9))


def px899_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9905), lambda r: shifted(r, 0.42), lambda r: bounded(r, -34.1, 80.6))


def hx866_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, -0.06), lambda r: bounded(r, -21.7, 94.9))


def wx76_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, 0.4), lambda r: bounded(r, -58.1, 85.2))


def hx315_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9905), lambda r: shifted(r, 0.26), lambda r: bounded(r, -41.5, 112.9))


def px587_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, 0.58), lambda r: bounded(r, -52.5, 112.2))


def bx349_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, -0.26), lambda r: bounded(r, -34.9, 111.8))


def wx615_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, 0.25), lambda r: bounded(r, -55.0, 109.0))


def wx212_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, -0.55), lambda r: bounded(r, -46.9, 85.7))


def ax707_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, 0.32), lambda r: bounded(r, -27.2, 111.4))


def wx654_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, 0.48), lambda r: bounded(r, -57.1, 106.5))


def ax125_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, -0.07), lambda r: bounded(r, -47.2, 90.4))


def bx595_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, -0.21), lambda r: bounded(r, -51.7, 118.4))


def tx427_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, -0.06), lambda r: bounded(r, -27.4, 86.8))


def tx305_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, 0.15), lambda r: bounded(r, -24.0, 108.3))


def wx456_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, -0.26), lambda r: bounded(r, -58.3, 93.5))


def wx660_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, -0.4), lambda r: bounded(r, -51.4, 96.0))


def px837_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, 0.58), lambda r: bounded(r, -44.6, 94.5))


def hx737_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, 0.11), lambda r: bounded(r, -44.3, 103.5))


def bx756_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, 0.14), lambda r: bounded(r, -27.6, 109.1))


def ax296_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, 0.11), lambda r: bounded(r, -58.9, 116.8))


def wx185_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, 0.18), lambda r: bounded(r, -26.2, 106.2))


def hx963_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, -0.27), lambda r: bounded(r, -32.2, 89.5))


def bx421_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0084), lambda r: shifted(r, -0.06), lambda r: bounded(r, -36.8, 100.4))


def bx38_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, 0.47), lambda r: bounded(r, -48.5, 81.4))


def hx296_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, 0.05), lambda r: bounded(r, -42.8, 91.4))


def hx673_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, -0.41), lambda r: bounded(r, -38.9, 104.4))


def hx480_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0147), lambda r: shifted(r, 0.3), lambda r: bounded(r, -34.6, 108.9))


def wx422_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, -0.25), lambda r: bounded(r, -35.4, 91.9))


def px115_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, 0.37), lambda r: bounded(r, -24.9, 114.7))


def px153_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, 0.1), lambda r: bounded(r, -36.0, 82.8))


def ax800_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.02), lambda r: bounded(r, -30.0, 119.4))


def hx77_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, 0.09), lambda r: bounded(r, -34.2, 119.6))


def tx149_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0047), lambda r: shifted(r, 0.26), lambda r: bounded(r, -24.7, 119.4))


def wx37_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9994), lambda r: shifted(r, -0.54), lambda r: bounded(r, -21.7, 92.1))


def hx101_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, 0.28), lambda r: bounded(r, -51.4, 102.8))


def px380_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, 0.6), lambda r: bounded(r, -32.4, 107.2))


def wx207_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, 0.06), lambda r: bounded(r, -33.7, 89.1))


def wx496_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, 0.28), lambda r: bounded(r, -50.8, 91.3))


def bx597_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, -0.04), lambda r: bounded(r, -24.2, 107.7))


def tx986_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, 0.09), lambda r: bounded(r, -41.4, 98.9))


def ax400_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, 0.17), lambda r: bounded(r, -30.0, 89.1))


def wx597_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9931), lambda r: shifted(r, -0.16), lambda r: bounded(r, -21.5, 103.9))


def hx795_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, -0.41), lambda r: bounded(r, -44.5, 103.1))


def bx499_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, -0.29), lambda r: bounded(r, -21.7, 111.2))


def hx556_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, -0.09), lambda r: bounded(r, -56.8, 112.4))


def hx458_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, -0.38), lambda r: bounded(r, -24.4, 97.5))


def ax205_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, 0.45), lambda r: bounded(r, -59.0, 90.1))


def px362_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, -0.55), lambda r: bounded(r, -37.5, 98.7))


def wx512_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, -0.37), lambda r: bounded(r, -37.6, 83.8))


def tx990_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, -0.5), lambda r: bounded(r, -56.1, 87.0))


def ax408_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, -0.19), lambda r: bounded(r, -22.8, 95.4))


def px18_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, 0.25), lambda r: bounded(r, -22.3, 90.9))


def tx551_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, -0.51), lambda r: bounded(r, -24.2, 119.0))


def ax757_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, -0.38), lambda r: bounded(r, -32.8, 112.6))


def tx136_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.56), lambda r: bounded(r, -56.1, 109.7))


def wx728_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, 0.4), lambda r: bounded(r, -29.4, 104.5))


def ax608_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.53), lambda r: bounded(r, -25.6, 89.5))


def hx197_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.51), lambda r: bounded(r, -39.5, 86.3))


def bx638_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, -0.49), lambda r: bounded(r, -37.7, 118.8))


def tx88_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, 0.19), lambda r: bounded(r, -26.3, 87.0))


def ax600_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, -0.31), lambda r: bounded(r, -59.8, 95.9))


def px930_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0047), lambda r: shifted(r, -0.3), lambda r: bounded(r, -50.6, 99.4))


def bx135_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, -0.06), lambda r: bounded(r, -23.0, 103.8))


def px823_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, 0.44), lambda r: bounded(r, -47.8, 89.1))


def wx653_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, 0.42), lambda r: bounded(r, -21.3, 81.3))


def bx621_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, -0.04), lambda r: bounded(r, -44.9, 87.7))


def px404_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, 0.21), lambda r: bounded(r, -28.0, 96.3))


def tx102_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, 0.27), lambda r: bounded(r, -47.8, 101.3))


def tx185_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, 0.16), lambda r: bounded(r, -37.0, 92.3))


def tx540_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, -0.24), lambda r: bounded(r, -22.9, 93.0))


def hx856_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, 0.57), lambda r: bounded(r, -57.1, 105.4))


def px473_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, -0.3), lambda r: bounded(r, -24.9, 89.0))


def bx781_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, 0.16), lambda r: bounded(r, -28.5, 118.0))


def ax432_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, 0.21), lambda r: bounded(r, -35.2, 82.2))


def hx176_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, 0.33), lambda r: bounded(r, -49.8, 92.8))


def px434_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, 0.45), lambda r: bounded(r, -29.8, 90.6))


def wx423_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, -0.43), lambda r: bounded(r, -37.5, 84.7))


def tx531_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, -0.46), lambda r: bounded(r, -28.0, 100.3))


def hx486_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.57), lambda r: bounded(r, -24.1, 100.2))


def tx91_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, 0.22), lambda r: bounded(r, -46.7, 106.8))


def bx414_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.02), lambda r: bounded(r, -32.0, 112.0))


def hx107_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, -0.48), lambda r: bounded(r, -27.4, 106.4))


def px360_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, -0.16), lambda r: bounded(r, -59.9, 94.0))


def wx674_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, -0.46), lambda r: bounded(r, -21.9, 111.6))


def px555_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, 0.19), lambda r: bounded(r, -23.4, 116.9))


def hx313_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, -0.55), lambda r: bounded(r, -37.4, 100.1))


def wx285_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, -0.21), lambda r: bounded(r, -21.9, 110.2))


def bx588_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, 0.25), lambda r: bounded(r, -59.5, 99.1))


def bx261_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9893), lambda r: shifted(r, -0.06), lambda r: bounded(r, -56.9, 94.7))


def hx568_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, 0.19), lambda r: bounded(r, -48.5, 93.6))


def ax392_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, 0.52), lambda r: bounded(r, -59.3, 84.1))


def wx724_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, 0.08), lambda r: bounded(r, -39.0, 101.8))


def bx900_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, 0.33), lambda r: bounded(r, -31.2, 116.4))


def px936_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, 0.21), lambda r: bounded(r, -36.2, 100.5))


def tx129_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, -0.54), lambda r: bounded(r, -22.0, 103.4))


def bx491_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, 0.13), lambda r: bounded(r, -36.1, 84.1))


def hx660_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, 0.2), lambda r: bounded(r, -43.8, 81.6))


def wx849_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0046), lambda r: shifted(r, -0.53), lambda r: bounded(r, -33.1, 114.2))


def bx816_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, -0.48), lambda r: bounded(r, -30.0, 83.3))


def px620_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, 0.33), lambda r: bounded(r, -44.8, 119.3))


def bx250_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, -0.15), lambda r: bounded(r, -48.1, 93.0))


def px835_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, -0.21), lambda r: bounded(r, -36.8, 85.8))


def wx608_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.26), lambda r: bounded(r, -55.0, 101.5))


def bx770_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, 0.12), lambda r: bounded(r, -44.2, 113.3))


def ax20_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, -0.0), lambda r: bounded(r, -25.0, 84.9))


def bx128_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.07), lambda r: bounded(r, -26.2, 108.5))


def ax574_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, 0.13), lambda r: bounded(r, -35.3, 84.3))


def tx323_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, 0.5), lambda r: bounded(r, -20.7, 83.3))


def bx998_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, -0.29), lambda r: bounded(r, -44.1, 112.0))


def ax910_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, 0.15), lambda r: bounded(r, -22.7, 113.1))


def px649_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, -0.31), lambda r: bounded(r, -34.4, 85.3))


def px397_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, -0.46), lambda r: bounded(r, -34.5, 111.0))


def tx798_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, -0.05), lambda r: bounded(r, -43.5, 112.2))


def ax75_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, 0.43), lambda r: bounded(r, -46.3, 88.6))


def bx404_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, 0.4), lambda r: bounded(r, -57.6, 112.7))


def tx76_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, 0.19), lambda r: bounded(r, -47.7, 100.2))


def wx541_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, -0.46), lambda r: bounded(r, -57.0, 115.1))


def ax935_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, -0.6), lambda r: bounded(r, -56.1, 86.9))


def wx508_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, 0.31), lambda r: bounded(r, -27.4, 95.0))


def px810_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, -0.24), lambda r: bounded(r, -45.9, 95.7))


def tx54_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.47), lambda r: bounded(r, -42.3, 98.5))


def px242_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, 0.05), lambda r: bounded(r, -20.2, 112.8))


def wx980_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, 0.41), lambda r: bounded(r, -46.8, 112.0))


def tx801_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, 0.37), lambda r: bounded(r, -46.8, 103.3))


def ax989_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, -0.17), lambda r: bounded(r, -35.4, 112.7))


def tx111_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, -0.45), lambda r: bounded(r, -22.2, 102.2))


def px933_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, 0.26), lambda r: bounded(r, -53.5, 80.2))


def wx35_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, -0.22), lambda r: bounded(r, -35.7, 110.0))


def tx835_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, 0.49), lambda r: bounded(r, -56.0, 110.7))


def ax733_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, 0.12), lambda r: bounded(r, -27.4, 116.5))


def ax453_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, -0.36), lambda r: bounded(r, -56.0, 89.4))


def px519_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.57), lambda r: bounded(r, -24.6, 101.2))


def bx949_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, -0.37), lambda r: bounded(r, -56.0, 113.0))


def wx546_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9893), lambda r: shifted(r, -0.38), lambda r: bounded(r, -27.6, 95.1))


def hx835_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, -0.05), lambda r: bounded(r, -34.4, 82.9))


def wx704_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, 0.16), lambda r: bounded(r, -56.7, 99.8))


def ax283_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, 0.07), lambda r: bounded(r, -35.2, 93.4))


def wx627_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.49), lambda r: bounded(r, -50.7, 91.3))


def ax455_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.16), lambda r: bounded(r, -33.4, 101.1))


def wx257_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, -0.48), lambda r: bounded(r, -45.1, 115.7))


def bx745_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.4), lambda r: bounded(r, -44.4, 100.2))


def ax677_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, -0.54), lambda r: bounded(r, -56.7, 92.2))


def tx933_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, 0.36), lambda r: bounded(r, -43.4, 108.5))


def hx504_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, -0.59), lambda r: bounded(r, -33.0, 80.7))


def ax359_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, -0.17), lambda r: bounded(r, -55.5, 95.5))


def px57_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, 0.35), lambda r: bounded(r, -20.3, 82.8))


def px32_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, -0.03), lambda r: bounded(r, -58.3, 105.0))


def hx583_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9897), lambda r: shifted(r, 0.49), lambda r: bounded(r, -52.6, 111.7))


def ax153_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, 0.39), lambda r: bounded(r, -23.7, 109.6))


def px662_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, 0.31), lambda r: bounded(r, -28.0, 119.7))


def ax753_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0036), lambda r: shifted(r, 0.08), lambda r: bounded(r, -48.9, 80.8))


def tx149_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, -0.32), lambda r: bounded(r, -44.8, 91.4))


def hx323_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0046), lambda r: shifted(r, 0.21), lambda r: bounded(r, -54.5, 80.0))


def ax166_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, -0.2), lambda r: bounded(r, -42.6, 111.8))


def px212_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, -0.22), lambda r: bounded(r, -55.6, 113.5))


def px975_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, 0.45), lambda r: bounded(r, -43.6, 87.7))


def px677_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, 0.47), lambda r: bounded(r, -22.5, 119.8))


def tx725_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0067), lambda r: shifted(r, -0.27), lambda r: bounded(r, -40.4, 99.9))


def bx146_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, 0.29), lambda r: bounded(r, -51.4, 80.2))


def px829_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, -0.16), lambda r: bounded(r, -55.5, 90.5))


def hx435_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.54), lambda r: bounded(r, -24.8, 114.9))


def tx168_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, 0.09), lambda r: bounded(r, -59.8, 117.4))


def wx193_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, -0.55), lambda r: bounded(r, -28.3, 81.9))


def tx775_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, 0.58), lambda r: bounded(r, -51.6, 102.2))


def hx870_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, 0.36), lambda r: bounded(r, -24.4, 119.4))


def tx525_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9943), lambda r: shifted(r, -0.33), lambda r: bounded(r, -28.0, 82.1))


def wx200_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.4), lambda r: bounded(r, -59.0, 96.3))


def px629_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, -0.48), lambda r: bounded(r, -21.9, 93.7))


def ax521_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, 0.17), lambda r: bounded(r, -26.1, 117.1))


def ax213_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0037), lambda r: shifted(r, -0.36), lambda r: bounded(r, -39.3, 83.4))


def bx254_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, -0.11), lambda r: bounded(r, -39.0, 109.3))


def bx584_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, -0.43), lambda r: bounded(r, -59.6, 93.2))


def ax314_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, 0.52), lambda r: bounded(r, -28.1, 117.0))


def px686_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, 0.39), lambda r: bounded(r, -20.3, 92.3))


def hx512_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9928), lambda r: shifted(r, 0.0), lambda r: bounded(r, -55.9, 88.9))


def ax539_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, -0.43), lambda r: bounded(r, -36.9, 83.4))


def px686_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, -0.58), lambda r: bounded(r, -51.6, 112.4))


def hx890_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, -0.26), lambda r: bounded(r, -55.8, 90.0))


def px911_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, -0.59), lambda r: bounded(r, -31.7, 106.6))


def bx159_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, -0.35), lambda r: bounded(r, -37.8, 100.0))


def wx245_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, 0.15), lambda r: bounded(r, -58.0, 103.4))


def bx564_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, 0.15), lambda r: bounded(r, -25.3, 109.5))


def px864_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, 0.47), lambda r: bounded(r, -27.9, 82.6))


def wx700_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, -0.56), lambda r: bounded(r, -30.4, 98.8))


def hx671_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, -0.1), lambda r: bounded(r, -37.8, 110.6))


def hx508_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, 0.3), lambda r: bounded(r, -40.7, 94.1))


def hx212_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, -0.19), lambda r: bounded(r, -36.6, 92.2))


def bx345_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, 0.58), lambda r: bounded(r, -24.0, 86.9))


def px360_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, 0.3), lambda r: bounded(r, -21.4, 93.6))


def ax92_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, 0.36), lambda r: bounded(r, -33.3, 94.3))


def bx728_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, -0.2), lambda r: bounded(r, -43.5, 109.6))


def hx142_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, 0.54), lambda r: bounded(r, -52.9, 112.0))


def tx951_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, 0.15), lambda r: bounded(r, -57.3, 102.9))


def hx796_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.02), lambda r: bounded(r, -53.2, 94.6))


def hx716_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, -0.27), lambda r: bounded(r, -56.6, 95.9))


def tx588_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, 0.28), lambda r: bounded(r, -41.9, 107.9))


def tx524_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9897), lambda r: shifted(r, -0.36), lambda r: bounded(r, -33.3, 110.8))


def px442_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.35), lambda r: bounded(r, -58.5, 101.8))


def bx763_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9998), lambda r: shifted(r, 0.04), lambda r: bounded(r, -40.4, 118.1))


def hx911_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, -0.2), lambda r: bounded(r, -49.7, 117.0))


def ax298_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9862), lambda r: shifted(r, -0.09), lambda r: bounded(r, -42.3, 116.9))


def bx114_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0064), lambda r: shifted(r, 0.09), lambda r: bounded(r, -22.2, 93.1))


def bx523_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, 0.18), lambda r: bounded(r, -57.8, 85.5))


def hx450_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, -0.1), lambda r: bounded(r, -55.9, 111.7))


def ax940_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.38), lambda r: bounded(r, -21.8, 94.2))


def px179_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, -0.4), lambda r: bounded(r, -54.5, 95.3))


def tx525_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, -0.3), lambda r: bounded(r, -37.5, 102.6))


def tx880_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, 0.54), lambda r: bounded(r, -56.2, 85.2))


def px843_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, -0.29), lambda r: bounded(r, -21.2, 117.9))


def wx498_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9864), lambda r: shifted(r, 0.26), lambda r: bounded(r, -21.2, 106.3))


def ax701_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, -0.13), lambda r: bounded(r, -54.0, 99.2))


def hx385_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, 0.53), lambda r: bounded(r, -34.0, 89.9))


def tx970_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, -0.05), lambda r: bounded(r, -27.1, 108.7))


def px556_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, 0.3), lambda r: bounded(r, -38.4, 82.0))


def px604_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, 0.18), lambda r: bounded(r, -27.9, 84.1))


def px657_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, 0.13), lambda r: bounded(r, -28.0, 105.9))


def ax160_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, 0.34), lambda r: bounded(r, -29.1, 89.1))


def tx952_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0075), lambda r: shifted(r, -0.56), lambda r: bounded(r, -28.5, 83.6))


def px381_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, -0.31), lambda r: bounded(r, -32.3, 115.4))


def wx589_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, -0.54), lambda r: bounded(r, -27.6, 98.9))


def tx592_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.44), lambda r: bounded(r, -27.9, 115.6))


def hx506_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, -0.49), lambda r: bounded(r, -42.4, 110.3))


def hx248_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, 0.38), lambda r: bounded(r, -30.1, 109.6))


def bx679_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, -0.35), lambda r: bounded(r, -31.6, 90.8))


def px260_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, 0.14), lambda r: bounded(r, -31.9, 118.4))


MODELS: dict[str, Adapter] = {
    "borealis/wx752-r2": wx752_r2,
    "borealis/hx300-r2": hx300_r2,
    "borealis/wx122-r3": wx122_r3,
    "borealis/ax678-r3": ax678_r3,
    "borealis/px489-r3": px489_r3,
    "borealis/ax281-r4": ax281_r4,
    "borealis/wx240-r3": wx240_r3,
    "borealis/wx415-r3": wx415_r3,
    "borealis/tx236-r4": tx236_r4,
    "borealis/bx619-r2": bx619_r2,
    "borealis/wx409-r4": wx409_r4,
    "borealis/px349-r3": px349_r3,
    "borealis/bx741-r1": bx741_r1,
    "borealis/hx807-r3": hx807_r3,
    "borealis/wx528-r4": wx528_r4,
    "borealis/wx619-r2": wx619_r2,
    "borealis/px282-r1": px282_r1,
    "borealis/hx619-r4": hx619_r4,
    "borealis/hx344-r3": hx344_r3,
    "borealis/px463-r4": px463_r4,
    "borealis/wx483-r4": wx483_r4,
    "borealis/ax276-r3": ax276_r3,
    "borealis/ax733-r3": ax733_r3,
    "borealis/bx380-r4": bx380_r4,
    "borealis/bx713-r1": bx713_r1,
    "borealis/px299-r2": px299_r2,
    "borealis/px658-r3": px658_r3,
    "borealis/px298-r3": px298_r3,
    "borealis/wx836-r3": wx836_r3,
    "borealis/ax989-r2": ax989_r2,
    "borealis/wx294-r2": wx294_r2,
    "borealis/px745-r1": px745_r1,
    "borealis/px147-r4": px147_r4,
    "borealis/hx653-r3": hx653_r3,
    "borealis/bx898-r2": bx898_r2,
    "borealis/hx83-r1": hx83_r1,
    "borealis/wx387-r3": wx387_r3,
    "borealis/hx671-r2": hx671_r2,
    "borealis/hx972-r1": hx972_r1,
    "borealis/tx694-r2": tx694_r2,
    "borealis/bx523-r3": bx523_r3,
    "borealis/tx295-r4": tx295_r4,
    "borealis/bx221-r2": bx221_r2,
    "borealis/wx80-r1": wx80_r1,
    "borealis/ax903-r2": ax903_r2,
    "borealis/bx305-r1": bx305_r1,
    "borealis/hx120-r3": hx120_r3,
    "borealis/bx869-r4": bx869_r4,
    "borealis/bx463-r2": bx463_r2,
    "borealis/wx465-r2": wx465_r2,
    "borealis/wx902-r2": wx902_r2,
    "borealis/bx24-r3": bx24_r3,
    "borealis/tx533-r2": tx533_r2,
    "borealis/ax248-r2": ax248_r2,
    "borealis/bx76-r3": bx76_r3,
    "borealis/px55-r4": px55_r4,
    "borealis/wx996-r3": wx996_r3,
    "borealis/px569-r1": px569_r1,
    "borealis/ax381-r2": ax381_r2,
    "borealis/hx810-r2": hx810_r2,
    "borealis/wx491-r4": wx491_r4,
    "borealis/hx865-r4": hx865_r4,
    "borealis/tx371-r4": tx371_r4,
    "borealis/wx606-r3": wx606_r3,
    "borealis/px651-r2": px651_r2,
    "borealis/hx855-r3": hx855_r3,
    "borealis/ax666-r2": ax666_r2,
    "borealis/wx305-r1": wx305_r1,
    "borealis/wx944-r2": wx944_r2,
    "borealis/hx819-r3": hx819_r3,
    "borealis/ax280-r4": ax280_r4,
    "borealis/hx816-r1": hx816_r1,
    "borealis/wx381-r1": wx381_r1,
    "borealis/px297-r3": px297_r3,
    "borealis/wx234-r1": wx234_r1,
    "borealis/bx23-r2": bx23_r2,
    "borealis/wx671-r4": wx671_r4,
    "borealis/tx313-r1": tx313_r1,
    "borealis/ax521-r2": ax521_r2,
    "borealis/bx705-r1": bx705_r1,
    "borealis/wx865-r4": wx865_r4,
    "borealis/bx431-r2": bx431_r2,
    "borealis/tx196-r1": tx196_r1,
    "borealis/ax560-r1": ax560_r1,
    "borealis/ax106-r2": ax106_r2,
    "borealis/px508-r4": px508_r4,
    "borealis/bx645-r3": bx645_r3,
    "borealis/px162-r1": px162_r1,
    "borealis/wx771-r4": wx771_r4,
    "borealis/hx135-r1": hx135_r1,
    "borealis/hx903-r4": hx903_r4,
    "borealis/ax658-r1": ax658_r1,
    "borealis/ax750-r1": ax750_r1,
    "borealis/ax766-r1": ax766_r1,
    "borealis/tx98-r1": tx98_r1,
    "borealis/px708-r4": px708_r4,
    "borealis/wx594-r4": wx594_r4,
    "borealis/px894-r4": px894_r4,
    "borealis/tx429-r4": tx429_r4,
    "borealis/tx645-r4": tx645_r4,
    "borealis/ax95-r2": ax95_r2,
    "borealis/wx427-r1": wx427_r1,
    "borealis/bx523-r4": bx523_r4,
    "borealis/wx536-r3": wx536_r3,
    "borealis/ax552-r3": ax552_r3,
    "borealis/px199-r4": px199_r4,
    "borealis/ax271-r3": ax271_r3,
    "borealis/bx272-r3": bx272_r3,
    "borealis/px727-r3": px727_r3,
    "borealis/tx606-r3": tx606_r3,
    "borealis/bx706-r1": bx706_r1,
    "borealis/hx109-r2": hx109_r2,
    "borealis/wx599-r3": wx599_r3,
    "borealis/px773-r1": px773_r1,
    "borealis/ax606-r4": ax606_r4,
    "borealis/bx176-r4": bx176_r4,
    "borealis/ax124-r1": ax124_r1,
    "borealis/bx884-r1": bx884_r1,
    "borealis/ax665-r1": ax665_r1,
    "borealis/ax237-r3": ax237_r3,
    "borealis/hx422-r2": hx422_r2,
    "borealis/hx132-r3": hx132_r3,
    "borealis/tx493-r4": tx493_r4,
    "borealis/hx798-r2": hx798_r2,
    "borealis/hx99-r4": hx99_r4,
    "borealis/wx57-r1": wx57_r1,
    "borealis/bx31-r4": bx31_r4,
    "borealis/ax426-r1": ax426_r1,
    "borealis/wx149-r3": wx149_r3,
    "borealis/bx903-r2": bx903_r2,
    "borealis/tx120-r1": tx120_r1,
    "borealis/px904-r2": px904_r2,
    "borealis/wx771-r3": wx771_r3,
    "borealis/px691-r2": px691_r2,
    "borealis/bx510-r1": bx510_r1,
    "borealis/bx38-r4": bx38_r4,
    "borealis/bx388-r4": bx388_r4,
    "borealis/px977-r2": px977_r2,
    "borealis/hx849-r3": hx849_r3,
    "borealis/tx421-r4": tx421_r4,
    "borealis/tx233-r4": tx233_r4,
    "borealis/tx561-r4": tx561_r4,
    "borealis/hx992-r1": hx992_r1,
    "borealis/px605-r4": px605_r4,
    "borealis/ax123-r2": ax123_r2,
    "borealis/wx520-r2": wx520_r2,
    "borealis/tx561-r3": tx561_r3,
    "borealis/hx136-r1": hx136_r1,
    "borealis/px412-r2": px412_r2,
    "borealis/wx254-r3": wx254_r3,
    "borealis/tx472-r1": tx472_r1,
    "borealis/wx580-r4": wx580_r4,
    "borealis/ax863-r1": ax863_r1,
    "borealis/tx158-r4": tx158_r4,
    "borealis/px227-r2": px227_r2,
    "borealis/bx310-r3": bx310_r3,
    "borealis/wx854-r4": wx854_r4,
    "borealis/hx816-r2": hx816_r2,
    "borealis/bx984-r1": bx984_r1,
    "borealis/tx915-r3": tx915_r3,
    "borealis/bx760-r2": bx760_r2,
    "borealis/px216-r1": px216_r1,
    "borealis/wx195-r3": wx195_r3,
    "borealis/bx178-r2": bx178_r2,
    "borealis/tx960-r1": tx960_r1,
    "borealis/bx440-r3": bx440_r3,
    "borealis/tx771-r1": tx771_r1,
    "borealis/wx85-r4": wx85_r4,
    "borealis/hx393-r1": hx393_r1,
    "borealis/px835-r1": px835_r1,
    "borealis/wx347-r2": wx347_r2,
    "borealis/wx851-r2": wx851_r2,
    "borealis/tx218-r3": tx218_r3,
    "borealis/tx93-r4": tx93_r4,
    "borealis/px871-r3": px871_r3,
    "borealis/tx698-r3": tx698_r3,
    "borealis/tx954-r4": tx954_r4,
    "borealis/bx253-r4": bx253_r4,
    "borealis/tx734-r2": tx734_r2,
    "borealis/hx634-r3": hx634_r3,
    "borealis/tx387-r3": tx387_r3,
    "borealis/wx474-r2": wx474_r2,
    "borealis/bx276-r4": bx276_r4,
    "borealis/px74-r2": px74_r2,
    "borealis/px449-r1": px449_r1,
    "borealis/ax47-r2": ax47_r2,
    "borealis/px602-r1": px602_r1,
    "borealis/bx690-r1": bx690_r1,
    "borealis/ax257-r3": ax257_r3,
    "borealis/wx449-r4": wx449_r4,
    "borealis/bx907-r2": bx907_r2,
    "borealis/hx761-r3": hx761_r3,
    "borealis/hx681-r4": hx681_r4,
    "borealis/bx875-r3": bx875_r3,
    "borealis/bx794-r2": bx794_r2,
    "borealis/wx999-r3": wx999_r3,
    "borealis/hx162-r1": hx162_r1,
    "borealis/ax727-r3": ax727_r3,
    "borealis/bx383-r4": bx383_r4,
    "borealis/bx365-r1": bx365_r1,
    "borealis/wx318-r4": wx318_r4,
    "borealis/tx319-r3": tx319_r3,
    "borealis/wx852-r4": wx852_r4,
    "borealis/ax544-r4": ax544_r4,
    "borealis/ax762-r3": ax762_r3,
    "borealis/hx212-r4": hx212_r4,
    "borealis/wx851-r3": wx851_r3,
    "borealis/hx129-r1": hx129_r1,
    "borealis/hx308-r4": hx308_r4,
    "borealis/wx337-r2": wx337_r2,
    "borealis/ax310-r3": ax310_r3,
    "borealis/px914-r2": px914_r2,
    "borealis/wx297-r2": wx297_r2,
    "borealis/bx6-r2": bx6_r2,
    "borealis/tx110-r1": tx110_r1,
    "borealis/tx886-r3": tx886_r3,
    "borealis/tx695-r3": tx695_r3,
    "borealis/ax6-r4": ax6_r4,
    "borealis/hx410-r1": hx410_r1,
    "borealis/wx199-r2": wx199_r2,
    "borealis/px993-r1": px993_r1,
    "borealis/bx397-r4": bx397_r4,
    "borealis/ax222-r4": ax222_r4,
    "borealis/ax923-r1": ax923_r1,
    "borealis/px606-r4": px606_r4,
    "borealis/px88-r1": px88_r1,
    "borealis/wx87-r3": wx87_r3,
    "borealis/tx495-r1": tx495_r1,
    "borealis/ax964-r3": ax964_r3,
    "borealis/bx192-r1": bx192_r1,
    "borealis/px131-r3": px131_r3,
    "borealis/tx78-r4": tx78_r4,
    "borealis/bx467-r3": bx467_r3,
    "borealis/wx820-r3": wx820_r3,
    "borealis/ax534-r1": ax534_r1,
    "borealis/tx40-r3": tx40_r3,
    "borealis/ax826-r3": ax826_r3,
    "borealis/ax422-r3": ax422_r3,
    "borealis/bx562-r4": bx562_r4,
    "borealis/px354-r1": px354_r1,
    "borealis/tx543-r4": tx543_r4,
    "borealis/px336-r4": px336_r4,
    "borealis/hx210-r2": hx210_r2,
    "borealis/hx444-r2": hx444_r2,
    "borealis/wx198-r2": wx198_r2,
    "borealis/tx246-r3": tx246_r3,
    "borealis/bx534-r3": bx534_r3,
    "borealis/bx699-r3": bx699_r3,
    "borealis/ax638-r2": ax638_r2,
    "borealis/bx113-r2": bx113_r2,
    "borealis/hx88-r2": hx88_r2,
    "borealis/ax573-r2": ax573_r2,
    "borealis/px811-r1": px811_r1,
    "borealis/bx7-r2": bx7_r2,
    "borealis/ax932-r2": ax932_r2,
    "borealis/tx456-r1": tx456_r1,
    "borealis/px368-r1": px368_r1,
    "borealis/px655-r3": px655_r3,
    "borealis/hx830-r3": hx830_r3,
    "borealis/wx975-r4": wx975_r4,
    "borealis/px330-r2": px330_r2,
    "borealis/ax490-r2": ax490_r2,
    "borealis/wx325-r2": wx325_r2,
    "borealis/px630-r2": px630_r2,
    "borealis/bx897-r3": bx897_r3,
    "borealis/ax507-r1": ax507_r1,
    "borealis/wx85-r2": wx85_r2,
    "borealis/wx704-r3": wx704_r3,
    "borealis/hx713-r2": hx713_r2,
    "borealis/tx665-r4": tx665_r4,
    "borealis/wx200-r2": wx200_r2,
    "borealis/tx760-r1": tx760_r1,
    "borealis/hx918-r2": hx918_r2,
    "borealis/hx314-r2": hx314_r2,
    "borealis/bx452-r3": bx452_r3,
    "borealis/hx453-r1": hx453_r1,
    "borealis/wx995-r1": wx995_r1,
    "borealis/tx382-r3": tx382_r3,
    "borealis/tx289-r4": tx289_r4,
    "borealis/wx288-r2": wx288_r2,
    "borealis/tx904-r1": tx904_r1,
    "borealis/hx794-r2": hx794_r2,
    "borealis/bx140-r1": bx140_r1,
    "borealis/px694-r4": px694_r4,
    "borealis/wx990-r4": wx990_r4,
    "borealis/px331-r3": px331_r3,
    "borealis/bx839-r4": bx839_r4,
    "borealis/hx814-r2": hx814_r2,
    "borealis/wx707-r1": wx707_r1,
    "borealis/ax192-r1": ax192_r1,
    "borealis/wx718-r1": wx718_r1,
    "borealis/wx339-r2": wx339_r2,
    "borealis/wx226-r1": wx226_r1,
    "borealis/bx797-r1": bx797_r1,
    "borealis/ax362-r1": ax362_r1,
    "borealis/bx839-r2": bx839_r2,
    "borealis/ax236-r1": ax236_r1,
    "borealis/bx719-r1": bx719_r1,
    "borealis/px505-r2": px505_r2,
    "borealis/px917-r4": px917_r4,
    "borealis/tx761-r2": tx761_r2,
    "borealis/hx499-r1": hx499_r1,
    "borealis/tx60-r4": tx60_r4,
    "borealis/bx961-r1": bx961_r1,
    "borealis/tx885-r2": tx885_r2,
    "borealis/bx161-r2": bx161_r2,
    "borealis/bx382-r3": bx382_r3,
    "borealis/bx866-r1": bx866_r1,
    "borealis/bx236-r1": bx236_r1,
    "borealis/px970-r4": px970_r4,
    "borealis/bx198-r3": bx198_r3,
    "borealis/hx775-r1": hx775_r1,
    "borealis/tx980-r1": tx980_r1,
    "borealis/tx841-r4": tx841_r4,
    "borealis/hx45-r1": hx45_r1,
    "borealis/px293-r4": px293_r4,
    "borealis/hx624-r1": hx624_r1,
    "borealis/hx817-r1": hx817_r1,
    "borealis/hx271-r3": hx271_r3,
    "borealis/hx120-r1": hx120_r1,
    "borealis/px182-r1": px182_r1,
    "borealis/bx141-r4": bx141_r4,
    "borealis/px190-r2": px190_r2,
    "borealis/hx81-r4": hx81_r4,
    "borealis/px722-r3": px722_r3,
    "borealis/hx47-r3": hx47_r3,
    "borealis/ax797-r2": ax797_r2,
    "borealis/hx709-r4": hx709_r4,
    "borealis/hx976-r3": hx976_r3,
    "borealis/px180-r1": px180_r1,
    "borealis/px223-r4": px223_r4,
    "borealis/bx881-r2": bx881_r2,
    "borealis/tx81-r1": tx81_r1,
    "borealis/tx587-r3": tx587_r3,
    "borealis/ax46-r1": ax46_r1,
    "borealis/wx21-r3": wx21_r3,
    "borealis/tx689-r3": tx689_r3,
    "borealis/wx567-r2": wx567_r2,
    "borealis/bx800-r2": bx800_r2,
    "borealis/ax472-r4": ax472_r4,
    "borealis/tx815-r3": tx815_r3,
    "borealis/ax964-r4": ax964_r4,
    "borealis/wx48-r1": wx48_r1,
    "borealis/wx323-r3": wx323_r3,
    "borealis/hx689-r1": hx689_r1,
    "borealis/wx470-r2": wx470_r2,
    "borealis/bx323-r3": bx323_r3,
    "borealis/hx511-r4": hx511_r4,
    "borealis/tx829-r4": tx829_r4,
    "borealis/px857-r4": px857_r4,
    "borealis/px257-r2": px257_r2,
    "borealis/hx584-r1": hx584_r1,
    "borealis/wx367-r1": wx367_r1,
    "borealis/wx640-r3": wx640_r3,
    "borealis/tx663-r3": tx663_r3,
    "borealis/wx110-r2": wx110_r2,
    "borealis/px10-r4": px10_r4,
    "borealis/bx193-r3": bx193_r3,
    "borealis/wx855-r1": wx855_r1,
    "borealis/bx441-r2": bx441_r2,
    "borealis/bx140-r4": bx140_r4,
    "borealis/hx792-r4": hx792_r4,
    "borealis/tx707-r1": tx707_r1,
    "borealis/bx604-r2": bx604_r2,
    "borealis/ax90-r4": ax90_r4,
    "borealis/hx627-r3": hx627_r3,
    "borealis/tx433-r4": tx433_r4,
    "borealis/bx522-r4": bx522_r4,
    "borealis/px565-r1": px565_r1,
    "borealis/px420-r4": px420_r4,
    "borealis/ax974-r2": ax974_r2,
    "borealis/hx875-r3": hx875_r3,
    "borealis/hx717-r1": hx717_r1,
    "borealis/ax265-r3": ax265_r3,
    "borealis/px358-r1": px358_r1,
    "borealis/ax966-r3": ax966_r3,
    "borealis/bx191-r4": bx191_r4,
    "borealis/wx969-r3": wx969_r3,
    "borealis/hx930-r4": hx930_r4,
    "borealis/hx239-r4": hx239_r4,
    "borealis/ax933-r4": ax933_r4,
    "borealis/wx736-r1": wx736_r1,
    "borealis/ax406-r2": ax406_r2,
    "borealis/ax138-r2": ax138_r2,
    "borealis/hx320-r3": hx320_r3,
    "borealis/px612-r1": px612_r1,
    "borealis/wx964-r3": wx964_r3,
    "borealis/ax998-r1": ax998_r1,
    "borealis/px312-r1": px312_r1,
    "borealis/ax870-r4": ax870_r4,
    "borealis/ax42-r2": ax42_r2,
    "borealis/ax17-r4": ax17_r4,
    "borealis/hx888-r3": hx888_r3,
    "borealis/ax820-r3": ax820_r3,
    "borealis/tx700-r4": tx700_r4,
    "borealis/ax643-r1": ax643_r1,
    "borealis/wx420-r3": wx420_r3,
    "borealis/wx992-r1": wx992_r1,
    "borealis/hx560-r2": hx560_r2,
    "borealis/hx456-r3": hx456_r3,
    "borealis/wx963-r3": wx963_r3,
    "borealis/wx993-r4": wx993_r4,
    "borealis/wx997-r2": wx997_r2,
    "borealis/bx271-r1": bx271_r1,
    "borealis/px409-r3": px409_r3,
    "borealis/wx183-r3": wx183_r3,
    "borealis/wx267-r3": wx267_r3,
    "borealis/px45-r1": px45_r1,
    "borealis/tx152-r2": tx152_r2,
    "borealis/tx105-r3": tx105_r3,
    "borealis/wx11-r2": wx11_r2,
    "borealis/tx261-r4": tx261_r4,
    "borealis/tx282-r3": tx282_r3,
    "borealis/px329-r2": px329_r2,
    "borealis/px369-r1": px369_r1,
    "borealis/px899-r1": px899_r1,
    "borealis/hx866-r3": hx866_r3,
    "borealis/wx76-r1": wx76_r1,
    "borealis/hx315-r3": hx315_r3,
    "borealis/px587-r1": px587_r1,
    "borealis/bx349-r3": bx349_r3,
    "borealis/wx615-r2": wx615_r2,
    "borealis/wx212-r2": wx212_r2,
    "borealis/ax707-r1": ax707_r1,
    "borealis/wx654-r1": wx654_r1,
    "borealis/ax125-r3": ax125_r3,
    "borealis/bx595-r3": bx595_r3,
    "borealis/tx427-r2": tx427_r2,
    "borealis/tx305-r4": tx305_r4,
    "borealis/wx456-r3": wx456_r3,
    "borealis/wx660-r4": wx660_r4,
    "borealis/px837-r1": px837_r1,
    "borealis/hx737-r3": hx737_r3,
    "borealis/bx756-r3": bx756_r3,
    "borealis/ax296-r4": ax296_r4,
    "borealis/wx185-r2": wx185_r2,
    "borealis/hx963-r2": hx963_r2,
    "borealis/bx421-r3": bx421_r3,
    "borealis/bx38-r1": bx38_r1,
    "borealis/hx296-r3": hx296_r3,
    "borealis/hx673-r4": hx673_r4,
    "borealis/hx480-r2": hx480_r2,
    "borealis/wx422-r2": wx422_r2,
    "borealis/px115-r1": px115_r1,
    "borealis/px153-r1": px153_r1,
    "borealis/ax800-r4": ax800_r4,
    "borealis/hx77-r4": hx77_r4,
    "borealis/tx149-r2": tx149_r2,
    "borealis/wx37-r1": wx37_r1,
    "borealis/hx101-r3": hx101_r3,
    "borealis/px380-r2": px380_r2,
    "borealis/wx207-r3": wx207_r3,
    "borealis/wx496-r4": wx496_r4,
    "borealis/bx597-r4": bx597_r4,
    "borealis/tx986-r3": tx986_r3,
    "borealis/ax400-r4": ax400_r4,
    "borealis/wx597-r3": wx597_r3,
    "borealis/hx795-r1": hx795_r1,
    "borealis/bx499-r1": bx499_r1,
    "borealis/hx556-r2": hx556_r2,
    "borealis/hx458-r1": hx458_r1,
    "borealis/ax205-r2": ax205_r2,
    "borealis/px362-r3": px362_r3,
    "borealis/wx512-r4": wx512_r4,
    "borealis/tx990-r4": tx990_r4,
    "borealis/ax408-r4": ax408_r4,
    "borealis/px18-r3": px18_r3,
    "borealis/tx551-r1": tx551_r1,
    "borealis/ax757-r4": ax757_r4,
    "borealis/tx136-r3": tx136_r3,
    "borealis/wx728-r1": wx728_r1,
    "borealis/ax608-r1": ax608_r1,
    "borealis/hx197-r1": hx197_r1,
    "borealis/bx638-r4": bx638_r4,
    "borealis/tx88-r2": tx88_r2,
    "borealis/ax600-r3": ax600_r3,
    "borealis/px930-r1": px930_r1,
    "borealis/bx135-r2": bx135_r2,
    "borealis/px823-r4": px823_r4,
    "borealis/wx653-r2": wx653_r2,
    "borealis/bx621-r1": bx621_r1,
    "borealis/px404-r4": px404_r4,
    "borealis/tx102-r4": tx102_r4,
    "borealis/tx185-r1": tx185_r1,
    "borealis/tx540-r3": tx540_r3,
    "borealis/hx856-r1": hx856_r1,
    "borealis/px473-r4": px473_r4,
    "borealis/bx781-r2": bx781_r2,
    "borealis/ax432-r2": ax432_r2,
    "borealis/hx176-r3": hx176_r3,
    "borealis/px434-r4": px434_r4,
    "borealis/wx423-r4": wx423_r4,
    "borealis/tx531-r4": tx531_r4,
    "borealis/hx486-r1": hx486_r1,
    "borealis/tx91-r3": tx91_r3,
    "borealis/bx414-r4": bx414_r4,
    "borealis/hx107-r1": hx107_r1,
    "borealis/px360-r4": px360_r4,
    "borealis/wx674-r2": wx674_r2,
    "borealis/px555-r2": px555_r2,
    "borealis/hx313-r1": hx313_r1,
    "borealis/wx285-r3": wx285_r3,
    "borealis/bx588-r3": bx588_r3,
    "borealis/bx261-r4": bx261_r4,
    "borealis/hx568-r4": hx568_r4,
    "borealis/ax392-r2": ax392_r2,
    "borealis/wx724-r3": wx724_r3,
    "borealis/bx900-r4": bx900_r4,
    "borealis/px936-r2": px936_r2,
    "borealis/tx129-r1": tx129_r1,
    "borealis/bx491-r4": bx491_r4,
    "borealis/hx660-r2": hx660_r2,
    "borealis/wx849-r3": wx849_r3,
    "borealis/bx816-r2": bx816_r2,
    "borealis/px620-r3": px620_r3,
    "borealis/bx250-r3": bx250_r3,
    "borealis/px835-r3": px835_r3,
    "borealis/wx608-r3": wx608_r3,
    "borealis/bx770-r3": bx770_r3,
    "borealis/ax20-r2": ax20_r2,
    "borealis/bx128-r2": bx128_r2,
    "borealis/ax574-r1": ax574_r1,
    "borealis/tx323-r3": tx323_r3,
    "borealis/bx998-r1": bx998_r1,
    "borealis/ax910-r2": ax910_r2,
    "borealis/px649-r2": px649_r2,
    "borealis/px397-r4": px397_r4,
    "borealis/tx798-r1": tx798_r1,
    "borealis/ax75-r2": ax75_r2,
    "borealis/bx404-r4": bx404_r4,
    "borealis/tx76-r4": tx76_r4,
    "borealis/wx541-r4": wx541_r4,
    "borealis/ax935-r2": ax935_r2,
    "borealis/wx508-r3": wx508_r3,
    "borealis/px810-r2": px810_r2,
    "borealis/tx54-r2": tx54_r2,
    "borealis/px242-r2": px242_r2,
    "borealis/wx980-r4": wx980_r4,
    "borealis/tx801-r3": tx801_r3,
    "borealis/ax989-r4": ax989_r4,
    "borealis/tx111-r2": tx111_r2,
    "borealis/px933-r4": px933_r4,
    "borealis/wx35-r4": wx35_r4,
    "borealis/tx835-r4": tx835_r4,
    "borealis/ax733-r4": ax733_r4,
    "borealis/ax453-r1": ax453_r1,
    "borealis/px519-r1": px519_r1,
    "borealis/bx949-r4": bx949_r4,
    "borealis/wx546-r3": wx546_r3,
    "borealis/hx835-r3": hx835_r3,
    "borealis/wx704-r1": wx704_r1,
    "borealis/ax283-r3": ax283_r3,
    "borealis/wx627-r3": wx627_r3,
    "borealis/ax455-r3": ax455_r3,
    "borealis/wx257-r1": wx257_r1,
    "borealis/bx745-r4": bx745_r4,
    "borealis/ax677-r3": ax677_r3,
    "borealis/tx933-r1": tx933_r1,
    "borealis/hx504-r2": hx504_r2,
    "borealis/ax359-r3": ax359_r3,
    "borealis/px57-r4": px57_r4,
    "borealis/px32-r4": px32_r4,
    "borealis/hx583-r4": hx583_r4,
    "borealis/ax153-r1": ax153_r1,
    "borealis/px662-r4": px662_r4,
    "borealis/ax753-r4": ax753_r4,
    "borealis/tx149-r3": tx149_r3,
    "borealis/hx323-r2": hx323_r2,
    "borealis/ax166-r2": ax166_r2,
    "borealis/px212-r4": px212_r4,
    "borealis/px975-r2": px975_r2,
    "borealis/px677-r2": px677_r2,
    "borealis/tx725-r4": tx725_r4,
    "borealis/bx146-r3": bx146_r3,
    "borealis/px829-r4": px829_r4,
    "borealis/hx435-r3": hx435_r3,
    "borealis/tx168-r4": tx168_r4,
    "borealis/wx193-r2": wx193_r2,
    "borealis/tx775-r1": tx775_r1,
    "borealis/hx870-r2": hx870_r2,
    "borealis/tx525-r1": tx525_r1,
    "borealis/wx200-r3": wx200_r3,
    "borealis/px629-r3": px629_r3,
    "borealis/ax521-r1": ax521_r1,
    "borealis/ax213-r4": ax213_r4,
    "borealis/bx254-r3": bx254_r3,
    "borealis/bx584-r3": bx584_r3,
    "borealis/ax314-r2": ax314_r2,
    "borealis/px686-r2": px686_r2,
    "borealis/hx512-r3": hx512_r3,
    "borealis/ax539-r4": ax539_r4,
    "borealis/px686-r3": px686_r3,
    "borealis/hx890-r3": hx890_r3,
    "borealis/px911-r1": px911_r1,
    "borealis/bx159-r3": bx159_r3,
    "borealis/wx245-r1": wx245_r1,
    "borealis/bx564-r4": bx564_r4,
    "borealis/px864-r2": px864_r2,
    "borealis/wx700-r3": wx700_r3,
    "borealis/hx671-r3": hx671_r3,
    "borealis/hx508-r3": hx508_r3,
    "borealis/hx212-r1": hx212_r1,
    "borealis/bx345-r3": bx345_r3,
    "borealis/px360-r1": px360_r1,
    "borealis/ax92-r2": ax92_r2,
    "borealis/bx728-r1": bx728_r1,
    "borealis/hx142-r4": hx142_r4,
    "borealis/tx951-r2": tx951_r2,
    "borealis/hx796-r2": hx796_r2,
    "borealis/hx716-r1": hx716_r1,
    "borealis/tx588-r3": tx588_r3,
    "borealis/tx524-r4": tx524_r4,
    "borealis/px442-r1": px442_r1,
    "borealis/bx763-r4": bx763_r4,
    "borealis/hx911-r2": hx911_r2,
    "borealis/ax298-r1": ax298_r1,
    "borealis/bx114-r1": bx114_r1,
    "borealis/bx523-r1": bx523_r1,
    "borealis/hx450-r1": hx450_r1,
    "borealis/ax940-r2": ax940_r2,
    "borealis/px179-r1": px179_r1,
    "borealis/tx525-r4": tx525_r4,
    "borealis/tx880-r3": tx880_r3,
    "borealis/px843-r1": px843_r1,
    "borealis/wx498-r1": wx498_r1,
    "borealis/ax701-r1": ax701_r1,
    "borealis/hx385-r2": hx385_r2,
    "borealis/tx970-r3": tx970_r3,
    "borealis/px556-r2": px556_r2,
    "borealis/px604-r4": px604_r4,
    "borealis/px657-r1": px657_r1,
    "borealis/ax160-r2": ax160_r2,
    "borealis/tx952-r2": tx952_r2,
    "borealis/px381-r4": px381_r4,
    "borealis/wx589-r3": wx589_r3,
    "borealis/tx592-r3": tx592_r3,
    "borealis/hx506-r3": hx506_r3,
    "borealis/hx248-r2": hx248_r2,
    "borealis/bx679-r1": bx679_r1,
    "borealis/px260-r3": px260_r3,
}
