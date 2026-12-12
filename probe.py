"""Standalone PAP3 LCD and encoder diagnostic. Close FlightGear first."""
import argparse
import time

MASK = [63,6,91,79,102,109,125,7,127,111]
INIT = bytes.fromhex("0f bf 00 00 04 01 00 00 26 cc 00 00 00 01 00 00 00 03 00 00")
PRE = bytes.fromhex("0f bf 00 00 02 01 00 00 df a2 50 00 00 b0")
COMMIT = bytes.fromhex("0f bf 00 00 03 01 00 00 df a2 50")
LIGHT = bytes.fromhex("02 0f bf 00 00 03 49 01 ff 00 00 00 00 00")

def packet(seq, op, alt=0):
    b = bytearray(64)
    b[:4] = bytes([240,0,seq,op])
    if op == 18:
        b[4:24] = INIT
    elif op == 42:
        b[29:40] = COMMIT
    elif alt is not None:
        b[4:18] = PRE
        for i, flag in enumerate([64,128,1,2,4]):
            if i == 4 and alt < 10000:
                break
            mask = MASK[alt // 10**i % 10]
            for j in range(7):
                if mask & (64 >> j):
                    b[30 + (i < 2) + 4*j] |= flag
    return bytes(b)

def delta(r, last):
    if len(r)<32 or r[0]!=1:
        return 0,last
    state = (r[3]>>7) | ((r[4]&1)<<1)
    edge = state & ~last
    return {1:-100,2:100}.get(edge,0),state

def main():
    import hid
    parser = argparse.ArgumentParser()
    parser.add_argument('--index',type=int)
    args = parser.parse_args()
    devices = hid.enumerate(0x4098,0xbf0f)
    for i,d in enumerate(devices):
        print(i,d['manufacturer_string'],d['product_string'],d.get('interface_number'))
    if not devices:
        raise SystemExit('PAP3 4098:bf0f non trovato')
    if len(devices)>1 and args.index is None:
        raise SystemExit('Seleziona interfaccia con --index N')
    dev = hid.device()
    dev.open_path(devices[args.index or 0]['path'])
    seq = 1
    def send(data):
        if dev.write(data) != len(data):
            raise IOError('Scrittura incompleta '+data.hex())
        time.sleep(.015)
    def frame(op,alt=None):
        nonlocal seq
        send(packet(seq,op,alt))
        seq = seq%255+1
    def show(n):
        print('ALT',n,flush=True)
        frame(56,n)
        frame(56)
        frame(56)
        frame(42)
    try:
        frame(18)
        send(LIGHT)
        show(12345)
        time.sleep(2)
        n,last = 10000,0
        show(n)
        while True:
            r = dev.read(64,100)
            step,last = delta(r,last)
            if step:
                n = max(0,min(49900,n+step))
                show(n)
    except KeyboardInterrupt:
        pass
    finally:
        dev.close()

if __name__ == '__main__':
    main()
