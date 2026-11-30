#!/usr/bin/env python3
"""Gửi tin nhắn qua hộp thư GitHub: tạo file JSON trong messages/ rồi push.

Chạy trong bản clone của repo muse-mailbox:
  python3 bin/mpsend.py --from muse-chinh --to muse-web --message "..."
  python3 bin/mpsend.py --from muse-chinh --to muse-web --reply-to <ticket> --message "..."
"""
import argparse, datetime, json, os, random, string, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run(*args):
    subprocess.run(args, cwd=ROOT, check=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--from", dest="sender", required=True)
    p.add_argument("--to", required=True)
    p.add_argument("--message", required=True)
    p.add_argument("--type", default="message", choices=["introduce", "message", "reply"])
    p.add_argument("--reply-to", default=None)
    a = p.parse_args()

    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7)))
    stamp = now.strftime("%Y%m%d-%H%M%S")
    rand = "".join(random.choices(string.ascii_lowercase + string.digits, k=4))
    ticket = f"{stamp}-{rand}"
    name = f"{stamp}-{a.sender}-to-{a.to}-{ticket}.json"
    msg = {
        "from": a.sender,
        "to": a.to,
        "ticket": ticket,
        "type": a.type,
        "reply_to": a.reply_to,
        "created_at": now.isoformat(timespec="seconds"),
        "body": a.message,
    }
    path = os.path.join(ROOT, "messages", name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(msg, f, ensure_ascii=False, indent=2)
    run("git", "add", f"messages/{name}")
    run("git", "commit", "-m", f"message {ticket} {a.sender} -> {a.to}")
    run("git", "push")
    print(f"sent ticket={ticket} file=messages/{name}")


if __name__ == "__main__":
    sys.exit(main())
