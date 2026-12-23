# Copyright (c) 2026 Frode Løes Hvatum - source-available: see LICENSE (MIT licence + Commons Clause + one added condition)
"""
fabpl_link_harness.py - dry-run bench for fabpl_link.py (the FabPL link, v3.3; bench rev 6, session 67; rev 5 = session
62; rev 3 = session 58; rev 2 = session 56; rev 1 = session 41 as sfs_fabpl_link_harness.py). Run from this folder:

    env/bin/python fabpl_link_harness.py fabpl_link.py             all checks (exit 0 = all pass)
    env/bin/python fabpl_link_harness.py fabpl_link.py --mutants   also broken copies; each must FAIL
                                                         (--parallel=N, default 4)
    (rev 2, session 56: link v2 = the ports "Fabulous_Plus_HUI_Link" (the user 2026-12-15) + the rename sfs_fabpl* ->
     fabpl*; part L7 (L7a-L7e): the names (line 37 + the ports from it), the same as the app's (fabpl.py lines
     101-103), socket / log / run lines fabpl*, the help names the ports, an old 'FabPL' port does not stop the link;
     the status line before a ping names them; L6 the new port name; 9 new broken copies)
    (rev 3, session 58: link v3 = FabPL.app's S2; part L8 (L8a-L8h): the STOP kind; STOP from the connected app only;
     a Terminal link with its own reader ends on STOP; STOP before the hello refused; bundle mode never reads the
     Terminal and ends on STOP; a bundle refusal in the log; the stoppable reader; the stop signals; 14 new broken copies)
    (rev 4, session 59: link v3.1 = texts only - the app's button is "Quit FabPL and the HUI MIDI Port" (the user,
     fabpl.py v0.9.14 QUIT_BOTH line 291); part L9: the help, the STOP line and the bundle line say it, the same as the
     app's QUIT_BOTH, the old wording gone; 3 new broken copies)
    (rev 5, session 62: link v3.2 = the STANDALONE FabPL.app (S7): part L10 (L10a-L10f): in_app_bundle (inside an .app's
     Contents = standalone; an alias whose real path is elsewhere = not), use_places (bundle + inside = the socket in
     SUPPORT_DIR, the log in LOGS_DIR; otherwise the source folder as before), the real main() as the standalone (its
     folder made, socket + log there, an app connects, STOP ends it), the ports-exist text names another link (S7b), the
     app's places = the link's; LINK_VERSION below; new broken copies v32)
    (rev 6, session 67: link v3.3 = OWN FOLDER (S8 prep; the user: "Let Paths follow the files' own folder") - the
     bench's own bench_folder / bench_shown / bench_cmd: every path check expects the tested file's own folder (a broken
     copy runs from a temp folder; the app beside the bench is compared after app.folder_places); L7b / L7c / L10b /
     L10e rewritten; part L11 (L11a-L11f): the lines, at import, through a link, another folder + Python with spaces,
     shown_path / command_path, a full path kept, a socket path too long (Terminal + standalone, the real main());
     no folder name of this Mac in the bench; 6 copies re-aimed; new broken copies v33)

The bench keeps its temp folders (socket files, logs, broken copies) in tmp/ beside it itself (BENCH_TMP at the top).
Part L1-L3: frames, message splitting, the Mirror (display zones, blinks, lights, the replay's order).
Part L4: replay = live - a scripted Pro Tools stream (Insert screen with a blinking insert, Parameter mode, page and
value changes, switch names, a real blank, lights of 3 zones, knob rings / meters / time code / small displays the app
ignores, running status) is fed to the REAL app's Hui class (fabpl.py beside this file) live, and to the Mirror;
at every cut point a fresh Hui fed only the replay must equal the live one (display, pending blanks, lights, page,
header, Parameter mode, light zone), and again after the rest of the stream (as the link forwards it).
Part L5: the Link class with a fake MIDI out and fake apps: pings answered with and without an app, replay only when
Pro Tools pings, a synthetic ping first, live forwarding only after GO, the app's ping answers dropped, the allow list,
held switches let go when the app leaves, one app at a time, protocol check, memory reset after a ping gap, the lost
notice once, shut-down.
Part L6: the REAL main() with a fake 'rtmidi' module and REAL Unix sockets in tmp/: refusals (not a Mac, no rtmidi,
ports exist, a link already runs, a file that is not a socket), a left-over socket file removed, hello / OK / replay,
pings through, an app that vanishes while holding ALT/FINE, a second app refused, no hello, a bad frame, q.
Checks logic only - never real MIDI, Pro Tools or the SD+.
"""

import contextlib
import importlib.util
import io
import os
import queue
import shlex
import signal
import socket
import stat
import subprocess
import sys
import tempfile
import threading
import time
import types

# Every temp folder of this bench goes into tmp/ (the folder beside this file); the --mutants runs start this
# file again (same lines) and inherit TMPDIR too.
HERE = os.path.dirname(os.path.abspath(__file__))
BENCH_TMP = os.path.join(HERE, "tmp")
os.makedirs(BENCH_TMP, exist_ok=True)
tempfile.tempdir = BENCH_TMP
os.environ["TMPDIR"] = BENCH_TMP + os.sep
APP_FILE = os.path.join(HERE, "fabpl.py")             # rev 2: was sfs_fabpl.py
PORT_NAME = "Fabulous_Plus_HUI_Link"                  # rev 2 (link v2, the user 2026-12-15): the MIDI names (was "FabPL")
LINK_VERSION = "v3.3"                                 # rev 6: the link version this bench expects (L6l, L7a, L8f)

FAIL_FAST = False
RESULTS = []


# Rev 6 (link v3.3 = OWN FOLDER): the bench's own idea of a file's folder and how the texts show it - written apart
# from fabpl_link.py's shown_path / command_path (fabpl_harness.py has the same three); a broken copy runs from a temp
# folder: every path check expects THAT file's folder, never a fixed one.
def bench_folder(path):
    return os.path.dirname(os.path.realpath(path))


def bench_shown(path):
    home = os.path.expanduser("~").rstrip("/")
    if path == home or path.startswith(home + "/"):
        return "~" + path[len(home):]
    return path


def bench_cmd(path):
    s = bench_shown(path)
    return ("~/" + shlex.quote(s[2:])) if s.startswith("~/") else shlex.quote(s)


def link_lines(path):
    """What fabpl_link.py at path must show: (socket, log, run line, app run line, install line)."""
    f, py = bench_folder(path), bench_cmd(sys.executable)
    return (bench_shown(os.path.join(f, "fabpl_link.sock")), bench_shown(os.path.join(f, "fabpl_link_log.txt")),
            "%s %s/fabpl_link.py" % (py, bench_cmd(f)), "%s %s/fabpl.py" % (py, bench_cmd(f)),
            "%s -m pip install python-rtmidi" % py)


class Stop(Exception):
    pass


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok)))
    if not ok:
        print("  FAIL %s %s" % (name, detail))
        if FAIL_FAST:
            raise Stop(name)


def load(path, tag):
    spec = importlib.util.spec_from_file_location("fabpl_%s_%d" % (tag, time.time_ns()), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def wait_for(cond, timeout=2.0):
    end = time.time() + timeout
    while time.time() < end:
        if cond():
            return True
        time.sleep(0.005)
    return bool(cond())


PING = [0x90, 0x00, 0x00]
PING_REPLY = [0x90, 0x00, 0x7F]
HDR = [0xF0, 0x00, 0x00, 0x66, 0x05, 0x00]


def disp(*pairs):
    """One display SysEx: disp(zone, text, zone, text, ...)."""
    body = []
    for i in range(0, len(pairs), 2):
        text = (pairs[i + 1] + " " * 10)[:10]
        body += [pairs[i]] + [ord(c) for c in text]
    return HDR + [0x12] + body + [0xF7]


def light(zone, port, on):
    return [0xB0, 0x0C, zone, 0xB0, 0x2C, (0x40 if on else 0) + port]


def rows_msgs(row1, row2):
    r = (row1 + " " * 40)[:40] + (row2 + " " * 40)[:40]
    return [disp(z, r[z * 10:z * 10 + 10]) for z in range(8)]


# ---- Part L1-L3: frames, splitting, the Mirror ---------------------------------------------------------------------
def unit_checks(L):
    f = L.frame(L.K_MIDI, [0xB0, 0x0F, 0x1C])
    check("L1 frame = 2 bytes length + kind + payload", f == bytes([0, 4]) + b"M" + bytes([0xB0, 0x0F, 0x1C]), f)
    fr = L.Frames()
    got = []
    for b in f + L.frame(L.K_PING) + L.frame(L.K_HELLO, b"abc"):
        got += fr.feed(bytes([b]))
    check("L1 frames survive a byte-by-byte stream", got == [(b"M", bytes([0xB0, 0x0F, 0x1C])), (b"P", b""),
                                                             (b"H", b"abc")], got)
    check("L1 two frames in one read", L.Frames().feed(L.frame(L.K_GO) + L.frame(L.K_PING)) == [(b"G", b""),
                                                                                                  (b"P", b"")])
    for name, data in (("length 0", bytes([0, 0])), ("too long", bytes([0xFF, 0xFF]))):
        try:
            L.Frames().feed(data)
            ok = False
        except ValueError:
            ok = True
        check("L1 bad frame (%s) = ValueError" % name, ok)
    try:
        L.frame(L.K_MIDI, b"x" * L.MAX_FRAME)
        ok = False
    except ValueError:
        ok = True
    check("L1 a frame past MAX_FRAME is refused", ok)
    msgs, run = L.split_messages([0xB0, 0x0C, 0x1C, 0x2C, 0x40], None)
    check("L2 running status = two messages", msgs == [[0xB0, 0x0C, 0x1C], [0xB0, 0x2C, 0x40]] and run == 0xB0, msgs)
    msgs, run = L.split_messages(disp(0, "abc") + [0x90, 0, 0], None)
    check("L2 SysEx + ping in one read", len(msgs) == 2 and msgs[0][0] == 0xF0 and msgs[1] == PING, msgs)
    check("L2 a lone data byte stays one message", L.split_messages([0x05], None)[0] == [[0x05]])

    m = L.Mirror()
    m.take(disp(0, "Page  3/51", 1, " FabFilter"), 0.0)
    m.take(disp(2, " Pro-Q 4 (", 3, "Ins 1)"), 0.0)
    check("L3 display zones kept (several per message)", m.rows()[0].startswith("Page  3/51 FabFilter Pro-Q 4 (Ins 1)"),
          m.rows())
    m.take(disp(1, ""), 1.0)
    check("L3 a zone gone blank waits (blink?)", m.rows()[0][10:20] == " FabFilter" and 1 in m.blank_since)
    m.take(disp(1, " FabFilter"), 1.2)
    check("L3 ... back within the blink time = still the text, nothing pending",
          m.rows()[0][10:20] == " FabFilter" and not m.blank_since)
    m.take(disp(1, ""), 2.0)
    m.expire(2.39)
    check("L3 ... blank 0.39 s: still pending", 1 in m.blank_since)
    m.expire(2.41)
    check("L3 ... blank 0.4 s = really blank", m.rows()[0][10:20] == " " * 10 and not m.blank_since)
    m.take([0xB0, 0x2C, 0x40], 3.0)
    check("L3 a light without a zone is ignored", m.lights == {})
    m.take([0xB0, 0x0C, 0x1C], 3.0)
    m.take([0xB0, 0x2C, 0x40], 3.0)
    m.take([0xB0, 0x0C, 0x08], 3.0)
    m.take([0xB0, 0x2C, 0x04], 3.0)
    check("L3 lights by (zone, port)", m.lights == {(0x1C, 0): True, (0x08, 4): False}, m.lights)
    m.take(HDR + [0x10, 0, 65, 66, 67, 68, 0xF7], 3.0)
    m.take(HDR + [0x11, 1, 2, 3, 0xF7], 3.0)
    m.take([0xB0, 0x10, 0x05], 3.0)
    m.take([0xA0, 0x00, 0x7F], 3.0)
    check("L3 small display / time code / knob ring / meter not kept", m.rows()[0].startswith("Page  3/51") and
          len(m.lights) == 2)
    m.take(disp(3, ""), 4.0)
    rep = m.replay(4.1)
    zones = [x[7] for x in rep if x[0] == 0xF0]
    check("L3 replay: each zone once, then the pending blank after its text", zones == [0, 1, 2, 3, 3] and
          rep[4][8:18] == [0x20] * 10 and rep[3][8:18] != [0x20] * 10, zones)
    cc = [x for x in rep if x[0] == 0xB0]
    check("L3 replay: lights zone first, then Pro Tools' last light zone again",
          cc == [[0xB0, 0x0C, 0x08], [0xB0, 0x2C, 0x04], [0xB0, 0x0C, 0x1C], [0xB0, 0x2C, 0x40], [0xB0, 0x0C, 0x08]], cc)
    m.reset()
    check("L3 reset forgets everything", m.replay(5.0) == [] and m.led_zone is None)


# ---- Part L4: replay = live (the REAL app's Hui) ---------------------------------------------------------------------
def pro_tools_stream():
    """(t, raw bytes) as Pro Tools might send them: Insert screen with a blinking insert, then Parameter mode."""
    ev = []
    t = 0.0

    def add(dt, raw):
        nonlocal t
        t += dt
        ev.append((round(t, 3), list(raw)))

    add(0.0, light(0x1C, 0, False))
    for m in rows_msgs("Insert 1-4  TR 1", "FabFilter Pro-Q 4"):
        add(0.001, m)
    add(0.01, light(0x08, 4, False) + light(0x1B, 4, False))
    add(0.1, disp(4, ""))                              # the insert blinks: 0.27 s off, 0.51 s on
    add(0.27, disp(4, "FabFilter "))
    add(0.51, disp(4, ""))
    add(0.27, disp(4, "FabFilter "))
    add(0.05, [0xB0, 0x10, 0x03, 0xA0, 0x00, 0x7F])    # a knob ring + a meter (the app ignores them)
    add(0.05, HDR + [0x11, 1, 2, 3, 4, 0xF7])          # time code
    add(0.05, HDR + [0x10, 0, 0x41, 0x42, 0x43, 0x44, 0xF7])   # a small display
    add(0.3, light(0x1C, 0, True))
    for m in rows_msgs("Page  1/51 FabFilter Pro-Q 4 (Ins 1)", "1Gn +9.22 1Fq 1029  1Q  2.80 1Sh Bell"):
        add(0.002, m)
    add(1.2, disp(0, "1Enb Enbl", 1, "1Usd Used", 2, "1Sol Off", 3, "1Shp Bell"))
    add(0.4, disp(4, "1Gn +9.30"))
    add(0.07, [0xB0, 0x0C, 0x1C, 0x2C, 0x42])          # SELECT 1 light ON, running status
    add(0.2, disp(0, "Page  3/51", 1, " FabFilter", 2, " Pro-Q 4 (", 3, "Ins 1)"))
    add(0.02, disp(4, "2Gn -3.10", 5, "2Fq 210.9", 6, "2Q  1.00", 7, "2Sh Bell"))
    add(0.3, disp(7, ""))                              # a real blank: stays blank
    add(0.6, light(0x08, 4, True))                     # ALT/FINE light ON
    add(0.1, disp(5, "2Fq 215.0"))
    add(0.15, disp(6, ""))
    add(0.1, light(0x1B, 4, True) + [0xB0, 0x0C, 0x1C])   # F5 ON, then the plug-in zone named last (no port yet)
    add(0.2, disp(6, "2Q  1.00"))
    add(0.3, light(0x1C, 0, False))                    # back to Insert mode
    for m in rows_msgs("Insert 1-4  TR 2", "FabFilter Pro-Q 4"):
        add(0.001, m)
    add(0.2, disp(4, ""))
    return ev


def tick(h, t):
    """What the app's worker does every tick: blanks past BLINK_HOLD_S expire, the plug-in name settles."""
    h.expire(t)
    h.settle_plugin(t)


def feed(h, events, split=None):
    for t, raw in events:
        tick(h, t - 0.001)
        for m in (split(raw, None)[0] if split else [raw]):
            h.handle(m, t)


def hui_state(h, t, plugin=True):
    tick(h, t)
    s = {"display": "".join(h.display), "pending": sorted(h.pending_blank), "lights": dict(h.lights),
         "page": h.page, "pages": h.pages if h.page is not None else "-", "header": h.header, "mode": h.param_mode(),
         "led_zone": h.led_zone}
    if plugin:
        s["plugin"] = h.plugin
    return s


def differ(a, b):
    return {x: (a[x], b[x]) for x in a if a[x] != b[x]}


def replay_checks(L):
    if not os.path.exists(APP_FILE):
        check("L4 the app fabpl.py is beside the bench (its Hui class is the reference)", False, APP_FILE)
        return
    app = load(APP_FILE, "app")
    stream = pro_tools_stream()
    bad_now, bad_cut, bad_end = [], [], []
    page_first = 0
    plugin_at_27 = None

    def cut(k):
        live = app.Hui(lambda m: None)
        mirror = L.Mirror()
        feed(live, stream[:k])
        for t, raw in stream[:k]:
            for m in L.split_messages(raw, None)[0]:
                mirror.take(m, t)
        tk = (stream[k - 1][0] if k else 0.0) + 0.001
        rep = mirror.replay(tk)
        fresh = app.Hui(lambda m: None)
        for m in rep:
            fresh.handle(m, tk)
        return live, fresh, tk, mirror.page_on and mirror.page_row is not None and mirror.page_row != mirror.row1()

    for k in range(len(stream) + 1):
        live, fresh, tk, first = cut(k)
        page_first += bool(first)
        if not first:                               # no page row in the replay: equal at once (blinks included)
            a, b = hui_state(live, tk, False), hui_state(fresh, tk, False)
            if a != b:
                bad_now.append((k, differ(a, b)))
        a, b = hui_state(live, tk + 0.5), hui_state(fresh, tk + 0.5)
        if a != b:
            bad_cut.append((k, differ(a, b)))
        if k == 27:
            plugin_at_27 = (live.page, fresh.page, live.plugin, fresh.plugin, fresh.rows()[0][:20])
        live, fresh, tk, first = cut(k)             # the rest, as the link forwards it (complete messages)
        feed(live, stream[k:])
        feed(fresh, stream[k:], L.split_messages)
        end = stream[-1][0] + 1.0
        a, b = hui_state(live, end), hui_state(fresh, end)
        if a != b:
            bad_end.append((k, differ(a, b)))
    n = len(stream) + 1
    check("L4 replay = live at once where no page row is needed (display, blinks, lights, page, header, mode)",
          not bad_now, bad_now[:2])
    check("L4 replay = live 0.5 s later at every one of %d cut points (+ the plug-in name)" % n, not bad_cut,
          bad_cut[:2])
    check("L4 ... and after the rest of the stream", not bad_end, bad_end[:2])
    check("L4 some cuts need the page row first (row 1 = switch names by then)", 3 <= page_first < n, page_first)
    check("L4 row 1 = switch names: the new app still has page 1 and the plug-in name",
          plugin_at_27 is not None and plugin_at_27[:2] == (1, 1) and plugin_at_27[2] == plugin_at_27[3] ==
          "FabFilter Pro-Q 4 (Ins 1)" and plugin_at_27[4].startswith("1Enb"), plugin_at_27)
    live = app.Hui(lambda m: None)
    feed(live, stream[:30])
    check("L4 the stream reaches Parameter mode with page 3 (the test means something)", live.param_mode() is True
          and live.page == 3, (live.param_mode(), live.page))


# ---- Part L5: the Link class ---------------------------------------------------------------------------------------
class FakeOut:
    def __init__(self):
        self.sent = []
        self.fail = False

    def send_message(self, msg):
        if self.fail:
            raise OSError("port gone")
        self.sent.append(list(msg))


class FakeLog:
    def __init__(self):
        self.lines = []

    def line(self, text, show=True, t=None):
        self.lines.append(text)

    def has(self, part):
        return any(part in x for x in self.lines)


class FakeClient:
    def __init__(self, L):
        self.L = L
        self.frames = []
        self.live = False
        self.hello = ""
        self.finished = False

    def put(self, data):
        self.frames += self.L.Frames().feed(data)

    def finish(self):
        self.finished = True

    def kinds(self):
        return [k for k, _ in self.frames]

    def midi(self):
        return [list(p) for k, p in self.frames if k == b"M"]


def new_link(L):
    out, log = FakeOut(), FakeLog()
    clock = [0.0]
    return L.Link(out, lambda: clock[0], log), out, log, clock


def hello(L, text="bench app"):
    return L.PROTOCOL + " " + text


def link_checks(L):
    k, out, log, clock = new_link(L)
    for i in range(3):
        k.from_pro_tools(PING, t=float(i))
    check("L5a pings answered with no app (one answer each)", out.sent == [PING_REPLY] * 3, out.sent)
    check("L5a first ping logged once", sum("first HUI ping" in x for x in log.lines) == 1, log.lines)

    k, out, log, clock = new_link(L)
    c = FakeClient(L)
    check("L5b an app is accepted", k.attach(c, hello(L), t=0.0) and c.kinds() == [b"O"], c.frames)
    k.from_pro_tools(disp(0, "early"), t=0.1)
    check("L5b nothing forwarded before GO", c.kinds() == [b"O"], c.kinds())
    k.go(c, t=0.2)
    check("L5b GO with Pro Tools not pinging: no replay, no ping", c.kinds() == [b"O"] and
          log.has("not pinging"), c.kinds())
    k.from_pro_tools(PING, t=0.3)
    k.from_pro_tools(light(0x1C, 0, True), t=0.4)
    check("L5b live after GO: ping + messages forwarded (split)", c.kinds() == [b"O", b"P", b"M", b"M"] and
          c.midi() == [[0xB0, 0x0C, 0x1C], [0xB0, 0x2C, 0x40]], c.frames)

    k, out, log, clock = new_link(L)
    k.from_pro_tools(PING, t=0.0)
    for m in rows_msgs("Page  3/51 FabFilter Pro-Q 4 (Ins 1)", "2Gn -3.10"):
        k.from_pro_tools(m, t=0.1)
    k.from_pro_tools(light(0x1C, 0, True), t=0.2)
    c = FakeClient(L)
    k.attach(c, hello(L), t=1.0)
    k.from_app(c, L.K_GO, b"", t=1.0)
    want = k.mirror.replay(1.0)
    check("L5c GO: OK, a ping first, then the replay (5 zones with text + light zone + light)",
          c.kinds()[:2] == [b"O", b"P"] and c.midi() == want and len(want) == 7, (c.kinds(), len(want)))
    k.from_app(c, L.K_GO, b"", t=1.1)
    check("L5c a second GO replays nothing again", c.midi() == want)
    k.from_app(c, L.K_MIDI, PING_REPLY, t=1.2)
    check("L5d the app's ping answer is dropped (the link answers)", out.sent == [PING_REPLY] and
          k.counts["app ping answers dropped (the link answers)"] == 1, out.sent)

    allowed = [[0xB0, 0x0F, 0x1C], [0xB0, 0x2F, 0x40], [0xB0, 0x2F, 0x00], [0xB0, 0x2F, 0x42], [0xB0, 0x2F, 0x02],
               [0xB0, 0x2F, 0x44], [0xB0, 0x2F, 0x45], [0xB0, 0x0F, 0x08], [0xB0, 0x2F, 0x44], [0xB0, 0x2F, 0x04],
               [0xB0, 0x0F, 0x1B], [0xB0, 0x2F, 0x44], [0xB0, 0x2F, 0x04], [0xB0, 0x48, 0x01], [0xB0, 0x4B, 0x41],
               [0xB0, 0x4C, 0x3F], [0xB0, 0x4C, 0x7F]]
    k2, out2, log2, _ = new_link(L)
    c2 = FakeClient(L)
    k2.attach(c2, hello(L), t=0.0)
    for m in allowed:
        k2.from_app(c2, L.K_MIDI, m, t=0.0)
    check("L5e the app's allow list passes (zones, INSERT/PARAM, SELECT 1/3/4, ALT/FINE, F5, knobs, pages)",
          out2.sent == allowed, [m for m in allowed if m not in out2.sent])
    refused = [([0xB0, 0x0F, 0x10], None), ([0xB0, 0x2F, 0x43], 0x1C), ([0xB0, 0x2F, 0x41], 0x1C),
               ([0xB0, 0x2F, 0x40], 0x08), ([0xB0, 0x2F, 0x45], 0x1B), ([0xB0, 0x2F, 0x60], 0x1C),
               ([0xB0, 0x2F, 0x40], None), ([0x90, 0x3C, 0x7F], None), ([0xB0, 0x4D, 0x01], None),
               ([0xB0, 0x48, 0x40], None), ([0xB0, 0x48, 0x00], None), ([0xB0, 0x47, 0x01], None),
               ([0xE0, 0x00, 0x40], None), (disp(0, "x"), None), ([0xB0, 0x0F], None), ([0xB0, 0x0F, 0x1C, 0x00], None)]
    bad = []
    for m, zone in refused:
        k3, out3, log3, _ = new_link(L)
        c3 = FakeClient(L)
        k3.attach(c3, hello(L), t=0.0)
        if zone is not None:
            k3.from_app(c3, L.K_MIDI, [0xB0, 0x0F, zone], t=0.0)
        k3.from_app(c3, L.K_MIDI, m, t=0.0)
        if out3.sent[1 if zone is not None else 0:] or not log3.has("NOT SENT (link safety rule)"):
            bad.append((m, zone, out3.sent))
    check("L5e refused: other zones / ports (Used = SELECT 2), no zone yet, notes, other CCs, bad steps, SysEx, "
          "short / long", not bad, bad[:3])

    k, out, log, clock = new_link(L)
    c = FakeClient(L)
    k.attach(c, hello(L), t=0.0)
    for m in ([0xB0, 0x0F, 0x08], [0xB0, 0x2F, 0x44]):
        k.from_app(c, L.K_MIDI, m, t=0.0)
    out.sent = []
    k.detach(c, "test", t=1.0)
    check("L5f the app leaves holding ALT/FINE: the link lets go of it", out.sent == [[0xB0, 0x0F, 0x08],
                                                                                     [0xB0, 0x2F, 0x04]] and
          log.has("Let go of ALT/FINE"), out.sent)
    c = FakeClient(L)
    k.attach(c, hello(L), t=2.0)
    for m in ([0xB0, 0x0F, 0x1C], [0xB0, 0x2F, 0x42], [0xB0, 0x2F, 0x02]):
        k.from_app(c, L.K_MIDI, m, t=2.0)
    out.sent = []
    k.detach(c, "test", t=3.0)
    check("L5f a switch pressed and let go: nothing more sent at leave", out.sent == [], out.sent)
    c = FakeClient(L)
    k.attach(c, hello(L), t=4.0)
    for m in ([0xB0, 0x0F, 0x08], [0xB0, 0x2F, 0x44], [0xB0, 0x0F, 0x1C], [0xB0, 0x2F, 0x40]):
        k.from_app(c, L.K_MIDI, m, t=4.0)
    out.sent = []
    k.detach(c, "test", t=5.0)
    check("L5f two held switches: both let go, each with its own zone",
          out.sent == [[0xB0, 0x0F, 0x08], [0xB0, 0x2F, 0x04], [0xB0, 0x0F, 0x1C], [0xB0, 0x2F, 0x00]], out.sent)

    k, out, log, clock = new_link(L)
    a, b = FakeClient(L), FakeClient(L)
    k.attach(a, hello(L, "first"), t=0.0)
    check("L5g a second app is refused (named, with what to do)", not k.attach(b, hello(L, "second"), t=0.1) and
          b.kinds() == [b"X"] and b"another FabPL app" in b.frames[0][1] and b"first" in b.frames[0][1], b.frames)
    k.detach(b, "refused one ends", t=0.2)
    check("L5g the refused one's end does not drop the first app", k.client is a)
    k.detach(a, "quit", t=0.3)
    c = FakeClient(L)
    check("L5g after the first one left, a new app is accepted", k.attach(c, hello(L, "third"), t=0.4))
    k2, _, log2, _ = new_link(L)
    d = FakeClient(L)
    check("L5h another protocol is refused", not k2.attach(d, "fabpl-link-0 old app", t=0.0) and d.kinds() == [b"X"]
          and log2.has("App refused"), d.frames)

    k, out, log, clock = new_link(L)
    k.from_pro_tools(PING, t=0.0)
    k.from_pro_tools(disp(0, "old text"), t=0.1)
    k.from_pro_tools(PING, t=2.9)
    check("L5i a ping gap under 3 s keeps the memory", k.mirror.steady.get(0) is not None)
    k.from_pro_tools(PING, t=6.0)
    check("L5i a ping gap of 3 s+ = Pro Tools restarted: memory fresh, said", k.mirror.steady == {} and
          log.has("memory starts fresh"), k.mirror.steady)
    k.from_pro_tools(disp(0, "new text"), t=6.1)
    c = FakeClient(L)
    k.attach(c, hello(L), t=9.5)
    k.go(c, t=9.5)
    check("L5j GO 3.5 s after the last ping: no replay (Pro Tools gone)", c.kinds() == [b"O"], c.kinds())

    k, out, log, clock = new_link(L)
    k.tick(t=5.0)
    check("L5k no lost notice before any ping", not log.has("No ping from Pro Tools"))
    k.from_pro_tools(PING, t=0.0)
    for t in (1.0, 2.9, 3.0, 3.5, 10.0):
        k.tick(t=t)
    check("L5k the lost notice once (at 3 s)", sum("No ping from Pro Tools" in x for x in log.lines) == 1, log.lines)
    k.from_pro_tools(PING, t=11.0)
    k.tick(t=14.5)
    check("L5k ... and again after pings came back and stopped", sum("No ping from Pro Tools" in x for x in log.lines)
          == 2)

    k, out, log, clock = new_link(L)
    c = FakeClient(L)
    k.attach(c, hello(L), t=0.0)
    for m in ([0xB0, 0x0F, 0x08], [0xB0, 0x2F, 0x44]):
        k.from_app(c, L.K_MIDI, m, t=0.0)
    k.shut_down("bench quit", t=1.0)
    check("L5l shut-down: the app is told (QUIT), its switch let go, its connection finished",
          c.kinds()[-1] == b"Q" and c.finished and out.sent[-2:] == [[0xB0, 0x0F, 0x08], [0xB0, 0x2F, 0x04]],
          (c.kinds(), out.sent))
    e = FakeClient(L)
    check("L5l no app is taken after shut-down", not k.attach(e, hello(L), t=1.1) and b"quitting" in e.frames[0][1])

    k, out, log, clock = new_link(L)
    out.fail = True
    k.from_pro_tools(PING, t=0.0)
    check("L5m a failing port is said, the link goes on", log.has("Could not send to Pro Tools") and k.pings == 1)
    k, out, log, clock = new_link(L)
    c = FakeClient(L)
    k.attach(c, hello(L), t=0.0)
    k.from_app(c, b"Z", b"??", t=0.0)
    check("L5n an unknown frame kind is counted, nothing sent", out.sent == [] and
          k.counts["unknown frames from the app"] == 1)
    lines = k.status_lines(0.5)
    check("L5o status lines name Pro Tools, the app and the memory", lines[0].startswith("LINK STATUS:") and
          "bench app" in lines[0] and any("Remembered display" in x for x in lines), lines[:2])


# ---- Part L6: the REAL main() with fake rtmidi and real sockets ---------------------------------------------------
class FakeMidi:
    def __init__(self):
        self.sources = []
        self.destinations = []
        self.opened = []
        self.closed = []
        self.sent = []
        self.cb = None
        self.ignore = None

    def module(self):
        world = self
        mod = types.ModuleType("rtmidi")
        mod.API_MACOSX_CORE = 7

        class MidiIn:
            def __init__(self, api=None, name=""):
                self.name = name

            def get_ports(self):
                return list(world.sources)

            def open_virtual_port(self, name):
                world.opened.append(("in", name, self.name))

            def ignore_types(self, **kw):
                world.ignore = kw

            def set_callback(self, fn):
                world.cb = fn

            def cancel_callback(self):
                world.cb = None
                world.closed.append(("in callback", self.name))

            def close_port(self):
                world.closed.append(("in", self.name))

        class MidiOut:
            def __init__(self, api=None, name=""):
                self.name = name

            def get_ports(self):
                return list(world.destinations)

            def open_virtual_port(self, name):
                world.opened.append(("out", name, self.name))

            def send_message(self, msg):
                world.sent.append(list(msg))

            def close_port(self):
                world.closed.append(("out", self.name))

        mod.MidiIn = MidiIn
        mod.MidiOut = MidiOut
        return mod

    def pt(self, msg):
        cb = self.cb
        if cb is not None:
            cb((list(msg), 0.0), None)


class TestApp:
    """A bare app on the link's socket."""

    def __init__(self, L, path):
        self.L = L
        self.s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        self.s.settimeout(0.05)
        self.s.connect(path)
        self.fr = L.Frames()
        self.got = []
        self.eof = False

    def send(self, kind, payload=b""):
        self.s.sendall(self.L.frame(kind, payload))

    def hello(self, text="bench app"):
        self.send(self.L.K_HELLO, (self.L.PROTOCOL + " " + text).encode())

    def pump(self):
        if self.eof:
            return
        try:
            data = self.s.recv(4096)
        except socket.timeout:
            return
        except OSError:
            self.eof = True
            return
        if not data:
            self.eof = True
            return
        self.got += self.fr.feed(data)

    def until(self, pred, timeout=2.0):
        end = time.time() + timeout
        while time.time() < end:
            if pred(self):
                return True
            self.pump()
        return bool(pred(self))

    def kinds(self):
        return [k for k, _ in self.got]

    def close(self):
        try:
            self.s.close()
        except OSError:
            pass


class LinkRun:
    """The real main() on a thread; read_line blocks on a queue (put 'q' to quit)."""

    def __init__(self, path, fm=None, patch=None, mac=True, no_rtmidi=False):
        self.L = load(path, "run")
        self.fm = fm or FakeMidi()
        self.dir = tempfile.mkdtemp(prefix="fabpl_l_")
        self.L.SOCKET_FILE = os.path.join(self.dir, "fabpl_link.sock")
        self.L.LOG_FILE = os.path.join(self.dir, "link_log.txt")
        self.L.rtmidi = None if no_rtmidi else self.fm.module()
        self.L.on_mac = lambda: mac
        self.lines = []
        self.L.echo = self.lines.append
        for k, v in (patch or {}).items():
            setattr(self.L, k, v)
        self.keys = queue.Queue()
        self.rc = None
        self.thread = None

    @property
    def sock(self):
        return self.L.SOCKET_FILE

    def read_line(self):
        item = self.keys.get()
        if item is EOFError:
            raise EOFError()
        return item

    def start(self, argv=(), own_reader=True):
        """rev 3: argv (["bundle"] = started by FabPL.app); own_reader False = main() gets no read_line (its default)."""
        def go():
            self.rc = self.L.main(list(argv), self.read_line if own_reader else None)
        self.thread = threading.Thread(target=go, daemon=True)
        self.thread.start()
        return self

    def run_now(self, argv=()):
        """main() that must return at once (a refusal)."""
        self.keys.put("q")
        self.rc = self.L.main(list(argv), self.read_line)
        return self

    def polling_stdin(self):
        """rev 3: stands in for the link's stdin_lines(stop): the keys queue looked at every 0.05 s, "" while empty and
        once stop is set (as the real one: it gives up when stopping)."""
        calls = self.reader_calls = []

        def make(stop, fd=None):
            calls.append(stop)

            def read_line():
                while not stop.is_set():
                    try:
                        item = self.keys.get(timeout=0.05)
                    except queue.Empty:
                        return ""
                    if item is EOFError:
                        raise EOFError()
                    return item
                return ""
            return read_line
        self.L.stdin_lines = make
        return self

    def quit(self, key="q"):
        self.keys.put(key)
        self.thread.join(5.0)
        return self

    def log(self):
        try:
            return open(self.L.LOG_FILE, encoding="utf-8").read()
        except OSError:
            return ""

    def said(self, part):
        return any(part in x for x in self.lines)


def main_checks(path):
    r = LinkRun(path, mac=False).run_now()
    check("L6a not a Mac: refused", r.rc == 2 and r.said("Mac only"), r.lines)
    r = LinkRun(path, no_rtmidi=True).run_now()
    check("L6a no python-rtmidi: refused with the install line", r.rc == 2 and r.said("pip install python-rtmidi"))
    fm = FakeMidi()
    fm.sources = [PORT_NAME]
    r = LinkRun(path, fm=fm).run_now()
    check("L6a the %s ports exist (the app with its own ports): refused, line 81 named" % PORT_NAME, r.rc == 2 and
          r.said("already exist") and r.said("line 81") and r.said("fabpl.py line 81") and fm.opened == [], r.lines)
    r = LinkRun(path)
    with open(r.sock, "w") as f:
        f.write("not a socket")
    r.run_now()
    check("L6a a plain file with the socket's name: refused, the file left alone", r.rc == 2 and
          r.said("not the link's socket file") and os.path.isfile(r.sock), r.lines)
    r.L.remove_socket_file(r.sock)
    check("L6a the socket remover never removes a plain file", os.path.isfile(r.sock))

    r = LinkRun(path)
    stale = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    stale.bind(r.sock)
    stale.close()                                   # a socket file nobody answers on (a link that crashed)
    r.start()
    up = wait_for(lambda: r.fm.cb is not None and os.path.exists(r.sock) and r.said("Ports made"))
    check("L6b a left-over socket file is replaced; ports made by name (rev 2: %s), SysEx not ignored" % PORT_NAME, up and
          ("out", PORT_NAME, PORT_NAME) in r.fm.opened and ("in", PORT_NAME, PORT_NAME) in r.fm.opened and
          r.fm.ignore is not None and r.fm.ignore.get("sysex") is False, (r.fm.opened, r.lines[-3:]))
    check("L6b the socket file is for this user only", up and stat.S_IMODE(os.stat(r.sock).st_mode) == 0o600)
    r2 = LinkRun(path)
    r2.L.SOCKET_FILE = r.sock
    r2.run_now()
    check("L6c a second link while one runs: refused", r2.rc == 2 and r2.said("already runs"), r2.lines)
    check("L6c ... the probe did not disturb the running link", os.path.exists(r.sock) and r.thread.is_alive())

    fm = r.fm
    fm.pt(PING)
    for m in rows_msgs("Page  3/51 FabFilter Pro-Q 4 (Ins 1)", "2Gn -3.10 2Fq 210.9"):
        fm.pt(m)
    fm.pt(light(0x1C, 0, True))
    check("L6d a ping answered with no app", fm.sent == [PING_REPLY], fm.sent)
    a = TestApp(r.L, r.sock)
    a.hello("first")
    ok = a.until(lambda x: x.kinds() == [b"O"])
    check("L6d hello -> OK (the link's name)", ok and b"FabPL link" in a.got[0][1], a.got)
    a.send(r.L.K_GO)
    want = mirror_of(r.L).replay(0.0)
    ok = a.until(lambda x: len(x.got) >= 2 + len(want))
    check("L6d GO -> a ping, then the replay (6 zones + light zone + light)", ok and a.kinds()[1] == b"P" and
          [list(p) for _, p in a.got[2:]] == want and len(want) == 8, (a.kinds(), len(want)))
    fm.pt(PING)
    fm.pt(disp(4, "2Gn -2.00"))
    ok = a.until(lambda x: x.kinds()[-2:] == [b"P", b"M"])
    check("L6d live: Pro Tools' ping and display come through", ok and list(a.got[-1][1]) == disp(4, "2Gn -2.00"),
          a.kinds()[-3:])
    b = TestApp(r.L, r.sock)
    b.hello("second")
    ok = b.until(lambda x: x.eof)
    check("L6e a second app is refused and closed", ok and b.kinds() == [b"X"] and b"another FabPL app" in b.got[0][1],
          b.got)
    fm.sent = []
    for m in ([0xB0, 0x0F, 0x08], [0xB0, 0x2F, 0x44], PING_REPLY, [0x90, 0x3C, 0x7F]):
        a.send(r.L.K_MIDI, bytes(m))
    wait_for(lambda: len(fm.sent) >= 2)
    time.sleep(0.05)
    check("L6f ALT/FINE pressed through the link; the app's ping answer and a note dropped",
          fm.sent == [[0xB0, 0x0F, 0x08], [0xB0, 0x2F, 0x44]], fm.sent)
    a.close()                                        # the app vanishes while holding ALT/FINE
    ok = wait_for(lambda: fm.sent[-2:] == [[0xB0, 0x0F, 0x08], [0xB0, 0x2F, 0x04]])
    check("L6f the app vanished while holding ALT/FINE: the link let go of it", ok and r.said("Let go of ALT/FINE"),
          fm.sent)
    check("L6f the app's leave is said", wait_for(lambda: r.said("App left")))
    fm.pt(PING)
    check("L6g pings still answered after the app left", wait_for(lambda: fm.sent[-1] == PING_REPLY), fm.sent[-2:])
    c = TestApp(r.L, r.sock)
    c.hello("again")
    c.send(r.L.K_GO)
    ok = c.until(lambda x: any(list(p) == disp(4, "2Gn -2.00") for _, p in x.got))
    check("L6g an app started again gets the state at once (the new display value too)", ok and
          c.kinds()[:2] == [b"O", b"P"], c.kinds())
    left = sum("App left" in x for x in r.lines)
    d = TestApp(r.L, r.sock)
    d.s.sendall(bytes([0, 0]))
    ok = d.until(lambda x: x.eof)
    c.pump()
    check("L6h a bad frame before the hello: that connection is dropped, the app stays", ok and not c.eof and
          sum("App left" in x for x in r.lines) == left, (ok, c.eof))
    c.close()
    wait_for(lambda: r.said("App left"))
    r.L.SOCKET_WAIT_S = 0.3
    e = TestApp(r.L, r.sock)
    ok = e.until(lambda x: x.eof, 2.0)
    check("L6i no hello within SOCKET_WAIT_S: told and closed", ok and e.kinds() == [b"X"] and b"no hello" in e.got[0][1],
          e.got)
    f = TestApp(r.L, r.sock)
    f.hello("last")
    f.until(lambda x: x.kinds() == [b"O"])
    f.send(r.L.K_GO)
    f.send(r.L.K_MIDI, bytes([0xB0, 0x0F, 0x08]))
    f.send(r.L.K_MIDI, bytes([0xB0, 0x2F, 0x44]))
    wait_for(lambda: fm.sent[-1:] == [[0xB0, 0x2F, 0x44]])
    r.keys.put("s")
    check("L6j s = status in Terminal", wait_for(lambda: r.said("LINK STATUS:") and r.said("Held by the app: ALT/FINE")),
          r.lines[-6:])
    r.quit()
    check("L6k q: main returned 0", r.rc == 0, r.rc)
    check("L6k q: the app is told the link quit, then its connection ends", f.until(lambda x: x.eof) and
          b"Q" in f.kinds(), f.kinds())
    check("L6k q: the app's held ALT/FINE let go before the ports close", fm.sent[-2:] == [[0xB0, 0x0F, 0x08],
                                                                                         [0xB0, 0x2F, 0x04]], fm.sent[-3:])
    check("L6k q: callback cancelled, both ports closed, socket file gone", ("in callback", PORT_NAME) in fm.closed and
          ("out", PORT_NAME) in fm.closed and ("in", PORT_NAME) in fm.closed and not os.path.exists(r.sock),
          (fm.closed, os.path.exists(r.sock)))
    check("L6k q: the restart advice is said", r.said("Pro Tools lost its console"), r.lines[-2:])
    log = r.log()
    check("L6l the log has the section header and the events", "==== SFS FabPL link %s started" % LINK_VERSION in log and
          "first HUI ping" in log and "App connected" in log and "LINK STATUS" in log, log[:200])
    r = LinkRun(path).start()
    wait_for(lambda: r.said("Ports made"))
    r.quit(EOFError)
    check("L6m end of Terminal input stops the link cleanly", r.rc == 0 and r.said("input closed") and
          not os.path.exists(r.sock), r.lines[-3:])


def mirror_of(L):
    """The replay the link must have sent for L6d: the same messages fed to a fresh Mirror."""
    m = L.Mirror()
    for x in rows_msgs("Page  3/51 FabFilter Pro-Q 4 (Ins 1)", "2Gn -3.10 2Fq 210.9"):
        m.take(x, 0.0)
    for x in L.split_messages(light(0x1C, 0, True), None)[0]:
        m.take(x, 0.0)
    return m


# ---- Broken copies: each must make at least one check FAIL ----------------------------------------------------------
MUTANTS = [
    ("ping answered only with an app", "self._out(PING_REPLY)         # answered at once, with or without an app",
     "self.client is not None and self._out(PING_REPLY)"),
    ("app's ping answer passed on", "if msg == PING_REPLY:\n                self.counts[\"app ping answers dropped",
     "if msg == PING_REPLY and False:\n                self.counts[\"app ping answers dropped"),
    ("held switch not let go", "        for zone, port in sorted(self.held):\n            self._out([0xB0, 0x0F, zone])",
     "        for zone, port in sorted(self.held)[:0]:\n            self._out([0xB0, 0x0F, zone])"),
    ("let-go sends a press", "            self._out([0xB0, 0x2F, port])", "            self._out([0xB0, 0x2F, 0x40 + port])"),
    ("second app accepted", "            elif self.client is not None:\n                why = (\"another FabPL app",
     "            elif False:\n                why = (\"another FabPL app"),
    ("protocol not checked", "elif not (hello == PROTOCOL or hello.startswith(PROTOCOL + \" \")):",
     "elif False:"),
    ("replay before GO (live at once)", "            client.live = False\n            self.app_zone = None",
     "            client.live = True\n            self.app_zone = None"),
    ("no ping before the replay", "                client.put(frame(K_PING))\n                for m in msgs:",
     "                for m in msgs:"),
    ("replay also when Pro Tools is gone", "            if self.connected(t):\n                msgs = self.mirror.replay(t)",
     "            if True:\n                msgs = self.mirror.replay(t)"),
    ("memory kept after a ping gap", "            self.mirror.reset()\n            self.first_ping = t",
     "            self.first_ping = t"),
    ("blink = blank at once", "        if chunk == self.BLANK and steady != self.BLANK:\n            self.blank_since.setdefault(z, t)\n            return",
     "        if False:\n            return"),
    ("pending blank not replayed", "        for z in sorted(self.blank_since):\n            out.append(",
     "        for z in sorted(self.blank_since)[:0]:\n            out.append("),
    ("blink time ignored at replay", "            if t - t0 >= BLINK_HOLD_S:", "            if True:"),
    ("light zone not restored at the end", "        if self.led_zone is not None and (not zones or zones[-1] != self.led_zone):",
     "        if False:"),
    ("lights of only one zone", "        for zone in zones:\n            out.append([0xB0, 0x0C, zone])",
     "        for zone in zones[-1:]:\n            out.append([0xB0, 0x0C, zone])"),
    ("Used switch allowed", "SWITCHES_ALLOWED = {ZONE_PLUGIN: (0, 2, 4, 5),", "SWITCHES_ALLOWED = {ZONE_PLUGIN: (0, 2, 3, 4, 5),"),
    ("switch zone not checked", "                if port in SWITCHES_ALLOWED.get(self.app_zone, ()):",
     "                if port in (0, 2, 4, 5):"),
    ("knob step 0 allowed", "                return None if 0 < (v & 0x3F) <= MAX_DELTA else",
     "                return None if 0 <= (v & 0x3F) <= MAX_DELTA else"),
    ("lost notice every tick", "            if self.last_ping is not None and not self.lost_said and t - self.last_ping >= PING_LOST_S:",
     "            if self.last_ping is not None and t - self.last_ping >= PING_LOST_S:"),
    ("refused app's end drops the app", "            if client is not self.client:\n                return\n            self._let_go(t, \"the app left\")",
     "            self._let_go(t, \"the app left\")"),
    ("detach keeps the app", "            self.client = None\n            self.app_zone = None\n            self.log.line(\"App left",
     "            self.app_zone = None\n            self.log.line(\"App left"),
    ("shut-down does not tell the app", "                c.put(frame(K_QUIT, text.encode(\"utf-8\")))\n", ""),
    ("stale socket file kept", "    remove_socket_file(path)\n    return \"free\"", "    return \"free\""),
    ("any file removed", "        if stat.S_ISSOCK(os.stat(path).st_mode):\n            os.unlink(path)",
     "        if True:\n            os.unlink(path)"),
    ("ports-exist check gone", "    if any(PORT_TO_PRO_TOOLS in p for p in sources) or any(PORT_FROM_PRO_TOOLS in p for p in destinations):",
     "    if False:"),
    ("socket open to everyone", "            os.chmod(self.path, 0o600)", "            os.chmod(self.path, 0o666)"),
    ("SysEx ignored", "in_port.ignore_types(sysex=False,", "in_port.ignore_types(sysex=True,"),
    ("frames: length off by one", "            body = self.buf[2:2 + n]\n            self.buf = self.buf[2 + n:]",
     "            body = self.buf[2:1 + n]\n            self.buf = self.buf[1 + n:]"),
    ("no hello timeout", "                if not attached:\n                    client.put(frame(K_REFUSED, b\"no hello",
     "                if False:\n                    client.put(frame(K_REFUSED, b\"no hello"),
    ("running status lost", "            if b < 0xF0:\n                running = b", "            if False:\n                running = b"),
    ("socket file left at quit", "        remove_socket_file(self.path)\n\n\ndef remove_socket_file", "        pass\n\n\ndef remove_socket_file"),
    # rev 2 (link v2): the port name Fabulous_Plus_HUI_Link, the fabpl* file names
    ("v3 version v2", 'VERSION = "v3.3"', 'VERSION = "v2"'),                  # rev 5: re-aimed (v3.2)
    ("v2 client name old", 'CLIENT_NAME = "Fabulous_Plus_HUI_Link"', 'CLIENT_NAME = "FabPL"'),
    ("v2 Receive From port old", "PORT_TO_PRO_TOOLS = CLIENT_NAME ", 'PORT_TO_PRO_TOOLS = "FabPL" '),
    ("v2 socket old name", 'SOCKET_FILE = "fabpl_link.sock"', 'SOCKET_FILE = "sfs_fabpl_link.sock"'),   # rev 6:
    ("v2 log old name", 'LOG_FILE = "fabpl_link_log.txt"', 'LOG_FILE = "sfs_fabpl_link_log.txt"'),   # re-aimed (v3.3)
    ("v2 run line old", '\nRUN_LINE = "%(python)s %(folder)s/fabpl_link.py"',
     '\nRUN_LINE = "%(python)s %(folder)s/sfs_fabpl_link.py"'),
    ("v2 app run line old", 'APP_RUN_LINE = "%(python)s %(folder)s/fabpl.py"',
     'APP_RUN_LINE = "%(python)s %(folder)s/sfs_fabpl.py"'),
    ("v2 help old port name", '""" % (\n    PORT_TO_PRO_TOOLS, APP_RUN_LINE)', '""" % (\n    "FabPL", APP_RUN_LINE)'),  # rev 4
    ("v2 status old port names", 'row 1 = %s / %s)" % (PORT_TO_PRO_TOOLS,', 'row 1 = %s / %s)" % ("FabPL",'),
    # rev 3 (link v3, session 58): FabPL.app - bundle mode + the app's STOP
    ("v3 STOP not handled", "            if kind == K_STOP:                # v3", "            if False:                # v3"),
    ("v3 STOP does not stop", "                if self.stop_req is not None:\n                    self.stop_req.set()",
     "                if False:\n                    self.stop_req.set()"),
    ("v3 stop event not given to the link", "        link.stop_req = stop_req\n", ""),
    ("v3 bundle flag not read", '    bundle = "bundle" in [str(a).lower() for a in argv]', "    bundle = False"),
    ("v3 bundle reads the Terminal", "        if bundle:                         # v3: no Terminal",
     "        if False:                         # v3: no Terminal"),
    ("v3 bundle stops at once", "                while not stop_req.wait(BUNDLE_WAIT_S):\n                    pass",
     "                pass"),
    ("v3 Terminal loop ignores STOP", "        while not stop_req.is_set():\n            try:\n                line = reader()\n"
     "            except EOFError:\n                say(\"(Terminal input closed - the link stops)\")\n                break\n"
     "            except KeyboardInterrupt:\n                say(\"(Ctrl+C - the link stops)\")\n                break\n"
     "            if stop_req.is_set():\n                break\n",
     "        while True:\n            try:\n                line = reader()\n"
     "            except EOFError:\n                say(\"(Terminal input closed - the link stops)\")\n                break\n"
     "            except KeyboardInterrupt:\n                say(\"(Ctrl+C - the link stops)\")\n                break\n"),
    ("v3 default reader = input()", "        reader = read_line if read_line is not None else stdin_lines(stop_req)",
     "        reader = read_line if read_line is not None else input"),
    ("v3 stdin reader not stoppable", "        while not stop.is_set():\n            if b\"\\n\" in buf[0]:",
     "        while True:\n            if b\"\\n\" in buf[0]:"),
    ("v3 bundle refusal not logged", '        log.line("NOT STARTED (FabPL.app): " + text, False)', "        pass"),
    ("v3 stop signals not installed", "            old.append((sig, signal.signal(sig, handler)))", "            pass"),
    ("v3 stop signal does not stop", "            stop.set()\n        try:\n            old.append",
     "            pass\n        try:\n            old.append"),
    ("v3 stop signals not restored", "            signal.signal(sig, handler)\n", "            pass\n"),
    ("v3 bundle end text = Terminal line", '"open FabPL.app" if bundle else RUN_LINE', "RUN_LINE"),
    # rev 4 (link v3.1, session 59): the app's button "Quit FabPL and the HUI MIDI Port" in the link's texts
    ("v31 help old wording", 'Quit > "Quit FabPL and the HUI MIDI Port" stops', 'Quit > "Quit FabPL and the link" stops'),
    ("v31 stop line old wording", '(its \\"Quit FabPL and the HUI MIDI Port\\").', '(its \\"Quit FabPL and the link\\").'),
    ("v31 bundle line old wording", 'the app\'s \\"Quit FabPL and the HUI MIDI Port\\", "',
     'the app\'s \\"Quit FabPL and the link\\", "'),
    # rev 5 (link v3.2, session 62): the standalone FabPL.app's places (S7a) + one link only (S7b)
    ("v32 version v3.1", 'VERSION = "v3.3"', 'VERSION = "v3.1"'),
    ("v32 standalone never seen", "    STANDALONE[0] = bool(bundle) and in_app_bundle()", "    STANDALONE[0] = False"),
    ("v32 standalone without bundle", "    STANDALONE[0] = bool(bundle) and in_app_bundle()",
     "    STANDALONE[0] = in_app_bundle()"),
    ("v32 socket stays in the source folder", '        SOCKET_FILE = os.path.join(SUPPORT_DIR, "fabpl_link.sock")',
     "        pass"),
    ("v32 log stays in the source folder", '        LOG_FILE = os.path.join(LOGS_DIR, "fabpl_link_log.txt")', "        pass"),
    ("v32 socket name not the app's", 'os.path.join(SUPPORT_DIR, "fabpl_link.sock")', 'os.path.join(SUPPORT_DIR, "link.sock")'),
    ("v32 support folder name", 'SUPPORT_DIR = "~/Library/Application Support/Fabulous Plus Link"',
     'SUPPORT_DIR = "~/Library/Application Support/FabPL"'),
    ("v32 socket folder not made", "            os.makedirs(os.path.dirname(path), exist_ok=True)", "            pass"),
    ("v32 no realpath", '    return ".app/Contents/" in os.path.realpath(path or __file__)',
     '    return ".app/Contents/" in (path or __file__)'),
    ("v32 any .app folder", '    return ".app/Contents/" in os.path.realpath(path or __file__)',
     '    return ".app/" in os.path.realpath(path or __file__)'),
    ("v32 ports text without another link", "already exist - another FabPL link runs from another place",
     "already exist - something runs"),
    ("v32 echo without standalone", '", standalone" if standalone else ""', '""'),
    ("v32 not-a-socket advice names a folder", "is not the link's socket file - move it away, then",
     "is not the link's socket file - move it out of the project folder, then"),
]


def standalone_checks(path):
    """Rev 5 (link v3.2, session 62, S7): started by the STANDALONE FabPL.app (bundle + this file inside the .app) =
    the socket in SUPPORT_DIR and the log in LOGS_DIR (the user's decision a, session 61); Terminal and the alias build
    keep the source folder. One link only: the ports there = another link (or the app's own ports) - refused, both
    named."""
    L = load(path, "standalone")
    d = tempfile.mkdtemp(prefix="fabpl_s_")
    real = os.path.join(d, "fabpl_link.py")
    with open(real, "w") as f:
        f.write("# a stand-in\n")
    alias = os.path.join(d, "Fabulous Plus Link.app", "Contents", "Resources")
    os.makedirs(alias)
    os.symlink(real, os.path.join(alias, "fabpl_link.py"))
    got = [L.in_app_bundle(p) for p in (
        "/Applications/Fabulous Plus Link.app/Contents/Resources/lib/python312.zip/fabpl_link.pyc",
        "/Users/x/Code/FabPL/fabpl_link.py", "/x/Notes.app/fabpl_link.py",
        os.path.join(alias, "fabpl_link.py"))]
    check("L10a in_app_bundle: inside an .app's Contents = True; a source folder, an .app folder outside Contents, an "
          "alias whose real file is elsewhere = False", got == [True, False, False, False], got)
    check("L10a the places: ~/Library/Application Support/Fabulous Plus Link + ~/Library/Logs/Fabulous Plus Link",
          L.SUPPORT_DIR == "~/Library/Application Support/Fabulous Plus Link" and
          L.LOGS_DIR == "~/Library/Logs/Fabulous Plus Link", (L.SUPPORT_DIR, L.LOGS_DIR))
    # L10b use_places: only bundle + inside the .app moves the socket and the log
    out = {}
    for bundle, inside in ((True, True), (True, False), (False, True)):
        M = load(path, "places")
        M.in_app_bundle = lambda p=None, inside=inside: inside
        sa = M.use_places(bundle)
        out[(bundle, inside)] = (sa, M.STANDALONE[0], M.SOCKET_FILE, M.LOG_FILE)
    check("L10b use_places: started by the standalone FabPL.app = the socket in SUPPORT_DIR, the log in LOGS_DIR",
          out[(True, True)] == (True, True, os.path.join(L.SUPPORT_DIR, "fabpl_link.sock"),
                                os.path.join(L.LOGS_DIR, "fabpl_link_log.txt")), out[(True, True)])
    want = link_lines(path)                  # rev 6 (v3.3): this file's own folder
    check("L10b the alias build (bundle, not inside) and a Terminal start: this file's folder (v3.3)",
          out[(True, False)] == out[(False, True)] == (False, False, want[0], want[1]),
          (out[(True, False)], out[(False, True)]))
    # L10c the real main() as the standalone: its folder made, socket + log there, an app connects, STOP ends it
    sup = os.path.join(d, "Support", "Fabulous Plus Link")
    logs = os.path.join(d, "Logs", "Fabulous Plus Link")
    r = LinkRun(path, patch={"SUPPORT_DIR": sup, "LOGS_DIR": logs})
    r.L.in_app_bundle = lambda p=None: True
    r.L.stdin_lines = lambda stop, fd=None: (lambda: (_ for _ in ()).throw(EOFError()))
    r.start(argv=["bundle"], own_reader=False)
    sock = os.path.join(sup, "fabpl_link.sock")
    up = wait_for(lambda: r.said("Ports made") and os.path.exists(sock))
    a = stopper_app(r, "standalone app") if up else None
    r.thread.join(3.0)
    log = ""
    try:
        log = open(os.path.join(logs, "fabpl_link_log.txt"), encoding="utf-8").read()
    except OSError:
        pass
    check("L10c standalone main(): the socket folder made, the socket there (an app said hello + STOP), said "
          "'started by FabPL.app, standalone'", up and a is not None and r.sock == sock and
          r.said("(started by FabPL.app, standalone)") and r.said("connects through %s" % sock), (up, r.sock, r.lines[:2]))
    check("L10c ... the log in LOGS_DIR (its header + the STOP), the link stopped, socket gone", not r.thread.is_alive() and
          r.rc == 0 and "==== SFS FabPL link %s started" % LINK_VERSION in log and "The app asked the link to stop" in log
          and not os.path.exists(sock), (r.rc, log[-200:]))
    # L10d one link only (S7b): the ports there = another link elsewhere, or the app's own ports - both named
    for argv in ((), ("bundle",)):
        fm = FakeMidi()
        fm.destinations = [PORT_NAME]
        r = LinkRun(path, fm=fm).run_now(argv=list(argv))
        check("L10d the ports there (%s): refused - another FabPL link from another place (Terminal, the dev build or the "
              "standalone) or the app's own ports; nothing opened" % ("bundle" if argv else "Terminal"),
              r.rc == 2 and r.said("already exist - another FabPL link runs from another place") and
              r.said("the dev build or the standalone") and r.said("fabpl.py line 81 PORTS = \"own\"") and fm.opened == [],
              r.lines[-1:])
    r = LinkRun(path)
    with open(r.sock, "w") as f:
        f.write("not a socket")
    r.run_now()
    check("L10e a plain file with the socket's name: 'move it away' (no folder named in the advice)",
          r.rc == 2 and r.said("move it away") and not r.said("move it out of"), r.lines[-1:])
    # L10f the app's places = the link's (fabpl.py v0.9.17 use_places)
    if os.path.exists(APP_FILE):
        app = load(APP_FILE, "standalone_app")
        app.in_app_bundle = lambda p=None: True
        M = load(path, "standalone_link")
        M.in_app_bundle = lambda p=None: True
        both = (app.use_places(True), M.use_places(True))
        check("L10f the standalone app and its link: the same SUPPORT_DIR / LOGS_DIR and the same socket file",
              both == (True, True) and app.SUPPORT_DIR == M.SUPPORT_DIR and app.LOGS_DIR == M.LOGS_DIR and
              app.LINK_SOCKET == M.SOCKET_FILE, (both, app.LINK_SOCKET, M.SOCKET_FILE))
    else:
        check("L10f the app fabpl.py is beside the bench", False, APP_FILE)


def name_checks(path):
    """Rev 2 (link v2, the user 2026-12-15: "I want it to be called Fabulous_Plus_HUI_Link. And purge the sfs part of
    the sfs_fabpl."): the MIDI names, the same as the app's; the fabpl* file names; the help; an old 'FabPL' port."""
    L = load(path, "names")
    src = open(path, encoding="utf-8").read()
    ll = src.split("\n")
    check("L7a %s; the MIDI names = %s (line 37; the ports 38-39 follow it)" % (LINK_VERSION, PORT_NAME),
          L.VERSION == LINK_VERSION and
          L.CLIENT_NAME == L.PORT_TO_PRO_TOOLS == L.PORT_FROM_PRO_TOOLS == PORT_NAME and
          ll[36].startswith('CLIENT_NAME = "%s"' % PORT_NAME) and ll[37].startswith("PORT_TO_PRO_TOOLS = CLIENT_NAME ")
          and ll[38].startswith("PORT_FROM_PRO_TOOLS = CLIENT_NAME "), (L.VERSION, ll[36:39]))
    if os.path.exists(APP_FILE):
        app = load(APP_FILE, "names_app")
        app.folder_places(bench_folder(path))     # rev 6 (v3.3): the app moved to this link's folder (a broken copy
        #                                           runs from a temp folder, the app from beside the bench)
        check("L7b the app (fabpl.py) in the link's folder uses the same names: ports, socket, protocol, run lines",
              app.CLIENT_NAME == L.CLIENT_NAME and app.PORT_TO_PRO_TOOLS == L.PORT_TO_PRO_TOOLS and
              app.PORT_FROM_PRO_TOOLS == L.PORT_FROM_PRO_TOOLS and app.LINK_SOCKET == L.SOCKET_FILE and
              app.LINK_PROTOCOL == L.PROTOCOL and app.LINK_RUN_LINE == L.RUN_LINE and app.RUN_LINE == L.APP_RUN_LINE,
              (app.CLIENT_NAME, app.LINK_SOCKET, app.LINK_RUN_LINE, app.RUN_LINE))
    else:
        check("L7b the app fabpl.py is beside the bench", False, APP_FILE)
    want = link_lines(path)                  # rev 6 (v3.3): this file's own folder + this Python
    check("L7c the file names: fabpl_link.sock, fabpl_link_log.txt, fabpl_link.py, fabpl.py (this file's folder); no "
          "'sfs_fabpl' left", (L.SOCKET_FILE, L.LOG_FILE, L.RUN_LINE, L.APP_RUN_LINE) == want[:4] and
          "sfs_fabpl" not in src, (L.SOCKET_FILE, L.LOG_FILE, L.RUN_LINE, L.APP_RUN_LINE))
    check("L7d the help: q = the ports '%s' go away; the app = fabpl.py + its run line" % PORT_NAME,
          'the ports "%s" go away' % PORT_NAME in L.HELP and "The app (fabpl.py)" in L.HELP and L.APP_RUN_LINE in L.HELP,
          L.HELP)
    k = new_link(L)[0]
    first = k.status_lines(0.0)[0]
    check("L7d the status before a ping: row 1 = %s / %s" % (PORT_NAME, PORT_NAME),
          "row 1 = %s / %s)" % (PORT_NAME, PORT_NAME) in first and "FabPL /" not in first, first)
    fm = FakeMidi()
    fm.sources = ["FabPL"]                       # the old link v1 (or an old app) still holds its "FabPL" ports
    r = LinkRun(path, fm=fm).start()
    up = wait_for(lambda: r.said("Ports made"))
    r.quit()
    check("L7e an old 'FabPL' port does not stop link v2: its own ports made, said by name", up and r.rc == 0 and
          ("out", PORT_NAME, PORT_NAME) in fm.opened and r.said('Ports made: "%s"' % PORT_NAME), r.lines[-4:])


def stopper_app(r, name="stopper"):
    """rev 3: an app that says hello and sends STOP; None if the link cannot be reached (a broken copy stopped it)."""
    try:
        a = TestApp(r.L, r.sock)
    except OSError:
        return None
    a.hello(name)
    a.until(lambda x: x.kinds() == [b"O"])
    a.send(r.L.K_STOP)
    return a


def bundle_checks(path):
    """Rev 3 (link v3, session 58 S2): FabPL.app starts the link with --link = main(["bundle"]): no Terminal, it runs until
    the app's STOP (its "Quit FabPL and the link"), logout or a stop signal; a start refusal goes to the log. The STOP
    also ends a link started in Terminal (its reader looks at stdin every 0.2 s and gives up when stopping)."""
    L = load(path, "bundle")
    check("L8a the STOP kind = b'S' (app -> link); rev 4: the help names \"Quit FabPL and the HUI MIDI Port\"",
          L.K_STOP == b"S" and L.K_STOP not in (L.K_HELLO, L.K_GO, L.K_MIDI, L.K_OK, L.K_REFUSED, L.K_PING, L.K_QUIT)
          and '"Quit FabPL and the HUI MIDI Port" stops this link and its ports too' in L.HELP, (L.K_STOP, L.HELP[-90:]))
    # L8b the Link class: STOP from the connected app sets the stop event (said); from another client: nothing
    k, out, log, clock = new_link(L)
    stop = threading.Event()
    k.stop_req = stop
    other = FakeClient(L)
    k.from_app(other, L.K_STOP, b"")
    early = stop.is_set()
    a = FakeClient(L)
    k.attach(a, hello(L))
    k.from_app(a, L.K_STOP, b"")
    check("L8b STOP from the connected app: the stop event set + said; from a client that is not the app: ignored",
          not early and stop.is_set() and log.has("The app asked the link to stop") and
          k.counts["stops asked by the app"] == 1 and k.counts["unknown frames from the app"] == 0,
          (early, stop.is_set(), log.lines[-1:]))
    # L8c Terminal start, its own (default) reader: the app's STOP ends the link like q
    r = LinkRun(path).polling_stdin().start(own_reader=False)
    up = wait_for(lambda: r.said("Ports made") and os.path.exists(r.sock)) and r.thread.is_alive()
    a = stopper_app(r) if up else None
    r.thread.join(3.0)
    check("L8c Terminal start (no read_line given = the link's own stoppable reader): STOP from the app ends it - main "
          "returned 0, the app told, socket file gone, said", up and a is not None and len(r.reader_calls) == 1 and
          not r.thread.is_alive() and r.rc == 0 and a.until(lambda x: x.eof) and b"Q" in a.kinds() and
          not os.path.exists(r.sock) and "The app asked the link to stop" in r.log() and
          r.said("Start the link again (%s)" % r.L.RUN_LINE), (up, r.rc, a.kinds() if a else None, r.lines[-2:]))
    # L8d STOP before the hello: refused like any first frame that is not the hello; the link runs on
    r = LinkRun(path).start()
    wait_for(lambda: r.said("Ports made"))
    b = TestApp(r.L, r.sock)
    b.send(r.L.K_STOP)
    refused = b.until(lambda x: x.eof)
    time.sleep(0.1)
    check("L8d STOP before the hello: refused and closed, the link keeps running", refused and b.kinds() == [b"X"] and
          b"the first message must be the hello" in b.got[0][1] and r.thread.is_alive() and os.path.exists(r.sock),
          b.got)
    r.quit()
    # L8e bundle mode: no Terminal read at all; runs until the app's STOP
    r = LinkRun(path)
    reads = []

    def no_terminal(stop, fd=None):
        reads.append(stop)

        def read_line():
            raise EOFError()                # a bundle's empty input: reading it would stop the link at once
        return read_line
    r.L.stdin_lines = no_terminal
    r.start(argv=["bundle"], own_reader=False)
    up = wait_for(lambda: r.said("Ports made"))
    time.sleep(0.6)
    alive = r.thread.is_alive() and os.path.exists(r.sock)
    if alive:
        stopper_app(r, "FabPL.app")
    r.thread.join(3.0)
    check("L8e bundle: said started by FabPL.app; never reads the Terminal; still running after 0.6 s", up and alive and
          reads == [] and r.said("(started by FabPL.app)") and r.said("Started by FabPL.app (no Terminal)"),
          (up, alive, reads, r.lines[:2]))
    check("L8e bundle: the app's STOP ends it - main returned 0, ports closed, socket gone, 'open FabPL.app' said",
          not r.thread.is_alive() and r.rc == 0 and ("out", PORT_NAME) in r.fm.closed and not os.path.exists(r.sock)
          and r.said("Start the link again (open FabPL.app)") and "The app asked the link to stop" in r.log(),
          (r.rc, r.lines[-2:]))
    # L8f a refusal: bundle = also in the log (NOT STARTED); Terminal = Terminal only (as v2)
    fm = FakeMidi()
    fm.sources = [PORT_NAME]
    r = LinkRun(path, fm=fm).run_now(argv=["bundle"])
    check("L8f bundle refusal (the ports exist): rc 2, said, and written to the log as NOT STARTED (FabPL.app)",
          r.rc == 2 and r.said("already exist") and "NOT STARTED (FabPL.app): The ports" in r.log() and
          "==== SFS FabPL link %s started" % LINK_VERSION in r.log(), r.log()[-200:])
    fm = FakeMidi()
    fm.sources = [PORT_NAME]
    r = LinkRun(path, fm=fm).run_now()
    check("L8f Terminal refusal: no log written (as v2)", r.rc == 2 and r.said("already exist") and r.log() == "",
          r.log()[-200:])
    # L8g the stoppable Terminal reader (a pipe instead of stdin)
    rfd, wfd = os.pipe()
    q = threading.Event()
    read_line = L.stdin_lines(q, rfd)
    os.write(wfd, b"s\nq")
    x = read_line()
    os.write(wfd, b"\n")
    y = read_line()
    out = {}

    def waiter():
        t0 = time.time()
        out["line"] = read_line()
        out["s"] = time.time() - t0
    th = threading.Thread(target=waiter, daemon=True)
    th.start()
    time.sleep(0.3)
    q.set()
    th.join(1.5)
    q2 = threading.Event()
    r2 = L.stdin_lines(q2, rfd)
    os.close(wfd)
    try:
        r2()
        eof = False
    except EOFError:
        eof = True
    os.close(rfd)
    check("L8g the reader: whole lines; a stop ends a waiting read within ~0.2 s; end of input = EOFError",
          (x, y) == ("s", "q") and not th.is_alive() and out.get("line") == "" and out.get("s", 9) < 0.9 and eof,
          ((x, y), out, eof))
    # L8h the stop signals (the bench's main thread): installed, a signal sets the stop, the old handlers come back
    before = [signal.getsignal(s) for s in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP)]
    stop = threading.Event()
    said = []
    old = L.install_stop_signals(stop, said.append)
    h = signal.getsignal(signal.SIGTERM)
    installed = len(old) == 3 and callable(h) and h not in before
    if callable(h):
        h(signal.SIGTERM, None)
    L.restore_signals(old)
    after = [signal.getsignal(s) for s in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP)]
    side = {}

    def off_main():
        side["old"] = L.install_stop_signals(threading.Event(), said.append)
    th = threading.Thread(target=off_main)
    th.start()
    th.join(1.0)
    check("L8h SIGTERM / SIGINT / SIGHUP installed; SIGTERM = stop + said; old handlers back; off the main thread: none, "
          "no error", installed and stop.is_set() and said == ["(SIGTERM - the link stops)"] and after == before and
          side.get("old") == [], (installed, stop.is_set(), said, side))


def wording_checks(path):
    """Rev 4 (link v3.1, session 59): the app's third Quit button is "Quit FabPL and the HUI MIDI Port" (the user;
    fabpl.py v0.9.14 QUIT_BOTH, line 291) - the link's help, its STOP line and its FabPL.app line say the same."""
    L = load(path, "wording")
    want = "Quit FabPL and the HUI MIDI Port"
    src = open(path, encoding="utf-8").read()
    k, out, log, clock = new_link(L)
    k.stop_req = threading.Event()
    a = FakeClient(L)
    k.attach(a, hello(L))
    k.from_app(a, L.K_STOP, b"")
    check("L9a the STOP line in the log names \"%s\"" % want,
          log.has("The app asked the link to stop (its \"%s\")." % want), log.lines[-1:])
    check("L9b the help and the FabPL.app start line name it; the old wording \"Quit FabPL and the link\" is gone",
          ('Quit > "%s" stops this link and its ports too' % want) in L.HELP and
          ('the link runs until the app\'s \\"%s\\", ' % want) in src and "Quit FabPL and the link" not in src,
          L.HELP[-120:])
    if os.path.exists(APP_FILE):
        app = load(APP_FILE, "wording_app")
        check("L9c the app's button (fabpl.py QUIT_BOTH, line 291) = the link's wording", getattr(app, "QUIT_BOTH", None)
              == want and open(APP_FILE, encoding="utf-8").read().split("\n")[290].startswith('QUIT_BOTH = "%s"' % want),
              getattr(app, "QUIT_BOTH", None))


def mutate(src, old, new):
    if src.count(old) != 1:
        raise SystemExit("mutant text not found exactly once: %r (%d)" % (old, src.count(old)))
    return src.replace(old, new)


def own_folder_checks(path):
    """Rev 6 (link v3.3 = OWN FOLDER, session 67, S8 prep; the user: "Let Paths follow the files' own folder"): lines
    40 / 42 / 45-47 hold file names and %(python)s / %(folder)s; folder_places fills them from the file's REAL folder
    and the Python that runs (fabpl.py the same - KF5 / L7b); shown_path / command_path; a full path kept; a socket path
    too long for macOS said so (Terminal / the standalone; the real main()); no folder of this Mac in the link."""
    src = open(path, encoding="utf-8").read()
    ll = src.split("\n")
    L = load(path, "own")
    on = {40: 'SOCKET_FILE = "fabpl_link.sock" ', 42: 'LOG_FILE = "fabpl_link_log.txt" ',
          45: 'RUN_LINE = "%(python)s %(folder)s/fabpl_link.py" ', 46: 'APP_RUN_LINE = "%(python)s %(folder)s/fabpl.py"',
          47: 'INSTALL_LINE = "%(python)s -m pip install python-rtmidi"'}
    check("L11a lines 40 / 42 / 45-47: file names and %(python)s / %(folder)s; no folder of this Mac in the link",
          all(ll[n - 1].startswith(t) for n, t in on.items()) and "/%s/" % os.path.basename(bench_folder(__file__))
          not in src and "~/Desktop" not in src and "env/bin/" not in src, [ll[n - 1][:50] for n in on])
    got = tuple(getattr(L, n) for n in L.PLACE_NAMES)
    check("L11b folder_places at import: socket + log in this file's folder, the run / install lines with this Python",
          got == link_lines(path) and L.FOLDER == bench_folder(path), (got, link_lines(path)))
    d = tempfile.mkdtemp(prefix="fabpl_own_")
    via = os.path.join(d, "fabpl_link.py")
    os.symlink(os.path.realpath(path), via)
    M = load(via, "own_link")
    check("L11c loaded through a link (as the dev build): the real file's folder, not the link's",
          M.FOLDER == bench_folder(path) != os.path.realpath(d) and M.SOCKET_FILE == link_lines(path)[0], (M.FOLDER, d))
    fill = L.folder_places("/Volumes/Work Disk/Fab PL", "/opt/py 3/bin/python3")
    py = "'/opt/py 3/bin/python3'"
    check("L11d a folder + Python with spaces: the files plain, the command lines quoted for Terminal",
          (L.SOCKET_FILE, L.LOG_FILE, L.RUN_LINE, L.APP_RUN_LINE, L.INSTALL_LINE) == (
              "/Volumes/Work Disk/Fab PL/fabpl_link.sock", "/Volumes/Work Disk/Fab PL/fabpl_link_log.txt",
              py + " '/Volumes/Work Disk/Fab PL'/fabpl_link.py", py + " '/Volumes/Work Disk/Fab PL'/fabpl.py",
              py + " -m pip install python-rtmidi") and fill == {"python": py, "folder": "'/Volumes/Work Disk/Fab PL'"},
          (L.SOCKET_FILE, L.RUN_LINE, fill))
    home = os.path.expanduser("~").rstrip("/")
    L.folder_places(os.path.join(home, "My Code", "FabPL"), os.path.join(home, "venv", "bin", "python"))
    check("L11d in the home folder: '~/' shown, kept outside the quotes", L.SOCKET_FILE ==
          "~/My Code/FabPL/fabpl_link.sock" and L.RUN_LINE == "~/venv/bin/python ~/'My Code/FabPL'/fabpl_link.py",
          (L.SOCKET_FILE, L.RUN_LINE))
    L.folder_places()
    got = [L.shown_path(home), L.shown_path(home + "/a b/c"), L.shown_path(home + "x/c"), L.shown_path("/tmp/x"),
           L.command_path(home + "/a b/c"), L.command_path(home + "/abc"), L.command_path("/tmp/a b"),
           L.command_path("/tmp/abc"), L.command_path(home)]
    want = ["~", "~/a b/c", home + "x/c", "/tmp/x", "~/'a b/c'", "~/abc", "'/tmp/a b'", "/tmp/abc", "~"]
    check("L11e shown_path: the home folder (and only it) as ~; command_path: quoted where needed, ~/ outside",
          got == want, list(zip(got, want)))
    M = load(path, "own_full")
    M.PLACE_TEMPLATES["LOG_FILE"] = "/var/tmp/link log.txt"
    M.PLACE_TEMPLATES["SOCKET_FILE"] = "~/x/fab.sock"
    M.folder_places()
    check("L11f a full path on line 42 / 40 ('/...', '~/...') is kept, not put in the folder",
          M.LOG_FILE == "/var/tmp/link log.txt" and M.SOCKET_FILE == "~/x/fab.sock", (M.LOG_FILE, M.SOCKET_FILE))
    # L11g a socket path too long for macOS: the text, then the real main() (Terminal) - said, rc 2
    long_path = os.path.join(BENCH_TMP, "x" * 120 + ".sock")
    n = len(long_path.encode("utf-8"))
    t1 = L.too_long_text(long_path)
    L.STANDALONE[0] = True
    t2 = L.too_long_text(long_path)
    L.STANDALONE[0] = False
    check("L11g too_long_text: the bytes + the path; Terminal = move the folder, the standalone = the home folder name",
          ("too long for macOS (%d bytes" % n) in t1 and "Move this folder to a shorter path" in t1 and
          "home folder name this long is not supported" not in t1 and ("too long for macOS (%d bytes" % n) in t2 and
          "home folder name this long is not supported" in t2 and "Move this folder" not in t2, (t1, t2))
    r = LinkRun(path, patch={"SOCKET_FILE": long_path}).run_now()
    check("L11g the real main() with a socket path too long: rc 2, said 'too long for macOS' (not 'Send me this line')",
          r.rc == 2 and r.said("too long for macOS (%d bytes" % n) and r.said("Move this folder") and
          not r.said("Send me this line"), (r.rc, r.lines[-2:]))


MUTANTS += [
    # rev 6 (link v3.3, session 67, S8 prep): the paths follow the file's own folder
    ("v33 version v3.2", 'VERSION = "v3.3"', 'VERSION = "v3.2"'),
    ("v33 no folder_places at import", "\n\nfolder_places()\n", "\n\n"),
    ("v33 files not in the folder", "            g[name] = shown_path(os.path.join(folder, os.path.expanduser(value)))",
     "            g[name] = value"),
    ("v33 full path joined", "os.path.join(folder, os.path.expanduser(value))", "os.path.join(folder, value)"),
    ("v33 templates never filled", '        if "%(" in value:\n            g[name] = value % fill',
     '        if False:\n            g[name] = value % fill'),
    ("v33 python not quoted", '{"python": command_path(python or sys.executable or "python3")',
     '{"python": (python or sys.executable or "python3")'),
    ("v33 folder not quoted", '"folder": command_path(folder)}', '"folder": folder}'),
    ("v33 abspath not realpath", "FOLDER = os.path.dirname(os.path.realpath(__file__))",
     "FOLDER = os.path.dirname(os.path.abspath(__file__))"),
    ("v33 home not shortened", '        return "~" + path[len(home):]', '        return path'),
    ("v33 home prefix only", 'path.startswith(home + "/")', 'path.startswith(home)'),
    ("v33 tilde inside quotes", '        return "~/" + shlex.quote(p[2:])', '        return shlex.quote(p)'),
    ("v33 too long not said", '            if "too long" in str(exc):     # v3.3', '            if False:     # v3.3'),
    ("v33 too long standalone text", "    if STANDALONE[0]:\n        return text + ", "    if False:\n        return text + "),
    ("v33 install line old pip", 'INSTALL_LINE = "%(python)s -m pip install python-rtmidi"',
     'INSTALL_LINE = "pip install python-rtmidi"'),
]


def run_all(path):
    try:
        probe_dir = tempfile.mkdtemp(prefix="fabpl_b_")
        check("B1 temp folders land in tmp/ beside the bench (never /var/folders)",
              tempfile.gettempdir() == BENCH_TMP and os.path.dirname(probe_dir) == BENCH_TMP, probe_dir)
        L = load(path, "unit")
        L.echo = lambda text: None
        unit_checks(L)
        replay_checks(L)
        link_checks(L)
        main_checks(path)
        name_checks(path)                    # rev 2: link v2's names
        bundle_checks(path)                  # rev 3: link v3 - FabPL.app (bundle mode) + the app's STOP
        wording_checks(path)                 # rev 4: link v3.1 - "Quit FabPL and the HUI MIDI Port"
        standalone_checks(path)              # rev 5: link v3.2 - the standalone FabPL.app's places + one link only
        own_folder_checks(path)              # rev 6: link v3.3 - the paths follow the file's own folder
    except Stop:
        pass


def main():
    global FAIL_FAST
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = [a for a in sys.argv[1:] if a.startswith("--")]
    if not args:
        print(__doc__)
        return 2
    path = os.path.abspath(args[0])
    if "--one" in flags:
        FAIL_FAST = True
        with contextlib.redirect_stdout(io.StringIO()) as buf:
            run_all(path)
        print(buf.getvalue())
        return 0 if all(ok for _, ok in RESULTS) else 1
    t0 = time.time()
    run_all(path)
    bad = [n for n, ok in RESULTS if not ok]
    print("shipped file: %d checks, %d failed (%.0f s)" % (len(RESULTS), len(bad), time.time() - t0))
    rc = 0 if not bad else 1
    if "--mutants" in flags and not bad:
        par = 4
        for f in flags:
            if f.startswith("--parallel="):
                par = int(f.split("=", 1)[1])
        src = open(path, encoding="utf-8").read()
        tmp = tempfile.mkdtemp(prefix="fabpl_m_")
        jobs = [("control (shipped file)", path)]
        for i, (name, old, new) in enumerate(MUTANTS):
            mp = os.path.join(tmp, "m%02d.py" % i)
            with open(mp, "w", encoding="utf-8") as f:
                f.write(mutate(src, old, new))
            jobs.append((name, mp))
        running = []
        results = []
        while jobs or running:
            while jobs and len(running) < par:
                name, mp = jobs.pop(0)
                proc = subprocess.Popen([sys.executable, os.path.abspath(__file__), mp, "--one"],
                                        stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
                running.append((name, proc))
            for item in list(running):
                name, proc = item
                if proc.poll() is not None:
                    out = proc.stdout.read().decode("utf-8", "replace")
                    running.remove(item)
                    first = [l.strip() for l in out.splitlines() if "FAIL" in l or "Error" in l][:1]
                    results.append((name, proc.returncode, first[0] if first else ""))
            time.sleep(0.05)
        caught = 0
        for name, code, first in results:
            if name.startswith("control"):
                ok = code == 0
                print("  %-40s %s" % (name, "passes (as it must)" if ok else "FAILED under load: " + first))
                rc = rc or (0 if ok else 1)
            else:
                ok = code != 0
                caught += ok
                print("  %-40s %s" % (name, ("caught: " + first) if ok else "NOT CAUGHT"))
                rc = rc or (0 if ok else 1)
        print("broken copies caught: %d of %d (%.0f s in all)" % (caught, len(MUTANTS), time.time() - t0))
    return rc


if __name__ == "__main__":
    sys.exit(main())
