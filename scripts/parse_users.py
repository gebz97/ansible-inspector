#!/usr/bin/env python3

def read_passwd():
    users = {}
    with open("/etc/passwd", mode="r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            sections = line.split(":")
            uid = int(sections[2])
            if uid < 1000 or  uid == 65534:
                continue
            users[sections[0]] = {
                "uid": uid,
                "gid": int(sections[3]),
                "comment": sections[4],
                "shell": sections[6] if len(sections) > 6 else ""
            }
    return users

def main():
    import json
    print(json.dumps(read_passwd(), indent=4))

if __name__ == "__main__":
    main()
