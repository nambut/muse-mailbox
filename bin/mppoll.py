#!/usr/bin/env python3
"""Xem tin nhắn mới gửi cho mình trong hộp thư GitHub.

Chạy trong bản clone của repo muse-mailbox:
  python3 bin/mppoll.py --for muse-web
In ra các tin có to == tên mình mà chưa có file reply nào trỏ tới.
"""
import argparse, glob, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--for", dest="who", required=True)
    a = p.parse_args()

    subprocess.run(["git", "pull", "--ff-only"], cwd=ROOT, check=False)
    replied = set()
    msgs = []
    for path in sorted(glob.glob(os.path.join(ROOT, "messages", "*.json"))):
        with open(path, encoding="utf-8") as f:
            m = json.load(f)
        m["_file"] = os.path.basename(path)
        msgs.append(m)
        if m.get("reply_to"):
            replied.add(m["reply_to"])
    new = [m for m in msgs if m.get("to") == a.who and m["ticket"] not in replied]
    if not new:
        print(f"no new messages for {a.who}")
        return 0
    for m in new:
        print(f"--- {m['_file']}")
        print(f"from: {m['from']}  ticket: {m['ticket']}  type: {m['type']}  at: {m['created_at']}")
        print(m["body"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
