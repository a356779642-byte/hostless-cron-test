#!/usr/bin/env python3
"""Hostless 定时任务冒烟测试：每次运行打印时间，并做一次联网检查。"""
import datetime
import urllib.request


def main():
    now = datetime.datetime.now(datetime.timezone.utc)
    print(f"[cron-test] run at {now.isoformat()}")

    try:
        with urllib.request.urlopen("https://example.com", timeout=15) as resp:
            print(f"[cron-test] network OK, status={resp.status}")
    except Exception as e:
        print(f"[cron-test] network FAILED: {e}")

    print("[cron-test] done")


if __name__ == "__main__":
    main()
