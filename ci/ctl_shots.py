#!/usr/bin/env python3
"""Drive a running DeckCraft over its loopback control port and screenshot every ribbon tab (stdlib only)."""
import json, socket, sys, time

port, token, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]
s = socket.create_connection(("127.0.0.1", port), timeout=60)
f = s.makefile("rw", encoding="utf-8", newline="\n")
n = 0


def call(method, params=None):
    global n
    n += 1
    f.write(json.dumps({"id": n, "method": method, "params": params or {}}) + "\n")
    f.flush()
    r = json.loads(f.readline())
    print(method, json.dumps(params or {})[:100], "->", "ok" if r.get("ok") else r.get("error"), flush=True)
    return r


def shot(name):
    time.sleep(1.5)
    call("ui.screenshot", {"path": f"{out}/ctl-{name}.png"})


call("auth", {"token": token})
for width in (1600, 1280):
    call("ui.resize", {"width": width, "height": 900})
    time.sleep(3)
    for tab in ["Home", "Insert", "Draw", "Design", "Transitions", "Animations", "Slide Show", "Record", "Review", "View"]:
        call("ui.set", {"tab": tab})
        shot(f"{width}-{tab.lower().replace(' ', '-')}")
call("ui.set", {"dark": True})
call("ui.resize", {"width": 1600, "height": 900})
for tab in ["Home", "Insert"]:
    call("ui.set", {"tab": tab})
    shot(f"dark-{tab.lower()}")
