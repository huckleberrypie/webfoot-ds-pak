import argparse
import os
import zlib

import webfoot.compression

parser = argparse.ArgumentParser(description="Extract PAK\n")
parser.add_argument(
    "input",
    help="PAK file",
    type=str,
)
parser.add_argument(
    "output",
    help="directory to extract all files",
    type=str,
)
parser.add_argument(
    "-l",
    "--namelist",
    help="uses name list file to match CRC32 values; unmatched entries will be extracted as '%%CRC32%%.bin'",
    type=str,
)
parser.add_argument(
    "-v",
    "--verbose",
    help="prints output files.",
    action=argparse.BooleanOptionalAction,
)

args = parser.parse_args()

with open(args.input, "rb") as file:
    data = file.read()

if args.namelist:
    with open(args.namelist, "r", encoding="utf-8") as file:
        nl = {
            zlib.crc32(x.strip().lower().encode("utf-8")): x.strip()
            for x in file.read().split("\n")
            if x.strip() != ""
        }
else:
    nl = {}

nb_dir = int.from_bytes(data[:4], "little")
for x in range(nb_dir):
    checksum = int.from_bytes(data[0x10 * x + 4 : 0x10 * x + 8], "little")
    start_d = int.from_bytes(data[0x10 * x + 8 : 0x10 * x + 12], "little")
    size_d = int.from_bytes(data[0x10 * x + 12 : 0x10 * x + 16], "little")
    nb_ent = int.from_bytes(data[0x10 * x + 16 : 0x10 * x + 20], "little")
    start_e = start_d + nb_ent * 4
    fd = bytearray()
    for y in range(nb_ent):
        cp = int.from_bytes(data[start_e : start_e + 4], "little")
        size_e = int.from_bytes(data[start_e + 4 : start_e + 8], "little")
        end_e = int.from_bytes(
            data[0x4 * y + start_d : 0x4 * y + start_d + 4], "little"
        )
        if cp:
            bd = webfoot.compression.decompress(data[start_e + 8 : end_e], size_e)
        else:
            bd = data[start_e + 8 : end_e]
        fd += bd
        start_e = end_e
    fn = nl.get(checksum, "%08X.bin" % checksum)
    fp = os.path.join(args.output, *(fn.split("\\")))
    if args.verbose:
        print(nl.get(checksum, "%08X.bin" % checksum))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "wb") as file:
        file.write(fd)
