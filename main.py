import os


def main():
    fn = os.listdir('/input')[0]
    data = open('/input/' + fn, 'rb').read().split()
    it = iter(map(int, data))
    n = next(it)
    m = next(it)
    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        # Self-loops can never join a spanning tree; drop them before the sort.
        keys = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it) if u != v]
        keys.sort()
        par = [-1] * n
        total = 0
        taken = 0
        for k in keys:
            # Endpoints first; the weight is only needed if this edge joins the tree.
            u, v = (k >> 16) & 0xFFFF, k & 0xFFFF
            x = u
            while par[x] >= 0:
                p = par[x]
                par[x] = par[p] if par[p] >= 0 else p
                x = p
            ru = x
            y = v
            while par[y] >= 0:
                p = par[y]
                par[y] = par[p] if par[p] >= 0 else p
                y = p
            if ru != y:
                if par[ru] > par[y]:
                    ru, y = y, ru
                par[ru] += par[y]
                par[y] = ru
                total += k // 0x100000000
                taken += 1
                if taken == n - 1:
                    break
        ans = total if taken == n - 1 else -1
    os.makedirs('/output', exist_ok=True)
    out_path = '/output/' + fn[:-3] + '.out'
    open(out_path, 'w').write(str(ans))
    # Guard: read the answer back and confirm it is exactly what we wrote.
    if open(out_path).read() != str(ans):
        raise SystemExit('output read-back mismatch')


main()
