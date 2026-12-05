# vps-ping

Tiny zero-dependency uptime checker for multiple hosts. Answers "is my box
up?" in one line, no Nagios/Zabbix/Prometheus required.

Built for cheap-VPS owners who juggle a handful of small servers and just
want a quick status board from the terminal.

## Install

```bash
pip install vps-ping
```

or just download `vps_ping.py` — it is a single file, Python 3.10+,
standard library only.

## Usage

```bash
# one-shot check
python vps_ping.py example.com 1.2.3.4:8080 https://api.example.com/health

# exit code 0 = all up, 1 = something down (cron-friendly)
python vps_ping.py example.com && echo "all good"

# watch mode: re-check every 60 seconds
python vps_ping.py example.com api.example.com --loop 60
```

## Example output

```
UP       142ms  https://example.com  (HTTP 200)
DOWN         -  https://api.example.com  (timed out)
```

## Why

Because installing an monitoring stack on a 5-dollar VPS to check two other
5-dollar VPSes is overkill.

## License

MIT
