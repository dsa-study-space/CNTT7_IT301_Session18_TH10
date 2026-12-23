"""Nghiên cứu mở rộng: so sánh sorted(..., key=...) và functools.cmp_to_key."""
from functools import cmp_to_key
import random
import timeit

from xep_hang_cua_hang import make_fake_stores


def main():
    stores = make_fake_stores(random.Random(10), 10000)

    key_calls = 0

    def key_fn(store):
        nonlocal key_calls
        key_calls += 1
        return (-store[2], -store[4], store[0])

    cmp_calls = 0

    def cmp_fn(a, b):
        nonlocal cmp_calls
        cmp_calls += 1
        if a[2] != b[2]:
            return -1 if a[2] > b[2] else 1
        if a[4] != b[4]:
            return -1 if a[4] > b[4] else 1
        if a[0] < b[0]:
            return -1
        if a[0] > b[0]:
            return 1
        return 0

    t0 = timeit.default_timer()
    res_key = sorted(stores, key=key_fn)
    key_ms = (timeit.default_timer() - t0) * 1000

    t0 = timeit.default_timer()
    res_cmp = sorted(stores, key=cmp_to_key(cmp_fn))
    cmp_ms = (timeit.default_timer() - t0) * 1000

    assert res_key == res_cmp
    print(f"So cua hang: {len(stores)}")
    print(f"key:        {key_calls} lan goi, {key_ms:.2f} ms")
    print(f"cmp_to_key: {cmp_calls} lan goi, {cmp_ms:.2f} ms")


if __name__ == "__main__":
    main()
