import argparse
import os
from glob import glob

import webfoot.compression

parser = argparse.ArgumentParser(description="Convert B16 to BMP")
parser.add_argument(
    "input",
    nargs="+",
    help="B16 file",
    type=str,
)

args = parser.parse_args()

for element in args.input:
    for fn in glob(element):
        if not os.path.isfile(fn):
            continue
        try:
            with open(fn, "rb") as file:
                data = file.read()
            cp = int.from_bytes(data[:4], "little")
            size = int.from_bytes(data[4:8], "little")
            if cp:
                bd = webfoot.compression.decompress(data[8:], size)
            else:
                bd = data[8:]

            bmp = bytearray(
                bytes.fromhex(
                    "424D3640020000000000360000002800000000010000C0000000010018000000000000400200C20E0000C20E00000000000000000000"
                )
            )

            for y in range(192):
                for x in range(256):
                    i = ((191 - y) * 256 + x) * 2
                    v = int.from_bytes(bd[i : i + 2], "little")
                    bmp += bytes([(v & 0x7C00) >> 7, (v & 0x3E0) >> 2, (v & 0x1F) << 3])
            with open(fn + ".bmp", "wb") as file:
                file.write(bmp)
        except Exception as e:
            print("ERROR", fn + ":", e)
