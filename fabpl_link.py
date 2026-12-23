# Copyright (c) 2026 Frode Løes Hvatum - source-available: see LICENSE (MIT licence + Commons Clause + one added condition)
"""
fabpl_link.py - the FabPL link (v3.3 session 67: its own folder; v3.2 session 62: the standalone FabPL.app; v3.1 session 59: texts; v3 session 58: FabPL.app; v2 session 56: ports line 37; v1 session 41): it keeps the HUI
console alive for Pro Tools, so the FabPL app (fabpl.py) can quit and start again - a new version, a test, a crash - WITHOUT a Pro Tools restart.

Why: the app's own ports exist only while the app runs, and Pro Tools does not find them again when they come back. The
link owns the two ports (line 37) instead and keeps running; the app talks to it through a local socket file. It:
- answers Pro Tools' HUI pings itself, with or without the app (Pro Tools never sees the console go away);
- remembers what Pro Tools last showed the console: the main display (8 zones) and the lights. An app that connects
  gets that first ("replay"), then everything live - as if Pro Tools had just started;
- passes the app's messages to Pro Tools through an allow list (the same as the app's own: zone selects, INSERT/PARAM,
  SELECT 1 / 3 / 4, ALT/FINE, F5, plug-in knob steps and page messages); the app's own ping answers are dropped;
- when the app leaves while it holds a switch (ALT/FINE), the link lets go of it;
- one app at a time (a second one is told why and refused);
- no ping for PING_LOST_S and then pings again = Pro Tools restarted: the memory starts fresh.
It sends Pro Tools nothing of its own except ping answers and those let-go messages. No other MIDI port is opened.

Order:  1. this link (its own Terminal window)  2. Pro Tools  3. the app (fabpl.py, line 81 PORTS = "link"), any time.
Run:    <python> <this folder>/fabpl_link.py   (v3.3: any folder; the app fabpl.py beside it)
Keys:   click in this Terminal window, type, press Return:  s status  h help  q quit (the ports go away: Pro Tools
        loses its console until it is restarted after the link runs again)
FabPL.app (v3): starts the link when it is not running (fabpl_bundle.py --link): no Terminal - it runs until the app's
        "Quit FabPL and the HUI MIDI Port" (STOP; ends a Terminal link too), logout or SIGTERM; refusals in the log.
Log:    fabpl_link_log.txt in this folder (a new section per start; cut to ~0.5 MB at start); v3.2 STANDALONE FabPL.app: ~/Library
"""

# ---- Settings (change only these) -------------------------------------------------------
SHOW_TRAFFIC = False            # True = every message to / from Pro Tools also in Terminal and the log (pings: never)

# ---- Measured values (change only when told) --------------------------------------------
PING_LOST_S = 3.0               # no ping for this long = Pro Tools is gone (quit, restarted, row 1 changed) - as the app
BLINK_HOLD_S = 0.4              # a display zone blank and back within this long = a blink (as the app)

# ---- Names and limits (do not change) ---------------------------------------------------
VERSION = "v3.3"
LINK_NAME = "FabPL link"
CLIENT_NAME = "Fabulous_Plus_HUI_Link"   # v2 (was "FabPL"): the MIDI name Pro Tools lists - fabpl.py line 101 the same
PORT_TO_PRO_TOOLS = CLIENT_NAME   # Pro Tools: Receive From (a virtual MIDI source) - the names of the app's own ports
PORT_FROM_PRO_TOOLS = CLIENT_NAME # Pro Tools: Send To (a virtual MIDI destination)
SOCKET_FILE = "fabpl_link.sock"   # the app connects here (fabpl.py LINK_SOCKET); v3.3: in this folder (folder_places)
PROTOCOL = "fabpl-link-1"       # the app's hello starts with this (fabpl.py LINK_PROTOCOL)
LOG_FILE = "fabpl_link_log.txt"   # v3.3: in this folder (the standalone: LOGS_DIR, line 79)
LOG_MAX_BYTES = 1000000         # a log bigger than this at start is cut ...
LOG_KEEP_BYTES = 500000         # ... to its last this many bytes
RUN_LINE = "%(python)s %(folder)s/fabpl_link.py"   # v3.3: this Python + this folder (folder_places)
APP_RUN_LINE = "%(python)s %(folder)s/fabpl.py"
INSTALL_LINE = "%(python)s -m pip install python-rtmidi"
SOCKET_WAIT_S = 2.0             # an app must say hello within this long; one send to the app may take at most this long
TICK_S = 0.1                    # the link looks for a lost Pro Tools this often
MAX_FRAME = 4096                # longest socket frame (a HUI display message is ~100 bytes)
TRAFFIC_LINES_MAX = 20          # refused messages: at most this many lines in the log
PING = [0x90, 0x00, 0x00]
PING_REPLY = [0x90, 0x00, 0x7F]
HDR = [0xF0, 0x00, 0x00, 0x66, 0x05, 0x00]   # Mackie HUI SysEx header
DISPLAY_KIND = 0x12             # the main display (4 x 10 characters per row, 8 zones)
ZONE_PLUGIN = 0x1C              # plug-in section: INSERT/PARAM (port 0), SELECT 1 / 3 / 4 (ports 2 / 4 / 5)
ZONE_KEYS = 0x08                # keyboard shortcuts: ALT/FINE = port 4
ZONE_FKEYS = 0x1B               # function keys: F5 = port 4
INSERT_PARAM = (ZONE_PLUGIN, 0) # its light: ON = Parameter mode
PAGE_PATTERN = r"^Page\s*(\d+)\s*/\s*(\d+)"   # the app's: main display row 1 in Parameter mode
SWITCHES_ALLOWED = {ZONE_PLUGIN: (0, 2, 4, 5), ZONE_KEYS: (4,), ZONE_FKEYS: (4,)}   # = the app's allow list
SWITCH_NAMES = {(ZONE_PLUGIN, 0): "INSERT/PARAM", (ZONE_PLUGIN, 2): "SELECT 1", (ZONE_PLUGIN, 4): "SELECT 3",
                (ZONE_PLUGIN, 5): "SELECT 4", (ZONE_KEYS, 4): "ALT/FINE", (ZONE_FKEYS, 4): "F5"}
VPOT_KNOB_1 = 0x08              # plug-in knobs 1-4 = V-pots 08-0b; 0c = the SCROLL V-pot (page messages)
VPOT_SCROLL = 0x0C
MAX_DELTA = 63
# Socket frames, both ways: 2 bytes length (big-endian) + 1 byte kind + payload.
K_HELLO = b"H"                  # app -> link: PROTOCOL + " " + who the app is
K_GO = b"G"                     # app -> link: ready - send the replay, then everything live
K_MIDI = b"M"                   # both ways: one MIDI message
K_OK = b"O"                     # link -> app: accepted (payload: the link's name and version)
K_REFUSED = b"X"                # link -> app: refused (payload: why); the link closes the connection
K_PING = b"P"                   # link -> app: Pro Tools pinged (the link has already answered)
K_QUIT = b"Q"                   # link -> app: the link quits (payload: text)
K_STOP = b"S"                   # v3: app -> link: stop the link (app: "Quit FabPL and the HUI MIDI Port"); after hello only
BUNDLE_WAIT_S = 0.25            # v3, started by FabPL.app: the link looks for a stop this often
STANDALONE = [False]            # v3.2 (S7): True = started by the STANDALONE FabPL.app (this file inside the bundle)
SUPPORT_DIR = "~/Library/Application Support/Fabulous Plus Link"   # ... its socket here (fabpl.py SUPPORT_DIR the same)
LOGS_DIR = "~/Library/Logs/Fabulous Plus Link"                       # ... its log here (fabpl.py LOGS_DIR the same)

import collections
import os
import platform
import re
import queue
import select
import shlex
import signal
import socket
import stat
import sys
import threading
import time
import traceback

try:
    import rtmidi
except ImportError:
    rtmidi = None

now = time.perf_counter


# ---- v3.3 (S8 prep): the paths follow this file's own folder - as fabpl.py v0.9.23 -------------------------------
FOLDER = os.path.dirname(os.path.realpath(__file__))   # the folder fabpl_link.py is in (the dev build: the source folder)
PLACE_NAMES = ("SOCKET_FILE", "LOG_FILE", "RUN_LINE", "APP_RUN_LINE", "INSTALL_LINE")   # lines 40-47
PLACE_TEMPLATES = dict((n, globals()[n]) for n in PLACE_NAMES)   # as written on those lines (folder_places fills them)


def shown_path(path):
    """v3.3: a path as the texts and the log show it - the home folder as "~" (fabpl.py shown_path the same)."""
    home = os.path.expanduser("~").rstrip("/")
    if home and home != "~" and (path == home or path.startswith(home + "/")):
        return "~" + path[len(home):]
    return path


def command_path(path):
    """v3.3: a path for a Terminal command line - shown_path, quoted for the shell where needed; "~/" stays outside."""
    p = shown_path(path)
    if p == "~" or p == "~/":
        return p
    if p.startswith("~/"):
        return "~/" + shlex.quote(p[2:])
    return shlex.quote(p)


def folder_places(folder=None, python=None):
    """v3.3 (S8 prep, the user: "Let Paths follow the files' own folder"): the socket (line 40) and the log (42) in
    FOLDER, the run / install lines (45-47) with the Python that runs this file and FOLDER (fabpl.py folder_places the
    same, so the app and the link meet at one socket). A line that holds a full path keeps it. Runs once at import;
    the standalone then moves the socket and the log to ~/Library (use_places)."""
    folder = folder or FOLDER
    fill = {"python": command_path(python or sys.executable or "python3"), "folder": command_path(folder)}
    g = globals()
    for name in PLACE_NAMES:
        value = PLACE_TEMPLATES[name]
        if "%(" in value:
            g[name] = value % fill
        else:
            g[name] = shown_path(os.path.join(folder, os.path.expanduser(value)))
    return fill


folder_places()


# ---- Small helpers ----------------------------------------------------------------------
def hexstr(msg):
    return " ".join("%02x" % b for b in msg)


def data_len(status):
    """Data bytes after a status byte (channel and common messages) - as the app."""
    high = status & 0xF0
    if high in (0xC0, 0xD0):
        return 1
    if high < 0xF0:
        return 2
    return {0xF1: 1, 0xF2: 2, 0xF3: 1}.get(status, 0)


def split_messages(data, running):
    """Split bytes into MIDI messages (several in one list, running status) - as the app. Returns (messages, running)."""
    out = []
    i = 0
    n = len(data)
    while i < n:
        b = data[i]
        if b == 0xF0:
            j = i + 1
            while j < n and data[j] != 0xF7:
                j += 1
            out.append(list(data[i:j + 1]))
            i = j + 1
            continue
        if b >= 0x80:
            status = b
            if b < 0xF0:
                running = b
            i += 1
        elif running is not None:
            status = running
        else:
            out.append([b])
            i += 1
            continue
        size = data_len(status)
        out.append([status] + list(data[i:i + size]))
        i += size
    return out, running


def frame(kind, payload=b""):
    """One socket frame: 2 bytes length + kind + payload."""
    body = kind + bytes(payload)
    if len(body) > MAX_FRAME:
        raise ValueError("frame too long (%d bytes)" % len(body))
    return bytes((len(body) >> 8, len(body) & 0xFF)) + body


class Frames:
    """Cuts a byte stream into (kind, payload) frames; a bad length raises ValueError (the connection is then dropped)."""

    def __init__(self):
        self.buf = b""

    def feed(self, data):
        self.buf += data
        out = []
        while len(self.buf) >= 2:
            n = (self.buf[0] << 8) | self.buf[1]
            if n < 1 or n > MAX_FRAME:
                raise ValueError("bad frame length %d" % n)
            if len(self.buf) < 2 + n:
                break
            body = self.buf[2:2 + n]
            self.buf = self.buf[2 + n:]
            out.append((body[:1], body[1:]))
        return out


def display_char(b):
    return chr(b) if 0x20 <= b <= 0x7D and b != 0x5C else "·"


def echo(text):
    """Terminal output (the bench replaces this)."""
    print(text, flush=True)


def trim_log(full):
    """A log bigger than LOG_MAX_BYTES keeps only its last LOG_KEEP_BYTES (from a line start)."""
    try:
        size = os.path.getsize(full)
    except OSError:
        return None
    if size <= LOG_MAX_BYTES:
        return None
    with open(full, "rb") as f:
        f.seek(size - LOG_KEEP_BYTES)
        tail = f.read()
    cut = tail.find(b"\n")
    tail = tail[cut + 1:] if cut >= 0 else tail
    with open(full, "wb") as f:
        f.write(b"(older lines cut at start)\n" + tail)
    return size


class Log:
    """Everything goes to the log file; lines marked 'show' are also printed."""

    def __init__(self, path, t_start):
        self.t_start = t_start
        self.lock = threading.Lock()
        self.file = None
        full = os.path.expanduser(path)
        try:
            os.makedirs(os.path.dirname(full), exist_ok=True)
            cut = trim_log(full)
            self.file = open(full, "a", encoding="utf-8")
            self.file.write("\n==== SFS %s %s started %s ====\n" % (LINK_NAME, VERSION, time.strftime("%Y-%m-%d %H:%M:%S")))
            if cut:
                self.file.write("(the log was %d bytes: cut to its last %d)\n" % (cut, LOG_KEEP_BYTES))
            self.file.flush()
        except OSError as exc:
            echo("(log file not written: %s)" % exc)
            self.file = None

    def line(self, text, show=True, t=None):
        stamp = "[%8.3f]" % ((now() if t is None else t) - self.t_start)
        with self.lock:
            if show:
                echo("%s %s" % (stamp, text))
            if self.file:
                self.file.write("%s %s\n" % (stamp, text))
                self.file.flush()

    def close(self):
        with self.lock:
            if self.file:
                self.file.close()
                self.file = None


# ---- What Pro Tools last showed the console ---------------------------------------------
class Mirror:
    """The main display (zones 0-7, 10 character codes each) and the lights, as Pro Tools last set them. A zone that
    goes blank over a text stays 'pending' for BLINK_HOLD_S (Pro Tools blinks inserts) - the app's own rule. It also
    keeps row 1 as it was when it last showed the page ("Page  3/51 FabFilter Pro-Q 4 (Ins 1)"): ~1.2 s after a page
    change Pro Tools swaps row 1 to the switch names, and the app keeps the page number and the plug-in name from
    before - so a replay shows that page row first."""

    BLANK = (0x20,) * 10

    def __init__(self):
        self.reset()

    def reset(self):
        self.steady = {}          # zone -> 10 codes: the text the display shows (a blink keeps its text)
        self.blank_since = {}     # zone -> when it went blank over a text (blink or real change: known after BLINK_HOLD_S)
        self.lights = {}          # (zone, port) -> True / False
        self.led_zone = None      # the zone named by Pro Tools' last light message (a light names its zone first)
        self.page_row = None      # zones 0-3 when row 1 last showed the page (read as the app reads it)
        self.page_on = False      # ... and the app still has that page (no INSERT/PARAM light off since)

    def take(self, msg, t):
        """One complete message from Pro Tools (not a ping). Only the display and the lights are kept: the app reads
        nothing else."""
        if not msg:
            return
        if msg[0] == 0xF0:
            if msg[:6] != HDR or len(msg) < 8 or msg[6] != DISPLAY_KIND:
                return
            body = msg[7:-1] if msg[-1] == 0xF7 else msg[7:]
            changed = False
            i = 0
            while i < len(body):
                z = body[i]
                chunk = tuple(body[i + 1:i + 11])
                if z > 7 or len(chunk) < 10:
                    break
                changed = self._zone(z, chunk, t) or changed
                i += 11
            if changed:
                self._parse()
            return
        if len(msg) == 3 and msg[0] == 0xB0:
            if msg[1] == 0x0C:
                self.led_zone = msg[2]
            elif msg[1] == 0x2C and self.led_zone is not None:
                key = (self.led_zone, msg[2] & 0x0F)
                on = bool(msg[2] & 0x40)
                was = self.lights.get(key)
                self.lights[key] = on
                if key == INSERT_PARAM and was != on:
                    if on:
                        self._parse()
                    else:
                        self.page_on = False

    def _zone(self, z, chunk, t):
        """True when the steady text changed (a blink is no change)."""
        steady = self.steady.get(z, self.BLANK)
        if chunk == steady:
            self.blank_since.pop(z, None)
            return False
        if chunk == self.BLANK and steady != self.BLANK:
            self.blank_since.setdefault(z, t)
            return False
        self.blank_since.pop(z, None)
        self.steady[z] = chunk
        return True

    def row1(self):
        return tuple(self.steady.get(z, self.BLANK) for z in range(4))

    def _parse(self):
        """As the app: row 1 is read when the display changes or the INSERT/PARAM light comes on (not while it is off)."""
        if self.lights.get(INSERT_PARAM) is False:
            return
        row = self.row1()
        if re.match(PAGE_PATTERN, "".join(display_char(b) for chunk in row for b in chunk)):
            self.page_row = row
            self.page_on = True

    def expire(self, t):
        """A zone blank for BLINK_HOLD_S or longer really went blank."""
        changed = False
        for z, t0 in list(self.blank_since.items()):
            if t - t0 >= BLINK_HOLD_S:
                del self.blank_since[z]
                self.steady[z] = self.BLANK
                changed = True
        if changed:
            self._parse()

    def replay(self, t):
        """The messages that rebuild this state in a fresh console: the page row (when row 1 shows something else now),
        every known zone (row 1 in full after a page row), a pending blank after its text, every known light (zone
        first), and Pro Tools' last light zone again at the end."""
        self.expire(t)
        out = []
        done = set()
        row = self.row1()
        if self.page_on and self.page_row is not None and self.page_row != row:
            for z in range(4):
                out.append(HDR + [DISPLAY_KIND, z] + list(self.page_row[z]) + [0xF7])
            for z in range(4):              # row 1 as it is now (a zone blank now: the app waits BLINK_HOLD_S, as live)
                out.append(HDR + [DISPLAY_KIND, z] + list(row[z]) + [0xF7])
            done = {0, 1, 2, 3}
        for z in sorted(self.steady):
            if z not in done:
                out.append(HDR + [DISPLAY_KIND, z] + list(self.steady[z]) + [0xF7])
        for z in sorted(self.blank_since):
            out.append(HDR + [DISPLAY_KIND, z] + list(self.BLANK) + [0xF7])
        zones = sorted(set(zone for zone, _ in self.lights))
        for zone in zones:
            out.append([0xB0, 0x0C, zone])
            for (zz, port), on in sorted(self.lights.items()):
                if zz == zone:
                    out.append([0xB0, 0x2C, (0x40 if on else 0x00) + port])
        if self.led_zone is not None and (not zones or zones[-1] != self.led_zone):
            out.append([0xB0, 0x0C, self.led_zone])
        return out

    def rows(self):
        text = "".join("".join(display_char(b) for b in self.steady.get(z, self.BLANK)) for z in range(8))
        return text[:40], text[40:]


# ---- The link (all logic; every entry point takes the lock) -----------------------------
class Link:
    def __init__(self, out, clock, log):
        self.out = out                # MidiOut to Pro Tools (send_message)
        self.clock = clock
        self.log = log
        self.lock = threading.RLock()
        self.mirror = Mirror()
        self.running = None
        self.first_ping = None
        self.last_ping = None
        self.pings = 0
        self.lost_said = False
        self.client = None            # the app connected now (a Client), or None
        self.app_zone = None          # the switch zone the app selected last (its CC 0f)
        self.held = set()             # (zone, port) the app pressed and has not let go of yet
        self.apps = 0
        self.closing = False
        self.counts = collections.Counter()
        self.stop_req = None          # v3: a threading.Event the app's STOP sets (run() gives it)

    def connected(self, t):
        return self.last_ping is not None and t - self.last_ping < PING_LOST_S

    def _out(self, msg):
        try:
            self.out.send_message(list(msg))
            return True
        except Exception as exc:
            self.counts["send errors"] += 1
            if self.counts["send errors"] <= TRAFFIC_LINES_MAX:
                self.log.line("Could not send to Pro Tools (%s: %s): %s" % (type(exc).__name__, exc, hexstr(msg)))
            return False

    # -- Pro Tools -> link (rtmidi's thread) ----------------------------------------------
    def from_pro_tools(self, data, t=None):
        t = self.clock() if t is None else t
        with self.lock:
            msgs, self.running = split_messages(list(data), self.running)
            for msg in msgs:
                if msg == PING:
                    self._out(PING_REPLY)         # answered at once, with or without an app
                    self._ping(t)
                    if self.client is not None and self.client.live:
                        self.client.put(frame(K_PING))
                    continue
                self.counts["from Pro Tools"] += 1
                self.mirror.take(msg, t)
                if SHOW_TRAFFIC:
                    self.log.line("Pro Tools > " + hexstr(msg), True, t)
                if self.client is not None and self.client.live:
                    self.client.put(frame(K_MIDI, msg))

    def _ping(self, t):
        gap = None if self.last_ping is None else t - self.last_ping
        self.pings += 1
        self.last_ping = t
        self.lost_said = False
        if self.first_ping is None:
            self.first_ping = t
            self.log.line("Pro Tools found the link (first HUI ping) - the console is up.", True, t)
        elif gap is not None and gap >= PING_LOST_S:
            self.mirror.reset()
            self.first_ping = t
            self.log.line("Pro Tools pings again after %.0f s (restarted, or row 1 set again) - the memory starts fresh."
                          % gap, True, t)

    def tick(self, t=None):
        t = self.clock() if t is None else t
        with self.lock:
            if self.last_ping is not None and not self.lost_said and t - self.last_ping >= PING_LOST_S:
                self.lost_said = True
                self.log.line("No ping from Pro Tools for %.0f s - Pro Tools quit, or MIDI Controllers row 1 changed. "
                              "The link keeps the ports: a Pro Tools started again finds them." % PING_LOST_S, True, t)

    # -- app -> link (its socket thread) --------------------------------------------------
    def attach(self, client, hello, t=None):
        """The app's hello. True = this app is the one; False = refused (told why)."""
        t = self.clock() if t is None else t
        with self.lock:
            if self.closing:
                why = "the FabPL link is quitting"
            elif not (hello == PROTOCOL or hello.startswith(PROTOCOL + " ")):
                why = ("this link speaks %s but the app said \"%s\" - use the app and the link of the same version"
                       % (PROTOCOL, hello[:60]))
            elif self.client is not None:
                why = ("another FabPL app is connected to the link (%s) - quit that one first (q + Return in its Terminal "
                       "window), then start this one again" % self.client.hello[len(PROTOCOL):].strip()[:60])
            else:
                why = None
            if why:
                client.put(frame(K_REFUSED, why.encode("utf-8")))
                self.counts["apps refused"] += 1
                self.log.line("App refused: " + why, True, t)
                return False
            self.client = client
            client.hello = hello
            client.live = False
            self.app_zone = None
            self.held = set()
            self.apps += 1
            client.put(frame(K_OK, ("%s %s" % (LINK_NAME, VERSION)).encode("utf-8")))
            self.log.line("App connected (%s)." % (hello[len(PROTOCOL):].strip() or "no name"), True, t)
            return True

    def go(self, client, t=None):
        """The app is ready: Pro Tools' state first (a ping, the display, the lights), then everything live."""
        t = self.clock() if t is None else t
        with self.lock:
            if client is not self.client or client.live:
                return
            if self.connected(t):
                msgs = self.mirror.replay(t)
                client.put(frame(K_PING))
                for m in msgs:
                    client.put(frame(K_MIDI, m))
                text = "%d messages (display + lights)" % len(msgs)
            else:
                text = "nothing - Pro Tools is not pinging the link now"
            client.live = True
            self.log.line("Replayed to the app: %s; now live." % text, True, t)

    def from_app(self, client, kind, payload, t=None):
        t = self.clock() if t is None else t
        with self.lock:
            if client is not self.client:
                return
            if kind == K_GO:
                self.go(client, t)
                return
            if kind == K_STOP:                # v3: the app's "Quit FabPL and the HUI MIDI Port" (v3.1 wording)
                self.counts["stops asked by the app"] += 1
                self.log.line("The app asked the link to stop (its \"Quit FabPL and the HUI MIDI Port\").", True, t)
                if self.stop_req is not None:
                    self.stop_req.set()
                return
            if kind != K_MIDI:
                self.counts["unknown frames from the app"] += 1
                return
            msg = list(payload)
            if msg == PING_REPLY:
                self.counts["app ping answers dropped (the link answers)"] += 1
                return
            why = self.refusal(msg)
            if why:
                self.counts["NOT SENT (link safety rule)"] += 1
                if self.counts["NOT SENT (link safety rule)"] <= TRAFFIC_LINES_MAX:
                    self.log.line("NOT SENT (link safety rule): " + why, True, t)
                return
            if msg[1] == 0x0F:
                self.app_zone = msg[2]
            elif msg[1] == 0x2F:
                key = (self.app_zone, msg[2] & 0x0F)
                if msg[2] & 0x40:
                    self.held.add(key)
                else:
                    self.held.discard(key)
            if self._out(msg):
                self.counts["to Pro Tools"] += 1
            if SHOW_TRAFFIC:
                self.log.line("app > Pro Tools " + hexstr(msg), True, t)

    def refusal(self, msg):
        """None = the app may send this; else why not. The app's own allow list (zone-aware switches)."""
        if len(msg) == 3 and msg[0] == 0xB0 and all(0 <= b <= 0x7F for b in msg[1:]):
            cc, v = msg[1], msg[2]
            if cc == 0x0F:
                return None if v in SWITCHES_ALLOWED else "switch zone %02x is not one the app may use" % v
            if cc == 0x2F:
                port = v & 0x0F
                if v not in (port, 0x40 + port):
                    return "bad switch value %02x" % v
                if port in SWITCHES_ALLOWED.get(self.app_zone, ()):
                    return None
                return "switch port %d in zone %s is not on the list" % (
                    port, "(none selected)" if self.app_zone is None else "%02x" % self.app_zone)
            if 0x40 + VPOT_KNOB_1 <= cc <= 0x40 + VPOT_SCROLL:
                return None if 0 < (v & 0x3F) <= MAX_DELTA else "knob step %02x out of range" % v
        return "not on the allow list: " + hexstr(msg)

    def detach(self, client, why, t=None):
        """The app left (quit, crash, closed the socket)."""
        t = self.clock() if t is None else t
        with self.lock:
            if client is not self.client:
                return
            self._let_go(t, "the app left")
            self.client = None
            self.app_zone = None
            self.log.line("App left (%s). Pro Tools keeps its console - start the app again any time." % why, True, t)

    def _let_go(self, t, why):
        for zone, port in sorted(self.held):
            self._out([0xB0, 0x0F, zone])
            self._out([0xB0, 0x2F, port])
            self.counts["switches let go"] += 1
            self.log.line("Let go of %s (zone %02x port %d): %s while holding it." % (
                SWITCH_NAMES.get((zone, port), "a switch"), zone, port, why), True, t)
        self.held = set()

    def shut_down(self, text, t=None):
        """The link quits: the app is told, any switch it holds is let go of; no app is taken any more."""
        t = self.clock() if t is None else t
        with self.lock:
            self.closing = True
            c = self.client
            if c is not None:
                c.put(frame(K_QUIT, text.encode("utf-8")))
                self._let_go(t, "the link quit")
                self.client = None
                c.finish()

    def status_lines(self, t=None):
        t = self.clock() if t is None else t
        with self.lock:
            if self.last_ping is None:
                pt = "no ping yet (start Pro Tools AFTER the link; row 1 = %s / %s)" % (PORT_TO_PRO_TOOLS,
                                                                                       PORT_FROM_PRO_TOOLS)
            elif self.connected(t):
                pt = "connected"
            else:
                pt = "NOT connected (last ping %.0f s ago)" % (t - self.last_ping)
            app = ("connected (%s)%s" % (self.client.hello[len(PROTOCOL):].strip(), "" if self.client.live else
                                         ", not live yet") if self.client is not None else "none")
            on = ["%02x/%d" % k for k, v in sorted(self.mirror.lights.items()) if v]
            r1, r2 = self.mirror.rows()
            return ["LINK STATUS: Pro Tools %s; pings %d; app %s; apps served %d" % (pt, self.pings, app, self.apps),
                    "Remembered display |%s|" % r1, "                   |%s|" % r2,
                    "Remembered lights ON (zone/port): %s" % (", ".join(on) or "none"),
                    "Held by the app: %s" % (", ".join(SWITCH_NAMES.get(k, "%02x/%d" % k) for k in sorted(self.held))
                                             or "nothing"),
                    "Counts: " + (", ".join("%s %d" % kv for kv in sorted(self.counts.items())) or "nothing yet")]


# ---- The socket side --------------------------------------------------------------------
class Client:
    """One app on the socket. Frames go out through a queue and their own thread: a slow app never holds up the ping
    answers (the link's lock is never held while writing to the socket)."""

    def __init__(self, sock):
        self.sock = sock
        self.q = queue.Queue()
        self.live = False
        self.hello = ""
        self.gone = False

    def put(self, data):
        if not self.gone:
            self.q.put(data)

    def write_loop(self):
        while True:
            data = self.q.get()
            if data is None:
                break
            try:
                self.sock.sendall(data)
            except OSError:
                self.gone = True
                break
        self.shut()

    def finish(self):
        """No more frames: the writer sends what is queued, then closes the socket."""
        self.q.put(None)

    def shut(self):
        try:
            self.sock.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass
        try:
            self.sock.close()
        except OSError:
            pass


class Done(Exception):
    """The connection ends (refused)."""


def client_session(link, sock, stopping):
    """One connection: hello, then frames until it closes. Runs on its own thread."""
    client = Client(sock)
    sock.settimeout(SOCKET_WAIT_S)
    threading.Thread(target=client.write_loop, daemon=True).start()
    frames = Frames()
    attached = False
    why = "it closed the connection"
    try:
        while not stopping.is_set():
            try:
                data = sock.recv(4096)
            except socket.timeout:
                if not attached:
                    client.put(frame(K_REFUSED, b"no hello within %.0f s" % SOCKET_WAIT_S))
                    why = "no hello"
                    break
                continue
            if not data:
                break
            for kind, payload in frames.feed(data):
                if not attached:
                    if kind != K_HELLO:
                        client.put(frame(K_REFUSED, b"the first message must be the hello"))
                        raise Done()
                    attached = link.attach(client, payload.decode("utf-8", "replace"))
                    if not attached:
                        raise Done()
                else:
                    link.from_app(client, kind, payload)
    except Done:
        pass
    except (OSError, ValueError) as exc:
        why = "%s: %s" % (type(exc).__name__, exc)
    finally:
        if attached:
            link.detach(client, why)
        client.finish()


class LinkServer:
    """The socket file the app connects to (only this user may use it)."""

    def __init__(self, link, path):
        self.link = link
        self.path = path
        self.sock = None
        self.stopping = threading.Event()
        self.thread = None

    def start(self):
        s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        try:
            s.bind(self.path)
            os.chmod(self.path, 0o600)
            s.listen(4)
        except OSError:
            s.close()
            raise
        s.settimeout(0.2)
        self.sock = s
        self.thread = threading.Thread(target=self.accept_loop, daemon=True)
        self.thread.start()

    def accept_loop(self):
        while not self.stopping.is_set():
            try:
                c, _ = self.sock.accept()
            except socket.timeout:
                continue
            except OSError:
                if self.stopping.is_set():
                    break
                time.sleep(0.1)
                continue
            threading.Thread(target=client_session, args=(self.link, c, self.stopping), daemon=True).start()

    def stop(self):
        self.stopping.set()
        if self.sock is not None:
            try:
                self.sock.close()
            except OSError:
                pass
        if self.thread is not None:
            self.thread.join(1.0)
        remove_socket_file(self.path)


def remove_socket_file(path):
    """The link's own socket file goes when the link stops (never any other kind of file)."""
    try:
        if stat.S_ISSOCK(os.stat(path).st_mode):
            os.unlink(path)
    except OSError:
        pass


def socket_state(path):
    """'free' (no file, or a left-over socket file of a link that crashed: removed), 'running' (a link answers) or
    'not a socket' (some other file has that name: left alone)."""
    try:
        st = os.stat(path)
    except FileNotFoundError:
        return "free"
    if not stat.S_ISSOCK(st.st_mode):
        return "not a socket"
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.settimeout(1.0)
    try:
        s.connect(path)
        return "running"
    except OSError:
        pass
    finally:
        s.close()
    remove_socket_file(path)
    return "free"


# ---- Main -------------------------------------------------------------------------------
def on_mac():
    return platform.system() == "Darwin"


def close_port(port):
    for name in ("cancel_callback", "close_port", "delete"):
        fn = getattr(port, name, None)
        if fn:
            try:
                fn()
            except Exception:
                pass


def make_midi_callback(link):
    said = [0]

    def received(event, data=None):
        try:
            link.from_pro_tools(event[0])
        except Exception as exc:          # never let one bad message stop the link
            said[0] += 1
            if said[0] <= 10:
                link.log.line("LINK ERROR (%d): %r - tell me this line.\n%s" % (said[0], exc, traceback.format_exc()))
    return received


HELP = """Type a letter and press Return (click in this Terminal window first):
  s  status: Pro Tools, the app, what the link remembers
  h  this help
  q  quit the link - the ports "%s" go away and Pro Tools loses its console (start the link again, then
     restart Pro Tools)
Leave this window open while you work. The app (fabpl.py) can quit and start again any time:
    %s
The app's window: Quit > "Quit FabPL and the HUI MIDI Port" stops this link and its ports too (v3).""" % (
    PORT_TO_PRO_TOOLS, APP_RUN_LINE)


def stdin_lines(stop, fd=None):
    """v3: the Terminal reader (as the app's): it looks at stdin every 0.2 s (select) and gives up when stop is set (the
    app's STOP) - input() would wait for a key forever. Returns "" once stopping; EOFError at the end of input."""
    buf = [b""]

    def read_line():
        f = sys.stdin.fileno() if fd is None else fd
        while not stop.is_set():
            if b"\n" in buf[0]:
                line, buf[0] = buf[0].split(b"\n", 1)
                return line.decode("utf-8", "replace")
            ready, _, _ = select.select([f], [], [], 0.2)
            if ready:
                chunk = os.read(f, 1024)
                if not chunk:
                    raise EOFError()
                buf[0] += chunk
        return ""
    return read_line


def in_app_bundle(path=None):
    """v3.2 (S7): True = this code runs from INSIDE an .app - the standalone FabPL.app (py2app without -A); the alias
    build's fabpl_link.py resolves to the source folder (fabpl.py in_app_bundle the same)."""
    return ".app/Contents/" in os.path.realpath(path or __file__)


def use_places(bundle):
    """v3.2 (S7a): started by the STANDALONE FabPL.app = the socket in SUPPORT_DIR, the log in LOGS_DIR (fabpl.py's
    use_places gives the app the same socket); Terminal and the alias build keep this file's folder (v3.3:
    folder_places). -> STANDALONE[0]."""
    global SOCKET_FILE, LOG_FILE
    STANDALONE[0] = bool(bundle) and in_app_bundle()
    if STANDALONE[0]:
        SOCKET_FILE = os.path.join(SUPPORT_DIR, "fabpl_link.sock")
        LOG_FILE = os.path.join(LOGS_DIR, "fabpl_link_log.txt")
    return STANDALONE[0]


def too_long_text(path):
    """v3.3: the socket file's path is longer than macOS allows (about 104 bytes) - a folder deep down (Terminal, the
    dev build) or, in the standalone, a long home folder name (README: Requirements)."""
    text = "The socket file's path is too long for macOS (%d bytes; about 104 at most): %s. " % (
        len(os.path.expanduser(path).encode("utf-8")), shown_path(os.path.expanduser(path)))
    if STANDALONE[0]:
        return text + "The standalone FabPL.app keeps it in your home folder's Library: a home folder name this long " \
                      "is not supported (README: Requirements)."
    return text + "Move this folder to a shorter path (for example ~/FabPL), then start the link again."


def refuse(text, bundle):
    """A start refusal: said in Terminal; v3, started by FabPL.app (no Terminal): also written to the log."""
    echo(text)
    if bundle:
        log = Log(LOG_FILE, now())
        log.line("NOT STARTED (FabPL.app): " + text, False)
        log.close()
    return 2


def install_stop_signals(stop, say):
    """v3, FabPL.app: SIGTERM (logout, kill), SIGINT and SIGHUP = stop cleanly. Only the main thread may do this (the
    bench runs main() on a thread: then none). Returns [(signal, old handler)]."""
    old = []
    for name in ("SIGTERM", "SIGINT", "SIGHUP"):
        sig = getattr(signal, name, None)
        if sig is None:
            continue

        def handler(signum, frame, name=name):
            say("(%s - the link stops)" % name)
            stop.set()
        try:
            old.append((sig, signal.signal(sig, handler)))
        except (ValueError, OSError):
            pass
    return old


def restore_signals(old):
    for sig, handler in old:
        try:
            signal.signal(sig, handler)
        except (ValueError, OSError, TypeError):
            pass


def main(argv=None, read_line=None):
    argv = sys.argv[1:] if argv is None else argv
    bundle = "bundle" in [str(a).lower() for a in argv]    # v3: started by FabPL.app (fabpl_bundle.py --link)
    standalone = use_places(bundle)      # v3.2 (S7a): the standalone's socket + log in ~/Library
    echo("%s %s - Python %s%s" % (LINK_NAME, VERSION, sys.version.split()[0], (" (started by FabPL.app%s)" % (
        ", standalone" if standalone else "")) if bundle else ""))
    if not on_mac():
        return refuse("The link runs on the Mac only (it makes macOS virtual MIDI ports).", bundle)
    if rtmidi is None:
        return refuse("python-rtmidi is missing. Install it with:\n    %s" % INSTALL_LINE, bundle)
    path = os.path.expanduser(SOCKET_FILE)
    if standalone:                       # v3.2: ~/Library/Application Support/Fabulous Plus Link may not be there yet
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
        except OSError as exc:
            return refuse("The folder for the link's socket could not be made (%s: %s)." % (type(exc).__name__, exc),
                          bundle)
    state = socket_state(path)
    if state == "running":
        return refuse("The FabPL link already runs (in another Terminal window) - use that one. This one stops.", bundle)
    if state == "not a socket":
        return refuse("%s is there but is not the link's socket file - move it away, then start the link "
                      "again." % SOCKET_FILE, bundle)
    api = getattr(rtmidi, "API_MACOSX_CORE", getattr(rtmidi, "API_UNSPECIFIED", 0))
    look_in = rtmidi.MidiIn(api, CLIENT_NAME + " check")
    look_out = rtmidi.MidiOut(api, CLIENT_NAME + " check")
    try:
        sources = [str(p) for p in look_in.get_ports()]
        destinations = [str(p) for p in look_out.get_ports()]
    finally:
        close_port(look_in)
        close_port(look_out)
    if any(PORT_TO_PRO_TOOLS in p for p in sources) or any(PORT_FROM_PRO_TOOLS in p for p in destinations):
        return refuse("The ports \"%s\" already exist - another FabPL link runs from another place (a Terminal link, or "
                      "the other FabPL.app: the dev build or the standalone - each keeps its link in its own folder), or "
                      "the FabPL app runs with its own ports (fabpl.py line 81 PORTS = \"own\"). Only one may run: quit "
                      "that one first (q + Return in its Terminal window, or its window's Quit), then start the link "
                      "again." % PORT_TO_PRO_TOOLS, bundle)       # v3.2 (S7b): one link only
    log = Log(LOG_FILE, now())
    try:
        return run(api, log, read_line, path, bundle)
    finally:
        log.close()


def run(api, log, read_line, path, bundle=False):
    say = log.line
    out_port = rtmidi.MidiOut(api, CLIENT_NAME)
    in_port = rtmidi.MidiIn(api, CLIENT_NAME)
    link = server = None
    stopping = threading.Event()
    stop_req = threading.Event()        # v3: q, end of input, Ctrl+C, a stop signal or the app's STOP
    try:
        out_port.open_virtual_port(PORT_TO_PRO_TOOLS)
        in_port.open_virtual_port(PORT_FROM_PRO_TOOLS)
        in_port.ignore_types(sysex=False, timing=True, active_sense=True)
        link = Link(out_port, now, log)
        link.stop_req = stop_req
        in_port.set_callback(make_midi_callback(link))
        server = LinkServer(link, path)
        try:
            server.start()
        except OSError as exc:
            server = None
            if "too long" in str(exc):     # v3.3: a folder deep down - macOS keeps a socket file's path short
                say(too_long_text(path))
            else:
                say("Could not open the socket file %s (%s: %s). Send me this line." % (
                    SOCKET_FILE, type(exc).__name__, exc))
            return 2

        def ticker():
            while not stopping.wait(TICK_S):
                link.tick()
        threading.Thread(target=ticker, daemon=True).start()
        say("Ports made: \"%s\" (Pro Tools Receive From) and \"%s\" (Pro Tools Send To). Pro Tools: Setup > Peripherals > "
            "MIDI Controllers row 1 = those two ports; start Pro Tools AFTER the link." % (
                PORT_TO_PRO_TOOLS, PORT_FROM_PRO_TOOLS))
        say("The app (line 81 PORTS = \"link\") connects through %s - start it any time. Waiting for Pro Tools' first "
            "ping ..." % SOCKET_FILE)
        if bundle:                         # v3: no Terminal - wait for the app's STOP or a stop signal
            say("Started by FabPL.app (no Terminal): the link runs until the app's \"Quit FabPL and the HUI MIDI Port\", "
                "logout or a stop signal.")
            old = install_stop_signals(stop_req, say)
            try:
                while not stop_req.wait(BUNDLE_WAIT_S):
                    pass
            finally:
                restore_signals(old)
            return 0
        say(HELP)
        reader = read_line if read_line is not None else stdin_lines(stop_req)
        while not stop_req.is_set():
            try:
                line = reader()
            except EOFError:
                say("(Terminal input closed - the link stops)")
                break
            except KeyboardInterrupt:
                say("(Ctrl+C - the link stops)")
                break
            if stop_req.is_set():
                break
            cmd = (line or "").strip().lower()
            if cmd == "q":
                break
            if cmd == "s":
                for text in link.status_lines():
                    say(text)
            elif cmd in ("h", "?", "help"):
                say(HELP)
            elif cmd:
                say("Unknown key \"%s\" - h + Return = help" % cmd)
    finally:
        stopping.set()
        if link is not None:
            link.shut_down("the FabPL link quit - Pro Tools lost its console; start the link again, then restart Pro Tools")
        close_port(in_port)
        close_port(out_port)
        if server is not None:
            server.stop()
        if link is not None:
            for text in link.status_lines():
                say(text)
        say("Link stopped: the ports \"%s\" are gone - Pro Tools lost its console. Start the link again (%s), then "
            "restart Pro Tools." % (PORT_TO_PRO_TOOLS, "open FabPL.app" if bundle else RUN_LINE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
