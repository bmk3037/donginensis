"""외부 라이브러리 없이 QR 코드(바이트 모드) SVG 만들기 — 2026.12.06.
segno가 없는 PC용. 표준(ISO 18004) 방식 그대로라 같은 글·같은 오류정정이면 segno와 같은 그림이 나온다
(검증 2026.12.06: 오류정정 계산이 표준 시험값과 같고, out/qr_sales.svg(segno)를 같은 방식으로 읽으면 같은 주소가 나옴.
 segno는 끝 채움 바이트만 다르게 써서 그림이 조금 다름 — 읽는 데는 영향 없음).

쓰는 법: python _src/profile/qr_min.py <주소> <출력.svg> [색]
"""
import sys

# 버전 1~10, 등급별 (블록당 오류정정 코드 수, 블록 수, 형식 비트)
TAB = {'L': ([7, 10, 15, 20, 26, 18, 20, 24, 30, 18], [1, 1, 1, 1, 1, 2, 2, 2, 2, 4], 1),
       'M': ([10, 16, 26, 18, 24, 16, 18, 22, 22, 26], [1, 1, 1, 2, 2, 4, 4, 4, 5, 5], 0),
       'Q': ([13, 22, 18, 26, 18, 24, 18, 22, 20, 24], [1, 1, 2, 2, 4, 4, 6, 6, 8, 8], 3),
       'H': ([17, 28, 22, 16, 22, 28, 26, 26, 24, 28], [1, 1, 2, 4, 4, 4, 5, 6, 8, 8], 2)}
ECC_CW = NUM_BLK = None; FORMAT_BITS = 0


def level(e):
    global ECC_CW, NUM_BLK, FORMAT_BITS
    a, b, FORMAT_BITS = TAB[e]; ECC_CW = [None] + a; NUM_BLK = [None] + b


level('M')


def raw_modules(ver):
    r = (16 * ver + 128) * ver + 64
    if ver >= 2:
        n = ver // 7 + 2
        r -= (25 * n - 10) * n - 55
        if ver >= 7: r -= 36
    return r


def data_cw(ver):
    return raw_modules(ver) // 8 - ECC_CW[ver] * NUM_BLK[ver]


def rs_div(deg):
    res = [0] * (deg - 1) + [1]; root = 1
    for _ in range(deg):
        for j in range(deg):
            res[j] = gmul(res[j], root)
            if j + 1 < deg: res[j] ^= res[j + 1]
        root = gmul(root, 2)
    return res


def rs_rem(data, div):
    res = [0] * len(div)
    for b in data:
        f = b ^ res.pop(0); res.append(0)
        for i, c in enumerate(div): res[i] ^= gmul(c, f)
    return res


def gmul(x, y):
    z = 0
    for i in range(7, -1, -1):
        z = (z << 1) ^ ((z >> 7) * 0x11D)
        z ^= ((y >> i) & 1) * x
    return z & 0xFF


def encode(text):
    data = text.encode('utf-8')
    for ver in range(1, 11):
        cc = 8 if ver < 10 else 16
        if 4 + cc + len(data) * 8 <= data_cw(ver) * 8: break
    else: raise SystemExit('너무 긴 글')
    bits = []
    def put(v, n): bits.extend((v >> i) & 1 for i in range(n - 1, -1, -1))
    put(4, 4); put(len(data), cc)
    for b in data: put(b, 8)
    cap = data_cw(ver) * 8
    put(0, min(4, cap - len(bits)))
    put(0, (8 - len(bits) % 8) % 8)
    pad = 0xEC
    while len(bits) < cap: put(pad, 8); pad ^= 0xEC ^ 0x11
    cw = [int(''.join(map(str, bits[i:i + 8])), 2) for i in range(0, len(bits), 8)]
    # 블록 나누고 오류정정 붙여 섞기
    nb, ecl = NUM_BLK[ver], ECC_CW[ver]; raw = raw_modules(ver) // 8
    nshort = nb - raw % nb; slen = raw // nb
    div = rs_div(ecl); blocks = []; k = 0
    for i in range(nb):
        d = cw[k:k + slen - ecl + (0 if i < nshort else 1)]; k += len(d)
        e = rs_rem(d, div)
        if i < nshort: d = d + [0]
        blocks.append(d + e)
    out = []
    for i in range(len(blocks[0])):
        for j, b in enumerate(blocks):
            if i != slen - ecl or j >= nshort: out.append(b[i])
    return ver, out


class QR:
    def __init__(self, text, ecl='M', boost=True):
        """boost: 같은 버전에 들어가면 오류정정 등급을 올림(segno 기본과 같음)."""
        level(ecl); v0 = encode(text)[0]
        if boost:
            for e in ('Q', 'H'):
                level(e)
                if encode(text)[0] == v0: ecl = e
            level(ecl)
        self.ecl = ecl
        self.ver, cw = encode(text); n = self.n = self.ver * 4 + 17
        self.m = [[False] * n for _ in range(n)]; self.f = [[False] * n for _ in range(n)]
        self.patterns(); self.place(cw)
        best = None
        for mask in range(8):
            self.apply(mask); self.fmt(mask); p = self.penalty()
            if best is None or p < best[0]: best = (p, mask)
            self.apply(mask)
        self.apply(best[1]); self.fmt(best[1]); self.mask = best[1]

    def set(self, x, y, v): self.m[y][x] = v; self.f[y][x] = True

    def patterns(self):
        n = self.n
        for i in range(n): self.set(6, i, i % 2 == 0); self.set(i, 6, i % 2 == 0)
        for cx, cy in ((3, 3), (n - 4, 3), (3, n - 4)):
            for dy in range(-4, 5):
                for dx in range(-4, 5):
                    x, y = cx + dx, cy + dy
                    if 0 <= x < n and 0 <= y < n:
                        d = max(abs(dx), abs(dy)); self.set(x, y, d not in (2, 4))
        al = self.align_pos(); na = len(al)
        for i in range(na):
            for j in range(na):
                if (i == 0 and j == 0) or (i == 0 and j == na - 1) or (i == na - 1 and j == 0): continue
                for dy in range(-2, 3):
                    for dx in range(-2, 3): self.set(al[i] + dx, al[j] + dy, max(abs(dx), abs(dy)) != 1)
        self.fmt(0)
        if self.ver >= 7:
            r = self.ver
            for _ in range(12): r = (r << 1) ^ ((r >> 11) * 0x1F25)
            bits = self.ver << 12 | r
            for i in range(18):
                b = (bits >> i) & 1 == 1; a, c = n - 11 + i % 3, i // 3
                self.set(a, c, b); self.set(c, a, b)

    def align_pos(self):
        if self.ver == 1: return []
        na = self.ver // 7 + 2
        step = (self.ver * 4 + na * 2 + 1) // (na * 2 - 2) * 2
        res = [self.n - 7 - i * step for i in range(na - 1)] + [6]
        return sorted(res)

    def fmt(self, mask):
        data = FORMAT_BITS << 3 | mask; r = data
        for _ in range(10): r = (r << 1) ^ ((r >> 9) * 0x537)
        bits = (data << 10 | r) ^ 0x5412; n = self.n
        g = lambda i: (bits >> i) & 1 == 1
        for i in range(6): self.set(8, i, g(i))
        self.set(8, 7, g(6)); self.set(8, 8, g(7)); self.set(7, 8, g(8))
        for i in range(9, 15): self.set(14 - i, 8, g(i))
        for i in range(8): self.set(n - 1 - i, 8, g(i))
        for i in range(8, 15): self.set(8, n - 15 + i, g(i))
        self.set(8, n - 8, True)

    def place(self, cw):
        n = self.n; i = 0; right = n - 1
        while right >= 1:
            if right == 6: right = 5
            for vert in range(n):
                for j in range(2):
                    x = right - j; up = ((right + 1) & 2) == 0
                    y = n - 1 - vert if up else vert
                    if not self.f[y][x] and i < len(cw) * 8:
                        self.m[y][x] = (cw[i >> 3] >> (7 - (i & 7))) & 1 == 1; i += 1
            right -= 2

    def apply(self, mask):
        fn = [lambda x, y: (x + y) % 2 == 0, lambda x, y: y % 2 == 0, lambda x, y: x % 3 == 0, lambda x, y: (x + y) % 3 == 0,
              lambda x, y: (x // 3 + y // 2) % 2 == 0, lambda x, y: x * y % 2 + x * y % 3 == 0,
              lambda x, y: (x * y % 2 + x * y % 3) % 2 == 0, lambda x, y: ((x + y) % 2 + x * y % 3) % 2 == 0][mask]
        for y in range(self.n):
            for x in range(self.n):
                if not self.f[y][x] and fn(x, y): self.m[y][x] = not self.m[y][x]

    def penalty(self):
        n, m, p = self.n, self.m, 0
        for lines in (m, [list(c) for c in zip(*m)]):
            for row in lines:
                run, col = 0, None
                for v in row:
                    if v == col: run += 1
                    else:
                        if run >= 5: p += run - 2
                        run, col = 1, v
                if run >= 5: p += run - 2
                s = ''.join('1' if v else '0' for v in row)
                for pat in ('10111010000', '00001011101'):
                    p += 40 * sum(1 for i in range(len(s) - 10) if s[i:i + 11] == pat)
        for y in range(n - 1):
            for x in range(n - 1):
                if m[y][x] == m[y][x + 1] == m[y + 1][x] == m[y + 1][x + 1]: p += 3
        dark = sum(v for r in m for v in r); tot = n * n
        k = (abs(dark * 20 - tot * 10) + tot - 1) // tot - 1
        return p + k * 10

    def svg(self, scale=10, color='#111B2E'):
        d = []
        for y in range(self.n):
            x = 0
            while x < self.n:
                if self.m[y][x]:
                    s = x
                    while x < self.n and self.m[y][x]: x += 1
                    d.append(f'M{s} {y}h{x - s}v1h-{x - s}z')
                else: x += 1
        w = self.n * scale
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{w}" viewBox="0 0 {self.n} {self.n}" shape-rendering="crispEdges">'
                f'<path fill="{color}" d="{"".join(d)}"/></svg>')


if __name__ == '__main__':
    q = QR(sys.argv[1])
    open(sys.argv[2], 'w', encoding='utf-8').write(q.svg(color=sys.argv[3] if len(sys.argv) > 3 else '#111B2E'))
    print('QR 버전', q.ver, '등급', q.ecl, '마스크', q.mask, '->', sys.argv[2])
