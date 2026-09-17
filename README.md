# webfoot-ds-pak
Extract from Webfoot DS games files.

## Pre-requisites

You must have python 3 installed: https://www.python.org/

## Commands

Extract PAK file system:
```
usage: extract_pak.py [-h] [-l NAMELIST] [-v | --verbose | --no-verbose] input output

Extract PAK

positional arguments:
  input                 PAK file
  output                directory to extract all files

options:
  -h, --help            show this help message and exit
  -l, --namelist NAMELIST
                        uses name list file to match CRC32 values; unmatched entries will be extracted as
                        '%CRC32%.bin'
  -v, --verbose, --no-verbose
                        prints output files.
```

Convert B16 backgrounds to BMP
```
usage: convert_b16.py [-h] input [input ...]

Convert B16 to BMP

positional arguments:
  input       B16 file

options:
  -h, --help  show this help message and exit
```