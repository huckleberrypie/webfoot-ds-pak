def decompress(inbuf, size):
    outbuf = bytearray()
    pos = [0, 0, 0]

    def readbit():
        b = (pos[2] << 2) | (pos[1] ^ 3)
        d = pos[0] ^ 7
        if inbuf[b] & (1 << d):
            c = 1
        else:
            c = 0
        pos[0] += 1
        if pos[0] == 8:
            pos[0] = 0
            pos[1] += 1
            if pos[1] == 4:
                pos[1] = 0
                pos[2] += 1
        return c

    def readnum(s):
        n = 0
        for i in range(s):
            n <<= 1
            n |= readbit()
        return n

    bsz = 8
    a = 1
    u = 7
    t = 0
    while True:
        if readbit():
            outbuf += bytes([readnum(u) + t])
        elif readbit():
            x = 1
            x += x + readbit()
            while readbit():
                x += x + readbit()
            if x <= 2:
                x = 1
                x += x + readbit()
                while readbit():
                    x += x + readbit()
            else:
                x -= 3
                a = (x << bsz) | readnum(bsz)
                x = 1
                x += x + readbit()
                while readbit():
                    x += x + readbit()
                if a >= 0x10000:
                    x += 3
                elif a >= 0x37FF:
                    x += 2
                elif a >= 0x27F:
                    x += 1
                elif a <= 0x7F:
                    x += 4
            for i in range(x):
                outbuf += bytes([outbuf[-a]])
        elif readbit():
            x = readnum(4) - 1
            if x < 0:
                if readbit():
                    y = 1
                    while y:
                        for i in range(0x100):
                            outbuf += bytes([readnum(8)])
                        y = readbit()
                else:
                    t = 0
                    u = 7 + readbit()
                    if u != 8:
                        t = readnum(8)
            elif x == 0:
                outbuf += bytes([0])
            else:
                outbuf += bytes([outbuf[-x]])
        else:
            x = readnum(7)
            if x == 0:
                x = readnum(2)
                if x == 0:
                    break
                else:
                    bsz = readnum(x + 3)
            else:
                a = x
                x = readnum(2) + 2
                for i in range(x):
                    outbuf += bytes([outbuf[-a]])
    assert len(outbuf) == size
    return bytes(outbuf)
