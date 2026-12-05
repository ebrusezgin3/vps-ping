#!/usr/bin/env python3
"""vps-ping: tiny uptime checker for multiple hosts.

Reads a simple hosts file (one target per line) and reports whether each
host responds on HTTPS. Designed for cheap VPS owners who want a 20-line
answer to "is my box up?" without Nagios/Zabbix/Prometheus.
"""

import argparse
import concurrent.futures
import sys
import time
import urllib.request

DEFAULT_TIMEOUT = 5.0


def check(url: str, timeout: float) -> tuple[str, bool, float | None, str]:
    start = time.monotonic()
    try:
        req = urllib.request.Request(url, method="GET", headers={"User-Agent": "vps-ping/1.0"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            ms = (time.monotonic() - start) * 1000
            return url, True, ms, f"HTTP {resp.status}"
    except Exception as exc:  # noqa: BLE001 - report any failure as "down"
        return url, False, None, str(exc)[:80]


def main() -> int:
    parser = argparse.ArgumentParser(description="Check if hosts are up.")
    parser.add_argument("targets", nargs="+", help="URLs or host[:port] to check")
    parser.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT)
    parser.add_argument("--loop", type=int, metavar="SEC", help="re-check every SEC seconds")
    args = parser.parse_args()

    targets = [t if "://" in t else f"https://{t}" for t in args.targets]

    while True:
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
            results = list(pool.map(lambda u: check(u, args.timeout), targets))

        all_up = True
        for url, ok, ms, info in results:
            status = "UP  " if ok else "DOWN"
            latency = f"{ms:.0f}ms" if ms is not None else "-"
            print(f"{status} {latency:>8}  {url}  ({info})")
            all_up &= ok

        if not args.loop:
            return 0 if all_up else 1

        print(f"-- next check in {args.loop}s --")
        time.sleep(args.loop)


if __name__ == "__main__":
    sys.exit(main())
