"""Calibration adapters for Delta sensors.

Each adapter applies the vendor's gain and offset, then clamps the value to the range the
sensor is specified for. Models are looked up by ``"delta/<model>"``.
"""
from __future__ import annotations

from ...core import pipe
from ...models import Reading
from ..helpers import Adapter, bounded, scaled, shifted


def wx637_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, -0.12), lambda r: bounded(r, -34.6, 112.3))


def hx427_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, 0.49), lambda r: bounded(r, -55.7, 90.4))


def ax412_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, 0.57), lambda r: bounded(r, -27.1, 117.8))


def tx413_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, 0.13), lambda r: bounded(r, -28.8, 110.5))


def tx662_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, -0.36), lambda r: bounded(r, -58.3, 115.3))


def ax120_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, 0.15), lambda r: bounded(r, -42.8, 94.0))


def wx742_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, -0.1), lambda r: bounded(r, -49.0, 101.3))


def px690_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, -0.48), lambda r: bounded(r, -54.0, 119.5))


def bx196_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, -0.06), lambda r: bounded(r, -51.4, 91.0))


def ax947_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0036), lambda r: shifted(r, -0.31), lambda r: bounded(r, -55.4, 110.6))


def bx643_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0012), lambda r: shifted(r, -0.39), lambda r: bounded(r, -21.5, 107.9))


def hx531_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9905), lambda r: shifted(r, -0.47), lambda r: bounded(r, -28.8, 92.1))


def hx628_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, 0.06), lambda r: bounded(r, -54.5, 97.0))


def hx944_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, 0.15), lambda r: bounded(r, -33.4, 119.4))


def px559_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, -0.12), lambda r: bounded(r, -42.8, 99.7))


def wx286_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, -0.11), lambda r: bounded(r, -27.3, 101.4))


def px920_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, -0.58), lambda r: bounded(r, -26.5, 115.8))


def ax302_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, 0.04), lambda r: bounded(r, -34.8, 84.0))


def ax33_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, 0.46), lambda r: bounded(r, -45.8, 106.9))


def tx333_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, -0.12), lambda r: bounded(r, -36.9, 86.5))


def tx839_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, -0.09), lambda r: bounded(r, -59.6, 89.6))


def wx478_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, 0.39), lambda r: bounded(r, -47.3, 104.9))


def px408_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, -0.11), lambda r: bounded(r, -34.8, 92.0))


def px391_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, 0.02), lambda r: bounded(r, -57.2, 95.1))


def tx136_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, -0.57), lambda r: bounded(r, -29.8, 119.2))


def wx565_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9924), lambda r: shifted(r, -0.15), lambda r: bounded(r, -38.1, 97.7))


def hx430_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, -0.28), lambda r: bounded(r, -45.9, 106.4))


def px333_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, 0.44), lambda r: bounded(r, -40.0, 116.3))


def bx149_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9964), lambda r: shifted(r, 0.15), lambda r: bounded(r, -49.1, 109.8))


def hx151_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9893), lambda r: shifted(r, -0.26), lambda r: bounded(r, -43.9, 119.7))


def ax863_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, 0.3), lambda r: bounded(r, -55.1, 87.9))


def hx18_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, 0.27), lambda r: bounded(r, -31.0, 101.5))


def bx457_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, -0.55), lambda r: bounded(r, -24.1, 102.4))


def px25_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, -0.4), lambda r: bounded(r, -55.5, 119.8))


def wx934_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, 0.1), lambda r: bounded(r, -50.8, 90.0))


def ax379_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, -0.21), lambda r: bounded(r, -44.9, 114.8))


def px762_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, -0.59), lambda r: bounded(r, -55.0, 88.0))


def px859_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.11), lambda r: bounded(r, -23.1, 118.4))


def hx875_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, 0.49), lambda r: bounded(r, -20.8, 90.5))


def ax573_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, 0.13), lambda r: bounded(r, -30.2, 116.3))


def bx323_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9918), lambda r: shifted(r, 0.53), lambda r: bounded(r, -20.2, 99.1))


def ax430_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, 0.45), lambda r: bounded(r, -26.4, 93.7))


def ax796_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9935), lambda r: shifted(r, 0.0), lambda r: bounded(r, -42.6, 86.9))


def ax716_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, 0.27), lambda r: bounded(r, -51.5, 111.3))


def ax851_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9996), lambda r: shifted(r, 0.22), lambda r: bounded(r, -57.3, 110.9))


def px11_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, -0.31), lambda r: bounded(r, -52.3, 87.2))


def ax80_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0036), lambda r: shifted(r, -0.02), lambda r: bounded(r, -30.1, 107.8))


def bx281_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, -0.06), lambda r: bounded(r, -44.8, 118.3))


def bx96_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, -0.49), lambda r: bounded(r, -31.5, 83.6))


def ax958_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9888), lambda r: shifted(r, 0.02), lambda r: bounded(r, -38.1, 117.1))


def wx456_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, 0.07), lambda r: bounded(r, -51.7, 111.5))


def ax950_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, -0.42), lambda r: bounded(r, -40.9, 99.5))


def hx776_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, 0.02), lambda r: bounded(r, -33.5, 104.6))


def bx831_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, -0.2), lambda r: bounded(r, -26.3, 107.4))


def wx137_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, 0.35), lambda r: bounded(r, -27.1, 111.8))


def wx544_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, 0.32), lambda r: bounded(r, -30.7, 109.1))


def bx497_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, -0.03), lambda r: bounded(r, -37.1, 114.4))


def px375_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9961), lambda r: shifted(r, 0.35), lambda r: bounded(r, -46.1, 90.5))


def ax879_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, -0.58), lambda r: bounded(r, -33.5, 82.5))


def ax545_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0135), lambda r: shifted(r, 0.37), lambda r: bounded(r, -23.8, 81.3))


def ax984_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, 0.5), lambda r: bounded(r, -24.2, 116.4))


def wx587_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, -0.04), lambda r: bounded(r, -21.7, 96.9))


def ax157_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, 0.19), lambda r: bounded(r, -57.9, 111.6))


def tx499_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, 0.07), lambda r: bounded(r, -24.4, 81.5))


def bx328_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0046), lambda r: shifted(r, -0.08), lambda r: bounded(r, -51.2, 84.4))


def ax526_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, 0.32), lambda r: bounded(r, -30.6, 103.7))


def ax700_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0021), lambda r: shifted(r, 0.21), lambda r: bounded(r, -26.5, 85.2))


def px233_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, -0.07), lambda r: bounded(r, -20.6, 98.2))


def px291_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, 0.18), lambda r: bounded(r, -28.8, 112.1))


def wx38_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, 0.32), lambda r: bounded(r, -20.0, 95.2))


def px561_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, 0.44), lambda r: bounded(r, -49.3, 84.8))


def ax430_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, -0.52), lambda r: bounded(r, -39.9, 110.2))


def px999_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, 0.46), lambda r: bounded(r, -25.0, 107.1))


def bx85_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, 0.35), lambda r: bounded(r, -35.3, 106.5))


def hx386_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, -0.37), lambda r: bounded(r, -29.7, 82.9))


def tx233_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.35), lambda r: bounded(r, -43.7, 80.2))


def ax721_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, 0.55), lambda r: bounded(r, -30.9, 82.7))


def wx412_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, 0.04), lambda r: bounded(r, -21.6, 117.8))


def hx157_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0047), lambda r: shifted(r, -0.42), lambda r: bounded(r, -56.5, 116.0))


def tx173_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, 0.19), lambda r: bounded(r, -47.1, 119.6))


def bx701_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.08), lambda r: bounded(r, -41.0, 81.6))


def ax272_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0064), lambda r: shifted(r, 0.37), lambda r: bounded(r, -24.3, 118.7))


def ax912_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, -0.56), lambda r: bounded(r, -24.7, 113.2))


def tx235_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, -0.07), lambda r: bounded(r, -24.6, 99.2))


def ax78_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, 0.02), lambda r: bounded(r, -35.7, 117.3))


def hx153_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, 0.6), lambda r: bounded(r, -49.1, 102.7))


def wx957_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, 0.57), lambda r: bounded(r, -42.2, 87.0))


def px105_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.54), lambda r: bounded(r, -38.0, 114.8))


def hx234_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, -0.02), lambda r: bounded(r, -23.3, 100.0))


def wx12_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, 0.53), lambda r: bounded(r, -27.7, 82.9))


def px880_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, 0.17), lambda r: bounded(r, -51.9, 88.7))


def hx813_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.2), lambda r: bounded(r, -46.5, 82.7))


def ax198_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9944), lambda r: shifted(r, -0.46), lambda r: bounded(r, -35.7, 105.0))


def px756_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, 0.1), lambda r: bounded(r, -39.1, 99.4))


def tx15_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, 0.59), lambda r: bounded(r, -32.9, 118.2))


def tx769_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9927), lambda r: shifted(r, 0.33), lambda r: bounded(r, -30.7, 116.1))


def ax610_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, -0.47), lambda r: bounded(r, -47.8, 107.0))


def px36_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, -0.08), lambda r: bounded(r, -59.8, 102.9))


def hx73_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, -0.15), lambda r: bounded(r, -59.6, 114.8))


def wx982_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, -0.31), lambda r: bounded(r, -44.5, 82.6))


def tx139_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.18), lambda r: bounded(r, -31.6, 92.0))


def px650_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, 0.54), lambda r: bounded(r, -21.1, 82.3))


def wx215_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, -0.26), lambda r: bounded(r, -29.1, 104.7))


def wx978_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0115), lambda r: shifted(r, 0.2), lambda r: bounded(r, -23.6, 83.5))


def ax751_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, 0.43), lambda r: bounded(r, -21.7, 80.7))


def hx393_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0075), lambda r: shifted(r, 0.4), lambda r: bounded(r, -37.1, 86.9))


def px632_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9864), lambda r: shifted(r, -0.54), lambda r: bounded(r, -30.7, 117.2))


def hx224_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, -0.43), lambda r: bounded(r, -21.3, 93.6))


def tx507_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0047), lambda r: shifted(r, -0.44), lambda r: bounded(r, -45.9, 112.3))


def tx362_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, -0.54), lambda r: bounded(r, -57.2, 96.1))


def ax327_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.01), lambda r: bounded(r, -41.5, 110.4))


def hx112_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0037), lambda r: shifted(r, -0.12), lambda r: bounded(r, -55.2, 111.1))


def wx737_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, -0.27), lambda r: bounded(r, -40.2, 91.7))


def hx339_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, -0.08), lambda r: bounded(r, -54.0, 118.6))


def tx269_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9975), lambda r: shifted(r, 0.59), lambda r: bounded(r, -26.1, 93.2))


def bx797_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, 0.25), lambda r: bounded(r, -59.5, 108.5))


def hx666_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, 0.56), lambda r: bounded(r, -52.9, 115.6))


def ax398_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, -0.2), lambda r: bounded(r, -22.8, 114.5))


def px405_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, 0.12), lambda r: bounded(r, -34.2, 85.3))


def ax283_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9879), lambda r: shifted(r, 0.55), lambda r: bounded(r, -59.9, 104.7))


def wx720_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9974), lambda r: shifted(r, 0.08), lambda r: bounded(r, -48.8, 91.7))


def wx743_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9988), lambda r: shifted(r, 0.1), lambda r: bounded(r, -28.7, 92.6))


def tx634_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, 0.51), lambda r: bounded(r, -29.5, 119.4))


def tx25_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, 0.5), lambda r: bounded(r, -30.1, 119.4))


def ax853_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, -0.27), lambda r: bounded(r, -23.4, 89.3))


def ax587_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, 0.15), lambda r: bounded(r, -59.2, 116.1))


def tx845_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, -0.34), lambda r: bounded(r, -44.7, 99.8))


def bx155_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, -0.18), lambda r: bounded(r, -56.0, 99.2))


def bx6_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, -0.5), lambda r: bounded(r, -25.8, 94.2))


def tx185_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, -0.04), lambda r: bounded(r, -58.3, 90.9))


def wx3_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.48), lambda r: bounded(r, -32.0, 96.5))


def hx283_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, 0.11), lambda r: bounded(r, -58.1, 96.7))


def tx682_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, -0.6), lambda r: bounded(r, -28.5, 95.5))


def hx836_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, 0.03), lambda r: bounded(r, -58.6, 99.1))


def tx409_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, 0.23), lambda r: bounded(r, -31.9, 92.7))


def tx912_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, -0.23), lambda r: bounded(r, -39.1, 96.5))


def wx318_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, -0.17), lambda r: bounded(r, -24.2, 86.3))


def px208_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, -0.29), lambda r: bounded(r, -37.7, 89.0))


def wx857_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, 0.02), lambda r: bounded(r, -41.4, 88.9))


def ax339_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, -0.03), lambda r: bounded(r, -37.5, 118.2))


def ax879_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, -0.28), lambda r: bounded(r, -43.7, 94.4))


def tx943_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, -0.14), lambda r: bounded(r, -32.8, 96.9))


def px503_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, 0.14), lambda r: bounded(r, -54.0, 93.3))


def bx836_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, 0.13), lambda r: bounded(r, -20.4, 87.7))


def bx551_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0116), lambda r: shifted(r, -0.3), lambda r: bounded(r, -51.9, 89.0))


def ax508_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, -0.29), lambda r: bounded(r, -48.0, 89.2))


def px717_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, 0.23), lambda r: bounded(r, -27.8, 97.3))


def wx114_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, -0.35), lambda r: bounded(r, -51.8, 112.1))


def bx526_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, -0.24), lambda r: bounded(r, -58.3, 104.1))


def px135_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, 0.44), lambda r: bounded(r, -37.7, 109.7))


def wx963_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.18), lambda r: bounded(r, -28.7, 109.6))


def wx490_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, -0.5), lambda r: bounded(r, -49.7, 109.5))


def ax583_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, 0.28), lambda r: bounded(r, -48.9, 117.9))


def hx262_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, -0.21), lambda r: bounded(r, -40.9, 93.4))


def ax766_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, -0.19), lambda r: bounded(r, -30.9, 96.6))


def bx983_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0121), lambda r: shifted(r, -0.42), lambda r: bounded(r, -59.1, 81.8))


def wx960_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.48), lambda r: bounded(r, -21.3, 83.5))


def hx226_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, 0.24), lambda r: bounded(r, -55.9, 82.6))


def bx911_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, -0.33), lambda r: bounded(r, -43.0, 107.4))


def hx816_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, 0.47), lambda r: bounded(r, -53.4, 91.8))


def tx577_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, 0.02), lambda r: bounded(r, -45.4, 116.6))


def tx413_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, 0.23), lambda r: bounded(r, -53.9, 106.0))


def ax70_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, 0.24), lambda r: bounded(r, -25.4, 88.9))


def ax181_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, -0.24), lambda r: bounded(r, -34.8, 100.0))


def wx80_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0137), lambda r: shifted(r, 0.1), lambda r: bounded(r, -54.9, 90.8))


def hx876_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, 0.12), lambda r: bounded(r, -32.5, 82.4))


def ax36_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0064), lambda r: shifted(r, 0.15), lambda r: bounded(r, -39.9, 96.2))


def bx288_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0105), lambda r: shifted(r, 0.56), lambda r: bounded(r, -28.3, 100.0))


def tx914_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, 0.11), lambda r: bounded(r, -25.0, 95.5))


def tx566_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, 0.12), lambda r: bounded(r, -28.6, 94.3))


def hx306_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, -0.0), lambda r: bounded(r, -39.5, 114.9))


def hx278_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0013), lambda r: shifted(r, 0.5), lambda r: bounded(r, -29.2, 109.8))


def ax167_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, -0.17), lambda r: bounded(r, -49.5, 109.1))


def ax911_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, -0.17), lambda r: bounded(r, -59.4, 82.1))


def bx372_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, -0.59), lambda r: bounded(r, -24.2, 113.2))


def px553_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, 0.08), lambda r: bounded(r, -47.5, 81.5))


def ax852_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0073), lambda r: shifted(r, -0.09), lambda r: bounded(r, -55.0, 115.1))


def px870_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, -0.22), lambda r: bounded(r, -28.7, 105.0))


def tx469_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, 0.26), lambda r: bounded(r, -39.8, 94.6))


def bx670_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, 0.58), lambda r: bounded(r, -26.9, 114.0))


def bx478_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, 0.43), lambda r: bounded(r, -49.9, 105.3))


def tx418_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, 0.28), lambda r: bounded(r, -25.7, 103.8))


def ax439_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, 0.4), lambda r: bounded(r, -20.4, 102.1))


def px259_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.39), lambda r: bounded(r, -47.6, 116.6))


def px926_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, 0.54), lambda r: bounded(r, -38.8, 107.0))


def wx686_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, -0.07), lambda r: bounded(r, -20.9, 83.9))


def px222_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, 0.46), lambda r: bounded(r, -31.1, 86.5))


def hx203_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, 0.42), lambda r: bounded(r, -54.6, 115.9))


def hx133_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, 0.31), lambda r: bounded(r, -37.9, 99.8))


def hx693_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9986), lambda r: shifted(r, 0.01), lambda r: bounded(r, -27.4, 115.1))


def wx932_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, -0.56), lambda r: bounded(r, -53.4, 105.1))


def wx956_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, 0.25), lambda r: bounded(r, -40.8, 101.4))


def hx297_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, -0.09), lambda r: bounded(r, -48.4, 116.1))


def ax497_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9852), lambda r: shifted(r, -0.36), lambda r: bounded(r, -40.6, 94.4))


def hx119_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0143), lambda r: shifted(r, 0.28), lambda r: bounded(r, -24.9, 98.5))


def wx248_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0099), lambda r: shifted(r, 0.46), lambda r: bounded(r, -36.8, 109.5))


def px566_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, -0.07), lambda r: bounded(r, -39.3, 108.7))


def ax750_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, -0.19), lambda r: bounded(r, -50.1, 83.2))


def tx368_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0072), lambda r: shifted(r, -0.39), lambda r: bounded(r, -40.9, 118.1))


def bx29_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, 0.5), lambda r: bounded(r, -53.0, 97.8))


def hx403_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.02), lambda r: bounded(r, -55.7, 115.1))


def bx915_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, -0.16), lambda r: bounded(r, -44.9, 90.5))


def ax228_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, -0.47), lambda r: bounded(r, -52.7, 90.6))


def px281_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, 0.22), lambda r: bounded(r, -21.3, 88.9))


def tx14_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.014), lambda r: shifted(r, 0.16), lambda r: bounded(r, -50.9, 119.4))


def hx735_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, 0.3), lambda r: bounded(r, -37.2, 88.6))


def bx41_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, 0.52), lambda r: bounded(r, -41.2, 116.2))


def ax220_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9994), lambda r: shifted(r, 0.37), lambda r: bounded(r, -42.9, 109.5))


def tx588_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, -0.06), lambda r: bounded(r, -25.4, 89.4))


def bx995_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, 0.06), lambda r: bounded(r, -41.9, 101.3))


def bx652_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.47), lambda r: bounded(r, -21.1, 86.4))


def tx531_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0127), lambda r: shifted(r, -0.54), lambda r: bounded(r, -48.8, 84.0))


def wx602_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, 0.39), lambda r: bounded(r, -37.2, 113.7))


def ax201_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, 0.48), lambda r: bounded(r, -40.3, 102.8))


def ax488_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0119), lambda r: shifted(r, 0.19), lambda r: bounded(r, -26.4, 92.4))


def ax314_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, -0.1), lambda r: bounded(r, -25.9, 92.5))


def wx636_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, -0.59), lambda r: bounded(r, -21.4, 81.4))


def ax325_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, 0.13), lambda r: bounded(r, -58.2, 115.5))


def hx475_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, 0.15), lambda r: bounded(r, -32.9, 100.0))


def px782_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, -0.12), lambda r: bounded(r, -42.2, 90.8))


def bx339_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, -0.4), lambda r: bounded(r, -37.1, 85.4))


def px99_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0083), lambda r: shifted(r, 0.01), lambda r: bounded(r, -39.8, 113.2))


def wx670_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.49), lambda r: bounded(r, -28.2, 117.9))


def ax614_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, 0.46), lambda r: bounded(r, -36.1, 100.8))


def bx661_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, -0.25), lambda r: bounded(r, -20.0, 82.4))


def ax884_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0107), lambda r: shifted(r, -0.25), lambda r: bounded(r, -29.4, 100.0))


def hx572_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, 0.36), lambda r: bounded(r, -39.3, 94.0))


def px541_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, -0.1), lambda r: bounded(r, -58.3, 86.7))


def ax546_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, -0.16), lambda r: bounded(r, -23.3, 91.5))


def ax841_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, 0.03), lambda r: bounded(r, -40.7, 118.2))


def ax627_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, -0.25), lambda r: bounded(r, -36.0, 100.4))


def wx134_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, 0.52), lambda r: bounded(r, -54.1, 115.8))


def ax786_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, -0.34), lambda r: bounded(r, -46.9, 100.8))


def px330_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.01), lambda r: bounded(r, -22.5, 89.8))


def tx39_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, 0.26), lambda r: bounded(r, -37.9, 113.6))


def hx23_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.985), lambda r: shifted(r, 0.31), lambda r: bounded(r, -30.4, 113.9))


def bx813_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, -0.24), lambda r: bounded(r, -32.1, 106.9))


def px211_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, -0.04), lambda r: bounded(r, -40.8, 113.0))


def px631_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, 0.03), lambda r: bounded(r, -55.4, 88.8))


def ax558_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9939), lambda r: shifted(r, 0.26), lambda r: bounded(r, -55.4, 110.2))


def hx215_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9899), lambda r: shifted(r, -0.47), lambda r: bounded(r, -24.1, 104.1))


def tx113_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, 0.42), lambda r: bounded(r, -59.3, 88.4))


def px62_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.38), lambda r: bounded(r, -37.9, 94.0))


def tx766_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, -0.59), lambda r: bounded(r, -55.6, 97.6))


def tx512_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.988), lambda r: shifted(r, -0.5), lambda r: bounded(r, -26.7, 102.7))


def ax463_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9992), lambda r: shifted(r, -0.14), lambda r: bounded(r, -46.4, 97.6))


def px713_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, 0.12), lambda r: bounded(r, -38.0, 91.2))


def px928_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, 0.03), lambda r: bounded(r, -59.4, 91.3))


def ax715_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.52), lambda r: bounded(r, -39.1, 87.1))


def ax742_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0114), lambda r: shifted(r, 0.11), lambda r: bounded(r, -60.0, 83.1))


def tx361_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, -0.44), lambda r: bounded(r, -48.8, 119.0))


def bx852_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0148), lambda r: shifted(r, -0.48), lambda r: bounded(r, -21.1, 104.7))


def px349_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, -0.55), lambda r: bounded(r, -23.3, 111.1))


def px188_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9916), lambda r: shifted(r, 0.02), lambda r: bounded(r, -47.5, 96.7))


def bx15_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.2), lambda r: bounded(r, -43.1, 97.4))


def bx74_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, -0.36), lambda r: bounded(r, -20.7, 93.8))


def bx907_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, -0.14), lambda r: bounded(r, -56.5, 102.4))


def tx870_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9885), lambda r: shifted(r, -0.55), lambda r: bounded(r, -59.2, 110.2))


def tx290_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, 0.58), lambda r: bounded(r, -53.6, 90.8))


def wx88_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.29), lambda r: bounded(r, -36.2, 116.3))


def tx989_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, 0.43), lambda r: bounded(r, -25.3, 104.8))


def tx755_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, -0.27), lambda r: bounded(r, -49.2, 87.8))


def ax927_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, -0.32), lambda r: bounded(r, -24.1, 85.3))


def tx306_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, -0.01), lambda r: bounded(r, -40.6, 115.2))


def tx116_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, -0.22), lambda r: bounded(r, -28.2, 88.5))


def bx42_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, -0.21), lambda r: bounded(r, -42.6, 118.1))


def wx939_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.57), lambda r: bounded(r, -22.2, 109.8))


def hx290_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, 0.35), lambda r: bounded(r, -50.6, 109.3))


def wx423_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9997), lambda r: shifted(r, 0.38), lambda r: bounded(r, -32.5, 113.5))


def bx706_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9906), lambda r: shifted(r, -0.12), lambda r: bounded(r, -37.0, 118.2))


def bx980_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, -0.0), lambda r: bounded(r, -25.1, 115.5))


def px248_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, -0.53), lambda r: bounded(r, -25.7, 100.3))


def px865_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, -0.51), lambda r: bounded(r, -32.6, 102.3))


def ax762_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, -0.06), lambda r: bounded(r, -21.1, 92.4))


def wx167_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, 0.27), lambda r: bounded(r, -32.2, 98.1))


def px301_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0011), lambda r: shifted(r, -0.56), lambda r: bounded(r, -38.1, 106.3))


def wx213_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.005), lambda r: shifted(r, 0.11), lambda r: bounded(r, -29.7, 85.2))


def tx115_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9855), lambda r: shifted(r, 0.21), lambda r: bounded(r, -47.6, 98.0))


def px494_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, -0.1), lambda r: bounded(r, -25.1, 90.1))


def ax124_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0055), lambda r: shifted(r, 0.13), lambda r: bounded(r, -34.7, 106.9))


def wx1_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9903), lambda r: shifted(r, 0.03), lambda r: bounded(r, -47.5, 102.4))


def wx594_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, -0.52), lambda r: bounded(r, -20.9, 94.4))


def wx375_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0065), lambda r: shifted(r, 0.06), lambda r: bounded(r, -49.4, 119.4))


def wx971_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9866), lambda r: shifted(r, -0.15), lambda r: bounded(r, -24.4, 88.0))


def hx842_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, -0.05), lambda r: bounded(r, -23.8, 80.4))


def tx22_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0093), lambda r: shifted(r, -0.48), lambda r: bounded(r, -25.6, 112.5))


def hx113_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, -0.56), lambda r: bounded(r, -39.6, 112.7))


def ax903_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0133), lambda r: shifted(r, -0.38), lambda r: bounded(r, -23.4, 111.1))


def hx215_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9963), lambda r: shifted(r, 0.2), lambda r: bounded(r, -59.6, 92.7))


def bx558_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, 0.04), lambda r: bounded(r, -54.9, 114.1))


def ax216_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.55), lambda r: bounded(r, -25.4, 95.7))


def wx279_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, 0.5), lambda r: bounded(r, -36.7, 82.1))


def tx61_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9991), lambda r: shifted(r, 0.23), lambda r: bounded(r, -44.8, 82.2))


def wx5_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, 0.2), lambda r: bounded(r, -33.6, 81.6))


def px662_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, 0.01), lambda r: bounded(r, -23.8, 106.0))


def bx378_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, -0.24), lambda r: bounded(r, -49.1, 107.0))


def px555_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, -0.25), lambda r: bounded(r, -46.3, 117.6))


def bx900_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, 0.15), lambda r: bounded(r, -46.7, 93.2))


def wx701_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9898), lambda r: shifted(r, -0.43), lambda r: bounded(r, -59.9, 108.7))


def hx672_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.0), lambda r: bounded(r, -20.7, 102.1))


def tx656_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.994), lambda r: shifted(r, -0.49), lambda r: bounded(r, -49.1, 103.2))


def px436_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0146), lambda r: shifted(r, -0.03), lambda r: bounded(r, -47.6, 81.4))


def hx914_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, -0.32), lambda r: bounded(r, -26.1, 100.4))


def px115_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, 0.29), lambda r: bounded(r, -21.8, 106.4))


def hx662_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9963), lambda r: shifted(r, -0.38), lambda r: bounded(r, -20.0, 110.2))


def wx354_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0101), lambda r: shifted(r, 0.5), lambda r: bounded(r, -48.6, 109.6))


def tx487_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, 0.32), lambda r: bounded(r, -50.2, 117.1))


def px852_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, 0.19), lambda r: bounded(r, -41.0, 88.7))


def ax188_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, -0.44), lambda r: bounded(r, -57.9, 91.2))


def wx21_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0025), lambda r: shifted(r, 0.12), lambda r: bounded(r, -27.3, 87.6))


def hx890_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, 0.54), lambda r: bounded(r, -55.4, 92.7))


def bx443_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0009), lambda r: shifted(r, 0.38), lambda r: bounded(r, -39.2, 110.6))


def tx730_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, -0.37), lambda r: bounded(r, -41.4, 87.5))


def tx939_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, -0.13), lambda r: bounded(r, -42.2, 93.0))


def bx721_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0091), lambda r: shifted(r, -0.11), lambda r: bounded(r, -49.2, 85.5))


def bx518_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9999), lambda r: shifted(r, -0.44), lambda r: bounded(r, -23.5, 105.7))


def tx871_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, 0.59), lambda r: bounded(r, -41.5, 91.5))


def hx348_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, -0.26), lambda r: bounded(r, -59.7, 105.9))


def bx134_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0078), lambda r: shifted(r, 0.28), lambda r: bounded(r, -46.4, 118.5))


def hx552_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, 0.34), lambda r: bounded(r, -38.3, 105.0))


def hx625_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, -0.48), lambda r: bounded(r, -59.9, 81.8))


def hx579_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, -0.34), lambda r: bounded(r, -23.0, 96.5))


def tx505_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9931), lambda r: shifted(r, -0.28), lambda r: bounded(r, -35.4, 106.9))


def hx478_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9966), lambda r: shifted(r, 0.3), lambda r: bounded(r, -58.4, 112.3))


def ax209_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, 0.52), lambda r: bounded(r, -38.4, 94.1))


def px973_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9877), lambda r: shifted(r, -0.43), lambda r: bounded(r, -44.2, 117.4))


def ax775_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, 0.04), lambda r: bounded(r, -58.9, 106.3))


def hx930_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.989), lambda r: shifted(r, -0.13), lambda r: bounded(r, -54.3, 90.1))


def bx406_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, -0.24), lambda r: bounded(r, -58.4, 82.9))


def px669_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, 0.04), lambda r: bounded(r, -53.4, 98.1))


def px229_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0024), lambda r: shifted(r, -0.08), lambda r: bounded(r, -47.8, 99.2))


def bx43_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, 0.06), lambda r: bounded(r, -55.8, 105.8))


def tx879_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, 0.06), lambda r: bounded(r, -48.7, 115.1))


def wx678_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, 0.58), lambda r: bounded(r, -28.6, 117.6))


def bx536_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, -0.19), lambda r: bounded(r, -54.1, 88.8))


def tx189_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, -0.19), lambda r: bounded(r, -59.9, 112.2))


def bx751_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9969), lambda r: shifted(r, -0.24), lambda r: bounded(r, -24.0, 101.4))


def tx98_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0104), lambda r: shifted(r, -0.6), lambda r: bounded(r, -32.8, 101.7))


def ax103_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, -0.02), lambda r: bounded(r, -26.1, 115.8))


def hx619_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9928), lambda r: shifted(r, -0.13), lambda r: bounded(r, -40.4, 114.9))


def px19_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0058), lambda r: shifted(r, 0.25), lambda r: bounded(r, -48.5, 101.8))


def tx408_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, 0.13), lambda r: bounded(r, -48.4, 104.1))


def tx168_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, -0.36), lambda r: bounded(r, -40.7, 105.1))


def bx253_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9912), lambda r: shifted(r, 0.38), lambda r: bounded(r, -37.7, 108.7))


def ax528_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, 0.2), lambda r: bounded(r, -25.4, 102.9))


def px591_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, -0.57), lambda r: bounded(r, -59.7, 117.5))


def bx183_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9913), lambda r: shifted(r, 0.5), lambda r: bounded(r, -24.3, 82.0))


def tx599_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9868), lambda r: shifted(r, 0.58), lambda r: bounded(r, -27.7, 106.0))


def wx452_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, -0.37), lambda r: bounded(r, -53.4, 98.9))


def ax980_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, 0.31), lambda r: bounded(r, -53.1, 89.0))


def wx318_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0111), lambda r: shifted(r, 0.53), lambda r: bounded(r, -58.5, 83.3))


def px514_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0088), lambda r: shifted(r, -0.48), lambda r: bounded(r, -22.6, 118.6))


def px216_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9953), lambda r: shifted(r, 0.23), lambda r: bounded(r, -22.2, 99.3))


def ax995_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, -0.52), lambda r: bounded(r, -41.5, 111.7))


def wx271_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, 0.3), lambda r: bounded(r, -35.5, 91.9))


def tx869_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, -0.24), lambda r: bounded(r, -48.7, 104.7))


def ax232_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, 0.05), lambda r: bounded(r, -29.6, 107.7))


def wx596_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, -0.18), lambda r: bounded(r, -50.6, 98.1))


def bx928_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, -0.2), lambda r: bounded(r, -55.9, 93.9))


def hx207_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, 0.25), lambda r: bounded(r, -23.2, 92.1))


def wx931_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9905), lambda r: shifted(r, -0.24), lambda r: bounded(r, -38.7, 111.3))


def tx849_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, -0.02), lambda r: bounded(r, -27.8, 117.5))


def bx438_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9859), lambda r: shifted(r, -0.35), lambda r: bounded(r, -21.4, 103.6))


def bx881_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, 0.05), lambda r: bounded(r, -23.8, 84.6))


def hx967_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0071), lambda r: shifted(r, -0.51), lambda r: bounded(r, -56.6, 86.4))


def hx422_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, -0.35), lambda r: bounded(r, -25.8, 83.1))


def ax549_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0), lambda r: shifted(r, 0.11), lambda r: bounded(r, -25.9, 106.2))


def ax661_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9872), lambda r: shifted(r, -0.04), lambda r: bounded(r, -20.9, 86.0))


def tx219_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.36), lambda r: bounded(r, -37.5, 115.0))


def px582_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, -0.52), lambda r: bounded(r, -38.5, 113.9))


def tx498_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0032), lambda r: shifted(r, -0.45), lambda r: bounded(r, -38.5, 94.5))


def hx618_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, 0.19), lambda r: bounded(r, -37.1, 95.2))


def bx217_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, 0.32), lambda r: bounded(r, -28.0, 87.8))


def ax948_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.14), lambda r: bounded(r, -50.9, 102.7))


def bx992_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9889), lambda r: shifted(r, -0.38), lambda r: bounded(r, -38.1, 91.5))


def hx671_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, -0.27), lambda r: bounded(r, -54.9, 83.7))


def bx475_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9985), lambda r: shifted(r, -0.13), lambda r: bounded(r, -52.2, 111.8))


def tx970_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, 0.16), lambda r: bounded(r, -47.6, 90.5))


def hx634_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, -0.48), lambda r: bounded(r, -44.6, 106.1))


def ax671_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0052), lambda r: shifted(r, -0.19), lambda r: bounded(r, -46.7, 85.1))


def px979_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, 0.44), lambda r: bounded(r, -59.6, 97.7))


def tx414_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, -0.11), lambda r: bounded(r, -56.9, 81.7))


def tx812_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.006), lambda r: shifted(r, 0.44), lambda r: bounded(r, -52.2, 101.7))


def tx434_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, 0.44), lambda r: bounded(r, -45.9, 100.0))


def wx297_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, 0.0), lambda r: bounded(r, -28.9, 108.7))


def wx193_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0053), lambda r: shifted(r, 0.29), lambda r: bounded(r, -23.8, 113.2))


def tx912_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0089), lambda r: shifted(r, 0.14), lambda r: bounded(r, -54.2, 113.1))


def ax295_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.21), lambda r: bounded(r, -48.2, 105.9))


def ax43_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0039), lambda r: shifted(r, -0.35), lambda r: bounded(r, -51.0, 99.5))


def bx491_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, -0.45), lambda r: bounded(r, -21.9, 80.9))


def tx591_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9893), lambda r: shifted(r, -0.01), lambda r: bounded(r, -20.8, 101.5))


def wx885_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, -0.45), lambda r: bounded(r, -32.8, 97.1))


def px304_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9925), lambda r: shifted(r, 0.02), lambda r: bounded(r, -29.4, 108.2))


def ax800_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0064), lambda r: shifted(r, -0.26), lambda r: bounded(r, -47.0, 111.1))


def tx215_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, -0.28), lambda r: bounded(r, -37.5, 98.6))


def hx230_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0134), lambda r: shifted(r, -0.04), lambda r: bounded(r, -57.9, 105.5))


def hx98_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0029), lambda r: shifted(r, -0.58), lambda r: bounded(r, -21.7, 102.0))


def ax348_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9905), lambda r: shifted(r, 0.36), lambda r: bounded(r, -23.4, 102.3))


def hx40_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, 0.22), lambda r: bounded(r, -51.2, 89.3))


def px702_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9941), lambda r: shifted(r, 0.5), lambda r: bounded(r, -22.6, 89.9))


def hx104_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, -0.09), lambda r: bounded(r, -20.7, 96.0))


def hx999_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, -0.2), lambda r: bounded(r, -56.4, 94.1))


def px453_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9917), lambda r: shifted(r, 0.56), lambda r: bounded(r, -22.9, 83.0))


def px653_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, 0.03), lambda r: bounded(r, -51.1, 119.4))


def ax886_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9905), lambda r: shifted(r, 0.43), lambda r: bounded(r, -26.6, 110.6))


def hx262_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, -0.4), lambda r: bounded(r, -34.1, 108.9))


def px341_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.015), lambda r: shifted(r, -0.23), lambda r: bounded(r, -46.9, 94.2))


def px149_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, -0.51), lambda r: bounded(r, -28.8, 109.6))


def wx489_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9967), lambda r: shifted(r, 0.03), lambda r: bounded(r, -29.9, 107.2))


def bx732_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9875), lambda r: shifted(r, -0.59), lambda r: bounded(r, -55.9, 102.2))


def tx989_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, -0.4), lambda r: bounded(r, -52.9, 85.9))


def ax76_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, 0.32), lambda r: bounded(r, -52.7, 87.0))


def wx704_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, -0.53), lambda r: bounded(r, -32.0, 88.5))


def px553_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9959), lambda r: shifted(r, 0.36), lambda r: bounded(r, -30.0, 89.4))


def bx786_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0094), lambda r: shifted(r, 0.55), lambda r: bounded(r, -47.9, 90.6))


def bx429_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9883), lambda r: shifted(r, 0.41), lambda r: bounded(r, -56.2, 91.1))


def ax197_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9876), lambda r: shifted(r, 0.21), lambda r: bounded(r, -54.4, 115.2))


def tx791_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0046), lambda r: shifted(r, -0.52), lambda r: bounded(r, -43.3, 90.5))


def wx515_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.998), lambda r: shifted(r, -0.15), lambda r: bounded(r, -50.0, 88.6))


def px610_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9987), lambda r: shifted(r, -0.13), lambda r: bounded(r, -36.7, 90.5))


def tx900_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9887), lambda r: shifted(r, 0.44), lambda r: bounded(r, -55.6, 110.2))


def hx526_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0095), lambda r: shifted(r, -0.4), lambda r: bounded(r, -56.0, 83.3))


def tx305_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9946), lambda r: shifted(r, 0.49), lambda r: bounded(r, -24.5, 88.3))


def bx299_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9981), lambda r: shifted(r, -0.56), lambda r: bounded(r, -32.2, 89.7))


def px915_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, -0.28), lambda r: bounded(r, -33.6, 81.7))


def bx359_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9942), lambda r: shifted(r, -0.14), lambda r: bounded(r, -25.0, 119.9))


def wx326_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, 0.04), lambda r: bounded(r, -21.8, 113.1))


def wx205_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9936), lambda r: shifted(r, -0.58), lambda r: bounded(r, -28.7, 108.9))


def wx504_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, -0.58), lambda r: bounded(r, -28.1, 94.6))


def wx398_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0129), lambda r: shifted(r, 0.56), lambda r: bounded(r, -39.0, 106.1))


def tx159_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0131), lambda r: shifted(r, 0.25), lambda r: bounded(r, -25.3, 84.6))


def px728_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, -0.04), lambda r: bounded(r, -37.0, 89.6))


def ax965_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, -0.0), lambda r: bounded(r, -57.8, 90.4))


def tx488_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9932), lambda r: shifted(r, -0.46), lambda r: bounded(r, -37.8, 96.9))


def wx886_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9922), lambda r: shifted(r, 0.45), lambda r: bounded(r, -58.7, 91.3))


def ax326_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0075), lambda r: shifted(r, -0.58), lambda r: bounded(r, -41.7, 96.5))


def tx114_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, 0.12), lambda r: bounded(r, -25.2, 110.1))


def hx507_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, -0.39), lambda r: bounded(r, -41.8, 98.9))


def tx844_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0128), lambda r: shifted(r, -0.03), lambda r: bounded(r, -28.4, 87.9))


def ax682_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, -0.21), lambda r: bounded(r, -31.4, 80.1))


def tx388_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, -0.15), lambda r: bounded(r, -43.8, 103.6))


def hx488_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, -0.46), lambda r: bounded(r, -32.9, 114.1))


def tx500_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9907), lambda r: shifted(r, 0.22), lambda r: bounded(r, -27.2, 97.7))


def hx365_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9972), lambda r: shifted(r, -0.53), lambda r: bounded(r, -39.5, 89.6))


def tx145_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.008), lambda r: shifted(r, 0.58), lambda r: bounded(r, -50.2, 86.5))


def tx595_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.003), lambda r: shifted(r, 0.14), lambda r: bounded(r, -39.6, 90.8))


def wx437_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, 0.31), lambda r: bounded(r, -58.6, 113.2))


def hx73_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, 0.19), lambda r: bounded(r, -29.6, 104.9))


def hx260_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9919), lambda r: shifted(r, -0.07), lambda r: bounded(r, -47.0, 118.9))


def tx492_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0147), lambda r: shifted(r, -0.59), lambda r: bounded(r, -36.6, 117.2))


def bx113_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9915), lambda r: shifted(r, 0.6), lambda r: bounded(r, -52.7, 85.5))


def tx976_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, -0.36), lambda r: bounded(r, -37.7, 91.3))


def px527_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, -0.26), lambda r: bounded(r, -38.5, 117.8))


def tx264_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0007), lambda r: shifted(r, -0.19), lambda r: bounded(r, -44.4, 86.2))


def hx503_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9979), lambda r: shifted(r, 0.09), lambda r: bounded(r, -49.2, 117.1))


def px215_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0026), lambda r: shifted(r, -0.04), lambda r: bounded(r, -37.8, 103.1))


def px790_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9865), lambda r: shifted(r, 0.46), lambda r: bounded(r, -56.0, 95.6))


def px267_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0056), lambda r: shifted(r, 0.16), lambda r: bounded(r, -35.7, 85.3))


def bx815_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9884), lambda r: shifted(r, -0.43), lambda r: bounded(r, -40.4, 107.8))


def px287_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9948), lambda r: shifted(r, 0.43), lambda r: bounded(r, -47.9, 84.6))


def tx891_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0004), lambda r: shifted(r, 0.07), lambda r: bounded(r, -55.3, 108.0))


def hx21_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0147), lambda r: shifted(r, 0.38), lambda r: bounded(r, -20.8, 83.7))


def px51_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, -0.42), lambda r: bounded(r, -47.0, 85.0))


def tx373_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, -0.2), lambda r: bounded(r, -33.1, 105.3))


def px946_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0132), lambda r: shifted(r, -0.41), lambda r: bounded(r, -32.4, 87.8))


def bx365_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9954), lambda r: shifted(r, 0.17), lambda r: bounded(r, -37.4, 111.8))


def hx280_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0108), lambda r: shifted(r, -0.49), lambda r: bounded(r, -32.3, 90.0))


def tx815_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0049), lambda r: shifted(r, 0.44), lambda r: bounded(r, -52.3, 119.4))


def wx252_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, 0.31), lambda r: bounded(r, -30.6, 111.0))


def px587_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0069), lambda r: shifted(r, -0.31), lambda r: bounded(r, -20.2, 85.6))


def wx615_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0051), lambda r: shifted(r, 0.54), lambda r: bounded(r, -46.1, 111.5))


def wx703_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0084), lambda r: shifted(r, 0.15), lambda r: bounded(r, -52.5, 93.9))


def hx836_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, 0.33), lambda r: bounded(r, -20.9, 88.0))


def tx93_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, 0.28), lambda r: bounded(r, -52.7, 93.1))


def tx481_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.002), lambda r: shifted(r, -0.46), lambda r: bounded(r, -55.4, 86.0))


def px794_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.02), lambda r: bounded(r, -35.1, 84.0))


def hx527_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9951), lambda r: shifted(r, 0.45), lambda r: bounded(r, -36.8, 85.6))


def ax586_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, -0.59), lambda r: bounded(r, -56.1, 106.0))


def px556_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0086), lambda r: shifted(r, 0.06), lambda r: bounded(r, -28.2, 84.9))


def wx534_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0118), lambda r: shifted(r, 0.26), lambda r: bounded(r, -47.4, 109.8))


def ax980_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, 0.07), lambda r: bounded(r, -48.7, 80.4))


def bx652_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.011), lambda r: shifted(r, -0.51), lambda r: bounded(r, -47.6, 88.1))


def tx4_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, -0.38), lambda r: bounded(r, -35.9, 90.2))


def hx42_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.35), lambda r: bounded(r, -50.4, 89.8))


def px145_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, 0.41), lambda r: bounded(r, -47.7, 95.2))


def hx11_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9931), lambda r: shifted(r, -0.26), lambda r: bounded(r, -24.4, 101.1))


def bx503_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, 0.53), lambda r: bounded(r, -28.5, 98.3))


def bx271_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, -0.26), lambda r: bounded(r, -33.7, 116.0))


def ax502_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9929), lambda r: shifted(r, -0.36), lambda r: bounded(r, -56.0, 108.1))


def tx77_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, -0.39), lambda r: bounded(r, -44.2, 90.5))


def px378_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0076), lambda r: shifted(r, 0.2), lambda r: bounded(r, -54.4, 115.4))


def tx933_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, -0.15), lambda r: bounded(r, -37.7, 117.7))


def wx457_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, -0.04), lambda r: bounded(r, -36.7, 97.8))


def bx796_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, -0.08), lambda r: bounded(r, -59.8, 94.2))


def wx23_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9938), lambda r: shifted(r, 0.56), lambda r: bounded(r, -22.7, 89.0))


def ax995_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, -0.49), lambda r: bounded(r, -22.7, 104.5))


def hx291_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, -0.04), lambda r: bounded(r, -35.5, 91.8))


def ax771_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.99), lambda r: shifted(r, 0.05), lambda r: bounded(r, -47.4, 111.5))


def ax505_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, 0.51), lambda r: bounded(r, -49.3, 117.5))


def tx897_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, -0.14), lambda r: bounded(r, -44.1, 82.0))


def tx141_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, 0.25), lambda r: bounded(r, -24.1, 109.9))


def wx813_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9978), lambda r: shifted(r, 0.22), lambda r: bounded(r, -33.3, 102.6))


def bx457_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, 0.09), lambda r: bounded(r, -45.1, 83.3))


def wx723_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, -0.08), lambda r: bounded(r, -24.3, 113.6))


def hx334_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, 0.5), lambda r: bounded(r, -49.7, 99.3))


def ax616_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, -0.47), lambda r: bounded(r, -34.4, 91.2))


def ax650_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9947), lambda r: shifted(r, -0.13), lambda r: bounded(r, -26.3, 84.4))


def ax337_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9892), lambda r: shifted(r, -0.19), lambda r: bounded(r, -35.9, 116.9))


def bx704_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9993), lambda r: shifted(r, -0.38), lambda r: bounded(r, -25.8, 104.1))


def tx655_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0022), lambda r: shifted(r, 0.11), lambda r: bounded(r, -52.2, 118.3))


def wx293_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0117), lambda r: shifted(r, 0.14), lambda r: bounded(r, -54.9, 81.6))


def px809_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9904), lambda r: shifted(r, -0.21), lambda r: bounded(r, -37.9, 85.9))


def wx403_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, 0.59), lambda r: bounded(r, -39.7, 87.1))


def ax944_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9886), lambda r: shifted(r, -0.48), lambda r: bounded(r, -38.7, 98.0))


def tx456_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, -0.38), lambda r: bounded(r, -44.0, 103.9))


def ax433_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9857), lambda r: shifted(r, 0.02), lambda r: bounded(r, -56.4, 111.8))


def px325_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0102), lambda r: shifted(r, -0.6), lambda r: bounded(r, -57.1, 94.8))


def hx372_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9995), lambda r: shifted(r, -0.43), lambda r: bounded(r, -21.5, 82.0))


def px9_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0061), lambda r: shifted(r, 0.43), lambda r: bounded(r, -23.5, 97.5))


def ax544_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0059), lambda r: shifted(r, -0.57), lambda r: bounded(r, -29.9, 100.7))


def tx973_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0002), lambda r: shifted(r, -0.32), lambda r: bounded(r, -34.1, 98.5))


def px683_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0141), lambda r: shifted(r, 0.54), lambda r: bounded(r, -47.6, 98.4))


def tx238_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, -0.25), lambda r: bounded(r, -24.0, 87.6))


def ax657_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9902), lambda r: shifted(r, -0.14), lambda r: bounded(r, -51.0, 100.9))


def bx247_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9983), lambda r: shifted(r, -0.58), lambda r: bounded(r, -54.8, 115.6))


def tx428_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, -0.27), lambda r: bounded(r, -52.3, 82.4))


def ax294_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.012), lambda r: shifted(r, 0.38), lambda r: bounded(r, -27.2, 113.5))


def wx860_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, -0.42), lambda r: bounded(r, -45.8, 100.4))


def hx57_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0074), lambda r: shifted(r, -0.09), lambda r: bounded(r, -30.8, 86.6))


def ax967_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9861), lambda r: shifted(r, -0.26), lambda r: bounded(r, -48.4, 112.4))


def px805_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, -0.15), lambda r: bounded(r, -34.4, 89.6))


def px946_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, 0.16), lambda r: bounded(r, -45.4, 88.6))


def wx970_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, -0.06), lambda r: bounded(r, -42.1, 113.0))


def tx858_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9911), lambda r: shifted(r, 0.57), lambda r: bounded(r, -25.5, 81.6))


def px369_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9968), lambda r: shifted(r, 0.39), lambda r: bounded(r, -21.9, 103.2))


def wx88_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0005), lambda r: shifted(r, 0.37), lambda r: bounded(r, -42.8, 94.5))


def wx328_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9897), lambda r: shifted(r, -0.58), lambda r: bounded(r, -30.7, 99.8))


def wx562_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, 0.35), lambda r: bounded(r, -60.0, 115.6))


def wx164_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, -0.49), lambda r: bounded(r, -36.4, 118.4))


def px641_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9994), lambda r: shifted(r, 0.2), lambda r: bounded(r, -47.2, 112.3))


def px41_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0001), lambda r: shifted(r, 0.17), lambda r: bounded(r, -33.5, 114.5))


def wx806_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, -0.28), lambda r: bounded(r, -26.3, 87.3))


def ax100_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9957), lambda r: shifted(r, 0.46), lambda r: bounded(r, -23.4, 109.2))


def wx252_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9958), lambda r: shifted(r, -0.35), lambda r: bounded(r, -37.8, 97.9))


def wx501_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, -0.37), lambda r: bounded(r, -23.0, 87.9))


def ax754_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0092), lambda r: shifted(r, 0.39), lambda r: bounded(r, -47.6, 115.7))


def tx565_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9873), lambda r: shifted(r, -0.06), lambda r: bounded(r, -37.0, 97.7))


def bx807_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0033), lambda r: shifted(r, 0.13), lambda r: bounded(r, -29.7, 119.1))


def ax658_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9908), lambda r: shifted(r, -0.52), lambda r: bounded(r, -31.6, 117.6))


def bx327_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.997), lambda r: shifted(r, 0.48), lambda r: bounded(r, -54.3, 86.9))


def ax133_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.38), lambda r: bounded(r, -53.3, 119.4))


def hx540_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, 0.2), lambda r: bounded(r, -55.2, 92.3))


def bx513_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0046), lambda r: shifted(r, -0.06), lambda r: bounded(r, -45.4, 98.9))


def bx155_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0018), lambda r: shifted(r, -0.48), lambda r: bounded(r, -45.6, 118.0))


def tx476_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, 0.31), lambda r: bounded(r, -21.6, 104.1))


def wx817_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0054), lambda r: shifted(r, -0.02), lambda r: bounded(r, -22.7, 116.1))


def px975_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0028), lambda r: shifted(r, 0.14), lambda r: bounded(r, -34.3, 98.9))


def tx995_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, 0.25), lambda r: bounded(r, -53.2, 109.8))


def tx769_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0019), lambda r: shifted(r, 0.19), lambda r: bounded(r, -31.8, 82.9))


def px232_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.01), lambda r: shifted(r, -0.5), lambda r: bounded(r, -32.3, 82.9))


def wx355_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9955), lambda r: shifted(r, 0.58), lambda r: bounded(r, -54.7, 107.3))


def px808_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.993), lambda r: shifted(r, -0.06), lambda r: bounded(r, -55.7, 87.9))


def bx363_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0035), lambda r: shifted(r, -0.49), lambda r: bounded(r, -42.8, 102.7))


def ax933_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.004), lambda r: shifted(r, -0.49), lambda r: bounded(r, -58.6, 97.5))


def hx26_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.992), lambda r: shifted(r, 0.51), lambda r: bounded(r, -55.6, 98.2))


def hx584_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0044), lambda r: shifted(r, -0.56), lambda r: bounded(r, -53.3, 103.7))


def ax881_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9926), lambda r: shifted(r, -0.34), lambda r: bounded(r, -40.6, 110.5))


def px936_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, 0.09), lambda r: bounded(r, -53.7, 88.6))


def px269_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9891), lambda r: shifted(r, 0.0), lambda r: bounded(r, -20.1, 97.0))


def px617_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.28), lambda r: bounded(r, -21.2, 117.7))


def bx488_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, 0.07), lambda r: bounded(r, -59.9, 99.3))


def px63_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0081), lambda r: shifted(r, -0.28), lambda r: bounded(r, -58.3, 82.5))


def tx814_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9896), lambda r: shifted(r, -0.03), lambda r: bounded(r, -52.3, 93.4))


def tx257_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, -0.48), lambda r: bounded(r, -20.7, 114.4))


def wx274_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.996), lambda r: shifted(r, 0.16), lambda r: bounded(r, -50.7, 100.0))


def tx271_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9858), lambda r: shifted(r, -0.06), lambda r: bounded(r, -53.6, 80.1))


def px899_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0126), lambda r: shifted(r, 0.13), lambda r: bounded(r, -45.9, 106.9))


def ax950_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9914), lambda r: shifted(r, 0.17), lambda r: bounded(r, -29.1, 105.2))


def wx65_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0097), lambda r: shifted(r, -0.49), lambda r: bounded(r, -46.9, 86.8))


def tx878_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9853), lambda r: shifted(r, -0.39), lambda r: bounded(r, -50.0, 95.8))


def hx898_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0106), lambda r: shifted(r, 0.37), lambda r: bounded(r, -59.5, 92.7))


def wx202_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, -0.53), lambda r: bounded(r, -24.2, 94.5))


def tx331_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9894), lambda r: shifted(r, 0.1), lambda r: bounded(r, -42.0, 108.4))


def px157_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0109), lambda r: shifted(r, 0.32), lambda r: bounded(r, -35.7, 89.0))


def bx952_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0112), lambda r: shifted(r, 0.31), lambda r: bounded(r, -41.0, 110.5))


def tx248_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0098), lambda r: shifted(r, 0.05), lambda r: bounded(r, -22.3, 100.8))


def bx162_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0125), lambda r: shifted(r, 0.15), lambda r: bounded(r, -39.2, 112.1))


def bx330_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9895), lambda r: shifted(r, -0.16), lambda r: bounded(r, -57.7, 114.0))


def px664_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9901), lambda r: shifted(r, -0.49), lambda r: bounded(r, -30.2, 98.3))


def px981_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9871), lambda r: shifted(r, -0.58), lambda r: bounded(r, -28.9, 104.1))


def px164_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9989), lambda r: shifted(r, 0.55), lambda r: bounded(r, -35.7, 91.3))


def px113_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9882), lambda r: shifted(r, 0.51), lambda r: bounded(r, -59.2, 107.1))


def hx798_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.009), lambda r: shifted(r, -0.56), lambda r: bounded(r, -39.6, 106.4))


def tx587_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0023), lambda r: shifted(r, 0.28), lambda r: bounded(r, -43.1, 85.5))


def px326_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0057), lambda r: shifted(r, -0.05), lambda r: bounded(r, -35.5, 114.3))


def px293_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0048), lambda r: shifted(r, -0.24), lambda r: bounded(r, -51.5, 99.1))


def bx570_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9854), lambda r: shifted(r, -0.35), lambda r: bounded(r, -24.6, 80.8))


def tx935_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0136), lambda r: shifted(r, 0.22), lambda r: bounded(r, -29.3, 87.2))


def bx161_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, 0.2), lambda r: bounded(r, -50.8, 107.2))


def ax506_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, -0.42), lambda r: bounded(r, -21.1, 106.2))


def px812_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9934), lambda r: shifted(r, -0.19), lambda r: bounded(r, -29.3, 86.0))


def ax854_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9879), lambda r: shifted(r, 0.15), lambda r: bounded(r, -20.0, 87.8))


def bx798_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0138), lambda r: shifted(r, -0.55), lambda r: bounded(r, -28.3, 111.8))


def px500_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, -0.22), lambda r: bounded(r, -56.0, 91.6))


def px689_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0031), lambda r: shifted(r, -0.45), lambda r: bounded(r, -34.3, 89.9))


def hx453_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, 0.03), lambda r: bounded(r, -41.5, 116.7))


def ax848_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0068), lambda r: shifted(r, 0.42), lambda r: bounded(r, -44.6, 114.7))


def tx474_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0142), lambda r: shifted(r, 0.32), lambda r: bounded(r, -26.2, 101.0))


def hx654_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.001), lambda r: shifted(r, 0.43), lambda r: bounded(r, -54.2, 101.2))


def wx967_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9956), lambda r: shifted(r, -0.5), lambda r: bounded(r, -26.4, 91.7))


def wx589_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.999), lambda r: shifted(r, -0.28), lambda r: bounded(r, -55.3, 117.5))


def tx150_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9945), lambda r: shifted(r, -0.26), lambda r: bounded(r, -42.0, 116.6))


def hx354_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0017), lambda r: shifted(r, 0.42), lambda r: bounded(r, -53.9, 101.0))


def wx138_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.986), lambda r: shifted(r, -0.01), lambda r: bounded(r, -55.4, 99.5))


def ax524_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9982), lambda r: shifted(r, 0.0), lambda r: bounded(r, -29.9, 89.0))


def bx37_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9923), lambda r: shifted(r, -0.54), lambda r: bounded(r, -26.4, 80.8))


def tx974_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9937), lambda r: shifted(r, -0.13), lambda r: bounded(r, -49.8, 118.9))


def tx457_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0034), lambda r: shifted(r, 0.51), lambda r: bounded(r, -58.8, 114.8))


def bx507_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0043), lambda r: shifted(r, -0.3), lambda r: bounded(r, -55.3, 105.4))


def px141_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9952), lambda r: shifted(r, 0.2), lambda r: bounded(r, -35.6, 93.9))


def px795_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0045), lambda r: shifted(r, 0.15), lambda r: bounded(r, -50.1, 95.9))


def ax550_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0123), lambda r: shifted(r, -0.25), lambda r: bounded(r, -38.4, 89.7))


def ax481_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0041), lambda r: shifted(r, -0.37), lambda r: bounded(r, -41.9, 96.1))


def hx753_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9863), lambda r: shifted(r, -0.07), lambda r: bounded(r, -49.8, 86.5))


def ax350_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0016), lambda r: shifted(r, 0.55), lambda r: bounded(r, -52.7, 106.0))


def ax322_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0087), lambda r: shifted(r, -0.45), lambda r: bounded(r, -36.4, 90.6))


def ax67_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.995), lambda r: shifted(r, 0.01), lambda r: bounded(r, -38.3, 117.7))


def px706_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0014), lambda r: shifted(r, -0.11), lambda r: bounded(r, -35.4, 89.2))


def ax226_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0124), lambda r: shifted(r, 0.51), lambda r: bounded(r, -28.5, 89.4))


def tx43_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0085), lambda r: shifted(r, -0.01), lambda r: bounded(r, -30.5, 83.2))


def hx926_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9971), lambda r: shifted(r, 0.44), lambda r: bounded(r, -53.1, 98.1))


def ax772_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9921), lambda r: shifted(r, 0.18), lambda r: bounded(r, -50.8, 84.1))


def wx828_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0008), lambda r: shifted(r, 0.27), lambda r: bounded(r, -28.6, 99.6))


def ax202_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0079), lambda r: shifted(r, 0.37), lambda r: bounded(r, -27.3, 110.4))


def ax695_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.9976), lambda r: shifted(r, 0.31), lambda r: bounded(r, -46.6, 90.7))


def bx127_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0149), lambda r: shifted(r, -0.12), lambda r: bounded(r, -45.6, 89.4))


def wx480_r3(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0103), lambda r: shifted(r, 0.43), lambda r: bounded(r, -47.3, 98.4))


def tx60_r2(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.991), lambda r: shifted(r, 0.25), lambda r: bounded(r, -36.3, 96.6))


def hx181_r4(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 1.0015), lambda r: shifted(r, -0.23), lambda r: bounded(r, -22.4, 118.7))


def bx21_r1(reading: Reading) -> Reading:
    return pipe(reading, lambda r: scaled(r, 0.987), lambda r: shifted(r, -0.56), lambda r: bounded(r, -40.0, 116.0))


MODELS: dict[str, Adapter] = {
    "delta/wx637-r2": wx637_r2,
    "delta/hx427-r4": hx427_r4,
    "delta/ax412-r2": ax412_r2,
    "delta/tx413-r3": tx413_r3,
    "delta/tx662-r3": tx662_r3,
    "delta/ax120-r3": ax120_r3,
    "delta/wx742-r4": wx742_r4,
    "delta/px690-r1": px690_r1,
    "delta/bx196-r4": bx196_r4,
    "delta/ax947-r3": ax947_r3,
    "delta/bx643-r2": bx643_r2,
    "delta/hx531-r1": hx531_r1,
    "delta/hx628-r4": hx628_r4,
    "delta/hx944-r3": hx944_r3,
    "delta/px559-r3": px559_r3,
    "delta/wx286-r2": wx286_r2,
    "delta/px920-r3": px920_r3,
    "delta/ax302-r1": ax302_r1,
    "delta/ax33-r3": ax33_r3,
    "delta/tx333-r1": tx333_r1,
    "delta/tx839-r2": tx839_r2,
    "delta/wx478-r3": wx478_r3,
    "delta/px408-r2": px408_r2,
    "delta/px391-r1": px391_r1,
    "delta/tx136-r4": tx136_r4,
    "delta/wx565-r3": wx565_r3,
    "delta/hx430-r3": hx430_r3,
    "delta/px333-r1": px333_r1,
    "delta/bx149-r3": bx149_r3,
    "delta/hx151-r3": hx151_r3,
    "delta/ax863-r4": ax863_r4,
    "delta/hx18-r2": hx18_r2,
    "delta/bx457-r3": bx457_r3,
    "delta/px25-r2": px25_r2,
    "delta/wx934-r2": wx934_r2,
    "delta/ax379-r1": ax379_r1,
    "delta/px762-r3": px762_r3,
    "delta/px859-r4": px859_r4,
    "delta/hx875-r3": hx875_r3,
    "delta/ax573-r4": ax573_r4,
    "delta/bx323-r3": bx323_r3,
    "delta/ax430-r3": ax430_r3,
    "delta/ax796-r1": ax796_r1,
    "delta/ax716-r3": ax716_r3,
    "delta/ax851-r1": ax851_r1,
    "delta/px11-r1": px11_r1,
    "delta/ax80-r1": ax80_r1,
    "delta/bx281-r1": bx281_r1,
    "delta/bx96-r3": bx96_r3,
    "delta/ax958-r1": ax958_r1,
    "delta/wx456-r4": wx456_r4,
    "delta/ax950-r3": ax950_r3,
    "delta/hx776-r3": hx776_r3,
    "delta/bx831-r3": bx831_r3,
    "delta/wx137-r1": wx137_r1,
    "delta/wx544-r4": wx544_r4,
    "delta/bx497-r3": bx497_r3,
    "delta/px375-r3": px375_r3,
    "delta/ax879-r2": ax879_r2,
    "delta/ax545-r3": ax545_r3,
    "delta/ax984-r2": ax984_r2,
    "delta/wx587-r1": wx587_r1,
    "delta/ax157-r1": ax157_r1,
    "delta/tx499-r4": tx499_r4,
    "delta/bx328-r3": bx328_r3,
    "delta/ax526-r2": ax526_r2,
    "delta/ax700-r3": ax700_r3,
    "delta/px233-r2": px233_r2,
    "delta/px291-r3": px291_r3,
    "delta/wx38-r3": wx38_r3,
    "delta/px561-r2": px561_r2,
    "delta/ax430-r2": ax430_r2,
    "delta/px999-r1": px999_r1,
    "delta/bx85-r4": bx85_r4,
    "delta/hx386-r1": hx386_r1,
    "delta/tx233-r4": tx233_r4,
    "delta/ax721-r1": ax721_r1,
    "delta/wx412-r2": wx412_r2,
    "delta/hx157-r2": hx157_r2,
    "delta/tx173-r1": tx173_r1,
    "delta/bx701-r3": bx701_r3,
    "delta/ax272-r4": ax272_r4,
    "delta/ax912-r3": ax912_r3,
    "delta/tx235-r4": tx235_r4,
    "delta/ax78-r4": ax78_r4,
    "delta/hx153-r4": hx153_r4,
    "delta/wx957-r4": wx957_r4,
    "delta/px105-r3": px105_r3,
    "delta/hx234-r2": hx234_r2,
    "delta/wx12-r2": wx12_r2,
    "delta/px880-r1": px880_r1,
    "delta/hx813-r4": hx813_r4,
    "delta/ax198-r4": ax198_r4,
    "delta/px756-r2": px756_r2,
    "delta/tx15-r4": tx15_r4,
    "delta/tx769-r4": tx769_r4,
    "delta/ax610-r1": ax610_r1,
    "delta/px36-r2": px36_r2,
    "delta/hx73-r3": hx73_r3,
    "delta/wx982-r1": wx982_r1,
    "delta/tx139-r3": tx139_r3,
    "delta/px650-r4": px650_r4,
    "delta/wx215-r4": wx215_r4,
    "delta/wx978-r1": wx978_r1,
    "delta/ax751-r3": ax751_r3,
    "delta/hx393-r4": hx393_r4,
    "delta/px632-r3": px632_r3,
    "delta/hx224-r2": hx224_r2,
    "delta/tx507-r1": tx507_r1,
    "delta/tx362-r2": tx362_r2,
    "delta/ax327-r4": ax327_r4,
    "delta/hx112-r2": hx112_r2,
    "delta/wx737-r3": wx737_r3,
    "delta/hx339-r1": hx339_r1,
    "delta/tx269-r4": tx269_r4,
    "delta/bx797-r3": bx797_r3,
    "delta/hx666-r1": hx666_r1,
    "delta/ax398-r1": ax398_r1,
    "delta/px405-r3": px405_r3,
    "delta/ax283-r2": ax283_r2,
    "delta/wx720-r4": wx720_r4,
    "delta/wx743-r4": wx743_r4,
    "delta/tx634-r1": tx634_r1,
    "delta/tx25-r1": tx25_r1,
    "delta/ax853-r3": ax853_r3,
    "delta/ax587-r2": ax587_r2,
    "delta/tx845-r1": tx845_r1,
    "delta/bx155-r1": bx155_r1,
    "delta/bx6-r2": bx6_r2,
    "delta/tx185-r3": tx185_r3,
    "delta/wx3-r4": wx3_r4,
    "delta/hx283-r4": hx283_r4,
    "delta/tx682-r4": tx682_r4,
    "delta/hx836-r1": hx836_r1,
    "delta/tx409-r1": tx409_r1,
    "delta/tx912-r1": tx912_r1,
    "delta/wx318-r1": wx318_r1,
    "delta/px208-r4": px208_r4,
    "delta/wx857-r2": wx857_r2,
    "delta/ax339-r3": ax339_r3,
    "delta/ax879-r1": ax879_r1,
    "delta/tx943-r2": tx943_r2,
    "delta/px503-r3": px503_r3,
    "delta/bx836-r2": bx836_r2,
    "delta/bx551-r1": bx551_r1,
    "delta/ax508-r2": ax508_r2,
    "delta/px717-r3": px717_r3,
    "delta/wx114-r4": wx114_r4,
    "delta/bx526-r3": bx526_r3,
    "delta/px135-r3": px135_r3,
    "delta/wx963-r3": wx963_r3,
    "delta/wx490-r2": wx490_r2,
    "delta/ax583-r4": ax583_r4,
    "delta/hx262-r4": hx262_r4,
    "delta/ax766-r3": ax766_r3,
    "delta/bx983-r1": bx983_r1,
    "delta/wx960-r4": wx960_r4,
    "delta/hx226-r4": hx226_r4,
    "delta/bx911-r3": bx911_r3,
    "delta/hx816-r3": hx816_r3,
    "delta/tx577-r3": tx577_r3,
    "delta/tx413-r2": tx413_r2,
    "delta/ax70-r1": ax70_r1,
    "delta/ax181-r4": ax181_r4,
    "delta/wx80-r2": wx80_r2,
    "delta/hx876-r4": hx876_r4,
    "delta/ax36-r2": ax36_r2,
    "delta/bx288-r2": bx288_r2,
    "delta/tx914-r1": tx914_r1,
    "delta/tx566-r3": tx566_r3,
    "delta/hx306-r3": hx306_r3,
    "delta/hx278-r3": hx278_r3,
    "delta/ax167-r4": ax167_r4,
    "delta/ax911-r4": ax911_r4,
    "delta/bx372-r3": bx372_r3,
    "delta/px553-r1": px553_r1,
    "delta/ax852-r1": ax852_r1,
    "delta/px870-r1": px870_r1,
    "delta/tx469-r1": tx469_r1,
    "delta/bx670-r3": bx670_r3,
    "delta/bx478-r4": bx478_r4,
    "delta/tx418-r2": tx418_r2,
    "delta/ax439-r1": ax439_r1,
    "delta/px259-r3": px259_r3,
    "delta/px926-r2": px926_r2,
    "delta/wx686-r1": wx686_r1,
    "delta/px222-r3": px222_r3,
    "delta/hx203-r1": hx203_r1,
    "delta/hx133-r4": hx133_r4,
    "delta/hx693-r2": hx693_r2,
    "delta/wx932-r1": wx932_r1,
    "delta/wx956-r1": wx956_r1,
    "delta/hx297-r2": hx297_r2,
    "delta/ax497-r3": ax497_r3,
    "delta/hx119-r4": hx119_r4,
    "delta/wx248-r1": wx248_r1,
    "delta/px566-r1": px566_r1,
    "delta/ax750-r4": ax750_r4,
    "delta/tx368-r3": tx368_r3,
    "delta/bx29-r4": bx29_r4,
    "delta/hx403-r3": hx403_r3,
    "delta/bx915-r1": bx915_r1,
    "delta/ax228-r3": ax228_r3,
    "delta/px281-r3": px281_r3,
    "delta/tx14-r1": tx14_r1,
    "delta/hx735-r3": hx735_r3,
    "delta/bx41-r2": bx41_r2,
    "delta/ax220-r2": ax220_r2,
    "delta/tx588-r4": tx588_r4,
    "delta/bx995-r4": bx995_r4,
    "delta/bx652-r4": bx652_r4,
    "delta/tx531-r1": tx531_r1,
    "delta/wx602-r2": wx602_r2,
    "delta/ax201-r1": ax201_r1,
    "delta/ax488-r1": ax488_r1,
    "delta/ax314-r2": ax314_r2,
    "delta/wx636-r2": wx636_r2,
    "delta/ax325-r2": ax325_r2,
    "delta/hx475-r3": hx475_r3,
    "delta/px782-r3": px782_r3,
    "delta/bx339-r4": bx339_r4,
    "delta/px99-r3": px99_r3,
    "delta/wx670-r3": wx670_r3,
    "delta/ax614-r2": ax614_r2,
    "delta/bx661-r2": bx661_r2,
    "delta/ax884-r3": ax884_r3,
    "delta/hx572-r1": hx572_r1,
    "delta/px541-r3": px541_r3,
    "delta/ax546-r4": ax546_r4,
    "delta/ax841-r1": ax841_r1,
    "delta/ax627-r3": ax627_r3,
    "delta/wx134-r2": wx134_r2,
    "delta/ax786-r2": ax786_r2,
    "delta/px330-r4": px330_r4,
    "delta/tx39-r4": tx39_r4,
    "delta/hx23-r1": hx23_r1,
    "delta/bx813-r2": bx813_r2,
    "delta/px211-r2": px211_r2,
    "delta/px631-r2": px631_r2,
    "delta/ax558-r3": ax558_r3,
    "delta/hx215-r4": hx215_r4,
    "delta/tx113-r4": tx113_r4,
    "delta/px62-r1": px62_r1,
    "delta/tx766-r3": tx766_r3,
    "delta/tx512-r4": tx512_r4,
    "delta/ax463-r3": ax463_r3,
    "delta/px713-r4": px713_r4,
    "delta/px928-r2": px928_r2,
    "delta/ax715-r4": ax715_r4,
    "delta/ax742-r3": ax742_r3,
    "delta/tx361-r1": tx361_r1,
    "delta/bx852-r2": bx852_r2,
    "delta/px349-r2": px349_r2,
    "delta/px188-r2": px188_r2,
    "delta/bx15-r2": bx15_r2,
    "delta/bx74-r3": bx74_r3,
    "delta/bx907-r2": bx907_r2,
    "delta/tx870-r3": tx870_r3,
    "delta/tx290-r1": tx290_r1,
    "delta/wx88-r4": wx88_r4,
    "delta/tx989-r4": tx989_r4,
    "delta/tx755-r4": tx755_r4,
    "delta/ax927-r4": ax927_r4,
    "delta/tx306-r1": tx306_r1,
    "delta/tx116-r1": tx116_r1,
    "delta/bx42-r2": bx42_r2,
    "delta/wx939-r4": wx939_r4,
    "delta/hx290-r2": hx290_r2,
    "delta/wx423-r4": wx423_r4,
    "delta/bx706-r2": bx706_r2,
    "delta/bx980-r2": bx980_r2,
    "delta/px248-r3": px248_r3,
    "delta/px865-r4": px865_r4,
    "delta/ax762-r3": ax762_r3,
    "delta/wx167-r1": wx167_r1,
    "delta/px301-r2": px301_r2,
    "delta/wx213-r4": wx213_r4,
    "delta/tx115-r4": tx115_r4,
    "delta/px494-r2": px494_r2,
    "delta/ax124-r1": ax124_r1,
    "delta/wx1-r1": wx1_r1,
    "delta/wx594-r3": wx594_r3,
    "delta/wx375-r4": wx375_r4,
    "delta/wx971-r2": wx971_r2,
    "delta/hx842-r4": hx842_r4,
    "delta/tx22-r4": tx22_r4,
    "delta/hx113-r3": hx113_r3,
    "delta/ax903-r3": ax903_r3,
    "delta/hx215-r3": hx215_r3,
    "delta/bx558-r1": bx558_r1,
    "delta/ax216-r2": ax216_r2,
    "delta/wx279-r1": wx279_r1,
    "delta/tx61-r4": tx61_r4,
    "delta/wx5-r2": wx5_r2,
    "delta/px662-r4": px662_r4,
    "delta/bx378-r4": bx378_r4,
    "delta/px555-r3": px555_r3,
    "delta/bx900-r4": bx900_r4,
    "delta/wx701-r4": wx701_r4,
    "delta/hx672-r3": hx672_r3,
    "delta/tx656-r2": tx656_r2,
    "delta/px436-r4": px436_r4,
    "delta/hx914-r3": hx914_r3,
    "delta/px115-r2": px115_r2,
    "delta/hx662-r2": hx662_r2,
    "delta/wx354-r3": wx354_r3,
    "delta/tx487-r4": tx487_r4,
    "delta/px852-r3": px852_r3,
    "delta/ax188-r3": ax188_r3,
    "delta/wx21-r1": wx21_r1,
    "delta/hx890-r4": hx890_r4,
    "delta/bx443-r2": bx443_r2,
    "delta/tx730-r4": tx730_r4,
    "delta/tx939-r1": tx939_r1,
    "delta/bx721-r3": bx721_r3,
    "delta/bx518-r1": bx518_r1,
    "delta/tx871-r1": tx871_r1,
    "delta/hx348-r2": hx348_r2,
    "delta/bx134-r2": bx134_r2,
    "delta/hx552-r2": hx552_r2,
    "delta/hx625-r2": hx625_r2,
    "delta/hx579-r3": hx579_r3,
    "delta/tx505-r1": tx505_r1,
    "delta/hx478-r1": hx478_r1,
    "delta/ax209-r2": ax209_r2,
    "delta/px973-r1": px973_r1,
    "delta/ax775-r1": ax775_r1,
    "delta/hx930-r4": hx930_r4,
    "delta/bx406-r2": bx406_r2,
    "delta/px669-r4": px669_r4,
    "delta/px229-r1": px229_r1,
    "delta/bx43-r3": bx43_r3,
    "delta/tx879-r4": tx879_r4,
    "delta/wx678-r3": wx678_r3,
    "delta/bx536-r1": bx536_r1,
    "delta/tx189-r2": tx189_r2,
    "delta/bx751-r2": bx751_r2,
    "delta/tx98-r3": tx98_r3,
    "delta/ax103-r1": ax103_r1,
    "delta/hx619-r4": hx619_r4,
    "delta/px19-r2": px19_r2,
    "delta/tx408-r4": tx408_r4,
    "delta/tx168-r3": tx168_r3,
    "delta/bx253-r3": bx253_r3,
    "delta/ax528-r4": ax528_r4,
    "delta/px591-r4": px591_r4,
    "delta/bx183-r2": bx183_r2,
    "delta/tx599-r3": tx599_r3,
    "delta/wx452-r3": wx452_r3,
    "delta/ax980-r3": ax980_r3,
    "delta/wx318-r3": wx318_r3,
    "delta/px514-r4": px514_r4,
    "delta/px216-r4": px216_r4,
    "delta/ax995-r3": ax995_r3,
    "delta/wx271-r1": wx271_r1,
    "delta/tx869-r1": tx869_r1,
    "delta/ax232-r3": ax232_r3,
    "delta/wx596-r4": wx596_r4,
    "delta/bx928-r3": bx928_r3,
    "delta/hx207-r3": hx207_r3,
    "delta/wx931-r3": wx931_r3,
    "delta/tx849-r2": tx849_r2,
    "delta/bx438-r1": bx438_r1,
    "delta/bx881-r1": bx881_r1,
    "delta/hx967-r1": hx967_r1,
    "delta/hx422-r1": hx422_r1,
    "delta/ax549-r4": ax549_r4,
    "delta/ax661-r3": ax661_r3,
    "delta/tx219-r1": tx219_r1,
    "delta/px582-r1": px582_r1,
    "delta/tx498-r3": tx498_r3,
    "delta/hx618-r4": hx618_r4,
    "delta/bx217-r4": bx217_r4,
    "delta/ax948-r2": ax948_r2,
    "delta/bx992-r4": bx992_r4,
    "delta/hx671-r2": hx671_r2,
    "delta/bx475-r2": bx475_r2,
    "delta/tx970-r1": tx970_r1,
    "delta/hx634-r3": hx634_r3,
    "delta/ax671-r3": ax671_r3,
    "delta/px979-r2": px979_r2,
    "delta/tx414-r4": tx414_r4,
    "delta/tx812-r3": tx812_r3,
    "delta/tx434-r3": tx434_r3,
    "delta/wx297-r3": wx297_r3,
    "delta/wx193-r1": wx193_r1,
    "delta/tx912-r4": tx912_r4,
    "delta/ax295-r1": ax295_r1,
    "delta/ax43-r1": ax43_r1,
    "delta/bx491-r1": bx491_r1,
    "delta/tx591-r2": tx591_r2,
    "delta/wx885-r2": wx885_r2,
    "delta/px304-r2": px304_r2,
    "delta/ax800-r3": ax800_r3,
    "delta/tx215-r4": tx215_r4,
    "delta/hx230-r2": hx230_r2,
    "delta/hx98-r3": hx98_r3,
    "delta/ax348-r2": ax348_r2,
    "delta/hx40-r1": hx40_r1,
    "delta/px702-r1": px702_r1,
    "delta/hx104-r2": hx104_r2,
    "delta/hx999-r1": hx999_r1,
    "delta/px453-r4": px453_r4,
    "delta/px653-r3": px653_r3,
    "delta/ax886-r1": ax886_r1,
    "delta/hx262-r1": hx262_r1,
    "delta/px341-r3": px341_r3,
    "delta/px149-r1": px149_r1,
    "delta/wx489-r4": wx489_r4,
    "delta/bx732-r2": bx732_r2,
    "delta/tx989-r3": tx989_r3,
    "delta/ax76-r3": ax76_r3,
    "delta/wx704-r1": wx704_r1,
    "delta/px553-r2": px553_r2,
    "delta/bx786-r3": bx786_r3,
    "delta/bx429-r3": bx429_r3,
    "delta/ax197-r1": ax197_r1,
    "delta/tx791-r3": tx791_r3,
    "delta/wx515-r4": wx515_r4,
    "delta/px610-r2": px610_r2,
    "delta/tx900-r2": tx900_r2,
    "delta/hx526-r2": hx526_r2,
    "delta/tx305-r4": tx305_r4,
    "delta/bx299-r2": bx299_r2,
    "delta/px915-r3": px915_r3,
    "delta/bx359-r2": bx359_r2,
    "delta/wx326-r1": wx326_r1,
    "delta/wx205-r2": wx205_r2,
    "delta/wx504-r3": wx504_r3,
    "delta/wx398-r4": wx398_r4,
    "delta/tx159-r4": tx159_r4,
    "delta/px728-r4": px728_r4,
    "delta/ax965-r3": ax965_r3,
    "delta/tx488-r4": tx488_r4,
    "delta/wx886-r3": wx886_r3,
    "delta/ax326-r1": ax326_r1,
    "delta/tx114-r2": tx114_r2,
    "delta/hx507-r1": hx507_r1,
    "delta/tx844-r2": tx844_r2,
    "delta/ax682-r3": ax682_r3,
    "delta/tx388-r3": tx388_r3,
    "delta/hx488-r2": hx488_r2,
    "delta/tx500-r1": tx500_r1,
    "delta/hx365-r1": hx365_r1,
    "delta/tx145-r2": tx145_r2,
    "delta/tx595-r4": tx595_r4,
    "delta/wx437-r4": wx437_r4,
    "delta/hx73-r2": hx73_r2,
    "delta/hx260-r2": hx260_r2,
    "delta/tx492-r2": tx492_r2,
    "delta/bx113-r3": bx113_r3,
    "delta/tx976-r4": tx976_r4,
    "delta/px527-r1": px527_r1,
    "delta/tx264-r2": tx264_r2,
    "delta/hx503-r3": hx503_r3,
    "delta/px215-r3": px215_r3,
    "delta/px790-r2": px790_r2,
    "delta/px267-r1": px267_r1,
    "delta/bx815-r1": bx815_r1,
    "delta/px287-r3": px287_r3,
    "delta/tx891-r3": tx891_r3,
    "delta/hx21-r4": hx21_r4,
    "delta/px51-r4": px51_r4,
    "delta/tx373-r1": tx373_r1,
    "delta/px946-r1": px946_r1,
    "delta/bx365-r4": bx365_r4,
    "delta/hx280-r4": hx280_r4,
    "delta/tx815-r3": tx815_r3,
    "delta/wx252-r4": wx252_r4,
    "delta/px587-r1": px587_r1,
    "delta/wx615-r4": wx615_r4,
    "delta/wx703-r2": wx703_r2,
    "delta/hx836-r3": hx836_r3,
    "delta/tx93-r3": tx93_r3,
    "delta/tx481-r3": tx481_r3,
    "delta/px794-r1": px794_r1,
    "delta/hx527-r3": hx527_r3,
    "delta/ax586-r4": ax586_r4,
    "delta/px556-r2": px556_r2,
    "delta/wx534-r4": wx534_r4,
    "delta/ax980-r2": ax980_r2,
    "delta/bx652-r1": bx652_r1,
    "delta/tx4-r4": tx4_r4,
    "delta/hx42-r1": hx42_r1,
    "delta/px145-r4": px145_r4,
    "delta/hx11-r3": hx11_r3,
    "delta/bx503-r4": bx503_r4,
    "delta/bx271-r1": bx271_r1,
    "delta/ax502-r3": ax502_r3,
    "delta/tx77-r3": tx77_r3,
    "delta/px378-r2": px378_r2,
    "delta/tx933-r2": tx933_r2,
    "delta/wx457-r2": wx457_r2,
    "delta/bx796-r1": bx796_r1,
    "delta/wx23-r2": wx23_r2,
    "delta/ax995-r4": ax995_r4,
    "delta/hx291-r2": hx291_r2,
    "delta/ax771-r3": ax771_r3,
    "delta/ax505-r3": ax505_r3,
    "delta/tx897-r3": tx897_r3,
    "delta/tx141-r4": tx141_r4,
    "delta/wx813-r1": wx813_r1,
    "delta/bx457-r4": bx457_r4,
    "delta/wx723-r4": wx723_r4,
    "delta/hx334-r2": hx334_r2,
    "delta/ax616-r3": ax616_r3,
    "delta/ax650-r3": ax650_r3,
    "delta/ax337-r4": ax337_r4,
    "delta/bx704-r1": bx704_r1,
    "delta/tx655-r1": tx655_r1,
    "delta/wx293-r3": wx293_r3,
    "delta/px809-r4": px809_r4,
    "delta/wx403-r3": wx403_r3,
    "delta/ax944-r3": ax944_r3,
    "delta/tx456-r4": tx456_r4,
    "delta/ax433-r1": ax433_r1,
    "delta/px325-r1": px325_r1,
    "delta/hx372-r3": hx372_r3,
    "delta/px9-r4": px9_r4,
    "delta/ax544-r3": ax544_r3,
    "delta/tx973-r3": tx973_r3,
    "delta/px683-r2": px683_r2,
    "delta/tx238-r2": tx238_r2,
    "delta/ax657-r3": ax657_r3,
    "delta/bx247-r2": bx247_r2,
    "delta/tx428-r4": tx428_r4,
    "delta/ax294-r3": ax294_r3,
    "delta/wx860-r3": wx860_r3,
    "delta/hx57-r2": hx57_r2,
    "delta/ax967-r4": ax967_r4,
    "delta/px805-r3": px805_r3,
    "delta/px946-r3": px946_r3,
    "delta/wx970-r4": wx970_r4,
    "delta/tx858-r2": tx858_r2,
    "delta/px369-r3": px369_r3,
    "delta/wx88-r1": wx88_r1,
    "delta/wx328-r3": wx328_r3,
    "delta/wx562-r1": wx562_r1,
    "delta/wx164-r3": wx164_r3,
    "delta/px641-r4": px641_r4,
    "delta/px41-r3": px41_r3,
    "delta/wx806-r3": wx806_r3,
    "delta/ax100-r1": ax100_r1,
    "delta/wx252-r3": wx252_r3,
    "delta/wx501-r1": wx501_r1,
    "delta/ax754-r4": ax754_r4,
    "delta/tx565-r3": tx565_r3,
    "delta/bx807-r2": bx807_r2,
    "delta/ax658-r2": ax658_r2,
    "delta/bx327-r3": bx327_r3,
    "delta/ax133-r4": ax133_r4,
    "delta/hx540-r1": hx540_r1,
    "delta/bx513-r1": bx513_r1,
    "delta/bx155-r2": bx155_r2,
    "delta/tx476-r3": tx476_r3,
    "delta/wx817-r1": wx817_r1,
    "delta/px975-r3": px975_r3,
    "delta/tx995-r4": tx995_r4,
    "delta/tx769-r2": tx769_r2,
    "delta/px232-r3": px232_r3,
    "delta/wx355-r4": wx355_r4,
    "delta/px808-r2": px808_r2,
    "delta/bx363-r2": bx363_r2,
    "delta/ax933-r1": ax933_r1,
    "delta/hx26-r2": hx26_r2,
    "delta/hx584-r4": hx584_r4,
    "delta/ax881-r2": ax881_r2,
    "delta/px936-r1": px936_r1,
    "delta/px269-r2": px269_r2,
    "delta/px617-r4": px617_r4,
    "delta/bx488-r3": bx488_r3,
    "delta/px63-r3": px63_r3,
    "delta/tx814-r4": tx814_r4,
    "delta/tx257-r4": tx257_r4,
    "delta/wx274-r1": wx274_r1,
    "delta/tx271-r4": tx271_r4,
    "delta/px899-r4": px899_r4,
    "delta/ax950-r1": ax950_r1,
    "delta/wx65-r4": wx65_r4,
    "delta/tx878-r4": tx878_r4,
    "delta/hx898-r4": hx898_r4,
    "delta/wx202-r1": wx202_r1,
    "delta/tx331-r1": tx331_r1,
    "delta/px157-r1": px157_r1,
    "delta/bx952-r2": bx952_r2,
    "delta/tx248-r1": tx248_r1,
    "delta/bx162-r3": bx162_r3,
    "delta/bx330-r3": bx330_r3,
    "delta/px664-r4": px664_r4,
    "delta/px981-r3": px981_r3,
    "delta/px164-r2": px164_r2,
    "delta/px113-r4": px113_r4,
    "delta/hx798-r1": hx798_r1,
    "delta/tx587-r3": tx587_r3,
    "delta/px326-r3": px326_r3,
    "delta/px293-r4": px293_r4,
    "delta/bx570-r4": bx570_r4,
    "delta/tx935-r1": tx935_r1,
    "delta/bx161-r3": bx161_r3,
    "delta/ax506-r4": ax506_r4,
    "delta/px812-r4": px812_r4,
    "delta/ax854-r3": ax854_r3,
    "delta/bx798-r4": bx798_r4,
    "delta/px500-r4": px500_r4,
    "delta/px689-r2": px689_r2,
    "delta/hx453-r2": hx453_r2,
    "delta/ax848-r1": ax848_r1,
    "delta/tx474-r3": tx474_r3,
    "delta/hx654-r3": hx654_r3,
    "delta/wx967-r4": wx967_r4,
    "delta/wx589-r1": wx589_r1,
    "delta/tx150-r2": tx150_r2,
    "delta/hx354-r4": hx354_r4,
    "delta/wx138-r2": wx138_r2,
    "delta/ax524-r3": ax524_r3,
    "delta/bx37-r4": bx37_r4,
    "delta/tx974-r3": tx974_r3,
    "delta/tx457-r2": tx457_r2,
    "delta/bx507-r2": bx507_r2,
    "delta/px141-r2": px141_r2,
    "delta/px795-r4": px795_r4,
    "delta/ax550-r4": ax550_r4,
    "delta/ax481-r1": ax481_r1,
    "delta/hx753-r2": hx753_r2,
    "delta/ax350-r2": ax350_r2,
    "delta/ax322-r4": ax322_r4,
    "delta/ax67-r2": ax67_r2,
    "delta/px706-r1": px706_r1,
    "delta/ax226-r3": ax226_r3,
    "delta/tx43-r2": tx43_r2,
    "delta/hx926-r3": hx926_r3,
    "delta/ax772-r4": ax772_r4,
    "delta/wx828-r3": wx828_r3,
    "delta/ax202-r3": ax202_r3,
    "delta/ax695-r2": ax695_r2,
    "delta/bx127-r3": bx127_r3,
    "delta/wx480-r3": wx480_r3,
    "delta/tx60-r2": tx60_r2,
    "delta/hx181-r4": hx181_r4,
    "delta/bx21-r1": bx21_r1,
}
