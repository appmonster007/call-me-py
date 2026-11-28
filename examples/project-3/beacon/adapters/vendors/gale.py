"""Calibration adapters for Gale sensors.

Each adapter applies the vendor's gain and offset, then clamps the value to the range the
sensor is specified for. Models are looked up by ``"gale/<model>"``.
"""
from __future__ import annotations

from ...core import pipe
from ...models import Reading
from ..helpers import Adapter, bounded, scaled, shifted


def hx119_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.3), lambda r: bounded(r, -29.6, 87.2))


def px974_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, 0.27), lambda r: bounded(r, -42.2, 111.9))


def px708_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.48), lambda r: bounded(r, -26.1, 118.8))


def bx778_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, -0.49), lambda r: bounded(r, -54.2, 109.5))


def hx192_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, -0.48), lambda r: bounded(r, -22.7, 105.1))


def wx10_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, 0.04), lambda r: bounded(r, -55.4, 102.9))


def wx375_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, 0.41), lambda r: bounded(r, -29.0, 116.3))


def ax139_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, 0.49), lambda r: bounded(r, -55.0, 112.4))


def tx142_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, 0.04), lambda r: bounded(r, -55.1, 110.9))


def bx866_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, 0.08), lambda r: bounded(r, -38.0, 80.8))


def wx391_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, 0.18), lambda r: bounded(r, -28.1, 85.3))


def px586_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, -0.34), lambda r: bounded(r, -24.2, 104.7))


def bx916_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0139), lambda r: shifted(r, -0.11), lambda r: bounded(r, -30.4, 111.7))


def wx226_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, -0.07), lambda r: bounded(r, -44.6, 102.3))


def hx285_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, 0.28), lambda r: bounded(r, -22.1, 109.8))


def hx602_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, -0.04), lambda r: bounded(r, -29.5, 114.7))


def bx885_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, 0.59), lambda r: bounded(r, -31.9, 97.8))


def ax680_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, -0.39), lambda r: bounded(r, -57.9, 97.9))


def bx869_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, 0.53), lambda r: bounded(r, -59.5, 86.8))


def px197_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, 0.4), lambda r: bounded(r, -28.7, 116.9))


def wx922_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9973), lambda r: shifted(r, -0.31), lambda r: bounded(r, -52.7, 98.9))


def px7_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.36), lambda r: bounded(r, -40.6, 118.8))


def tx818_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, -0.45), lambda r: bounded(r, -30.2, 112.0))


def hx831_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, 0.18), lambda r: bounded(r, -47.9, 97.0))


def ax744_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, 0.41), lambda r: bounded(r, -34.7, 80.3))


def bx789_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, -0.08), lambda r: bounded(r, -34.9, 94.5))


def hx957_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, 0.16), lambda r: bounded(r, -30.2, 96.2))


def px311_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, -0.54), lambda r: bounded(r, -59.9, 107.2))


def ax693_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.08), lambda r: bounded(r, -20.1, 84.3))


def px355_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, 0.1), lambda r: bounded(r, -31.8, 83.3))


def bx560_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, -0.3), lambda r: bounded(r, -58.5, 88.5))


def px519_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, 0.1), lambda r: bounded(r, -44.1, 81.9))


def ax618_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, 0.42), lambda r: bounded(r, -26.4, 111.4))


def hx367_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, -0.46), lambda r: bounded(r, -30.8, 90.8))


def wx235_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, 0.16), lambda r: bounded(r, -28.6, 115.6))


def tx990_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, 0.17), lambda r: bounded(r, -53.8, 101.7))


def wx38_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, -0.17), lambda r: bounded(r, -28.0, 110.5))


def hx319_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, -0.41), lambda r: bounded(r, -58.0, 84.5))


def bx439_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0006), lambda r: shifted(r, -0.43), lambda r: bounded(r, -57.3, 119.5))


def hx159_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, -0.48), lambda r: bounded(r, -35.1, 101.4))


def hx270_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, 0.22), lambda r: bounded(r, -21.2, 96.2))


def ax942_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, 0.52), lambda r: bounded(r, -53.0, 115.1))


def ax986_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0037), lambda r: shifted(r, -0.29), lambda r: bounded(r, -58.1, 104.3))


def ax730_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0064), lambda r: shifted(r, -0.27), lambda r: bounded(r, -55.1, 92.1))


def tx960_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.07), lambda r: bounded(r, -28.2, 82.5))


def hx402_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, -0.43), lambda r: bounded(r, -43.8, 96.5))


def wx8_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, -0.37), lambda r: bounded(r, -43.6, 95.6))


def wx105_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, -0.37), lambda r: bounded(r, -43.8, 116.8))


def tx55_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9879), lambda r: shifted(r, 0.43), lambda r: bounded(r, -55.7, 96.3))


def bx327_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0084), lambda r: shifted(r, -0.12), lambda r: bounded(r, -37.6, 97.3))


def bx181_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, -0.29), lambda r: bounded(r, -50.6, 105.7))


def wx248_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.32), lambda r: bounded(r, -54.6, 84.8))


def tx174_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, -0.28), lambda r: bounded(r, -32.4, 111.3))


def tx585_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.14), lambda r: bounded(r, -46.7, 84.4))


def wx17_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, -0.41), lambda r: bounded(r, -59.9, 104.8))


def px476_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, -0.12), lambda r: bounded(r, -21.8, 118.3))


def bx869_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, 0.28), lambda r: bounded(r, -47.6, 110.0))


def tx329_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.38), lambda r: bounded(r, -37.7, 92.5))


def px445_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, 0.59), lambda r: bounded(r, -48.2, 112.8))


def ax656_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, -0.43), lambda r: bounded(r, -52.4, 83.3))


def px252_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.39), lambda r: bounded(r, -40.9, 116.1))


def wx894_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, -0.56), lambda r: bounded(r, -53.9, 81.7))


def hx331_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9915), lambda r: shifted(r, -0.13), lambda r: bounded(r, -47.4, 94.8))


def tx252_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, 0.23), lambda r: bounded(r, -50.4, 110.2))


def wx9_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0047), lambda r: shifted(r, 0.09), lambda r: bounded(r, -43.6, 96.3))


def tx705_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, 0.21), lambda r: bounded(r, -28.7, 84.7))


def wx501_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, 0.07), lambda r: bounded(r, -24.6, 104.7))


def ax140_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, 0.49), lambda r: bounded(r, -25.6, 101.2))


def ax552_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, -0.39), lambda r: bounded(r, -27.1, 98.4))


def wx246_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, 0.25), lambda r: bounded(r, -34.2, 114.8))


def bx952_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, 0.19), lambda r: bounded(r, -59.4, 95.5))


def hx772_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, 0.3), lambda r: bounded(r, -46.4, 89.5))


def tx394_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, 0.32), lambda r: bounded(r, -44.7, 107.8))


def bx322_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, -0.08), lambda r: bounded(r, -38.7, 84.8))


def bx668_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.01), lambda r: bounded(r, -39.1, 96.9))


def hx760_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, -0.43), lambda r: bounded(r, -30.1, 86.8))


def tx573_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.29), lambda r: bounded(r, -24.3, 102.5))


def tx604_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, 0.41), lambda r: bounded(r, -52.1, 108.8))


def bx133_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, 0.1), lambda r: bounded(r, -28.4, 98.5))


def tx78_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.49), lambda r: bounded(r, -39.9, 109.4))


def ax437_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, -0.33), lambda r: bounded(r, -24.0, 83.6))


def px889_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, 0.23), lambda r: bounded(r, -44.0, 86.1))


def bx887_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, 0.23), lambda r: bounded(r, -30.4, 106.9))


def tx572_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, -0.23), lambda r: bounded(r, -24.9, 91.2))


def bx749_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, -0.22), lambda r: bounded(r, -23.3, 93.5))


def hx435_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, 0.08), lambda r: bounded(r, -36.2, 89.3))


def tx62_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.15), lambda r: bounded(r, -26.8, 108.3))


def px209_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, 0.35), lambda r: bounded(r, -37.6, 81.1))


def hx774_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, 0.42), lambda r: bounded(r, -44.3, 100.2))


def bx689_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, -0.06), lambda r: bounded(r, -55.1, 104.0))


def ax844_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, -0.31), lambda r: bounded(r, -28.5, 110.9))


def bx494_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, 0.24), lambda r: bounded(r, -31.6, 118.6))


def px349_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, -0.35), lambda r: bounded(r, -20.1, 112.4))


def px262_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, 0.38), lambda r: bounded(r, -59.9, 100.4))


def ax186_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, 0.49), lambda r: bounded(r, -47.7, 117.6))


def wx778_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, -0.58), lambda r: bounded(r, -54.3, 94.6))


def px829_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0021), lambda r: shifted(r, -0.04), lambda r: bounded(r, -46.6, 94.6))


def wx705_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9928), lambda r: shifted(r, 0.53), lambda r: bounded(r, -36.7, 82.8))


def px9_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, -0.28), lambda r: bounded(r, -40.7, 116.4))


def ax306_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, 0.53), lambda r: bounded(r, -26.4, 102.7))


def px578_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, -0.46), lambda r: bounded(r, -50.8, 85.7))


def ax85_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, -0.59), lambda r: bounded(r, -53.7, 97.3))


def hx562_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, -0.16), lambda r: bounded(r, -53.7, 94.3))


def bx701_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, 0.58), lambda r: bounded(r, -48.6, 116.9))


def hx452_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, -0.22), lambda r: bounded(r, -24.8, 108.2))


def px10_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, 0.52), lambda r: bounded(r, -49.1, 100.7))


def ax429_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0047), lambda r: shifted(r, -0.53), lambda r: bounded(r, -49.1, 91.6))


def bx187_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, 0.04), lambda r: bounded(r, -47.7, 92.4))


def wx862_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, -0.2), lambda r: bounded(r, -37.1, 88.4))


def tx795_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.01), lambda r: bounded(r, -51.8, 111.1))


def px893_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, 0.02), lambda r: bounded(r, -20.3, 84.5))


def px346_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, -0.28), lambda r: bounded(r, -27.2, 97.0))


def hx279_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, 0.17), lambda r: bounded(r, -28.7, 93.0))


def wx722_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, 0.54), lambda r: bounded(r, -53.7, 117.4))


def wx180_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9933), lambda r: shifted(r, -0.15), lambda r: bounded(r, -55.3, 110.8))


def bx80_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.01), lambda r: bounded(r, -35.1, 117.2))


def ax27_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, -0.08), lambda r: bounded(r, -39.3, 102.6))


def hx274_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, 0.16), lambda r: bounded(r, -24.0, 103.9))


def bx784_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, -0.46), lambda r: bounded(r, -38.7, 86.7))


def wx660_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, -0.29), lambda r: bounded(r, -57.2, 94.2))


def px686_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.14), lambda r: bounded(r, -28.0, 83.4))


def px676_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, -0.42), lambda r: bounded(r, -22.7, 99.6))


def wx888_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, 0.03), lambda r: bounded(r, -30.7, 118.4))


def bx282_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, 0.34), lambda r: bounded(r, -29.0, 100.1))


def tx211_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, 0.55), lambda r: bounded(r, -21.6, 103.1))


def bx689_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, 0.22), lambda r: bounded(r, -34.9, 88.8))


def bx602_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, 0.23), lambda r: bounded(r, -56.1, 114.8))


def hx556_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.43), lambda r: bounded(r, -40.3, 87.5))


def hx976_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, -0.39), lambda r: bounded(r, -35.7, 80.0))


def hx89_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, 0.08), lambda r: bounded(r, -48.0, 117.8))


def wx660_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, -0.27), lambda r: bounded(r, -59.3, 103.1))


def px315_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, -0.55), lambda r: bounded(r, -23.6, 113.2))


def wx729_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, -0.57), lambda r: bounded(r, -34.2, 118.3))


def ax823_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, 0.29), lambda r: bounded(r, -53.0, 101.3))


def bx166_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, 0.01), lambda r: bounded(r, -25.5, 101.3))


def bx312_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, 0.42), lambda r: bounded(r, -48.7, 89.7))


def bx409_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, 0.01), lambda r: bounded(r, -22.0, 82.7))


def ax876_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, -0.16), lambda r: bounded(r, -46.9, 107.5))


def px798_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, -0.31), lambda r: bounded(r, -43.3, 87.8))


def ax902_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, 0.36), lambda r: bounded(r, -30.3, 95.2))


def hx562_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.44), lambda r: bounded(r, -35.8, 116.1))


def bx297_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, -0.54), lambda r: bounded(r, -47.2, 93.8))


def tx559_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, 0.3), lambda r: bounded(r, -58.3, 84.2))


def hx186_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, 0.43), lambda r: bounded(r, -48.4, 99.8))


def wx602_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, 0.29), lambda r: bounded(r, -42.3, 99.7))


def hx66_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0047), lambda r: shifted(r, 0.08), lambda r: bounded(r, -47.3, 112.2))


def hx41_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0038), lambda r: shifted(r, 0.4), lambda r: bounded(r, -38.9, 111.4))


def bx659_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, -0.42), lambda r: bounded(r, -54.8, 104.8))


def bx23_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, -0.37), lambda r: bounded(r, -41.6, 107.9))


def wx654_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, 0.41), lambda r: bounded(r, -51.9, 108.2))


def hx753_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, 0.37), lambda r: bounded(r, -51.9, 102.5))


def ax654_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, 0.42), lambda r: bounded(r, -52.4, 111.7))


def wx672_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0135), lambda r: shifted(r, 0.2), lambda r: bounded(r, -36.3, 117.5))


def px752_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, -0.06), lambda r: bounded(r, -58.1, 94.1))


def hx172_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, -0.16), lambda r: bounded(r, -51.6, 106.2))


def hx570_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9991), lambda r: shifted(r, -0.54), lambda r: bounded(r, -39.9, 106.8))


def tx230_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, 0.27), lambda r: bounded(r, -26.2, 97.2))


def tx145_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, -0.42), lambda r: bounded(r, -22.2, 115.5))


def bx302_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, -0.52), lambda r: bounded(r, -31.9, 82.2))


def tx304_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, -0.49), lambda r: bounded(r, -20.9, 92.8))


def hx807_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, 0.26), lambda r: bounded(r, -48.3, 96.9))


def hx112_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, 0.46), lambda r: bounded(r, -52.5, 111.0))


def ax942_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, 0.42), lambda r: bounded(r, -44.1, 113.3))


def bx743_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9915), lambda r: shifted(r, -0.41), lambda r: bounded(r, -36.1, 92.7))


def bx73_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, -0.22), lambda r: bounded(r, -34.5, 98.7))


def ax493_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, 0.08), lambda r: bounded(r, -33.6, 109.6))


def px94_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, 0.23), lambda r: bounded(r, -34.7, 116.0))


def px992_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, 0.08), lambda r: bounded(r, -37.5, 96.4))


def bx877_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, -0.03), lambda r: bounded(r, -47.3, 100.7))


def bx829_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, 0.23), lambda r: bounded(r, -22.5, 97.1))


def tx69_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9909), lambda r: shifted(r, -0.43), lambda r: bounded(r, -39.9, 97.8))


def ax539_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.01), lambda r: bounded(r, -50.4, 104.5))


def bx602_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, -0.18), lambda r: bounded(r, -49.7, 90.0))


def ax373_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, -0.09), lambda r: bounded(r, -53.1, 114.7))


def wx196_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, -0.17), lambda r: bounded(r, -41.9, 105.7))


def wx953_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, 0.32), lambda r: bounded(r, -44.2, 101.9))


def wx657_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, 0.24), lambda r: bounded(r, -33.1, 96.5))


def wx224_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, 0.5), lambda r: bounded(r, -52.8, 88.9))


def bx841_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, 0.47), lambda r: bounded(r, -47.0, 101.8))


def bx829_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.44), lambda r: bounded(r, -37.5, 83.3))


def wx699_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, 0.34), lambda r: bounded(r, -41.3, 103.1))


def wx41_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, -0.5), lambda r: bounded(r, -43.8, 111.4))


def ax577_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, 0.49), lambda r: bounded(r, -44.8, 118.5))


def tx299_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9984), lambda r: shifted(r, -0.27), lambda r: bounded(r, -55.2, 84.2))


def tx448_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, 0.37), lambda r: bounded(r, -24.4, 110.5))


def bx522_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, 0.56), lambda r: bounded(r, -28.5, 99.7))


def hx145_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, 0.5), lambda r: bounded(r, -35.4, 83.7))


def hx620_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, 0.02), lambda r: bounded(r, -21.4, 109.3))


def tx117_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, -0.25), lambda r: bounded(r, -33.4, 99.8))


def tx90_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, 0.31), lambda r: bounded(r, -42.0, 111.9))


def hx379_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, 0.05), lambda r: bounded(r, -44.9, 106.1))


def tx430_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, 0.58), lambda r: bounded(r, -35.8, 83.1))


def ax886_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9869), lambda r: shifted(r, -0.32), lambda r: bounded(r, -38.8, 101.3))


def px178_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, -0.19), lambda r: bounded(r, -23.2, 116.5))


def wx43_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, -0.12), lambda r: bounded(r, -27.6, 83.8))


def bx456_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, 0.01), lambda r: bounded(r, -52.3, 103.2))


def bx732_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, -0.31), lambda r: bounded(r, -39.9, 101.7))


def hx898_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, 0.57), lambda r: bounded(r, -38.4, 103.5))


def wx859_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, 0.07), lambda r: bounded(r, -32.5, 89.7))


def wx264_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, -0.09), lambda r: bounded(r, -57.7, 105.5))


def wx429_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, 0.04), lambda r: bounded(r, -49.3, 117.9))


def tx50_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, 0.18), lambda r: bounded(r, -41.1, 115.8))


def ax627_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, 0.42), lambda r: bounded(r, -41.7, 100.6))


def wx824_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, 0.08), lambda r: bounded(r, -34.8, 114.8))


def hx289_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, 0.04), lambda r: bounded(r, -27.3, 113.4))


def bx675_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.03), lambda r: bounded(r, -56.5, 103.6))


def wx807_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, 0.17), lambda r: bounded(r, -27.5, 89.3))


def px284_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, 0.29), lambda r: bounded(r, -43.1, 110.4))


def tx931_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, 0.27), lambda r: bounded(r, -27.0, 85.8))


def ax507_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, 0.47), lambda r: bounded(r, -26.7, 117.8))


def hx943_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, -0.49), lambda r: bounded(r, -59.0, 92.6))


def hx957_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, -0.45), lambda r: bounded(r, -55.6, 82.6))


def wx237_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, -0.53), lambda r: bounded(r, -51.4, 97.8))


def px792_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, -0.29), lambda r: bounded(r, -23.8, 87.3))


def ax908_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, 0.58), lambda r: bounded(r, -54.1, 115.8))


def hx956_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.27), lambda r: bounded(r, -30.0, 110.9))


def wx137_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, 0.55), lambda r: bounded(r, -27.3, 103.0))


def px459_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, -0.09), lambda r: bounded(r, -48.0, 98.8))


def wx296_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, -0.52), lambda r: bounded(r, -49.6, 115.3))


def tx695_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, -0.23), lambda r: bounded(r, -40.6, 112.1))


def bx667_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, -0.08), lambda r: bounded(r, -53.7, 80.9))


def hx952_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.17), lambda r: bounded(r, -38.6, 104.0))


def tx388_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.24), lambda r: bounded(r, -57.7, 119.0))


def hx106_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, 0.23), lambda r: bounded(r, -34.9, 84.8))


def hx188_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, -0.37), lambda r: bounded(r, -30.9, 86.8))


def hx227_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, -0.0), lambda r: bounded(r, -33.1, 109.2))


def hx505_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0064), lambda r: shifted(r, 0.6), lambda r: bounded(r, -21.9, 111.3))


def bx909_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, 0.53), lambda r: bounded(r, -46.0, 113.6))


def bx327_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.05), lambda r: bounded(r, -50.7, 100.7))


def ax287_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, -0.18), lambda r: bounded(r, -20.5, 84.6))


def ax597_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, -0.06), lambda r: bounded(r, -25.9, 101.8))


def bx593_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, 0.32), lambda r: bounded(r, -31.3, 87.2))


def wx835_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, 0.54), lambda r: bounded(r, -43.9, 112.0))


def ax689_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, -0.23), lambda r: bounded(r, -58.2, 111.7))


def px784_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, 0.45), lambda r: bounded(r, -41.4, 82.6))


def hx415_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, -0.09), lambda r: bounded(r, -56.6, 85.8))


def hx867_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, -0.34), lambda r: bounded(r, -42.8, 80.0))


def hx86_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, 0.05), lambda r: bounded(r, -44.7, 105.0))


def px394_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0042), lambda r: shifted(r, -0.14), lambda r: bounded(r, -35.4, 97.4))


def ax977_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, 0.48), lambda r: bounded(r, -28.9, 96.0))


def wx829_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, -0.42), lambda r: bounded(r, -42.0, 108.0))


def bx944_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, -0.1), lambda r: bounded(r, -25.4, 90.9))


def bx606_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, 0.3), lambda r: bounded(r, -55.2, 95.2))


def ax51_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, -0.59), lambda r: bounded(r, -47.7, 120.0))


def tx657_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0139), lambda r: shifted(r, 0.5), lambda r: bounded(r, -33.7, 109.8))


def bx472_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, 0.48), lambda r: bounded(r, -57.9, 88.2))


def px113_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, 0.35), lambda r: bounded(r, -32.3, 81.8))


def ax710_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, -0.38), lambda r: bounded(r, -50.9, 94.4))


def tx752_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, 0.11), lambda r: bounded(r, -37.7, 114.4))


def ax906_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, -0.59), lambda r: bounded(r, -27.8, 97.7))


def tx658_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9995), lambda r: shifted(r, 0.12), lambda r: bounded(r, -23.2, 90.9))


def ax85_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, 0.25), lambda r: bounded(r, -50.7, 115.8))


def tx848_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, 0.5), lambda r: bounded(r, -21.9, 116.2))


def hx754_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, -0.46), lambda r: bounded(r, -54.4, 86.3))


def wx82_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, -0.59), lambda r: bounded(r, -50.2, 97.8))


def hx137_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, -0.5), lambda r: bounded(r, -50.3, 81.4))


def tx580_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.05), lambda r: bounded(r, -48.0, 116.8))


def hx658_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, 0.49), lambda r: bounded(r, -35.9, 110.8))


def px706_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, -0.47), lambda r: bounded(r, -25.8, 116.3))


def ax287_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, -0.23), lambda r: bounded(r, -57.7, 93.0))


def ax837_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, -0.46), lambda r: bounded(r, -50.5, 82.1))


def ax561_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, 0.18), lambda r: bounded(r, -54.4, 118.6))


def px698_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, -0.27), lambda r: bounded(r, -44.0, 89.8))


def px550_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9878), lambda r: shifted(r, -0.26), lambda r: bounded(r, -54.4, 108.8))


def hx593_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, -0.56), lambda r: bounded(r, -40.0, 118.2))


def ax430_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9897), lambda r: shifted(r, -0.44), lambda r: bounded(r, -45.7, 85.1))


def px397_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, -0.33), lambda r: bounded(r, -57.0, 105.8))


def ax575_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, 0.07), lambda r: bounded(r, -20.4, 114.5))


def tx729_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, -0.36), lambda r: bounded(r, -37.2, 112.1))


def wx987_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, 0.25), lambda r: bounded(r, -50.7, 94.1))


def ax570_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, -0.43), lambda r: bounded(r, -22.7, 112.9))


def hx805_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.007), lambda r: shifted(r, 0.55), lambda r: bounded(r, -44.0, 114.5))


def wx458_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, -0.05), lambda r: bounded(r, -33.1, 103.2))


def hx239_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, -0.2), lambda r: bounded(r, -44.4, 102.8))


def tx699_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, -0.06), lambda r: bounded(r, -26.4, 119.2))


def bx963_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, -0.03), lambda r: bounded(r, -57.5, 101.5))


def ax182_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, -0.52), lambda r: bounded(r, -23.5, 93.4))


def ax630_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, 0.32), lambda r: bounded(r, -39.4, 97.4))


def ax421_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, 0.3), lambda r: bounded(r, -21.0, 83.3))


def px132_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.35), lambda r: bounded(r, -53.6, 101.9))


def ax574_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, -0.5), lambda r: bounded(r, -41.9, 101.3))


def bx191_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, 0.42), lambda r: bounded(r, -52.0, 117.4))


def px187_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9973), lambda r: shifted(r, -0.24), lambda r: bounded(r, -38.5, 90.6))


def tx485_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, 0.47), lambda r: bounded(r, -24.8, 118.3))


def hx259_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.06), lambda r: bounded(r, -60.0, 92.6))


def hx560_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, 0.37), lambda r: bounded(r, -48.8, 83.6))


def hx263_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, -0.5), lambda r: bounded(r, -53.8, 107.3))


def hx726_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, -0.49), lambda r: bounded(r, -24.9, 84.0))


def wx211_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0032), lambda r: shifted(r, 0.42), lambda r: bounded(r, -20.3, 94.8))


def wx900_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, -0.59), lambda r: bounded(r, -38.2, 111.8))


def bx28_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, -0.42), lambda r: bounded(r, -31.7, 108.4))


def ax986_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, -0.1), lambda r: bounded(r, -59.4, 96.6))


def ax670_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, 0.59), lambda r: bounded(r, -25.7, 82.1))


def tx865_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, 0.39), lambda r: bounded(r, -31.1, 88.7))


def hx263_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, 0.11), lambda r: bounded(r, -48.2, 104.5))


def hx299_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, -0.17), lambda r: bounded(r, -43.3, 109.0))


def hx879_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, 0.24), lambda r: bounded(r, -43.4, 93.8))


def px727_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9984), lambda r: shifted(r, -0.55), lambda r: bounded(r, -50.0, 119.8))


def wx512_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, 0.18), lambda r: bounded(r, -52.3, 119.2))


def px803_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.55), lambda r: bounded(r, -59.8, 118.6))


def ax626_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, 0.27), lambda r: bounded(r, -46.0, 97.9))


def hx291_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, 0.12), lambda r: bounded(r, -23.5, 117.8))


def wx827_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, -0.35), lambda r: bounded(r, -41.4, 81.3))


def ax86_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, -0.04), lambda r: bounded(r, -28.5, 92.6))


def px356_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.41), lambda r: bounded(r, -33.1, 117.8))


def hx4_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, -0.39), lambda r: bounded(r, -59.2, 92.0))


def ax936_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, -0.5), lambda r: bounded(r, -20.9, 116.9))


def px576_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, 0.53), lambda r: bounded(r, -40.4, 111.0))


def ax234_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, -0.51), lambda r: bounded(r, -33.5, 112.7))


def px673_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, 0.58), lambda r: bounded(r, -33.1, 105.6))


def px841_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, -0.14), lambda r: bounded(r, -60.0, 117.7))


def tx839_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, 0.03), lambda r: bounded(r, -43.5, 107.9))


def px226_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, 0.35), lambda r: bounded(r, -56.0, 95.8))


def tx314_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, 0.02), lambda r: bounded(r, -53.9, 85.7))


def bx575_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.24), lambda r: bounded(r, -44.6, 110.3))


def px180_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, -0.51), lambda r: bounded(r, -41.1, 83.5))


def wx309_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, 0.08), lambda r: bounded(r, -50.2, 118.1))


def px725_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, -0.09), lambda r: bounded(r, -29.9, 100.9))


def tx825_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, -0.59), lambda r: bounded(r, -42.9, 103.8))


def bx955_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, -0.24), lambda r: bounded(r, -25.7, 86.2))


def wx86_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, -0.01), lambda r: bounded(r, -36.7, 118.4))


def tx161_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, 0.33), lambda r: bounded(r, -47.5, 98.0))


def px632_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, -0.23), lambda r: bounded(r, -32.5, 103.8))


def bx48_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, 0.14), lambda r: bounded(r, -34.4, 109.2))


def wx919_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0024), lambda r: shifted(r, -0.57), lambda r: bounded(r, -49.4, 87.7))


def px507_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, 0.57), lambda r: bounded(r, -41.8, 119.5))


def ax58_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, -0.11), lambda r: bounded(r, -47.1, 98.1))


def hx835_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, -0.35), lambda r: bounded(r, -50.9, 101.2))


def wx714_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, 0.59), lambda r: bounded(r, -39.8, 104.2))


def hx965_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, 0.43), lambda r: bounded(r, -56.0, 118.7))


def px453_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, -0.08), lambda r: bounded(r, -46.3, 94.2))


def hx251_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, 0.05), lambda r: bounded(r, -39.6, 112.2))


def wx837_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, -0.14), lambda r: bounded(r, -28.4, 95.8))


def px435_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, -0.24), lambda r: bounded(r, -59.6, 109.5))


def hx126_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, 0.55), lambda r: bounded(r, -50.7, 114.0))


def px253_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, -0.4), lambda r: bounded(r, -34.1, 112.8))


def px376_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, 0.33), lambda r: bounded(r, -48.5, 111.1))


def bx7_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, 0.42), lambda r: bounded(r, -39.3, 93.1))


def ax974_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, -0.04), lambda r: bounded(r, -26.6, 107.4))


def hx726_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, -0.06), lambda r: bounded(r, -21.9, 109.2))


def ax704_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, 0.52), lambda r: bounded(r, -34.1, 100.7))


def tx273_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, 0.19), lambda r: bounded(r, -20.3, 111.8))


def ax71_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9856), lambda r: shifted(r, -0.1), lambda r: bounded(r, -24.2, 99.0))


def wx763_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, -0.38), lambda r: bounded(r, -48.5, 112.8))


def wx489_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, -0.57), lambda r: bounded(r, -37.6, 118.4))


def px715_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, 0.24), lambda r: bounded(r, -59.9, 90.2))


def bx668_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, 0.24), lambda r: bounded(r, -31.1, 106.9))


def ax592_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, -0.48), lambda r: bounded(r, -27.2, 100.9))


def wx631_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, 0.39), lambda r: bounded(r, -52.1, 109.4))


def px154_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, -0.27), lambda r: bounded(r, -46.2, 95.7))


def hx141_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, -0.45), lambda r: bounded(r, -36.9, 81.7))


def wx2_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, 0.52), lambda r: bounded(r, -23.3, 81.9))


def px192_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, 0.05), lambda r: bounded(r, -38.7, 106.6))


def wx760_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, -0.57), lambda r: bounded(r, -36.3, 87.2))


def wx252_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, 0.44), lambda r: bounded(r, -25.0, 86.6))


def bx445_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, -0.33), lambda r: bounded(r, -59.7, 112.6))


def ax607_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.985), lambda r: shifted(r, -0.06), lambda r: bounded(r, -30.9, 110.5))


def bx114_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.01), lambda r: bounded(r, -20.1, 88.3))


def px264_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9995), lambda r: shifted(r, 0.08), lambda r: bounded(r, -26.2, 103.3))


def bx352_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, -0.08), lambda r: bounded(r, -58.1, 91.1))


def wx443_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.26), lambda r: bounded(r, -46.4, 107.8))


def px892_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.09), lambda r: bounded(r, -43.8, 104.9))


def hx557_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.14), lambda r: bounded(r, -21.4, 116.4))


def hx727_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, 0.16), lambda r: bounded(r, -46.6, 89.7))


def px839_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, -0.49), lambda r: bounded(r, -41.9, 97.4))


def wx540_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, 0.1), lambda r: bounded(r, -45.6, 102.2))


def bx638_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0122), lambda r: shifted(r, 0.31), lambda r: bounded(r, -34.2, 92.0))


def px82_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, -0.54), lambda r: bounded(r, -43.9, 119.8))


def ax859_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, -0.16), lambda r: bounded(r, -36.6, 106.9))


def ax411_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.985), lambda r: shifted(r, 0.36), lambda r: bounded(r, -23.8, 101.2))


def bx862_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.23), lambda r: bounded(r, -30.0, 83.3))


def px264_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, 0.34), lambda r: bounded(r, -37.2, 84.4))


def tx324_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0082), lambda r: shifted(r, -0.46), lambda r: bounded(r, -25.1, 99.0))


def ax108_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, 0.51), lambda r: bounded(r, -24.1, 117.3))


def wx320_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, 0.46), lambda r: bounded(r, -51.9, 101.6))


def hx447_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, -0.24), lambda r: bounded(r, -49.6, 108.2))


def hx475_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, -0.41), lambda r: bounded(r, -51.3, 110.1))


def px580_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0096), lambda r: shifted(r, 0.25), lambda r: bounded(r, -21.3, 90.9))


def bx240_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, -0.3), lambda r: bounded(r, -57.3, 93.9))


def tx586_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, 0.34), lambda r: bounded(r, -31.7, 115.7))


def bx842_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, 0.51), lambda r: bounded(r, -36.0, 101.0))


def px442_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, -0.22), lambda r: bounded(r, -53.1, 85.4))


def tx428_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, 0.17), lambda r: bounded(r, -52.1, 99.9))


def bx784_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, 0.44), lambda r: bounded(r, -37.0, 86.2))


def ax997_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9893), lambda r: shifted(r, -0.23), lambda r: bounded(r, -58.0, 103.8))


def px479_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, 0.52), lambda r: bounded(r, -52.8, 105.0))


def bx530_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, 0.08), lambda r: bounded(r, -50.5, 92.2))


def px208_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, 0.29), lambda r: bounded(r, -55.2, 102.4))


def tx928_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, 0.19), lambda r: bounded(r, -46.4, 86.0))


def wx137_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, 0.22), lambda r: bounded(r, -47.4, 112.4))


def wx996_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, 0.24), lambda r: bounded(r, -24.1, 87.1))


def ax786_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9965), lambda r: shifted(r, 0.3), lambda r: bounded(r, -20.7, 82.8))


def wx891_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, -0.51), lambda r: bounded(r, -26.4, 108.4))


def tx766_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, 0.29), lambda r: bounded(r, -33.0, 106.5))


def tx271_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, -0.2), lambda r: bounded(r, -51.3, 84.6))


def px512_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, -0.03), lambda r: bounded(r, -22.8, 84.8))


def px578_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9931), lambda r: shifted(r, 0.02), lambda r: bounded(r, -32.4, 106.5))


def tx662_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, -0.33), lambda r: bounded(r, -27.8, 85.8))


def wx232_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9851), lambda r: shifted(r, 0.43), lambda r: bounded(r, -47.8, 117.9))


def bx425_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, -0.47), lambda r: bounded(r, -32.2, 87.2))


def px634_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, 0.59), lambda r: bounded(r, -34.0, 116.6))


def hx831_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, 0.34), lambda r: bounded(r, -33.4, 107.8))


def tx365_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, -0.05), lambda r: bounded(r, -27.4, 84.2))


def tx9_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, 0.57), lambda r: bounded(r, -25.5, 95.6))


def bx68_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, -0.13), lambda r: bounded(r, -28.1, 85.0))


def hx799_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.51), lambda r: bounded(r, -30.8, 119.8))


def px304_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9931), lambda r: shifted(r, -0.33), lambda r: bounded(r, -39.1, 82.6))


def bx865_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, -0.09), lambda r: bounded(r, -47.7, 97.7))


def bx114_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, -0.24), lambda r: bounded(r, -36.3, 113.9))


def wx691_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, 0.2), lambda r: bounded(r, -29.9, 81.3))


def wx183_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, 0.15), lambda r: bounded(r, -33.9, 106.3))


def ax869_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.013), lambda r: shifted(r, -0.36), lambda r: bounded(r, -23.5, 89.1))


def hx525_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, 0.22), lambda r: bounded(r, -39.5, 80.5))


def ax843_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, 0.47), lambda r: bounded(r, -33.1, 90.1))


def px575_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.22), lambda r: bounded(r, -34.4, 117.7))


def ax518_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, 0.11), lambda r: bounded(r, -37.9, 84.3))


def bx673_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.1), lambda r: bounded(r, -24.5, 105.9))


def ax751_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0027), lambda r: shifted(r, 0.29), lambda r: bounded(r, -38.1, 99.9))


def px926_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, -0.19), lambda r: bounded(r, -50.6, 98.5))


def hx778_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, 0.35), lambda r: bounded(r, -21.4, 80.6))


def ax16_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.11), lambda r: bounded(r, -43.8, 118.2))


def hx57_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, 0.34), lambda r: bounded(r, -37.0, 104.1))


def tx846_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, -0.16), lambda r: bounded(r, -51.1, 89.4))


def px603_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, -0.07), lambda r: bounded(r, -36.4, 81.2))


def px515_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, -0.31), lambda r: bounded(r, -31.2, 102.4))


def tx11_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, 0.41), lambda r: bounded(r, -39.0, 103.2))


def wx146_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, 0.28), lambda r: bounded(r, -27.4, 90.1))


def tx307_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.39), lambda r: bounded(r, -53.3, 104.9))


def tx210_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, 0.17), lambda r: bounded(r, -40.1, 109.0))


def ax508_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, 0.18), lambda r: bounded(r, -26.1, 85.4))


def tx310_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, -0.6), lambda r: bounded(r, -26.5, 96.1))


def hx341_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, -0.16), lambda r: bounded(r, -39.3, 94.8))


def bx757_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, 0.15), lambda r: bounded(r, -35.1, 117.5))


def ax442_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, -0.09), lambda r: bounded(r, -53.7, 110.8))


def px555_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, -0.42), lambda r: bounded(r, -52.7, 98.7))


def ax195_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, 0.15), lambda r: bounded(r, -50.9, 94.3))


def tx761_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, 0.3), lambda r: bounded(r, -42.3, 95.5))


def bx34_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, 0.55), lambda r: bounded(r, -43.9, 106.7))


def wx72_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, 0.42), lambda r: bounded(r, -54.5, 94.5))


def wx97_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, 0.6), lambda r: bounded(r, -33.6, 89.3))


def bx842_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, -0.12), lambda r: bounded(r, -51.6, 99.6))


def wx167_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9881), lambda r: shifted(r, -0.57), lambda r: bounded(r, -40.8, 88.3))


def px558_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, -0.03), lambda r: bounded(r, -42.7, 80.6))


def wx80_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9973), lambda r: shifted(r, 0.44), lambda r: bounded(r, -51.0, 87.9))


def bx661_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, 0.59), lambda r: bounded(r, -20.0, 99.6))


def bx391_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, -0.3), lambda r: bounded(r, -58.6, 110.2))


def ax866_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, -0.56), lambda r: bounded(r, -43.2, 112.2))


def bx569_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, 0.09), lambda r: bounded(r, -25.7, 109.8))


def wx673_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, -0.3), lambda r: bounded(r, -42.3, 113.5))


def wx761_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.015), lambda r: shifted(r, 0.29), lambda r: bounded(r, -59.8, 85.6))


def hx348_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, 0.31), lambda r: bounded(r, -51.1, 93.4))


def ax261_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, 0.23), lambda r: bounded(r, -49.6, 92.5))


def hx946_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, -0.05), lambda r: bounded(r, -56.5, 94.4))


def ax111_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9931), lambda r: shifted(r, -0.02), lambda r: bounded(r, -46.4, 94.9))


def ax385_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, 0.18), lambda r: bounded(r, -26.3, 92.6))


def wx390_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, 0.48), lambda r: bounded(r, -37.0, 80.5))


def px757_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, -0.06), lambda r: bounded(r, -39.8, 104.4))


def wx641_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, 0.39), lambda r: bounded(r, -34.0, 96.9))


def tx474_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, -0.29), lambda r: bounded(r, -40.4, 107.5))


def tx344_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, 0.44), lambda r: bounded(r, -28.8, 87.4))


def hx602_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, -0.43), lambda r: bounded(r, -21.3, 107.5))


def hx714_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, 0.17), lambda r: bounded(r, -47.1, 102.6))


def hx577_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, 0.44), lambda r: bounded(r, -55.8, 118.0))


def tx124_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, -0.57), lambda r: bounded(r, -20.5, 101.0))


def tx95_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, 0.57), lambda r: bounded(r, -58.3, 119.9))


def tx15_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, -0.53), lambda r: bounded(r, -44.2, 97.4))


def px14_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, 0.23), lambda r: bounded(r, -54.2, 100.4))


def bx875_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0144), lambda r: shifted(r, -0.13), lambda r: bounded(r, -42.9, 113.1))


def px556_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, 0.09), lambda r: bounded(r, -43.3, 106.6))


def tx106_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, 0.46), lambda r: bounded(r, -27.6, 99.4))


def ax934_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, 0.54), lambda r: bounded(r, -32.0, 114.9))


def wx712_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, 0.14), lambda r: bounded(r, -43.1, 105.1))


def ax222_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, 0.15), lambda r: bounded(r, -31.6, 100.0))


def bx443_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, -0.27), lambda r: bounded(r, -33.0, 107.1))


def px411_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, -0.25), lambda r: bounded(r, -53.8, 109.2))


def px843_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, 0.17), lambda r: bounded(r, -40.8, 119.2))


def wx550_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.19), lambda r: bounded(r, -31.6, 107.1))


def hx44_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, 0.04), lambda r: bounded(r, -32.0, 110.8))


def wx474_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, -0.51), lambda r: bounded(r, -46.5, 82.0))


def bx947_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, 0.43), lambda r: bounded(r, -56.6, 81.7))


def ax540_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, -0.03), lambda r: bounded(r, -30.2, 104.9))


def wx296_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, -0.55), lambda r: bounded(r, -45.7, 81.7))


def ax590_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, -0.56), lambda r: bounded(r, -21.1, 116.2))


def ax854_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, 0.1), lambda r: bounded(r, -47.5, 105.7))


def px448_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, -0.2), lambda r: bounded(r, -44.5, 112.7))


def ax157_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9984), lambda r: shifted(r, 0.15), lambda r: bounded(r, -52.2, 114.9))


def tx968_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, 0.13), lambda r: bounded(r, -55.2, 80.7))


def bx723_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0066), lambda r: shifted(r, -0.44), lambda r: bounded(r, -39.1, 105.4))


def px600_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, 0.16), lambda r: bounded(r, -39.5, 117.4))


def bx139_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.4), lambda r: bounded(r, -43.0, 115.8))


def hx927_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, -0.09), lambda r: bounded(r, -27.5, 80.2))


def hx143_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9928), lambda r: shifted(r, 0.26), lambda r: bounded(r, -40.7, 84.0))


def bx764_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, 0.43), lambda r: bounded(r, -26.6, 91.5))


def px367_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, 0.3), lambda r: bounded(r, -31.5, 82.7))


def hx281_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, 0.1), lambda r: bounded(r, -25.1, 106.9))


def ax555_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9994), lambda r: shifted(r, 0.09), lambda r: bounded(r, -27.9, 119.9))


def wx885_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9994), lambda r: shifted(r, -0.52), lambda r: bounded(r, -49.1, 87.0))


def hx406_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, -0.59), lambda r: bounded(r, -59.5, 97.9))


def px973_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, 0.11), lambda r: bounded(r, -22.5, 104.2))


def hx743_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, -0.07), lambda r: bounded(r, -50.5, 103.1))


def wx482_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, -0.47), lambda r: bounded(r, -35.5, 115.6))


def bx217_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, 0.52), lambda r: bounded(r, -50.5, 111.7))


def hx789_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, -0.37), lambda r: bounded(r, -41.8, 115.5))


def tx202_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, 0.09), lambda r: bounded(r, -21.9, 119.8))


def wx153_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, 0.34), lambda r: bounded(r, -28.1, 85.5))


def hx339_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, -0.38), lambda r: bounded(r, -51.3, 89.6))


def ax766_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, -0.36), lambda r: bounded(r, -28.6, 113.5))


def ax8_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, 0.59), lambda r: bounded(r, -41.5, 116.9))


def hx959_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0135), lambda r: shifted(r, 0.02), lambda r: bounded(r, -42.0, 113.1))


def wx256_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, -0.16), lambda r: bounded(r, -55.5, 95.6))


def px380_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, 0.54), lambda r: bounded(r, -51.7, 119.0))


def hx607_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0046), lambda r: shifted(r, 0.0), lambda r: bounded(r, -59.2, 116.5))


def tx3_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, -0.15), lambda r: bounded(r, -49.2, 86.9))


def ax424_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, 0.36), lambda r: bounded(r, -48.0, 113.2))


def px532_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, -0.15), lambda r: bounded(r, -25.8, 110.0))


def px526_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, 0.1), lambda r: bounded(r, -50.8, 94.6))


def bx559_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0113), lambda r: shifted(r, -0.01), lambda r: bounded(r, -28.4, 115.0))


def wx566_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, -0.34), lambda r: bounded(r, -31.2, 99.7))


def bx319_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.57), lambda r: bounded(r, -34.1, 83.8))


def ax53_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.43), lambda r: bounded(r, -39.2, 105.5))


def ax336_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, 0.58), lambda r: bounded(r, -42.4, 107.0))


def bx474_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, -0.0), lambda r: bounded(r, -23.5, 114.0))


def bx61_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, 0.23), lambda r: bounded(r, -46.0, 93.3))


def hx688_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, -0.55), lambda r: bounded(r, -52.4, 92.1))


def tx542_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, 0.42), lambda r: bounded(r, -32.4, 82.8))


def px985_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, -0.57), lambda r: bounded(r, -43.7, 86.9))


def wx516_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, -0.09), lambda r: bounded(r, -35.1, 83.1))


def px790_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, -0.41), lambda r: bounded(r, -42.2, 105.6))


def tx63_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9949), lambda r: shifted(r, 0.19), lambda r: bounded(r, -31.9, 94.7))


def px85_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, -0.1), lambda r: bounded(r, -47.2, 92.9))


def wx621_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9977), lambda r: shifted(r, -0.06), lambda r: bounded(r, -26.5, 111.7))


def bx6_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.1), lambda r: bounded(r, -53.1, 102.1))


def ax792_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, 0.38), lambda r: bounded(r, -48.2, 118.9))


def wx942_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, -0.02), lambda r: bounded(r, -32.5, 98.0))


def px70_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, -0.07), lambda r: bounded(r, -40.1, 117.5))


def hx707_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, -0.07), lambda r: bounded(r, -36.1, 110.3))


def bx673_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, 0.33), lambda r: bounded(r, -53.0, 107.5))


def bx885_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, 0.54), lambda r: bounded(r, -49.2, 93.9))


def ax998_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9984), lambda r: shifted(r, -0.1), lambda r: bounded(r, -32.4, 99.0))


def ax87_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, -0.07), lambda r: bounded(r, -48.4, 85.3))


def wx200_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, -0.44), lambda r: bounded(r, -44.7, 88.3))


def ax412_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0135), lambda r: shifted(r, -0.16), lambda r: bounded(r, -55.5, 107.6))


def px951_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, -0.12), lambda r: bounded(r, -49.0, 102.0))


def px187_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, -0.17), lambda r: bounded(r, -30.9, 113.0))


def tx406_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, -0.13), lambda r: bounded(r, -25.9, 102.7))


def px696_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, -0.23), lambda r: bounded(r, -25.9, 93.7))


def tx264_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, 0.26), lambda r: bounded(r, -26.8, 89.5))


def hx529_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, -0.2), lambda r: bounded(r, -56.5, 116.4))


def hx380_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, -0.26), lambda r: bounded(r, -50.4, 89.6))


def hx825_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.16), lambda r: bounded(r, -41.4, 95.1))


def wx493_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, 0.52), lambda r: bounded(r, -38.3, 101.3))


def bx837_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, -0.29), lambda r: bounded(r, -46.6, 104.7))


def hx262_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, 0.34), lambda r: bounded(r, -58.8, 81.7))


def wx676_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, -0.39), lambda r: bounded(r, -50.5, 111.8))


def ax103_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, 0.02), lambda r: bounded(r, -44.7, 108.0))


def bx110_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, 0.31), lambda r: bounded(r, -31.3, 99.3))


def hx875_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, 0.31), lambda r: bounded(r, -25.9, 113.1))


def bx177_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, -0.32), lambda r: bounded(r, -46.1, 91.7))


def hx252_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, 0.19), lambda r: bounded(r, -39.8, 115.9))


def ax143_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0032), lambda r: shifted(r, -0.46), lambda r: bounded(r, -23.0, 97.0))


def px51_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.36), lambda r: bounded(r, -30.7, 90.8))


def wx914_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, -0.14), lambda r: bounded(r, -47.7, 107.3))


def hx493_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, 0.39), lambda r: bounded(r, -26.1, 90.6))


def tx603_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, 0.45), lambda r: bounded(r, -32.4, 115.4))


def wx307_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0003), lambda r: shifted(r, 0.04), lambda r: bounded(r, -31.2, 120.0))


def tx552_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9962), lambda r: shifted(r, 0.15), lambda r: bounded(r, -40.5, 117.5))


def hx440_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, -0.45), lambda r: bounded(r, -50.4, 100.7))


def wx355_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, -0.44), lambda r: bounded(r, -35.7, 98.4))


def bx472_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, -0.13), lambda r: bounded(r, -36.9, 88.5))


def tx823_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, 0.16), lambda r: bounded(r, -30.4, 106.5))


def tx929_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, 0.36), lambda r: bounded(r, -49.8, 83.1))


def wx639_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, 0.02), lambda r: bounded(r, -58.7, 84.6))


def wx292_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, -0.08), lambda r: bounded(r, -45.9, 98.0))


def hx662_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, 0.02), lambda r: bounded(r, -23.0, 91.0))


def ax313_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, -0.51), lambda r: bounded(r, -29.4, 97.8))


def ax947_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, -0.47), lambda r: bounded(r, -42.7, 91.2))


def ax489_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, 0.01), lambda r: bounded(r, -51.9, 94.8))


def tx327_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, 0.4), lambda r: bounded(r, -51.0, 95.2))


def hx208_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.49), lambda r: bounded(r, -23.0, 95.3))


def wx583_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9879), lambda r: shifted(r, 0.42), lambda r: bounded(r, -20.5, 97.7))


def bx623_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.35), lambda r: bounded(r, -45.9, 96.6))


def ax652_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, -0.59), lambda r: bounded(r, -26.9, 93.0))


def px800_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, 0.42), lambda r: bounded(r, -44.6, 116.4))


def hx779_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, 0.09), lambda r: bounded(r, -46.7, 117.4))


def tx525_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, 0.5), lambda r: bounded(r, -57.3, 95.9))


def bx27_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, -0.32), lambda r: bounded(r, -49.1, 116.8))


def px312_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, -0.05), lambda r: bounded(r, -41.1, 117.2))


def tx91_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, -0.14), lambda r: bounded(r, -44.2, 112.5))


def px171_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, 0.22), lambda r: bounded(r, -35.9, 92.1))


def hx71_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, -0.05), lambda r: bounded(r, -45.1, 101.3))


def bx182_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, -0.58), lambda r: bounded(r, -26.2, 107.2))


def ax107_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.04), lambda r: bounded(r, -27.3, 119.9))


def bx341_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, 0.14), lambda r: bounded(r, -52.1, 80.1))


def px210_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, -0.2), lambda r: bounded(r, -23.0, 112.5))


def tx733_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, 0.44), lambda r: bounded(r, -53.6, 100.2))


def ax431_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, 0.2), lambda r: bounded(r, -59.2, 82.9))


def hx396_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, 0.25), lambda r: bounded(r, -39.7, 91.0))


def tx348_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, 0.02), lambda r: bounded(r, -21.5, 101.3))


def hx187_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, 0.38), lambda r: bounded(r, -22.1, 81.4))


def wx189_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, 0.35), lambda r: bounded(r, -37.2, 92.9))


def tx10_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, 0.3), lambda r: bounded(r, -49.9, 112.7))


def tx560_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, -0.51), lambda r: bounded(r, -35.3, 114.1))


def bx136_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, 0.44), lambda r: bounded(r, -38.4, 82.2))


def px622_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.4), lambda r: bounded(r, -40.3, 95.9))


def hx624_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, -0.34), lambda r: bounded(r, -27.9, 92.8))


def bx894_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.16), lambda r: bounded(r, -57.8, 99.1))


def bx543_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, 0.38), lambda r: bounded(r, -34.0, 82.9))


def tx809_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, -0.53), lambda r: bounded(r, -21.6, 88.6))


def tx985_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, 0.03), lambda r: bounded(r, -21.7, 104.0))


def px523_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9864), lambda r: shifted(r, 0.43), lambda r: bounded(r, -38.1, 98.9))


def wx288_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, 0.58), lambda r: bounded(r, -20.3, 114.7))


def hx160_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, 0.41), lambda r: bounded(r, -49.7, 106.6))


def tx786_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9995), lambda r: shifted(r, -0.33), lambda r: bounded(r, -44.2, 101.2))


def hx979_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, -0.57), lambda r: bounded(r, -50.6, 84.5))


def px978_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, 0.23), lambda r: bounded(r, -27.3, 93.8))


def px931_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, 0.05), lambda r: bounded(r, -50.3, 105.4))


def bx999_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, 0.24), lambda r: bounded(r, -41.8, 118.4))


def ax666_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, 0.31), lambda r: bounded(r, -30.9, 88.7))


def hx303_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0062), lambda r: shifted(r, 0.39), lambda r: bounded(r, -42.3, 80.2))


def bx378_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, 0.05), lambda r: bounded(r, -32.3, 117.7))


def tx940_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, -0.46), lambda r: bounded(r, -29.1, 119.4))


def ax394_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, -0.58), lambda r: bounded(r, -30.7, 113.7))


def ax301_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0135), lambda r: shifted(r, -0.39), lambda r: bounded(r, -50.9, 104.0))


def tx811_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, 0.07), lambda r: bounded(r, -34.7, 98.1))


def hx335_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9867), lambda r: shifted(r, -0.55), lambda r: bounded(r, -21.3, 114.8))


def bx626_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, -0.18), lambda r: bounded(r, -21.0, 101.7))


def ax709_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, 0.42), lambda r: bounded(r, -55.2, 97.0))


def wx319_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, 0.36), lambda r: bounded(r, -51.3, 114.0))


def wx142_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, 0.06), lambda r: bounded(r, -38.6, 115.4))


def px35_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, 0.29), lambda r: bounded(r, -28.7, 92.2))


def px233_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9874), lambda r: shifted(r, -0.4), lambda r: bounded(r, -54.6, 97.0))


def ax778_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, -0.16), lambda r: bounded(r, -44.8, 112.1))


def ax868_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, 0.42), lambda r: bounded(r, -43.9, 114.4))


def bx430_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0075), lambda r: shifted(r, -0.26), lambda r: bounded(r, -36.3, 100.5))


def bx24_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0063), lambda r: shifted(r, 0.18), lambda r: bounded(r, -43.6, 116.1))


def tx633_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, 0.33), lambda r: bounded(r, -29.7, 108.1))


def hx416_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, 0.0), lambda r: bounded(r, -32.3, 80.7))


def ax860_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, -0.33), lambda r: bounded(r, -56.2, 107.1))


def hx550_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.12), lambda r: bounded(r, -56.2, 110.4))


def bx692_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, 0.35), lambda r: bounded(r, -46.7, 100.2))


MODELS: dict[str, Adapter] = {
    "gale/hx119-r3": hx119_r3,
    "gale/px974-r1": px974_r1,
    "gale/px708-r2": px708_r2,
    "gale/bx778-r1": bx778_r1,
    "gale/hx192-r3": hx192_r3,
    "gale/wx10-r2": wx10_r2,
    "gale/wx375-r3": wx375_r3,
    "gale/ax139-r3": ax139_r3,
    "gale/tx142-r2": tx142_r2,
    "gale/bx866-r2": bx866_r2,
    "gale/wx391-r1": wx391_r1,
    "gale/px586-r2": px586_r2,
    "gale/bx916-r3": bx916_r3,
    "gale/wx226-r3": wx226_r3,
    "gale/hx285-r4": hx285_r4,
    "gale/hx602-r3": hx602_r3,
    "gale/bx885-r4": bx885_r4,
    "gale/ax680-r4": ax680_r4,
    "gale/bx869-r1": bx869_r1,
    "gale/px197-r3": px197_r3,
    "gale/wx922-r3": wx922_r3,
    "gale/px7-r3": px7_r3,
    "gale/tx818-r4": tx818_r4,
    "gale/hx831-r4": hx831_r4,
    "gale/ax744-r3": ax744_r3,
    "gale/bx789-r4": bx789_r4,
    "gale/hx957-r1": hx957_r1,
    "gale/px311-r2": px311_r2,
    "gale/ax693-r3": ax693_r3,
    "gale/px355-r3": px355_r3,
    "gale/bx560-r2": bx560_r2,
    "gale/px519-r1": px519_r1,
    "gale/ax618-r1": ax618_r1,
    "gale/hx367-r3": hx367_r3,
    "gale/wx235-r2": wx235_r2,
    "gale/tx990-r3": tx990_r3,
    "gale/wx38-r1": wx38_r1,
    "gale/hx319-r3": hx319_r3,
    "gale/bx439-r3": bx439_r3,
    "gale/hx159-r1": hx159_r1,
    "gale/hx270-r1": hx270_r1,
    "gale/ax942-r1": ax942_r1,
    "gale/ax986-r3": ax986_r3,
    "gale/ax730-r2": ax730_r2,
    "gale/tx960-r4": tx960_r4,
    "gale/hx402-r2": hx402_r2,
    "gale/wx8-r3": wx8_r3,
    "gale/wx105-r3": wx105_r3,
    "gale/tx55-r4": tx55_r4,
    "gale/bx327-r1": bx327_r1,
    "gale/bx181-r3": bx181_r3,
    "gale/wx248-r3": wx248_r3,
    "gale/tx174-r1": tx174_r1,
    "gale/tx585-r2": tx585_r2,
    "gale/wx17-r2": wx17_r2,
    "gale/px476-r2": px476_r2,
    "gale/bx869-r3": bx869_r3,
    "gale/tx329-r1": tx329_r1,
    "gale/px445-r3": px445_r3,
    "gale/ax656-r4": ax656_r4,
    "gale/px252-r3": px252_r3,
    "gale/wx894-r4": wx894_r4,
    "gale/hx331-r3": hx331_r3,
    "gale/tx252-r1": tx252_r1,
    "gale/wx9-r2": wx9_r2,
    "gale/tx705-r3": tx705_r3,
    "gale/wx501-r4": wx501_r4,
    "gale/ax140-r1": ax140_r1,
    "gale/ax552-r2": ax552_r2,
    "gale/wx246-r4": wx246_r4,
    "gale/bx952-r1": bx952_r1,
    "gale/hx772-r2": hx772_r2,
    "gale/tx394-r1": tx394_r1,
    "gale/bx322-r3": bx322_r3,
    "gale/bx668-r4": bx668_r4,
    "gale/hx760-r4": hx760_r4,
    "gale/tx573-r4": tx573_r4,
    "gale/tx604-r2": tx604_r2,
    "gale/bx133-r3": bx133_r3,
    "gale/tx78-r3": tx78_r3,
    "gale/ax437-r3": ax437_r3,
    "gale/px889-r2": px889_r2,
    "gale/bx887-r2": bx887_r2,
    "gale/tx572-r4": tx572_r4,
    "gale/bx749-r1": bx749_r1,
    "gale/hx435-r3": hx435_r3,
    "gale/tx62-r3": tx62_r3,
    "gale/px209-r3": px209_r3,
    "gale/hx774-r4": hx774_r4,
    "gale/bx689-r1": bx689_r1,
    "gale/ax844-r4": ax844_r4,
    "gale/bx494-r2": bx494_r2,
    "gale/px349-r2": px349_r2,
    "gale/px262-r1": px262_r1,
    "gale/ax186-r3": ax186_r3,
    "gale/wx778-r3": wx778_r3,
    "gale/px829-r1": px829_r1,
    "gale/wx705-r3": wx705_r3,
    "gale/px9-r4": px9_r4,
    "gale/ax306-r2": ax306_r2,
    "gale/px578-r2": px578_r2,
    "gale/ax85-r3": ax85_r3,
    "gale/hx562-r1": hx562_r1,
    "gale/bx701-r4": bx701_r4,
    "gale/hx452-r2": hx452_r2,
    "gale/px10-r3": px10_r3,
    "gale/ax429-r3": ax429_r3,
    "gale/bx187-r1": bx187_r1,
    "gale/wx862-r1": wx862_r1,
    "gale/tx795-r4": tx795_r4,
    "gale/px893-r3": px893_r3,
    "gale/px346-r4": px346_r4,
    "gale/hx279-r4": hx279_r4,
    "gale/wx722-r1": wx722_r1,
    "gale/wx180-r3": wx180_r3,
    "gale/bx80-r4": bx80_r4,
    "gale/ax27-r4": ax27_r4,
    "gale/hx274-r2": hx274_r2,
    "gale/bx784-r4": bx784_r4,
    "gale/wx660-r3": wx660_r3,
    "gale/px686-r4": px686_r4,
    "gale/px676-r2": px676_r2,
    "gale/wx888-r3": wx888_r3,
    "gale/bx282-r4": bx282_r4,
    "gale/tx211-r1": tx211_r1,
    "gale/bx689-r4": bx689_r4,
    "gale/bx602-r3": bx602_r3,
    "gale/hx556-r3": hx556_r3,
    "gale/hx976-r3": hx976_r3,
    "gale/hx89-r2": hx89_r2,
    "gale/wx660-r4": wx660_r4,
    "gale/px315-r4": px315_r4,
    "gale/wx729-r4": wx729_r4,
    "gale/ax823-r1": ax823_r1,
    "gale/bx166-r4": bx166_r4,
    "gale/bx312-r2": bx312_r2,
    "gale/bx409-r1": bx409_r1,
    "gale/ax876-r4": ax876_r4,
    "gale/px798-r1": px798_r1,
    "gale/ax902-r2": ax902_r2,
    "gale/hx562-r4": hx562_r4,
    "gale/bx297-r1": bx297_r1,
    "gale/tx559-r2": tx559_r2,
    "gale/hx186-r4": hx186_r4,
    "gale/wx602-r2": wx602_r2,
    "gale/hx66-r4": hx66_r4,
    "gale/hx41-r1": hx41_r1,
    "gale/bx659-r2": bx659_r2,
    "gale/bx23-r1": bx23_r1,
    "gale/wx654-r3": wx654_r3,
    "gale/hx753-r2": hx753_r2,
    "gale/ax654-r2": ax654_r2,
    "gale/wx672-r1": wx672_r1,
    "gale/px752-r2": px752_r2,
    "gale/hx172-r3": hx172_r3,
    "gale/hx570-r3": hx570_r3,
    "gale/tx230-r3": tx230_r3,
    "gale/tx145-r3": tx145_r3,
    "gale/bx302-r4": bx302_r4,
    "gale/tx304-r3": tx304_r3,
    "gale/hx807-r2": hx807_r2,
    "gale/hx112-r3": hx112_r3,
    "gale/ax942-r2": ax942_r2,
    "gale/bx743-r4": bx743_r4,
    "gale/bx73-r2": bx73_r2,
    "gale/ax493-r3": ax493_r3,
    "gale/px94-r4": px94_r4,
    "gale/px992-r1": px992_r1,
    "gale/bx877-r1": bx877_r1,
    "gale/bx829-r4": bx829_r4,
    "gale/tx69-r3": tx69_r3,
    "gale/ax539-r3": ax539_r3,
    "gale/bx602-r4": bx602_r4,
    "gale/ax373-r1": ax373_r1,
    "gale/wx196-r2": wx196_r2,
    "gale/wx953-r2": wx953_r2,
    "gale/wx657-r4": wx657_r4,
    "gale/wx224-r2": wx224_r2,
    "gale/bx841-r4": bx841_r4,
    "gale/bx829-r1": bx829_r1,
    "gale/wx699-r4": wx699_r4,
    "gale/wx41-r4": wx41_r4,
    "gale/ax577-r4": ax577_r4,
    "gale/tx299-r1": tx299_r1,
    "gale/tx448-r4": tx448_r4,
    "gale/bx522-r2": bx522_r2,
    "gale/hx145-r4": hx145_r4,
    "gale/hx620-r3": hx620_r3,
    "gale/tx117-r3": tx117_r3,
    "gale/tx90-r1": tx90_r1,
    "gale/hx379-r3": hx379_r3,
    "gale/tx430-r4": tx430_r4,
    "gale/ax886-r1": ax886_r1,
    "gale/px178-r4": px178_r4,
    "gale/wx43-r2": wx43_r2,
    "gale/bx456-r4": bx456_r4,
    "gale/bx732-r1": bx732_r1,
    "gale/hx898-r3": hx898_r3,
    "gale/wx859-r4": wx859_r4,
    "gale/wx264-r3": wx264_r3,
    "gale/wx429-r3": wx429_r3,
    "gale/tx50-r2": tx50_r2,
    "gale/ax627-r2": ax627_r2,
    "gale/wx824-r1": wx824_r1,
    "gale/hx289-r4": hx289_r4,
    "gale/bx675-r3": bx675_r3,
    "gale/wx807-r2": wx807_r2,
    "gale/px284-r2": px284_r2,
    "gale/tx931-r3": tx931_r3,
    "gale/ax507-r1": ax507_r1,
    "gale/hx943-r1": hx943_r1,
    "gale/hx957-r4": hx957_r4,
    "gale/wx237-r2": wx237_r2,
    "gale/px792-r3": px792_r3,
    "gale/ax908-r4": ax908_r4,
    "gale/hx956-r2": hx956_r2,
    "gale/wx137-r3": wx137_r3,
    "gale/px459-r4": px459_r4,
    "gale/wx296-r3": wx296_r3,
    "gale/tx695-r3": tx695_r3,
    "gale/bx667-r2": bx667_r2,
    "gale/hx952-r3": hx952_r3,
    "gale/tx388-r1": tx388_r1,
    "gale/hx106-r2": hx106_r2,
    "gale/hx188-r3": hx188_r3,
    "gale/hx227-r4": hx227_r4,
    "gale/hx505-r4": hx505_r4,
    "gale/bx909-r2": bx909_r2,
    "gale/bx327-r4": bx327_r4,
    "gale/ax287-r1": ax287_r1,
    "gale/ax597-r4": ax597_r4,
    "gale/bx593-r1": bx593_r1,
    "gale/wx835-r3": wx835_r3,
    "gale/ax689-r2": ax689_r2,
    "gale/px784-r1": px784_r1,
    "gale/hx415-r4": hx415_r4,
    "gale/hx867-r4": hx867_r4,
    "gale/hx86-r2": hx86_r2,
    "gale/px394-r2": px394_r2,
    "gale/ax977-r4": ax977_r4,
    "gale/wx829-r2": wx829_r2,
    "gale/bx944-r1": bx944_r1,
    "gale/bx606-r1": bx606_r1,
    "gale/ax51-r1": ax51_r1,
    "gale/tx657-r1": tx657_r1,
    "gale/bx472-r1": bx472_r1,
    "gale/px113-r2": px113_r2,
    "gale/ax710-r1": ax710_r1,
    "gale/tx752-r4": tx752_r4,
    "gale/ax906-r3": ax906_r3,
    "gale/tx658-r3": tx658_r3,
    "gale/ax85-r4": ax85_r4,
    "gale/tx848-r3": tx848_r3,
    "gale/hx754-r4": hx754_r4,
    "gale/wx82-r2": wx82_r2,
    "gale/hx137-r4": hx137_r4,
    "gale/tx580-r3": tx580_r3,
    "gale/hx658-r4": hx658_r4,
    "gale/px706-r2": px706_r2,
    "gale/ax287-r4": ax287_r4,
    "gale/ax837-r3": ax837_r3,
    "gale/ax561-r3": ax561_r3,
    "gale/px698-r1": px698_r1,
    "gale/px550-r3": px550_r3,
    "gale/hx593-r2": hx593_r2,
    "gale/ax430-r3": ax430_r3,
    "gale/px397-r2": px397_r2,
    "gale/ax575-r2": ax575_r2,
    "gale/tx729-r3": tx729_r3,
    "gale/wx987-r3": wx987_r3,
    "gale/ax570-r1": ax570_r1,
    "gale/hx805-r2": hx805_r2,
    "gale/wx458-r3": wx458_r3,
    "gale/hx239-r3": hx239_r3,
    "gale/tx699-r4": tx699_r4,
    "gale/bx963-r2": bx963_r2,
    "gale/ax182-r3": ax182_r3,
    "gale/ax630-r2": ax630_r2,
    "gale/ax421-r3": ax421_r3,
    "gale/px132-r2": px132_r2,
    "gale/ax574-r4": ax574_r4,
    "gale/bx191-r1": bx191_r1,
    "gale/px187-r4": px187_r4,
    "gale/tx485-r4": tx485_r4,
    "gale/hx259-r1": hx259_r1,
    "gale/hx560-r3": hx560_r3,
    "gale/hx263-r3": hx263_r3,
    "gale/hx726-r4": hx726_r4,
    "gale/wx211-r3": wx211_r3,
    "gale/wx900-r4": wx900_r4,
    "gale/bx28-r4": bx28_r4,
    "gale/ax986-r4": ax986_r4,
    "gale/ax670-r1": ax670_r1,
    "gale/tx865-r4": tx865_r4,
    "gale/hx263-r1": hx263_r1,
    "gale/hx299-r3": hx299_r3,
    "gale/hx879-r2": hx879_r2,
    "gale/px727-r3": px727_r3,
    "gale/wx512-r2": wx512_r2,
    "gale/px803-r4": px803_r4,
    "gale/ax626-r2": ax626_r2,
    "gale/hx291-r2": hx291_r2,
    "gale/wx827-r2": wx827_r2,
    "gale/ax86-r2": ax86_r2,
    "gale/px356-r1": px356_r1,
    "gale/hx4-r1": hx4_r1,
    "gale/ax936-r3": ax936_r3,
    "gale/px576-r1": px576_r1,
    "gale/ax234-r4": ax234_r4,
    "gale/px673-r2": px673_r2,
    "gale/px841-r4": px841_r4,
    "gale/tx839-r4": tx839_r4,
    "gale/px226-r2": px226_r2,
    "gale/tx314-r2": tx314_r2,
    "gale/bx575-r1": bx575_r1,
    "gale/px180-r4": px180_r4,
    "gale/wx309-r4": wx309_r4,
    "gale/px725-r2": px725_r2,
    "gale/tx825-r3": tx825_r3,
    "gale/bx955-r1": bx955_r1,
    "gale/wx86-r3": wx86_r3,
    "gale/tx161-r2": tx161_r2,
    "gale/px632-r4": px632_r4,
    "gale/bx48-r3": bx48_r3,
    "gale/wx919-r1": wx919_r1,
    "gale/px507-r1": px507_r1,
    "gale/ax58-r3": ax58_r3,
    "gale/hx835-r4": hx835_r4,
    "gale/wx714-r4": wx714_r4,
    "gale/hx965-r4": hx965_r4,
    "gale/px453-r1": px453_r1,
    "gale/hx251-r2": hx251_r2,
    "gale/wx837-r1": wx837_r1,
    "gale/px435-r2": px435_r2,
    "gale/hx126-r1": hx126_r1,
    "gale/px253-r4": px253_r4,
    "gale/px376-r3": px376_r3,
    "gale/bx7-r4": bx7_r4,
    "gale/ax974-r2": ax974_r2,
    "gale/hx726-r2": hx726_r2,
    "gale/ax704-r3": ax704_r3,
    "gale/tx273-r1": tx273_r1,
    "gale/ax71-r1": ax71_r1,
    "gale/wx763-r2": wx763_r2,
    "gale/wx489-r1": wx489_r1,
    "gale/px715-r4": px715_r4,
    "gale/bx668-r2": bx668_r2,
    "gale/ax592-r4": ax592_r4,
    "gale/wx631-r3": wx631_r3,
    "gale/px154-r4": px154_r4,
    "gale/hx141-r2": hx141_r2,
    "gale/wx2-r3": wx2_r3,
    "gale/px192-r3": px192_r3,
    "gale/wx760-r3": wx760_r3,
    "gale/wx252-r2": wx252_r2,
    "gale/bx445-r1": bx445_r1,
    "gale/ax607-r1": ax607_r1,
    "gale/bx114-r3": bx114_r3,
    "gale/px264-r3": px264_r3,
    "gale/bx352-r2": bx352_r2,
    "gale/wx443-r1": wx443_r1,
    "gale/px892-r1": px892_r1,
    "gale/hx557-r3": hx557_r3,
    "gale/hx727-r1": hx727_r1,
    "gale/px839-r2": px839_r2,
    "gale/wx540-r3": wx540_r3,
    "gale/bx638-r1": bx638_r1,
    "gale/px82-r3": px82_r3,
    "gale/ax859-r1": ax859_r1,
    "gale/ax411-r4": ax411_r4,
    "gale/bx862-r3": bx862_r3,
    "gale/px264-r1": px264_r1,
    "gale/tx324-r4": tx324_r4,
    "gale/ax108-r1": ax108_r1,
    "gale/wx320-r2": wx320_r2,
    "gale/hx447-r1": hx447_r1,
    "gale/hx475-r1": hx475_r1,
    "gale/px580-r1": px580_r1,
    "gale/bx240-r2": bx240_r2,
    "gale/tx586-r3": tx586_r3,
    "gale/bx842-r1": bx842_r1,
    "gale/px442-r1": px442_r1,
    "gale/tx428-r2": tx428_r2,
    "gale/bx784-r3": bx784_r3,
    "gale/ax997-r1": ax997_r1,
    "gale/px479-r2": px479_r2,
    "gale/bx530-r2": bx530_r2,
    "gale/px208-r3": px208_r3,
    "gale/tx928-r3": tx928_r3,
    "gale/wx137-r4": wx137_r4,
    "gale/wx996-r1": wx996_r1,
    "gale/ax786-r3": ax786_r3,
    "gale/wx891-r4": wx891_r4,
    "gale/tx766-r2": tx766_r2,
    "gale/tx271-r4": tx271_r4,
    "gale/px512-r2": px512_r2,
    "gale/px578-r1": px578_r1,
    "gale/tx662-r3": tx662_r3,
    "gale/wx232-r1": wx232_r1,
    "gale/bx425-r4": bx425_r4,
    "gale/px634-r4": px634_r4,
    "gale/hx831-r3": hx831_r3,
    "gale/tx365-r4": tx365_r4,
    "gale/tx9-r2": tx9_r2,
    "gale/bx68-r4": bx68_r4,
    "gale/hx799-r1": hx799_r1,
    "gale/px304-r4": px304_r4,
    "gale/bx865-r1": bx865_r1,
    "gale/bx114-r2": bx114_r2,
    "gale/wx691-r2": wx691_r2,
    "gale/wx183-r4": wx183_r4,
    "gale/ax869-r3": ax869_r3,
    "gale/hx525-r2": hx525_r2,
    "gale/ax843-r2": ax843_r2,
    "gale/px575-r2": px575_r2,
    "gale/ax518-r2": ax518_r2,
    "gale/bx673-r3": bx673_r3,
    "gale/ax751-r1": ax751_r1,
    "gale/px926-r3": px926_r3,
    "gale/hx778-r2": hx778_r2,
    "gale/ax16-r1": ax16_r1,
    "gale/hx57-r4": hx57_r4,
    "gale/tx846-r2": tx846_r2,
    "gale/px603-r3": px603_r3,
    "gale/px515-r4": px515_r4,
    "gale/tx11-r4": tx11_r4,
    "gale/wx146-r2": wx146_r2,
    "gale/tx307-r4": tx307_r4,
    "gale/tx210-r3": tx210_r3,
    "gale/ax508-r1": ax508_r1,
    "gale/tx310-r1": tx310_r1,
    "gale/hx341-r2": hx341_r2,
    "gale/bx757-r1": bx757_r1,
    "gale/ax442-r2": ax442_r2,
    "gale/px555-r3": px555_r3,
    "gale/ax195-r3": ax195_r3,
    "gale/tx761-r3": tx761_r3,
    "gale/bx34-r3": bx34_r3,
    "gale/wx72-r2": wx72_r2,
    "gale/wx97-r1": wx97_r1,
    "gale/bx842-r3": bx842_r3,
    "gale/wx167-r2": wx167_r2,
    "gale/px558-r3": px558_r3,
    "gale/wx80-r2": wx80_r2,
    "gale/bx661-r3": bx661_r3,
    "gale/bx391-r1": bx391_r1,
    "gale/ax866-r4": ax866_r4,
    "gale/bx569-r2": bx569_r2,
    "gale/wx673-r2": wx673_r2,
    "gale/wx761-r1": wx761_r1,
    "gale/hx348-r2": hx348_r2,
    "gale/ax261-r4": ax261_r4,
    "gale/hx946-r2": hx946_r2,
    "gale/ax111-r4": ax111_r4,
    "gale/ax385-r1": ax385_r1,
    "gale/wx390-r1": wx390_r1,
    "gale/px757-r1": px757_r1,
    "gale/wx641-r4": wx641_r4,
    "gale/tx474-r2": tx474_r2,
    "gale/tx344-r2": tx344_r2,
    "gale/hx602-r1": hx602_r1,
    "gale/hx714-r3": hx714_r3,
    "gale/hx577-r3": hx577_r3,
    "gale/tx124-r4": tx124_r4,
    "gale/tx95-r2": tx95_r2,
    "gale/tx15-r2": tx15_r2,
    "gale/px14-r4": px14_r4,
    "gale/bx875-r4": bx875_r4,
    "gale/px556-r2": px556_r2,
    "gale/tx106-r3": tx106_r3,
    "gale/ax934-r4": ax934_r4,
    "gale/wx712-r3": wx712_r3,
    "gale/ax222-r4": ax222_r4,
    "gale/bx443-r3": bx443_r3,
    "gale/px411-r2": px411_r2,
    "gale/px843-r2": px843_r2,
    "gale/wx550-r4": wx550_r4,
    "gale/hx44-r1": hx44_r1,
    "gale/wx474-r2": wx474_r2,
    "gale/bx947-r3": bx947_r3,
    "gale/ax540-r1": ax540_r1,
    "gale/wx296-r2": wx296_r2,
    "gale/ax590-r1": ax590_r1,
    "gale/ax854-r1": ax854_r1,
    "gale/px448-r2": px448_r2,
    "gale/ax157-r3": ax157_r3,
    "gale/tx968-r2": tx968_r2,
    "gale/bx723-r4": bx723_r4,
    "gale/px600-r4": px600_r4,
    "gale/bx139-r2": bx139_r2,
    "gale/hx927-r3": hx927_r3,
    "gale/hx143-r2": hx143_r2,
    "gale/bx764-r2": bx764_r2,
    "gale/px367-r4": px367_r4,
    "gale/hx281-r2": hx281_r2,
    "gale/ax555-r1": ax555_r1,
    "gale/wx885-r2": wx885_r2,
    "gale/hx406-r4": hx406_r4,
    "gale/px973-r4": px973_r4,
    "gale/hx743-r4": hx743_r4,
    "gale/wx482-r4": wx482_r4,
    "gale/bx217-r1": bx217_r1,
    "gale/hx789-r3": hx789_r3,
    "gale/tx202-r1": tx202_r1,
    "gale/wx153-r4": wx153_r4,
    "gale/hx339-r1": hx339_r1,
    "gale/ax766-r4": ax766_r4,
    "gale/ax8-r3": ax8_r3,
    "gale/hx959-r4": hx959_r4,
    "gale/wx256-r3": wx256_r3,
    "gale/px380-r3": px380_r3,
    "gale/hx607-r3": hx607_r3,
    "gale/tx3-r1": tx3_r1,
    "gale/ax424-r4": ax424_r4,
    "gale/px532-r1": px532_r1,
    "gale/px526-r2": px526_r2,
    "gale/bx559-r1": bx559_r1,
    "gale/wx566-r2": wx566_r2,
    "gale/bx319-r4": bx319_r4,
    "gale/ax53-r1": ax53_r1,
    "gale/ax336-r3": ax336_r3,
    "gale/bx474-r3": bx474_r3,
    "gale/bx61-r1": bx61_r1,
    "gale/hx688-r4": hx688_r4,
    "gale/tx542-r3": tx542_r3,
    "gale/px985-r2": px985_r2,
    "gale/wx516-r4": wx516_r4,
    "gale/px790-r4": px790_r4,
    "gale/tx63-r4": tx63_r4,
    "gale/px85-r3": px85_r3,
    "gale/wx621-r3": wx621_r3,
    "gale/bx6-r2": bx6_r2,
    "gale/ax792-r3": ax792_r3,
    "gale/wx942-r4": wx942_r4,
    "gale/px70-r1": px70_r1,
    "gale/hx707-r1": hx707_r1,
    "gale/bx673-r4": bx673_r4,
    "gale/bx885-r3": bx885_r3,
    "gale/ax998-r4": ax998_r4,
    "gale/ax87-r4": ax87_r4,
    "gale/wx200-r2": wx200_r2,
    "gale/ax412-r2": ax412_r2,
    "gale/px951-r1": px951_r1,
    "gale/px187-r1": px187_r1,
    "gale/tx406-r3": tx406_r3,
    "gale/px696-r4": px696_r4,
    "gale/tx264-r3": tx264_r3,
    "gale/hx529-r3": hx529_r3,
    "gale/hx380-r2": hx380_r2,
    "gale/hx825-r3": hx825_r3,
    "gale/wx493-r1": wx493_r1,
    "gale/bx837-r4": bx837_r4,
    "gale/hx262-r1": hx262_r1,
    "gale/wx676-r3": wx676_r3,
    "gale/ax103-r2": ax103_r2,
    "gale/bx110-r2": bx110_r2,
    "gale/hx875-r4": hx875_r4,
    "gale/bx177-r4": bx177_r4,
    "gale/hx252-r2": hx252_r2,
    "gale/ax143-r2": ax143_r2,
    "gale/px51-r2": px51_r2,
    "gale/wx914-r1": wx914_r1,
    "gale/hx493-r3": hx493_r3,
    "gale/tx603-r4": tx603_r4,
    "gale/wx307-r4": wx307_r4,
    "gale/tx552-r4": tx552_r4,
    "gale/hx440-r2": hx440_r2,
    "gale/wx355-r3": wx355_r3,
    "gale/bx472-r2": bx472_r2,
    "gale/tx823-r3": tx823_r3,
    "gale/tx929-r4": tx929_r4,
    "gale/wx639-r1": wx639_r1,
    "gale/wx292-r2": wx292_r2,
    "gale/hx662-r2": hx662_r2,
    "gale/ax313-r1": ax313_r1,
    "gale/ax947-r1": ax947_r1,
    "gale/ax489-r1": ax489_r1,
    "gale/tx327-r4": tx327_r4,
    "gale/hx208-r4": hx208_r4,
    "gale/wx583-r2": wx583_r2,
    "gale/bx623-r3": bx623_r3,
    "gale/ax652-r2": ax652_r2,
    "gale/px800-r2": px800_r2,
    "gale/hx779-r2": hx779_r2,
    "gale/tx525-r4": tx525_r4,
    "gale/bx27-r1": bx27_r1,
    "gale/px312-r3": px312_r3,
    "gale/tx91-r2": tx91_r2,
    "gale/px171-r2": px171_r2,
    "gale/hx71-r2": hx71_r2,
    "gale/bx182-r4": bx182_r4,
    "gale/ax107-r4": ax107_r4,
    "gale/bx341-r4": bx341_r4,
    "gale/px210-r4": px210_r4,
    "gale/tx733-r2": tx733_r2,
    "gale/ax431-r1": ax431_r1,
    "gale/hx396-r1": hx396_r1,
    "gale/tx348-r4": tx348_r4,
    "gale/hx187-r2": hx187_r2,
    "gale/wx189-r1": wx189_r1,
    "gale/tx10-r1": tx10_r1,
    "gale/tx560-r1": tx560_r1,
    "gale/bx136-r4": bx136_r4,
    "gale/px622-r3": px622_r3,
    "gale/hx624-r4": hx624_r4,
    "gale/bx894-r1": bx894_r1,
    "gale/bx543-r2": bx543_r2,
    "gale/tx809-r2": tx809_r2,
    "gale/tx985-r3": tx985_r3,
    "gale/px523-r2": px523_r2,
    "gale/wx288-r3": wx288_r3,
    "gale/hx160-r1": hx160_r1,
    "gale/tx786-r4": tx786_r4,
    "gale/hx979-r1": hx979_r1,
    "gale/px978-r3": px978_r3,
    "gale/px931-r1": px931_r1,
    "gale/bx999-r1": bx999_r1,
    "gale/ax666-r4": ax666_r4,
    "gale/hx303-r2": hx303_r2,
    "gale/bx378-r4": bx378_r4,
    "gale/tx940-r2": tx940_r2,
    "gale/ax394-r2": ax394_r2,
    "gale/ax301-r2": ax301_r2,
    "gale/tx811-r2": tx811_r2,
    "gale/hx335-r3": hx335_r3,
    "gale/bx626-r3": bx626_r3,
    "gale/ax709-r3": ax709_r3,
    "gale/wx319-r4": wx319_r4,
    "gale/wx142-r2": wx142_r2,
    "gale/px35-r4": px35_r4,
    "gale/px233-r2": px233_r2,
    "gale/ax778-r2": ax778_r2,
    "gale/ax868-r2": ax868_r2,
    "gale/bx430-r4": bx430_r4,
    "gale/bx24-r3": bx24_r3,
    "gale/tx633-r1": tx633_r1,
    "gale/hx416-r3": hx416_r3,
    "gale/ax860-r3": ax860_r3,
    "gale/hx550-r3": hx550_r3,
    "gale/bx692-r4": bx692_r4,
}
