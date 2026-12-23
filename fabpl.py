# Copyright (c) 2026 Frode Løes Hvatum - source-available: see LICENSE (MIT licence + Commons Clause + one added condition)
"""
fabpl.py - Fabulous Plus Link (FabPL): the Stream Deck + app for FabFilter Pro-Q 4 in Pro Tools (v0.9.31, session 73).
v0.7: AUDIOSUITE (73-78); v0.7.1: dB RANGE (79-80); v0.8: LINK (81); v0.8.1: TERMINAL SD+; v0.8.2: START RULE; v0.9: FINE FINDS Hz;
v0.9.1: BOX; v0.9.2: WAKE; v0.9.3: READ RANGE; v0.9.4: RANGE KEY; v0.9.5: STOP; v0.9.6: CUTS; v0.9.7: KEYS; v0.9.8: CALM; v0.9.9: ALL CALM; v0.9.10: GUIDE; v0.9.11: WIDE GUIDE; v0.9.12: FabPL.app; v0.9.13: AX ASK; v0.9.14: BAND STRIP; v0.9.15: DARKER 1-8; v0.9.16: AX LATER; v0.9.17: STANDALONE; v0.9.18: DEV NAME; v0.9.19: EXPERT; v0.9.20: LICENSE; v0.9.21: BAND PICKER KEY; v0.9.22: NO SD+ RED, HIDE TIMER, NOTCH FINE, SETTINGS UPDATE; v0.9.23: OWN FOLDER; v0.9.24: HIDE TAKES TURNS; v0.9.25: PRESETS; v0.9.26: KEY 8 CALM, SD+ WRITE; v0.9.27: SOLO BAND, DYNAMICS BURST; v0.9.28: TESTED-WITH NOTE; v0.9.29: SETTINGS BACKUP, LONG TRACK NAMES; v0.9.30: TRACK SWITCH; v0.9.31: NUMPAD DIGITS.
What it does: it owns the Stream Deck + over USB and is its own HUI console in Pro Tools (Setup > Peripherals > MIDI
Controllers row 1), and reads / steps Pro-Q 4's parameters through accessibility (AX). Two modes - key 8 ("Dynamics" /
"Back"): a tap switches Standard <-> Dynamics, held 1 s = Fab Q4 (re-sync). Top keys (both modes): Band Picker (the
strip's colour; all 24 bands, 11 at a time; an unused one = add it; strip field 4 = Back) | Presets | On/Off (Standard) | Solo Band.
STANDARD: knobs Gain / Frequency / Q / Shape (one shape per click). Hold key 5 (Fine): knob 2 = tiny scrolls on the
band's Hz value in Pro-Q 4 (the app moves the pointer; move the mouse = stop at once), knob 4 = Slope. Key 6 = Range.
DYNAMICS: knobs Dynamic Range / Threshold / Attack / Release (AX steps on their own thread; v0.9.27: a BURST per report, more the faster you turn);
key 3 empty (v0.9.27), key 5 Spectral on / off, key 6 Audition (on while held), key 7 Bypass Dynamics (on = bypassed).
A swipe in from the strip's right / left border = next / previous band in use; it stops at the last / first band in use
(v0.9.21; line 41 True = next past the last ADDS a band, as before). When Pro Tools drops the console into Insert mode the app presses INSERT/PARAM ONCE by itself (it is a toggle).
It sends Pro Tools only: the ping answer, INSERT/PARAM, SELECT 1 / 3 / 4 (never SELECT 2 = Used), plug-in knob steps
and page messages (ALT/FINE / F5 only if lines 38-39 are True), via the FabPL link / own ports; no other MIDI port is
opened or listened to. Through AX it reads, and steps only: "Band n Used" + "Enabled" up (new band), Shape, Dynamic Range,
Threshold, Attack, Release, Spectral / Dynamics Enabled, Side Chain Audition, a preset's Frequency (Audition off at let-go,
band / mode change and quit). Fine: pointer MOVES + Command pixel wheel scrolls only. v0.9.25 Presets (key 2): ONE double-click on the new band's dot + numpad digit keys + Return = FabPL's only mouse button and keys; never a drag.
WINDOW (v0.6): the "FabPL" icon by the clock (dot green ready / orange busy / red needs you); click it = show / hide a
small window: what to do, Pro Tools talks to the ports?, the last 3 events, buttons HUI setup guide / Hide / Quit.
Before:  nothing to quit - SoundFlow may run beside it. OR open FabPL.app (v0.9.12): it starts the link, no Terminal.
Run:     the FabPL link FIRST (own Terminal window): <python> <this folder>/fabpl_link.py (v0.9.23: any folder)
Then:    Pro Tools (row 1 HUI: Receive From / Send To "Fabulous_Plus_HUI_Link"), then this app - it can quit and start again:
         <python> <this folder>/fabpl.py   (line 81 PORTS = "own": no link, as v0.7.1)
Keys:    click in this Terminal window, type, press Return:  s status  t (t4) Pro-Q 4 test  f Fine test  h help  q quit
         k5 / k8 1.3 / n1 +3 / wr / wl / f2 +3 -3 / p1 = the Terminal SD+ (tap key 5, hold key 8, knob clicks, swipes, Fine, preset 1)
         (let go of the Fine key before q: the app also lets go of ALT/FINE at quit); the window's Quit = q
Log:     fabpl_log.txt in this folder (a new section per start; cut to its last ~1.5 MB at start); v0.9.17 STANDALONE FabPL.app: ~/Library
"""
# ---- Settings (change only these) -------------------------------------------------------
SWIPE_IN_FROM_RIGHT = "next band"       # a swipe that starts at the strip's RIGHT border ("previous band" flips it)
SWIPE_IN_FROM_LEFT = "previous band"    # a swipe that starts at the strip's LEFT border
SWIPE_BORDER_PX = 100                   # "at the border" = the swipe starts this close to it (the strip is 800 px)
KEY_ACTIONS = {1: "bands", 2: "presets", 3: "on off", 4: "solo", 5: "fine", 6: "range", 8: "mode"}   # Standard; 1-4 top
KEY_TITLES = {1: "Band Picker", 2: "Presets", 3: "On/Off", 4: "Solo Band", 5: "Fine", 6: "Range", 8: "Dynamics"}   # 8: tap = to
FINE_SENDS_ALT_FINE = False             # True = while Fine is held, also hold Pro Tools' HUI ALT/FINE switch
FINE_PRESSES_F5 = False                 # True = ... and plug-in knobs to "fixed" mode (HUI F5) meanwhile
USE_AX = True                           # read Pro-Q 4's "Band n Used" (skip unused bands, New Band); False = v0
NEW_BAND_PAST_LAST = False              # True = "next band" past the last band in use adds a band (needs AX; v0.9.21 off)
KNOB_PRESSES = {1: None, 2: None, 3: None, 4: None}   # pressing knob 1-4 (v0.4: 1 "on off", 2 "solo", 3 "next shape")
#                 name        slow  fast  invert     (units per click; 1 unit = 1/719 of the range)
KNOB_GAIN =      ("Gain",       2,    8,  False)   # 1 unit = 0.083 dB
KNOB_FREQUENCY = ("Frequency",  1,   10,  False)   # 1 unit = about 1 % (x1.010)
KNOB_Q =         ("Q",          2,    8,  False)
KNOB_SLOPE =     ("Slope",      5,   40,  False)
SLOW_CLICK_MS = 400             # clicks this far apart or more = the slow units
FAST_CLICK_MS = 100             # clicks this close or closer = the fast units; in between = in proportion
MAX_UNITS_PER_REPORT = 120      # most units one knob report may move (stops runaway jumps)
REQUIRE_PRO_TOOLS_FRONT = False # True = the SD+ sends nothing unless Pro Tools is the front app
PROGRESS_AFTER_S = 2.0          # a band change that takes longer than this shows a progress bar
BRIGHTNESS = 60                 # percent, keys and strip
SHOW_KNOB_LINES = False         # True = print every knob report in Terminal (the log has them either way)
FINE_BY_SCROLL = True           # Fine held: the pointer on Pro-Q 4's Hz value, knob 2 = tiny scrolls; False = v0.3 Fine
FINE_PX_SLOW = 1                # pixels per knob-2 click, slow clicks (SLOW_CLICK_MS apart or more); 1 px = ~0.08 %
FINE_PX_FAST = 4                # ... quick clicks (FAST_CLICK_MS apart or closer); in between in proportion; 1 = always 1
KEY_ACTIONS_DYNAMICS = {1: "bands", 2: "presets", 4: "solo", 5: "spectral", 6: "audition",
                        7: "dynamics bypass", 8: "mode"}                     # the keys in Dynamics mode (v0.9.27: 3 empty)
KNOB_4 = "shape"                # knob 4 in Standard mode: "shape" (Slope while Fine is held) or "slope" (v0.4)
FAB_Q4_HOLD_S = 1.0             # the Mode key held this long = Fab Q4 (a shorter tap switches Standard <-> Dynamics)
#                 name             slow  fast  invert    (Dynamics mode: AX steps per click, v0.9.27 in one burst; 1 step = 5 of 719 units)
KNOB_DYN_RANGE = ("Dynamic Range",   1,    4,  False)    # 1 step = about 0.42 dB of range
KNOB_THRESHOLD = ("Threshold",       1,    4,  False)
KNOB_ATTACK =    ("Attack",          1,    4,  False)
KNOB_RELEASE =   ("Release",         1,    4,  False)
KNOB_SHAPE_INVERT = False       # knob 4 Shape (Standard mode): one shape per click, stops at the first / last shape
AX_WAITING_MAX = 1              # v0.9.5: AX steps waiting per knob, ~50 ms each = how far it runs on after you stop (was 4); v0.9.27: AudioSuite only
KEY_TITLES_DYNAMICS = {1: "Band Picker", 2: "Presets", 4: "Solo Band", 5: "Spectral", 6: "Audition",
                       7: "Byp Dyn", 8: "Back"}
SHOW_MENU_BAR = True            # v0.6: True = the "FabPL" icon by the clock + its small window; False = Terminal only
FREQUENCY_RAMP = 4.0            # knob 2 Frequency between slow and fast: 1 = straight (v0.6.1) ... 4 = gentlest (round 41)
AUDIOSUITE = True               # v0.7: an AudioSuite Pro-Q 4 window in front = AudioSuite mode (AX only); False = ignored
#                    name         slow  fast  invert    (AudioSuite mode: AX steps per click; 1 step = 5 of 719 units)
KNOB_AS_GAIN =      ("Gain",        1,    4,  False)    # 1 step = about 0.42 dB
KNOB_AS_FREQUENCY = ("Frequency",   1,    4,  False)    # 1 step = about 6 % (FREQUENCY_RAMP too); hold Fine = 0.08 %
KNOB_AS_Q =         ("Q",           1,    4,  False)    # 1 step = about x1.05
KNOB_AS_SLOPE =     ("Slope",       1,    4,  False)    # knob 4 while Fine is held
DB_RANGE_INSERT = 30            # guess ONLY if Pro-Q 4's Display Range is unreadable (v0.9.3), insert: 3, 6, 12 or 30
DB_RANGE_AUDIOSUITE = 12        # ... AudioSuite window. A band past it = the next wider range; v0.9 also tries 30 and 12
PORTS = "link"                  # v0.8: "link" = through the FabPL link (start fabpl_link.py first); "own" = v0.7.1
# ---- Measured values (change only when told) --------------------------------------------
LOST_AFTER_MS = 300         # a page message with no new page number this long after it = lost
RUN_MESSAGES = 4            # Pro Tools takes at most 4 page messages per run (2026-11-25)
RUN_PAUSE_MS = 1200         # ... and starts a new run after this long with no page message (1.15 s worked)
BIG_SETTLE_MS = 30          # after a message of 2+ pages: page number unchanged this long = landed
PING_LOST_S = 3.0           # no ping for this long = Pro Tools is not connected
MODE_FIX_WAIT_S = 1.0       # after an INSERT/PARAM press: the light must come on within this long
WAIT_S = 2.0                # waiting for the display / page number longer than this = red
MAX_STEPS_PER_MESSAGE = 20  # knob steps per HUI message (1-20 steps = 1 unit each, measured; above 20 Pro Tools
                            # speeds them up by itself)
REPORT_MS = 50              # the SD+ sends knob reports on a ~50 ms clock (clicks in one slot are summed)
POLL_HZ = 500               # how often the SD+ reader looks for a new report
DRAW_GAP_MS = 25            # each strip field / key is redrawn at most this often
DISPLAY_QUIET_S = 0.08      # the HUI display has been quiet this long = a screen is complete
TICK_S = 0.01               # the worker's clock tick

# ---- Names and limits (do not change) ---------------------------------------------------
VERSION = "v0.9.31"
APP_NAME = "Fabulous Plus Link"
CLIENT_NAME = "Fabulous_Plus_HUI_Link"   # v0.9.9 (was "FabPL"): the MIDI name Pro Tools lists - fabpl_link.py line 37 the same
PORT_TO_PRO_TOOLS = CLIENT_NAME          # Pro Tools: Receive From (a virtual MIDI source)
PORT_FROM_PRO_TOOLS = CLIENT_NAME        # Pro Tools: Send To (a virtual MIDI destination; Pro Tools lists the two apart)
OLD_PORTS = ("SFS HUI Output", "SFS HUI Input")   # v0.5.3 and older (the old app / the read-back probe still running)
LINK_SOCKET = "fabpl_link.sock"          # v0.8: the FabPL link listens here (fabpl_link.py SOCKET_FILE); v0.9.23: in this folder
LINK_PROTOCOL = "fabpl-link-1"           # ... the hello starts with this (fabpl_link.py PROTOCOL)
LINK_RUN_LINE = "%(python)s %(folder)s/fabpl_link.py"   # v0.9.23: this Python + this folder (folder_places)
LINK_WAIT_S = 2.0                        # ... the link must answer the hello within this long; one send may take this long
LINK_RETRY_S = 2.0                       # ... the link gone: the app tries to connect again this often
LINK_MAX_FRAME = 4096                    # ... longest socket frame (both ways: 2 bytes length + kind + payload)
MENU_TITLE = "FabPL"                     # v0.6: the text by the dot in the menu bar
WINDOW_EVENTS = 3                        # v0.6: events shown in the window
EVENT_MERGE_S = 3.0                      # ... the same thing changed again within this long = the same line, updated
GUI_PUBLISH_S = 0.2                      # the worker gives the window a new view at most this often
GUI_TICK_S = 0.25                        # the window looks for a new view this often
WATCH_S = 0.5                            # v0.6.1: Pro-Q 4's values are read this often for the window (mouse changes too)
WATCH_NAMES = ("Enabled", "Solo", "Frequency", "Gain", "Q", "Shape", "Slope", "Dynamic Range", "Threshold", "Attack",
               "Release", "Dynamics Enabled", "Spectral Enabled")     # read for every band in use (+ Used of all 24)
WATCH_SWITCHES = {"Enabled": "On/Off", "Solo": "Solo", "Dynamics Enabled": "Dynamics", "Spectral Enabled": "Spectral"}
LOG_FILE = "fabpl_log.txt"               # v0.9.23: in this folder (the standalone: LOGS_DIR, line 305)
LOG_MAX_BYTES = 2000000                  # a log bigger than this at start is cut ...
LOG_KEEP_BYTES = 1500000                 # ... to its last this many bytes
RUN_LINE = "%(python)s %(folder)s/fabpl.py"   # v0.9.23: the shown run / install lines name the Python that runs
INSTALL_LINE = "%(python)s -m pip install streamdeck hidapi pillow python-rtmidi"
PLUGIN_MATCH = "Pro-Q 4"                 # the HUI header must contain this ("FabFilter Pro-Q 4 (Ins 1)")
MAX_BAND = 24
MAX_PAGE = 2 * MAX_BAND - 1              # band 24's page (47); pages 48-51 are not band pages
HDR = [0xF0, 0x00, 0x00, 0x66, 0x05, 0x00]   # Mackie HUI SysEx header
ZONE_PLUGIN = 0x1C          # plug-in ("parameter edit") section of the console
PORT_INSERT_PARAM = 0       # INSERT/PARAM switch in zone 1c (verified 2026-11-09)
SELECT_PORTS = {"on off": 2, "solo": 4, "next shape": 5}   # SELECT 1 / 3 / 4; SELECT 2 (port 3) = Used: never
ALLOWED_PORTS = (PORT_INSERT_PARAM, 2, 4, 5)
ZONE_KEYS = 0x08            # "keyboard shortcuts" zone: 0 ctrl/clutch, 1 shift/add, 2 edit mode, 3 UNDO, 4 ALT/FINE,
PORT_ALT_FINE = 4           # 5 option/all, 6 edit tool, 7 SAVE (htlab / theageman maps) - the app may send port 4 ONLY
ZONE_FKEYS = 0x1B           # function keys: ports 0-7 = F1-F8/ESC (theageman map) ...
PORT_F5 = 4                 # ... F5 toggles plug-in knobs fixed / velocity (Avid HUI guide) - the app sends F5 ONLY
VPOT_KNOB_1 = 0x08          # plug-in knobs 1-4 = V-pots 08-0b (verified)
VPOT_SCROLL = 0x0C          # SCROLL V-pot: page messages
MAX_DELTA = 63              # largest V-pot step count in one message
PAGES_PER_BIG = 4           # pages one 63 moves
SIZE_FOR_PAGES = {1: 10, 2: 30, 3: 50, 4: 63}   # pages = ceil(size / 20) (measured 2026-11-25)
PING = [0x90, 0x00, 0x00]
PING_REPLY = [0x90, 0x00, 0x7F]
HINT_AFTER_PINGS = 30       # pings but nothing else after this many = Pro Tools cannot hear the app (v0.5.2: was 5;
                            # a starting Pro Tools pings with nothing else for 5-17 s - 14 false hints in the log)
TRAVEL_MISSES = 3           # a band change stops after this many lost page messages in a row
TRAVEL_MAX_MESSAGES = 80    # ... or after this many messages
BLINK_HOLD_S = 0.4          # a zone blank and back with the same text within this long = a blink (Pro Tools
                            # blinks the targeted insert in Insert mode: 0.27 s off, 0.51 s on)
PAGE_PATTERN = r"^Page\s*(\d+)\s*/\s*(\d+)"          # main display row 1 in Parameter mode
VALUE_PATTERN = r"^\s*B?\d*\s*[A-Za-z]+\s*(\S.*?)\s*$"  # "1Gn +9.22" -> "+9.22", "B1 Q 2.80" -> "2.80"
SWITCH_PATTERN = r"^\s*\d+\s*[A-Za-z]+\s+(\S+)\s*$"     # "1Enb Enbl" -> "Enbl" (row 1 ~1.2 s after a page change)
SWITCH_ZONES = {"on off": 0, "solo": 2, "next shape": 3, None: 1}   # row 1 zones: Enabled, Used, Solo, Shape
PRESS_LABELS = {"on off": "On/Off", "solo": "Solo", "next shape": "Shape", None: "Used"}
KNOB_SHORT = {"Gain": "GAIN", "Frequency": "FREQ", "Q": "Q", "Slope": "SLOPE"}
BAND_ACTIONS = ("previous band", "next band", "band 1")
DYN_KEYS = {"spectral": "Spectral Enabled", "audition": "Side Chain Audition", "dynamics bypass": "Dynamics Enabled"}
KEY_ACTION_NAMES = BAND_ACTIONS + ("fab q4", "fine", "bands", "mode", "on off", "solo", "next shape", "range", "presets") + tuple(DYN_KEYS)
DYN_SHORT = {"Dynamic Range": "DYN RANGE", "Threshold": "THRESHOLD", "Attack": "ATTACK", "Release": "RELEASE"}
AX_MAX = 719                               # continuous parameters run 0 ... 719; switches 0 / 1; Shape 0 (Bell) ...
AX_STEP_COST_S = 0.05                      # one AXIncrement in Pro Tools takes ~50 ms (test 1) - the bench's clock
AX_REFRESH_S = 1.0                         # values shown from AX (Shape, Dynamics mode) are read again this often
PICKER_SLOTS = 11                          # the Bands picker: keys 1-8 + strip fields 1-3 (strip field 4 = Back)
FINE_SLOPE_SETTLE_S = 0.15                 # Fine + knob 4 (Slope): no scroll until this long after a Slope message
FINE_SLOPE_GRACE_S = 1.0                   # ... and this band's Slope may change this long after one (D8)
# Pro-Q 4 test (Terminal t / t4, v0.5.1): the app presses its own keys and turns its own knobs - no hands on the SD+
PQ4_TEST_PARTS = ("shape", "switches", "dynamics", "mode key", "fine")
PQ4_TEST_DELAY_S = 5.0                     # after t + Return: time to click on Pro Tools
PQ4_TEST_GAP_S = 0.5                       # between the test's knob clicks / key presses (slow clicks)
PQ4_TEST_SETTLE_S = 0.4                    # after a press: Pro Tools' value is read this long later
PQ4_TEST_WAIT_S = 4.0                      # the console / AX / Fine's aim must be ready within this
PQ4_SHAPE_MAX = 14                         # most Shape clicks up while looking for the last shape
PQ4_AUDITION_S = 1.5                       # Audition held this long
PQ4_TEST_WATCH = ("Enabled", "Solo", "Shape", "Slope", "Frequency", "Gain", "Q", "Dynamic Range", "Threshold", "Attack",
                  "Release", "Spectral Enabled", "Dynamics Enabled", "Side Chain Audition", "Dynamics Auto")
# v0.8.1: the Terminal SD+ (lines k / n / w): the SD+'s own events from Terminal - hands-free runs (sfs_round45_test.py)
TERM_KEY_TAP_S = 0.15                      # k5 = key 5 down, up this long later; k8 1.3 = key 8 held 1.3 s
TERM_KEY_MAX_S = 5.0                       # the longest hold a k line may ask for
TERM_CLICK_GAP_S = 0.5                     # n1 +3 = 3 clicks this far apart (slow clicks: 1 step each)
TERM_CLICKS_MAX = 30                       # the most clicks one n line may ask for (one knob turn)
TERM_SWIPES = {"r": (780, 500), "l": (20, 300)}    # wr / wl = a swipe in from the right / left border: strip x from, to
TERM_FINE_DELAY_S = 5.0                    # v0.9: f2 +3 -3 = after this long (time to click on Pro Tools) the Fine key held,
TERM_FINE_AIM_S = 1.5                      # ... the first knob click this long later, the clicks TERM_CLICK_GAP_S apart,
TERM_FINE_END_S = 4.0                      # ... the key let go this long after the last click
AX_PARAM_NAMES = ("Gain", "Frequency", "Q", "Slope")    # Pro-Q 4's parameter names: "Band 3 Frequency"
AX_GROUP = "FXTDMEditView"                 # the window part that lists every plug-in parameter (rounds 20, test 1)
AX_SEARCH_DEPTH = 4
AX_TIMEOUT_S = 0.5                         # one AX call waits at most this long for Pro Tools
AX_POPUPS = ("Track Selector", "Insert Position selector")
AS_TITLE = "audiosuite"                    # v0.7: an AudioSuite window's title, spaces left out ("Audio Suite: FabFilter ...")
AS_GROUP = "PluginView"                    # ... its parameter list (round 39; insert windows: FXTDMEditView)
AS_WINDOW_SIZE = (1150.0, 825.0)           # ... its size: the same Pro-Q 4 view (x 0 y 103, 1150 x 690) + the Render bar
AS_POLL_S = 0.25                           # which Pro-Q 4 window is in front is read this often
AS_SWITCHES = {"on off": "Enabled", "solo": "Solo"}    # keys On/Off and Solo in AudioSuite mode (AX, not HUI SELECT)
AS_READS = ("Gain", "Frequency", "Q", "Shape", "Slope", "Enabled", "Solo")   # shown on the strip in AudioSuite mode
PRO_TOOLS_NAME = "Pro Tools"
NEW_BAND_CONFIRM_S = 0.5                   # a new band must read Used 1 within this long
TWIST_END_S = 1.0                          # a knob quiet this long = the twist ended (AX value logged then)
# Fine test (Terminal key f, v0.3): the app turns knob 2 (Frequency) itself - no hands on the SD+
FINE_TEST_DELAY_S = 5.0          # after f + Return: time to click on Pro Tools
FINE_TEST_FRONT_WAIT_S = 20.0    # ... then Pro Tools must be the front app within this long
FINE_TEST_READY_WAIT_S = 5.0     # ... and the console ready on a Pro-Q 4 band page within this long
FINE_TEST_CLICKS = 10            # slow clicks right per part (then the same number back)
FINE_TEST_GAP_S = 0.6            # between slow clicks (more than SLOW_CLICK_MS: 1 unit each without Fine)
FINE_TEST_MAX_MOVE = 30          # a part that moved more AX units than this stops early and goes back
FINE_TEST_FAST = (3, 2, 0.05)    # part E (a quick twist): reports, clicks per report, seconds apart
FINE_TEST_ROOM = 80              # the frequency needs this many AX units of room above it (15 below) to start
FINE_TEST_PUT_BACK_MAX = 40      # at the end, up to this many single steps put the frequency back
FINE_TEST_KNOB = 1               # knob index: 1 = knob 2 = Frequency
# Fine by scrolls (v0.4): measured in rounds 29-32 with sfs_mouse_probe.py v2.2 (Pro-Q 4 at 100 %, "30 dB" range);
# v0.7.1: the dot height follows the display range (DB_RANGE_* lines 79-80; AudioSuite screenshot 2026-12-11, 12 dB)
FINE_STILL_S = 0.2               # Fine down: the pointer must rest this long before the app moves it
STILL_PT = 2.0                   # "resting" = moved less than this many screen points
MOVED_PT = 3.0                   # the pointer is not where the app put it by more than this = you have the mouse: STOP
POINTER_SETTLE_S = 0.15          # a moved pointer must arrive within this
AIM_PATH_STEPS = 6               # pointer moves on the way to the dot
AIM_STEP_S = 0.015               # between those moves
HOVER_WAIT_S = 0.35              # on the dot, before the jump onto the Hz value (the hover shows the value box)
BOX_WAIT_S = 0.15                # on the Hz value, before the first scroll
FINE_CHECK_S = 0.1               # after a scroll Pro-Q 4 is read this long later (round 29 part H: 0.1 s worked)
FINE_MAX_PX_PER_SCROLL = 8       # most pixels in one scroll event
FINE_PENDING_MAX_PX = 40         # most pixels waiting (clicks faster than the checks); more are dropped
FINE_PCT_PER_PX = 0.078          # measured: 1 pixel + Command on the Hz value = ~0.078 % (round 29)
FINE_MAX_PCT_PER_PX = 0.3        # a scroll that moved more than this per pixel = STOP + ONE undo scroll
FINE_NO_MOVE_STOP = 4            # this many scrolls in a row that moved nothing = STOP
FINE_WAIT_READY_S = 2.0          # Fine down: the console must be ready within this, else v0.3's Fine
HZ_SPOT = (-6.0, -62.0)          # the Hz value in the box ABOVE the dot (gain > 0 dB), from the dot
HZ_SPOT_BELOW = (-10.0, 32.0)    # the Hz value in the box BELOW the dot (gain < 0 dB; round 31)
BOX_FLIP_PT = (156.6, 158.1)     # v0.9.1: the dot this far above / below the 0 dB line (pt) = box on its other side
FINE_SPOT_TESTS = 4              # v0.9: most spots (display range + box side) tested per Fine hold
FINE_SPOT_PX = 1                 # ... a spot's test = its first scroll: this many pixels the click's way
FINE_SPOT_WAIT_S = 0.25          # ... read this long after the test scroll (> FINE_CHECK_S: late changes count)
FINE_SPOT_RANGES = (30, 12)      # ... ranges tried last (after the read range or guess, the window's last hit, line 79/80)
WINDOW_SIZE = (1150.0, 793.0)    # the Pro-Q 4 window must be this size (within SIZE_TOL) or nothing is aimed
SIZE_TOL = 2.0
DOT_X_1K = 648.7                 # dot x at 1 kHz (window points)
DOT_X_PER_DECADE = 316.8         # dot x per factor 10 in frequency
DOT_Y_0DB = 371.5                # dot y at 0 dB (a Bell's dot sits at its gain)
DOT_Y_RANGE_PT = 213.0           # dot y from 0 dB to the top of the display range (30 dB: 7.10 pt per dB; 12 dB: 17.72)
DB_RANGES = (3, 6, 12, 30)       # Pro-Q 4's display ranges (FabFilter help); it widens by itself when a curve goes past
GAIN_SHAPES = (0, 1, 3, 7, 8)    # shapes whose Gain draws the curve: Bell, Low Shelf, High Shelf, Tilt Shelf, Flat Tilt
AS_DOT_SHIFT = (0.0, -1.5)       # AudioSuite window: measured 0 dB line y 370.0 (the insert fit says 371.5), x within 0.5
GRAPH_X = (112.0, 1060.0)        # dot x must lie in here (20 Hz ... 20 kHz)
DOT_Y = (150.0, 770.0)           # dot y must lie in here (v0.9.6: 600 -> 770 = just above Pro-Q 4's bottom bar)
SPOT_MIN_Y = 150.0               # the Hz value must lie below this (Pro Tools' header + Pro-Q 4's top bar above it)
DOT_CLEAR_PT = 16.0              # no other band's dot this close to the dot or the Hz value
BELL = 0                         # "Band n Shape" value of a Bell (round 20)
WATCH = ("Enabled", "Frequency", "Gain", "Q", "Shape", "Slope", "Solo", "Dynamic Range", "Stereo Placement",
         "Dynamics Enabled", "Threshold")      # per band in use: only the aimed band's Frequency may change
GLOBAL_WATCH = ("Master Bypass", "Gain Scale", "Output Level", "Output Pan", "Output Pan Mode", "Bypass", "Auto Gain")
FINE_WAKE_PX = 20                # v0.9.2: a spot's 1 px test moved nothing = ONE wake scroll there, this many px (0 = none)
FINE_WAKE_BACK_PCT = 0.05        # ... it moved this band's Frequency = asleep + the right spot: the same back, then within
#                                  this % of before or STOP (after a pick in its range menu Pro-Q 4 drops scrolls < ~13 px)
RANGE_PARAM = "Display Range"    # v0.9.3: Pro-Q 4's view range as AX shows it ('30 dB'); Fine aims with it (no guess)
RANGE_KEY_CYCLE = (12, 30, 3)    # v0.9.4: the Range key (key 6): each press = the next range here, by AX (user 2026-12-14)
RANGE_STEPS_MAX = 6              # ... at most this many AX steps per press (each read back; round 50.2: 12 -> 30 = 1 step)
RANGE_READ_WAIT_S = 0.4          # ... after a step its text is read again until it changes, at most this long (probe: 0.4)
CUT_FLOOR_DB = -22.0             # v0.9.6: Fine works on a cut down to this gain in the 12 dB view = its dot is drawn (user
#                                  2026-12-14); the other views in proportion: 3 dB view -5.5, 6 dB -11, 30 dB every cut
HZ_SPOT_FLOOR_PT = 189.5         # ... a deep cut's value box stops: its Hz value is never lower than this under 0 dB (pt)
PARENT_LEVELS = 15
QUARTZ_LINE = "%(python)s -m pip install pyobjc-framework-Quartz"
RED_TEXTS = (("controller #1", "Restart Pro Tools", "HUI must be MIDI Controller #1 - quit Pro Tools, start it again"),
             ("dialog onscreen", "Pro Tools dialog", ""),            # v0.9.13: no hint line (the user 2026-12-15)
             ("session loading", "Session loading", "Wait for Pro Tools"))
OWNER_APPS = (("soundflow", "SoundFlow"), ("stream deck", "the Elgato Stream Deck app"))
IORETURN_BUSY = "e00002c5"            # kIOReturnExclusiveAccess: another program holds the device
IORETURN_NOT_PERMITTED = "e00002e2"   # kIOReturnNotPermitted: blocked by macOS privacy settings
HIDAPI_NAMES = ("libhidapi", "hidapi", "libhidapi.dylib")
DECK_TYPE = "Stream Deck +"
KNOBS = 4
KEYS = 8
STRIP_W = 800
STRIP_H = 100
FIELD_W = 200
KEY_PX = 120
JPEG_QUALITY = 90
COLOURS = {"field": (24, 24, 24), "value": (255, 255, 255), "dim": (95, 95, 95), "title": (170, 170, 170),
           "bottom": (235, 205, 120), "red": (150, 20, 20), "bar": (230, 140, 0), "key": (30, 30, 30),
           "down": (150, 80, 0), "ready": (0, 95, 45), "busy": (120, 90, 0), "off": (0, 0, 0), "unused": (0, 0, 0)}
CALM = True                     # v0.9.9: every NOT READY state drawn calm = dark strip, key 8 not red (user 2026-12-15)
#   False = every NOT READY state red, as in v0.9.6 (v0.9.7-v0.9.8 drew only Pro Tools' own states calm: dialog, ...)
BAND_COLOURS = ("#4ce046", "#3c93e0", "#c63be1", "#f72c33", "#602ef1", "#bbff38", "#23b9fd", "#09ffb0",     # 1-8
                "#6cb565", "#618fb5", "#a861b5", "#c05a5b", "#745abc", "#a5c35b", "#55a2c2", "#52c39b",     # 9-16
                "#7d9f78", "#758e9f", "#99769f", "#a57172", "#7e72a3", "#97a672", "#7096a5", "#6ea793")     # 17-24
#   v0.9.7: Pro-Q 4's band dot colours (the user's screenshot 2026-12-14, measured): the Bands picker's keys and fields
PICK_TEXT = {"used": (150, 150, 150), "unused": (95, 95, 95)}   # v0.9.8: the Bands picker's text on black (in use lighter)
GUIDE_WIDTH = 680               # v0.9.11: the HUI setup guide's text width in points (wider = fewer line breaks)
GUIDE_FONT = 13                 # ... its font size in points (macOS' own alert text is 11)
LINK_START_S = 5.0              # v0.9.12 FabPL.app: the app started the link - its socket must answer within this long
QUIT_BOTH = "Quit FabPL and the HUI MIDI Port"   # v0.9.14 (user): the Quit question's 3rd button (the link + its port)
STRIP_BAND_COLOUR = True        # v0.9.14 (user): the strip = the current band's Pro-Q 4 colour; False = dark (v0.9.13)
MODE_KEY_FONT = 22              # v0.9.14: key 8's text size ("Dynamics" / "Back" since v0.9.21; at 26 "Dynamics" is too wide)
STRIP_DIM_1_8 = 0.25            # v0.9.15 (user): bands 1-8 this much darker on the strip (0 = as Pro-Q 4, 0.5 = half)
AX_RECHECK_S = 3.0              # v0.9.16: no Accessibility at start = ask macOS again this often (s); allowed = AX starts
WINDOW_HIDE_AFTER_S = 30        # v0.9.22 (user): the window hides itself this long after FabPL starts (s); 0 = never
SD_RECHECK_S = 2.0              # v0.9.22 (user): no Stream Deck + = red + a window text; FabPL looks for it this often (s)
NOTCH = 5                       # v0.9.22: "Band n Shape" of a Notch (round 35b) - its dot sits on 0 dB (the user): Fine
LAST_APP = [None]           # the dry-run bench looks at the last run's app here
BUNDLE = [False]            # v0.9.12: True = started as FabPL.app (fabpl_bundle.py) - no Terminal
EVENT_NAMES = {"Spectral Enabled": "Spectral", "Dynamics Enabled": "Dynamics", "Side Chain Audition": "Audition"}
# ---- v0.9.17 (S7): the standalone FabPL.app (py2app without -A, for other Macs) - its places and settings.txt ----------
STANDALONE = [False]        # True = started as the STANDALONE FabPL.app (fabpl.py inside the bundle, not the source's)
SUPPORT_DIR = "~/Library/Application Support/Fabulous Plus Link"   # the standalone's settings.txt + the link's socket
LOGS_DIR = "~/Library/Logs/Fabulous Plus Link"                       # ... its two logs (Console.app shows this folder)
SETTINGS_FILE = "settings.txt"           # the standalone's settings (the user, session 61: all of them; Terminal and the
#                                          alias build keep these lines here); a fresh one = SETTINGS_TEMPLATE
SETTINGS_TEMPLATE = "fabpl_settings.txt"  # ... FabPL.app's Resources: settings.txt with fabpl.py's comments (fabpl_setup.py)
SETTINGS_BACKUP = "settings backup.txt"  # ... v0.9.29: the old settings.txt kept beside it under this name - ONE copy (a
#                                          later backup replaces it); FabPL asks nothing about settings.txt at start
SETTINGS_LEFT_OUT = ("VERSION", "APP_NAME", "CLIENT_NAME", "PORT_TO_PRO_TOOLS", "PORT_FROM_PRO_TOOLS", "LINK_SOCKET",
                     "LINK_PROTOCOL", "LINK_RUN_LINE", "LOG_FILE", "RUN_LINE", "INSTALL_LINE", "QUARTZ_LINE", "LAST_APP",
                     "BUNDLE")           # lines 33-301 NOT in settings.txt: the app's own, the link's names, the paths
WINDOW_TEXT_NAMES = ("GUIDE_TEXT", "GUIDE_TEXT_APP", "GUI_COLOURS", "GUI_KIND_WORDS", "START_NOTE", "START_NOTE_APP",
                     "START_NOTE_NO_AX")  # ... the window texts settings.txt holds too (the *_LINK ones: Terminal only)
FREETYPE_YEAR = "2026"                   # the About text's FreeType credit (Pillow 13.0.0 carries FreeType 2.14.3, 2026-03)
# ---- v0.9.22 (session 66) -----------------------------------------------------------------------------------------
HIDE_COUNT = "%d s"                      # the Hide button during the start's hide timer (line 296): the seconds left
NOTCH_GAIN = "Notch (0 dB)"              # a Notch's Fine spot memory: kept whatever its Gain says (its dot sits on 0 dB)
# v0.9.29 (session 72, the user: "Do a backup, and leave it at that"): v0.9.22's update of settings.txt is gone - its
#   hidden copy ".settings shipped.txt" (SETTINGS_SHIPPED) and what v0.9.17 - v0.9.21 shipped (SETTINGS_SHIPPED_BEFORE).
#   At start the standalone asks nothing about settings.txt:
#   - missing = written with the shipped values; the tested-with note (line 371) is shown
#   - written by another FabPL version = kept as SETTINGS_BACKUP (line 309), a fresh one written; the note is shown
#   - a line FabPL cannot use (or it cannot be read) = kept as SETTINGS_BACKUP, a fresh one written; no note
#   The shipped values are then used and the log says what was done. Changes in an older version's file are NOT carried
#   over (the user: "backwards compability to the settings file is also not important"): copy them from SETTINGS_BACKUP.
#   Older versions' "settings old <date time>.txt" files and ".settings shipped.txt" stay where they are (FabPL never
#   deletes a file there).
HIDE_TAKES_TURNS = True                  # v0.9.24 (user): the Hide button shows the count and "Hide" in turn, a second
#                                          each, starting with the count; False = the count only (v0.9.22 - v0.9.23)
# ---- v0.9.25 (session 69): EQ PRESETS on key 2 (the user, session 68) - not in settings.txt (lines 33-301 only) ---------
PRESETS = (("Low Cut 80", "Low Cut", 80, "18 dB/oct", "1.000", 1),        # key title, Pro-Q 4's Shape, Hz (TYPED),
           ("High Cut 20k", "High Cut", 20000, "18 dB/oct", "1.000", 11))   # Slope, Q, the band it wants (in use = the
#                                          lowest unused band; all 24 in use = nothing added); at most 8 (keys 1-8) + 3
PRESET_SHAPES = {"Bell": 0, "Low Shelf": 1, "Low Cut": 2, "High Shelf": 3, "High Cut": 4, "Notch": 5, "Band Pass": 6,
                 "Tilt Shelf": 7, "Flat Tilt": 8, "All Pass": 9}       # "Band n Shape" AX value of each text (round 35b)
PRESET_SLOPES = {"12 dB/oct": 144, "18 dB/oct": 216}   # "Band n Slope" AX value of each text (test 77; 12 units per dB/oct)
PRESET_QS = {"1.000": 360}                             # "Band n Q" AX value of each text (test 77)
PRESET_HZ_TOL_PCT = 0.5          # the typed Frequency must read back this close to the preset's Hz (%; the probe's 0.5 %)
PRESET_STILL_S = 0.2             # the pointer must rest this long before the app moves it onto the dot (watched from the start)
PRESET_HOVER_S = 0.15            # ... on the dot this long before the double-click (test 83 passed, 6 of 6; was 0.35)
PRESET_CLICK_GAP_S = 0.05        # ... between the double-click's 4 events: down, up, down, up (sfs_type_probe.py, tests 77-78)
PRESET_FIELD_WAIT_S = 0.2        # after the double-click (test 83 passed; was 0.4): Pro-Q 4 read again (nothing changed?), then a key
PRESET_KEY_GAP_S = 0.05          # after each digit key
PRESET_READ_WAIT_S = 1.0         # after Return: read back once the Hz changed (polled), at the latest this long later
PRESET_UNITS_MAX = 120           # Slope / Q go by HUI units (knob 4 / 3; 1 unit = 1 AX unit): at most this many a round ...
PRESET_HUI_WAIT_S = 1.0          # ... Slope + Q in ONE round, polled: moved + standing still = read; at the latest after this
PRESET_HUI_ROUNDS = 10           # ... at most this many rounds per parameter (a round that moved nothing = stop)
PRESET_STEPS_MAX = 12            # most AX steps on Shape (one shape per step)
PRESET_NUDGES_MAX = 10           # the dot off the graph or too close to another dot (DOT_CLEAR_PT): at most this many AX steps
#                                  of the band's Frequency toward the preset's Hz (~6 % each); still not clear = Hz not typed
PRESET_TRAVEL_S = 15.0           # the console must be on the new band within this long
PRESET_NOTE_S = 6.0              # a refused / stopped preset: the strip says why this long (or until the SD+ is used)
PRESET_KEYCODES = {"0": 0x52, "1": 0x53, "2": 0x54, "3": 0x55, "4": 0x56, "5": 0x57, "6": 0x58, "7": 0x59, "8": 0x5B,
                   "9": 0x5C}    # macOS' key numbers of the NUMPAD digits (v0.9.31, the user: SoundFlow triggers on the top row)
PRESET_RETURN_KEY = 0x24         # Return (ends Pro-Q 4's field)
TERM_PRESET_GAP_S = 0.5          # Terminal p1: key 2 (the Presets picker), this long later the preset's key
PRESET_NEAR_PCT = 0.6            # Slope / Q on their AX value: Pro-Q 4's number this close to the preset's counts (%). Test 79:
#                                  Q 1.000 sits HALFWAY between two AX units - a leftover Q reaches 0.995-1.005 at best
PRESET_POLL_S = 0.05             # Slope / Q after a HUI round and the Hz after Return: read this often (session 69: faster)
SD_WRITE_FAILED = "failed to write"   # v0.9.26: the SD+ opened, then its first write failed (session 70: macOS' fallback driver)
# ---- v0.9.27 (session 71, the user after test 84): SOLO BAND + the Dynamics knobs' BURST - not in settings.txt --------------
KEY_NO_STATUS = ("on off", "solo")   # these keys show nothing under their title (no Enbl / Dsbl, no AudioSuite on / off)
DYN_BURST_MAX = 8                # Dynamics knobs: most AX steps one knob job holds (clicks x lines 63-66; the clicks that
#                                  come while a burst runs wait as ONE job) - done back to back, ONE read back at the end
DYN_RUN_ON_S = 0.1               # ... a burst's next step goes only this soon after the knob report that asked for it; later
#                                  ones are dropped (the first always goes) = how far a Dynamics knob runs on after you stop
# ---- v0.9.28 (session 72, the user): the TESTED-WITH note - not in settings.txt ----------------------------------------------
TESTED_WITH_TITLE = "tested with Elgato Stream Deck 7.6.1"   # the note's heading, after "Fabulous Plus Link: "
TESTED_WITH = ("FabPL has only been tested with a Stream Deck + updated by the Elgato Stream Deck app 7.6.1 or older. A "
               "newer Elgato app may update the Stream Deck +'s firmware, and FabPL may then not work as tested.")
#                                  shown at the standalone's first start (v0.9.29: also a new version's) + About + README

import ast
import collections
import ctypes
import ctypes.util
import io
import math
import os
import platform
import queue
import re
import select
import shlex
import signal
import socket
import subprocess
import sys
import threading
import time
import traceback

try:
    import rtmidi
except ImportError:
    rtmidi = None

now = time.perf_counter


# ---- v0.9.23 (S8 prep): the paths follow this file's own folder ---------------------------------------------------
FOLDER = os.path.dirname(os.path.realpath(__file__))   # the folder fabpl.py is in (the dev build: the source folder)
PLACE_NAMES = ("LINK_SOCKET", "LOG_FILE", "LINK_RUN_LINE", "RUN_LINE", "INSTALL_LINE", "QUARTZ_LINE")   # lines 105-262
PLACE_TEMPLATES = dict((n, globals()[n]) for n in PLACE_NAMES)   # as written on those lines (folder_places fills them)


def shown_path(path):
    """v0.9.23: a path as the texts and the log show it - the home folder as "~" (a log shared in an Issue then names no
    Mac user), nothing else changed. os.path.expanduser undoes the "~" where the file is opened."""
    home = os.path.expanduser("~").rstrip("/")
    if home and home != "~" and (path == home or path.startswith(home + "/")):
        return "~" + path[len(home):]
    return path


def command_path(path):
    """v0.9.23: a path for a Terminal command line - shown_path, then quoted for the shell where needed; a leading "~/"
    stays outside the quotes, so the shell still expands it."""
    p = shown_path(path)
    if p == "~" or p == "~/":
        return p
    if p.startswith("~/"):
        return "~/" + shlex.quote(p[2:])
    return shlex.quote(p)


def folder_places(folder=None, python=None):
    """v0.9.23 (S8 prep, the user: "Let Paths follow the files' own folder"): the link's socket (line 105) and the log
    (120) in FOLDER, and the run / install lines the texts show (107 / 123 / 124 / 262) with the Python that runs this
    file and FOLDER - so FabPL runs from any folder, and the public code names no folder of this Mac. A line that holds
    a full path ("/..." or "~/...") keeps it. Runs once at import; the standalone then moves the socket and the log to
    ~/Library (use_places)."""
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


class Refused(Exception):
    """A message the app must never send."""


# ---- Small helpers ----------------------------------------------------------------------
def hexstr(msg):
    return " ".join("%02x" % b for b in msg)


def ms(seconds):
    return int(round(seconds * 1000))


def data_len(status):
    """Data bytes after a status byte (channel and common messages)."""
    high = status & 0xF0
    if high in (0xC0, 0xD0):
        return 1
    if high < 0xF0:
        return 2
    return {0xF1: 1, 0xF2: 2, 0xF3: 1}.get(status, 0)


def split_messages(data, running):
    """Split bytes into MIDI messages (several in one list, running status). Returns (messages, running)."""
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


def big_char(b):
    """HUI main display character set: ASCII except 5c, 7e, 7f and the codes below 20."""
    if b == 0x5C:
        return "¥"
    if b == 0x7E:
        return "→"
    if b == 0x7F:
        return "←"
    if 0x20 <= b <= 0x7D:
        return chr(b)
    return "·"


def clock_text():
    """v0.6: the wall-clock time shown with each event in the window."""
    return time.strftime("%H:%M:%S")


def band_of(page):
    return (page + 1) // 2


def knob_table():
    return [KNOB_GAIN, KNOB_FREQUENCY, KNOB_Q, KNOB_SLOPE]


def settings_problems():
    problems = []
    for name, value in (("SWIPE_IN_FROM_RIGHT", SWIPE_IN_FROM_RIGHT), ("SWIPE_IN_FROM_LEFT", SWIPE_IN_FROM_LEFT)):
        if value not in BAND_ACTIONS + (None,):
            problems.append('%s must be "next band", "previous band", "band 1" or None' % name)
    if not (isinstance(SWIPE_BORDER_PX, int) and 5 <= SWIPE_BORDER_PX <= 200):
        problems.append("SWIPE_BORDER_PX must be a whole number from 5 to 200")
    for table, keys in (("KEY_ACTIONS", KEY_ACTIONS), ("KEY_ACTIONS_DYNAMICS", KEY_ACTIONS_DYNAMICS)):
        for k, action in keys.items():
            if k not in range(1, KEYS + 1) or action not in KEY_ACTION_NAMES:
                problems.append("%s: key %r / %r (keys 1-8; actions %s)" % (table, k, action, ", ".join(KEY_ACTION_NAMES)))
        if list(keys.values()).count("mode") > 1:
            problems.append("%s: only one key can be \"mode\"" % table)
    if ("mode" in KEY_ACTIONS.values()) != ("mode" in KEY_ACTIONS_DYNAMICS.values()):
        problems.append("KEY_ACTIONS and KEY_ACTIONS_DYNAMICS: both need a \"mode\" key, or neither")
    if "fine" in KEY_ACTIONS_DYNAMICS.values():
        problems.append("KEY_ACTIONS_DYNAMICS: no \"fine\" key in Dynamics mode")
    if KNOB_4 not in ("shape", "slope"):
        problems.append("KNOB_4 must be \"shape\" or \"slope\"")
    if not (0.3 <= FAB_Q4_HOLD_S <= 5):
        problems.append("FAB_Q4_HOLD_S must be 0.3-5")
    if isinstance(LINK_START_S, bool) or not (isinstance(LINK_START_S, (int, float)) and 1 <= LINK_START_S <= 30):
        problems.append("LINK_START_S (line 290) must be 1-30 seconds")
    if not (isinstance(QUIT_BOTH, str) and 0 < len(QUIT_BOTH.strip()) <= 60):     # v0.9.14
        problems.append("QUIT_BOTH (line 291) must be a button text of 1-60 characters")
    if not isinstance(STRIP_BAND_COLOUR, bool):
        problems.append("STRIP_BAND_COLOUR (line 292) must be True or False")
    if isinstance(MODE_KEY_FONT, bool) or not (isinstance(MODE_KEY_FONT, int) and 12 <= MODE_KEY_FONT <= 26):
        problems.append("MODE_KEY_FONT (line 293) must be a whole number from 12 to 26")
    if isinstance(STRIP_DIM_1_8, bool) or not (isinstance(STRIP_DIM_1_8, (int, float)) and 0 <= STRIP_DIM_1_8 <= 0.9):
        problems.append("STRIP_DIM_1_8 (line 294) must be a number from 0 to 0.9")      # v0.9.15
    if isinstance(AX_RECHECK_S, bool) or not (isinstance(AX_RECHECK_S, (int, float)) and (
            AX_RECHECK_S == 0 or 0.5 <= AX_RECHECK_S <= 60)):
        problems.append("AX_RECHECK_S (line 295) must be 0 (never) or a number of seconds from 0.5 to 60")  # v0.9.16
    if isinstance(WINDOW_HIDE_AFTER_S, bool) or not (isinstance(WINDOW_HIDE_AFTER_S, (int, float)) and (
            WINDOW_HIDE_AFTER_S == 0 or 1 <= WINDOW_HIDE_AFTER_S <= 600)):                              # v0.9.22
        problems.append("WINDOW_HIDE_AFTER_S (line 296) must be 0 (never) or a number of seconds from 1 to 600")
    if isinstance(SD_RECHECK_S, bool) or not (isinstance(SD_RECHECK_S, (int, float)) and 0.5 <= SD_RECHECK_S <= 60):
        problems.append("SD_RECHECK_S (line 297) must be a number of seconds from 0.5 to 60")
    if isinstance(NOTCH, bool) or NOTCH not in range(10) or NOTCH == BELL:
        problems.append("NOTCH (line 298) must be a whole number from 0 to 9 (Pro-Q 4's Shape list), not BELL's")
    if not (isinstance(AX_WAITING_MAX, int) and 1 <= AX_WAITING_MAX <= 20):
        problems.append("AX_WAITING_MAX must be a whole number from 1 to 20")
    if isinstance(DYN_BURST_MAX, bool) or not (isinstance(DYN_BURST_MAX, int) and 1 <= DYN_BURST_MAX <= 40):   # v0.9.27
        problems.append("DYN_BURST_MAX (line 365) must be a whole number from 1 to 40")
    if isinstance(DYN_RUN_ON_S, bool) or not (isinstance(DYN_RUN_ON_S, (int, float)) and 0 <= DYN_RUN_ON_S <= 1):
        problems.append("DYN_RUN_ON_S (line 367) must be a number of seconds from 0 to 1")
    if not (isinstance(KEY_NO_STATUS, tuple) and all(a in KEY_ACTION_NAMES for a in KEY_NO_STATUS)):
        problems.append("KEY_NO_STATUS (line 364) must be a ( ) of key actions (%s)" % ", ".join(KEY_ACTION_NAMES))
    for name, slow, fast, invert in (KNOB_DYN_RANGE, KNOB_THRESHOLD, KNOB_ATTACK, KNOB_RELEASE, KNOB_AS_GAIN,
                                     KNOB_AS_FREQUENCY, KNOB_AS_Q, KNOB_AS_SLOPE):
        if not (isinstance(slow, int) and isinstance(fast, int) and 1 <= slow <= fast <= 20):    # v0.9.5: not line 68
            problems.append("%s: slow and fast must be whole numbers, 1 <= slow <= fast <= 20" % name)
        if invert not in (True, False):
            problems.append("%s: invert must be True or False" % name)
    if KNOB_SHAPE_INVERT not in (True, False):
        problems.append("KNOB_SHAPE_INVERT must be True or False")
    for k, action in KNOB_PRESSES.items():
        if k not in range(1, KNOBS + 1) or (action is not None and action not in SELECT_PORTS):
            problems.append("KNOB_PRESSES: knob %r / %r (knobs 1-4; on off, solo, next shape or None)" % (k, action))
    for row in knob_table():
        name, slow, fast, invert = row
        if not (isinstance(slow, int) and isinstance(fast, int) and 1 <= slow <= fast <= MAX_UNITS_PER_REPORT):
            problems.append("%s: slow and fast must be whole numbers, 1 <= slow <= fast <= %d" % (name, MAX_UNITS_PER_REPORT))
        if invert not in (True, False):
            problems.append("%s: invert must be True or False" % name)
    if not (isinstance(MAX_UNITS_PER_REPORT, int) and 1 <= MAX_UNITS_PER_REPORT <= 300):
        problems.append("MAX_UNITS_PER_REPORT must be a whole number from 1 to 300")
    if not (isinstance(SLOW_CLICK_MS, int) and isinstance(FAST_CLICK_MS, int) and 0 < FAST_CLICK_MS < SLOW_CLICK_MS):
        problems.append("SLOW_CLICK_MS must be above FAST_CLICK_MS, both whole numbers above 0")
    for name, value in (("REQUIRE_PRO_TOOLS_FRONT", REQUIRE_PRO_TOOLS_FRONT), ("FINE_SENDS_ALT_FINE", FINE_SENDS_ALT_FINE),
                        ("FINE_PRESSES_F5", FINE_PRESSES_F5), ("USE_AX", USE_AX), ("NEW_BAND_PAST_LAST", NEW_BAND_PAST_LAST),
                        ("FINE_BY_SCROLL", FINE_BY_SCROLL)):
        if value not in (True, False):
            problems.append("%s must be True or False" % name)
    if not (isinstance(FREQUENCY_RAMP, (int, float)) and not isinstance(FREQUENCY_RAMP, bool) and
            1 <= FREQUENCY_RAMP <= 4):
        problems.append("FREQUENCY_RAMP must be a number from 1 (straight) to 4 (gentlest)")
    if AUDIOSUITE not in (True, False):
        problems.append("AUDIOSUITE must be True or False")
    for name, value in (("DB_RANGE_INSERT", DB_RANGE_INSERT), ("DB_RANGE_AUDIOSUITE", DB_RANGE_AUDIOSUITE)):
        if isinstance(value, bool) or value not in DB_RANGES:
            problems.append("%s must be 3, 6, 12 or 30 (Pro-Q 4's dB chip, top right of the graph)" % name)
    if not (isinstance(FINE_PX_SLOW, int) and isinstance(FINE_PX_FAST, int) and
            1 <= FINE_PX_SLOW <= FINE_PX_FAST <= FINE_MAX_PX_PER_SCROLL):
        problems.append("FINE_PX_SLOW / FINE_PX_FAST must be whole numbers, 1 <= slow <= fast <= %d" %
                        FINE_MAX_PX_PER_SCROLL)
    if list(KEY_ACTIONS.values()).count("fine") > 1:
        problems.append("KEY_ACTIONS: only one key can be \"fine\"")
    for table, keys in (("KEY_ACTIONS", KEY_ACTIONS), ("KEY_ACTIONS_DYNAMICS", KEY_ACTIONS_DYNAMICS)):    # v0.9.4
        if list(keys.values()).count("range") > 1:
            problems.append("%s: only one key can be \"range\"" % table)
    if not (isinstance(RANGE_KEY_CYCLE, tuple) and RANGE_KEY_CYCLE and len(set(RANGE_KEY_CYCLE)) == len(RANGE_KEY_CYCLE)
            and all(not isinstance(r, bool) and r in DB_RANGES for r in RANGE_KEY_CYCLE)):
        problems.append("RANGE_KEY_CYCLE (line 255) must list Pro-Q 4 ranges (3, 6, 12, 30), each once - e.g. (12, 30, 3)")
    if not (isinstance(RANGE_STEPS_MAX, int) and not isinstance(RANGE_STEPS_MAX, bool) and 1 <= RANGE_STEPS_MAX <= 10):
        problems.append("RANGE_STEPS_MAX must be a whole number from 1 to 10")
    if not (0.05 <= RANGE_READ_WAIT_S <= 2.0):
        problems.append("RANGE_READ_WAIT_S must be 0.05-2 (seconds)")
    bottom = -(DOT_Y[1] - DOT_Y_0DB) * 12.0 / DOT_Y_RANGE_PT       # v0.9.6: the graph's bottom in the 12 dB view (-22.45)
    if not (isinstance(CUT_FLOOR_DB, (int, float)) and not isinstance(CUT_FLOOR_DB, bool) and
            bottom <= CUT_FLOOR_DB <= -12.0):
        problems.append("CUT_FLOOR_DB (line 258) must be a number from -12 down to %.1f (dB in the 12 dB view; below that "
                        "Pro-Q 4 draws no dot)" % bottom)
    if not (isinstance(HZ_SPOT_FLOOR_PT, (int, float)) and not isinstance(HZ_SPOT_FLOOR_PT, bool) and
            100.0 <= HZ_SPOT_FLOOR_PT <= 300.0):
        problems.append("HZ_SPOT_FLOOR_PT (line 260) must be 100-300 (points under the 0 dB line)")
    if PORTS not in ("link", "own"):
        problems.append("PORTS (line 81) must be \"link\" (through the FabPL link) or \"own\" (the app's own ports)")
    if not (0.5 <= PROGRESS_AFTER_S <= 30):
        problems.append("PROGRESS_AFTER_S must be 0.5-30")
    if not (isinstance(BRIGHTNESS, int) and 5 <= BRIGHTNESS <= 100):
        problems.append("BRIGHTNESS must be a whole number from 5 to 100")
    if not (isinstance(MAX_STEPS_PER_MESSAGE, int) and 1 <= MAX_STEPS_PER_MESSAGE <= MAX_DELTA):
        problems.append("MAX_STEPS_PER_MESSAGE must be a whole number from 1 to %d" % MAX_DELTA)
    if not (isinstance(PICK_TEXT, dict) and sorted(PICK_TEXT) == ["unused", "used"] and all(
            isinstance(c, tuple) and len(c) == 3 and all(isinstance(x, int) and 0 <= x <= 255 for x in c)
            for c in PICK_TEXT.values())):
        problems.append('PICK_TEXT (line 287) must be {"used": (r, g, b), "unused": (r, g, b)}, whole numbers 0-255')
    if not isinstance(CALM, bool):          # v0.9.9
        problems.append("CALM (line 281) must be True (every NOT READY state calm) or False (red)")
    if not (isinstance(GUIDE_WIDTH, int) and not isinstance(GUIDE_WIDTH, bool) and 400 <= GUIDE_WIDTH <= 1400):
        problems.append("GUIDE_WIDTH (line 288) must be a whole number from 400 to 1400 (points)")      # v0.9.11
    if not (isinstance(GUIDE_FONT, (int, float)) and not isinstance(GUIDE_FONT, bool) and 10 <= GUIDE_FONT <= 20):
        problems.append("GUIDE_FONT (line 289) must be a number from 10 to 20 (points)")
    return problems + preset_problems()


def preset_problems():
    """v0.9.25: the PRESETS block (after line 331) - each preset in Pro-Q 4's words that the AX tables know."""
    problems = []
    tables = (("PRESET_SHAPES", PRESET_SHAPES, 0, 9), ("PRESET_SLOPES", PRESET_SLOPES, 0, AX_MAX),
              ("PRESET_QS", PRESET_QS, 0, AX_MAX))
    for name, table, lo, hi in tables:
        if not (isinstance(table, dict) and table and all(isinstance(k, str) and isinstance(v, int) and
                                                          not isinstance(v, bool) and lo <= v <= hi
                                                          for k, v in table.items())):
            problems.append("%s must be {Pro-Q 4's text: its AX value %d-%d, ...}" % (name, lo, hi))
        elif name != "PRESET_SHAPES" and not all((number_of(k)[0] or 0) > 0 for k in table):
            problems.append("%s: each text must start with its number above 0 ('18 dB/oct', '1.000')" % name)
    if not (isinstance(PRESETS, tuple) and 1 <= len(PRESETS) <= PICKER_SLOTS):
        return problems + ["PRESETS must be ( ... ) of 1 to %d presets" % PICKER_SLOTS]
    for n, p in enumerate(PRESETS, 1):
        ok = isinstance(p, tuple) and len(p) == 6
        title, shape, hz, slope, q, band = p if ok else (None,) * 6
        ok = ok and isinstance(title, str) and 0 < len(title.strip()) <= 20 and isinstance(hz, int) and \
            not isinstance(hz, bool) and 10 <= hz <= 30000 and isinstance(band, int) and not isinstance(band, bool) and \
            1 <= band <= MAX_BAND
        ok = ok and all(isinstance(table, dict) and text in table for text, (_, table, _, _) in zip((shape, slope, q), tables))
        if not ok:
            problems.append("PRESETS preset %d must be (\"key title\", Shape, Hz 10-30000, Slope, Q, band 1-%d) with Shape / "
                            "Slope / Q as PRESET_SHAPES / _SLOPES / _QS name them" % (n, MAX_BAND))
    for name, value, lo, hi in (("PRESET_HZ_TOL_PCT", PRESET_HZ_TOL_PCT, 0.01, 5), ("PRESET_STILL_S", PRESET_STILL_S, 0.05, 2),
                                ("PRESET_HOVER_S", PRESET_HOVER_S, 0.05, 2), ("PRESET_CLICK_GAP_S", PRESET_CLICK_GAP_S, 0.01, 0.2),
                                ("PRESET_FIELD_WAIT_S", PRESET_FIELD_WAIT_S, 0.1, 3),
                                ("PRESET_KEY_GAP_S", PRESET_KEY_GAP_S, 0.01, 0.5),
                                ("PRESET_READ_WAIT_S", PRESET_READ_WAIT_S, 0.2, 5), ("PRESET_HUI_WAIT_S", PRESET_HUI_WAIT_S, 0.1, 3),
                                ("PRESET_TRAVEL_S", PRESET_TRAVEL_S, 2, 60), ("PRESET_NOTE_S", PRESET_NOTE_S, 1, 60),
                                ("TERM_PRESET_GAP_S", TERM_PRESET_GAP_S, 0.1, 5),
                                ("PRESET_NEAR_PCT", PRESET_NEAR_PCT, 0.1, 5), ("PRESET_POLL_S", PRESET_POLL_S, 0.01, 0.3)):
        if isinstance(value, bool) or not (isinstance(value, (int, float)) and lo <= value <= hi):
            problems.append("%s must be a number from %g to %g" % (name, lo, hi))
    for name, value, lo, hi in (("PRESET_UNITS_MAX", PRESET_UNITS_MAX, 1, MAX_UNITS_PER_REPORT),
                                ("PRESET_HUI_ROUNDS", PRESET_HUI_ROUNDS, 1, 50), ("PRESET_STEPS_MAX", PRESET_STEPS_MAX, 1, 20),
                                ("PRESET_NUDGES_MAX", PRESET_NUDGES_MAX, 0, 40)):
        if isinstance(value, bool) or not (isinstance(value, int) and lo <= value <= hi):
            problems.append("%s must be a whole number from %d to %d" % (name, lo, hi))
    if not (isinstance(PRESET_KEYCODES, dict) and sorted(PRESET_KEYCODES) == list("0123456789") and
            all(isinstance(v, int) and not isinstance(v, bool) and 0 <= v <= 127 for v in PRESET_KEYCODES.values())):
        problems.append("PRESET_KEYCODES must give each digit 0-9 its key number (0-127)")
    if isinstance(PRESET_RETURN_KEY, bool) or not (isinstance(PRESET_RETURN_KEY, int) and 0 <= PRESET_RETURN_KEY <= 127):
        problems.append("PRESET_RETURN_KEY must be a key number (0-127)")
    return problems


# ---- v0.9.17 (S7c): settings.txt - the standalone FabPL.app's settings (Terminal and the alias build: the lines above) -
SETTINGS_HEAD = """# settings.txt - the settings of Fabulous Plus Link (FabPL), written by FabPL %(version)s
# FabPL reads this file each time it opens. To change a setting: change the value after its "=", save, then quit FabPL
# (its window: Quit) and open it again. Only NAME = value lines and # comments belong here: numbers, "texts",
# True / False, None, ( ), [ ], { } - nothing in this file runs as code. A setting missing here = its shipped value.
# A line FabPL cannot use, or a file another FabPL version wrote: when it opens, FabPL keeps this file beside it as
# "%(backup)s" (one copy - an older backup is replaced), writes a fresh one and uses the shipped values; it
# asks nothing (the log says it). Most users never change anything here: change the first block only, the other blocks
# only when told. After installing a new version, copy your changes over from "%(backup)s" if you want them.
"""
SETTINGS_BLOCK_HEADS = (("SWIPE_IN_FROM_RIGHT", "Settings (change only these)"),
                        ("LOST_AFTER_MS", "Measured values (change only when told)"),
                        ("VERSION", "Names and limits (do not change)"))     # (no fabpl.py text: the blocks' headers)
SETTINGS_WINDOW_HEAD = "# ---- Window texts (the HUI setup guides, the window's colours, words and notes) ---------"
KIND_WORDS = {"bool": "True or False", "int": "a whole number", "float": "a number", "text": "a text in quotes",
              "tuple": "( ... )", "list": "[ ... ]", "dict": "{ ... }"}


def settings_names():
    """v0.9.17 (S7c): the names settings.txt holds, in fabpl.py's order: lines 33-298 (SWIPE_IN_FROM_RIGHT ...
    EVENT_NAMES) without SETTINGS_LEFT_OUT, then the window texts WINDOW_TEXT_NAMES. (A module keeps its names in the
    order they were made.)"""
    names = list(globals())
    block = names[names.index("SWIPE_IN_FROM_RIGHT"):names.index("EVENT_NAMES") + 1]
    return [n for n in block if n not in SETTINGS_LEFT_OUT] + list(WINDOW_TEXT_NAMES)


def kind_of(v):
    if isinstance(v, bool):
        return "bool"
    if isinstance(v, int):
        return "int"
    if isinstance(v, float):
        return "float"
    if v is None or isinstance(v, str):
        return "text"
    return {tuple: "tuple", list: "list", dict: "dict"}.get(type(v), type(v).__name__)


def kind_problem(value, shipped):
    """v0.9.17: None = value has the shipped value's kind - also the items of a ( ), [ ] or { } (a ( ) whose items
    differ in kind, such as ("Gain", 2, 8, False), keeps its length); else what it must be. A whole number fits where
    the shipped value is a number with a point; None fits a text (SWIPE_IN_FROM_* may be None)."""
    want, got = kind_of(shipped), kind_of(value)
    if got != want and not (want == "float" and got == "int"):
        return KIND_WORDS.get(want, want)
    if want in ("tuple", "list") and shipped:
        same = len(set(kind_of(x) for x in shipped)) == 1
        if not same and len(value) != len(shipped):
            return "%s with %d items" % (KIND_WORDS[want], len(shipped))
        for i, x in enumerate(value):
            why = kind_problem(x, shipped[0] if same else shipped[i])
            if why:
                return "%s whose item %d is %s" % (KIND_WORDS[want], i + 1, why)
    if want == "dict" and shipped:
        for k, x in value.items():
            if all(kind_problem(k, s) for s in shipped):
                return "{ ... } with keys like %r" % (next(iter(shipped)),)
            why = kind_problem(x, shipped[k] if k in shipped else next(iter(shipped.values())))
            if why:
                return "{ ... } whose %r is %s" % (k, why)
    return None


def literal_text(value):
    """v0.9.17: a value as settings.txt writes it - a text of several lines between triple quotes, else repr()."""
    if isinstance(value, str) and "\n" in value and '"""' not in value and "\\" not in value and not value.endswith('"'):
        text = '"""%s"""' % value
        try:
            if ast.literal_eval(text) == value:
                return text
        except (ValueError, SyntaxError):
            pass
    return repr(value)


def line_comment(text):
    """The # comment of a line of Python ("" = none)."""
    import tokenize
    try:
        for tok in tokenize.generate_tokens(io.StringIO(text).readline):
            if tok.type == tokenize.COMMENT:
                return tok.string
    except (tokenize.TokenError, SyntaxError):
        pass
    return ""


def is_literal(node):
    try:
        ast.literal_eval(node)
        return True
    except (ValueError, TypeError, SyntaxError, MemoryError, RecursionError):
        return False


def settings_template(source=None):
    """v0.9.17 (S7c): the text of a fresh settings.txt - SETTINGS_HEAD, fabpl.py's lines 32-298 as they stand (their
    comments and block headers; an expression such as MAX_PAGE written as its value; SETTINGS_LEFT_OUT dropped), then
    the window texts. source = fabpl.py's text (FabPL.app's copy is made from it at the build); None = no comments."""
    g = globals()
    out = [SETTINGS_HEAD % {"version": VERSION, "backup": SETTINGS_BACKUP}]
    if source:
        lines = source.split("\n")
        spans = {}
        for node in ast.parse(source).body:
            if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
                spans[node.targets[0].id] = node
        starts = dict((node.lineno, (name, node)) for name, node in spans.items())
        ln = spans["SWIPE_IN_FROM_RIGHT"].lineno
        if lines[ln - 2].startswith("# ----"):
            ln -= 1                              # the "# ---- Settings (change only these)" header
        end = spans["EVENT_NAMES"].end_lineno
        while ln <= end:
            name, node = starts.get(ln, (None, None))
            if node is not None and name in SETTINGS_LEFT_OUT:
                ln = node.end_lineno + 1
                continue
            if node is not None and not is_literal(node.value):
                comment = line_comment("\n".join(lines[node.lineno - 1:node.end_lineno]))
                out.append("%s = %s%s" % (name, literal_text(g[name]), ("   " + comment) if comment else ""))
                ln = node.end_lineno + 1
                continue
            out.append(lines[ln - 1])
            ln += 1
        out += ["", SETTINGS_WINDOW_HEAD]
        for name in WINDOW_TEXT_NAMES:
            node = spans.get(name)
            if node is not None and is_literal(node.value):
                out += lines[node.lineno - 1:node.end_lineno]
            else:
                out.append("%s = %s" % (name, literal_text(g[name])))
    else:
        heads = dict(SETTINGS_BLOCK_HEADS)
        names = list(g)
        for name in names[names.index("SWIPE_IN_FROM_RIGHT"):names.index("EVENT_NAMES") + 1]:
            if name in heads:
                out.append("# ---- %s ----" % heads[name])
            if name not in SETTINGS_LEFT_OUT:
                out.append("%s = %s" % (name, literal_text(g[name])))
        out += ["", SETTINGS_WINDOW_HEAD] + ["%s = %s" % (n, literal_text(g[n])) for n in WINDOW_TEXT_NAMES]
    return "\n".join(out) + "\n"


def settings_text():
    """v0.9.17: the text of a fresh settings.txt - FabPL.app's copy (Resources/SETTINGS_TEMPLATE, made from fabpl.py at
    the build), else made from fabpl.py beside this file, else made without fabpl.py's comments."""
    res = os.environ.get("RESOURCEPATH")
    if res:
        try:
            with open(os.path.join(res, SETTINGS_TEMPLATE), encoding="utf-8") as f:
                return f.read()
        except OSError:
            pass
    if __file__.endswith(".py"):
        try:
            with open(__file__, encoding="utf-8") as f:
                return settings_template(f.read())
        except (OSError, SyntaxError, KeyError, IndexError, ValueError):
            pass
    return settings_template(None)


def settings_path():
    return os.path.join(os.path.expanduser(SUPPORT_DIR), SETTINGS_FILE)


def parse_settings(text):
    """v0.9.17: settings.txt read with Python's ast - nothing in it runs. -> (found {name: (value, line)}, problems
    [(line, text)]). A line Python cannot read stops the reading: nothing of the file is used then."""
    try:
        tree = ast.parse(text, filename=SETTINGS_FILE)
    except SyntaxError as exc:
        return {}, [(exc.lineno or None, "Python cannot read the file here (%s) - nothing in settings.txt was used" %
                     exc.msg)]
    except ValueError as exc:                    # e.g. a NUL byte
        return {}, [(None, "Python cannot read the file (%s) - nothing in settings.txt was used" % exc)]
    names = settings_names()
    known = set(names)
    g = globals()
    found = {}
    problems = []
    for node in tree.body:
        line = node.lineno
        if not (isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name)):
            problems.append((line, "only NAME = value lines (and # comments) belong in settings.txt"))
            continue
        name = node.targets[0].id
        if name not in known:
            problems.append((line, "%s is not a FabPL setting%s" % (name, " - it is fixed in the app" if name in g else
                                                                     " (a typo?)")))
            continue
        if name in found:
            problems.append((line, "%s is here twice (first on line %d)" % (name, found[name][1])))
            continue
        if not is_literal(node.value):
            problems.append((line, "%s = ... is not a plain value (numbers, \"texts\", True / False, None, ( ), [ ], { } "
                                   "only)" % name))
            continue
        value = ast.literal_eval(node.value)
        why = kind_problem(value, g[name])
        if why:
            shown = repr(g[name])
            problems.append((line, "%s must be %s (shipped: %s)" % (name, why, shown if len(shown) <= 60 else
                                                                      shown[:57] + "...")))
            continue
        found[name] = (value, line)
    return found, problems


def settings_check(text):
    """v0.9.17: -> (values {name: value}, problems [(line or None, text)], sorted). The values are put in place and
    settings_problems() checks them as it checks fabpl.py's own lines (its "(line N)" = fabpl.py's: left out); on any
    problem the shipped values are put back."""
    found, problems = parse_settings(text)
    g = globals()
    old = dict((n, g[n]) for n in found)
    g.update((n, v) for n, (v, line) in found.items())
    try:
        found_problems = settings_problems()
    except Exception as exc:                     # a value of the right kind that still breaks a check
        found_problems = ["a value made the settings check fail (%s: %s)" % (type(exc).__name__, exc)]
    for msg in found_problems:
        msg = re.sub(r" \(line \d+\)", "", msg)
        named = [n for n in re.findall(r"\b[A-Z][A-Z0-9_]+\b", msg) if n in found]
        problems.append((found[named[0]][1] if named else None, msg))
    if problems:
        g.update(old)
    values = dict((n, v) for n, (v, line) in found.items())
    return values, sorted(problems, key=lambda p: (p[0] is None, p[0] or 0))


def problem_texts(problems):
    return [("settings.txt line %d: %s" % (line, text)) if line else ("settings.txt: %s" % text) for line, text in problems]


def short_value(value, most=60):
    text = repr(value)
    return text if len(text) <= most else text[:most - 3] + "..."


def write_settings(path):
    """v0.9.17: a fresh settings.txt at path (its folder made) - never over a file that is there. None = written.
    (v0.9.29: no hidden ".settings shipped.txt" beside it any more.)"""
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        text = settings_text()
        with open(path, "x", encoding="utf-8") as f:
            f.write(text)
    except OSError as exc:
        return "%s: %s" % (type(exc).__name__, exc)
    return None


def backup_settings(path):
    """v0.9.29 (session 72, the user: "take a backup of the old settings file without asking ... Only 1 generation of
    backups"): settings.txt renamed to SETTINGS_BACKUP beside it (an older backup replaced), then a fresh one written.
    -> (None, why the fresh one was not written or None) = backed up; (why not, None) = not backed up - settings.txt
    is left as it is (never written over without a backup)."""
    backup = os.path.join(os.path.dirname(path), SETTINGS_BACKUP)
    try:
        os.replace(path, backup)
    except OSError as exc:
        return "%s: %s" % (type(exc).__name__, exc), None
    return None, write_settings(path)


def written_by(text):
    """v0.9.22: the FabPL version a settings text's head names ("written by FabPL v0.9.20"), or None."""
    m = re.search(r"written by FabPL (v\d+(?:\.\d+)*)", "\n".join((text or "").split("\n")[:4]))
    return m.group(1) if m else None


def open_in_textedit(path):
    """v0.9.17: settings.txt in TextEdit (macOS' open -e). None = asked; else why not."""
    try:
        subprocess.Popen(["open", "-e", path], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, close_fds=True)
        return None
    except (OSError, ValueError) as exc:
        return "%s: %s" % (type(exc).__name__, exc)


def open_settings():
    """v0.9.17: the window's Settings button (v0.9.19: "Expert") - settings.txt in TextEdit (written first if missing).
    -> (path, None) or (path, why not)."""
    path = settings_path()
    if not os.path.exists(path):
        why = write_settings(path)
        if why is not None:
            return path, "it could not be written (%s)" % why
    return path, open_in_textedit(path)


def first_start_note(first=None):
    """v0.9.28: the tested-with note - tested_with_dialog() (first = the bench's fake) -> its line for the log."""
    shown = (first or tested_with_dialog)()
    return "First start of %s: %s - %s" % (VERSION, "the tested-with note shown" if shown else
                                           "the tested-with note could not be shown", TESTED_WITH)


def load_settings(first=None):
    """v0.9.17 (S7c, session 61): the standalone reads settings.txt at start. v0.9.29 (session 72, the user: "No
    questions about the settings file for the user during starting the app"): it asks nothing and FabPL always starts.
    Missing = written with the shipped values + the tested-with note (the first start). Written by another FabPL version
    = backup_settings() (kept as SETTINGS_BACKUP, a fresh one written) + the note (this version's first start). A line
    FabPL cannot use, or a file it cannot read = backup_settings(), no note. After a backup the shipped values are used
    (nothing of the old file). -> notes = lines for the log."""
    path = settings_path()
    g = globals()
    shipped = dict((n, g[n]) for n in settings_names())
    notes = []
    new_version = False
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        why = write_settings(path)
        notes.append("Settings: " + ("%s written with the shipped values (the window's Expert button opens it)" % path
                                     if why is None else
                                     "%s could not be written (%s) - the shipped values are used" % (path, why)))
        return notes + [first_start_note(first)]
    except (OSError, ValueError) as exc:         # (UnicodeDecodeError is a ValueError)
        notes.append("Settings: %s cannot be read (%s: %s)" % (path, type(exc).__name__, exc))
    else:
        was = written_by(text)
        if was != VERSION:                       # v0.9.29: another version's file = a backup, not an update
            new_version = True
            notes.append("Settings: %s was written by %s" % (path, "FabPL " + was if was else "an older FabPL"))
        else:
            values, problems = settings_check(text)
            if not problems:
                use_help_texts()                 # the SD+ help follows KEY_ACTIONS / KEY_TITLES / SWIPE_* from the file
                changed = [n for n in values if values[n] != shipped[n]]
                notes.append("Settings: %s read - %s" % (path, ("%d changed from the shipped values: %s" % (
                    len(changed), ", ".join("%s = %s" % (n, short_value(values[n])) for n in changed))) if changed else
                                                            "every value as shipped"))
                missing = [n for n in shipped if n not in values]
                if missing:
                    notes.append("Settings: not in settings.txt - the shipped values are used: %s" % ", ".join(missing))
                return notes
            texts = problem_texts(problems)
            notes.append("Settings: %s has %d problem%s:" % (path, len(texts), "" if len(texts) == 1 else "s"))
            notes += ["  " + x for x in texts]
    failed, why = backup_settings(path)
    if failed:
        notes.append("Settings: it could not be kept as \"%s\" (%s) - left as it is; FabPL starts with the shipped "
                     "values" % (SETTINGS_BACKUP, failed))
    else:
        notes.append("Settings: kept as \"%s\" (the only backup - an older one is replaced); %s; FabPL starts with the "
                     "shipped values" % (SETTINGS_BACKUP, "a fresh settings.txt written" if why is None else
                                         "a fresh one could not be written (%s)" % why))
    if new_version:
        notes.append(first_start_note(first))
    return notes


# ---- Log --------------------------------------------------------------------------------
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
        self.last = ""                    # v0.9.12: the last line (FabPL.app shows a start problem in a dialog)
        self.reason = None                # ... or this, when clean-up lines follow the problem
        full = os.path.expanduser(path)
        try:
            os.makedirs(os.path.dirname(full), exist_ok=True)
            cut = trim_log(full)
            self.file = open(full, "a", encoding="utf-8")
            self.file.write("\n==== SFS %s %s started %s ====\n" % (APP_NAME, VERSION, time.strftime("%Y-%m-%d %H:%M:%S")))
            if cut:
                self.file.write("(the log was %d bytes: cut to its last %d)\n" % (cut, LOG_KEEP_BYTES))
            self.file.flush()
        except OSError as exc:
            print("(log file not written: %s)" % exc)
            self.file = None

    def line(self, text, show=True, t=None):
        stamp = "[%8.3f]" % ((now() if t is None else t) - self.t_start)
        with self.lock:
            self.last = text
            if show:
                print("%s %s" % (stamp, text))
            if self.file:
                self.file.write("%s %s\n" % (stamp, text))
                self.file.flush()

    def close(self):
        with self.lock:
            if self.file:
                self.file.close()
                self.file = None


# ---- To Pro Tools -----------------------------------------------------------------------
class Sender:
    """The only way out to Pro Tools. Every message is checked against a short allow list."""

    def __init__(self, out):
        self.out = out
        self.lock = threading.Lock()
        self.button_zone = None
        self.count = 0

    def check(self, msg):
        if msg == PING_REPLY:
            return
        if len(msg) == 3 and msg[0] == 0xB0 and all(0 <= b <= 0x7F for b in msg[1:]):
            cc, v = msg[1], msg[2]
            if cc == 0x0F and v in (ZONE_PLUGIN, ZONE_KEYS, ZONE_FKEYS):
                return
            if cc == 0x2F and self.button_zone == ZONE_FKEYS and v in (PORT_F5, 0x40 + PORT_F5):
                return
            if cc == 0x2F and self.button_zone == ZONE_KEYS and v in (PORT_ALT_FINE, 0x40 + PORT_ALT_FINE):
                return
            if cc == 0x2F and self.button_zone == ZONE_PLUGIN and (v & 0x0F) in ALLOWED_PORTS and v in (
                    (v & 0x0F), 0x40 + (v & 0x0F)):
                return
            if 0x40 + VPOT_KNOB_1 <= cc <= 0x40 + VPOT_SCROLL and v != 0x40 and 0 < (v & 0x3F) <= MAX_DELTA:
                return
        raise Refused("not on the allow list: " + hexstr(msg))

    def send(self, msg):
        msg = list(msg)
        with self.lock:
            self.check(msg)
            if len(msg) == 3 and msg[0] == 0xB0 and msg[1] == 0x0F:
                self.button_zone = msg[2]
            self.out.send_message(msg)
            self.count += 1


# ---- v0.8: the FabPL link (PORTS "link", line 81) ---------------------------------------
def link_frame(kind, payload=b""):
    """One socket frame for the FabPL link: 2 bytes length (big-endian) + 1 byte kind + payload (fabpl_link.py)."""
    body = kind + bytes(payload)
    if len(body) > LINK_MAX_FRAME:
        raise ValueError("frame too long (%d bytes)" % len(body))
    return bytes((len(body) >> 8, len(body) & 0xFF)) + body


class LinkFrames:
    """Cuts the link's byte stream into (kind, payload) frames; a bad length raises ValueError."""

    def __init__(self):
        self.buf = b""

    def feed(self, data):
        self.buf += data
        out = []
        while len(self.buf) >= 2:
            n = (self.buf[0] << 8) | self.buf[1]
            if n < 1 or n > LINK_MAX_FRAME:
                raise ValueError("bad frame length %d" % n)
            if len(self.buf) < 2 + n:
                break
            body = self.buf[2:2 + n]
            self.buf = self.buf[2 + n:]
            out.append((body[:1], body[1:]))
        return out


def link_can_stop(name):
    """v0.9.12: the link understands the STOP message (QUIT_BOTH, line 291) from v3 on; name = its OK answer,
    e.g. "FabPL link v3"."""
    m = re.search(r"\bv(\d+)\b", name or "")
    return m is not None and int(m.group(1)) >= 3


class LinkConn:
    """The app's side of the FabPL link: one local socket. The link owns Pro Tools' two ports and answers its pings;
    the app gets Pro Tools' messages from it (first a replay of the display and the lights, then live) and sends
    through it. If the link goes away the app says so and connects again by itself every LINK_RETRY_S."""

    def __init__(self, path=None):
        self.path = os.path.expanduser(path or LINK_SOCKET)
        self.lock = threading.Lock()      # one writer at a time; guards sock
        self.sock = None
        self.frames = LinkFrames()
        self.pending = []                 # frames that came with the link's OK
        self.callback = None              # Pro Tools' messages go here as rtmidi gives them: callback((msg, 0.0), None)
        self.notify = None                # notify(what, text): "lost" / "back"
        self.closing = False
        self.wake = threading.Event()
        self.reader = None
        self.link_name = ""
        self.quit_text = None
        self.retry_note = ""
        self.sent = 0
        self.dropped = 0                  # messages the app sent while the link was gone
        self.lost_count = 0
        self.absent = False               # v0.9.12: the last connect found no link at all (FabPL.app then starts it)
        self.stop_sent = False            # v0.9.14: the app told the link to stop (QUIT_BOTH) - its going away is expected

    def connect(self):
        """Connect and say hello. None = accepted; else why not (a text for the user)."""
        s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
        s.settimeout(LINK_WAIT_S)
        self.absent = False
        try:
            s.connect(self.path)
        except OSError as exc:
            s.close()
            self.absent = True
            if "too long" in str(exc):   # v0.9.23: a folder deep down - macOS keeps a socket file's path short
                return ("The socket file's path is too long for macOS (%d bytes; about 104 at most): %s. Move this "
                        "folder to a shorter path (for example ~/FabPL), then start the link and the app again." % (
                            len(self.path.encode("utf-8")), shown_path(self.path)))
            return ("The FabPL link is not running (%s). Start it first in its own Terminal window:\n    %s\nthen start "
                    "this app again. (Line 81 PORTS = \"own\" = the app's own ports, as in v0.7.1.)" % (
                        type(exc).__name__, LINK_RUN_LINE))
        frames = LinkFrames()
        try:
            s.sendall(link_frame(b"H", ("%s %s %s pid %d" % (LINK_PROTOCOL, APP_NAME, VERSION, os.getpid())).encode(
                "utf-8")))
            got = []
            while not got:
                data = s.recv(4096)
                if not data:
                    raise OSError("the link closed the connection")
                got = frames.feed(data)
        except (OSError, ValueError) as exc:          # socket.timeout is an OSError too
            s.close()
            return ("The FabPL link did not answer (%s: %s). Quit it (q + Return in its Terminal window), start it again, "
                    "then this app." % (type(exc).__name__, exc))
        kind, payload = got[0]
        text = payload.decode("utf-8", "replace")
        if kind != b"O":
            s.close()
            if kind == b"X":
                return "The FabPL link refused this app: %s." % text
            return "The FabPL link answered something unknown (%r) - send me this line." % kind
        self.link_name = text
        self.frames = frames
        self.pending = got[1:]
        with self.lock:
            self.sock = s
        return None

    def start(self, callback):
        """The app is ready: the link may send (GO), and the reader thread starts."""
        self.callback = callback
        self.send_raw(link_frame(b"G"))
        self.reader = threading.Thread(target=self.read_loop, daemon=True)
        self.reader.start()

    def read_loop(self):
        while not self.closing:
            for kind, payload in self.pending:
                self.on_frame(kind, payload)
            self.pending = []
            s = self.sock
            if s is None:
                self.wake.wait(LINK_RETRY_S)
                if not self.closing:
                    self.reconnect()
                continue
            try:
                data = s.recv(4096)
            except socket.timeout:
                continue
            except OSError as exc:
                self.lost("%s: %s" % (type(exc).__name__, exc))
                continue
            if not data:
                self.lost("the link closed the connection")
                continue
            try:
                for kind, payload in self.frames.feed(data):
                    self.on_frame(kind, payload)
            except ValueError as exc:
                self.lost("bad data from the link (%s)" % exc)

    def on_frame(self, kind, payload):
        cb = self.callback
        if kind == b"M":
            if cb is not None:
                cb((list(payload), 0.0), None)
        elif kind == b"P":
            if cb is not None:
                cb((list(PING), 0.0), None)
        elif kind == b"Q":
            self.quit_text = payload.decode("utf-8", "replace")

    def lost(self, why):
        with self.lock:
            s, self.sock = self.sock, None
        if s is not None:
            try:
                s.close()
            except OSError:
                pass
        if self.closing or self.stop_sent:   # v0.9.14: quitting, or the link stops because the app asked it to
            return
        self.lost_count += 1
        text, self.quit_text = self.quit_text or why, None
        if self.notify is not None:
            self.notify("lost", text)

    def reconnect(self):
        why = self.connect()
        if why is not None:
            self.retry_note = why.split("\n")[0]
            return
        self.retry_note = ""
        self.send_raw(link_frame(b"G"))
        if self.notify is not None:
            self.notify("back", self.link_name)

    def send_raw(self, data):
        with self.lock:
            s = self.sock
            if s is None:
                return False
            try:
                s.sendall(data)
                return True
            except OSError:
                return False             # the reader notices the loss

    def send(self, msg):
        if self.send_raw(link_frame(b"M", msg)):
            self.sent += 1
        else:
            self.dropped += 1

    def stop_link(self):
        """v0.9.12 (D1 A): QUIT_BOTH (line 291) - the link (v3 on) stops when it gets this. True = sent. v0.9.14: the
        link's going away after it is then expected - lost() says nothing (no "FabPL LINK LOST" while quitting)."""
        self.stop_sent = self.send_raw(link_frame(b"S"))
        return self.stop_sent

    def connected(self):
        return self.sock is not None

    def close(self):
        """The app quits: the socket closes (the link keeps Pro Tools' console and lets go of any held switch)."""
        self.closing = True
        self.wake.set()
        with self.lock:
            s, self.sock = self.sock, None
        if s is not None:
            try:
                s.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            try:
                s.close()
            except OSError:
                pass


class LinkIn:
    """The link as the app's MIDI in (as rtmidi's MidiIn: ignore_types, set_callback, cancel_callback)."""

    def __init__(self, conn):
        self.conn = conn

    def ignore_types(self, **kw):
        pass

    def set_callback(self, fn):
        self.conn.start(fn)

    def cancel_callback(self):
        self.conn.callback = None


class LinkOut:
    """The link as the app's MIDI out (as rtmidi's MidiOut: send_message; close_port closes the socket)."""

    def __init__(self, conn):
        self.conn = conn

    def send_message(self, msg):
        self.conn.send(msg)

    def close_port(self):
        self.conn.close()


# ---- What Pro Tools tells the console (owned by the worker thread) ----------------------
class Hui:
    def __init__(self, send):
        self.send = send
        self.display = [" "] * 80     # steady text: a blinking zone keeps its text here
        self.pending_blank = {}       # zone -> time it went blank (blink or real change? not known yet)
        self.blinks = 0
        self.display_version = 0
        self.printed_version = 0
        self.last_change = None
        self.page = None              # page number on the display ("Page  3/51"); None outside Parameter mode
        self.pages = None
        self.header = ""              # the rest of that row, e.g. "FabFilter Pro-Q 4 (Ins 1)"
        self.page_version = 0         # +1 each time the page number changes (or comes back)
        self.page_time = None
        self.plugin = None            # the header once the display was quiet (None = not known)
        self.lights = {}
        self.light_time = None        # last INSERT/PARAM light change
        self.led_zone = None
        self.running = None
        self.pings = 0
        self.first_ping = None
        self.last_ping = None
        self.others = 0               # messages from Pro Tools other than pings
        self.unknown = 0
        self.reconnects = 0           # +1 each time pings come back after PING_LOST_S

    # -- reading ----------------------------------------------------------------------
    def rows(self):
        text = "".join(self.display)
        return text[:40], text[40:]

    def zone_text(self, z):
        return "".join(self.display[z * 10:z * 10 + 10])

    def param_mode(self):
        """True / False from the INSERT/PARAM light, None before Pro Tools has said."""
        return self.lights.get((ZONE_PLUGIN, PORT_INSERT_PARAM))

    def connected(self, t):
        return self.last_ping is not None and t - self.last_ping < PING_LOST_S

    def values(self):
        """The 4 knob values on row 2 ("+9.22", "100", "2.80", "12 d"), None where none can be read."""
        out = []
        for z in range(4, 8):
            text = self.zone_text(z)
            m = re.match(VALUE_PATTERN, text)
            value = m.group(1) if m else text.strip()
            value = " ".join(value.split())
            if value.endswith(".") and value[:-1].replace("+", "").replace("-", "").isdigit():
                value = value[:-1]
            out.append(value or None)
        return out

    def switches(self):
        """Row 1's switch values ("Enbl", "Used", "Dsbl", "Bell") when it shows them, else None each."""
        row1 = self.rows()[0]
        if self.param_mode() is not True or re.match(PAGE_PATTERN, row1):
            return [None] * 4
        out = []
        for z in range(4):
            m = re.match(SWITCH_PATTERN, self.zone_text(z))
            out.append(m.group(1) if m else None)
        return out

    # -- decoding ---------------------------------------------------------------------
    def ping(self, t):
        gap = None if self.last_ping is None else t - self.last_ping
        self.pings += 1
        self.last_ping = t
        if self.first_ping is None:
            self.first_ping = t
            return "Pro Tools found the app (first HUI ping) - connected."
        if gap is not None and gap >= PING_LOST_S:
            # Pro Tools was gone (quit, restarted, row 1 changed): forget everything it said before
            self.display = [" "] * 80
            self.pending_blank = {}
            self.last_change = None
            self.lights = {}
            self.light_time = t
            self.page = None
            self.header = ""
            self.plugin = None
            self.pings = 1
            self.others = 0
            self.first_ping = t
            self.reconnects += 1
            return "Pro Tools connected again (no ping for %.0f s) - starting fresh." % gap
        return None

    def handle(self, raw, t):
        """Decode what Pro Tools sent. Returns [(show, text)] for the log / screen."""
        out = []
        msgs, self.running = split_messages(raw, self.running)
        for msg in msgs:
            self._one(msg, t, out)
        return out

    def _one(self, msg, t, out):
        if msg == PING:
            self.send(PING_REPLY)
            text = self.ping(t)
            if text:
                out.append((True, text))
            return
        self.others += 1
        status = msg[0]
        if status == 0xF0:
            self._sysex(msg, t, out)
            return
        if status == 0xA0:
            return
        if status == 0xB0 and len(msg) == 3:
            cc, v = msg[1], msg[2]
            if cc == 0x0C:
                self.led_zone = v
                return
            if cc == 0x2C and self.led_zone is not None:
                key = (self.led_zone, v & 0x0F)
                on = bool(v & 0x40)
                was = self.lights.get(key)
                self.lights[key] = on
                if key == (ZONE_PLUGIN, PORT_INSERT_PARAM) and was != on:
                    self.light_time = t
                    if on:
                        out.append((True, "INSERT/PARAM light ON (Parameter mode)"))
                        self._parse_row1(t)
                    else:
                        out.append((True, "INSERT/PARAM light off (Insert mode)"))
                        self.page = None
                        self.header = ""
                        self.plugin = None
                elif self.led_zone in (ZONE_PLUGIN, ZONE_FKEYS, ZONE_KEYS) and was != on:
                    out.append((False, "light zone %02x port %d %s" % (self.led_zone, v & 0x0F, "ON" if on else "off")))
                return
            if 0x10 <= cc <= 0x1B or cc <= 0x07 or 0x20 <= cc <= 0x27:
                return      # knob rings and faders: not used in v0
        self.unknown += 1
        if self.unknown <= 20:
            out.append((False, "other message from Pro Tools: " + hexstr(msg)))

    def _parse_row1(self, t):
        if self.param_mode() is False:
            return
        row1 = self.rows()[0]
        m = re.match(PAGE_PATTERN, row1)
        if not m:
            return
        page = int(m.group(1))
        self.pages = int(m.group(2))
        self.header = " ".join(row1[m.end():].split())
        if page != self.page:
            self.page = page
            self.page_version += 1
            self.page_time = t

    def _changed(self, t):
        self.display_version += 1
        if self.last_change is None or t > self.last_change:
            self.last_change = t
        self._parse_row1(t)

    def _zone(self, z, text, t):
        """One 10-character zone. Returns True when the steady display changed (a blink is no change)."""
        steady = self.display[z * 10:z * 10 + 10]
        blank = all(c == " " for c in text)
        if text == steady:
            if self.pending_blank.pop(z, None) is not None:
                self.blinks += 1
            return False
        if blank and not all(c == " " for c in steady):
            self.pending_blank.setdefault(z, t)
            return False
        self.pending_blank.pop(z, None)
        self.display[z * 10:z * 10 + 10] = text
        return True

    def expire(self, t):
        """A zone blank for BLINK_HOLD_S or longer really went blank."""
        due = [z for z, t0 in self.pending_blank.items() if t - t0 >= BLINK_HOLD_S]
        if not due:
            return
        first = min(self.pending_blank[z] for z in due)
        for z in due:
            self.pending_blank.pop(z)
            self.display[z * 10:z * 10 + 10] = [" "] * 10
        self._changed(first)

    def _sysex(self, msg, t, out):
        if msg[:6] != HDR or len(msg) < 8:
            self.unknown += 1
            return
        kind = msg[6]
        body = msg[7:-1] if msg[-1] == 0xF7 else msg[7:]
        if kind != 0x12:
            return          # small displays, time code: not used in v0
        changed = False
        i = 0
        while i < len(body):
            z = body[i]
            chunk = body[i + 1:i + 11]
            if z > 7 or len(chunk) < 10:
                self.unknown += 1
                break
            if self._zone(z, [big_char(c) for c in chunk], t):
                changed = True
            i += 11
        if changed:
            self._changed(t)

    def quiet(self, t):
        return (self.last_change is None or t - self.last_change >= DISPLAY_QUIET_S) and not self.pending_blank

    def settle_plugin(self, t):
        """The plug-in name, read from the header once the display is quiet. Returns a text when it changed.
        v0.8: also when row 1 shows the switch names by now - the header is only ever read from a page row (and
        cleared at Insert mode), and the FabPL link's replay shows the page row only for a moment."""
        if self.param_mode() is not True or self.page is None or not self.quiet(t):
            return None
        if self.header and self.header != self.plugin:
            self.plugin = self.header
            return self.plugin
        return None

    def display_due(self, t):
        """Rows for the log once the display has been quiet, else None."""
        if self.display_version == self.printed_version or not self.quiet(t):
            return None
        self.printed_version = self.display_version
        return self.rows()


# ---- The app (all logic; runs on the worker thread only) --------------------------------
# ---- Accessibility: which Pro-Q 4 bands are in use (v0.1; owned by the worker thread) ----
class AxProblem(Exception):
    """AX cannot tell which Pro-Q 4 window the console edits, or cannot read it."""


def letter_of(text):
    """'b' from an Insert Position selector value such as "b" (the first stand-alone letter a-j)."""
    m = re.search(r"(?<![A-Za-z])([a-jA-J])(?![A-Za-z])", text or "")
    return m.group(1).lower() if m else None


def same_track(a, b):
    """Track names equal, ignoring spaces and case; one may be cut short (the HUI display shortens names).
    v0.9.29 (session 72, the colleague's Mac: a window on a name like "DEMO_AB_v01_Testmix_2ch_260102_Stereo Mix", the HUI
    Insert screen "DEMO_AB_01_T_2_26"): or the shorter one is the other SHORTENED the Pro Tools way. Avid does not
    publish the rule (forum descriptions: spaces go, then lowercase vowels, then other lowercase letters; capitals and
    digits stay longest; then the name is cut) - but it only ever DROPS characters: the shorter name's characters in
    the same order inside the longer one (case kept), the same first character."""
    a = re.sub(r"\s+", "", a or "")
    b = re.sub(r"\s+", "", b or "")
    if not (a and b):
        return False
    la, lb = a.lower(), b.lower()
    if la == lb or la.startswith(lb) or lb.startswith(la):
        return True
    short, full = (a, b) if len(a) < len(b) else (b, a)
    return short[0] == full[0] and in_order(short, full)


def in_order(short, full):
    """v0.9.29: every character of short in full, in the same order (others may sit between them)."""
    rest = iter(full)
    return all(c in rest for c in short)


class Ax:
    """Pro-Q 4's parameters as Pro Tools lists them for VoiceOver (rounds 20-30, test 1): window "Plug-in:
    FabFilter Pro-Q 4" > group FXTDMEditView > one element per parameter ("Band 3 Used", values 0-719 / 0-1).
    Reads, and steps "Band n Used" up for a new band - nothing else. api = the PyObjC functions (the bench
    gives fakes)."""

    def __init__(self, api):
        self.api = api
        self.pid = None
        self.app_el = None
        self.lock = threading.RLock()      # v0.5: the AX stepper thread and the worker never call Pro Tools at once

    def attr(self, el, name):
        if el is None:
            return None
        try:
            with self.lock:
                result = self.api["copy"](el, name, None)
        except Exception:
            return None
        if isinstance(result, tuple) and len(result) == 2:
            err, value = result
            return value if err == 0 else None
        return None

    def text(self, el, name):
        value = self.attr(el, name)
        return str(value) if value is not None else ""

    def number(self, el):
        try:
            return float(self.attr(el, "AXValue"))
        except (TypeError, ValueError):
            return None

    def step(self, el, action):
        if el is None:
            return False
        try:
            with self.lock:
                return self.api["perform"](el, action) == 0
        except Exception:
            return False

    def windows(self):
        """Pro Tools' windows; finds Pro Tools (pid) again when the old one does not answer."""
        for fresh in (False, True):
            if fresh or self.app_el is None:
                self.pid = self.app_el = None
                for pid in self.api["pids"]() or []:
                    el = self.api["app"](pid)
                    if self.api.get("timeout"):
                        try:
                            self.api["timeout"](el, AX_TIMEOUT_S)
                        except Exception:
                            pass
                    if self.attr(el, "AXWindows") is not None:
                        self.pid, self.app_el = pid, el
                        break
                if self.app_el is None:
                    raise AxProblem("Pro Tools' windows cannot be read (Pro Tools not found, or %s not "
                                    "allowed under Accessibility)" % ax_who())     # v0.9.14: was always "Terminal"
            wins = self.attr(self.app_el, "AXWindows")
            if wins is not None:
                return list(wins)
        raise AxProblem("Pro Tools' windows cannot be read")

    def search(self, root, match, depth):
        level = [root]
        for _ in range(depth):
            nxt = []
            for el in level:
                for kid in self.attr(el, "AXChildren") or []:
                    if match(kid):
                        return kid
                    nxt.append(kid)
            level = nxt
        return None

    def named(self, el, name):
        return any(self.text(el, key) == name for key in ("AXTitle", "AXDescription", "AXIdentifier", "AXHelp"))

    def find(self, track, ins):
        """The Pro-Q 4 window the console edits (track from the HUI Insert screen, insert number from the
        header "(Ins n)"): a dict with "win", "params" (element by name), "track", "letter", "windows"."""
        wins = [w for w in self.windows() if self.text(w, "AXTitle").lower().startswith("plug")
                and PLUGIN_MATCH.lower() in self.text(w, "AXTitle").lower()]
        if not wins:
            raise AxProblem("no %s window found" % PLUGIN_MATCH)
        want = "abcdefghij"[ins - 1] if ins and 1 <= ins <= 10 else None
        seen = []
        for w in wins:
            pops = [self.search(w, lambda k, n=name: self.named(k, n), 3) for name in AX_POPUPS]
            tr = self.text(pops[0], "AXValue") if pops[0] is not None else None
            letter = letter_of(self.text(pops[1], "AXValue")) if pops[1] is not None else None
            seen.append((w, tr, letter))
        if len(seen) == 1:
            w, tr, letter = seen[0]
            if (want and letter and letter != want) or (track and tr and not same_track(tr, track)):
                raise AxProblem("the only %s window is on %s insert %s, the console on %s insert %s" % (
                    PLUGIN_MATCH, tr, letter, track, want))
            pick = seen[0]
        else:
            sure = [x for x in seen if want and x[2] == want and (track is None or (x[1] and same_track(x[1], track)))]
            if len(sure) != 1:
                raise AxProblem("%d %s windows are open - cannot tell which one the console is on (console: %s "
                                "insert %s; windows: %s)" % (len(seen), PLUGIN_MATCH, track or "track ?", want or "?",
                                                             ", ".join("%s %s" % (x[1], x[2]) for x in seen)))
            pick = sure[0]
        w, tr, letter = pick
        group = self.search(w, lambda k: self.named(k, AX_GROUP), AX_SEARCH_DEPTH)
        if group is None:
            raise AxProblem("the parameter list (%s) was not found in the %s window" % (AX_GROUP, PLUGIN_MATCH))
        params = {}
        for kid in self.attr(group, "AXChildren") or []:
            name = self.text(kid, "AXTitle") or self.text(kid, "AXDescription")
            if name:
                params.setdefault(name, kid)
        if "Band 1 Used" not in params:
            raise AxProblem("the %s window lists %d parameters, but no \"Band 1 Used\"" % (PLUGIN_MATCH, len(params)))
        return {"win": w, "params": params, "track": tr, "letter": letter, "windows": len(seen)}

    def proq_windows(self):
        """v0.7: Pro Tools' Pro-Q 4 windows in AXWindows order (macOS lists them front first): [(kind, window, title)],
        kind "insert" ("Plug-in: FabFilter Pro-Q 4") or "audiosuite" ("Audio Suite: FabFilter Pro-Q 4", round 39)."""
        out = []
        for w in self.windows():
            title = self.text(w, "AXTitle")
            low = title.lower()
            if PLUGIN_MATCH.lower() not in low:
                continue
            if low.startswith("plug"):
                out.append(("insert", w, title))
            elif low.replace(" ", "").startswith(AS_TITLE):
                out.append(("audiosuite", w, title))
        return out

    def focused_title(self):
        """v0.7: the title of Pro Tools' focused window ("" = none, or unreadable)."""
        if self.app_el is None:
            return ""
        return self.text(self.attr(self.app_el, "AXFocusedWindow"), "AXTitle")

    def find_suite(self, win, count):
        """v0.7: the AudioSuite Pro-Q 4 window's parameter list (group PluginView at depth 1, round 39; the same 601
        names as an insert window; no Track Selector / Insert pop-ups there): a dict like find()'s."""
        group = self.search(win, lambda k: self.named(k, AS_GROUP) or self.named(k, AX_GROUP), AX_SEARCH_DEPTH)
        if group is None:
            raise AxProblem("the parameter list (%s) was not found in the AudioSuite %s window" % (AS_GROUP, PLUGIN_MATCH))
        params = {}
        for kid in self.attr(group, "AXChildren") or []:
            name = self.text(kid, "AXTitle") or self.text(kid, "AXDescription")
            if name:
                params.setdefault(name, kid)
        if "Band 1 Used" not in params:
            raise AxProblem("the AudioSuite %s window lists %d parameters, but no \"Band 1 Used\"" % (
                PLUGIN_MATCH, len(params)))
        return {"win": win, "params": params, "track": "AudioSuite", "letter": None, "windows": count,
                "kind": "audiosuite"}


class AxStepper:
    """v0.5: AX steps (AXIncrement / AXDecrement - ~50 ms each in Pro Tools, test 1) and the reads that go with them,
    kept OFF the worker: run() on its own thread in the app; pump(t) from App.tick in the bench (one job per
    AX_STEP_COST_S of its clock). Jobs by key: a knob's waiting steps are merged and capped (a change of direction
    drops the old ones); a newer switch / read job replaces a waiting one with the same key. Each result comes back to
    the worker as an event (t, "ax", result)."""

    def __init__(self, ax, post, clock, threaded):
        self.ax = ax
        self.post = post
        self.clock = clock
        self.threaded = threaded
        self.lock = threading.Lock()
        self.wake = threading.Event()
        self.jobs = collections.OrderedDict()
        self.busy = None
        self.next_free = -1e9
        self.held = None              # the bench: the job taken, finished AX_STEP_COST_S later (key, job, sign, due, burst)
        self.done = 0
        self.dropped = 0
        self.burst_job = None         # v0.9.27: the burst running now (a turn back or flush() halts it)

    def steps(self, key, el, name, steps, cap, info, burst=False):
        """Signed AX steps for one knob; returns the steps waiting now (capped at +/- cap). v0.9.27 burst=True (the
        Dynamics knobs): the job's steps go out back to back in ONE job, read back once (do_burst); "fed" = when the
        last knob report added to it (DYN_RUN_ON_S counts from there)."""
        with self.lock:
            run = self.burst_job
            if burst and run is not None and self.busy == key and (run["left"] > 0) != (steps > 0):
                run["halt"] = True            # v0.9.27: turned back - the running burst stops after its current step
            job = self.jobs.get(key)
            if job is None or job["kind"] != "steps" or (job["left"] > 0) != (steps > 0):
                if job is not None and job["kind"] == "steps":
                    self.dropped += abs(job["left"])
                left = steps
            else:
                left = job["left"] + steps
            if abs(left) > cap:
                self.dropped += abs(left) - cap
                left = cap if left > 0 else -cap
            self.jobs[key] = {"kind": "steps", "el": el, "name": name, "left": left, "info": info}
            if burst:
                self.jobs[key].update(burst=True, fed=self.clock())
        self.wake.set()
        return left

    def switch(self, key, el, name, want, info):
        """A 0 / 1 parameter to want (0, 1 or "toggle"): one step if it is not there yet, then read back."""
        with self.lock:
            self.jobs[key] = {"kind": "switch", "el": el, "name": name, "want": want, "info": info}
        self.wake.set()

    def read(self, key, els, info):
        """Value + value text of each element (name -> element)."""
        with self.lock:
            self.jobs[key] = {"kind": "read", "els": dict(els), "name": None, "info": info}
        self.wake.set()

    def range(self, key, el, name, info):
        """v0.9.4: the Range key - Pro-Q 4's Display Range to the next range of RANGE_KEY_CYCLE (do_range)."""
        with self.lock:
            self.jobs[key] = {"kind": "range", "el": el, "name": name, "info": info}
        self.wake.set()

    def pending(self, key):
        with self.lock:
            return key in self.jobs or self.busy == key

    def idle(self):
        with self.lock:
            return not self.jobs and self.busy is None

    def flush(self):
        """Drop the waiting knob steps and reads (a job running now finishes - v0.9.27: a running burst stops after its
        current step; a switch - Audition off, Spectral, Bypass Dynamics - and v0.9.4's Range key always go out).
        Returns how many were dropped (a halted burst counts one)."""
        with self.lock:
            drop = [k for k, job in self.jobs.items() if job["kind"] not in ("switch", "range")]
            for k in drop:
                del self.jobs[k]
            halted = self.burst_job is not None and not self.burst_job.get("halt")
            if halted:
                self.burst_job["halt"] = True
        return len(drop) + halted

    def run_one(self):
        taken = self.take()
        if taken is None:
            return False
        self.finish(*taken)
        return True

    def take(self):
        """The next job (a knob's job gives up ONE step; v0.9.27 a burst job ALL its steps, as "n"); it counts as
        running (busy) until finish()."""
        with self.lock:
            if not self.jobs:
                return None
            key = next(iter(self.jobs))
            job = self.jobs[key]
            sign = None
            if job["kind"] == "steps" and job.get("burst"):
                sign = 1 if job["left"] > 0 else -1
                job["n"] = abs(job["left"])
                del self.jobs[key]
                self.burst_job = job
            elif job["kind"] == "steps":
                sign = 1 if job["left"] > 0 else -1
                job["left"] -= sign
                if job["left"] == 0:
                    del self.jobs[key]
                else:
                    self.jobs.move_to_end(key)      # one step at a time, in turn with the other jobs
            else:
                del self.jobs[key]
            self.busy = key
        return key, job, sign

    def finish(self, key, job, sign, res=None):
        """res = a burst's result the bench's pump made step by step (else do() makes it here)."""
        try:
            if res is None:
                res = self.do(job, sign)
        except Exception as exc:
            res = {"kind": "error", "why": repr(exc)}
        finally:
            with self.lock:
                self.busy = None
                if self.burst_job is job:
                    self.burst_job = None
        res["key"], res["info"], res["name"] = key, job["info"], job["name"]
        if res.get("end"):
            with self.lock:                          # at the end: the waiting steps that way are dropped
                left = self.jobs.get(key)
                if left is not None and left["kind"] == "steps" and (left["left"] > 0) == (sign > 0):
                    self.dropped += abs(left["left"])
                    del self.jobs[key]
        self.done += 1
        self.post((self.clock(), "ax", res))

    def do(self, job, sign):
        """One job (also called directly at quit, when the thread has stopped)."""
        ax = self.ax
        if job["kind"] == "read":
            return {"kind": "read", "vals": {n: (ax.number(el), ax.text(el, "AXValueDescription"))
                                             for n, el in job["els"].items()}}
        if job["kind"] == "range":
            return self.do_range(job["el"])
        if job["kind"] == "steps" and job.get("burst"):
            return self.do_burst(job, sign)
        el = job["el"]
        before = ax.number(el)
        want = None
        if job["kind"] == "steps":
            action = "AXIncrement" if sign > 0 else "AXDecrement"
        else:
            want = job["want"]
            if before is None:
                return {"kind": "switch", "ok": False, "before": None, "after": None, "want": want,
                        "desc": "", "why": "cannot be read"}
            if want == "toggle":
                want = 0 if before >= 1 else 1
            if before is not None and before == want:
                return {"kind": "switch", "ok": True, "before": before, "after": before, "want": want,
                        "desc": ax.text(el, "AXValueDescription"), "moved": False}
            action = "AXIncrement" if want > before else "AXDecrement"
        t0 = time.perf_counter()
        ok = ax.step(el, action)
        after = ax.number(el)
        return {"kind": job["kind"], "ok": ok, "dir": sign, "before": before, "after": after, "want": want,
                "desc": ax.text(el, "AXValueDescription"), "ms": ms(time.perf_counter() - t0),
                "end": job["kind"] == "steps" and ok and before is not None and after == before}

    # -- v0.9.27 (the user, session 70: "In dynamic mode add some acceleration to all four pots"): the BURST -------------
    # A Dynamics knob's job = all its steps back to back, its value read once before and once after (an AX step costs
    # Pro Tools ~50 ms back to back, a read 0.1 ms - sfs_ax_speed_probe.py test 1). The app's thread: do_burst; the
    # bench: pump() makes the same calls one step per AX_STEP_COST_S of its clock.
    def burst_begin(self, job, sign):
        return {"job": job, "sign": sign, "before": self.ax.number(job["el"]), "done": 0, "ok": True,
                "t0": time.perf_counter()}

    def burst_more(self, b, now):
        """Another step? Steps left, Pro Tools took the last one, not halted (turned back; flush), and now is at most
        DYN_RUN_ON_S after the knob report that asked for them (the first step always goes: a click is never lost)."""
        job = b["job"]
        return (b["ok"] and b["done"] < job["n"] and not job.get("halt") and
                (b["done"] == 0 or now - job["fed"] <= DYN_RUN_ON_S))

    def burst_step(self, b):
        b["ok"] = self.ax.step(b["job"]["el"], "AXIncrement" if b["sign"] > 0 else "AXDecrement")
        if b["ok"]:
            b["done"] += 1

    def burst_end(self, b):
        """The burst's result: the value read back once; "n" steps done of "asked"; "late" = the rest, dropped (too
        late after the click, or "halted": turned back / flush)."""
        job, el, ax = b["job"], b["job"]["el"], self.ax
        after = ax.number(el)
        late = job["n"] - b["done"] if b["ok"] else 0
        with self.lock:
            self.dropped += late
        return {"kind": "steps", "ok": b["ok"], "dir": b["sign"], "before": b["before"], "after": after, "want": None,
                "desc": ax.text(el, "AXValueDescription"), "ms": ms(time.perf_counter() - b["t0"]), "n": b["done"],
                "asked": job["n"], "late": late, "halted": bool(job.get("halt")), "burst": True,
                "end": b["ok"] and b["done"] > 0 and b["before"] is not None and after == b["before"]}

    def do_burst(self, job, sign):
        b = self.burst_begin(job, sign)
        while self.burst_more(b, self.clock()):
            self.burst_step(b)
        return self.burst_end(b)

    def do_range(self, el):
        """v0.9.4 (on the AX thread): Display Range to next_range() of what it reads now, by AX steps, each read back
        (round 50.2: AXValue 2.0 = '12 dB', ONE AXIncrement = '30 dB'; as the scroll probe's set_range). A step that
        moved it away from the goal, or not at all, turns the direction round; two steps in a row that moved nothing,
        an unreadable text or RANGE_STEPS_MAX steps = not switched (why)."""
        ax = self.ax
        start = text = ax.text(el, "AXValueDescription") or ""
        shown = range_of(text)
        res = {"kind": "range", "ok": False, "before": start, "after": start, "want": None, "steps": 0,
               "value": ax.number(el)}
        if shown is None:
            res["why"] = "it cannot be read ('%s')" % start
            return res
        want = res["want"] = next_range(shown)
        up, still, t0 = want > shown, 0, time.perf_counter()
        while shown != want:
            if res["steps"] >= RANGE_STEPS_MAX:
                res["why"] = "it reads '%s', not %d dB, after %d AX steps" % (text, want, res["steps"])
                return res
            if not ax.step(el, "AXIncrement" if up else "AXDecrement"):
                res["why"] = "Pro Tools refused an AX step on it"
                return res
            res["steps"] += 1
            text = self.range_read(el, text)
            res["after"], res["value"] = text, ax.number(el)
            now = range_of(text)
            if now is None:
                res["why"] = "it cannot be read after an AX step ('%s')" % text
                return res
            still = still + 1 if now == shown else 0
            if still >= 2:
                res["why"] = "two AX steps in a row did not move it ('%s')" % text
                return res
            if now == shown or abs(now - want) > abs(shown - want):
                up = not up                  # that step moved it away from the goal, or not at all: the other way
            shown = now
        res["ok"], res["ms"] = True, ms(time.perf_counter() - t0)
        return res

    def range_read(self, el, before):
        """v0.9.4: the Display Range text after a step - read again every 0.05 s until it differs from before, at most
        RANGE_READ_WAIT_S (a step at an end of the list changes nothing)."""
        end = time.perf_counter() + RANGE_READ_WAIT_S
        while True:
            text = self.ax.text(el, "AXValueDescription") or ""
            if text != before or time.perf_counter() >= end:
                return text
            time.sleep(0.05)

    def run(self, stopping):
        """The app's AX thread."""
        while not stopping.is_set():
            if not self.run_one():
                self.wake.wait(0.05)
                self.wake.clear()

    def pump(self, t):
        """The bench (no thread): a job is taken, and done AX_STEP_COST_S later (busy meanwhile, as in Pro Tools)."""
        if self.threaded:
            return
        if self.held is None:
            taken = self.take()
            if taken is None:
                return
            key, job, sign = taken
            if not (job["kind"] == "steps" and job.get("burst")):
                self.held = taken + (t + AX_STEP_COST_S, None)
                return
            try:                                  # v0.9.27: a burst - its first step at once (as do_burst)
                self.held = taken + (t, self.burst_begin(job, sign))
            except Exception as exc:
                self.finish(key, job, sign, {"kind": "error", "why": repr(exc)})
                return
        if t < self.held[3]:
            return
        key, job, sign, due, b = self.held
        if b is None:
            self.held = None
            self.finish(key, job, sign)
            return
        try:                                      # v0.9.27: one burst step per AX_STEP_COST_S, then the read back
            if self.burst_more(b, t):
                self.burst_step(b)
                self.held = (key, job, sign, t + AX_STEP_COST_S, b)
                return
            res = self.burst_end(b)
        except Exception as exc:
            res = {"kind": "error", "why": repr(exc)}
        self.held = None
        self.finish(key, job, sign, res)


# ---- Fine by scrolls (v0.4): pointer moves + Command wheel scrolls on Pro-Q 4's Hz value ----------------
# Code taken from sfs_mouse_probe.py v2.2 (rounds 30-32: all five Bells hit). Fine never presses a mouse button, drags,
# warps the pointer or types: Quartz pointer-MOVE events and pixel scroll events only (v0.9.25: Mouse's double-click and
# keys are for PresetRun alone).
class Halt(Exception):
    """Fine scrolls stop: nothing more is scrolled (the pointer goes back when Fine is let go, if it is still where
    the app put it)."""


class PointerTaken(Halt):
    """The pointer is not where the app put it, or a mouse button is down: you have the mouse. Nothing more at all."""


class BadChange(Halt):
    """A scroll changed something it should not have: ONE opposite scroll at the same spot, then stop. v0.9: kind "other"
    = another parameter moved (a spot's test: undo, then the next spot); "freq" = this band's Frequency too far / the wrong
    way (always stop); what = short words for the spot list."""
    px = None
    before = None
    after = None
    kind = None
    what = ""
    hunt = False
    wake = False                      # v0.9.2: the change came from a wake scroll (its undo keeps no click)


def number_of(text):
    """(number, unit) from a value text: "51.302 Hz" -> (51.302, "Hz"), "1.23 kHz" -> (1230.0, "Hz"),
    "+6.00 dB" -> (6.0, "dB"); (None, "") when there is no number."""
    m = re.search(r"([-+]?\d+(?:\.\d+)?)\s*([kK]?)\s*([A-Za-z%]*)", text or "")
    if not m:
        return None, ""
    x = float(m.group(1))
    unit = m.group(3)
    if m.group(2) and unit.lower() == "hz":
        x *= 1000.0
    return x, ("Hz" if unit.lower() == "hz" else unit)


def off_pct(text, want):
    """v0.9.25: how far (%) the number in Pro-Q 4's text is from the number in want ('1.001' vs '1.000' -> 0.1); None if
    either has no number (or want's is 0)."""
    x, w = number_of(text)[0], number_of(want)[0]
    return None if x is None or not w else abs(x / w - 1.0) * 100.0


def pct_between(before, after):
    """% change from one Frequency text to another; None when either has no number."""
    a, _ = number_of(after)
    b, _ = number_of(before)
    if a is None or b is None or a <= 0 or b <= 0:
        return None
    return (a / b - 1.0) * 100.0


def param_band(name):
    """("Band 4 Frequency") -> (4, "Frequency"); (None, name) for anything else."""
    m = re.match(r"Band (\d+) (.+)$", name or "")
    return (int(m.group(1)), m.group(2)) if m else (None, name)


def dot_xy(hz, db, db_range=30, shift=(0.0, 0.0)):
    """Where a Bell's dot is in the Pro-Q 4 window (window points), from its Hz and dB (round 29 geometry); v0.7.1:
    the height scales with Pro-Q 4's display range (+/- db_range dB = DOT_Y_RANGE_PT), shift = per window kind."""
    return (DOT_X_1K + DOT_X_PER_DECADE * math.log10(hz / 1000.0) + shift[0],
            DOT_Y_0DB - DOT_Y_RANGE_PT / float(db_range) * db + shift[1])


def box_side(db, db_range, shift=(0.0, 0.0)):
    """v0.9: where Pro-Q 4 is expected to draw a Bell's value box: above the dot for a boost or 0 dB, below for a cut -
    v0.9.1: on the other side when the dot is BOX_FLIP_PT (above, below) or more from the 0 dB line (user 2026-12-12:
    12 dB view +8.83 / -8.91 dB, 30 dB view +22.05 / -22.29 dB = the same points). shift moves both lines: unused."""
    off = db * DOT_Y_RANGE_PT / float(db_range)          # the dot's height over the 0 dB line, points
    if db > -0.005:
        return "below" if off >= BOX_FLIP_PT[0] else "above"
    return "above" if -off >= BOX_FLIP_PT[1] else "below"


def range_for(setting, top):
    """v0.7.1: the display range Pro-Q 4 shows - the setting, or the next wider range when a band's gain (top, dB) is
    past it (Pro-Q 4 widens by itself when a curve goes past its range, FabFilter help)."""
    for r in DB_RANGES:
        if r >= setting and top <= r + 0.005:
            return r
    return DB_RANGES[-1]


def drawn(db, rng):
    """v0.9.6: is a Bell's dot at db dB drawn in Pro-Q 4's rng dB view? A boost (or 0 dB) up to the view's top (+rng dB,
    v0.9.3); a cut down to the graph's bottom: CUT_FLOOR_DB (line 258) in the 12 dB view, the other views in proportion
    (the same height: 3 dB view -5.5, 30 dB view every cut). User 2026-12-14: "Finetuning is available as long as the
    ball is visible (-22dB)"; screenshot: -22.07 dB in the 12 dB view drawn where dot_xy() puts it."""
    if db > -0.005:
        return db <= rng + 0.005
    return db >= CUT_FLOOR_DB * rng / 12.0 - 0.005


def range_of(text):
    """v0.9.4: the range (dB, one of DB_RANGES) a Display Range text shows ('30 dB' -> 30), or None."""
    value, unit = number_of(text)
    if value is None or unit != "dB" or abs(value - round(value)) > 0.01 or int(round(value)) not in DB_RANGES:
        return None
    return int(round(value))


def next_range(shown):
    """v0.9.4: where one press of the Range key takes Pro-Q 4's view from shown (dB): the next range in RANGE_KEY_CYCLE
    (after its last = its first); a range not in it (6 dB) or None = its first."""
    if shown in RANGE_KEY_CYCLE:
        return RANGE_KEY_CYCLE[(RANGE_KEY_CYCLE.index(shown) + 1) % len(RANGE_KEY_CYCLE)]
    return RANGE_KEY_CYCLE[0]


def range_presses(shown, db):
    """v0.9.4: (presses, range): how many presses of the Range key take the view from shown to a range that draws a dot
    at db dB - (None, None) when RANGE_KEY_CYCLE has no such range. v0.9.6: db with its sign (drawn(): a cut deeper)."""
    r = shown
    for n in range(1, len(RANGE_KEY_CYCLE) + 1):
        r = next_range(r)
        if drawn(db, r):
            return n, r
    return None, None


def range_key_hint(shown, db):
    """v0.9.4: how to get a dot at db dB drawn: the Range key's presses, or (no Range key / no range of its cycle
    draws it) v0.9.3's text. v0.9.6: db with its sign."""
    keys = [k for k, a in sorted(KEY_ACTIONS.items()) if a == "range"]
    n, r = range_presses(shown, db) if keys else (None, None)
    if n is None:
        return "switch Pro-Q 4's range to %d dB" % next((x for x in DB_RANGES if x >= shown and drawn(db, x)),
                                                        DB_RANGES[-1])
    return "press key %d (Range) %s for the %d dB view" % (keys[0], {1: "once", 2: "twice"}.get(n, "%d times" % n), r)


def inside(frame, p):
    x, y, w, h = frame
    return x <= p[0] <= x + w and y <= p[1] <= y + h


def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


class Mouse:
    """Quartz events (q = the Quartz module): pixel scroll events with Command, and pointer MOVES. v0.9.25: and, for a
    preset only (PresetRun), ONE left-button double-click on a band's dot + numpad digit keys + Return - the events
    sfs_type_probe.py sent in tests 77 + 78. Never a drag, a warp, another button or any other key."""

    def __init__(self, q):
        self.q = q
        self.posted = 0               # scroll events
        self.moves = 0                # pointer-move events
        self.clicks = 0               # v0.9.25: mouse-button events posted (one double-click = 4)
        self.typed = 0                # ... key presses posted (down + up = 1)
        self.pause = time.sleep       # ... the double-click's gaps (the bench gives its own clock)

    def pointer(self):
        p = self.q.CGEventGetLocation(self.q.CGEventCreate(None))
        try:
            return float(p.x), float(p.y)
        except AttributeError:
            return float(p[0]), float(p[1])

    def make_scroll(self, px):
        q = self.q
        try:
            ev = q.CGEventCreateScrollWheelEvent(None, q.kCGScrollEventUnitPixel, 1, int(px))
        except TypeError:
            two = getattr(q, "CGEventCreateScrollWheelEvent2", None)
            if two is None:
                raise
            ev = two(None, q.kCGScrollEventUnitPixel, 1, int(px), 0, 0)
        if ev is None:
            raise RuntimeError("Quartz made no scroll event")
        q.CGEventSetFlags(ev, q.kCGEventFlagMaskCommand)   # always set: Command only, whatever keys are down
        return ev

    def scroll(self, px, at):
        ev = self.make_scroll(px)
        self.q.CGEventSetLocation(ev, at)
        self.posted += 1
        self.q.CGEventPost(self.q.kCGHIDEventTap, ev)

    def make_move(self, x, y):
        """A pointer-MOVE event (kCGEventMouseMoved - no button is pressed by it). CGWarpMouseCursorPosition is not
        used: it sends no move, so Pro-Q 4 would see no hover."""
        q = self.q
        ev = q.CGEventCreateMouseEvent(None, q.kCGEventMouseMoved, (float(x), float(y)), q.kCGMouseButtonLeft)
        if ev is None:
            raise RuntimeError("Quartz made no pointer-move event")
        q.CGEventSetFlags(ev, 0)                   # no modifier, whatever keys are down
        return ev

    def move(self, x, y):
        ev = self.make_move(x, y)
        self.moves += 1
        self.q.CGEventPost(self.q.kCGHIDEventTap, ev)

    def hands(self):
        """(button, key): is a mouse button / a modifier key (Command, Shift, Option, Control) held right now?
        True / False, or None = cannot tell (the hardware state, not the app's own events)."""
        q = self.q
        state = getattr(q, "kCGEventSourceStateHIDSystemState", None)
        button = key = None
        fb = getattr(q, "CGEventSourceButtonState", None)
        if fb is not None and state is not None:
            try:
                button = any(bool(fb(state, n)) for n in (getattr(q, "kCGMouseButtonLeft", 0),
                                                          getattr(q, "kCGMouseButtonRight", 1),
                                                          getattr(q, "kCGMouseButtonCenter", 2)))
            except Exception:
                button = None
        ff = getattr(q, "CGEventSourceFlagsState", None)
        if ff is not None and state is not None:
            try:
                mask = (q.kCGEventFlagMaskCommand | q.kCGEventFlagMaskShift |
                        getattr(q, "kCGEventFlagMaskAlternate", 0) | getattr(q, "kCGEventFlagMaskControl", 0))
                key = bool(int(ff(state)) & mask)
            except Exception:
                key = None
        return button, key

    def self_test(self):
        """Make (do NOT post) one scroll and one move: raises when Quartz cannot make them."""
        self.make_scroll(1)
        self.make_move(0, 0)

    # -- v0.9.25: a preset's double-click and keys (nothing else in FabPL presses a button or a key) --------------
    def make_click(self, down, x, y, n):
        """A left-button down / up event at (x, y) with click state n (1 = the first click, 2 = the second)."""
        q = self.q
        ev = q.CGEventCreateMouseEvent(None, q.kCGEventLeftMouseDown if down else q.kCGEventLeftMouseUp,
                                       (float(x), float(y)), q.kCGMouseButtonLeft)
        if ev is None:
            raise RuntimeError("Quartz made no mouse-button event")
        q.CGEventSetIntegerValueField(ev, q.kCGMouseEventClickState, n)
        q.CGEventSetFlags(ev, 0)   # the event carries no Command / Shift / Option / Control, whatever is held
        return ev

    def double_click(self, x, y):
        """ONE double-click at the screen point (x, y): down / up with click state 1, down / up with click state 2,
        PRESET_CLICK_GAP_S apart (the probe's tested events and times). All four are made before the first is posted (a
        Quartz failure posts nothing); a down that went out always gets its up (no button is ever left down)."""
        q = self.q
        evs = [self.make_click(down, x, y, n) for n in (1, 2) for down in (True, False)]
        for i, ev in enumerate(evs):
            if i:
                self.pause(PRESET_CLICK_GAP_S)
            try:
                q.CGEventPost(q.kCGHIDEventTap, ev)
            except Exception:
                if i % 2 == 0:                     # a down may have gone out: its up, then the error
                    q.CGEventPost(q.kCGHIDEventTap, evs[i + 1])
                raise
            self.clicks += 1

    def make_key(self, code, ch, down):
        q = self.q
        ev = q.CGEventCreateKeyboardEvent(None, code, down)
        if ev is None:
            raise RuntimeError("Quartz made no key event")
        q.CGEventSetFlags(ev, 0)   # a plain digit / Return: no Command / Shift / Option / Control on it
        q.CGEventKeyboardSetUnicodeString(ev, len(ch), ch)
        return ev

    def key(self, code, ch):
        """ONE key press (down, up) - code = macOS' key number, ch = its character (PRESET_KEYCODES / Return)."""
        q = self.q
        evs = [self.make_key(code, ch, True), self.make_key(code, ch, False)]
        for ev in evs:
            q.CGEventPost(q.kCGHIDEventTap, ev)
        self.typed += 1

    def type_test(self):
        """Make (do NOT post) one mouse-button event and one key event: raises when Quartz cannot make them."""
        self.make_click(True, 0, 0, 1)
        self.make_key(PRESET_RETURN_KEY, "\r", True)


class Screen:
    """Where Pro-Q 4's window is and what is under a point (accessibility, read only)."""

    def __init__(self, AS, ax):
        self.AS = AS
        self.ax = ax

    def _pair(self, value, kind):
        if value is None:
            return None
        names = ("kAXValueCGPointType", "kAXValueTypeCGPoint") if kind == "point" else (
            "kAXValueCGSizeType", "kAXValueTypeCGSize")
        const = next((getattr(self.AS, n) for n in names if hasattr(self.AS, n)), None)
        if const is not None:
            try:
                ok, v = self.AS.AXValueGetValue(value, const, None)
                if ok:
                    if kind == "point":
                        return (float(v.x), float(v.y)) if hasattr(v, "x") else (float(v[0]), float(v[1]))
                    return (float(v.width), float(v.height)) if hasattr(v, "width") else (float(v[0]), float(v[1]))
            except Exception:
                pass
        keys = ("x", "y") if kind == "point" else ("w", "h")
        found = [re.search(r"\b%s:\s*(-?\d+(?:\.\d+)?)" % k, str(value)) for k in keys]
        if all(found):
            return float(found[0].group(1)), float(found[1].group(1))
        return None

    def frame(self, win):
        """(x, y, w, h) of a window in screen points (top left = 0, 0), or None."""
        pos = self._pair(self.ax.attr(win, "AXPosition"), "point")
        size = self._pair(self.ax.attr(win, "AXSize"), "size")
        if pos is None or size is None:
            return None
        return pos[0], pos[1], size[0], size[1]

    def front(self):
        """True / False: is Pro Tools the front app (its own AXFrontmost); None = cannot tell."""
        v = self.ax.attr(self.ax.app_el, "AXFrontmost")
        return None if v is None else bool(v)

    def window_under(self, x, y):
        """("found", (window, pid, title)) or ("unknown", text): the window under the screen point (x, y)."""
        try:
            err, el = self.AS.AXUIElementCopyElementAtPosition(self.AS.AXUIElementCreateSystemWide(), x, y, None)
        except Exception as exc:
            return "unknown", "hit test failed (%s)" % exc
        if err != 0 or el is None:
            return "unknown", "nothing found at the point (AX error %s)" % err
        win = self.ax.attr(el, "AXWindow")
        level = el
        for _ in range(PARENT_LEVELS):
            if win is not None:
                break
            if self.ax.text(level, "AXRole") == "AXWindow":
                win = level
                break
            level = self.ax.attr(level, "AXParent")
            if level is None:
                break
        if win is None:
            return "unknown", "the window under the point cannot be told"
        pid = None
        try:
            perr, pid = self.AS.AXUIElementGetPid(el, None)
            pid = pid if perr == 0 else None
        except Exception:
            pid = None
        return "found", (win, pid, self.ax.text(win, "AXTitle"))


class FineScroll:
    """One hold of the Fine key in scroll mode (v0.4). App.tick() runs it every ~10 ms; nothing here sleeps.
    wait (console ready, aim allowed?) -> still (pointer resting FINE_STILL_S?) -> path (AIM_PATH_STEPS moves to the
    dot) -> hover -> jump (ONE move onto the Hz value) -> box -> on: each knob-2 click = pixels waiting; ONE Command
    scroll at a time, Pro-Q 4 read FINE_CHECK_S later (only this band's Frequency may change). Anything else: undo
    (ONE opposite scroll) -> stopped; the mouse moved / a button: taken (nothing more at all). Fine let go -> the
    pointer back (only if it is where the app put it and no button is down) -> done. Before the pointer moves, a
    refusal hands this hold back to v0.3's Fine (1 HUI unit per click) with a note why.
    v0.9: the aim is a LIST of spots (display range + box side, aim_plan); the first scroll on a spot is its test
    (FINE_SPOT_PX, read FINE_SPOT_WAIT_S later): this band's Frequency moved = found (remembered per band and window);
    nothing moved = the next spot; another parameter moved = ONE opposite scroll (state back), all back = the next spot;
    the next spot = path to its dot -> hover -> jump -> box again. Every spot tested = stopped ("not found").
    v0.9.2: a test that moved nothing gets ONE wake scroll on the same spot (wake_start: after a pick in its range menu
    Pro-Q 4 drops every single scroll under ~13 px, round 50), read FINE_SPOT_WAIT_S later: this band's Frequency moved
    = found (asleep): the same back, checked; nothing moved = the test once more (it may have woken Pro-Q 4 without
    moving anything, test 51.3), nothing again = the next spot; another parameter moved = ONE opposite scroll, then the
    next spot. Once any scroll of the hold moved something, Pro-Q 4 is awake: no more wake scrolls, and the spots that
    moved nothing before are tested once more first (next_spot, test 51.4).
    v0.9.3: Pro-Q 4's own "Display Range" (RANGE_PARAM, read at Fine down, read_range) gives the range - no guess: its
    two box sides first, the other ranges last (user card 2026-12-13 "Yes - other range last"); a band past the read range
    = refused (Pro-Q 4 does not draw its dot); unreadable = v0.9.2's guess list (lines 79-80, the window's last hit)."""

    def __init__(self, app, t):
        self.app = app
        self.mouse = app.mouse
        self.screen = app.screen
        self.ax = app.ax
        self.state = "wait"
        self.t0 = t
        self.due = t
        self.home = None
        self.last_put = None
        self.arrive = None            # (point, deadline) while the last move has not arrived
        self.path = []
        self.plan = None
        self.frame = None
        self.said_range = None        # v0.7.1: (range, band) last said when a band widened the display range
        self.dot = self.spot = None
        self.c = None
        self.band = None
        self.entry = None
        self.names = []
        self.snap = {}
        self.before = {}
        self.pending = 0              # pixels waiting (+ = up = higher frequency)
        self.inflight = None          # the scroll waiting for its AX check: {"px", "before", "due", "undo"}
        self.undo = None              # the BadChange whose opposite scroll is under way
        self.unseen = 0               # pixels of scrolls that showed no move yet (a late change counts for them)
        self.no_move = 0
        self.scrolls = 0
        self.px_sent = 0
        self.dropped = 0
        self.moves0 = self.mouse.moves
        self.start_text = ""
        self.why = None
        self.short = None
        self.release = False
        self.said_hit = False
        self.pointer_note = ""
        self.slope_pending = 0        # v0.5 (D8): Slope units from knob 4 waiting to go out over HUI
        self.slope_t = None           # ... when the last Slope message went out
        self.slope_sent = 0
        self.resnap = False           # a new snapshot is due before the next scroll (Slope moved)
        self.win = None               # v0.9: which window the spot memory is for (window_key)
        self.setting = None           # ... the range setting of this window (line 79 / 80; display_range sets it)
        self.shown = None             # v0.9.3: the range Pro-Q 4's Display Range reads (None = unreadable: the guess)
        self.shown_text = ""          # ... the text read ('30 dB'; "" = nothing)
        self.spots = []               # ... the spots to test, in order (aim_plan)
        self.k = 0                    # ... the spot the pointer is on / going to (index into spots)
        self.found = False            # ... a spot's test moved this band's Frequency: the scrolls go on as in v0.8.2
        self.tried = []               # ... "30 dB above: nothing moved" per spot tested
        self.wake = None              # v0.9.2: the wake scroll under way: {"px", "phase", "before", "due"}
        self.wakes = 0                # ... wake scrolls sent in this hold
        self.backs = 0                # ... of them scrolled back (they moved this band's Frequency)
        self.awake = False            # ... a scroll of this hold moved something: Pro-Q 4 is awake, no wake scroll
        self.retest = False           # ... the next test follows a wake scroll that moved nothing (test 51.3)
        self.unproven = []            # ... spots that moved nothing while Pro-Q 4 was not known awake (tested once more)
        self.ahead = 1                # ... the next spot not tested yet (index into spots)
        self.past = None              # v0.9.4: (band, dB) of a band refused as past the read range (the strip's banner)

    # -- reading Pro-Q 4 (read only) ----------------------------------------------------------
    def read(self, name):
        el = self.c["params"].get(name) if self.c else None
        if el is None:
            return None, ""
        return self.ax.number(el), self.ax.text(el, "AXValueDescription")

    def choose_names(self):
        used = {b: self.read("Band %d Used" % b)[0] for b in range(1, MAX_BAND + 1)}
        in_use = [b for b, v in used.items() if v is None or v != 0]
        names = ["Band %d Used" % b for b in range(1, MAX_BAND + 1)]
        names += ["Band %d %s" % (b, n) for b in in_use for n in WATCH]
        names += list(GLOBAL_WATCH)
        self.names = [n for n in names if n in self.c["params"]]
        return in_use

    def snapshot(self):
        snap = {n: self.read(n) for n in self.names}
        if snap and all(v[0] is None for v in snap.values()):
            raise Halt("Pro-Q 4 cannot be read any more (window closed or Pro Tools restarted)")
        return snap

    def freq_text(self):
        return self.snap.get("Band %d Frequency" % self.band, (None, ""))[1] if self.band else ""

    # -- where things are (rules and measures from the probe, rounds 29-32) ----------------------
    def frame_ok(self):
        frame = self.screen.frame(self.c["win"])
        if frame is None:
            return None, "the Pro-Q 4 window's position cannot be read", "no window"
        size = AS_WINDOW_SIZE if self.c.get("kind") == "audiosuite" else WINDOW_SIZE     # v0.7: + the Render bar
        if abs(frame[2] - size[0]) > SIZE_TOL or abs(frame[3] - size[1]) > SIZE_TOL:
            return None, ("the Pro-Q 4 window is %.0f x %.0f points, not %.0f x %.0f (Pro-Q 4 at 100 %% size) - its "
                          "dots cannot be found" % (frame[2], frame[3], size[0], size[1])), "window size"
        return frame, "", ""

    def band_values(self, band):
        """(hz, db, shape, shape_text, why): one band's values from accessibility; why = "" when all readable."""
        shape, shape_text = self.read("Band %d Shape" % band)
        hz_text = self.read("Band %d Frequency" % band)[1]
        db_text = self.read("Band %d Gain" % band)[1]
        hz, hz_unit = number_of(hz_text)
        db, db_unit = number_of(db_text)
        if hz is None or hz_unit != "Hz" or hz <= 0:
            return None, None, shape, shape_text, "band %d's Frequency text cannot be read ('%s')" % (band, hz_text)
        if db is None or db_unit != "dB":
            return hz, None, shape, shape_text, "band %d's Gain text cannot be read ('%s')" % (band, db_text)
        return hz, db, shape, shape_text, ""

    def aim_plan(self, band, in_use, t=None):
        """(plan, "", "") with the band's spots to test, in order, or (None, why, short why). v0.9: a spot = where the
        band's dot and Hz value are (window points) for one display range and one box side. Order: the spot that hit last
        time on this band in this window (only if its Gain text is the same), then for the ranges [the one that hit last
        in this window, the guess (display_range), the setting, FINE_SPOT_RANGES] the guessed side (box_side), then the
        other side. A spot off the graph or too close to another dot is skipped (all skipped = the first reason); the same
        place twice (0 dB: every range) is tested once; at most FINE_SPOT_TESTS spots. v0.9.3: a READ Display Range comes
        first (both sides), the list above after it; the memory only when it hit at the range read now; a band past the
        read range = refused (no dot drawn)."""
        if not 1 <= band <= MAX_BAND:
            return None, "there is no band %d" % band, "no band"
        used = self.read("Band %d Used" % band)[0]
        if used is None:
            return None, "band %d's Used cannot be read" % band, "unreadable"
        if used == 0:
            return None, "band %d is not in use" % band, "band unused"
        hz, db, shape, shape_text, why = self.band_values(band)
        if shape is None or shape not in (BELL, NOTCH):
            return None, "band %d is not a Bell or a Notch (Shape %s%s) - only their dot heights are known" % (
                band, "unreadable" if shape is None else "%.0f" % shape,
                (" '%s'" % shape_text) if shape_text else ""), "not a Bell"
        notch = shape == NOTCH                   # v0.9.22 (user): a Notch's dot sits on the 0 dB line - its Hz value is
        if notch and hz is not None:             # where a Bell's is at 0 dB; its Gain plays no part (unread is fine)
            db, why = 0.0, ""
        if why:
            return None, why, "unreadable"
        guess, shift, why = self.display_range(in_use, t)    # v0.7.1: 12 dB put the AudioSuite dots 2.5 x higher (round 43)
        if why:
            return None, why, "unreadable"
        if self.shown is not None and not drawn(db, self.shown):         # v0.9.3: Pro-Q 4 does not draw this dot (v0.9.6:
            self.past = (band, db)                                       # a cut down to line 258); v0.9.4: the banner
            return None, ("band %d is at %+.2f dB, past the %d dB range Pro-Q 4 shows (its %s) - its dot is not drawn; "
                          "%s" % (band, db, self.shown, RANGE_PARAM, range_key_hint(self.shown, db))), "past the range"
        others = []
        for b in in_use:
            if b == band:
                continue
            ohz, odb, oshape, _, owhy = self.band_values(b)
            if ohz is None:
                return None, "%s - cannot check that it is clear of band %d" % (owhy, band), "unreadable"
            others.append((b, ohz, odb, oshape))
        gain_text = NOTCH_GAIN if notch else self.read("Band %d Gain" % band)[1]   # v0.9.22: its memory holds
        order = []
        mem = self.app.fine_spots.get((self.win, band))
        if mem is not None and mem[2] == gain_text and (self.shown is None or mem[0] == self.shown):
            order.append((mem[0], mem[1], "remembered"))
        first = (self.shown,) if self.shown is not None else ()     # v0.9.3: the read range first, the others last
        for rng in first + (self.app.fine_ranges.get(self.win), guess, self.setting) + tuple(FINE_SPOT_RANGES):
            if rng is None:
                continue
            side = box_side(db, rng, shift)
            for s in (side, "below" if side == "above" else "above"):
                order.append((rng, s, "guessed" if s == side else "other side"))
        spots, skipped, seen = [], [], set()
        for rng, side, src in order:
            if (rng, side) in seen:
                continue
            seen.add((rng, side))
            sp, why, short = self.spot_at(band, hz, db, rng, side, shift, others)
            if sp is None:
                skipped.append(("%d dB %s" % (rng, side), why, short))
                continue
            if any(dist(sp["dot"], o["dot"]) < 1.0 and dist(sp["spot"], o["spot"]) < 1.0 for o in spots):
                continue
            sp["from"] = src
            spots.append(sp)
            if len(spots) >= FINE_SPOT_TESTS:
                break
        if not spots:
            return None, skipped[0][1], skipped[0][2]
        return {"band": band, "hz": hz, "db": db, "gain": gain_text, "spots": spots, "skipped": skipped}, "", ""

    def spot_at(self, band, hz, db, rng, side, shift, others):
        """v0.9: one spot for a display range and a box side: ({"dot", "spot", "side", "range", "label"}, "", ""), or
        (None, why, short why) when the dot or the Hz value is off the graph or too close to another band's dot."""
        dot = dot_xy(hz, db, rng, shift)
        off = HZ_SPOT if side == "above" else HZ_SPOT_BELOW
        spot = (dot[0] + off[0], min(dot[1] + off[1], DOT_Y_0DB + shift[1] + HZ_SPOT_FLOOR_PT))     # v0.9.6: the box stops
        if not GRAPH_X[0] <= dot[0] <= GRAPH_X[1]:
            return None, "band %d's dot (x %.0f) is outside the graph (x %.0f ... %.0f)" % (
                band, dot[0], GRAPH_X[0], GRAPH_X[1]), "dot off graph"
        if not DOT_Y[0] <= dot[1] <= DOT_Y[1]:
            return None, "band %d's dot (y %.0f, %+.2f dB at %d dB) is outside the graph (y %.0f ... %.0f)" % (
                band, dot[1], db, rng, DOT_Y[0], DOT_Y[1]), "dot off graph"
        if not SPOT_MIN_Y <= spot[1] <= DOT_Y[1]:
            return None, ("the Hz value %s band %d's dot would be at y %.0f (%d dB), outside the graph (y %.0f ... %.0f)" %
                          (side, band, spot[1], rng, SPOT_MIN_Y, DOT_Y[1])), "spot off graph"
        for b, ohz, odb, oshape in others:
            ox = dot_xy(ohz, 0.0, rng, shift)[0]
            if oshape == NOTCH or (odb is not None and oshape == BELL):          # v0.9.22: a Notch's dot = 0 dB
                o = dot_xy(ohz, 0.0 if oshape == NOTCH else odb, rng, shift)
                for p, what in ((dot, "dot"), (spot, "Hz value")):
                    if dist(o, p) < DOT_CLEAR_PT:
                        return None, "band %d's dot (%.0f, %.0f) is too close to band %d's %s (%.0f, %.0f)" % (
                            b, o[0], o[1], band, what, p[0], p[1]), "dots too close"
            elif min(abs(ox - dot[0]), abs(ox - spot[0])) < DOT_CLEAR_PT:
                return None, ("band %d (not a Bell or a Notch: its dot height is not known) is too close in frequency to band %d "
                              "(x %.0f vs %.0f)" % (b, band, ox, dot[0])), "dots too close"
        return {"dot": dot, "spot": spot, "side": side, "range": rng, "label": "%d dB %s" % (rng, side)}, "", ""

    def window_key(self):
        """v0.9: the window the spot memory is for: ("insert", track, insert letter) or ("as", the AudioSuite entry)."""
        if self.c.get("kind") == "audiosuite":
            return ("as", self.app.param_entries)
        return ("insert", self.c.get("track"), self.c.get("letter"))

    def read_range(self):
        """v0.9.3: (range, text) - Pro-Q 4's view range as its AX parameter RANGE_PARAM shows it ('30 dB'; session 47);
        range None when it cannot be read or is not one of DB_RANGES (text = what was read, "" = nothing). v0.9.4: by
        range_of() (the Range key reads with it too)."""
        text = self.read(RANGE_PARAM)[1]
        return range_of(text), text

    def range_note(self):
        """v0.9.3: one log line on where this hold's range came from."""
        if self.shown is not None:
            return "range %d dB read from Pro-Q 4 ('%s', its %s) - its spots first, the other ranges last" % (
                self.shown, self.shown_text, RANGE_PARAM)
        return "Pro-Q 4's %s cannot be read (%s) - the range is guessed as in v0.9.2 (line %d = %d dB)" % (
            RANGE_PARAM, ("'%s'" % self.shown_text) if self.shown_text else "nothing read",
            80 if self.c.get("kind") == "audiosuite" else 79, self.setting)

    def display_range(self, in_use, t=None):
        """v0.7.1: (dB range, dot shift, why) for this window: DB_RANGE_AUDIOSUITE / DB_RANGE_INSERT, widened when a
        band in use with a gain shape (Bell, shelves, Flat Tilt) is past it - Pro-Q 4 widens its display then.
        v0.9.3: Pro-Q 4's own Display Range first (read_range): read = that range, as it is (Pro-Q 4 does NOT widen by
        itself - round 48); only when it cannot be read the guess above."""
        audiosuite = self.c.get("kind") == "audiosuite"
        setting = DB_RANGE_AUDIOSUITE if audiosuite else DB_RANGE_INSERT
        self.setting = setting
        self.shown, self.shown_text = self.read_range()          # v0.9.3: what Pro-Q 4 itself shows - no guess, no widening
        if self.shown is not None:
            return self.shown, (AS_DOT_SHIFT if audiosuite else (0.0, 0.0)), ""
        top, who, signed = 0.0, None, 0.0
        for b in in_use:
            _, db, shape, _, _ = self.band_values(b)
            if shape is None or db is None:
                if shape is None or shape in GAIN_SHAPES:
                    return None, None, "band %d's Shape or Gain cannot be read - the display range is not known" % b
                continue
            if shape in GAIN_SHAPES and abs(db) > top:
                top, who, signed = abs(db), b, db
        rng = range_for(setting, top)
        if rng != setting and self.said_range != (rng, who):
            self.said_range = (rng, who)
            self.app.say("FINE: band %d is at %+.2f dB, past the %s window's %d dB range (line %d) - aiming as if Pro-Q 4 "
                         "shows %d dB (it widens by itself)" % (who, signed, "AudioSuite" if audiosuite else "insert",
                                                               setting, 80 if audiosuite else 79, rng), t)
        return rng, (AS_DOT_SHIFT if audiosuite else (0.0, 0.0)), ""

    def is_proq(self, kind, info, frame):
        """(True / False / None, text): is the hit-test answer the Pro-Q 4 window? None = cannot tell."""
        if kind != "found":
            return None, info
        win, pid, title = info
        same = ((not title or PLUGIN_MATCH.lower() in title.lower()) and
                (pid is None or self.ax.pid is None or pid == self.ax.pid) and
                self.screen.frame(win) == frame)
        if same:
            return True, ""
        return False, "another window is there (\"%s\") - not the Pro-Q 4 window" % (title or "?")

    def proq_at(self, frame, rel):
        """(True, "") when the Pro-Q 4 window is under the window point rel; else (False, why) - strict."""
        kind, info = self.screen.window_under(frame[0] + rel[0], frame[1] + rel[1])
        same, why = self.is_proq(kind, info, frame)
        if same is True:
            return True, ""
        return False, why if same is False else "cannot tell which window is there (%s)" % info

    # -- the pointer ----------------------------------------------------------------------------
    def put(self, p, t):
        """ONE pointer move. Before it: the pointer is still where the app last put it and no button is down (else a
        move would fight your hand, or drag). It must arrive within POINTER_SETTLE_S (checked by arrived())."""
        if self.last_put is not None and dist(self.mouse.pointer(), self.last_put) > MOVED_PT:
            at = self.mouse.pointer()
            raise PointerTaken("the pointer moved (%.0f, %.0f -> %.0f, %.0f)" % (
                self.last_put[0], self.last_put[1], at[0], at[1]))
        if self.mouse.hands()[0] is not False:
            raise PointerTaken("a mouse button is down (or cannot be read)")
        self.mouse.move(p[0], p[1])
        self.last_put = (float(p[0]), float(p[1]))
        self.arrive = (self.last_put, t + POINTER_SETTLE_S)

    def arrived(self, t):
        if self.arrive is None:
            return True
        p, deadline = self.arrive
        at = self.mouse.pointer()
        if dist(at, p) <= MOVED_PT:
            self.arrive = None
            return True
        if t >= deadline:
            raise PointerTaken("the pointer did not stay where the app put it (%.0f, %.0f; it is at %.0f, %.0f) - you "
                               "moved the mouse, or macOS did not let the app move it" % (p[0], p[1], at[0], at[1]))
        return False

    def guard_cheap(self):
        """Every tick while the pointer is the app's: still where it was put, no button down (Quartz only, cheap)."""
        if self.last_put is None or self.arrive is not None:
            return
        at = self.mouse.pointer()
        if dist(at, self.last_put) > MOVED_PT:
            raise PointerTaken("the pointer moved (%.0f, %.0f -> %.0f, %.0f)" % (
                self.last_put[0], self.last_put[1], at[0], at[1]))
        if self.mouse.hands()[0]:
            raise PointerTaken("a mouse button is down")

    def guard_full(self):
        """Before every scroll: the cheap guard + the window has not moved, Pro Tools is in front, and the window under
        the Hz value is the Pro-Q 4 window."""
        self.guard_cheap()
        if self.arrive is not None:
            raise Halt("the pointer has not arrived on the Hz value")
        if self.app.param_entries != self.entry or self.app.cur_band() != self.band:
            raise Halt("the console is no longer on band %d of the same Pro-Q 4 window" % self.band)
        if self.screen.frame(self.c["win"]) != self.frame:
            raise Halt("the Pro-Q 4 window moved or changed size")
        front = self.screen.front()
        if front is not True:
            raise Halt("Pro Tools is not the front app" if front is False else
                       "cannot tell whether Pro Tools is the front app")
        kind, info = self.screen.window_under(self.spot[0], self.spot[1])
        same, why = self.is_proq(kind, info, self.frame)
        if same is False:
            raise Halt(why.replace("another window is there", "another window is over the Hz value"))
        if same is None and not self.said_hit:
            self.said_hit = True
            self.app.say("FINE NOTE: %s - only the Pro-Q 4 window's frame is checked." % info, self.app.clock())

    # -- the steps --------------------------------------------------------------------------------
    def tick(self, t):
        try:
            getattr(self, "step_" + self.state)(t)
        except PointerTaken as exc:
            self.stop(t, str(exc), "taken")
        except BadChange as exc:
            self.stop(t, str(exc), "undo")
            self.undo = exc
        except Halt as exc:
            if self.last_put is None and self.state in ("wait", "still"):
                self.refuse(str(exc), "unreadable", t)
            else:
                self.stop(t, str(exc), "stopped")
        except Exception as exc:              # never leave the pointer to chance: stop, nothing more scrolled
            self.app.say("APP ERROR in Fine: %r\n%s" % (exc, traceback.format_exc()), t)
            if self.last_put is None and self.state in ("wait", "still"):
                self.refuse("app error %r" % exc, "app error", t)
            else:
                self.stop(t, "app error %r - tell me this line" % exc, "stopped")

    def step_wait(self, t):
        app = self.app
        kind, head, detail = app.status(t)
        if kind != "ready" or app.travel or app.pending_new is not None or app.fix is not None or not app.ax_quiet():
            if t - self.t0 >= FINE_WAIT_READY_S:
                self.refuse("the console was not ready within %g s (%s)" % (FINE_WAIT_READY_S, head), "not ready", t)
            return
        c = app.ax_target(t)
        if c is None:
            self.refuse("AX cannot read the Pro-Q 4 window (%s)" % (app.ax_note or "?"), "no AX", t)
            return
        if c.get("windows", 1) != 1:
            self.refuse("%d Pro-Q 4 windows are open - open only ONE for Fine on the Hz value" % c.get("windows"),
                        "2+ windows", t)
            return
        self.c = c
        self.band = app.cur_band()
        self.entry = app.param_entries
        self.win = self.window_key()
        in_use = self.choose_names()
        frame, why, short = self.frame_ok()
        if frame is None:
            self.refuse(why, short, t)
            return
        plan, why, short = self.aim_plan(self.band, in_use, t)
        if plan is None:
            self.refuse(why, short, t)
            return
        self.home = self.mouse.pointer()
        self.state, self.due = "still", t + FINE_STILL_S

    def step_still(self, t):
        if t < self.due:
            return
        if dist(self.mouse.pointer(), self.home) > STILL_PT:
            self.refuse("the mouse was moving when Fine went down - the pointer was not moved", "mouse moving", t)
            return
        button, key = self.mouse.hands()
        if button is None:
            self.refuse("whether a mouse button is down cannot be read (a pointer move with a button down would be a "
                        "drag)", "button unknown", t)
            return
        if button:
            self.refuse("a mouse button is down", "button down", t)
            return
        if key:
            self.refuse("a Mac key (Command, Shift, Option or Control) is held", "Mac key held", t)
            return
        front = self.screen.front()
        if front is not True:
            self.refuse("Pro Tools is not the front app" if front is False else
                        "cannot tell whether Pro Tools is the front app", "PT not in front", t)
            return
        frame, why, short = self.frame_ok()           # again: the window may have moved meanwhile
        if frame is None:
            self.refuse(why, short, t)
            return
        in_use = self.choose_names()
        plan, why, short = self.aim_plan(self.band, in_use, t)
        if plan is None:
            self.refuse(why, short, t)
            return
        first = plan["spots"][0]
        for rel, what in ((first["dot"], "the dot"), (first["spot"], "the Hz value")):
            good, why = self.proq_at(frame, rel)
            if not good:
                self.refuse("at %s: %s" % (what, why), "covered", t)
                return
        self.frame, self.plan = frame, plan
        self.spots, self.k = plan["spots"], 0
        self.before = self.snapshot()
        self.snap = self.before
        self.start_text = self.freq_text()
        self.aim_at(first, self.home, t)
        rest = ", ".join(s["label"] for s in self.spots[1:])
        self.app.say("FINE: aiming at band %d's Hz value (%s %+.2f dB; dot %.0f, %.0f, Hz value %.0f, %.0f in the "
                     "window, box %s the dot; range %d dB). Spot 1 of %d%s%s. The pointer goes back when you let go of "
                     "Fine. To stop at once: move the mouse." % (
                         self.band, self.start_text, plan["db"], first["dot"][0], first["dot"][1], first["spot"][0],
                         first["spot"][1], first["side"], first["range"], len(self.spots),
                         " (it hit last time)" if first["from"] == "remembered" else "",
                         ("; then " + rest) if rest else ""), t)
        self.app.say("FINE SPOT: " + self.range_note(), t, show=False)     # v0.9.3
        for label, why, _ in plan["skipped"]:
            self.app.say("FINE SPOT: skipped %s - %s" % (label, why), t, show=False)

    def aim_at(self, sp, start, t):
        """v0.9: the pointer's way to a spot: AIM_PATH_STEPS moves from start to its dot (hover), then ONE onto its Hz
        value (step_hover); its screen points kept in self.dot / self.spot."""
        frame = self.frame
        self.dot = (frame[0] + sp["dot"][0], frame[1] + sp["dot"][1])
        self.spot = (frame[0] + sp["spot"][0], frame[1] + sp["spot"][1])
        n = max(1, int(AIM_PATH_STEPS))
        h = start
        self.path = [(h[0] + (self.dot[0] - h[0]) * i / n, h[1] + (self.dot[1] - h[1]) * i / n) for i in range(1, n + 1)]
        self.state, self.due = "path", t

    def step_path(self, t):
        if not self.arrived(t):
            return
        if self.path:
            if t >= self.due:
                self.put(self.path.pop(0), t)
                self.due = t + AIM_STEP_S
            return
        self.state, self.due = "hover", t + HOVER_WAIT_S

    def step_hover(self, t):
        self.guard_cheap()
        if t < self.due:
            return
        self.put(self.spot, t)                         # ONE move from the dot onto the Hz value
        self.state = "jump"

    def step_jump(self, t):
        if self.arrived(t):
            self.state, self.due = "box", t + BOX_WAIT_S

    def step_box(self, t):
        self.guard_cheap()
        if t < self.due:
            return
        last, now_snap = self.snap, self.snapshot()      # v0.9: vs the latest snapshot (a re-aim follows tests / undos)
        late_slope = self.slope_t is not None and t - self.slope_t <= FINE_SLOPE_GRACE_S
        during = [n for n in self.names if last.get(n) != now_snap.get(n) and
                  last.get(n, (None,))[0] is not None and now_snap.get(n, (None,))[0] is not None and
                  not (late_slope and n == "Band %d Slope" % self.band)]
        if during:
            raise Halt("%s changed while the pointer moved ('%s' -> '%s')" % (
                during[0], last[during[0]][1] or last[during[0]][0], now_snap[during[0]][1] or now_snap[during[0]][0]))
        self.snap = now_snap
        self.state = "on"
        if not self.tried:                    # v0.9.2: the first spot of the hold (a revisit of spot 1 is not)
            self.app.say("FINE: on band %d's Hz value (%s) after %d ms - knob 2 scrolls now" % (
                self.band, self.freq_text(), ms(t - self.t0)), t)
        else:
            self.app.say("FINE SPOT: on spot %d of %d (%s) after %d ms - the next scroll tests it" % (
                self.k + 1, len(self.spots), self.spots[self.k]["label"], ms(t - self.t0)), t, show=False)
        self.step_on(t)

    def step_on(self, t):
        self.guard_cheap()
        if self.inflight is not None:
            if t < self.inflight["due"]:
                return
            self.check_inflight()
            if self.state != "on":                # v0.9: a spot's test missed: the next spot / its undo / stopped
                return
        if self.release:
            self.finish(t)
            return
        if self.slope_pending:
            self.send_slope(t)
            return
        if self.pending:
            self.fire(t)

    def send_slope(self, t):
        """D8: knob 4's Slope goes out over HUI only between scroll checks; the next scroll waits for it."""
        units, self.slope_pending = self.slope_pending, 0
        self.app.slope_out(units, t)          # v0.7: HUI knob 4, or AX steps in AudioSuite mode
        self.slope_t = t
        self.slope_sent += abs(units)
        self.resnap = True

    def resnap_check(self):
        """After Slope: only this band's Slope (and a late Frequency) may have changed; that is the new snapshot."""
        after = self.snapshot()
        ok = ("Band %d Slope" % self.band, "Band %d Frequency" % self.band)
        bad = [n for n in self.names if n not in ok and after.get(n, (None,))[0] is not None and
               self.snap.get(n, (None,))[0] is not None and after.get(n) != self.snap.get(n)]
        if bad:
            raise Halt("%s changed while Slope was turned - nothing more is scrolled" % bad[0])
        self.snap = after
        self.resnap = False

    def add_slope(self, units, t):
        if self.state != "on" or self.release:
            return False
        self.slope_pending = max(-2 * MAX_UNITS_PER_REPORT, min(2 * MAX_UNITS_PER_REPORT, self.slope_pending + units))
        if self.inflight is None:
            self.tick(t)
        return True

    def fire(self, t):
        if self.app.slope_busy():             # v0.7 AudioSuite mode: Slope's AX steps first (settle from their end)
            self.slope_t = t
            return
        if self.slope_t is not None and t < self.slope_t + FINE_SLOPE_SETTLE_S:
            return
        self.guard_full()
        if self.resnap:
            self.resnap_check()
        if not self.found:                    # v0.9: the first scroll on a spot = its test, the click's way
            px = min(FINE_SPOT_PX, abs(self.pending)) * (1 if self.pending > 0 else -1)
            self.pending -= px
            self.mouse.scroll(px, self.spot)
            self.scrolls += 1
            self.px_sent += abs(px)
            self.inflight = {"px": px, "before": self.snap, "due": t + FINE_SPOT_WAIT_S, "undo": False, "test": True}
            self.inflight["retest"], self.retest = self.retest, False      # v0.9.2: the test after a wake scroll
            return
        px = max(-FINE_MAX_PX_PER_SCROLL, min(FINE_MAX_PX_PER_SCROLL, self.pending))
        self.pending -= px
        self.mouse.scroll(px, self.spot)
        self.scrolls += 1
        self.px_sent += abs(px)
        self.inflight = {"px": px, "before": self.snap, "due": t + FINE_CHECK_S, "undo": False}

    def check_inflight(self):
        inf = self.inflight
        self.inflight = None
        after = self.snapshot()
        try:
            pct = self.check_changes(inf["before"], after, inf["px"])
        except BadChange as exc:
            exc.px, exc.before, exc.after = inf["px"], inf["before"], after
            self.snap = after
            self.awake = True                 # v0.9.2: it moved something: Pro-Q 4 takes small scrolls
            if inf.get("test") and exc.kind == "other":     # v0.9: not the Hz value: undo, then the next spot
                self.spot_undo(exc)
                return
            raise
        self.snap = after
        if inf.get("test"):
            if pct == 0.0:
                self.pending += inf["px"]     # the click did not reach the Frequency: it waits for the next spot
                if FINE_WAKE_PX > 0 and not self.awake and not inf.get("retest"):     # v0.9.2: asleep? ONE wake
                    self.wake_start(self.app.clock())
                    return
                self.next_spot(self.app.clock(), "nothing moved" + (", also after a %d px wake scroll" % FINE_WAKE_PX
                                                                    if inf.get("retest") else ""))
                return
            self.spot_hit(self.app.clock(), "after" if inf.get("retest") else "")
        elif pct == 0.0:
            self.no_move += 1
            self.unseen += abs(inf["px"])
            if self.no_move >= FINE_NO_MOVE_STOP:
                raise Halt("%d scrolls in a row moved nothing (is the pointer on the Hz value? Frequency at its end?)" %
                           self.no_move)
        else:
            self.no_move = 0
            self.unseen = 0
        self.app.say("FINE SCROLL %+d px: %s (%+.3f %%)" % (inf["px"], self.freq_text(), pct), self.app.clock(),
                     show=False)

    def check_changes(self, before, after, px):
        """Only this band's Frequency may change, by at most FINE_MAX_PCT_PER_PX per pixel, the way scrolled.
        Returns its % change (0.0 = none)."""
        changed = []
        for n in self.names:
            a, b = before.get(n), after.get(n)
            if b is None or b[0] is None or a is None or a[0] is None:
                continue                  # unreadable for a moment: not a change
            if a != b:
                changed.append((n, a, b))
        bad = [(n, a, b) for n, a, b in changed if n != "Band %d Frequency" % self.band]
        if self.slope_t is not None and self.app.clock() - self.slope_t <= FINE_SLOPE_GRACE_S:
            bad = [x for x in bad if x[0] != "Band %d Slope" % self.band]    # knob 4's Slope (D8), late
        if bad:
            n, a, b = bad[0]
            exc = BadChange("%s changed: '%s' -> '%s' - only band %d's Frequency may change%s" % (
                n, a[1] or a[0], b[1] or b[0], self.band, (" (and %d more)" % (len(bad) - 1)) if len(bad) > 1 else ""))
            exc.kind, exc.what = "other", "%s moved" % n
            raise exc
        if not changed:
            return 0.0
        name = "Band %d Frequency" % self.band
        pct = pct_between(before[name][1], after[name][1])
        if pct is None:
            return 0.0
        pixels = abs(px) + self.unseen
        if abs(pct) > FINE_MAX_PCT_PER_PX * pixels:
            exc = BadChange("one scroll of %+d px moved band %d's Frequency %+.2f %% (expected about %.2f %% per pixel)" %
                            (px, self.band, pct, FINE_PCT_PER_PX))
            exc.kind, exc.what = "freq", "Frequency moved too far"
            raise exc
        if self.unseen == 0 and pct * px < 0:
            exc = BadChange("a scroll of %+d px moved band %d's Frequency the wrong way (%+.3f %%)" % (px, self.band, pct))
            exc.kind, exc.what = "freq", "Frequency moved the wrong way"
            raise exc
        return pct

    # -- v0.9: the spot hunt ---------------------------------------------------------------------------
    def spot_hit(self, t, woke=""):
        """A spot's test moved this band's Frequency (as a scroll should): found - remembered for this band in this
        window (with the Gain text) and the range for this window; the scrolls go on as in v0.8.2. v0.9.2: woke = "by"
        (the wake scroll moved it) / "after" (the test after a wake scroll that moved nothing) / "" (the line keeps its
        form up to ")" - the round-48 runner reads it)."""
        sp = self.spots[self.k]
        self.found = True
        self.tried.append("%s: HIT%s" % (sp["label"], (" %s the wake scroll" % woke) if woke else ""))
        notch = (self.plan or {}).get("gain") == NOTCH_GAIN                 # v0.9.22: a Notch's Gain moves no dot
        self.app.fine_spots[(self.win, self.band)] = (sp["range"], sp["side"], NOTCH_GAIN if notch else self.snap.get(
            "Band %d Gain" % self.band, (None, ""))[1])
        self.app.fine_ranges[self.win] = sp["range"]
        self.app.say("FINE SPOT: hit on spot %d of %d (%s%s)%s - band %d's Hz value at %.0f, %.0f in the window (dot "
                     "%.0f, %.0f, box %s the dot, range %d dB); remembered for this band in this window" % (
                         self.k + 1, len(self.spots), sp["label"], ", it hit last time" if sp["from"] == "remembered"
                         else "", (" %s the wake scroll (Pro-Q 4 was asleep)" % woke) if woke else "", self.band,
                         sp["spot"][0], sp["spot"][1], sp["dot"][0], sp["dot"][1], sp["side"], sp["range"]), t)

    def spot_undo(self, exc):
        """A spot's test moved another parameter (kind "other"): ONE opposite scroll at the same spot (state back =
        step_undo), then the next spot if everything is back."""
        exc.hunt = True
        self.undo = exc
        self.state = "back"
        self.app.say("FINE SPOT: spot %d of %d (%s) is not the Hz value - %s; ONE opposite scroll undoes it" % (
            self.k + 1, len(self.spots), self.spots[self.k]["label"], exc), self.app.clock(), show=False)

    def next_spot(self, t, what):
        """The spot just tested is not the Hz value (what = what its test did): aim at the next spot - or stop when every
        spot was tested; let go meanwhile = done. A remembered spot that missed is forgotten. v0.9.2: a spot that moved
        nothing while Pro-Q 4 was not known to be awake (unproven) is tested ONCE more as soon as a scroll of the hold has
        moved something - before the spots not tested yet (test 51.4: the wake scroll on band 1's Hz value did not wake
        it, a later one on empty graph did)."""
        old = self.k
        sp = self.spots[old]
        self.tried.append("%s: %s" % (sp["label"], what))
        if not self.awake and what.startswith("nothing moved"):
            self.unproven.append(old)
        if sp["from"] == "remembered":
            self.app.fine_spots.pop((self.win, self.band), None)
        if self.release:
            self.finish(t)
            return
        again = self.awake and bool(self.unproven)
        if again:
            self.k = self.unproven.pop(0)
        else:
            self.k = self.ahead
            self.ahead += 1
        if self.k >= len(self.spots):
            self.stop(t, "the Hz value was not found - %d spot%s tested (%s)" % (
                len(self.tried), "" if len(self.tried) == 1 else "s", "; ".join(self.tried)), "stopped",
                "Hz value not found")
            return
        nxt = self.spots[self.k]
        for rel, where in ((nxt["dot"], "the dot"), (nxt["spot"], "the Hz value")):
            good, why = self.proq_at(self.frame, rel)
            if not good:
                self.stop(t, "spot %d (%s): at %s: %s" % (self.k + 1, nxt["label"], where, why), "stopped")
                return
        self.app.say("FINE SPOT: spot %d (%s) %s - aiming at spot %d of %d (%s)%s" % (
            old + 1, sp["label"], what, self.k + 1, len(self.spots), nxt["label"],
            " once more (Pro-Q 4 is awake now)" if again else ""), t, show=False)
        self.aim_at(nxt, self.last_put, t)

    # -- v0.9.2: the wake scroll ------------------------------------------------------------------------
    def wake_start(self, t):
        """A spot's 1 px test moved nothing and no scroll of this hold has moved anything yet: Pro-Q 4 may be asleep
        (after a pick in its range menu it drops every single scroll under ~13 px; ONE of 15-20 px moves the Frequency
        and wakes it - rounds 50.1 / 50.3; a 20 px pair 50 ms apart did NOT wake it - test 51.1). ONE wake scroll of
        FINE_WAKE_PX on the same spot, AWAY from the nearer end of the Frequency range (AX value under / over half of
        AX_MAX: its way back is never cut short at an end), read FINE_SPOT_WAIT_S later (wake_check)."""
        sp = self.spots[self.k]
        at = self.snap.get("Band %d Frequency" % self.band, (None, ""))[0]
        px = FINE_WAKE_PX if at is None or at < AX_MAX / 2.0 else -FINE_WAKE_PX
        self.wake = {"px": px, "phase": "out", "before": self.snap, "due": t}
        self.state = "wake"
        self.app.say("FINE SPOT: spot %d of %d (%s): the 1 px test moved nothing - ONE wake scroll of %+d px there "
                     "(Pro-Q 4 may be asleep: after a pick in its range menu it drops single scrolls under ~13 px)" % (
                         self.k + 1, len(self.spots), sp["label"], px), t, show=False)

    def step_wake(self, t):
        w = self.wake
        if w["phase"] == "out":
            if self.release:                  # let go before the wake scroll went out: nothing is sent
                self.wake = None
                self.tried.append("%s: nothing moved" % self.spots[self.k]["label"])
                self.finish(t)
                return
            self.guard_full()
            self.mouse.scroll(w["px"], self.spot)
            self.wakes += 1
            w["phase"], w["due"] = "check", t + FINE_SPOT_WAIT_S
            return
        if t < w["due"]:
            return
        if w["phase"] == "check":
            self.wake_check(t)
        else:
            self.wake_done(t)

    def wake_check(self, t):
        """Read after the wake scroll: this band's Frequency moved (the right way, not too far) = Pro-Q 4 was asleep and
        this IS the Hz value: the same back (wake_back); nothing moved = the 1 px test once more here (retest: hit =
        found, nothing = the next spot); another parameter moved = ONE opposite scroll (spot_undo), then the next spot;
        the Frequency too far / the wrong way = stopped + undo."""
        w = self.wake
        after = self.snapshot()
        try:
            pct = self.check_changes(w["before"], after, w["px"])
        except BadChange as exc:
            exc.px, exc.before, exc.after = w["px"], w["before"], after
            self.snap, self.wake, self.awake = after, None, True
            if exc.kind == "other":
                exc.wake = True
                exc.what += " by the wake scroll"
                self.spot_undo(exc)
                return
            raise
        self.snap = after
        if pct == 0.0:                        # test 51.3: it can wake Pro-Q 4 without moving anything itself
            self.wake = None
            self.state, self.retest = "on", True
            self.app.say("FINE SPOT: the wake scroll moved nothing - the 1 px test once more on spot %d (%s)" % (
                self.k + 1, self.spots[self.k]["label"]), t, show=False)
            return
        self.awake = True
        name = "Band %d Frequency" % self.band
        self.app.say("FINE SPOT: the wake scroll moved band %d's Frequency '%s' -> '%s' (%+.2f %%) - Pro-Q 4 was asleep "
                     "and this is the Hz value; the same back (%+d px)" % (
                         self.band, w["before"][name][1], after[name][1], pct, -w["px"]), t, show=False)
        if self.wake_back(t):
            w["phase"], w["due"] = "back", t + FINE_SPOT_WAIT_S

    def wake_back(self, t):
        """The wake scroll's way back (its change must not stay) - sent only when the pointer, the window and Pro Tools
        are as for it (guard_full, as an undo); else stopped with the Undo arrow hint. True = sent."""
        w = self.wake
        try:
            self.guard_full()
        except Halt as g:
            self.wake = None
            self.stop(t, "the wake scroll's way back (%+d px) was NOT sent - %s; band %d's Frequency may be about %.1f %% "
                      "off: use the Undo arrow at the top of Pro-Q 4's window" % (
                          -w["px"], g, self.band, FINE_PCT_PER_PX * abs(w["px"])),
                      "taken" if isinstance(g, PointerTaken) else "stopped", "wake scroll not back")
            return False
        self.mouse.scroll(-w["px"], self.spot)
        self.backs += 1
        return True

    def wake_done(self, t):
        """Read after the way back: everything Fine watches as before the wake scroll (this band's Frequency within
        FINE_WAKE_BACK_PCT) = found (spot_hit) - the click goes on at 1 px; anything else = stopped."""
        w, self.wake = self.wake, None
        before, after = w["before"], self.snapshot()
        name = "Band %d Frequency" % self.band
        off = [n for n in self.names if after.get(n, (None,))[0] is not None and before.get(n, (None,))[0] is not None
               and after.get(n) != before.get(n)]
        pct = pct_between(before.get(name, (None, ""))[1], after.get(name, (None, ""))[1]) if name in off else 0.0
        bad = [n for n in off if n != name]
        if pct is None or abs(pct) > FINE_WAKE_BACK_PCT:
            bad.insert(0, name)
        self.snap = after
        if bad:
            self.stop(t, "the wake scroll's way back did not put everything back: %s - use the Undo arrow at the top of "
                      "Pro-Q 4's window" % "; ".join("%s '%s' (was '%s')" % (
                          n, after[n][1] or after[n][0], before[n][1] or before[n][0]) for n in bad), "stopped",
                      "wake scroll not back")
            return
        self.app.say("FINE SPOT: wake scroll back - band %d's Frequency '%s'%s" % (
            self.band, after.get(name, (None, ""))[1], (" (%+.3f %% - within %g %%)" % (pct, FINE_WAKE_BACK_PCT))
            if pct else " (as before)"), t, show=False)
        self.state = "on"                     # the next tick's step_on sends the waiting clicks
        self.spot_hit(t, "by")

    def step_back(self, t):
        """v0.9: the undo of a spot's test (spot_undo) - the same ONE opposite scroll as step_undo, then the next spot."""
        self.step_undo(t)

    def step_undo(self, t):
        exc = self.undo
        if self.inflight is None:
            try:
                self.guard_full()
            except Halt as g:
                self.app.say("UNDO: not sent - %s. Use the Undo arrow at the top of Pro-Q 4's window." % g, t)
                self.undo = None
                if exc.hunt:
                    self.stop(t, "spot %d: %s - the undo scroll was not sent (%s)" % (self.k + 1, exc.what, g),
                              "taken" if isinstance(g, PointerTaken) else "stopped")
                    return
                self.state = "stopped" if not isinstance(g, PointerTaken) else "taken"
                self.after_stop(t)
                return
            self.mouse.scroll(-exc.px, self.spot)
            self.scrolls += 1
            self.inflight = {"px": -exc.px, "before": exc.after, "due": t + FINE_CHECK_S, "undo": True}
            return
        if t < self.inflight["due"]:
            return
        self.inflight = None
        self.undo = None
        if not exc.hunt:
            self.state = "stopped"
        try:
            back = self.snapshot()
        except Halt as h:
            self.app.say("UNDO: ONE opposite scroll sent, but %s." % h, t)
            if exc.hunt:
                self.stop(t, "spot %d: %s - %s" % (self.k + 1, exc.what, h), "stopped")
                return
            self.after_stop(t)
            return
        moved = [n for n in self.names if exc.before.get(n) != exc.after.get(n)]
        wrong = [n for n in self.names if back.get(n, (None, ""))[0] is not None and
                 exc.before.get(n, (None, ""))[0] is not None and back.get(n) != exc.before.get(n)]
        what = ", ".join("%s '%s'" % (n, exc.before[n][1] or exc.before[n][0]) for n in moved if n in exc.before)
        if not wrong:
            self.app.say("UNDO: ONE opposite scroll sent - everything is back as before that scroll (%s)." % (
                what or "nothing had changed"), t)
        else:
            self.app.say("UNDO: ONE opposite scroll sent, but NOT everything is back: %s. Use the Undo arrow at the top "
                         "of Pro-Q 4's window." % "; ".join("%s '%s' (was '%s')" % (
                             n, back[n][1] or back[n][0], exc.before[n][1] or exc.before[n][0]) for n in wrong), t)
        self.snap = back
        if exc.hunt and not wrong:            # v0.9: all back - the click waits for the next spot
            self.pending += 0 if exc.wake else exc.px      # v0.9.2: a wake scroll's undo: the click was kept already
            self.next_spot(t, exc.what + ", undone")
            return
        if exc.hunt:
            self.stop(t, "spot %d: %s - and the undo did not put everything back" % (self.k + 1, exc.what), "stopped")
            return
        self.after_stop(t)

    def step_stopped(self, t):
        if self.release:
            self.finish(t)

    def step_taken(self, t):
        if self.release:
            self.finish(t)

    def step_refused(self, t):
        pass

    def step_done(self, t):
        pass

    # -- ends -------------------------------------------------------------------------------------
    def add(self, px, t):
        """Knob-2 clicks while Fine is held (pixels, + = up). Waiting pixels are capped (stop when you stop)."""
        if self.state in ("stopped", "taken", "undo", "done", "refused") or self.release:
            return False
        room = FINE_PENDING_MAX_PX - abs(self.pending + px)
        if room < 0:
            self.dropped += -room
            px += room if px > 0 else -room
        self.pending += px
        if self.state == "on" and self.inflight is None:
            self.tick(t)
        return True

    def refuse(self, why, short, t):
        """Before the pointer moved: this Fine hold works as in v0.3 (1 HUI unit per click)."""
        self.state = "refused"
        self.why, self.short = why, short
        self.app.fine_refused(self, t)

    def stop(self, t, why, kind, short=None):
        self.why = why
        self.short = short or {"taken": "you moved the mouse", "undo": "something else moved - undone"}.get(kind, why[:48])
        self.state = kind
        self.pending = 0
        self.slope_pending = 0
        self.inflight = None
        self.app.say("FINE STOPPED: %s - nothing more is scrolled; %s." % (
            why, "the pointer is left where it is (you have the mouse)" if kind == "taken" else
            ("ONE opposite scroll undoes it, then " if kind == "undo" else "") + "the pointer goes back when you let go "
            "of Fine"), t)
        if kind != "undo":
            self.after_stop(t)

    def after_stop(self, t):
        if self.release:
            self.finish(t)

    def let_go(self, t):
        """Fine let go: an AX check under way finishes first (and an undo); then the pointer goes back."""
        self.release = True
        self.pending = 0
        self.slope_pending = 0
        if self.state in ("wait", "still"):
            self.state = "done"
            self.app.fine_done(self, t)
        elif self.state in ("path", "hover", "jump", "box", "stopped", "taken"):
            self.finish(t)
        elif self.state == "on" and self.inflight is None:
            self.finish(t)

    def restore(self, t):
        """Pointer back to where it was - only if the app moved it AND it is still where the app put it AND no button
        is down (a move with a button down would be a drag)."""
        if self.home is None or self.mouse.moves == self.moves0:
            return "not moved"
        at = self.mouse.pointer()
        if self.last_put is None or dist(at, self.last_put) > MOVED_PT:
            return "left where it is (%.0f, %.0f) - you have the mouse" % at
        if self.mouse.hands()[0] is not False:
            return "left where it is (%.0f, %.0f) - a mouse button may be down (moving it now would drag)" % at
        self.mouse.move(self.home[0], self.home[1])
        self.last_put = self.home
        return "back where it was (%.0f, %.0f)" % self.home

    def finish(self, t):
        if self.state == "done":
            return
        where = "left where it is - you have the mouse" if self.state == "taken" else self.restore(t)
        pct = pct_between(self.start_text, self.freq_text())
        hunt = ""
        if self.tried and not self.found and not self.why:      # v0.9: let go before a spot's test hit
            hunt = " - let go before the Hz value was found (%d spot%s tested: %s)" % (
                len(self.tried), "" if len(self.tried) == 1 else "s", "; ".join(self.tried))
        self.app.say("FINE off: band %s - %d scroll%s (%d px)%s%s, Frequency '%s' -> '%s'%s%s; pointer %s." % (
            self.band, self.scrolls, "" if self.scrolls == 1 else "s", self.px_sent,
            (" + %d wake scroll%s of %d px (%d scrolled back)" % (self.wakes, "" if self.wakes == 1 else "s",
                                                                  FINE_WAKE_PX, self.backs)) if self.wakes else "",
            (", %d px dropped (clicks came faster than the checks)" % self.dropped) if self.dropped else "",
            self.start_text, self.freq_text(), (" (%+.3f %%)" % pct) if pct is not None else "",
            ((" - STOPPED: %s" % self.why) if self.why else "") + hunt + ((", Slope %d units over HUI" % self.slope_sent)
                                                                          if self.slope_sent else ""), where), t)
        self.app.event("band %s Frequency" % self.band, t, key=("val", self.band, "Frequency"), before=self.start_text,
                       after=self.freq_text())
        if self.why:
            self.app.event("Fine STOPPED: %s" % (self.why.split(" (")[0] if self.short == "Hz value not found"
                                                 else self.why), t)      # v0.9: the spot list stays in the log
        self.state = "done"
        self.app.fine_done(self, t)

    def quit(self, t):
        """At quit: nothing more is scrolled; the pointer goes back if it can."""
        if self.state in ("done", "refused"):
            return
        if self.state == "wake" and self.wake["phase"] == "check":    # v0.9.2: the wake scroll's change must not stay
            self.wake_back(t)
        self.inflight = None
        self.release = True
        self.finish(t)

    # -- for the strip and the status ------------------------------------------------------------
    def label(self):
        return {"wait": "aiming", "still": "aiming", "path": "aiming", "hover": "aiming", "jump": "aiming",
                "box": "aiming", "back": "aiming", "wake": "aiming", "on": "on Hz", "undo": "stopped",
                "stopped": "stopped", "taken": "stopped"}.get(self.state, "")

    def stopped(self):
        return self.state in ("undo", "stopped", "taken")


# ---- v0.9.25: EQ presets (key 2) - a new band set by AX + HUI, its Hz TYPED (sfs_type_probe.py, tests 76-78) ----------
class PresetRun:
    """One preset of PRESETS on a NEW band (the user, session 68: "Why is it possible to scroll with a mouse but not enter
    values in the app?" -> "Typing"). App.tick() runs it every ~10 ms; nothing here sleeps but the double-click's own
    three gaps (PRESET_CLICK_GAP_S - the probe's tested events). Insert windows only: Slope and Q go by HUI units.
    add (Used + Enabled up by AX, the Bands picker's way; the console travels to the band) -> shape (AX steps until
    Pro-Q 4's text) -> knobs (Slope + Q together: HUI units on knob 4 / 3, polled by AX, to the exact AX value - an AX
    step moves them 5 units and Slope is continuous, round 35b; Pro-Q 4's number within PRESET_NEAR_PCT counts, else one
    HUI unit toward it - test 79: Q 1.000 sits between two AX units) -> place (the band's DOT: x from its Frequency, y the 0 dB
    line - cuts at Q 1.000 sit on it, test 76; on the graph and DOT_CLEAR_PT clear of every other band's x, else AX steps
    of this band's Frequency toward the preset's Hz) -> still (the pointer resting PRESET_STILL_S since its last move -
    watched from the start, so usually no wait; session 69) -> path (pointer moves to the dot) -> hover
    -> ONE double-click on the dot -> field (Pro-Q 4 read: nothing may have changed - a miss on empty graph would ADD a
    band) -> keys (the digits, Return) -> read (only this band's Frequency changed, to the preset's Hz) -> done; the
    pointer goes back where it was (only if it is where the app put it and no button is down). The mouse moved, a
    button or a Mac key held, Pro Tools or the Pro-Q 4 window not in front, the window moved = stop at once: nothing more
    is clicked or typed (after the double-click and before Return the text says "press Esc in Pro-Q 4")."""

    STAGES = {"add": "adding the band", "adding": "adding the band", "travel": "the console goes to the band",
              "shape": "Shape", "knobs": "Slope / Q (HUI)", "place": "finding the dot",
              "still": "typing the Hz", "path": "typing the Hz", "hover": "typing the Hz", "field": "typing the Hz",
              "keys": "typing the Hz", "read": "reading it back"}

    def __init__(self, app, k, band, vals, c, frame, source, t):
        self.app = app
        self.mouse = app.mouse
        self.screen = app.screen
        self.ax = app.ax
        self.k = k
        self.title, self.shape, self.hz, self.slope, self.q, self.want = PRESETS[k]
        self.band = band
        self.vals = vals
        self.c = c
        self.frame = frame
        self.source = source
        self.t0 = self.t_wait = self.due = t
        self.state = "add"
        self.done_parts = []          # what is set so far ("band 1 added", "Shape 'Low Cut'", ...)
        self.ax_steps = 0
        self.shape_steps = 0
        self.hui_units = 0
        self.hui_msgs = 0
        # Slope / Q (step_knobs): knob, goal (AX), want (text); sent_from = the AX value before this round's units (None =
        # none sent); nearing = its one HUI unit toward the preset's number sent (test 79: AX 360 = '1.005'); got = the text
        self.knobs = [{"name": name, "knob": knob, "goal": table[want], "want": want, "rounds": 0, "sent_from": None,
                       "nearing": False, "done": False, "got": None}
                      for name, knob, table, want in (("Slope", 3, PRESET_SLOPES, self.slope), ("Q", 2, PRESET_QS, self.q))]
        self.sent_t = None            # when this round's units went out (None = no round in flight)
        self.polled = None            # the reads of the last poll (the round ends when two polls read the same)
        self.got = {}                 # "Slope" / "Q": Pro-Q 4's text when it was set (the nearest: e.g. '1.001')
        self.hz_seen = None           # after Return: the band's Frequency text of the last poll
        self.nudges = 0
        self.home = None              # the pointer before the app moved it (screen points)
        self.rest = None              # (point, since): where the pointer rests and since when (rest_watch)
        self.at = None                # where the app last put it
        self.landing = None           # (point, deadline) while that move has not arrived
        self.way = []                 # pointer moves still to go
        self.dot = None               # the band's dot (screen points)
        self.names = []
        self.before = {}
        self.keys = []
        self.typed = ""
        self.clicked = False          # the double-click went out
        self.entered = False          # ... and Return
        self.why = self.short = None
        self.ok = False
        self.note = ""

    # -- reading Pro-Q 4 ----------------------------------------------------------------------------------------
    def read(self, name):
        el = self.c["params"].get(name)
        if el is None:
            return None, ""
        return self.ax.number(el), self.ax.text(el, "AXValueDescription")

    def choose_names(self):
        """What the double-click and the typing may not change: "Used" of all 24 bands, WATCH of every band in use,
        GLOBAL_WATCH (as Fine's check)."""
        names = ["Band %d Used" % b for b in range(1, MAX_BAND + 1)]
        for b in range(1, MAX_BAND + 1):
            used = self.read(names[b - 1])[0]
            if used is None or used != 0:
                names += ["Band %d %s" % (b, n) for n in WATCH]
        return [n for n in names + list(GLOBAL_WATCH) if n in self.c["params"]]

    def snapshot(self):
        snap = dict((n, self.read(n)) for n in self.names)
        if snap and all(v[0] is None for v in snap.values()):
            raise Halt("Pro-Q 4 cannot be read any more - its window closed, or Pro Tools restarted")
        return snap

    @staticmethod
    def changes(before, after):
        return [n for n in after if after[n][0] is not None and before.get(n, (None,))[0] is not None and
                after[n] != before[n]]

    def hz_of(self, band):
        hz, unit = number_of(self.read("Band %d Frequency" % band)[1])
        return hz if hz is not None and unit == "Hz" and hz > 0 else None

    # -- the pointer (only from "still" on) ------------------------------------------------------------------------
    def move_to(self, p, t):
        if self.at is not None and dist(self.mouse.pointer(), self.at) > MOVED_PT:
            raise PointerTaken("you moved the mouse while the pointer went to band %d's dot" % self.band)
        if self.mouse.hands()[0] is not False:
            raise PointerTaken("no pointer move - a mouse button is held, or that cannot be read (it would drag)")
        self.mouse.move(p[0], p[1])
        self.at = (float(p[0]), float(p[1]))
        self.landing = (self.at, t + POINTER_SETTLE_S)

    def landed(self, t):
        if self.landing is None:
            return True
        p, until = self.landing
        if dist(self.mouse.pointer(), p) <= MOVED_PT:
            self.landing = None
            return True
        if t >= until:
            raise PointerTaken("the pointer is not where FabPL put it - you moved the mouse, or macOS did not let FabPL "
                               "move it")
        return False

    def watch_hands(self):
        """Every tick while the pointer is the app's: where the app put it, no mouse button held."""
        if self.at is None or self.landing is not None:
            return
        here = self.mouse.pointer()
        if dist(here, self.at) > MOVED_PT:
            raise PointerTaken("you moved the mouse (the pointer is at %.0f, %.0f; FabPL put it at %.0f, %.0f)" % (
                here[0], here[1], self.at[0], self.at[1]))
        if self.mouse.hands()[0]:
            raise PointerTaken("a mouse button went down")

    def hands_free(self):
        """Before a click or a key: no mouse button and no Mac key held (readable)."""
        button, key = self.mouse.hands()
        if button is not False:
            raise PointerTaken("a mouse button is held, or that cannot be read")
        if key is not False:
            raise Halt("a Mac key (Command, Shift, Option or Control) is held, or that cannot be read")

    def in_front(self):
        """Pro Tools in front, the Pro-Q 4 window its focused window (as in tests 77-78: its title bar clicked)."""
        front = self.screen.front()
        if front is not True:
            raise Halt("Pro Tools is not in front any more" if front is False else "cannot tell whether Pro Tools is in "
                       "front")
        focused = self.ax.focused_title()
        if PLUGIN_MATCH.lower() not in focused.lower() or not focused.lower().startswith("plug"):
            raise Halt("the Pro-Q 4 window is not Pro Tools' focused window ('%s') - click its title bar" % focused)

    def proq_under(self, p):
        """(True, "") when the screen point p is on the Pro-Q 4 window (title, Pro Tools' pid, the same frame); a window
        that cannot be told = NOT (a click must be sure)."""
        kind, info = self.screen.window_under(p[0], p[1])
        if kind != "found":
            return False, "cannot tell which window is there (%s)" % info
        win, pid, title = info
        if title and PLUGIN_MATCH.lower() not in title.lower():
            return False, "another window is over it (\"%s\")" % title
        if pid is not None and self.ax.pid is not None and pid != self.ax.pid:
            return False, "another app's window is over it"
        if self.screen.frame(win) != self.frame:
            return False, "another window is over it (not the Pro-Q 4 window's frame)"
        return True, ""

    def restore(self):
        if self.home is None or self.at is None:
            return "not moved"
        here = self.mouse.pointer()
        if dist(here, self.at) > MOVED_PT:
            return "left where it is (%.0f, %.0f) - you have the mouse" % here
        button = self.mouse.hands()[0]
        if button is not False:
            return "left where it is (%.0f, %.0f) - a mouse button may be held (a move would drag)" % here
        self.mouse.move(self.home[0], self.home[1])
        self.at = self.home
        return "back where it was (%.0f, %.0f)" % self.home

    def rest_watch(self, t):
        """Every tick before "still": the pointer watched from the preset's start (session 69, the user: faster). The
        rest PRESET_STILL_S counts from its last move (more than STILL_PT), so a run with the hand off the mouse goes from
        "place" straight on to the pointer's way - no extra wait."""
        here = self.mouse.pointer()
        if self.rest is None or dist(here, self.rest[0]) > STILL_PT:
            self.rest = (here, t)

    # -- the steps ---------------------------------------------------------------------------------------------
    RESTING = ("add", "adding", "travel", "shape", "knobs", "place")    # the stages that watch the pointer's rest

    def tick(self, t):
        try:
            if self.state in self.RESTING:
                self.rest_watch(t)
            getattr(self, "step_" + self.state)(t)
        except PointerTaken as exc:
            self.stop(t, str(exc), "taken")
        except Halt as exc:
            self.stop(t, str(exc), "stopped")
        except Exception as exc:              # never leave the pointer or a click to chance: stop, nothing more
            self.app.say("APP ERROR in preset %s: %r\n%s" % (self.title, exc, traceback.format_exc()), t)
            self.stop(t, "app error %r - tell me this line" % exc, "stopped")

    def step_add(self, t):
        app = self.app
        app.new_band(self.vals, app.cur_target_band(), "preset %s" % self.title, t, band=self.band)
        self.state, self.t_wait = "adding", t
        self.step_adding(t)

    def step_adding(self, t):
        if self.app.pending_new is not None:
            return                            # (check_new: Used 1 within NEW_BAND_CONFIRM_S, else "did NOT add")
        used = self.read("Band %d Used" % self.band)[0]
        if used is None or used < 1:
            raise Halt("Pro-Q 4 did not add band %d (its Used reads %s)" % (self.band, "?" if used is None else
                                                                            "%g" % used))
        self.done_parts.append("band %d added" % self.band)
        self.state, self.t_wait = "travel", t
        self.step_travel(t)

    def step_travel(self, t):
        app = self.app
        if app.travel_failed:
            raise Halt("the console's band change to band %d stopped (%s)" % (self.band, app.travel_failed))
        if app.on_band(self.band) and app.status(t)[0] == "ready":
            self.state, self.due = "shape", t
            return
        if t - self.t_wait >= PRESET_TRAVEL_S:
            raise Halt("the console did not reach band %d within %g s (%s)" % (self.band, PRESET_TRAVEL_S,
                                                                               app.status(t)[1]))

    def step_shape(self, t):
        name = "Band %d Shape" % self.band
        v, text = self.read(name)
        if v is None:
            raise Halt("%s cannot be read" % name)
        if text.strip() == self.shape:
            self.done_parts.append("Shape '%s'" % self.shape)
            self.state, self.due = "knobs", t
            return
        goal = PRESET_SHAPES[self.shape]
        if v == goal:
            raise Halt("%s reads '%s' at %g, not '%s'" % (name, text, v, self.shape))
        if self.shape_steps >= PRESET_STEPS_MAX:
            raise Halt("%s reads '%s' after %d AX steps, not '%s'" % (name, text, self.shape_steps, self.shape))
        el = self.c["params"].get(name)
        stepped = self.ax.step(el, "AXIncrement" if goal > v else "AXDecrement")
        self.shape_steps += 1
        self.ax_steps += 1
        if not stepped or self.ax.number(el) == v:
            raise Halt("Pro Tools did not take an AX step on %s ('%s')" % (name, text))

    def knob_parts(self):
        """What the knobs set so far, Slope before Q (for DONE and for a stop's "Done before the stop")."""
        return ["%s '%s'" % (k["name"], k["got"]) for k in self.knobs if k["done"]]

    def step_knobs(self, t):
        """Slope and Q by HUI units on plug-in knobs 4 / 3 (1 unit = 1 AX unit for 1-20 steps a message, measured) to their
        exact AX values - BOTH in one round (session 69, the user: faster). After a round both are read every
        PRESET_POLL_S: the round is over when each knob sent to has moved and reads the same twice in a row, or
        PRESET_HUI_WAIT_S after it. A knob that moved nothing or the wrong way, or PRESET_HUI_ROUNDS rounds = stop. On its
        AX value Pro-Q 4's number within PRESET_NEAR_PCT counts, else ONE HUI unit toward it (near_unit)."""
        app = self.app
        if t < self.due:
            return
        left = [k for k in self.knobs if not k["done"]]
        if app.suite is not None or app.travel or not app.on_band(self.band) or app.status(t)[0] != "ready":
            raise Halt("the console left band %d (%s) - its %s was not set" % (
                self.band, app.status(t)[1], " / ".join(k["name"] for k in left)))
        reads = {}
        for k in left:
            full = "Band %d %s" % (self.band, k["name"])
            reads[k["name"]] = self.read(full)
            if reads[k["name"]][0] is None:
                raise Halt("%s cannot be read" % full)
        if self.sent_t is not None:
            waiting = [k for k in left if k["sent_from"] is not None and reads[k["name"]][0] == k["sent_from"]]
            steady, self.polled = reads == self.polled, reads
            if (waiting or not steady) and t - self.sent_t < PRESET_HUI_WAIT_S:
                self.due = t + PRESET_POLL_S
                return
        sends = []
        for k in left:
            full = "Band %d %s" % (self.band, k["name"])
            v, text = reads[k["name"]]
            last, goal, want = k["sent_from"], k["goal"], k["want"]
            if last is not None and not k["nearing"] and (v == last or abs(goal - v) > abs(goal - last)):
                raise Halt("%s %s over HUI (AX %g -> %g, '%s') - is the console on band %d?" % (
                    full, "did not move" if v == last else "moved the wrong way", last, v, text, self.band))
            if v == goal or k["nearing"]:
                off = off_pct(text, want)
                if text.strip() == want or (off is not None and off <= PRESET_NEAR_PCT):
                    k["done"], k["got"] = True, text.strip()
                    self.got[k["name"]] = text.strip()
                    continue
                if k["nearing"] or off is None:
                    raise Halt("%s reads '%s' at AX %g, not '%s'%s" % (full, text, v, want, (
                        " - also after one HUI unit toward it" if k["nearing"] else "")))
                sends.append((k, self.near_unit(t, k, full, text, off)))
                continue
            if k["rounds"] >= PRESET_HUI_ROUNDS:
                raise Halt("%s reads '%s' (AX %g, not %d) after %d HUI rounds" % (full, text, v, goal, k["rounds"]))
            sends.append((k, int(max(-PRESET_UNITS_MAX, min(PRESET_UNITS_MAX, round(goal - v))))))
            k["rounds"] += 1
        for k in self.knobs:
            k["sent_from"] = None
        if not sends:
            self.done_parts += self.knob_parts()
            self.state, self.due, self.sent_t = "place", t, None
            return
        for k, units in sends:
            k["sent_from"] = reads[k["name"]][0]
            self.hui_msgs += app.send_knob(k["knob"], units)
            self.hui_units += abs(units)
        self.sent_t, self.polled = t, None
        self.due = t + PRESET_POLL_S

    def near_unit(self, t, k, full, text, off):
        """The goal's AX value, but Pro-Q 4's number more than PRESET_NEAR_PCT off (test 79): AX reads whole units, the value
        sits between them - Q 1.000 exactly HALFWAY (Q = 0.025 x 1600^(AX / 719): 359.5 = 1.000, 360 = 1.005, 359 = 0.995;
        as Gain's 0 dB between 359 and 360, round 21) - and a HUI unit keeps that fraction. So ONE HUI unit toward the
        preset's number (returned), read again; the user chose the nearest Q (session 69), not a second double-click."""
        units = -1 if number_of(text)[0] > number_of(k["want"])[0] else 1
        self.app.say("PRESET %s: %s reads '%s', %.2f %% off '%s' (between two AX units) - one HUI unit %s" % (
            self.title, full, text.strip(), off, k["want"], "down" if units < 0 else "up"), t)
        k["nearing"] = True
        return units

    def step_place(self, t):
        hz = self.hz_of(self.band)
        if hz is None:
            raise Halt("band %d's Frequency text cannot be read ('%s')" % (self.band, self.read(
                "Band %d Frequency" % self.band)[1]))
        if abs(hz / float(self.hz) - 1.0) * 100.0 <= PRESET_HZ_TOL_PCT:
            self.finish(t, "its Frequency already read '%s' - nothing typed" % self.read(
                "Band %d Frequency" % self.band)[1])
            return
        x = DOT_X_1K + DOT_X_PER_DECADE * math.log10(hz / 1000.0)
        why = ""
        if not GRAPH_X[0] <= x <= GRAPH_X[1]:
            why = "off the graph (x %.0f, the graph %.0f ... %.0f)" % (x, GRAPH_X[0], GRAPH_X[1])
        else:
            for b in range(1, MAX_BAND + 1):
                used = self.read("Band %d Used" % b)[0]
                if b == self.band or used == 0:
                    continue
                ohz = self.hz_of(b)
                if ohz is None:
                    raise Halt("band %d's Frequency cannot be read - cannot tell that band %d's dot is clear of it" % (
                        b, self.band))
                ox = DOT_X_1K + DOT_X_PER_DECADE * math.log10(ohz / 1000.0)
                if abs(ox - x) < DOT_CLEAR_PT:
                    why = "too close to band %d's dot (x %.0f and %.0f)" % (b, ox, x)
                    break
        if why:
            if self.nudges >= PRESET_NUDGES_MAX:
                raise Halt("band %d's dot is %s after %d AX steps of its Frequency - the Hz was NOT typed" % (
                    self.band, why, self.nudges))
            el = self.c["params"].get("Band %d Frequency" % self.band)
            if not self.ax.step(el, "AXIncrement" if self.hz > hz else "AXDecrement"):
                raise Halt("Pro Tools refused an AX step on band %d's Frequency" % self.band)
            self.nudges += 1
            self.ax_steps += 1
            self.app.say("PRESET %s: band %d's dot is %s - one AX step of its Frequency toward %d Hz (%d of at most %d)" % (
                self.title, self.band, why, self.hz, self.nudges, PRESET_NUDGES_MAX), t, show=False)
            return
        frame = self.screen.frame(self.c["win"])
        if frame is None or abs(frame[2] - WINDOW_SIZE[0]) > SIZE_TOL or abs(frame[3] - WINDOW_SIZE[1]) > SIZE_TOL:
            raise Halt("the Pro-Q 4 window's frame cannot be read, or it is not at 100 %% size (%s)" % (frame,))
        self.frame = frame
        self.dot = (frame[0] + x, frame[1] + DOT_Y_0DB)
        self.in_front()
        good, why = self.proq_under(self.dot)
        if not good:
            raise Halt("at band %d's dot: %s" % (self.band, why))
        self.home = self.mouse.pointer()
        self.state, self.due = "still", self.rest[1] + PRESET_STILL_S

    def step_still(self, t):
        if t < self.due:
            return
        if dist(self.home, self.mouse.pointer()) > STILL_PT:
            raise Halt("the mouse was moving - the pointer was not moved; the Hz was NOT typed")
        self.hands_free()
        self.in_front()
        n = max(1, int(AIM_PATH_STEPS))
        h, d = self.home, self.dot
        self.way = [(h[0] + (d[0] - h[0]) * i / n, h[1] + (d[1] - h[1]) * i / n) for i in range(1, n + 1)]
        self.state, self.due = "path", t

    def step_path(self, t):
        self.watch_hands()
        if not self.landed(t):
            return
        if self.way:
            if t >= self.due:
                self.move_to(self.way.pop(0), t)
                self.due = t + AIM_STEP_S
            return
        self.state, self.due = "hover", t + PRESET_HOVER_S

    def step_hover(self, t):
        self.watch_hands()
        if t < self.due:
            return
        self.in_front()
        moved = self.screen.frame(self.c["win"]) != self.frame
        if moved:
            raise Halt("the Pro-Q 4 window moved or changed size")
        good, why = self.proq_under(self.dot)
        if not good:
            raise Halt("at band %d's dot: %s" % (self.band, why))
        self.hands_free()
        self.names = self.choose_names()
        self.before = self.snapshot()
        self.app.say("PRESET %s: double-click on band %d's dot (%.0f, %.0f in the window; '%s')" % (
            self.title, self.band, self.dot[0] - self.frame[0], self.dot[1] - self.frame[1],
            self.before.get("Band %d Frequency" % self.band, (None, "?"))[1]), t, show=False)
        self.clicked = True
        self.mouse.double_click(self.dot[0], self.dot[1])
        self.state, self.due = "field", self.app.clock() + PRESET_FIELD_WAIT_S

    def step_field(self, t):
        self.watch_hands()
        if t < self.due:
            return
        self.in_front()
        self.hands_free()
        moved = self.changes(self.before, self.snapshot())
        if moved:
            added = [param_band(n)[0] for n in moved if n.endswith(" Used")]
            if added:
                raise Halt("Pro-Q 4 added band %s - the double-click missed band %d's dot; nothing typed. Remove it: the "
                           "Undo arrow at the top of Pro-Q 4's window" % (", ".join(str(b) for b in added), self.band))
            raise Halt("the double-click changed %s in Pro-Q 4 - nothing typed; the Undo arrow at the top of Pro-Q 4's "
                       "window undoes it" % ", ".join(moved[:3]))
        self.typed = "%d" % self.hz
        self.keys = [(PRESET_KEYCODES[ch], ch) for ch in self.typed] + [(PRESET_RETURN_KEY, "\r")]
        self.state, self.due = "keys", t

    def step_keys(self, t):
        self.watch_hands()
        if t < self.due:
            return
        self.in_front()
        self.hands_free()
        code, ch = self.keys.pop(0)
        self.mouse.key(code, ch)
        if self.keys:
            self.due = t + PRESET_KEY_GAP_S
            return
        self.entered = True
        self.state, self.due, self.t_wait = "read", t + PRESET_POLL_S, t

    def step_read(self, t):
        """Read back as soon as the band's Frequency changed and reads the same twice in a row (polled every
        PRESET_POLL_S - session 69, the user: faster), at the latest PRESET_READ_WAIT_S after Return."""
        if t < self.due:
            return
        name = "Band %d Frequency" % self.band
        hz_text = self.read(name)[1]
        settled = hz_text != self.before.get(name, (None, None))[1] and hz_text == self.hz_seen
        self.hz_seen = hz_text
        if not settled and t - self.t_wait < PRESET_READ_WAIT_S:
            self.due = t + PRESET_POLL_S
            return
        after = self.snapshot()
        moved = self.changes(self.before, after)
        others = [n for n in moved if n != name]
        if others:
            raise Halt("Pro-Q 4 changed something else: %s - Edit > Undo in Pro-Q 4 (the Undo arrow at the top of its "
                       "window)" % "; ".join("%s '%s' -> '%s'" % (n, self.before[n][1], after[n][1]) for n in others[:3]))
        if name not in moved:
            raise Halt("band %d's Frequency did not change ('%s') - Pro-Q 4's field did not open? The keys may have gone to "
                       "Pro Tools (Return = back to the session start): look at the Edit window" % (
                           self.band, after.get(name, (None, "?"))[1]))
        hz, unit = number_of(after[name][1])
        if hz is None or unit != "Hz" or abs(hz / float(self.hz) - 1.0) * 100.0 > PRESET_HZ_TOL_PCT:
            raise Halt("typed %s, but band %d's Frequency reads '%s'" % (self.typed, self.band, after[name][1]))
        self.finish(t, "typed %s: '%s'" % (self.typed, after[name][1]))

    def step_done(self, t):
        pass

    # -- ends -----------------------------------------------------------------------------------------------------
    def finish(self, t, note):
        where = self.restore()
        self.ok, self.note = True, note
        self.state = "done"
        self.app.say("PRESET %s DONE: band %d = %s, %s Hz (%s), %s, Q %s - %d AX step(s), %d HUI unit(s) in %d message(s), "
                     "%d click event(s), %d key(s), %d ms; pointer %s." % (
                         self.title, self.band, self.shape, self.hz, note, self.got.get("Slope", self.slope),
                         self.got.get("Q", self.q), self.ax_steps,
                         self.hui_units, self.hui_msgs, 4 if self.clicked else 0, len(self.typed) + 1 if self.entered
                         else 0, ms(t - self.t0), where), t)
        self.app.preset_done(self, t)

    def stop(self, t, why, kind):
        if self.state == "done":
            return
        esc = self.clicked and not self.entered
        self.why = why + (" - press Esc in Pro-Q 4 (its Hz field may be open)" if esc else "")
        self.short = "you moved the mouse" if kind == "taken" else why.split(" - ")[0][:60]
        where = "left where it is - you have the mouse" if kind == "taken" else self.restore()
        parts = self.done_parts + (self.knob_parts() if self.state == "knobs" else [])
        stage, self.state = self.STAGES.get(self.state, self.state), "done"
        self.app.say("PRESET %s STOPPED (%s, %s): %s. Done before the stop: %s; pointer %s." % (
            self.title, stage, kind, self.why, ", ".join(parts) or "nothing", where), t)
        self.app.preset_done(self, t)

    def quit(self, t):
        """At quit: nothing more is clicked or typed; the pointer goes back if it can."""
        self.stop(t, "FabPL quits", "stopped")

    def banner(self):
        """The strip while it runs (amber): (head, detail, "preset")."""
        return ("Preset %s - band %d" % (self.title, self.band), "%s ... - move the mouse = stop" % self.STAGES.get(
            self.state, self.state), "preset")


class KnobState:
    def __init__(self, n):
        self.n = n
        self.last_t = None
        self.last_dir = None


class App:
    def __init__(self, sender, clock, log, front_app=None, ax=None, mouse=None, screen=None, stepper=None):
        self.sender = sender
        self.clock = clock
        self.log = log
        self.front_app = front_app
        self.hui = Hui(sender.send)
        self.link = None              # v0.8: the LinkConn (PORTS "link"; run() sets it) - for the status lines
        self.link_lost = None         # ... the link went away: why (None = connected, or own ports)
        self.link_back = False        # v0.8.2: the link came back during this run (its memory is fresh)
        self.beside = ""              # v0.8.2: "SoundFlow (...) runs beside this app" (the start rule; run() sets it)
        self.sd_missing = None        # v0.9.22: (head, detail) while there is no Stream Deck + (DeckKeeper sets it)
        self.beside_said = False      # ... the window line is put in once, at the first Ready (else it scrolls off)
        self.knobs = [KnobState(n) for n in range(1, KNOBS + 1)]
        self.keys_down = [False] * KEYS
        self.travel = None
        self.travel_failed = None
        self.run_dir = None           # Pro Tools' current run of page messages, as the app counts it
        self.run_msgs = 0
        self.run_used = 0
        self.last_scroll = -1e9
        self.fix = None               # an INSERT/PARAM press waiting for the light: {"t", "auto"}
        self.fix_failed_row1 = None   # set when an automatic press did not take (no second press for that screen)
        self.state = None
        self.ignoring = None          # reason knob turns are ignored right now (one log line per reason)
        self.front_cache = (-1e9, True)
        self.redraw_all = False
        self.reconnects = 0
        self.travels = collections.deque(maxlen=12)
        self.counts = collections.Counter()
        self.fine = False             # the Fine key is held
        self.alt_held = False         # the app holds Pro Tools' HUI ALT/FINE switch
        self.alt_due = False          # ... and should, once no band change / INSERT/PARAM press is under way
        self.f5_on = False            # the app pressed F5 for Fine (knobs in "fixed" mode) and must press it again
        self.ax = ax if USE_AX else None
        self.ax_later = None          # v0.9.16: run() sets it when AX was not allowed at start - ax_recheck() asks again
        self.ax_recheck_due = None    # ... next time to ask (AX_RECHECK_S, line 295)
        self.suite = None             # v0.7: AudioSuite mode {"target", "band", "entry", "problem", "said"} (None = HUI)
        self.suites = 0               # ... its entries so far (each AudioSuite window found = a new AX "entry")
        self.suite_due = -1e9
        self.suite_seen = None        # ... the Pro-Q 4 windows as last logged
        self.suite_band = None        # ... the band last used in AudioSuite mode (back there when it is still in use)
        self.ax_cache = None          # the Pro-Q 4 window the console edits, as AX found it
        self.ax_note = None           # last AX problem / finding logged (one line each)
        self.ax_used = None           # "Band n Used" of bands 1-24 (None = unreadable) ...
        self.ax_used_entry = None     # ... read in this Parameter-mode entry
        self.ax_in_use_said = None
        self.hui_track = None         # track name from the last HUI Insert screen ("Insert 1-4    TR 1") ...
        self.hui_track_fresh = False  # ... v0.9.30: True until a window was found with it (then: that window's track)
        self.hui_entries = 0         # times the console came into Parameter mode (a window switch = a new one)
        self.was_param = False
        self.pending_new = None       # a new band switched on through AX, waiting for "Used" to read 1
        self.twist = None             # the current knob twist (for the AX value before / after, in the log)
        self.test = None              # the Fine test (Terminal key f) while it runs
        self.mouse = mouse            # v0.4 Fine by scrolls: Quartz pointer moves + scrolls (None = not available)
        self.screen = screen          # ... window frames and hit tests (accessibility)
        self.aim = None               # the FineScroll of this Fine hold (None = no Fine, or v0.3's HUI Fine)
        self.fine_note = None         # why this Fine hold is v0.3's HUI Fine (short, for the strip)
        self.fine_past = None         # v0.9.4: this hold refused as past the range: {"band", "db", "shown", "now"} (banner)
        self.range_seen = (None, "")  # ... (Parameter-mode entry, Display Range text) last read - the Range key shows it
        self.fine_ignored = None      # one log line per reason for knob reports ignored while Fine scrolls
        self.fine_spots = {}          # v0.9: (window, band) -> (range, box side, Gain text) of the spot that hit last
        self.fine_ranges = {}         # ... window -> the display range of the last hit there
        # v0.5: modes, the Bands picker, AX steps off the worker
        self.mode = "standard"        # "standard" or "dynamics" (the Mode key)
        self.stepper = stepper if self.ax is not None else None
        if self.stepper is None and self.ax is not None:      # the bench: no thread, pumped from tick()
            self.stepper = AxStepper(self.ax, self.handle, clock, threaded=False)
        self.key_down_action = [None] * KEYS    # what each key's down did (its let-go goes to the same action)
        self.mode_key_t = None        # when the Mode key went down (Fab Q4 after FAB_Q4_HOLD_S)
        self.mode_key_fired = False
        self.picker = None            # the Bands picker while it shows
        self.axv = {}                 # (entry, band, name) -> (value, value text) read through AX
        self.ends = {}                # (entry, band, name, direction) -> the value where a step did not move
        self.ax_read_key = None
        self.ax_read_due = None
        self.audition = None          # Side Chain Audition switched on by the held key: {"band", "el", "name", ...}
        self.ax_ignored = None        # one log line per reason for AX knob clicks / keys not done
        self.qtest = None             # the Pro-Q 4 test (Terminal t) while it runs
        self.events = collections.deque(maxlen=WINDOW_EVENTS)    # v0.6: the window's last events (dicts)
        self.gui_view = None          # v0.6: what the window shows (a tuple the worker replaces; the window only reads it)
        self.gui_next = -1e9
        self.red_said = None          # v0.6: the last red headline put in the events
        self.watch_vals = {}          # v0.6.1: "Band n Name" -> (value, text) as last read for the window
        self.watch_entry = None       # ... in this Parameter-mode entry (a new window = a new baseline, no lines)
        self.watch_due = -1e9
        self.preset = None            # v0.9.25: the PresetRun while a preset is set (key 2's picker)
        self.preset_note = None       # ... a refused / stopped preset: (head, detail, until) for the strip
        self.preset_ignored = None    # ... one log line per SD+ control ignored while a preset runs
        self.term_sd = False          # ... a Terminal SD+ line was used: a missing SD+ no longer blocks (it stands in)

    # -- v0.7: what the AX caches are keyed by / which window they read follows the mode ---------------
    @property
    def param_entries(self):
        """The AX caches' "entry": the HUI console's Parameter-mode entry, or ("as", n) in AudioSuite mode."""
        s = self.__dict__.get("suite")
        return s["entry"] if s is not None else self.hui_entries

    @param_entries.setter
    def param_entries(self, value):
        self.hui_entries = value

    @property
    def ax_cache(self):
        """The Pro-Q 4 window the knobs work on: the console's insert window, or the AudioSuite window (v0.7)."""
        s = self.__dict__.get("suite")
        return s["target"] if s is not None else self.__dict__.get("_hui_cache")

    @ax_cache.setter
    def ax_cache(self, value):
        self._hui_cache = value

    def cur_band(self):
        """v0.7: the band the knobs are on - the HUI page's band, or the app's own band in AudioSuite mode."""
        if self.suite is not None:
            return self.suite["band"]
        return band_of(self.hui.page) if self.hui.page else None

    def cur_target_band(self):
        """The band the knobs are on, or going to (a HUI band change under way)."""
        if self.suite is None and self.travel:
            return band_of(self.travel["target"])
        return self.cur_band()

    def on_band(self, n):
        """The knobs are on band n (and no band change is under way)."""
        if self.suite is not None:
            return self.suite["band"] == n
        return 2 * n - 1 == self.hui.page and not self.travel

    def hui_blocked(self, what):
        """v0.7: True in AudioSuite mode - nothing goes to the HUI console then (it stays on the insert, round 42)."""
        if self.suite is None:
            return False
        self.counts["HUI NOT SENT (AudioSuite mode): " + what] += 1
        return True

    # -- events -------------------------------------------------------------------------
    def handle(self, ev):
        t, kind = ev[0], ev[1]
        if self.qtest is not None and kind in ("dial", "key", "touch"):
            self.pq4_test_stop(t, "the SD+ was used during the test")
        if self.test is not None and kind in ("dial", "key", "touch"):
            self.fine_test_stop(t, "the SD+ was used during the test")
        if kind == "ping":
            text = self.hui.ping(t)
            if text:
                self.log.line(text, True, t)
        elif kind == "midi":
            for show, text in self.hui.handle(ev[2], t):
                self.log.line(text, show, t)
        elif kind == "link":
            self.on_link(ev[2], ev[3], t)
        elif kind == "dial":
            i, name, value = ev[2], ev[3], ev[4]
            if name == "TURN":
                self.on_turn(i, int(value), t)
            elif name == "PUSH":
                self.on_push(i, bool(value), t)
        elif kind == "key":
            self.on_key(ev[2], ev[3], t)
        elif kind == "touch":
            self.on_touch(ev[2], ev[3], t)
        elif kind == "ax":
            self.on_ax(ev[2], t)
        elif kind == "cmd":
            if ev[2] == "status":
                ev[3].put(self.status_lines(t))
            elif ev[2] == "fine test":
                ev[3].put(self.fine_test_start(t))
            elif ev[2] == "pq4 test":
                ev[3].put(self.pq4_test_start(t, ev[4] if len(ev) > 4 else None))
            elif ev[2] == "terminal sd":
                self.terminal_sd_on(t)

    def terminal_sd_on(self, t):
        """v0.9.25 (the SD+ on loan - the presets are tested by Terminal p1 / p2): a Terminal SD+ line (k / n / w / f2 /
        p) was used - from now on a missing Stream Deck + no longer makes FabPL red, so those lines act."""
        if self.term_sd:
            return
        self.term_sd = True
        if self.sd_missing is not None:
            self.say("TERMINAL SD+: no Stream Deck + is plugged in - from now on that no longer blocks; the Terminal SD+ "
                     "lines stand in for it (until FabPL quits)", t)
            self.event("Terminal SD+ stands in for the missing SD+", t)

    def say(self, text, t, show=True):
        self.log.line(text, show, t)

    # -- v0.6: the window (Fabulous Plus Link) ------------------------------------------------------------
    def event(self, text, t, key=None, before=None, after=None):
        """One line for the window's last events. The same thing (key) changed again within EVENT_MERGE_S updates the
        line before (keeping its first value: "band 4 Gain +8.09 dB -> +8.51 dB") instead of adding a line."""
        same = [e for e in self.events if key is not None and e["key"] == key and t - e["t"] <= EVENT_MERGE_S]
        last = same[-1] if same else None
        if last is not None:
            before = last["before"]
            self.events.remove(last)          # updated and moved to the end (the newest line)
            self.events.append(last)
        else:
            last = {"key": key, "before": before}
            self.events.append(last)
        last["t"] = t
        last["clock"] = clock_text()
        last["text"] = text if key is None else "%s %s -> %s" % (
            text, "?" if before in (None, "") else before, "?" if after in (None, "") else after)

    def watch(self, t):
        """v0.6.1: every WATCH_S, Pro-Q 4's values are read on the AX thread ("Used" of all 24 bands + WATCH_NAMES of the
        bands in use); watch_result() turns changes into window lines - also changes made in Pro-Q 4 with the mouse."""
        if self.stepper is None or self.aim is not None or self.fine or self.picker is not None or t < self.watch_due or \
                self.preset is not None:
            return
        self.watch_due = t + WATCH_S
        if self.status(t)[0] != "ready":
            return
        c = self.ax_target(t)
        if c is None:
            return
        same = self.watch_entry == self.param_entries
        used = []
        for b in range(1, MAX_BAND + 1):
            v = self.watch_vals.get("Band %d Used" % b, (None, ""))[0] if same else None
            if v is None and self.ax_used is not None:
                v = self.ax_used[b - 1]
            used.append(v)
        names = ["Band %d Used" % b for b in range(1, MAX_BAND + 1)]
        names += ["Band %d %s" % (b, n) for b in range(1, MAX_BAND + 1) if used[b - 1] != 0 for n in WATCH_NAMES]
        els = dict((n, c["params"][n]) for n in names if c["params"].get(n) is not None)
        if els:
            self.stepper.read(("watch",), els, {"what": "watch", "entry": self.param_entries, "band": None})

    def watch_result(self, vals, entry, t):
        if entry != self.param_entries:
            return
        first = self.watch_entry != entry
        if first:
            self.watch_entry = entry
            self.watch_vals = {}
        order = dict((n, i) for i, n in enumerate(("Used",) + WATCH_NAMES))
        for full in sorted(vals, key=lambda n: (param_band(n)[0] or 0, order.get(param_band(n)[1], 99))):
            v = vals[full]
            old = self.watch_vals.get(full)
            self.watch_vals[full] = v
            if first or old is None or old[0] is None or v[0] is None or old[0] == v[0]:
                continue
            band, name = param_band(full)
            if name == "Used":
                self.event("band %d %s" % (band, "added" if v[0] >= 1 else "removed"), t)
            elif name in WATCH_SWITCHES:
                label, desc = WATCH_SWITCHES[name], v[1] or "%g" % v[0]
                self.event(("band %d: %s" % (band, desc)) if desc.lower().startswith(label.lower()) else
                           "band %d %s: %s" % (band, label, desc), t)
            else:
                self.event("band %d %s" % (band, name), t, key=("val", band, name), before=old[1] or "%g" % old[0],
                           after=v[1] or "%g" % v[0])

    def watch_note(self, full, value, text, entry):
        """A change the app made and already put in a line: the watch must not report it again."""
        if self.watch_entry == entry and entry is not None:
            self.watch_vals[full] = (value, text)

    def port_line(self, t):
        h = self.hui
        if self.link_lost is not None:
            return "The FabPL link is gone - trying again every %d s" % LINK_RETRY_S
        if h.first_ping is None:
            if PORTS == "link":
                return "Connected to the FabPL link - no ping from Pro Tools yet"
            return "\"%s\" ports open - no ping from Pro Tools yet" % PORT_TO_PRO_TOOLS
        if not h.connected(t):
            return "Pro Tools stopped pinging FabPL %d s ago" % int(t - h.last_ping)
        if h.others == 0:
            return "Pro Tools pings FabPL - nothing else yet (%d pings)" % h.pings
        return "Pro Tools talks to FabPL (HUI, row 1)"

    def publish(self, t, force=False):
        """The window's view, at most every GUI_PUBLISH_S: (kind, headline, line 2, port line, event lines)."""
        if not force and t < self.gui_next:
            return
        self.gui_next = t + GUI_PUBLISH_S
        kind, head, detail = self.status(t)
        if kind == "red" and "fab q4" not in KEY_ACTIONS.values() and "mode" in KEY_ACTIONS.values():
            detail = detail.replace("Press Fab Q4", "Hold Mode 1 s (= Fab Q4)").replace(
                "press Fab Q4", "hold Mode 1 s (= Fab Q4)")
        if kind == "ready":
            where = [x for x in (self.hui.plugin, self.hui_track) if x]
            detail = "%s - %s mode" % (", ".join(where) or "Pro-Q 4", "Dynamics" if self.mode == "dynamics" else
                                       "Standard")
        self.gui_view = (kind, head, detail, self.port_line(t),
                         tuple("%s  %s" % (e["clock"], e["text"]) for e in self.events))

    # -- where things stand ----------------------------------------------------------
    def status(self, t):
        """(kind, headline, detail): kind = "ready", "busy" (knobs wait) or "red" (not ready, with the reason)."""
        h = self.hui
        if self.sd_missing is not None and not self.term_sd:   # v0.9.22 (user): no SD+ = red + its text, before all
            return ("red",) + tuple(self.sd_missing)            # else (v0.9.25: not once the Terminal SD+ stands in)
        if self.aim is not None and self.aim.stopped():
            return "red", "Fine stopped", "%s - let go of Fine" % (self.aim.short or "see Terminal")
        if self.suite is not None:
            return self.suite_status()
        if self.link_lost is not None:
            return "red", "FabPL link stopped", "Start the link again, then restart Pro Tools"
        if h.first_ping is None:
            if PORTS == "link":
                return "red", "Pro Tools not connected", "Start Pro Tools AFTER the link - row 1 = " + PORT_TO_PRO_TOOLS
            return "red", "Pro Tools not connected", "Start Pro Tools - MIDI Controllers row 1 = " + PORT_TO_PRO_TOOLS
        if not h.connected(t):
            return "red", "Pro Tools not connected", "No ping for %d s - row 1 changed, or Pro Tools quit" % PING_LOST_S
        if h.others == 0:
            if h.pings >= HINT_AFTER_PINGS:
                return "red", "Pro Tools cannot hear the app", "Setup > MIDI > MIDI Input Devices: tick " + PORT_TO_PRO_TOOLS
            return "busy", "Waiting for Pro Tools", "Pro Tools is starting (pings only so far)"
        rows = h.rows()
        text = (rows[0] + " " + rows[1]).lower()
        for needle, head, detail in RED_TEXTS:
            if needle in text:
                return "red", head, detail
        mode = h.param_mode()
        since = max(x for x in (h.first_ping, h.light_time, h.last_change) if x is not None)
        if mode is not True:
            if self.fix is not None:
                return "busy", "Parameter mode", "INSERT/PARAM pressed"
            if rows[0].startswith("Insert"):
                if self.fix_failed_row1 is not None:
                    return "red", "Not in Parameter mode", "Press Fab Q4"
                if self.held():
                    return "busy", "Insert mode", "let go of Fine (then INSERT/PARAM is pressed)"
                return "busy", "Insert mode", "pressing INSERT/PARAM"
            if "insert switch" in text or "assign an insert" in text:
                return "red", "No Pro-Q 4 in front", "Bring a Pro-Q 4 window to the front"
            if t - since < WAIT_S:
                return "busy", "Waiting for Pro Tools", ""
            return "red", "Not in Parameter mode", "Bring a Pro-Q 4 window to the front, or press Fab Q4"
        if rows[0].startswith("Insert"):
            return "red", "Insert screen, light ON", "Press Fab Q4"
        if h.page is None or h.plugin is None:
            if t - since < WAIT_S:
                return "busy", "Waiting for the page number", ""
            if not (rows[0] + rows[1]).strip():      # v0.5.3: light ON + an empty display = Pro Tools ran before the app
                if PORTS == "link" and self.link_back:  # v0.8.2: the link was started again (round 47.1: no click helps)
                    return "red", "Restart Pro Tools", "FabPL link back - quit Pro Tools, start it again"
                return "red", "Restart Pro Tools", "Pro Tools was running before the %s - quit it, start it again" % (
                    "link" if PORTS == "link" else "app")
            return "red", "Not on a band page", "Press Fab Q4"
        if PLUGIN_MATCH not in h.plugin:
            return "red", "No Pro-Q 4 in front", h.plugin[:40]
        if self.travel_failed:
            return "red", "Band change stopped", self.travel_failed
        if self.pending_new is not None:
            return "busy", "New Band", "adding band %d" % self.pending_new["band"]
        if self.travel:
            return "busy", "Band change", "to band %d" % band_of(self.travel["target"])
        if h.page % 2 == 0 or h.page > MAX_PAGE:
            return "busy", "Not on a band page", "going to the band page"
        return "ready", "Band %d" % band_of(h.page), h.plugin

    def on_link(self, what, text, t):
        """v0.8: the FabPL link went away ("lost") or the app is connected to it again ("back")."""
        if what == "lost":
            self.link_lost = text or "the link closed the connection"
            how = "quit FabPL and open it again: it starts the link" if BUNDLE[0] else LINK_RUN_LINE
            if "restart Pro Tools" in self.link_lost:   # v0.9.14: the link's own quit text already says what to do
                self.log.line("FabPL LINK LOST: %s (to start the link: %s) - this app connects again by itself." % (
                    self.link_lost, how), True, t)
            else:
                self.log.line("FabPL LINK LOST: %s. Pro Tools lost its console. Start the link again (%s), then restart "
                              "Pro Tools - this app connects again by itself." % (self.link_lost, how), True, t)
            self.event("FabPL link lost", t)
        elif what == "back":
            self.link_lost = None
            self.link_back = True
            self.log.line("FabPL link back (%s) - connected again; waiting for Pro Tools through it. If Pro Tools ran all "
                          "along: quit it and start it again - it pings a new link but sends it no display (round 47.1; "
                          "a click on the Pro-Q 4 window does not help)." % (text or "?"), True, t)
            self.event("FabPL link back", t)

    def front_ok(self, t):
        """REQUIRE_PRO_TOOLS_FRONT: is Pro Tools the front app? (read at most every 0.25 s)"""
        if not REQUIRE_PRO_TOOLS_FRONT:
            return True
        at, ok = self.front_cache
        if t - at < 0.25:
            return ok
        name = self.front_app() if self.front_app else None
        if name is None:
            ok = True
            if self.counts["front unreadable"] == 0:
                self.say("(The front app cannot be read - REQUIRE_PRO_TOOLS_FRONT is ignored. macOS: Privacy & "
                         "Security > Accessibility must allow %s.)" % ax_who(), t)      # v0.9.14: was always Terminal
            self.counts["front unreadable"] += 1
        else:
            ok = "pro tools" in name.lower()
        self.front_cache = (t, ok)
        return ok

    def can_act(self, what, t, allow_busy_travel=False):
        """True when the SD+ may send to Pro Tools now; else one log line per reason."""
        kind, head, detail = self.status(t)
        if not self.front_ok(t):
            kind, head, detail = "red", "Pro Tools is not the front app", "REQUIRE_PRO_TOOLS_FRONT is on"
        elif kind == "ready" or (allow_busy_travel and kind == "busy" and self.travel):
            self.ignoring = None
            return True
        reason = "%s: %s" % (head, detail) if detail else head
        self.counts["ignored " + what] += 1
        if self.ignoring != reason:
            self.ignoring = reason
            self.say("%s ignored - %s" % (what, reason), t, show=kind == "red")
        return False

    # -- knobs ------------------------------------------------------------------------
    def units_per_click(self, k, amount, t, row=None):
        """(units per click, ms per click or None). Speed = time per click; a report holding 2+ clicks
        means they came within one ~50 ms slot. row = another knob table row (Slope with Fine, Dynamics mode)."""
        name, slow, fast, invert = row or knob_table()[k.n - 1]
        n = abs(amount)
        per = REPORT_MS / float(n) if n >= 2 else None
        if k.last_t is not None and k.last_dir == (amount > 0):
            gap = (t - k.last_t) * 1000.0 / n
            per = gap if per is None else min(per, gap)
        if per is None or per >= SLOW_CLICK_MS:
            return slow, per
        if per <= FAST_CLICK_MS:
            return fast, per
        lo, hi = 1000.0 / SLOW_CLICK_MS, 1000.0 / FAST_CLICK_MS
        frac = (1000.0 / per - lo) / (hi - lo)
        if name == KNOB_FREQUENCY[0]:
            frac **= FREQUENCY_RAMP           # v0.6.2: medium-speed turns move less; slow and fast as before
        return int(round(slow + (fast - slow) * frac)), per

    def send_knob(self, i, units):
        """units (+ / -) on plug-in knob i (0-3), as messages of at most MAX_STEPS_PER_MESSAGE steps."""
        if self.hui_blocked("knob %d" % (i + 1)):
            return 0
        left = abs(units)
        sent = 0
        while left > 0:
            n = min(left, MAX_STEPS_PER_MESSAGE)
            self.sender.send([0xB0, 0x40 + VPOT_KNOB_1 + i, (0x40 + n) if units > 0 else n])
            left -= n
            sent += 1
        return sent

    def on_turn(self, i, amount, t):
        if not 0 <= i < KNOBS or amount == 0:
            return
        k = self.knobs[i]
        name, slow, fast, invert = knob_table()[i]
        self.counts["knob reports"] += 1
        if self.preset_busy("knob %d" % (i + 1), t):         # v0.9.25
            return
        if self.picker is not None:
            self.ax_ignore("knob %d ignored - the Bands picker shows (pick a band, or Back = strip field 4)" % (i + 1), t)
            return
        if self.fine and self.aim is not None:
            self.fine_turn(i, amount, t)
            return
        if self.suite is not None and self.fine and i == FINE_TEST_KNOB and self.mode == "standard":
            self.ax_ignore("KNOB 2 ignored - Fine is not on the Hz value (%s); AudioSuite mode has no HUI Fine - let go "
                           "of Fine for AX steps" % (self.fine_note or "?"), t)
            return
        kind = self.knob_kind(i)
        if kind != "hui":
            self.ax_turn(i, amount, kind, t)
            return
        if not self.can_act("knob turn", t):
            k.last_t = None
            return
        upc, per = self.units_per_click(k, amount, t)
        if self.fine and not (i == 3 and KNOB_4 == "shape"):
            upc = 1                       # Fine held: 1 unit per click at any speed (v0.5: not Slope on knob 4)
        units = min(abs(amount) * upc, MAX_UNITS_PER_REPORT)
        sign = 1 if amount > 0 else -1
        if invert:
            sign = -sign
        self.twist_start(i, t)
        msgs = self.send_knob(i, sign * units)
        self.twist_add(amount, sign * units, t)
        k.last_t = t
        k.last_dir = amount > 0
        self.counts["knob clicks"] += abs(amount)
        self.counts["knob units"] += units
        self.counts["knob messages"] += msgs
        self.say("KNOB %d %s %+d click%s (%s)%s -> %+d units in %d message%s" % (
            k.n, name, amount, "" if abs(amount) == 1 else "s",
            "first click" if per is None else "%d ms per click" % round(per),
            (" FINE" + (" + F5" if self.f5_on else "") + (" + ALT/FINE" if self.alt_held else "")) if self.fine else "",
            sign * units, msgs,
            "" if msgs == 1 else "s"), t, show=SHOW_KNOB_LINES)

    def fine_px(self, k, amount, t):
        """Pixels per click while Fine scrolls: FINE_PX_SLOW ... FINE_PX_FAST by the speed (as the knob units)."""
        n = abs(amount)
        per = REPORT_MS / float(n) if n >= 2 else None
        if k.last_t is not None and k.last_dir == (amount > 0):
            gap = (t - k.last_t) * 1000.0 / n
            per = gap if per is None else min(per, gap)
        if per is None or per >= SLOW_CLICK_MS:
            return FINE_PX_SLOW, per
        if per <= FAST_CLICK_MS:
            return FINE_PX_FAST, per
        lo, hi = 1000.0 / SLOW_CLICK_MS, 1000.0 / FAST_CLICK_MS
        return int(round(FINE_PX_SLOW + (FINE_PX_FAST - FINE_PX_SLOW) * (1000.0 / per - lo) / (hi - lo))), per

    def fine_turn(self, i, amount, t):
        """Knob reports while Fine scrolls: knob 2 (Frequency) = pixels for the FineScroll; the other knobs wait."""
        k = self.knobs[i]
        if i == 3 and KNOB_4 == "shape":
            self.fine_slope(amount, t)
            return
        if i != FINE_TEST_KNOB:
            self.fine_ignore("knob %d ignored - while Fine is on the Hz value only knob 2 (Frequency) works" % (i + 1), t)
            return
        if self.aim.stopped():
            self.fine_ignore("knob 2 ignored - Fine stopped (%s); let go of Fine" % (self.aim.short or "?"), t)
            return
        ppc, per = self.fine_px(k, amount, t)
        px = abs(amount) * ppc
        sign = 1 if amount > 0 else -1
        if knob_table()[i][3]:
            sign = -sign
        k.last_t = t
        k.last_dir = amount > 0
        self.counts["fine clicks"] += abs(amount)
        self.counts["fine pixels asked"] += px
        self.fine_ignored = None
        self.aim.add(sign * px, t)
        self.say("KNOB 2 Frequency %+d click%s (%s) FINE -> %+d px (%s)" % (
            amount, "" if abs(amount) == 1 else "s", "first click" if per is None else "%d ms per click" % round(per),
            sign * px, self.aim.label()), t, show=SHOW_KNOB_LINES)

    def fine_slope(self, amount, t):
        """v0.5 (D8): knob 4 = Slope while Fine is on the Hz value - the scrolls pause, Slope goes out over HUI, and the
        Fine check takes a new snapshot before the next scroll."""
        k = self.knobs[3]
        if self.aim.stopped():
            self.fine_ignore("knob 4 ignored - Fine stopped (%s); let go of Fine" % (self.aim.short or "?"), t)
            return
        if self.aim.state != "on":
            self.fine_ignore("knob 4 (Slope) ignored - Fine is still aiming at the Hz value", t)
            return
        upc, per = self.units_per_click(k, amount, t, KNOB_SLOPE)
        units = min(MAX_UNITS_PER_REPORT, abs(amount) * upc)
        sign = 1 if amount > 0 else -1
        if KNOB_SLOPE[3]:
            sign = -sign
        if self.suite is not None:            # v0.7: AX steps (KNOB_AS_SLOPE), capped like every AX knob
            upc, per = self.units_per_click(k, amount, t, KNOB_AS_SLOPE)
            units = min(AX_WAITING_MAX, abs(amount) * upc)
            sign = -1 if (amount > 0) == KNOB_AS_SLOPE[3] else 1
        k.last_t = t
        k.last_dir = amount > 0
        self.counts["fine: slope units"] += units
        self.fine_ignored = None
        self.aim.add_slope(sign * units, t)
        self.say("KNOB 4 Slope %+d click%s (%s) FINE held -> %+d %s (the scrolls wait for it)" % (
            amount, "" if abs(amount) == 1 else "s", "first click" if per is None else "%d ms per click" % round(per),
            sign * units, "units over HUI" if self.suite is None else "AX steps"), t, show=SHOW_KNOB_LINES)

    def slope_out(self, units, t):
        """Fine + knob 4: Slope over HUI, or (v0.7 AudioSuite mode) AX steps on "Band n Slope" (the scrolls wait)."""
        if self.suite is None:
            self.send_knob(3, units)
            return
        el, band, why = self.ax_el("Slope", t)
        if el is None:
            self.ax_ignore("KNOB 4 Slope (Fine held) not done - %s" % why, t)
            return
        info = {"band": band, "entry": self.param_entries, "what": "knob 4 Slope (Fine)"}
        self.stepper.steps(("knob", 3), el, "Band %d Slope" % band, units, AX_WAITING_MAX, info)

    def slope_busy(self):
        return self.suite is not None and self.stepper is not None and self.stepper.pending(("knob", 3))

    def fine_ignore(self, text, t):
        self.counts["fine: knob reports ignored"] += 1
        if self.fine_ignored != text:
            self.fine_ignored = text
            self.say(text, t)

    def fine_refused(self, aim, t):
        """The FineScroll could not aim (before the pointer moved): this hold = v0.3's Fine."""
        if self.aim is aim:
            self.aim = None
        self.fine_note = aim.short
        if aim.short == "past the range" and aim.past is not None:     # v0.9.4: the strip says it (banner)
            self.fine_past = {"band": aim.past[0], "db": aim.past[1], "shown": aim.shown, "now": aim.shown}
        self.counts["fine: HUI instead"] += 1
        self.say("FINE: not on the Hz value - %s. This Fine hold %s%s." % (
            aim.why, "works as in v0.3 (1 HUI unit per click)" if self.suite is None else
            "(AudioSuite mode): knob 2 waits - no HUI Fine there",
            (" - %d px of knob-2 clicks dropped" % abs(aim.pending)) if aim.pending else ""), t)
        aim.pending = 0
        if self.fine and self.suite is None:
            self.alt_due = FINE_SENDS_ALT_FINE or FINE_PRESSES_F5
            self.alt_check(t)

    def fine_done(self, aim, t):
        if self.aim is aim:
            self.aim = None
        self.redraw_all = True

    # -- one twist = reports of one knob until it is quiet TWIST_END_S: AX value before and after (log only) --
    def ax_param(self, i, band):
        c = self.ax_cache
        if c is None or band is None or c.get("entry") != self.param_entries:
            return None
        return self.ax.number(c["params"].get("Band %d %s" % (band, AX_PARAM_NAMES[i])))

    def ax_param_text(self, i, band):
        """v0.6: Pro Tools' value text of knob i's parameter ("1029.6 Hz"), or None."""
        c = self.ax_cache
        if c is None or band is None or c.get("entry") != self.param_entries:
            return None
        el = c["params"].get("Band %d %s" % (band, AX_PARAM_NAMES[i]))
        return (self.ax.text(el, "AXValueDescription") or None) if el is not None else None

    def twist_start(self, i, t):
        if self.ax is None:
            return
        w = self.twist
        band = band_of(self.hui.page) if self.hui.page else None
        if w is not None and (w["i"] != i or w["band"] != band):
            self.twist_end(t)
            w = None
        if w is None:                         # never searches for the window here (the first click must not wait)
            self.twist = {"i": i, "band": band, "t0": t, "last": t, "clicks": 0, "units": 0, "reports": 0,
                          "fine": self.fine, "alt": self.alt_held, "f5": self.f5_on,
                          "before": self.ax_param(i, band), "before_text": self.ax_param_text(i, band)}

    def twist_add(self, amount, units, t):
        w = self.twist
        if w is None:
            return
        w["clicks"] += amount
        w["units"] += units
        w["reports"] += 1
        w["last"] = t
        w["fine"] = w["fine"] and self.fine
        w["alt"] = w["alt"] and self.alt_held
        w["f5"] = w["f5"] and self.f5_on

    def twist_end(self, t):
        w = self.twist
        self.twist = None
        if w is None:
            return
        after = self.ax_param(w["i"], w["band"])
        if w["before"] is None or after is None:
            moved = "AX value not readable"
        else:
            moved = "AX %g -> %g (%+g units)" % (w["before"], after, after - w["before"])
        self.say("TWIST knob %d %s band %s: %+d clicks in %d reports, %+d units sent%s - %s; strip '%s'" % (
            w["i"] + 1, AX_PARAM_NAMES[w["i"]], w["band"], w["clicks"], w["reports"], w["units"],
            (" (FINE%s%s)" % (" + F5 fixed" if w["f5"] else "", " + ALT/FINE held" if w["alt"] else "")) if w["fine"] else "",
            moved,
            (self.hui.values()[w["i"]] or "").strip()), t, show=False)
        if w["clicks"]:
            self.event("band %s %s" % (w["band"], AX_PARAM_NAMES[w["i"]]), t, key=("val", w["band"], AX_PARAM_NAMES[w["i"]]),
                       before=w.get("before_text"),
                       after=self.ax_param_text(w["i"], w["band"]) or (self.hui.values()[w["i"]] or "").strip())

    def press_button(self, port):
        if self.hui_blocked("button %d" % port):
            return
        for msg in ([0xB0, 0x0F, ZONE_PLUGIN], [0xB0, 0x2F, 0x40 + port],
                    [0xB0, 0x0F, ZONE_PLUGIN], [0xB0, 0x2F, port]):
            self.sender.send(msg)

    def on_push(self, i, down, t):
        if not down or not 0 <= i < KNOBS:
            return
        if self.preset_busy("knob %d press" % (i + 1), t):   # v0.9.25
            return
        if self.picker is not None:
            self.say("KNOB %d press ignored - the Bands picker shows" % (i + 1), t)
            return
        action = KNOB_PRESSES.get(i + 1)
        if action is None:
            self.say("KNOB %d press: does nothing in v0" % (i + 1), t)
            return
        if self.suite is not None:
            self.say("KNOB %d press ignored - AudioSuite mode (knob presses are HUI SELECT switches)" % (i + 1), t)
            return
        if self.held():
            self.say("KNOB %d press ignored - let go of Fine first (%s)" % (i + 1, self.held_what()), t)
            return
        if not self.can_act("knob press", t):
            return
        self.press_button(SELECT_PORTS[action])
        self.counts["knob presses"] += 1
        self.say("KNOB %d press: %s (SELECT %d) on band %d" % (
            i + 1, PRESS_LABELS[action], SELECT_PORTS[action] - 1, band_of(self.hui.page)), t)

    # -- keys and the strip -----------------------------------------------------------
    def sd_gone(self, t):
        """v0.9.22: the SD+ went away - no let-go will come: Fine and Audition are let go properly (pointer back,
        Audition off), any other held key is just forgotten (a held Mode key is no tap), the Bands picker closes."""
        for i in range(KEYS):
            if not self.keys_down[i]:
                continue
            if self.key_down_action[i] in ("fine", "audition"):
                self.on_key(i, False, t)
            self.keys_down[i] = False
            self.key_down_action[i] = None
        self.mode_key_t = None
        self.picker_close(t, "the SD+ is gone")
        self.redraw_all = True

    def on_key(self, i, down, t):
        if not 0 <= i < KEYS:
            return
        self.keys_down[i] = bool(down)
        if self.preset is not None:              # v0.9.25: no key acts while a preset runs (its let-go: nothing either)
            if down:
                self.preset_busy("key %d" % (i + 1), t)
            return
        if down:
            self.preset_note = None              # (a refused / stopped preset's strip text: gone at the next key)
        if self.picker is not None:
            if down:
                self.picker_slot(i, "key %d" % (i + 1), t)
            return
        if down:
            action = self.key_down_action[i] = self.key_action(i)
        else:
            action, self.key_down_action[i] = self.key_down_action[i], None
        if action == "fine":
            self.fine_key(bool(down), t)
            return
        if action == "audition":
            self.audition_key(bool(down), t)
            return
        if action == "mode":
            self.mode_key(bool(down), t)
            return
        if not down:
            return
        if action in BAND_ACTIONS:
            self.band(action, "key %d" % (i + 1), t)
        elif action == "fab q4":
            self.fab_q4(t)
        elif action == "bands":
            self.picker_open(t)
        elif action == "presets":
            self.presets_open(t)
        elif action in SELECT_PORTS:
            self.switch_key(i, action, t)
        elif action in DYN_KEYS:
            self.dyn_toggle(i, action, t)
        elif action == "range":
            self.range_key(i, t)
        else:
            self.say("KEY %d: does nothing in v0" % (i + 1), t, show=False)

    def fine_key(self, down, t):
        """Fine held: 1 unit per click; with FINE_SENDS_ALT_FINE the HUI ALT/FINE switch is held meanwhile."""
        if down:
            if self.fine:
                return
            self.fine = True
            self.counts["fine holds"] += 1
            if self.stepper is not None and self.stepper.flush():
                self.say("FINE: waiting AX steps dropped (Fine first)", t, show=False)
            self.fine_note = None
            self.fine_past = None
            self.fine_ignored = None
            why = self.scroll_unavailable()
            if why is None:
                self.counts["fine: aims"] += 1
                self.aim = FineScroll(self, t)
                self.say("FINE on: aiming at the Hz value in Pro-Q 4 (knob 2 = tiny scrolls)", t)
                self.aim.tick(t)
                return
            self.fine_note = why
            self.alt_due = FINE_SENDS_ALT_FINE or FINE_PRESSES_F5
            self.say(("FINE on: 1 unit per click (%s)" if self.suite is None else
                      "FINE on: no Hz scrolls (%s) - knob 2 waits (AudioSuite mode)") % why, t)
            self.alt_check(t)
        else:
            if not self.fine:
                return
            self.fine = False
            self.alt_due = False
            self.fine_note = None
            self.fine_past = None
            had_aim = self.aim is not None
            if had_aim:
                self.aim.let_go(t)
            if self.twist is not None:
                self.twist_end(t)
            extra = ""
            if self.alt_held:
                self.alt_switch(False)
                extra = " + HUI ALT/FINE let go"
            if self.f5_on:
                self.f5_press(False)
                extra += " + HUI F5 pressed again (velocity mode)"
            if extra or not had_aim:
                self.say("FINE off%s" % extra, t)

    # -- v0.5: keys per mode, the Mode key, switch keys, Dynamics keys, Audition ---------------------------
    def key_action(self, i):
        """What key i (0-7) does in the current mode."""
        return (KEY_ACTIONS_DYNAMICS if self.mode == "dynamics" else KEY_ACTIONS).get(i + 1)

    def key_title(self, i):
        action = self.key_action(i)
        return (KEY_TITLES_DYNAMICS if self.mode == "dynamics" else KEY_TITLES).get(i + 1, action or "")

    def knob_kind(self, i):
        """"hui" (Gain / Frequency / Q / Slope over HUI), "shape" (knob 4, Standard mode) or "dyn" (Dynamics mode)."""
        if self.mode == "dynamics":
            return "dyn"
        if i == 3 and KNOB_4 == "shape" and not self.fine:
            return "shape"
        return "hui" if self.suite is None else "as"      # v0.7 AudioSuite mode: Gain / Frequency / Q / Slope by AX

    def as_row(self, i):
        return (KNOB_AS_GAIN, KNOB_AS_FREQUENCY, KNOB_AS_Q, KNOB_AS_SLOPE)[i]

    def dyn_row(self, i):
        return (KNOB_DYN_RANGE, KNOB_THRESHOLD, KNOB_ATTACK, KNOB_RELEASE)[i]

    def mode_key(self, down, t):
        """Mode key: a tap switches Standard <-> Dynamics; held FAB_Q4_HOLD_S = Fab Q4 (tick() fires it while held)."""
        if down:
            self.mode_key_t, self.mode_key_fired = t, False
            return
        if self.mode_key_t is None:
            return
        held_s = t - self.mode_key_t
        self.mode_key_t = None
        if self.mode_key_fired:
            return
        if held_s >= FAB_Q4_HOLD_S:
            self.mode_key_fired = True
            self.say("MODE key held %.1f s = Fab Q4" % held_s, t)
            self.fab_q4(t)
            return
        self.toggle_mode(t)

    def toggle_mode(self, t):
        new = "dynamics" if self.mode == "standard" else "standard"
        if self.fine or self.held():
            self.say("MODE ignored - let go of Fine first (no mode change while Fine is held)", t)
            return
        if new == "dynamics" and (self.ax is None or self.stepper is None):
            self.say("MODE: Dynamics mode needs AX (%s allowed under Accessibility, USE_AX True) - the app stays "
                     "in Standard mode" % ax_who(), t)
            return
        dropped = self.stepper.flush() if self.stepper is not None else 0
        self.audition_off(t, "mode change")      # (after the flush: its off job must not be dropped)
        self.mode = new
        self.event("Mode: %s" % ("Dynamics" if new == "dynamics" else "Standard"), t)
        self.ax_read_key = None
        self.ax_ignored = None
        self.redraw_all = True
        self.counts["mode changes"] += 1
        self.say("MODE: %s%s" % (
            "DYNAMICS - knobs Dynamic Range / Threshold / Attack / Release; keys 5-7 Spectral / Audition (hold) / "
            "Bypass Dynamics" if new == "dynamics" else
            "STANDARD - knobs Gain / Frequency / Q / " + ("Shape (Slope while Fine is held)" if KNOB_4 == "shape" else
                                                         "Slope"),
            (" (%d waiting AX job(s) dropped)" % dropped) if dropped else ""), t)

    def switch_key(self, i, action, t):
        """Keys On/Off and Solo: HUI SELECT 1 / 3 on the band page (the v0.4 knob presses); AudioSuite mode: AX."""
        if self.held():
            self.say("KEY %d %s ignored - let go of Fine first (%s)" % (i + 1, PRESS_LABELS[action], self.held_what()), t)
            return
        if self.suite is not None:
            self.as_switch(i, action, t)
            return
        if not self.can_act("key press", t):
            return
        self.press_button(SELECT_PORTS[action])
        self.counts["switch keys"] += 1
        self.say("KEY %d: %s (SELECT %d) on band %d" % (
            i + 1, PRESS_LABELS[action], SELECT_PORTS[action] - 1, band_of(self.hui.page)), t)
        if self.stepper is None:      # (with AX the watch puts the switch's new state in the window)
            self.event("band %d: %s pressed" % (band_of(self.hui.page), PRESS_LABELS[action]), t)

    def as_switch(self, i, action, t):
        """v0.7, AudioSuite mode: keys On/Off and Solo switch "Band n Enabled" / "Band n Solo" over through AX."""
        name, label = AS_SWITCHES[action], PRESS_LABELS[action]
        if not self.can_act("key press", t):
            return
        el, band, why = self.ax_el(name, t)
        if el is None:
            self.say("KEY %d %s ignored - %s" % (i + 1, label, why), t)
            return
        key = ("key", name)
        if self.stepper.pending(key):
            self.say("KEY %d %s ignored - still switching" % (i + 1, label), t)
            return
        self.stepper.switch(key, el, "Band %d %s" % (band, name), "toggle",
                            {"band": band, "entry": self.param_entries, "what": "KEY %d %s" % (i + 1, label)})
        self.counts["AudioSuite switch keys"] += 1
        self.say("KEY %d %s: switching \"Band %d %s\" over (AudioSuite, AX)" % (i + 1, label, band, name), t)

    def ax_el(self, name, t):
        """(element, band, "") of "Band n <name>" on the band the knobs are on, or (None, None, why not)."""
        if self.ax is None or self.stepper is None:
            return None, None, "no AX (%s must be allowed under Accessibility)" % ax_who()
        if self.suite is not None:
            band = self.suite["band"]
            if band is None:
                return None, None, "no AudioSuite band yet"
        else:
            page = self.hui.page
            if page is None or page % 2 == 0 or page > MAX_PAGE:
                return None, None, "not on a band page"
            band = band_of(page)
        c = self.ax_target(t)
        if c is None:
            return None, None, "AX cannot read the Pro-Q 4 window (%s)" % (self.ax_note or "?")
        if self.band_unused(band):
            return None, None, "band %d is not in use" % band
        el = c["params"].get("Band %d %s" % (band, name))
        if el is None:
            return None, None, "Pro-Q 4 lists no \"Band %d %s\"" % (band, name)
        return el, band, ""

    def ax_ignore(self, text, t, show=True):
        self.counts["AX: not done"] += 1
        if self.ax_ignored != text:
            self.ax_ignored = text
            self.say(text, t, show)

    def axv_get(self, band, name):
        """(value, value text) of "Band n <name>" as last read through AX in this Parameter-mode entry."""
        return self.axv.get((self.param_entries, band, name), (None, ""))

    def ax_quiet(self):
        return self.stepper is None or self.stepper.idle()

    def ax_turn(self, i, amount, kind, t):
        """Knob 4 Shape (Standard mode) and the four Dynamics knobs: AX steps by name, on the AX thread."""
        k = self.knobs[i]
        if kind == "shape":
            name, invert = "Shape", KNOB_SHAPE_INVERT
        else:
            name, slow, fast, invert = self.dyn_row(i) if kind == "dyn" else self.as_row(i)
        if not self.can_act("knob turn", t):
            k.last_t = None
            return
        el, band, why = self.ax_el(name, t)
        if el is None:
            k.last_t = None
            self.ax_ignore("KNOB %d %s ignored - %s" % (i + 1, name, why), t)
            return
        sign = 1 if amount > 0 else -1
        if invert:
            sign = -sign
        key = ("knob", i)
        value, text = self.axv_get(band, name)
        end = self.ends.get((self.param_entries, band, name, sign))
        if value is not None and ((sign < 0 and value <= 0) or (sign > 0 and value >= AX_MAX) or end == value):
            k.last_t, k.last_dir = t, amount > 0
            self.ax_ignore("KNOB %d %s band %d: at the %s ('%s') - no step" % (
                i + 1, name, band, "bottom" if sign < 0 else "top", text or "%g" % value), t, show=False)
            return
        info = {"band": band, "entry": self.param_entries, "what": "knob %d" % (i + 1)}
        if kind == "shape":
            if self.stepper.pending(key):
                self.counts["shape clicks dropped"] += abs(amount)
                self.ax_ignore("KNOB 4 Shape: clicks during a step dropped (one shape per click)", t, show=False)
                return
            steps, per = sign, None
            left = self.stepper.steps(key, el, "Band %d %s" % (band, name), steps, 1, info)
        else:
            per_click, per = self.units_per_click(k, amount, t, (name, slow, fast, invert))
            cap = DYN_BURST_MAX if kind == "dyn" else AX_WAITING_MAX      # v0.9.27: Dynamics = one burst per job
            steps = sign * min(abs(amount) * per_click, cap)
            left = self.stepper.steps(key, el, "Band %d %s" % (band, name), steps, cap, info, burst=kind == "dyn")
        k.last_t, k.last_dir = t, amount > 0
        self.ax_ignored = None
        self.counts["AX knob clicks"] += abs(amount)
        self.say("KNOB %d %s band %d %+d click%s (%s) -> %+d AX step%s (waiting %+d)" % (
            i + 1, name, band, amount, "" if abs(amount) == 1 else "s",
            "first click" if per is None else "%d ms per click" % round(per), steps, "" if abs(steps) == 1 else "s",
            left), t, show=SHOW_KNOB_LINES)

    def dyn_toggle(self, i, action, t):
        """Keys Spectral / Bypass Dynamics: "Band n Spectral Enabled" / "Band n Dynamics Enabled" switched over (AX)."""
        name = DYN_KEYS[action]
        if not self.can_act("key press", t):
            return
        el, band, why = self.ax_el(name, t)
        if el is None:
            self.say("KEY %d %s ignored - %s" % (i + 1, self.key_title(i), why), t)
            return
        key = ("key", name)
        if self.stepper.pending(key):
            self.say("KEY %d %s ignored - still switching" % (i + 1, self.key_title(i)), t)
            return
        self.stepper.switch(key, el, "Band %d %s" % (band, name), "toggle",
                            {"band": band, "entry": self.param_entries, "what": "KEY %d %s" % (i + 1, self.key_title(i))})
        self.counts["dynamics keys"] += 1
        self.say("KEY %d %s: switching \"Band %d %s\" over" % (i + 1, self.key_title(i), band, name), t)

    def range_key(self, i, t):
        """v0.9.4: the Range key - Pro-Q 4's Display Range to the next range of RANGE_KEY_CYCLE (12 -> 30 -> 3 -> 12 dB)
        by AX steps on the AX thread (an AX switch does not make Pro-Q 4 drop small scrolls, round 50.2; its own menu
        does). Not while Fine has the pointer on the Hz value (the view would move the dot away from it)."""
        label = self.key_title(i)
        if self.held():
            self.say("KEY %d %s ignored - let go of Fine first (%s)" % (i + 1, label, self.held_what()), t)
            return
        if not self.can_act("key press", t):
            return
        if self.ax is None or self.stepper is None:
            self.say("KEY %d %s ignored - no AX (%s must be allowed under Accessibility)" % (i + 1, label, ax_who()), t)
            return
        c = self.ax_target(t)
        el = c["params"].get(RANGE_PARAM) if c is not None else None
        if el is None:
            self.say("KEY %d %s ignored - %s" % (i + 1, label, (
                "AX cannot read the Pro-Q 4 window (%s)" % (self.ax_note or "?")) if c is None else
                "Pro-Q 4 lists no \"%s\"" % RANGE_PARAM), t)
            return
        key = ("key", RANGE_PARAM)
        if self.stepper.pending(key):
            self.say("KEY %d %s ignored - still switching" % (i + 1, label), t)
            return
        self.stepper.range(key, el, RANGE_PARAM, {"band": self.cur_band(), "entry": self.param_entries,
                                                  "what": "KEY %d %s" % (i + 1, label)})
        self.counts["range keys"] += 1
        self.say("KEY %d %s: Pro-Q 4's %s to the next of %s dB (AX)" % (
            i + 1, label, RANGE_PARAM, " -> ".join(str(r) for r in RANGE_KEY_CYCLE)), t)

    def range_done(self, res, info, t):
        """v0.9.4: the Range key's result from the AX thread: logged, shown on the key, and - while a Fine hold refused
        as past the range is still held - the banner says whether the band's dot is drawn now."""
        what, entry, band = info.get("what", "Range"), info.get("entry"), info.get("band")
        after = res.get("after") or ""
        if res.get("value") is not None and after:
            self.axv[(entry, band, RANGE_PARAM)] = (res["value"], after)
            self.range_seen = (entry, after)
        if not res.get("ok"):
            self.counts["range keys failed"] += 1
            self.say("%s: Pro-Q 4's %s NOT switched - %s (it read '%s'%s)" % (
                what, RANGE_PARAM, res.get("why", "?"), res.get("before", ""),
                (", now '%s'" % after) if after != res.get("before") else ""), t)
            self.event("Range NOT switched - %s" % res.get("why", "?"), t)
            return
        self.say("%s: Pro-Q 4's %s '%s' -> '%s' (%d AX step%s, %s ms)" % (
            what, RANGE_PARAM, res.get("before", ""), after, res.get("steps", 0),
            "" if res.get("steps") == 1 else "s", res.get("ms", "?")), t)
        self.event("Range: %s" % after, t)
        past = self.fine_past
        if past is not None and self.fine and self.aim is None:
            now = past["now"] = range_of(after)
            if now is not None and drawn(past["db"], now):                # v0.9.6: drawn() (a cut deeper)
                how = "drawn now: let go of Fine and hold it again to fine-tune"
            elif now is not None:
                how = "still not drawn; " + range_key_hint(now, past["db"])
            else:
                how = "not known (the view reads '%s')" % after
            self.say("FINE: the view is %s now - band %d's dot (%+.2f dB) is %s" % (after, past["band"], past["db"], how), t)

    def audition_key(self, down, t):
        """Audition (held): "Band n Side Chain Audition" on while the key is held; off when it is let go (D5)."""
        if not down:
            self.audition_off(t, "key let go")
            return
        if self.audition is not None or not self.can_act("key press", t):
            return
        el, band, why = self.ax_el(DYN_KEYS["audition"], t)
        if el is None:
            self.say("AUDITION ignored - %s" % why, t)
            return
        name = "Band %d %s" % (band, DYN_KEYS["audition"])
        self.audition = {"band": band, "entry": self.param_entries, "el": el, "name": name, "t": t}
        self.stepper.switch(("audition",), el, name, 1, {"band": band, "entry": self.param_entries,
                                                         "what": "AUDITION on"})
        self.counts["auditions"] += 1
        self.say("AUDITION on (while key held): %s" % name, t)

    def audition_off(self, t, why):
        a = self.audition
        if a is None:
            return
        self.audition = None
        if self.stepper is not None:
            self.stepper.switch(("audition",), a["el"], a["name"], 0, {"band": a["band"], "entry": a["entry"],
                                                                       "what": "AUDITION off"})
        self.say("AUDITION off (%s): %s, held %.1f s" % (why, a["name"], t - a["t"]), t)

    def on_ax(self, res, t):
        """A result from the AX thread: a step, a switch or a read."""
        info = res.get("info") or {}
        entry, band = info.get("entry"), info.get("band")
        kind = res.get("kind")
        if kind == "error":
            self.say("AX ERROR (%s): %s - tell me this line" % (info.get("what", "?"), res.get("why")), t)
            return
        if kind == "read" and info.get("what") == "watch":
            self.watch_result(res["vals"], entry, t)
            return
        if kind == "range":                       # v0.9.4: the Range key
            self.range_done(res, info, t)
            return
        if kind == "read":
            new = []
            for n, v in res["vals"].items():
                if self.axv.get((entry, band, n)) != v:
                    new.append("%s %s '%s'" % (n, "?" if v[0] is None else "%g" % v[0], v[1]))
                self.axv[(entry, band, n)] = v
            if RANGE_PARAM in res["vals"]:        # v0.9.4: for the Range key's face
                self.range_seen = (entry, res["vals"][RANGE_PARAM][1] or "")
            if new:                               # (round 35: the value texts Pro Tools gives)
                self.say("AX VALUES band %s: %s" % (band, "; ".join(new)), t, show=False)
            return
        full = res.get("name") or ""
        short = full.split(" ", 2)[2] if full.count(" ") >= 2 else full
        prior = self.axv.get((entry, band, short))
        if res.get("after") is not None:
            self.axv[(entry, band, short)] = (res["after"], res.get("desc", ""))
        if kind == "steps" and res.get("ok") and res.get("after") is not None and res.get("after") != res.get("before"):
            b = res.get("before")
            self.event("band %s %s" % (band, short), t, key=("val", band, short),
                       before=prior[1] if (prior and prior[1] and prior[0] == b) else (None if b is None else "%g" % b),
                       after=res.get("desc") or "%g" % res["after"])
        if kind == "steps":
            burst = res.get("burst")
            self.counts["AX steps"] += res.get("n", 0) if burst else 1
            if burst:                             # v0.9.27: a Dynamics knob's burst
                self.counts["AX bursts"] += 1
                self.counts["AX burst steps late (dropped)"] += res.get("late", 0)
            if not res.get("ok"):
                self.say("AX STEP on %s FAILED (Pro Tools did not take it%s)" % (
                    full, "; %d of %d steps done" % (res.get("n", 0), res.get("asked", 0)) if burst else ""), t)
            elif res.get("end"):
                self.ends[(entry, band, short, res["dir"])] = res["after"]
                self.say("%s: at the %s ('%s') - that step did not move; no more steps that way" % (
                    full, "top" if res["dir"] > 0 else "bottom", res.get("desc") or res.get("after")), t)
            self.say("AX STEP %s %s%s: %s -> %s '%s' (%s ms%s)" % (
                full, "up" if (res.get("dir") or 0) > 0 else "down",
                (" x%d" % res.get("n", 0)) if burst else "", res.get("before"), res.get("after"), res.get("desc", ""),
                res.get("ms", "?"), ("; %d dropped - %s" % (res["late"], "stopped" if res.get("halted") else
                                                             "too late after the click")) if burst and res.get("late")
                else ""), t, show=False)
            return
        what = info.get("what", full)
        label = EVENT_NAMES.get(short, short)
        if res.get("after") is None:
            self.event("band %s %s: cannot be read" % (band, label), t)
        elif res.get("after") == res.get("want"):
            desc = res.get("desc") or "%g" % res["after"]
            self.watch_note(full, res["after"], res.get("desc", ""), entry)
            self.event(("band %s: %s" % (band, desc)) if desc.lower().startswith(label.lower()) else
                       "band %s %s: %s" % (band, label, desc), t)
        else:
            self.event("band %s %s did NOT switch" % (band, label), t)
        if res.get("after") is None:
            self.say("%s: %s cannot be read%s" % (what, full, "" if res.get("ok") else " - not switched"), t)
        elif res.get("after") == res.get("want"):
            self.say("%s: %s = %g ('%s')%s" % (what, full, res["after"], res.get("desc", ""),
                                               "" if res.get("moved", True) else " (it already was)"), t)
        else:
            self.say("%s: %s did NOT switch - reads %g ('%s'), wanted %s" % (
                what, full, res["after"], res.get("desc", ""), res.get("want")), t)

    def ax_reads(self, t):
        """The values shown from AX (Shape in Standard mode; the Dynamics values and switches) - read on the AX thread,
        again every AX_REFRESH_S and whenever the band, the window or the mode changes."""
        if self.stepper is None or self.aim is not None or self.picker is not None or self.fine or self.preset is not None:
            return
        if self.mode == "standard" and KNOB_4 != "shape" and self.suite is None:
            return
        if self.status(t)[0] != "ready":
            return
        band = self.cur_band()
        key = (self.param_entries, band, self.mode)
        if key == self.ax_read_key and t < self.ax_read_due:
            return
        self.ax_read_key, self.ax_read_due = key, t + AX_REFRESH_S
        c = self.ax_target(t)
        if c is None:
            return
        names = ("Shape",) if self.mode == "standard" else tuple(DYN_SHORT) + tuple(DYN_KEYS.values()) + (
            "Dynamics Auto",)
        if self.suite is not None and self.mode == "standard":
            names = AS_READS                     # v0.7: every value on the strip comes from AX
        els = dict((n, c["params"].get("Band %d %s" % (band, n))) for n in names)
        if self.mode == "standard" and self.key_for("range") is not None:
            els[RANGE_PARAM] = c["params"].get(RANGE_PARAM)     # v0.9.4: the Range key shows what Pro-Q 4 shows
        els = dict((n, el) for n, el in els.items() if el is not None)
        if els:
            self.stepper.read(("read",), els, {"band": band, "entry": self.param_entries, "what": "read"})

    # -- v0.5: the Bands picker (D2) ---------------------------------------------------------------------
    def picker_open(self, t):
        if self.fine or self.held():
            self.say("BANDS ignored - let go of Fine first (%s)" % (self.held_what() or "the Fine key is held"), t)
            return
        if self.pending_new is not None:
            self.say("BANDS ignored - still adding band %d" % self.pending_new["band"], t)
            return
        if not self.can_act("bands picker", t, allow_busy_travel=True):
            return
        vals = self.ax_bands(t)
        self.audition_off(t, "Bands picker")
        self.picker_make(vals, t)
        self.key_down_action = [None] * KEYS    # (keys held now: their let-go goes nowhere)
        self.mode_key_t = None
        self.counts["bands picker"] += 1

    def picker_make(self, vals, t, again=""):
        """The Bands picker from "Band n Used" (vals; None = no AX: all 24 as in use). v0.9.30: again = made again for
        another Pro-Q 4 window (picker_follow) - the log says which."""
        bands = list(range(1, MAX_BAND + 1))          # v0.6.2: all 24 bands; an unused one = add it
        used = set(bands) if vals is None else set(n for n, v in enumerate(vals, 1) if v != 0)
        c = self.ax_cache if vals is not None else None
        hz = dict((n, self.ax.text(c["params"].get("Band %d Frequency" % n), "AXValueDescription") if c else "")
                  for n in bands if n in used)
        cur = self.cur_target_band()
        first = ((cur - 1) // PICKER_SLOTS) * PICKER_SLOTS if cur in bands else 0
        self.picker = {"bands": bands, "used": used, "hz": hz, "first": first, "cur": cur,
                       "entry": self.param_entries, "t": t, "ax": c, "follow": t + WATCH_S}
        self.redraw_all = True
        unused = [n for n in bands if n not in used]
        self.say("BANDS picker%s: in use %s; unused %s (bands %d-%d on keys 1-8 + strip fields 1-3; strip field 4 = "
                 "Back; a swipe = the next / previous 11; an unused band = add it)" % (
                     again, ", ".join("%d%s" % (n, (" " + hz[n]) if hz.get(n) else "") for n in bands if n in used) or
                     "none", ", ".join(str(n) for n in unused) or "none", first + 1, min(MAX_BAND, first + PICKER_SLOTS)),
                 t)

    def picker_follow(self, t):
        """v0.9.30 (the user: "I want the band picker to refresh as well, like the knob settings do when I switch to
        another Q4"): while a picker is open (no watch runs then), every WATCH_S FabPL looks which Pro-Q 4 window the
        console is on; another one (Pro Tools stays in Parameter mode, no Insert screen) = the picker is made again from
        that window's bands - the Bands picker's list, the Presets picker's target bands. (A new Parameter-mode entry -
        the console went through Insert mode - still closes it, as before.)"""
        p = self.picker
        if p is None or self.ax is None or self.suite is not None or t < p.get("follow", 0):
            return
        p["follow"] = t + WATCH_S
        if self.status(t)[0] != "ready":
            return
        c = self.ax_target(t)
        old = p.get("ax")
        if c is None or c is old or (old is not None and (c["track"], c["letter"]) == (old["track"], old["letter"])):
            return
        again = " again (another Pro-Q 4 window: %s, insert %s)" % (c["track"] or "?", c["letter"] or "?")
        vals = self.ax_bands(t)
        if p.get("kind") == "presets":
            self.presets_make(vals, t, again)
        else:
            self.picker_make(vals, t, again)

    def picker_close(self, t, why):
        if self.picker is None:
            return
        kind = "PRESETS" if self.picker.get("kind") == "presets" else "BANDS"     # v0.9.25
        self.picker = None
        self.redraw_all = True
        self.say("%s picker closed (%s)" % (kind, why), t)

    def picker_slot(self, slot, source, t):
        """slot 0-10 = keys 1-8, then strip fields 1-3."""
        p = self.picker
        if p.get("kind") == "presets":           # v0.9.25: the Presets picker (key 2)
            self.preset_slot(slot, source, t)
            return
        idx = p["first"] + slot
        if not 0 <= slot < PICKER_SLOTS or idx >= len(p["bands"]):
            self.say("BANDS: %s is empty - pick a band, or Back = strip field 4" % source, t)
            return
        band = p["bands"][idx]
        if band not in p["used"]:
            self.picker_close(t, "picked unused band %d with %s" % (band, source))
            self.add_band(band, "picker, " + source, t)
            return
        self.picker_close(t, "picked band %d with %s" % (band, source))
        self.goto_band(band, "picker, " + source, t)

    def picker_touch(self, name, value, t):
        p = self.picker
        x = int(value.get("x", 0))
        if name == "DRAG" and p.get("kind") == "presets":    # v0.9.25: every preset is on the one page
            self.say("PRESETS: all %d presets are on this page - pick one, or Back = strip field 4" % len(PRESETS), t)
            return
        if name == "DRAG":
            dx = int(value.get("x_out", x)) - x
            first = p["first"] + (PICKER_SLOTS if dx < 0 else -PICKER_SLOTS)   # in from the right = the next 11
            if not 0 <= first < len(p["bands"]):
                self.say("BANDS: no %s bands (band %d is the %s)" % (
                    "more" if dx < 0 else "earlier", MAX_BAND if dx < 0 else 1, "last" if dx < 0 else "first"), t)
                return
            p["first"] = first
            self.redraw_all = True
            self.say("BANDS picker: bands %s" % ", ".join(str(n) for n in p["bands"][first:first + PICKER_SLOTS]), t)
            return
        field = max(0, min(KNOBS - 1, x // FIELD_W))
        if field == KNOBS - 1:
            self.picker_close(t, "Back")
            return
        self.picker_slot(KEYS + field, "strip field %d" % (field + 1), t)

    def add_band(self, band, source, t):
        """v0.6.2: an unused band picked in the Bands picker = as a swipe past the last band in use: switched on
        (Used + Enabled), then the knobs go there."""
        self.travel_failed = None
        if self.held():
            self.say("band %d (%s) ignored - let go of Fine first (%s)" % (band, source, self.held_what()), t)
            return
        if self.pending_new is not None:
            self.say("band %d (%s) ignored - still adding band %d" % (band, source, self.pending_new["band"]), t)
            return
        if not self.can_act("new band", t, allow_busy_travel=True):
            return
        vals = self.ax_bands(t)
        if vals is None:
            self.goto_band(band, source, t)
            return
        if vals[band - 1] != 0:
            self.say("NEW BAND (%s): band %d is already in use - going there" % (source, band), t)
            self.goto_band(band, source, t)
            return
        self.audition_off(t, "band change")
        now_band = self.cur_target_band()
        self.new_band(vals, now_band, source, t, band=band)

    def goto_band(self, band, source, t):
        """The picked band: straight to its page (the knobs stay on the old band until it is reached)."""
        self.travel_failed = None
        if self.held():
            self.say("band %d (%s) ignored - let go of Fine first (%s)" % (band, source, self.held_what()), t)
            return
        if self.pending_new is not None:
            self.say("band %d (%s) ignored - still adding band %d" % (band, source, self.pending_new["band"]), t)
            return
        if not self.can_act("band pick", t, allow_busy_travel=True):
            return
        target = 2 * band - 1
        if self.on_band(band):
            self.say("BAND PICK (%s): already on band %d" % (source, band), t)
            return
        self.counts["band picks"] += 1
        self.say("BAND PICK (%s): band %d -> %d" % (source, self.cur_target_band(), band), t)
        self.audition_off(t, "band change")
        self.band_go(target, "picker", t)

    def picker_fields(self):
        p = self.picker
        if p.get("kind") == "presets":           # v0.9.25
            return self.preset_fields()
        fields = []
        for f in range(KNOBS - 1):
            idx = p["first"] + KEYS + f
            if idx < len(p["bands"]):
                n = p["bands"][idx]
                if n not in p["used"]:
                    fields.append((f, "BANDS  tap", "Band %d" % n, "unused - tap adds", "unused", None, band_colour(n)))
                else:
                    fields.append((f, "BANDS  tap", "Band %d" % n, p["hz"].get(n, ""), "current" if n == p["cur"] else
                                   "pick", None, band_colour(n)))         # v0.9.7: + the band's Pro-Q 4 colour
            else:
                fields.append((f, "BANDS", "", "", "busy", None))
        n = len(p["bands"])
        fields.append((KNOBS - 1, "BANDS", "Back", ("%d-%d of %d, swipe" % (
            p["first"] + 1, min(n, p["first"] + PICKER_SLOTS), n)) if n > PICKER_SLOTS else "tap = close", "pick", None))
        return fields

    def picker_keys(self):
        p = self.picker
        if p.get("kind") == "presets":           # v0.9.25
            return self.preset_keys()
        keys = []
        for i in range(KEYS):
            idx = p["first"] + i
            if idx < len(p["bands"]):
                n = p["bands"][idx]
                if n not in p["used"]:
                    keys.append(("Band %d" % n, "+ add", "unused", band_colour(n)))
                else:                                                     # v0.9.7: + the band's Pro-Q 4 colour
                    keys.append(("Band %d" % n, p["hz"].get(n, ""), "ready" if n == p["cur"] else "key", band_colour(n)))
            else:
                keys.append(("", "", "off"))
        return keys

    # -- v0.9.25: the Presets picker (key 2) and a preset's run (PresetRun) ----------------------------------------
    def presets_open(self, t):
        """Key 2 (KEY_ACTIONS "presets"): the presets on keys 1-8 (+ strip fields 1-3), strip field 4 = Back - as the
        Bands picker; each key shows the band the preset would go to now."""
        if self.fine or self.held():
            self.say("PRESETS ignored - let go of Fine first (%s)" % (self.held_what() or "the Fine key is held"), t)
            return
        if self.pending_new is not None:
            self.say("PRESETS ignored - still adding band %d" % self.pending_new["band"], t)
            return
        if not self.can_act("presets picker", t, allow_busy_travel=True):
            return
        vals = self.ax_bands(t)
        self.audition_off(t, "Presets picker")
        self.presets_make(vals, t)
        self.key_down_action = [None] * KEYS    # (keys held now: their let-go goes nowhere)
        self.mode_key_t = None
        self.counts["presets picker"] += 1

    def presets_make(self, vals, t, again=""):
        """The Presets picker from "Band n Used" (vals; None = no AX). v0.9.30: again = for another window."""
        to = [self.preset_band(k, vals) for k in range(len(PRESETS))]
        self.picker = {"kind": "presets", "first": 0, "to": to, "known": vals is not None, "entry": self.param_entries,
                       "t": t, "ax": self.ax_cache if vals is not None else None, "follow": t + WATCH_S}
        self.redraw_all = True
        self.say("PRESETS picker%s: %s (keys 1-%d; strip field 4 = Back)" % (again, "; ".join(
            "key %d %s -> %s" % (k + 1, p[0], ("band %d" % b) if b else "all bands in use" if vals is not None else "?")
            for k, (p, b) in enumerate(zip(PRESETS, to)) if k < KEYS), min(len(PRESETS), KEYS)), t)

    def preset_band(self, k, vals):
        """The band preset k goes to: its own (PRESETS' last item) when unused, else the lowest unused band; None = all
        24 in use, or no AX (vals None)."""
        if vals is None:
            return None
        free = [n for n, v in enumerate(vals, 1) if v == 0]
        want = PRESETS[k][5]
        return want if want in free else (free[0] if free else None)

    def preset_slot(self, slot, source, t):
        if not 0 <= slot < min(len(PRESETS), PICKER_SLOTS):
            self.say("PRESETS: %s is empty - pick a preset, or Back = strip field 4" % source, t)
            return
        self.picker_close(t, "picked preset %d (%s) with %s" % (slot + 1, PRESETS[slot][0], source))
        self.preset_start(slot, "picker, " + source, t)

    def preset_fields(self):
        p = self.picker
        fields = []
        for f in range(KNOBS - 1):
            k = KEYS + f
            if k < len(PRESETS):
                b = p["to"][k]
                fields.append((f, "PRESETS  tap", PRESETS[k][0], ("-> band %d" % b) if b else "all bands in use" if
                               p["known"] else "", "pick", None))
            else:
                fields.append((f, "PRESETS", "", "", "busy", None))
        fields.append((KNOBS - 1, "PRESETS", "Back", "tap = close", "pick", None))
        return fields

    def preset_keys(self):
        """The presets on keys 1-8: the title on two lines (the number on the second: "Low Cut" / "80"), below it the
        band it would go to."""
        p = self.picker
        keys = []
        for i in range(KEYS):
            if i < len(PRESETS):
                title, b = PRESETS[i][0].strip(), p["to"][i]
                label = "\n".join(title.rsplit(" ", 1)) if " " in title else title
                keys.append((label, ("band %d" % b) if b else "all used" if p["known"] else "", "key"))
            else:
                keys.append(("", "", "off"))
        return keys

    def preset_start(self, k, source, t):
        """Preset k picked: every check BEFORE anything changes - a refusal changes nothing in Pro-Q 4 (the log, the window
        and the strip say why). Then the band (preset_band), the waiting AX jobs dropped, a PresetRun (App.tick runs it).
        True = it runs."""
        title = PRESETS[k][0]
        c = frame = band = vals = None
        why = None
        if self.preset is not None:
            why = "preset %s still runs" % self.preset.title
        elif self.fine or self.held():
            why = "let go of Fine first"
        elif self.pending_new is not None:
            why = "still adding band %d" % self.pending_new["band"]
        elif self.suite is not None:
            why = "AudioSuite window in front - presets work in an insert Pro-Q 4 window only"
        elif self.ax is None or self.stepper is None:
            why = "no AX - %s must be allowed under Accessibility" % ax_who()
        elif self.mouse is None or self.screen is None:
            why = "no pointer events (pyobjc Quartz) - the Hz cannot be typed"
        elif self.status(t)[0] != "ready" or self.travel:
            why = "the console is not ready (%s)" % self.status(t)[1]
        if why is None:
            try:
                self.mouse.type_test()
            except Exception as exc:
                why = "Quartz cannot make a click or a key event (%r)" % exc
        if why is None:
            c = self.ax_target(t)
            if c is None:
                why = "AX cannot read the Pro-Q 4 window (%s)" % (self.ax_note or "?")
            elif c.get("windows", 1) != 1:
                why = "%d Pro-Q 4 windows are open - open only ONE" % c.get("windows")
        if why is None:
            frame = self.screen.frame(c["win"])
            if frame is None:
                why = "the Pro-Q 4 window's position cannot be read"
            elif abs(frame[2] - WINDOW_SIZE[0]) > SIZE_TOL or abs(frame[3] - WINDOW_SIZE[1]) > SIZE_TOL:
                why = "Pro-Q 4 window %.0f x %.0f, not %.0f x %.0f - set Pro-Q 4 to 100 %% size" % (
                    frame[2], frame[3], WINDOW_SIZE[0], WINDOW_SIZE[1])
        if why is None:
            front = self.screen.front()
            focused = self.ax.focused_title()
            if front is not True:
                why = "Pro Tools is not the front app - click the Pro-Q 4 window's title bar" if front is False else \
                    "cannot tell whether Pro Tools is the front app"
            elif PLUGIN_MATCH.lower() not in focused.lower() or not focused.lower().startswith("plug"):
                why = "the Pro-Q 4 window is not Pro Tools' focused window - click its title bar"
        if why is None:
            button, key = self.mouse.hands()
            if button is not False:
                why = "a mouse button is held (or that cannot be read)"
            elif key is not False:
                why = "a Mac key (Command, Shift, Option or Control) is held (or that cannot be read)"
        if why is None:
            vals = self.ax_bands(t)
            band = self.preset_band(k, vals)
            if vals is None:
                why = "AX cannot read Pro-Q 4's bands"
            elif band is None:
                why = "all %d bands are in use - nothing added" % MAX_BAND
        if why is not None:
            self.counts["presets refused"] += 1
            self.say("PRESET %s (%s) NOT added - %s. Nothing in Pro-Q 4 changed." % (title, source, why), t)
            self.event("Preset %s not added - %s" % (title, why), t)
            self.preset_note = ("Preset %s not added" % title, why, t + PRESET_NOTE_S)
            return False
        if self.stepper.flush():
            self.say("PRESET: waiting AX steps dropped (the preset first)", t, show=False)
        self.audition_off(t, "preset")
        self.preset_note = self.preset_ignored = None
        self.counts["presets"] += 1
        _, shape, hz, slope, q, want = PRESETS[k]
        self.say("PRESET %s (%s): band %d%s = %s, %s, Q %s, then %d Hz typed (a double-click on its dot, the digits, "
                 "Return). To stop at once: move the mouse." % (title, source, band, "" if band == want else
                                                                 " (band %d is in use: the lowest unused band)" % want,
                                                                 shape, slope, q, hz), t)
        self.event("Preset %s -> band %d" % (title, band), t)
        self.preset = PresetRun(self, k, band, vals, c, frame, source, t)
        self.redraw_all = True
        self.preset.tick(t)
        return True

    def preset_done(self, run, t):
        """The PresetRun ended (done or stopped): the window line; a stop = the strip says why (PRESET_NOTE_S); the watch
        takes a new baseline (the preset's own changes are no window lines)."""
        if self.preset is run:
            self.preset = None
        self.watch_entry = None
        self.ax_read_key = None
        self.redraw_all = True
        if run.ok:
            self.counts["presets done"] += 1
            self.event("Preset %s: band %d %s %s, %s, Q %s" % (run.title, run.band, run.shape, self.preset_hz_text(run),
                                                                run.got.get("Slope", run.slope),
                                                                run.got.get("Q", run.q)), t)
        else:
            self.counts["presets stopped"] += 1
            self.event("Preset %s STOPPED: %s" % (run.title, run.why), t)
            self.preset_note = ("Preset %s stopped" % run.title, run.short or "see the window", t + PRESET_NOTE_S)

    def preset_hz_text(self, run):
        v = run.read("Band %d Frequency" % run.band)[1]
        return v or "%d Hz" % run.hz

    def preset_busy(self, what, t):
        """v0.9.25: True = a preset runs - this SD+ control does nothing (one log line per run); else the strip's preset
        text (a refused / stopped preset) goes away."""
        if self.preset is None:
            self.preset_note = None
            return False
        self.counts["SD+ ignored (preset running)"] += 1
        if self.preset_ignored is not self.preset:
            self.preset_ignored = self.preset
            self.say("%s ignored - preset %s is running (to stop it: move the mouse)" % (what, self.preset.title), t)
        return True

    def preset_banner(self, t):
        """The strip: a running preset (amber), or a refused / stopped one for PRESET_NOTE_S; None = neither."""
        if self.preset is not None:
            return self.preset.banner()
        note = self.preset_note
        if note is not None and t < note[2]:
            return note[0], note[1] if len(note[1]) <= 80 else note[1][:77] + "...", "preset"
        return None

    def suite_field(self, i, kind):
        """v0.7, AudioSuite mode: strip field i, every value from AX (Pro Tools' exact texts)."""
        b = self.suite["band"]
        ready = kind == "ready"

        def onoff(name):
            v = self.axv_get(b, name)[0] if b else None
            return "..." if v is None else ("on" if v >= 1 else "off")

        if self.mode == "dynamics":
            name = self.dyn_row(i)[0]
            title = DYN_SHORT[name]
            bottom = {0: "Dynamics: " + onoff("Dynamics Enabled"), 1: "Spectral: " + onoff("Spectral Enabled"),
                      2: "Audition: " + onoff("Side Chain Audition")}.get(i, "DYNAMICS mode")
        elif i == 3 and self.fine:
            name, title, bottom = "Slope", "SLOPE", "Slope (Fine held)"
        elif i == 3 and KNOB_4 == "shape":
            name, title, bottom = "Shape", "SHAPE", "hold Fine = Slope"
        else:
            name = self.as_row(i)[0]
            title = KNOB_SHORT.get(name, name.upper())
            bottom = {0: "On/Off: " + onoff("Enabled"), 1: "Solo: " + onoff("Solo")}.get(i, "AudioSuite")
        title = "%s  AS band %s" % (title, b if b else "?")
        if b and self.pending_new is None and self.band_unused(b):
            title += " (unused)"
        v, text = self.axv_get(b, name) if b else (None, "")
        value = (text or ("%g" % v if v is not None else "...")) if ready else "..."
        style = "ready" if ready else "busy"
        if self.aim is not None:
            style = "ready" if (i == 3 and KNOB_4 == "shape" and self.aim.state == "on") else "busy"
            if i == FINE_TEST_KNOB:
                title = "FREQ  AS band %s  FINE" % (self.aim.band or "?")
                value = self.aim.freq_text() or "..."
                bottom = {"on Hz": "Fine: %.2f %% per px" % FINE_PCT_PER_PX, "aiming": "Fine: aiming ...",
                          "stopped": "Fine stopped"}.get(self.aim.label(), "Fine")
                style = "ready" if self.aim.state == "on" else "busy"
        elif self.fine and self.fine_note and i == FINE_TEST_KNOB and self.mode == "standard":
            bottom = "Fine: %s" % self.fine_note
        return i, title, value, bottom, style, None

    def v05_field(self, i, title, value, switches, kind):
        """v0.5 strip field i: (title, value, bottom). Dynamics values / Shape come from AX; Slope while Fine is held."""
        short = KNOB_SHORT.get(knob_table()[i][0], "")
        rest = title[len(short):] if title.startswith(short) else ""
        page = self.hui.page
        b = band_of(page) if page else None
        if self.mode == "dynamics":
            name = self.dyn_row(i)[0]
            v, text = self.axv_get(b, name) if b else (None, "")
            shown = (text or ("%g" % v if v is not None else "...")) if kind == "ready" else "..."
            pair = {0: ("Dynamics Enabled", "Dynamics"), 1: ("Spectral Enabled", "Spectral"),
                    2: ("Side Chain Audition", "Audition")}.get(i)
            if pair is None:
                bottom = "DYNAMICS mode"
            else:
                sv = self.axv_get(b, pair[0])[0] if b else None
                bottom = "%s: %s" % (pair[1], "..." if sv is None else ("on" if sv >= 1 else "off"))
            return DYN_SHORT[name] + rest, shown, bottom
        if i == 3:
            if self.fine:
                return "SLOPE" + rest, value, "Slope (Fine held)"
            v, text = self.axv_get(b, "Shape") if b else (None, "")
            text = text or switches[SWITCH_ZONES["next shape"]] or ("%g" % v if v is not None else "...")
            return "SHAPE" + rest, text if kind == "ready" else "...", "hold Fine = Slope"
        bottom = {0: "On/Off: %s" % (switches[SWITCH_ZONES["on off"]] or "..."),
                  1: "Solo: %s" % (switches[SWITCH_ZONES["solo"]] or "...")}.get(i, "")
        return title, value, bottom

    def scroll_unavailable(self):
        """None when this Fine hold may aim at the Hz value; else a short why not."""
        if not FINE_BY_SCROLL:
            return "FINE_BY_SCROLL off"
        if self.test is not None:
            return "Fine test running"
        if self.ax is None:
            return "no AX"
        if self.mouse is None or self.screen is None:
            return "no pointer"
        return None

    def held(self):
        """Fine's Pro Tools switches are on (ALT/FINE held and / or F5 fixed mode), or Fine has (or is getting) the
        pointer on the Hz value: only knob steps go out."""
        return self.alt_held or self.f5_on or self.aim is not None

    def held_what(self):
        if self.aim is not None:
            return "Fine is on Pro-Q 4's Hz value"
        return {(True, True): "F5 fixed mode + ALT/FINE are on", (True, False): "ALT/FINE is held",
                (False, True): "F5 fixed mode is on"}.get((self.alt_held, self.f5_on), "")

    def alt_check(self, t):
        """Fine's switches go on only when nothing else is under way (with F5: in Parameter mode only): while they
        are on the app sends knob steps only. F5 first, then ALT/FINE held (let go in the other order)."""
        if self.suite is not None:               # v0.7: never in AudioSuite mode
            return
        if self.alt_due and not self.held() and self.hui.connected(t) and self.travel is None and \
                self.pending_new is None and self.fix is None and \
                (not FINE_PRESSES_F5 or self.hui.param_mode() is True):
            self.alt_due = False
            if FINE_PRESSES_F5:
                self.f5_press(True)
                self.say("HUI F5 pressed (Fine): plug-in knobs in fixed mode", t)
            if FINE_SENDS_ALT_FINE:
                self.alt_switch(True)
                self.say("HUI ALT/FINE held (Fine)", t)

    def f5_press(self, on):
        """F5 is a toggle (fixed <-> velocity): one press + release. on = the mode the app expects after it."""
        for msg in ([0xB0, 0x0F, ZONE_FKEYS], [0xB0, 0x2F, 0x40 + PORT_F5],
                    [0xB0, 0x0F, ZONE_FKEYS], [0xB0, 0x2F, PORT_F5]):
            self.sender.send(msg)
        self.f5_on = on
        self.counts["F5 presses"] += 1

    def alt_switch(self, on):
        self.sender.send([0xB0, 0x0F, ZONE_KEYS])
        self.sender.send([0xB0, 0x2F, (0x40 if on else 0x00) + PORT_ALT_FINE])
        self.alt_held = on

    # -- Fine test (Terminal key f, v0.3): the app turns knob 2 itself, with and without Fine -----------
    # -- v0.5.1: the Pro-Q 4 test (Terminal t / t<band>): the app presses its own keys and turns its own knobs ------
    def key_for(self, action):
        """Index (0-7) of the key that does action in the current mode, or None."""
        table = KEY_ACTIONS_DYNAMICS if self.mode == "dynamics" else KEY_ACTIONS
        keys = [k for k, a in table.items() if a == action]
        return keys[0] - 1 if keys else None

    def pq4_test_start(self, t, band=None, parts=None):
        """Plan the test; pq4_test_tick() runs it on the worker. Returns a text for Terminal ("" = started)."""
        parts = PQ4_TEST_PARTS if parts is None else parts
        if self.qtest is not None:
            return "Pro-Q 4 test: already running."
        if self.suite is not None:
            return "Pro-Q 4 test: not started - AudioSuite mode (the test uses the HUI console; bring an insert window up)."
        if self.test is not None:
            return "Pro-Q 4 test: not started - the Fine test is running."
        if self.ax is None or self.stepper is None:
            return "Pro-Q 4 test: not started - it needs AX (see the 'AX:' line at the start)."
        if self.fine or any(self.keys_down) or self.picker is not None:
            return "Pro-Q 4 test: not started - let go of the SD+ keys first (and close the Bands picker)."
        if band is not None and not 1 <= band <= MAX_BAND:
            return "Pro-Q 4 test: there is no band %d (1-%d)." % (band, MAX_BAND)
        plan = [("wait", PQ4_TEST_DELAY_S), ("front",), ("ready",)]
        if band:
            plan += [("goto", band), ("ready",)]
        plan += [("start",)]
        g, s = PQ4_TEST_GAP_S, PQ4_TEST_SETTLE_S
        for part in parts:
            plan.append(("part", part))
            if part == "shape" and KNOB_4 == "shape":
                plan += [("shape_up",), ("shape_back",), ("idle",), ("read", "Shape back", ("Shape",))]
            elif part == "switches":
                for action, name in (("on off", "Enabled"), ("solo", "Solo")):
                    plan += [("read", PRESS_LABELS[action] + " before", (name,))]
                    plan += [("tap", action), ("wait", s), ("read", PRESS_LABELS[action] + " 1st press", (name,)),
                             ("tap", action), ("wait", s), ("read", PRESS_LABELS[action] + " 2nd press", (name,))]
            elif part == "dynamics":
                plan += [("mode", "dynamics"), ("wait", s), ("read", "Dynamics values", tuple(DYN_SHORT) +
                                                              tuple(DYN_KEYS.values()) + ("Dynamics Auto",))]
                plan += [("dknob", i) for i in range(KNOBS)]
                for action in ("spectral", "dynamics bypass"):
                    name = DYN_KEYS[action]
                    plan += [("tap", action), ("idle",), ("read", name + " 1st press", (name,)),
                             ("tap", action), ("idle",), ("read", name + " 2nd press", (name,))]
                plan += [("audition",), ("mode", "standard"), ("wait", s)]
            elif part == "mode key":
                plan += [("modehold",)]
            elif part == "fine":
                plan += [("read", "Fine start", ("Frequency", "Slope")), ("fine", True), ("aimwait",)]
                for knob, amount, n in ((2, 1, 3), (4, 1, 2), (2, 1, 3), (2, -1, 3), (4, -1, 2), (2, -1, 3)):
                    plan += [("turn", knob, amount)] * n
                plan += [("wait", g), ("fine", False), ("wait", 0.6), ("read", "Fine end", ("Frequency", "Slope"))]
        plan += [("part", "end"), ("idle",), ("report",)]
        self.qtest = {"plan": plan, "i": 0, "k": 0, "next": t, "band": None, "entry": None, "part": None, "lines": [],
                      "start": {}, "mode0": self.mode, "waiting_since": None, "want": band}
        self.say("PQ4 TEST: starts in %d s - click on Pro Tools now (its Pro-Q 4 window in front, Pro-Q 4 at 100 %%), then "
                 "leave the mouse, the keyboard and the SD+ alone for about %d s. The app presses its own keys and turns "
                 "its own knobs on %s, and puts every value back at the end." % (
                     PQ4_TEST_DELAY_S, 60 + 5 * len(parts), ("band %d" % band) if band else "the band the knobs are on"), t)
        return ""

    def pq4_test_tick(self, t):
        qt = self.qtest
        while qt is not None and qt is self.qtest and t >= qt["next"]:
            if qt["i"] >= len(qt["plan"]):
                self.pq4_test_stop(t, None)
                return
            again = self.pq4_test_step(qt["plan"][qt["i"]], t)
            if qt is not self.qtest or again:
                return
            qt["i"] += 1
            qt["k"] = 0

    def qt_why(self, t):
        """None when the test may press / turn now, else why not."""
        qt = self.qtest
        kind, head, detail = self.status(t)
        if kind != "ready":
            return "%s%s" % (head, (" - " + detail) if detail else "")
        if qt["entry"] is not None and (self.param_entries != qt["entry"] or band_of(self.hui.page) != qt["band"]):
            return "the console is no longer on band %d of the same Pro-Q 4 window" % qt["band"]
        return None

    def qt_read(self, names):
        """{name: (value, value text)} of this band's parameters, read now."""
        qt = self.qtest
        c = self.ax_cache
        out = {}
        for n in names:
            el = c["params"].get("Band %d %s" % (qt["band"], n)) if c else None
            out[n] = (self.ax.number(el), self.ax.text(el, "AXValueDescription")) if el is not None else (None, "")
        return out

    def qt_line(self, text, t):
        self.qtest["lines"].append(text)
        self.say("PQ4 TEST %s" % text, t, show=False)

    def qt_fmt(self, vals):
        return "; ".join("%s %s '%s'" % (n, "?" if v[0] is None else "%g" % v[0], v[1]) for n, v in vals.items())

    def qt_v(self, v):
        return "%s '%s'" % ("?" if v[0] is None else "%g" % v[0], v[1])

    def qt_press(self, i, down, t):
        """The test's own key press (the same path as the SD+'s, without stopping the test)."""
        self.on_key(i, down, t)

    def pq4_test_step(self, step, t):
        """One step of the plan. True = run this step again at qt["next"]."""
        qt = self.qtest
        kind = step[0]
        if kind == "wait":
            if qt["k"] == 0:
                qt["k"] = 1
                qt["next"] = t + step[1]
                return True
        elif kind == "front":
            name = self.front_app() if self.front_app else None
            if name is None or "pro tools" in str(name).lower():
                return False
            if qt["waiting_since"] is None:
                qt["waiting_since"] = t
                self.say("PQ4 TEST: waiting for Pro Tools to be the front app (now: %s) - click on Pro Tools" % name, t)
            if t - qt["waiting_since"] >= FINE_TEST_FRONT_WAIT_S:
                self.pq4_test_stop(t, "Pro Tools was not brought to the front within %d s" % FINE_TEST_FRONT_WAIT_S)
                return False
            qt["next"] = t + 0.2
            return True
        elif kind in ("ready", "idle"):
            busy = self.status(t)[0] != "ready" if kind == "ready" else False
            busy = busy or self.travel is not None or not self.ax_quiet() or self.pending_new is not None
            if busy:
                if qt["k"] == 0:
                    qt["k"] = 1
                    qt["since"] = t
                if t - qt["since"] >= PQ4_TEST_WAIT_S:
                    self.pq4_test_stop(t, "the console / AX did not get ready within %g s (%s)" % (
                        PQ4_TEST_WAIT_S, self.status(t)[1]))
                    return False
                qt["next"] = t + 0.05
                return True
            qt["next"] = t + (PQ4_TEST_SETTLE_S if kind == "idle" else 0)
        elif kind == "goto":
            vals = self.ax_bands(t)
            if vals is not None and vals[step[1] - 1] == 0:
                self.pq4_test_stop(t, "band %d is not in use - start the test on a band in use (t4 = band 4)" % step[1])
                return False
            if band_of(self.hui.page) != step[1]:
                self.goto_band(step[1], "Pro-Q 4 test", t)
            qt["next"] = t + 0.1
        elif kind == "start":
            c = self.ax_target(t, fresh=True)
            if c is None:
                self.pq4_test_stop(t, "AX could not find the Pro-Q 4 window (%s)" % self.ax_note)
                return False
            qt["band"], qt["entry"] = band_of(self.hui.page), self.param_entries
            self.ax_bands(t)
            if self.band_unused(qt["band"]):
                self.pq4_test_stop(t, "band %d is not in use" % qt["band"])
                return False
            qt["start"] = self.qt_read(PQ4_TEST_WATCH)
            self.qt_line("band %d (%s insert %s) start: %s" % (qt["band"], c["track"], c["letter"],
                                                             self.qt_fmt(qt["start"])), t)
        elif kind == "part":
            qt["part"] = step[1]
            if step[1] != "end":
                self.say("PQ4 TEST part: %s" % step[1], t)
        elif kind == "read":
            self.qt_line("%s: %s" % (step[1], self.qt_fmt(self.qt_read(step[2]))), t)
        elif kind == "tap":
            i = self.key_for(step[1])
            if i is None:
                self.qt_line("%s: no key does this in %s mode - skipped" % (step[1], self.mode), t)
                return False
            why = self.qt_why(t)
            if why:
                self.pq4_test_stop(t, why)
                return False
            self.qt_press(i, True, t)
            self.qt_press(i, False, t)
            qt["next"] = t + PQ4_TEST_GAP_S
        elif kind == "turn":
            why = self.qt_why(t)
            if why:
                self.pq4_test_stop(t, why)
                return False
            self.on_turn(step[1] - 1, step[2], t)
            qt["next"] = t + PQ4_TEST_GAP_S
        elif kind == "mode":
            if self.mode != step[1]:
                i = self.key_for("mode")
                if i is None:
                    self.pq4_test_stop(t, "no Mode key in the settings")
                    return False
                self.qt_press(i, True, t)
                self.qt_press(i, False, t)
                if self.mode != step[1]:
                    self.pq4_test_stop(t, "the Mode key did not switch to %s (see the line above)" % step[1])
                    return False
        elif kind == "shape_up":
            if not self.ax_quiet():
                qt["next"] = t + 0.05
                return True
            v, d = self.qt_read(("Shape",))["Shape"]
            seq = qt.setdefault("shapes", [])
            if v is not None and (not seq or seq[-1][0] != v):
                seq.append((v, d))
            end = self.ends.get((qt["entry"], qt["band"], "Shape", 1 if not KNOB_SHAPE_INVERT else -1))
            if (qt["k"] > 0 and (end is not None and end == v or seq and len(seq) < qt["k"] + 1)) or \
                    qt["k"] >= PQ4_SHAPE_MAX:
                qt["shape_steps"] = len(seq) - 1
                self.qt_line("Shape: %s; %s" % (" -> ".join("%g '%s'" % x for x in seq),
                                                "the last shape (one more step did not move)" if end == v else
                                                "stopped after %d clicks (no end found)" % qt["k"]), t)
                return False
            why = self.qt_why(t)
            if why:
                self.pq4_test_stop(t, why)
                return False
            self.on_turn(3, 1, t)
            qt["k"] += 1
            qt["next"] = t + PQ4_TEST_GAP_S
            return True
        elif kind == "shape_back":
            if qt["k"] >= qt.get("shape_steps", 0):
                return False
            if not self.ax_quiet():
                qt["next"] = t + 0.05
                return True
            why = self.qt_why(t)
            if why:
                self.pq4_test_stop(t, why)
                return False
            self.on_turn(3, -1, t)
            qt["k"] += 1
            qt["next"] = t + PQ4_TEST_GAP_S
            return True
        elif kind == "dknob":
            i = step[1]
            name = self.dyn_row(i)[0]
            if not self.ax_quiet():
                qt["next"] = t + 0.05
                return True
            ph = qt["k"]
            if ph == 0:
                v, d = self.qt_read((name,))[name]
                qt["dk"] = {"start": (v, d), "dir": -1 if v is not None and v >= AX_MAX - 10 else 1}
            if ph == 2:
                qt["dk"]["out"] = self.qt_read((name,))[name]
            if ph == 4:
                back = self.qt_read((name,))[name]
                dk = qt["dk"]
                self.qt_line("knob %d %s: %s -> 2 clicks %s -> %s -> 2 clicks back -> %s%s" % (
                    i + 1, name, self.qt_v(dk["start"]), "right" if dk["dir"] > 0 else "left", self.qt_v(dk["out"]),
                    self.qt_v(back), "" if back[0] == dk["start"][0] else "  NOT BACK"), t)
                return False
            why = self.qt_why(t)
            if why:
                self.pq4_test_stop(t, why)
                return False
            self.on_turn(i, qt["dk"]["dir"] * (1 if ph < 2 else -1), t)
            qt["k"] += 1
            qt["next"] = t + PQ4_TEST_GAP_S
            return True
        elif kind == "audition":
            i = self.key_for("audition")
            name = DYN_KEYS["audition"]
            if i is None:
                self.qt_line("Audition: no key in %s mode - skipped" % self.mode, t)
                return False
            if qt["k"] == 0:
                why = self.qt_why(t)
                if why:
                    self.pq4_test_stop(t, why)
                    return False
                qt["aud0"] = self.qt_read((name,))[name]
                self.qt_press(i, True, t)
                qt["k"] = 1
                qt["next"] = t + PQ4_AUDITION_S
                return True
            if qt["k"] == 1:
                qt["aud1"] = self.qt_read((name,))[name]
                self.qt_press(i, False, t)
                qt["k"] = 2
                qt["next"] = t + PQ4_TEST_SETTLE_S
                return True
            if not self.ax_quiet():
                qt["next"] = t + 0.05
                return True
            a2 = self.qt_read((name,))[name]
            self.qt_line("Audition (held %.1f s): %s -> while held %s -> let go %s" % (
                PQ4_AUDITION_S, self.qt_v(qt["aud0"]), self.qt_v(qt["aud1"]), self.qt_v(a2)), t)
        elif kind == "modehold":
            i = self.key_for("mode")
            if i is None:
                self.qt_line("Mode key: none in the settings - skipped", t)
                return False
            if qt["k"] == 0:
                qt["mode_before"] = self.mode
                self.qt_press(i, True, t)
                qt["k"] = 1
                qt["next"] = t + FAB_Q4_HOLD_S + 0.3
                return True
            fired = self.mode_key_fired
            self.qt_press(i, False, t)
            self.qt_line("Mode key held %.1f s: Fab Q4 %s, mode %s" % (
                FAB_Q4_HOLD_S + 0.3, "fired" if fired else "NOT fired", "unchanged" if self.mode ==
                qt["mode_before"] else "CHANGED to " + self.mode), t)
            qt["next"] = t + PQ4_TEST_SETTLE_S
        elif kind == "fine":
            i = self.key_for("fine")
            if i is None:
                self.qt_line("Fine: no Fine key in the settings - skipped", t)
                qt["i"] = next(n for n, x in enumerate(qt["plan"]) if x == ("fine", False))
                return False
            self.qt_press(i, step[1], t)
            qt["fine_t"] = t
        elif kind == "aimwait":
            if self.aim is not None and self.aim.state == "on":
                self.qt_line("Fine: on the Hz value after %d ms" % ms(t - qt["fine_t"]), t)
                return False
            if self.aim is None or self.aim.stopped() or t - qt["fine_t"] >= PQ4_TEST_WAIT_S:
                self.qt_line("Fine + Slope: SKIPPED - not on the Hz value (%s)" % (
                    self.fine_note or (self.aim.why if self.aim else None) or "not within %g s" % PQ4_TEST_WAIT_S), t)
                qt["i"] = next(n for n, x in enumerate(qt["plan"]) if x == ("fine", False)) - 1
                return False
            qt["next"] = t + 0.05
            return True
        elif kind == "report":
            end = self.qt_read(PQ4_TEST_WATCH)
            diff = [n for n in PQ4_TEST_WATCH if end[n][0] is not None and qt["start"].get(n, (None,))[0] is not None
                    and end[n][0] != qt["start"][n][0]]
            self.say("PQ4 TEST RESULT - band %d:" % qt["band"], t)
            for line in qt["lines"]:
                self.say("  " + line, t)
            # same step, other text (round 35b: '0.00 dB' -> '+0.04 dB', '1029.4 Hz' -> '1029.6 Hz'): said, not an error
            texts = [n for n in PQ4_TEST_WATCH if n not in diff and end[n][1] and qt["start"].get(n, (None, None))[1]
                     and end[n][1] != qt["start"][n][1]]
            back = "every value is back where it started"
            if texts:
                back += " (same steps; Pro-Q 4's text a hair off: %s - Pro Tools' 720-step grid)" % "; ".join(
                    "%s '%s' (was '%s')" % (n, end[n][1], qt["start"][n][1]) for n in texts)
            self.event("Pro-Q 4 test: " + ("every value back" if not diff else "NOT back - see the log"), t)
            self.say("  END: %s" % (back if not diff else "NOT back: " + "; ".join(
                "%s '%s' (was '%s')" % (n, end[n][1] or end[n][0], qt["start"][n][1] or qt["start"][n][0])
                for n in diff)), t)
        return False

    def pq4_test_stop(self, t, why):
        """End the test: keys it holds are let go (Fine: pointer back; Audition: off), Standard mode again."""
        qt = self.qtest
        if qt is None:
            return
        self.qtest = None
        self.mode_key_t = None
        for i in range(KEYS):
            if self.keys_down[i] and self.key_down_action[i] in ("fine", "audition"):
                self.on_key(i, False, t)
            self.keys_down[i] = False
        if qt["mode0"] == "standard" and self.mode == "dynamics" and not self.fine:
            self.toggle_mode(t)
        if why:
            self.event("Pro-Q 4 test STOPPED: %s" % why, t)
            self.say("PQ4 TEST STOPPED (part %s): %s. Nothing more is pressed or turned. Check the band - its start values "
                     "are in the log line 'PQ4 TEST band ... start'." % (qt["part"], why), t)
        else:
            self.say("PQ4 TEST: done.", t)

    def fine_test_start(self, t):
        """Plan: A no Fine, B Fine with F5 + ALT/FINE, C F5 only, D ALT/FINE only (each: FINE_TEST_CLICKS slow clicks
        right, then back), E a quick twist after Fine, then the frequency put back. Returns a text for Terminal."""
        if self.test is not None:
            return "Fine test: already running."
        if self.suite is not None:
            return "Fine test: not started - AudioSuite mode (the test uses the HUI console)."
        if self.ax is None:
            return ("Fine test: not started - it reads Pro-Q 4's exact value through AX, and AX is not available "
                    "(see the 'AX:' line at the start).")
        parts = (("A", "no Fine", None, None), ("B", "Fine with F5 fixed mode + ALT/FINE", True, True),
                 ("C", "Fine with F5 fixed mode only", True, False), ("D", "Fine with ALT/FINE only (as in v0.1)", False, True))
        plan = [("wait", FINE_TEST_DELAY_S), ("front",), ("check",)]
        for code, label, f5, alt in parts:
            plan.append(("part", code, label))
            if f5 is not None:
                plan += [("set", f5, alt), ("fine", True), ("wait", 0.5), ("held", f5, alt)]
            plan += [("clicks",), ("mark", "right"), ("back",), ("mark", "back")]
            if f5 is not None:
                plan += [("fine", False), ("wait", 0.5), ("mark", "after Fine")]
        plan += [("restore",), ("part", "E", "a quick twist after Fine (the knobs must be back to normal)"),
                 ("fast", 1), ("wait", 0.6), ("mark", "right"), ("fast", -1), ("wait", 0.6), ("mark", "back"),
                 ("put_back",), ("part", "end", "end"), ("report",)]
        self.test = {"plan": plan, "i": 0, "next": t, "saved": (FINE_SENDS_ALT_FINE, FINE_PRESSES_F5), "parts": {},
                     "band": None, "entry": None, "start": None, "k": 0, "done": 0, "part": None, "sent": 0,
                     "waiting_since": None}
        secs = int(FINE_TEST_DELAY_S + 4 * (2 * FINE_TEST_CLICKS * FINE_TEST_GAP_S + 1.5) + 5)
        self.say("FINE TEST: starts in %d s - click on Pro Tools now (its Pro-Q 4 window must show), then leave the mouse, "
                 "the keyboard and the SD+ alone for about %d s. Knob 2 (Frequency) of the band the knobs are on: %d slow "
                 "clicks right and back per part, then the frequency is put back." % (
                     FINE_TEST_DELAY_S, secs, FINE_TEST_CLICKS), t)
        return ""

    def fine_test_tick(self, t):
        ft = self.test
        while ft is not None and ft is self.test and t >= ft["next"]:
            if ft["i"] >= len(ft["plan"]):
                self.fine_test_stop(t, None)
                return
            again = self.fine_test_step(ft["plan"][ft["i"]], t)
            if ft is not self.test or again:
                return
            ft["i"] += 1

    def ft_value(self):
        """(AX value, AX value description) of the test band's Frequency, or (None, "")."""
        ft = self.test
        c = self.ax_cache
        if ft is None or c is None or ft["band"] is None or c.get("entry") != self.param_entries:
            return None, ""
        el = c["params"].get("Band %d %s" % (ft["band"], AX_PARAM_NAMES[FINE_TEST_KNOB]))
        return self.ax.number(el), self.ax.text(el, "AXValueDescription")

    def ft_ready(self, t):
        """None when the test may send now, else why not."""
        ft = self.test
        kind, head, detail = self.status(t)
        if kind != "ready":
            return "%s%s" % (head, (" - " + detail) if detail else "")
        if self.param_entries != ft["entry"] or band_of(self.hui.page) != ft["band"]:
            return "the console is no longer on band %d of the same Pro-Q 4 window" % ft["band"]
        return None

    def ft_fine(self, down, t):
        keys = [k for k, a in KEY_ACTIONS.items() if a == "fine"]
        if keys:
            self.on_key(keys[0] - 1, down, t)
        else:
            self.fine_key(down, t)

    def ft_turn(self, amount, t):
        ft = self.test
        u0 = self.counts["knob units"]
        self.on_turn(FINE_TEST_KNOB, amount, t)
        sent = self.counts["knob units"] - u0
        if sent == 0:
            self.fine_test_stop(t, "a knob step was not sent (the line above says why)")
            return
        sign = 1 if amount > 0 else -1
        if knob_table()[FINE_TEST_KNOB][3]:
            sign = -sign
        ft["sent"] += sign * sent

    def fine_test_step(self, step, t):
        """One step of the plan. True = run this step again at ft["next"]."""
        ft = self.test
        kind = step[0]
        if kind == "wait":
            ft["next"] = t + step[1]
        elif kind == "front":
            name = self.front_app() if self.front_app else None
            if name is None or "pro tools" in name.lower():
                self.say("FINE TEST: %s - running" % ("Pro Tools is in front" if name else "the front app cannot be read"), t)
                ft["waiting_since"] = None
                return False
            if ft["waiting_since"] is None:
                ft["waiting_since"] = t
                self.say("FINE TEST: waiting for Pro Tools to be the front app (now: %s) - click on Pro Tools" % name, t)
            if t - ft["waiting_since"] >= FINE_TEST_FRONT_WAIT_S:
                self.fine_test_stop(t, "Pro Tools was not brought to the front within %d s" % FINE_TEST_FRONT_WAIT_S)
                return False
            ft["next"] = t + 0.2
            return True
        elif kind == "check":
            if ft["waiting_since"] is None:
                ft["waiting_since"] = t
            k, head, detail = self.status(t)
            if k != "ready":
                if t - ft["waiting_since"] >= FINE_TEST_READY_WAIT_S:
                    self.fine_test_stop(t, "the console is not ready: %s%s" % (head, (" - " + detail) if detail else ""))
                    return False
                ft["next"] = t + 0.1
                return True
            ft["waiting_since"] = None
            if self.ax_target(t, fresh=True) is None:
                self.fine_test_stop(t, "AX could not find the Pro-Q 4 window (%s)" % self.ax_note)
                return False
            ft["band"] = band_of(self.hui.page)
            ft["entry"] = self.param_entries
            self.ax_bands(t)
            if self.band_unused(ft["band"]):
                self.fine_test_stop(t, "band %d is not in use - put the knobs on a band in use (near 1 kHz) and "
                                       "start the test again" % ft["band"])
                return False
            v, desc = self.ft_value()
            if v is None:
                self.fine_test_stop(t, "\"Band %d Frequency\" cannot be read through AX" % ft["band"])
                return False
            if v + FINE_TEST_ROOM > 719 or v < 15:
                self.fine_test_stop(t, "band %d's frequency (AX %g) is too close to an end - use a band near 1 kHz" % (
                    ft["band"], v))
                return False
            ft["start"] = v
            self.say("FINE TEST: band %d Frequency starts at AX %g%s; strip '%s'" % (
                ft["band"], v, (" (%s)" % desc) if desc else "", (self.hui.values()[FINE_TEST_KNOB] or "").strip()), t)
        elif kind == "part":
            v, _ = self.ft_value()
            ft["part"] = step[1]
            ft["k"] = ft["done"] = ft["sent"] = 0
            ft["parts"][step[1]] = {"label": step[2], "start": v}
            if step[1] != "end":
                self.say("FINE TEST %s: %s" % (step[1], step[2]), t)
        elif kind == "set":
            g = globals()
            g["FINE_PRESSES_F5"], g["FINE_SENDS_ALT_FINE"] = step[1], step[2]
        elif kind == "restore":
            g = globals()
            g["FINE_SENDS_ALT_FINE"], g["FINE_PRESSES_F5"] = ft["saved"]
        elif kind == "fine":
            self.ft_fine(step[1], t)
        elif kind == "held":
            if (self.f5_on, self.alt_held) != (step[1], step[2]):
                self.fine_test_stop(t, "Fine's switches did not go on as planned (F5 %s, ALT/FINE %s; wanted %s / %s)" % (
                    self.f5_on, self.alt_held, step[1], step[2]))
                return False
        elif kind in ("clicks", "back"):
            why = self.ft_ready(t)
            if why:
                self.fine_test_stop(t, why)
                return False
            if kind == "clicks":
                v, _ = self.ft_value()
                p0 = ft["parts"][ft["part"]]["start"]
                if v is not None and p0 is not None and abs(v - p0) > FINE_TEST_MAX_MOVE and ft["k"] < FINE_TEST_CLICKS:
                    self.say("FINE TEST %s: moved %+g units after %d clicks - more than %d: going back now" % (
                        ft["part"], v - p0, ft["k"], FINE_TEST_MAX_MOVE), t)
                    ft["done"], ft["k"] = ft["k"], 0
                    return False
            n = FINE_TEST_CLICKS if kind == "clicks" else ft["done"]
            if ft["k"] >= n:
                if kind == "clicks":
                    ft["done"] = ft["k"]
                ft["k"] = 0
                return False
            self.ft_turn(1 if kind == "clicks" else -1, t)
            if ft is not self.test:
                return False
            ft["k"] += 1
            ft["next"] = t + FINE_TEST_GAP_S
            return True
        elif kind == "fast":
            reports, size, gap = FINE_TEST_FAST
            why = self.ft_ready(t)
            if why:
                self.fine_test_stop(t, why)
                return False
            if ft["k"] >= reports:
                ft["k"] = 0
                return False
            self.ft_turn(step[1] * size, t)
            if ft is not self.test:
                return False
            ft["k"] += 1
            ft["next"] = t + gap
            return True
        elif kind == "mark":
            v, desc = self.ft_value()
            if v is None:
                self.fine_test_stop(t, "the AX value cannot be read any more")
                return False
            p = ft["parts"][ft["part"]]
            p[step[1]] = v
            p["sent " + step[1]] = ft["sent"]
            p["clicks"] = ft["done"]
            self.say("FINE TEST %s %s: AX %g (%+g)%s; strip '%s'; units sent %+d" % (
                ft["part"], step[1], v, v - p["start"] if p["start"] is not None else 0, (" (%s)" % desc) if desc else "",
                (self.hui.values()[FINE_TEST_KNOB] or "").strip(), ft["sent"]), t)
        elif kind == "put_back":
            v, _ = self.ft_value()
            steps = int(round(v - ft["start"])) if v is not None else 0
            if steps == 0:
                self.say("FINE TEST: back at the start (AX %g)" % v, t)
            elif abs(steps) <= FINE_TEST_PUT_BACK_MAX:
                self.say("FINE TEST: AX %g, start %g - putting it back: %d single step(s)" % (v, ft["start"], abs(steps)), t)
                sign = -1 if steps > 0 else 1
                at = ft["i"] + 1
                ft["plan"][at:at] = [("raw", sign)] * abs(steps) + [("wait", 0.6)]
            else:
                self.say("FINE TEST: AX %g, start %g - off by more than %d units: NOT put back by the app - check "
                         "Pro-Q 4's frequency" % (v, ft["start"], FINE_TEST_PUT_BACK_MAX), t)
        elif kind == "raw":
            why = self.ft_ready(t)
            if why:
                self.fine_test_stop(t, why)
                return False
            self.send_knob(FINE_TEST_KNOB, step[1])
            ft["next"] = t + 0.25
        elif kind == "report":
            for line in self.fine_test_report():
                self.say(line, t)
        return False

    def fine_test_report(self):
        ft = self.test
        P = ft["parts"]

        def moved(code, what):
            p = P.get(code) or {}
            if p.get("start") is None or p.get(what) is None:
                return None
            return p[what] - p["start"]

        def fmt(x):
            return "?" if x is None else "%+g" % x

        lines = ["FINE TEST RESULT - band %d Frequency in AX units (1 unit = about 1.1 %% near 1 kHz; 10 slow clicks "
                 "without Fine = +10):" % ft["band"]]
        for code in "ABCD":
            p = P.get(code) or {}
            lines.append("  %s  %-36s %2d clicks right: %s, back: %s" % (
                code, p.get("label", "?"), p.get("clicks", 0), fmt(moved(code, "right")), fmt(moved(code, "back"))))
        e = P.get("E") or {}
        lines.append("  E  quick twist after Fine:  sent %+d units, moved %s; back: %s" % (
            e.get("sent right", 0), fmt(moved("E", "right")), fmt(moved("E", "back"))))
        end = (P.get("end") or {}).get("start")
        lines.append("  End: AX %s, start %g%s" % ("?" if end is None else "%g" % end, ft["start"],
                     " - back where it started" if end is not None and abs(end - ft["start"]) < 0.5 else
                     " - NOT back where it started: check Pro-Q 4's frequency"))
        a, a_clicks = moved("A", "right"), (P.get("A") or {}).get("clicks", 0)
        if a is None or a_clicks == 0 or a < 0.5 * a_clicks:
            lines.append("VERDICT: part A (no Fine) moved %s for %d clicks - not the expected +%d: the test cannot judge "
                         "Fine. Tell me." % (fmt(a), a_clicks, a_clicks))
            return lines
        per_a = a / float(a_clicks)
        finer = []
        for code in "BCD":
            p = P.get(code) or {}
            r, n = moved(code, "right"), p.get("clicks", 0)
            if r is None or n == 0:
                lines.append("VERDICT %s: no result" % code)
                continue
            per = r / float(n)
            if per < 0.6 * per_a:
                finer.append(code)
                lines.append("VERDICT %s: FINER - %.2f units per click (without Fine %.2f)" % (code, per, per_a))
            else:
                lines.append("VERDICT %s: not finer - %.2f units per click (without Fine %.2f)" % (code, per, per_a))
        if not finer:
            lines.append("VERDICT: no Fine variant gave finer steps than 1 unit per click.")
        sent_e, moved_e = e.get("sent right", 0), moved("E", "right")
        if sent_e and moved_e is not None and abs(moved_e) < 0.8 * abs(sent_e):
            lines.append("WARNING E: after Fine the knob moved %s for %+d units sent - Pro Tools may still be in F5 fixed "
                         "mode. Tell me before using the knobs." % (fmt(moved_e), sent_e))
        elif moved_e is not None:
            lines.append("E: the knobs are back to normal after Fine (sent %+d, moved %s)." % (sent_e, fmt(moved_e)))
        return lines

    def fine_test_stop(self, t, why):
        ft = self.test
        if ft is None:
            return
        self.test = None
        if self.fine:
            self.ft_fine(False, t)
        g = globals()
        g["FINE_SENDS_ALT_FINE"], g["FINE_PRESSES_F5"] = ft["saved"]
        if why:
            self.say("FINE TEST STOPPED: %s. The test sends nothing more.%s" % (
                why, (" Pro-Q 4's frequency started at AX %g - check it." % ft["start"]) if ft["start"] is not None else ""), t)
        else:
            self.say("FINE TEST: done.", t)

    def release_fine(self, t):
        """At quit: never leave Pro Tools with ALT/FINE held or in F5 fixed mode; the pointer back if Fine had it (v0.9.25:
        or a preset - nothing more is clicked or typed)."""
        if self.aim is not None:
            self.aim.quit(t)
            self.aim = None
        if self.preset is not None:
            self.preset.quit(t)
            self.preset = None
        if self.alt_held:
            self.alt_switch(False)
            self.say("HUI ALT/FINE let go (quit)", t)
        if self.f5_on:
            self.f5_press(False)
            self.say("HUI F5 pressed again (quit): plug-in knobs back in velocity mode", t)
        a = self.audition
        if a is not None and self.stepper is not None:     # the AX thread has stopped: switched off right here
            self.audition = None
            res = self.stepper.do({"kind": "switch", "el": a["el"], "want": 0}, None)
            self.say("AUDITION off (quit): %s - reads %s" % (a["name"], res.get("after")), t)

    def on_touch(self, name, value, t):
        x = int(value.get("x", 0))
        if self.preset_busy("the touch strip", t):          # v0.9.25
            return
        if self.picker is not None:
            self.picker_touch(name, value, t)
            return
        if name != "DRAG":
            self.say("TOUCH %s at x %d: does nothing in v0" % (name.lower(), x), t, show=False)
            return
        x2 = int(value.get("x_out", x))
        dx = x2 - x
        if x <= SWIPE_BORDER_PX and dx > 0:
            action, where = SWIPE_IN_FROM_LEFT, "in from the left border"
        elif x >= STRIP_W - SWIPE_BORDER_PX and dx < 0:
            action, where = SWIPE_IN_FROM_RIGHT, "in from the right border"
        else:
            self.say("SWIPE x %d -> %d ignored (only swipes that start at the left or right border count)" % (
                x, x2), t)
            return
        if action is None:
            self.say("SWIPE %s: switched off in the settings" % where, t)
            return
        self.band(action, "swipe " + where, t)

    def band(self, action, source, t):
        self.travel_failed = None            # a band key or swipe starts afresh after a stopped band change
        if self.held():
            self.say("%s (%s) ignored - let go of Fine first (%s)" % (action, source, self.held_what()), t)
            return
        if self.pending_new is not None:
            self.say("%s (%s) ignored - still adding band %d" % (action, source, self.pending_new["band"]), t)
            return
        if not self.can_act(action, t, allow_busy_travel=True):
            return
        h = self.hui
        base = self.travel["target"] if self.travel else h.page
        if self.suite is not None:               # v0.7: the app's own AudioSuite band
            base = 2 * (self.suite["band"] or 1) - 1
        if base % 2 == 0:
            base -= 1
        base = min(base, MAX_PAGE)
        vals = self.ax_bands(t)
        if vals is None:
            target = self.band_v0(action, source, base, t)
        else:
            target = self.band_ax(action, source, band_of(base), vals, t)
        if target is None:
            return
        self.counts[action] += 1
        self.say("%s (%s): band %d -> %d" % (action.upper(), source, band_of(base), band_of(target)), t)
        self.audition_off(t, "band change")
        self.band_go(target, action, t)

    def band_go(self, target, why, t):
        """To band page target: HUI paging (start_travel), or (v0.7, AudioSuite mode) at once - the app's own band."""
        if self.suite is None:
            self.start_travel(target, why, t)
            return
        s = self.suite
        old, s["band"] = s["band"], band_of(target)
        self.suite_band = s["band"]
        if self.stepper is not None:
            self.stepper.flush()
        self.ax_read_key = None
        self.redraw_all = True
        self.say("AUDIOSUITE BAND (%s): band %s -> %d at once" % (why, old, s["band"]), t)
        self.event("band %s -> %d" % (old, s["band"]), t)

    def band_v0(self, action, source, base, t):
        """No AX: every band page, 1-24 (v0)."""
        if action == "next band":
            if base + 2 > MAX_PAGE:
                self.say("%s (%s): band %d is the last band" % (action, source, MAX_BAND), t)
                return None
            return base + 2
        if action == "previous band":
            if base - 2 < 1:
                self.say("%s (%s): already on band 1" % (action, source), t)
                return None
            return base - 2
        if self.on_band(1):
            self.say("%s (%s): already on band 1" % (action, source), t)
            return None
        return 1

    def band_ax(self, action, source, now_band, vals, t):
        """AX: only bands in use; next past the last one in use = a new band. Unreadable counts as in use."""
        in_use = [n for n, v in enumerate(vals, 1) if v != 0]
        listing = ", ".join(str(n) for n in in_use) or "none"
        if action == "next band":
            above = [n for n in in_use if n > now_band]
            if above:
                return 2 * above[0] - 1
            if not NEW_BAND_PAST_LAST:
                self.say("%s (%s): band %d is the last band in use (in use: %s)" % (action, source, now_band, listing), t)
                return None
            self.new_band(vals, now_band, source, t)
            return None
        if action == "previous band":
            below = [n for n in in_use if n < now_band]
            if not below:
                self.say("%s (%s): band %d is the lowest band in use - nothing to do (in use: %s)" % (
                    action, source, now_band, listing), t)
                return None
            return 2 * below[-1] - 1
        if vals[0] == 0:                         # v0.9.7 (user): band 1 unused = add it, as the Bands picker does
            self.say("%s (%s): band 1 is not in use - adding it (in use: %s)" % (action, source, listing), t)
            self.audition_off(t, "band change")
            self.new_band(vals, now_band, source, t, band=1)
            return None
        if self.on_band(1):
            self.say("%s (%s): already on band 1" % (action, source), t)
            return None
        return 1

    def new_band(self, vals, now_band, source, t, band=None):
        """'after highest': the first free band above the highest band in use, else the lowest free band.
        v0.6.2: band = this free band (picked in the Bands picker)."""
        in_use = [n for n, v in enumerate(vals, 1) if v != 0]
        free = [n for n, v in enumerate(vals, 1) if v == 0]
        top = max(in_use) if in_use else 0
        pick = ([band] if band in free else []) if band is not None else ([n for n in free if n > top] or free)
        if not pick:
            self.say("NEW BAND (%s): all %d bands are in use - nothing added" % (source, MAX_BAND), t)
            return
        n = pick[0]
        el = self.ax_cache["params"].get("Band %d Used" % n) if self.ax_cache else None
        if not self.ax.step(el, "AXIncrement"):
            self.say("NEW BAND (%s): could not switch band %d on through AX - the knobs stay on band %d" % (
                source, n, now_band), t)
            return
        self.counts["new bands"] += 1
        self.pending_new = {"band": n, "t": t, "from": now_band, "el": el}
        self.say("NEW BAND (%s): band %d switched on in Pro-Q 4 (in use before: %s)" % (
            source, n, ", ".join(str(b) for b in in_use) or "none"), t)
        self.check_new(t)

    def check_new(self, t):
        pn = self.pending_new
        if pn is None:
            return
        v = self.ax.number(pn["el"])
        if v is not None and v >= 1:
            self.pending_new = None
            if self.ax_used is not None:
                self.ax_used[pn["band"] - 1] = v
            target = 2 * pn["band"] - 1
            more = self.enable_new(pn["band"], t)
            if self.on_band(pn["band"]):
                self.say("NEW BAND: band %d reads Used 1 - the knobs are on it" % pn["band"], t)
                self.event("band %d added%s" % (pn["band"], more), t)
                self.watch_note("Band %d Used" % pn["band"], v, "", self.param_entries)
            else:
                self.say("NEW BAND: band %d reads Used 1 - going there" % pn["band"], t)
                self.event("band %d added%s" % (pn["band"], more), t)
                self.watch_note("Band %d Used" % pn["band"], v, "", self.param_entries)
                self.band_go(target, "new band", t)
        elif t - pn["t"] >= NEW_BAND_CONFIRM_S:
            self.pending_new = None
            self.say("NEW BAND: did NOT add band %d (Pro-Q 4 still reads Used %s) - the knobs stay on band %d" % (
                pn["band"], "?" if v is None else "%g" % v, pn["from"]), t)
            self.event("did NOT add band %d" % pn["band"], t)

    def enable_new(self, n, t):
        """v0.6.2: a new band that comes back switched OFF (Pro-Q 4 keeps a removed band's settings) is switched on
        through AX ("Band n Enabled" up, read back), so it is active at once. Returns a note for the window line."""
        c = self.ax_cache
        el = c["params"].get("Band %d Enabled" % n) if c else None
        v = self.ax.number(el) if el is not None else None
        if v is None:
            self.say("NEW BAND: band %d - its On/Off cannot be read through AX, left as it is" % n, t)
            return ""
        if v >= 1:
            return ""
        if self.ax.step(el, "AXIncrement") and (self.ax.number(el) or 0) >= 1:
            self.counts["new bands switched on"] += 1
            self.watch_note("Band %d Enabled" % n, 1, "", self.param_entries)
            self.say("NEW BAND: band %d came back switched OFF - switched it on (Enabled 0 -> 1)" % n, t)
            return " (switched on)"
        self.say("NEW BAND: band %d is switched OFF and could not be switched on through AX - press On/Off" % n, t)
        return " - still OFF, press On/Off"

    # -- v0.7: AudioSuite mode - the HUI console does not follow AudioSuite windows (round 42), so the app does it by AX --
    def suite_status(self):
        s = self.suite
        if s["problem"] is not None:
            return "red", "AudioSuite: " + s["problem"][0], s["problem"][1]
        adding = self.pending_new
        if adding is not None:
            return "busy", "New Band", "adding band %d" % adding["band"]
        return "ready", "AudioSuite band %s" % s["band"], "AudioSuite Pro-Q 4 (AX steps)"

    def suite_poll(self, t):
        """Every AS_POLL_S: which Pro-Q 4 window is in front? Pro Tools' focused window when it is a Pro-Q 4 window,
        else the first Pro-Q 4 window in AXWindows order (front first). An AudioSuite one = AudioSuite mode; an insert
        one (or none) = the HUI console as before."""
        if not AUDIOSUITE or self.ax is None or t < self.suite_due:
            return
        if self.stepper is not None and not self.stepper.idle() and t - self.suite_due < 1.0:
            return                               # (an AX step holds Pro Tools ~50 ms: read after it, at most 1 s late)
        self.suite_due = t + AS_POLL_S
        try:
            wins = self.ax.proq_windows()
            focused = self.ax.focused_title()
        except AxProblem:
            wins, focused = [], ""
            self.suite_due = t + 2.0             # Pro Tools not there: look again in 2 s (each try runs pgrep)
        low = focused.lower()
        front = None
        if PLUGIN_MATCH.lower() in low and low.startswith("plug"):
            front = "insert"
        elif PLUGIN_MATCH.lower() in low and low.replace(" ", "").startswith(AS_TITLE):
            front = "audiosuite"
        elif wins:
            front = wins[0][0]
        suites = [w for kind, w, _ in wins if kind == "audiosuite"]
        seen = (front, tuple(k for k, _, _ in wins), focused)
        if seen != self.suite_seen:
            self.suite_seen = seen
            self.say("WINDOWS: Pro-Q 4 in front = %s (Pro-Q 4 windows, front first: %s; focused window: '%s')" % (
                front or "none", ", ".join(seen[1]) or "none", focused), t, show=False)
        if front != "audiosuite":
            if self.suite is not None:
                self.suite_leave(t, "an insert Pro-Q 4 window is in front" if front else "no AudioSuite window in front")
            return
        if self.suite is None:
            self.suite_enter(t)
        s = self.suite
        if s["target"] is None or len(suites) != 1 or not self.ax.attr(s["target"]["win"], "AXTitle"):
            self.suite_find(t, suites)

    def suite_enter(self, t):
        if self.travel:
            self.end_travel(t, "an AudioSuite window came to the front", False)
        self.fix = None                          # (an INSERT/PARAM press already sent is watched again later)
        self.pending_new = None
        if self.stepper is not None:
            self.stepper.flush()
        self.audition_off(t, "AudioSuite window")
        self.picker_close(t, "AudioSuite window in front")
        if self.twist is not None:
            self.twist_end(t)
        if self.qtest is not None:
            self.pq4_test_stop(t, "an AudioSuite window came to the front")
        if self.test is not None:
            self.fine_test_stop(t, "an AudioSuite window came to the front")
        if self.preset is not None:              # v0.9.25
            self.preset.stop(t, "an AudioSuite window came to the front", "stopped")
        self.suites += 1
        self.suite = {"target": None, "band": None, "entry": ("as", self.suites), "problem": None, "said": None}
        self.ax_read_key = None
        self.redraw_all = True
        self.counts["AudioSuite mode"] += 1
        self.say("AUDIOSUITE MODE: an AudioSuite Pro-Q 4 window is in front - the knobs and keys work on it by AX steps "
                 "(the HUI console stays on the insert; nothing is sent to it)", t)
        self.event("AudioSuite mode", t)

    def suite_leave(self, t, why):
        s = self.suite
        self.suite_band = s["band"] or self.suite_band
        self.pending_new = None
        if self.stepper is not None:
            self.stepper.flush()
        self.audition_off(t, "AudioSuite window gone")
        self.picker_close(t, why)
        self.suite = None
        self.ax_read_key = None
        self.redraw_all = True
        self.say("AUDIOSUITE MODE off (%s) - back to the HUI console" % why, t)
        self.event("HUI mode (insert)", t)

    def suite_find(self, t, suites=None):
        """(Re)reads the AudioSuite Pro-Q 4 window's parameter list into self.suite; None + a red status when it cannot
        (two AudioSuite Pro-Q 4 windows, no parameter list). A window not seen before = a new entry, band chosen again:
        the band last used in AudioSuite mode if it is in use, else the first band in use."""
        s = self.suite
        old = s["target"]
        kept = old is not None and bool(self.ax.attr(old["win"], "AXTitle"))
        problem = c = None
        try:
            if suites is None:
                suites = [w for kind, w, _ in self.ax.proq_windows() if kind == "audiosuite"]
            if len(suites) > 1:
                problem = ("%d AudioSuite windows" % len(suites), "Close all but one AudioSuite Pro-Q 4 window")
            elif not suites:
                problem = ("window not found", "Bring the AudioSuite Pro-Q 4 window to the front")
            else:
                c = self.ax.find_suite(suites[0], 1)
        except AxProblem as exc:
            problem = ("cannot read the window", str(exc))
        if problem is not None:
            s["target"], s["problem"] = None, problem
            if s["said"] != problem:
                s["said"] = problem
                self.say("AUDIOSUITE: %s - %s" % problem, t)
            return None
        s["problem"] = s["said"] = None
        if not kept:
            self.suites += 1
            s["entry"] = ("as", self.suites)
        c["entry"] = s["entry"]
        s["target"] = c
        if not kept or s["band"] is None:
            vals = [self.ax.number(c["params"].get("Band %d Used" % n)) for n in range(1, MAX_BAND + 1)]
            in_use = [n for n, v in enumerate(vals, 1) if v != 0]
            last = self.suite_band
            s["band"] = last if last in in_use else (in_use[0] if in_use else 1)
            self.suite_band = s["band"]
            self.ax_used, self.ax_used_entry = vals, s["entry"]
            self.say("AUDIOSUITE: window read (%d parameters); bands in use %s - the knobs are on band %d%s" % (
                len(c["params"]), ", ".join(str(n) for n in in_use) or "none", s["band"],
                " (the band used last)" if last == s["band"] else ""), t)
        self.redraw_all = True
        return c

    # -- AX: the Pro-Q 4 window the console edits ----------------------------------------
    def ax_say(self, key, text, t):
        if key != self.ax_note:
            self.ax_note = key
            self.say(text, t)

    def ax_target(self, t, fresh=False):
        """The Pro-Q 4 window the console edits (cached for this Parameter-mode entry), or None."""
        if self.ax is None:
            return None
        if self.suite is not None:               # v0.7: the AudioSuite window
            c = self.suite["target"]
            if not fresh and c is not None and self.ax.attr(c["win"], "AXTitle"):
                return c
            return self.suite_find(t)
        c = self.ax_cache
        if not fresh and c is not None and c["entry"] == self.param_entries and self.ax.attr(c["win"], "AXTitle"):
            return c
        m = re.search(r"\(Ins\s*(\d+)\)", self.hui.plugin or "")
        ins = int(m.group(1)) if m else None
        t0 = time.perf_counter()
        try:
            c = self.ax.find(self.hui_track if self.hui_track_fresh else None, ins)
        except AxProblem as exc:
            self.ax_cache = None
            self.ax_say(str(exc), "AX: %s - the band keys step through every band (as in v0)" % exc, t)
            return None
        c["entry"] = self.param_entries
        self.ax_cache = c
        # v0.9.30 (session 72, the colleague's Mac: Synk 1's window, then Reference Audio's - Pro Tools showed no new
        # Insert screen, so the old name "Synk 1" was compared with the new window = all bands, as in v0): the Insert
        # screen's name counts for the first window found after it; from then on the console follows the front window.
        if c["track"]:
            self.hui_track = c["track"]
        self.hui_track_fresh = False
        self.ax_say("found %s %s" % (c["track"], c["letter"]),
                    "AX: the console's Pro-Q 4 = window of %s, insert %s (%d Pro-Q 4 window(s), %d parameters, %d ms)" % (
                        c["track"] or "?", c["letter"] or "?", c["windows"], len(c["params"]),
                        ms(time.perf_counter() - t0)), t)
        return c

    def ax_bands(self, t):
        """"Band n Used" of bands 1-24 (None = unreadable), or None without AX. All 0 / unreadable = the
        elements may be stale (a reopened window reads 0, round 24.3): find the window again once."""
        if self.ax is None:
            return None
        vals = None
        for fresh in (False, True):
            c = self.ax_target(t, fresh)
            if c is None:
                return None
            vals = [self.ax.number(c["params"].get("Band %d Used" % n)) for n in range(1, MAX_BAND + 1)]
            if any(v for v in vals):
                break
        self.ax_used = vals
        self.ax_used_entry = self.param_entries
        in_use = ", ".join(str(n) for n, v in enumerate(vals, 1) if v != 0) or "none"
        if (c["track"], c["letter"], in_use) != self.ax_in_use_said:
            self.ax_in_use_said = (c["track"], c["letter"], in_use)
            self.say("AX: bands in use: %s" % in_use, t, show=False)
        return vals

    def band_unused(self, band):
        return (self.ax_used is not None and self.ax_used_entry == self.param_entries and 1 <= band <= MAX_BAND
                and self.ax_used[band - 1] == 0)

    def fab_q4(self, t):
        h = self.hui
        if self.held():
            self.say("FAB Q4 ignored - let go of Fine first (%s)" % self.held_what(), t)
            return
        if self.suite is not None:               # v0.7: nothing to the HUI console - read the AudioSuite window again
            self.redraw_all = True
            self.counts["fab q4"] += 1
            self.suite_find(t)
            kind, head, detail = self.status(t)
            self.say("FAB Q4 (AudioSuite mode): nothing sent to the HUI console; the AudioSuite window read again. "
                     "Now: %s%s" % (head, (" - " + detail) if detail else ""), t)
            return
        self.travel_failed = None
        self.redraw_all = True
        self.counts["fab q4"] += 1
        if not h.connected(t):
            self.say("FAB Q4: nothing sent - Pro Tools is not connected", t)
            return
        if h.param_mode() is True and not h.rows()[0].startswith("Insert"):
            kind, head, detail = self.status(t)
            self.say("FAB Q4: in Parameter mode (no INSERT/PARAM press - it is a toggle); redrawn. Now: %s%s" % (
                head, (" - " + detail) if detail else ""), t)
            return
        if self.fix is not None:
            self.say("FAB Q4: INSERT/PARAM already pressed - waiting for the light", t)
            return
        text = " ".join(h.rows()).lower()
        for needle, head, detail in RED_TEXTS:
            if needle in text:
                self.say("FAB Q4: not pressed - %s" % head, t)
                return
        self.press_insert_param(t, auto=False)

    def press_insert_param(self, t, auto):
        if self.hui_blocked("INSERT/PARAM"):
            return
        self.press_button(PORT_INSERT_PARAM)
        self.fix = {"t": t, "auto": auto, "row1": self.hui.rows()[0]}
        self.counts["INSERT/PARAM presses"] += 1
        self.say("INSERT/PARAM pressed once (%s; row 1 '%s')" % (
            "by itself: the console was in Insert mode" if auto else "Fab Q4 key", self.hui.rows()[0].strip()), t)

    # -- the clock ----------------------------------------------------------------------
    def ax_recheck(self, t):
        """v0.9.16: AX was not allowed at start (macOS: the app is not switched on under Accessibility) - ask macOS again
        every AX_RECHECK_S (line 295), without its question. Allowed now = AX, Fine's pointer and the AX thread start
        here (ax_later, made by run()), no reopen. Not while Fine is held (that hold keeps its HUI Fine)."""
        if self.ax is not None or self.ax_later is None or not AX_RECHECK_S:
            return
        if self.ax_recheck_due is None:
            self.ax_recheck_due = t + AX_RECHECK_S
        if t < self.ax_recheck_due or self.fine:
            return
        self.ax_recheck_due = t + AX_RECHECK_S
        try:
            got = self.ax_later()
        except Exception as exc:
            self.ax_later = None
            self.say("AX: asking macOS again failed (%r) - no more tries; quit FabPL and open it again" % exc, t)
            return
        if got is None:
            return
        ax, mouse, screen, stepper, note = got
        self.ax_later = None
        self.ax, self.mouse, self.screen = ax, mouse, screen
        self.stepper = stepper if stepper is not None else AxStepper(ax, self.handle, self.clock, threaded=False)
        self.ax_cache = None
        self.ax_used = None
        self.redraw_all = True
        self.say("AX: ready now - %s was allowed under Accessibility while FabPL ran: the Band Picker, Range, Shape, "
                 "Dynamics%s work without a reopen" % (ax_who(), (" and Fine by scrolls" if mouse else
                                                                   " (Fine: %s - 1 HUI unit per click)" % note)), t)
        self.event("Accessibility allowed - AX ready", t)

    def tick(self, t):
        h = self.hui
        if h.reconnects != self.reconnects:      # Pro Tools came back: nothing from before counts
            self.reconnects = h.reconnects
            self.travel = None
            self.travel_failed = None
            self.fix = None
            self.fix_failed_row1 = None
            self.redraw_all = True
            self.alt_held = False                # a restarted Pro Tools holds no switch
            if self.f5_on:                       # ... and is assumed back in velocity mode (not known for sure)
                self.say("Pro Tools came back while Fine had F5 on - assumed back in velocity mode", t)
            self.f5_on = False
            self.alt_due = self.fine and (FINE_SENDS_ALT_FINE or FINE_PRESSES_F5)
            self.pending_new = None
            self.twist = None
            self.ax_cache = None
            self.hui_track = None
            self.hui_track_fresh = False
            self.audition = None                # (its element belonged to the Pro Tools that went away)
            if self.stepper is not None:
                self.stepper.flush()
            self.picker_close(t, "Pro Tools came back")
            if self.preset is not None:          # v0.9.25
                self.preset.stop(t, "Pro Tools came back (restarted?)", "stopped")
        h.expire(t)
        name = h.settle_plugin(t)
        if name:
            self.say("Plug-in in front: %s" % name, t)
        rows = h.display_due(t)
        if rows:
            self.say("DISPLAY |%s|" % rows[0], t, show=False)
            self.say("        |%s|" % rows[1], t, show=False)
        row1 = h.rows()[0]
        if row1.startswith("Insert"):
            m = re.match(r"^Insert\s+\d+\s*-\s*\d+\s+(\S.*?)\s*$", row1)
            if m:
                self.hui_track, self.hui_track_fresh = m.group(1), True
        pm = h.param_mode() is True
        if pm and not self.was_param:
            self.hui_entries += 1                # a new Parameter-mode entry (window switch): find the window again
        self.was_param = pm
        self.ax_recheck(t)                       # v0.9.16: Accessibility allowed while FabPL runs = AX starts now
        self.suite_poll(t)                       # v0.7: an AudioSuite Pro-Q 4 window in front = AudioSuite mode
        if self.stepper is not None and not self.stepper.threaded:
            self.stepper.pump(t)                 # (the bench: no AX thread)
        self.watch(t)                            # v0.6.1: Pro-Q 4's values for the window (read on the AX thread)
        if self.mode_key_t is not None and not self.mode_key_fired and t - self.mode_key_t >= FAB_Q4_HOLD_S:
            self.mode_key_fired = True
            self.say("MODE key held %.1f s = Fab Q4" % FAB_Q4_HOLD_S, t)
            self.fab_q4(t)
        if self.picker is not None and self.picker["entry"] != self.param_entries:
            self.picker_close(t, "another Pro-Q 4 window came to the front")
        self.picker_follow(t)                    # v0.9.30: ... inside Parameter mode = the picker made again for it
        a = self.audition
        if a is not None and (a["entry"] != self.param_entries or self.mode != "dynamics" or
                              (self.cur_band() is not None and self.cur_band() != a["band"])):
            self.audition_off(t, "the band or window changed")
        hui = self.suite is None                 # v0.7: nothing goes to the HUI console in AudioSuite mode
        if hui:
            self.check_fix(t)
        self.check_new(t)
        if hui:
            self.check_travel(t)
            self.check_page(t)
            self.alt_check(t)
        if self.aim is not None:
            self.aim.tick(t)
        if self.preset is not None:              # v0.9.25
            self.preset.tick(t)
        self.fine_test_tick(t)
        self.pq4_test_tick(t)
        self.ax_reads(t)
        if self.twist is not None and not self.fine and t - self.twist["last"] >= TWIST_END_S:
            self.twist_end(t)                    # (a twist with Fine held ends when Fine is let go)
        self.note_state(t)

    def check_fix(self, t):
        h = self.hui
        if self.fix is not None:
            if h.param_mode() is True:
                self.say("Parameter mode %d ms after the press" % ms(t - self.fix["t"]), t)
                self.fix = None
                self.fix_failed_row1 = None
            elif t - self.fix["t"] >= MODE_FIX_WAIT_S:
                self.say("INSERT/PARAM was pressed, but the light did not come on within %.1f s. No second press "
                         "by itself (it is a toggle): press Fab Q4." % MODE_FIX_WAIT_S, t)
                self.fix_failed_row1 = h.rows()[0]
                self.fix = None
            return
        if not h.connected(t) or h.param_mode() is True:
            if h.param_mode() is True:
                self.fix_failed_row1 = None
            return
        row1 = h.rows()[0]
        if self.fix_failed_row1 is not None:
            if row1 == self.fix_failed_row1:
                return
            self.fix_failed_row1 = None          # a new Insert screen: one automatic press again
        if not row1.startswith("Insert") or not h.quiet(t):
            return
        text = " ".join(h.rows()).lower()
        if any(needle in text for needle, _, _ in RED_TEXTS):
            return
        if self.held():                          # no INSERT/PARAM with Fine's switches on: after Fine is let go
            return
        self.press_insert_param(t, auto=True)

    def check_page(self, t):
        """Idle on a page that is not a band page (an even page, or past band 24) -> go to the band page."""
        h = self.hui
        if self.travel or self.travel_failed or self.held() or not h.connected(t) or h.param_mode() is not True:
            return
        if h.page is None or h.plugin is None or PLUGIN_MATCH not in h.plugin:
            return
        if h.page % 2 == 1 and h.page <= MAX_PAGE:
            return
        target = min(h.page - 1 if h.page % 2 == 0 else h.page, MAX_PAGE)
        self.say("On page %d (not a band page) - going to page %d (band %d)" % (h.page, target, band_of(target)), t)
        self.start_travel(target, "correction", t)

    # -- band changes: closed loop, every message waits for the page number --------------
    def start_travel(self, target, why, t):
        if self.travel:
            self.travel["target"] = target
            return
        page = self.hui.page
        self.travel_failed = None
        self.travel = {"target": target, "start": page, "t0": t, "why": why, "sent": 0, "lost": 0, "misses": 0,
                       "pauses": 0, "trail": [str(page)], "pending": None, "wait_until": None}
        self.check_travel(t)

    def scroll(self, direction, size, t, turn=False):
        """One page message. Pro Tools starts a new run after RUN_PAUSE_MS without one, or on a direction change."""
        if direction != self.run_dir or t - self.last_scroll >= RUN_PAUSE_MS / 1000.0:
            self.run_dir = direction
            self.run_msgs = 0
            self.run_used = 0
        self.run_msgs += 1
        self.last_scroll = t
        self.sender.send([0xB0, 0x40 + VPOT_SCROLL, (0x40 + size) if direction > 0 else size])
        tr = self.travel
        tr["sent"] += 1
        tr["pending"] = {"t": t, "pv0": self.hui.page_version, "dir": direction, "size": size,
                         "before": self.hui.page, "turn": turn}
        self.counts["page messages"] += 1

    def check_travel(self, t):
        tr = self.travel
        if tr is None:
            return
        h = self.hui
        if not h.connected(t) or h.param_mode() is not True or h.page is None:
            self.end_travel(t, "stopped: the console left Parameter mode", failed=False)
            return
        p = tr["pending"]
        if p is not None:
            if h.page_version > p["pv0"]:
                if p["size"] > SIZE_FOR_PAGES[1] and t - h.page_time < BIG_SETTLE_MS / 1000.0:
                    return
                tr["pending"] = None
                tr["misses"] = 0
                tr["trail"].append(str(h.page))
                if p["dir"] == self.run_dir:
                    self.run_used += abs(h.page - p["before"])
            elif t - p["t"] >= LOST_AFTER_MS / 1000.0:
                tr["pending"] = None
                tr["lost"] += 1
                tr["misses"] += 1
                tr["trail"].append("L")
                self.run_msgs = RUN_MESSAGES        # a lost message: this run is used up
                self.counts["lost page messages"] += 1
            else:
                return
        page = h.page
        if page == tr["target"]:
            self.end_travel(t, "", failed=False)
            return
        if tr["misses"] >= TRAVEL_MISSES or tr["sent"] >= TRAVEL_MAX_MESSAGES:
            self.end_travel(t, "stopped on page %d after %d lost message(s) in a row" % (page, tr["misses"]),
                            failed=True)
            return
        if tr["wait_until"] is not None:
            if t < tr["wait_until"]:
                return
            tr["wait_until"] = None
        toward = 1 if tr["target"] > page else -1
        # a change of direction starts a new run - but right after a lost message only a pause is trusted
        fresh = (toward != self.run_dir and tr["misses"] == 0) or t - self.last_scroll >= RUN_PAUSE_MS / 1000.0
        if not fresh and self.run_msgs >= RUN_MESSAGES:
            away = -toward
            if self.run_used >= 2 and 1 <= page + away <= (h.pages or 51):
                self.scroll(away, SIZE_FOR_PAGES[1], t, turn=True)     # a change of direction starts a new run
            else:
                tr["wait_until"] = self.last_scroll + RUN_PAUSE_MS / 1000.0
                tr["pauses"] += 1
                tr["trail"].append("|")
            return
        remaining = abs(tr["target"] - page)
        self.scroll(toward, SIZE_FOR_PAGES[min(remaining, PAGES_PER_BIG)], t)

    def end_travel(self, t, why, failed):
        tr = self.travel
        self.travel = None
        page = self.hui.page
        text = "band %s -> %s (page %s -> %s) in %.2f s, %d message(s), %d lost, %d pause(s): %s" % (
            band_of(tr["start"]) if tr["start"] else "?", band_of(page) if page else "?", tr["start"], page,
            t - tr["t0"], tr["sent"], tr["lost"], tr["pauses"], ">".join(tr["trail"]).replace(">|>", " | "))
        if why:
            text += " - " + why
        self.travels.append(text)
        self.say("BAND CHANGE (%s) %s" % (tr["why"], text), t)
        self.event(("band change STOPPED (page %s)" % page) if failed else "band %s -> %s" % (
            band_of(tr["start"]) if tr["start"] else "?", band_of(page) if page else "?"), t)
        if failed:
            self.travel_failed = "page %s - press Fab Q4" % page
            self.counts["band changes stopped"] += 1

    def progress(self, t):
        tr = self.travel
        if tr is None or t - tr["t0"] < PROGRESS_AFTER_S or tr["start"] is None or self.hui.page is None:
            return None
        whole = abs(tr["target"] - tr["start"]) or 1
        done = 1.0 - min(1.0, abs(tr["target"] - self.hui.page) / float(whole))
        return round(max(0.0, done) * 20) / 20.0

    def note_state(self, t):
        kind, head, detail = self.status(t)
        state = (kind, head, detail)
        if state == self.state:
            return
        self.state = state
        text = "%s: %s%s" % ({"ready": "READY", "busy": "busy", "red": "NOT READY"}[kind], head,
                             (" - " + detail) if detail else "")
        self.say(text, t, show=kind != "busy")
        if kind == "red" and head != self.red_said:
            self.red_said = head
            self.event("NOT READY: " + head, t)
        elif kind == "ready" and self.red_said is not None:
            self.red_said = None
            self.event("ready - " + head, t)
        if kind == "ready":
            if self.beside and not self.beside_said:     # v0.8.2: the start rule's window note, newest line at Ready
                self.beside_said = True
                self.event(self.beside + " - the SD+ is this app's", t)
            self.ax_bands(t)                     # which bands are in use (for the strip's "(unused)")

    # -- pictures (looks = plain data; the drawer turns them into pictures) -------------
    def looks(self, t):
        kind, head, detail = self.status(t)
        banner = (head, detail) if kind == "red" else None
        if banner is not None and "fab q4" not in KEY_ACTIONS.values() and "mode" in KEY_ACTIONS.values():
            banner = tuple(x.replace("Press Fab Q4", "Hold Mode 1 s (= Fab Q4)").replace(
                "press Fab Q4", "hold Mode 1 s (= Fab Q4)") for x in banner)
        calm = kind == "red" and CALM           # v0.9.9 (user): every NOT READY state = dark, key 8 not red (line 281)
        if calm:
            banner = banner + ("calm",)
        if self.picker is not None:
            return banner, self.picker_fields(), self.picker_keys()
        if banner is None:
            banner = self.fine_banner()          # v0.9.4: a Fine hold refused as past the range
        if banner is None:
            banner = self.preset_banner(t)       # v0.9.25: a preset running (amber), or why one was refused / stopped
        h = self.hui
        page = h.page if h.param_mode() is True else None
        values = h.values() if (page is not None and kind == "ready") else [None] * 4
        switches = h.switches() if kind == "ready" else [None] * 4
        progress = self.progress(t)
        b = self.cur_band() if self.suite is not None else (band_of(page) if page else None)
        fields = [] if self.suite is None else [self.suite_field(i, kind) for i in range(KNOBS)]
        for i, row in enumerate(knob_table() if self.suite is None else ()):
            short = KNOB_SHORT.get(row[0], row[0].upper())
            if self.travel:
                title = "%s  band -> %d" % (short, band_of(self.travel["target"]))
            elif page is not None:
                title = "%s  band %d" % (short, band_of(page))
                if self.pending_new is None and self.band_unused(band_of(page)):
                    title += " (unused)"
            else:
                title = short
            action = KNOB_PRESSES.get(i + 1)
            bottom = "%s: %s" % (PRESS_LABELS[action], switches[SWITCH_ZONES[action]] or "...")
            value, style = values[i] or "...", "ready" if kind == "ready" else "busy"
            if KNOB_4 == "shape" or self.mode == "dynamics":
                title, value, bottom = self.v05_field(i, title, value, switches, kind)
            if self.aim is not None:
                style = "busy"
                if i == 3 and KNOB_4 == "shape":
                    style = "ready" if self.aim.state == "on" else "busy"
                if i == FINE_TEST_KNOB:
                    title = "%s  band %s  FINE" % (short, self.aim.band or "?")
                    value = self.aim.freq_text() or "..."
                    bottom = {"on Hz": "Fine: %.2f %% per px" % FINE_PCT_PER_PX, "aiming": "Fine: aiming ...",
                              "stopped": "Fine stopped"}.get(self.aim.label(), "Fine")
                    style = "ready" if self.aim.state == "on" else "busy"
            elif self.fine and self.fine_note and i == FINE_TEST_KNOB:
                bottom = "HUI Fine: %s" % self.fine_note
            fields.append((i, title, value, bottom, style, progress))
        back = strip_colour(b) if STRIP_BAND_COLOUR else None  # v0.9.14 (user): the strip in the current band's colour
        if back is not None:
            fields = [f + (None, back) for f in fields]           # (look[6] stays the picker's colour: None here)
        keys = []
        for i in range(KEYS):
            action = self.key_action(i)
            if action is None:
                keys.append(("", "", "off"))
                continue
            label = self.key_title(i)
            if action == "bands":                # v0.9.21 (user): "Band Picker", the strip's own colour (dark: banner)
                keys.append((label, "", "down" if self.keys_down[i] else "key", None, None,
                             back if banner is None else None))
                continue
            if action == "mode":                 # v0.9.14: no green when ready; v0.9.21 (user): the title = where a tap
                held = self.mode_key_t is not None   # goes - KEY_TITLES[8] "Dynamics" / KEY_TITLES_DYNAMICS[8] "Back"
                keys.append((label,
                             ("Fab Q4" if self.mode_key_fired else "hold: Fab Q4") if held else "",
                             "down" if held else "key" if calm or kind != "red" else kind,   # v0.9.7: calm = not red;
                             #   v0.9.26 (the user, session 70: "Remove that Dynamics flashes orange when I swipe") busy = dark
                             None, MODE_KEY_FONT))
                continue
            if action == "audition":
                keys.append((label, "ON" if self.audition else "hold", "down" if self.audition else "key"))
                continue
            if action == "presets":              # v0.9.25: amber while a preset runs
                keys.append((label, "..." if self.preset else "", "down" if self.keys_down[i] else
                             "busy" if self.preset else "key"))
                continue
            if action in SELECT_PORTS or action in DYN_KEYS:
                if action in SELECT_PORTS and self.suite is not None:      # v0.7: from AX
                    v = self.axv_get(b, AS_SWITCHES[action])[0] if b else None
                    sub = "" if v is None else ("on" if v >= 1 else "off")
                elif action in SELECT_PORTS:
                    sub = (switches[SWITCH_ZONES[action]] or "") if kind == "ready" else ""
                else:
                    v = self.axv_get(b, DYN_KEYS[action])[0] if b else None
                    on = None if v is None else (v < 1 if action == "dynamics bypass" else v >= 1)
                    sub = "" if on is None else ("on" if on else "off")   # Bypass Dynamics: on = Dynamics Enabled 0
                if action in KEY_NO_STATUS:      # v0.9.27 (the user): On/Off + "Solo Band" without Dsbl / Enbl
                    sub = ""
                keys.append((label, sub, "down" if self.keys_down[i] else "key"))
                continue
            if action == "fine":
                if self.keys_down[i] and self.aim is not None:
                    keys.append((label, self.aim.label(), "down"))
                elif self.keys_down[i]:
                    keys.append((label, {(True, True): "F5+ALT", (True, False): "ALT/FINE", (False, True): "F5"}.get(
                        (self.alt_held, self.f5_on), "1 unit"), "down"))
                else:
                    keys.append((label, "hold", "key"))
                continue
            if action == "range":                # v0.9.4: the view Pro-Q 4 shows; amber while Fine's banner asks for it
                entry, text = self.range_seen
                sub = text if entry == self.param_entries else ""
                if self.stepper is not None and self.stepper.pending(("key", RANGE_PARAM)):
                    sub = "..."
                keys.append((label, sub, "down" if self.keys_down[i] else
                             ("busy" if banner is not None and banner[2:] == ("fine",) else "key")))   # v0.9.7: not calm
                continue
            if self.keys_down[i]:
                keys.append((label, "", "down"))
            elif action == "fab q4":
                keys.append((label, {"ready": "ready", "busy": "wait", "red": "press"}[kind], "key" if calm else kind))
            else:
                keys.append((label, "", "key"))
        return banner, fields, keys

    def fine_banner(self):
        """v0.9.4 (user 2026-12-14: "the display strip should say that Fine is offline until the dot is visible"): while
        a Fine hold refused because the band's dot is past Pro-Q 4's view is held, the whole strip says so (amber):
        (head, detail, "fine"), or None."""
        past = self.fine_past
        if past is None or not self.fine or self.aim is not None:
            return None
        now = past["now"]
        if now is not None and drawn(past["db"], now):                    # v0.9.6: drawn() (a cut deeper)
            return ("Band %d dot visible now (%d dB view)" % (past["band"], now),
                    "Let go of Fine and hold it again to fine-tune.", "fine")
        if now is None:
            return ("No Fine: band %d dot not visible" % past["band"],
                    "The view cannot be read - let go of Fine and hold it again.", "fine")
        return ("No Fine: band %d dot not visible" % past["band"],
                "%+.1f dB is past the %d dB view - %s." % (past["db"], now, range_key_hint(now, past["db"])), "fine")

    def status_lines(self, t):
        h = self.hui
        kind, head, detail = self.status(t)
        mode = h.param_mode()
        lines = ["STATUS: %s%s" % (head, (" - " + detail) if detail else ""),
                 "Pro Tools: %s; pings %d; INSERT/PARAM light %s; page %s of %s; plug-in %s" % (
                     "connected" if h.connected(t) else "NOT connected", h.pings,
                     "?" if mode is None else ("ON" if mode else "off"), h.page, h.pages, h.plugin),
                 "Display |%s|" % h.rows()[0], "        |%s|" % h.rows()[1],
                 "Counts: " + (", ".join("%s %d" % kv for kv in sorted(self.counts.items())) or "nothing yet")]
        if self.beside:                  # v0.8.2: the start rule
            lines.append("SD+: opened for this app alone; %s" % self.beside)
        if PORTS == "link":
            c = self.link
            lines.append("Ports: through the FabPL link - %s" % (
                "not connected" if c is None else "%s; %d sent, %d dropped while it was gone, lost %d time(s)" % (
                    ("connected (%s)" % c.link_name) if c.connected() else
                    "closed by this app (q)" if getattr(c, "closing", False) else      # v0.8.2: the quit status
                    "GONE (" + (c.retry_note or "trying again") + ")",
                    c.sent, c.dropped, c.lost_count)))
        else:
            lines.append("Ports: the app's own \"%s\" ports (line 81 PORTS = \"own\")" % PORT_TO_PRO_TOOLS)
        lines.append("Fine: %s; HUI ALT/FINE %s; HUI F5 fixed mode %s; AX: %s; bands in use: %s" % (
            "held" if self.fine else "not held", "HELD" if self.alt_held else "not held",
            "ON" if self.f5_on else "off",
            "off" if self.ax is None else (self.ax_note or "not used yet"),
            "?" if self.ax_used is None else (", ".join(str(n) for n, v in enumerate(self.ax_used, 1) if v != 0)
                                              or "none")))
        lines.append("Fine by scrolls: %s; this hold: %s" % (
            "off (FINE_BY_SCROLL)" if not FINE_BY_SCROLL else ("ready" if self.mouse is not None and self.screen
                                                               is not None and self.ax is not None else "NOT available"),
            ("%s, band %s, %s" % (self.aim.state, self.aim.band, self.aim.freq_text() or "?")) if self.aim is not None
            else (("HUI Fine - " + self.fine_note) if self.fine and self.fine_note else "-")))
        pr = self.preset
        lines.append("Presets (v0.9.25): %s; %d started, %d done, %d stopped, %d refused; now: %s" % (
            ", ".join(p[0] for p in PRESETS), self.counts["presets"], self.counts["presets done"],
            self.counts["presets stopped"], self.counts["presets refused"],
            ("%s on band %d (%s)" % (pr.title, pr.band, pr.state)) if pr is not None else "-"))
        rk = self.key_for("range")
        lines.append("Range key (v0.9.4): %s; Pro-Q 4's %s last read '%s'; %d press(es), %d not switched" % (
            "none" if rk is None else "key %d" % (rk + 1), RANGE_PARAM, self.range_seen[1] or "?",
            self.counts["range keys"], self.counts["range keys failed"]))
        st = self.stepper
        lines.append("v0.5: mode %s; knob 4 %s; picker %s; Audition %s; AX thread: %s, %d job(s) done, %d waiting step(s) "
                     "dropped" % (self.mode.upper(), KNOB_4, "showing" if self.picker else "-",
                                  self.audition["name"] if self.audition else "off",
                                  "none" if st is None else ("idle" if st.idle() else "busy"),
                                  st.done if st else 0, st.dropped if st else 0))
        if self.qtest is not None:
            lines.append("Pro-Q 4 test: running (step %d of %d, part %s)" % (self.qtest["i"] + 1, len(self.qtest["plan"]),
                                                                          self.qtest["part"]))
        if self.test is not None:
            lines.append("Fine test: running (step %d of %d)" % (self.test["i"] + 1, len(self.test["plan"])))
        lines += ["Band change: " + x for x in list(self.travels)[-3:]]
        return lines


# ---- Pictures (drawer thread) -----------------------------------------------------------
def band_colour(n):
    """v0.9.7: band n's dot colour in Pro-Q 4 as (r, g, b) (BAND_COLOURS), or None for no such band."""
    if not isinstance(n, int) or not 1 <= n <= len(BAND_COLOURS):
        return None
    h = BAND_COLOURS[n - 1].lstrip("#")
    return tuple(int(h[k:k + 2], 16) for k in (0, 2, 4))


def strip_colour(n):
    """v0.9.15 (user: "Band 1 to 8 are too bright on the strip as background colors ... lower the intensity for 1-8 a
    bit"): the strip's ground for band n = its Pro-Q 4 colour, bands 1-8 mixed STRIP_DIM_1_8 (line 294) toward black;
    9-24 (already muted in Pro-Q 4) and the Bands picker's balls unchanged. None for no such band."""
    c = band_colour(n)
    if c is None or n > 8:
        return c
    return blend(c, (0, 0, 0), STRIP_DIM_1_8)


def text_on(rgb):
    """v0.9.14: black or white text on rgb - whichever has the higher contrast (WCAG relative luminance)."""
    def lin(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    lum = 0.2126 * lin(rgb[0]) + 0.7152 * lin(rgb[1]) + 0.0722 * lin(rgb[2])
    return (0, 0, 0) if (lum + 0.05) / 0.05 >= 1.05 / (lum + 0.05) else (255, 255, 255)


def blend(a, b, share):
    """v0.9.14: colour a mixed with b; share = how much of b (0-1). The dimmed value text on a band colour."""
    return tuple(int(round(x + (y - x) * share)) for x, y in zip(a, b))


class Pics:
    def __init__(self, libs):
        self.Image = libs["Image"]
        self.ImageDraw = libs["ImageDraw"]
        self.ImageFont = libs["ImageFont"]
        self.fonts = {}

    def font(self, size):
        if size not in self.fonts:
            try:
                self.fonts[size] = self.ImageFont.load_default(size=size)
            except Exception:
                self.fonts[size] = self.ImageFont.load_default()
        return self.fonts[size]

    def jpeg(self, img):
        buf = io.BytesIO()
        img.save(buf, "JPEG", quality=JPEG_QUALITY)
        return buf.getvalue()

    def field(self, look):
        i, title, value, bottom, style, progress = look[:6]
        colour = look[6] if len(look) > 6 else None        # v0.9.7: a band's Pro-Q 4 colour (the Bands picker)
        if colour is not None:
            return self.band_field(title, value, bottom, style, colour)
        back = look[7] if len(look) > 7 else None          # v0.9.14: the current band's colour (STRIP_BAND_COLOUR)
        img = self.Image.new("RGB", (FIELD_W, STRIP_H), back or COLOURS["ready" if style == "current" else "field"])
        d = self.ImageDraw.Draw(img)
        live = style in ("ready", "current", "pick")
        if back is not None:                               # black or white text, whichever reads better on it
            ink = text_on(back)
            title_c, value_c, bottom_c = ink, ink if live else blend(ink, back, 0.5), ink
        else:
            title_c, value_c, bottom_c = COLOURS["title"], COLOURS["value" if live else "dim"], COLOURS["bottom"]
        d.text((10, 6), title, font=self.font(16), fill=title_c)
        d.text((10, 27), value, font=self.font(38), fill=value_c)
        d.text((10, 74), bottom, font=self.font(15), fill=bottom_c)
        if progress is not None:
            end = int(round(STRIP_W * progress)) - i * FIELD_W
            d.rectangle([0, STRIP_H - 6, FIELD_W - 1, STRIP_H - 1], fill=(60, 60, 60))
            if end > 0:
                d.rectangle([0, STRIP_H - 6, min(end, FIELD_W) - 1, STRIP_H - 1], fill=COLOURS["bar"])
        d.line([(FIELD_W - 1, 0), (FIELD_W - 1, STRIP_H - 1)], fill=(70, 70, 70))
        return self.jpeg(img)

    def banner(self, look):
        head, detail = look[0], look[1]
        fine = len(look) > 2 and look[2] in ("fine", "preset")   # v0.9.4: Fine's refusal amber, not red; v0.9.25 presets
        calm = len(look) > 2 and look[2] == "calm"         # v0.9.7-v0.9.9: calm (CALM, line 281) = dark, not red
        img = self.Image.new("RGB", (STRIP_W, STRIP_H), COLOURS["busy" if fine else "field" if calm else "red"])
        d = self.ImageDraw.Draw(img)
        d.text((20, 14), head, font=self.font(36), fill=COLOURS["title"] if calm else (255, 255, 255))
        d.text((20, 64), detail, font=self.font(18), fill=(255, 240, 200) if fine else COLOURS["bottom"] if calm else
               (255, 225, 225))
        return self.jpeg(img)

    def band_field(self, title, value, bottom, style, colour):
        """v0.9.8: a Bands picker field, always dark: a ball of the band's Pro-Q 4 colour (in use = filled, unused = a
        ring), the text PICK_TEXT (in use lighter); the current band = a white frame."""
        unused = style == "unused"
        img = self.Image.new("RGB", (FIELD_W, STRIP_H), COLOURS["unused"])
        d = self.ImageDraw.Draw(img)
        fg = PICK_TEXT["unused" if unused else "used"]
        d.text((10, 6), title, font=self.font(16), fill=fg)
        d.text((10, 27), value, font=self.font(38), fill=fg)
        d.text((10, 74), bottom, font=self.font(15), fill=COLOURS["bottom"])
        d.ellipse([FIELD_W - 37, 11, FIELD_W - 15, 33], outline=colour, width=3, fill=None if unused else colour)
        if style == "current":
            d.rectangle([0, 0, FIELD_W - 1, STRIP_H - 1], outline=(255, 255, 255), width=6)
            d.rectangle([6, 6, FIELD_W - 7, STRIP_H - 7], outline=(0, 0, 0), width=2)
        d.line([(FIELD_W - 1, 0), (FIELD_W - 1, STRIP_H - 1)], fill=(70, 70, 70))
        return self.jpeg(img)

    def key(self, look):
        label, sub, style = look[:3]
        colour = look[3] if len(look) > 3 else None        # v0.9.7: a band's Pro-Q 4 colour (the Bands picker)
        if colour is not None:
            return self.band_key(label, sub, style, colour)
        size = look[4] if len(look) > 4 and look[4] else 26     # v0.9.14: key 8 = MODE_KEY_FONT (line 293)
        back = look[5] if len(look) > 5 and style != "down" else None   # v0.9.21: the Band Picker key = the strip's colour
        img = self.Image.new("RGB", (KEY_PX, KEY_PX), back or COLOURS.get(style, COLOURS["key"]))
        d = self.ImageDraw.Draw(img)
        if label:
            lines, size = self.key_lines(d, label, size)
            top = 34 + (26 - size) // 2 - (len(lines) - 1) * ((size + 4) // 2)
            for n, line in enumerate(lines):
                d.text((12, top + n * (size + 4)), line, font=self.font(size), fill=text_on(back) if back else
                       COLOURS["dim"] if style == "unused" else (255, 255, 255))
        if sub:
            d.text((12, 78), sub, font=self.font(18), fill=text_on(back) if back else COLOURS["bottom"])
        return self.jpeg(img)

    def key_lines(self, d, label, size):
        """v0.9.21 (the user's "Band Picker", 142 px at 26): a key text wider than the key (KEY_PX less 16 px) goes on two
        lines, cut at the space nearest the middle; still too wide = a smaller size (not under 12). -> (lines, size)."""
        def fits(text, s):
            return d.textlength(text, font=self.font(s)) <= KEY_PX - 16
        lines = [label]
        if "\n" in label:                        # v0.9.25: a preset's title, cut where it says ("Low Cut" / "80")
            lines = [x.strip() for x in label.split("\n")]
        elif not fits(label, size) and " " in label.strip():
            text = label.strip()
            cut = min((k for k, c in enumerate(text) if c == " "), key=lambda k: abs(k - len(text) / 2.0))
            lines = [text[:cut].strip(), text[cut + 1:].strip()]
        while size > 12 and not all(fits(x, size) for x in lines):
            size -= 1
        return lines, size

    def band_key(self, label, sub, style, colour):
        """v0.9.8: a Bands picker key, always dark: a ball of the band's Pro-Q 4 colour (in use = filled, unused = a
        ring, "+ add"), the text PICK_TEXT (in use lighter); the current band ("ready") = a white frame."""
        unused = style == "unused"
        img = self.Image.new("RGB", (KEY_PX, KEY_PX), COLOURS["unused"])
        d = self.ImageDraw.Draw(img)
        fg = PICK_TEXT["unused" if unused else "used"]
        d.text((12, 34), label, font=self.font(26), fill=fg)
        if sub:
            d.text((12, 78), sub, font=self.font(18), fill=COLOURS["bottom"])
        d.ellipse([KEY_PX - 37, 11, KEY_PX - 15, 33], outline=colour, width=3, fill=None if unused else colour)
        if style == "ready":
            d.rectangle([0, 0, KEY_PX - 1, KEY_PX - 1], outline=(255, 255, 255), width=7)
            d.rectangle([7, 7, KEY_PX - 8, KEY_PX - 8], outline=(0, 0, 0), width=2)
        return self.jpeg(img)


class Drawer:
    """The worker hands it looks; its own thread turns them into pictures and writes them to the SD+.
    Only the job list is shared (under a lock); each target is redrawn at most every DRAW_GAP_MS."""

    def __init__(self, deck, pics, log):
        self.deck = deck
        self.pics = pics
        self.log = log
        self.lock = threading.Lock()
        self.write_lock = threading.Lock()
        self.jobs = {}
        self.wake = threading.Event()
        self.requested = {}           # worker side: the last look asked for, per target
        self.last_draw = {}
        self.times = []
        self.errors = 0
        self.closed = False

    def forget(self):
        self.requested = {}

    def update(self, banner, fields, keys):
        jobs = {}
        if banner is not None:
            if self.requested.get("strip") != banner:
                jobs["strip"] = banner
            for i in range(KNOBS):
                self.requested.pop(("field", i), None)
        else:
            self.requested.pop("strip", None)
            for i, look in enumerate(fields):
                if self.requested.get(("field", i)) != look:
                    jobs[("field", i)] = look
        for i, look in enumerate(keys):
            if self.requested.get(("key", i)) != look:
                jobs[("key", i)] = look
        if not jobs:
            return
        self.requested.update(jobs)
        with self.lock:
            if "strip" in jobs:
                for i in range(KNOBS):
                    self.jobs.pop(("field", i), None)
            if any(isinstance(k, tuple) and k[0] == "field" for k in jobs):
                self.jobs.pop("strip", None)
            self.jobs.update(jobs)
        self.wake.set()

    def write(self, target, look):
        if target == "strip":
            data = self.pics.banner(look)
        elif target[0] == "field":
            data = self.pics.field(look)
        else:
            data = self.pics.key(look)
        with self.write_lock:
            if self.closed or self.deck is None:          # v0.9.22: no SD+ right now - nothing to draw on
                return
            t0 = now()
            with self.deck:
                if target == "strip":
                    self.deck.set_touchscreen_image(data, 0, 0, STRIP_W, STRIP_H)
                elif target[0] == "field":
                    self.deck.set_touchscreen_image(data, target[1] * FIELD_W, 0, FIELD_W, STRIP_H)
                else:
                    self.deck.set_key_image(target[1], data)
            self.times.append((now() - t0) * 1000.0)
            if len(self.times) > 500:
                del self.times[:250]

    def draw_due(self):
        """Draws the jobs that are due. Returns seconds until the next one is due, or None."""
        t = now()
        gap = DRAW_GAP_MS / 1000.0
        due = []
        next_due = None
        with self.lock:
            for target in list(self.jobs):
                wait = self.last_draw.get(target, -1.0) + gap - t
                if wait > 0:
                    next_due = wait if next_due is None else min(next_due, wait)
                    continue
                due.append((target, self.jobs.pop(target)))
                self.last_draw[target] = t
        for target, look in due:
            try:
                self.write(target, look)
            except Exception as exc:
                self.errors += 1
                if self.errors <= 3:
                    self.log.line("Drawing failed (%s: %s) - the app goes on; tell me this line." % (
                        type(exc).__name__, exc))
        return next_due

    def run(self, stopping):
        timeout = 0.0
        while not stopping.is_set():
            self.wake.wait(0.2 if timeout is None else max(timeout, 0.001))
            self.wake.clear()
            if stopping.is_set():
                break
            timeout = self.draw_due()

    def use(self, deck):
        """v0.9.22: draw on this deck from now on (None = the SD+ is gone); a new deck gets every picture afresh (the
        worker's redraw_all, set by DeckKeeper, sends them)."""
        with self.write_lock:
            self.deck = deck
            self.closed = False
            self.errors = 0
        with self.lock:
            self.jobs.clear()
            self.last_draw = {}

    def blank(self):
        with self.write_lock:
            self.closed = True
            if self.deck is None:                         # v0.9.22: no SD+ at quit
                return
            with self.deck:
                self.deck.set_touchscreen_image(None)
                for k in range(KEYS):
                    self.deck.set_key_image(k, None)


# ---- v0.9.22: the Stream Deck + - there or not ------------------------------------------
class DeckKeeper:
    """v0.9.22 (the user, session 66: "The absent SD+ notification should be the app showing the same red light, and a
    text notification in the app like when Pro Tools or Q4 is not connected"): holds the Stream Deck + - or none. No
    SD+ (not plugged in at start, unplugged later, or another program holds it) = app.sd_missing (head, detail): the
    window's red dot and text, one log line; FabPL looks again every SD_RECHECK_S (line 297) and takes the SD+ when it is
    there - no restart. find() at start (run()), then check() from the worker thread every tick: every change of deck
    happens on that thread (the app's own)."""

    def __init__(self, libs, hidc, inbox, log, owners=(), clock=None):
        self.libs, self.hidc, self.inbox, self.log = libs, hidc, inbox, log
        self.owners = owners
        self.clock = clock or now
        self.deck = None
        self.app = self.drawer = None
        self.missing = None           # (head, detail) while there is no SD+
        self.said = None              # the last log text about a missing SD+ (said once until it changes)
        self.next_look = 0.0          # no SD+: the next find(); an SD+: the next connected() check
        self.found = 0                # SD+ taken so many times (1 = the first)
        self.closing = False          # run() is quitting: no new SD+
        self.close_said = False       # v0.9.26: a failed close after a failed open is logged once

    def find(self, t):
        """Looks for the Stream Deck + and opens it for this app alone. True = it is FabPL's now."""
        self.next_look = t + SD_RECHECK_S
        original_find = install_find_library_hook(self.libs["hid"].__file__)
        try:
            decks = self.libs["DeviceManager"](transport="libusb").enumerate()
        except Exception as exc:
            return self.gone(t, "Stream Deck + not readable", "The HID library failed - see the log", (
                "The streamdeck package could not use the HID library (%s: %s) - FabPL tries again every %g s. Send me "
                "this line." % (type(exc).__name__, exc, SD_RECHECK_S)))
        finally:
            ctypes.util.find_library = original_find
        plus = [d for d in decks if d.deck_type() == DECK_TYPE]
        if not plus:
            return self.gone(t, "No Stream Deck +", "Plug in the Stream Deck + - FabPL takes it by itself", (
                "No Stream Deck + found (found: %s) - FabPL looks for it every %g s and takes it when it is plugged in "
                "(no restart)." % (", ".join(d.deck_type() for d in decks) or "no Stream Deck at all", SD_RECHECK_S)))
        deck = plus[0]
        self.hidc.set_exclusive(True)
        if hasattr(deck, "set_poll_frequency"):
            deck.set_poll_frequency(POLL_HZ)
        else:
            deck.read_poll_hz = POLL_HZ
        try:
            deck.open()
        except Exception as exc:
            err = self.device_error(deck) or self.hidc.last_error()   # v0.9.26: the SD+'s own error first
            self.close_failed(deck)              # v0.9.26: opened, then a write failed = the handle is open - let go of it
            head, detail = open_failure_view(exc, err, self.owners)
            return self.gone(t, head, detail, open_failure_text(exc, err, self.owners))
        try:
            serial, firmware = deck.get_serial_number(), deck.get_firmware_version()
        except Exception as exc:
            serial = firmware = "(could not read: %s)" % exc
        try:
            deck.set_brightness(BRIGHTNESS)
        except Exception as exc:
            self.log.line("(brightness not set: %s)" % exc)
        on_dial, on_key, on_touch = make_sd_callbacks(self.inbox)
        deck.set_dial_callback(on_dial)
        deck.set_key_callback(on_key)
        deck.set_touchscreen_callback(on_touch)
        self.deck = deck
        self.found += 1
        self.log.line("Stream Deck + serial %s, firmware %s - opened for this app alone, read %d times a second%s" % (
            serial, firmware, POLL_HZ, "" if self.found == 1 and self.missing is None else
            " (FabPL took it by itself - no restart)"))
        was = self.missing
        self.missing = self.said = None
        if self.drawer is not None:
            self.drawer.use(deck)
        if self.app is not None:
            self.app.sd_missing = None
            self.app.redraw_all = True
            if was is not None:
                self.app.event("Stream Deck + found - FabPL took it", t)
        return True

    def device_error(self, deck):
        """v0.9.26: hidapi's error text for the SD+'s own handle - after the open worked and the first write failed
        (session 70) the IOReturn code is there, while hid_error(NULL) says "Success". "" = no handle (the open itself
        failed: then the code is in hid_error(NULL)) or nothing to say."""
        handle = getattr(getattr(deck, "device", None), "device_handle", None)
        if not handle:
            return ""
        try:
            text = self.hidc.device_error(handle) or ""
        except Exception:
            return ""
        return "" if text == "Success" else text

    def close_failed(self, deck):
        """v0.9.26: the library opens the handle before its first write and does not close it when that write fails -
        FabPL closes it, so no half-open SD+ stays held until the next look."""
        try:
            deck.close()
        except Exception as exc:
            if not self.close_said:
                self.close_said = True
                self.log.line("(the SD+ was not closed after the failed open: %s)" % exc)

    def gone(self, t, head, detail, text):
        """No SD+ now: the window's red text (head, detail); the log text once until it changes. Returns False."""
        self.missing = (head, detail)
        if self.app is not None:
            self.app.sd_missing = self.missing
        if text != self.said:
            self.said = text
            self.log.line(text)
        return False

    def check(self, t):
        """The worker's tick: no SD+ = look again when due; an SD+ whose reader stopped, or that is no longer on USB
        (connected(), when due) = let go of it."""
        if self.closing:
            return
        if self.deck is None:
            if t >= self.next_look:
                self.find(t)
            return
        th = getattr(self.deck, "read_thread", None)
        if th is not None and not th.is_alive():
            self.lose(t, "its reader stopped - unplugged, or another program took it")
            return
        if t >= self.next_look:
            self.next_look = t + SD_RECHECK_S
            fn = getattr(self.deck, "connected", None)
            try:
                there = fn() if fn is not None else True
            except Exception:
                there = True                     # (cannot tell: the reader check above still works)
            if not there:
                self.lose(t, "it is no longer on USB")

    def detach(self):
        """No more SD+ events from the deck held now (its callbacks off, its reader stopped)."""
        deck = self.deck
        if deck is None:
            return
        for setter in ("set_dial_callback", "set_key_callback", "set_touchscreen_callback"):
            try:
                getattr(deck, setter)(None)
            except Exception:
                pass
        try:
            deck._setup_reader(None)
        except Exception:
            pass

    def lose(self, t, why):
        """The SD+ went away: let go of it, the app lets go of held keys, red, look for it again."""
        self.detach()
        deck, self.deck = self.deck, None
        try:
            deck.close()
        except Exception:
            pass
        if self.drawer is not None:
            self.drawer.use(None)
        self.next_look = t + SD_RECHECK_S
        if self.app is not None:
            self.app.sd_gone(t)
        self.gone(t, "Stream Deck + unplugged", "Plug it in again - FabPL takes it by itself", (
            "The Stream Deck + is gone (%s) - FabPL looks for it every %g s and takes it back when it is there (no "
            "restart)." % (why, SD_RECHECK_S)))


# ---- Threads ----------------------------------------------------------------------------
def worker(app, inbox, stopping, drawer, keeper, log):
    errors = 0
    while not stopping.is_set():
        try:
            ev = inbox.get(timeout=TICK_S)
        except queue.Empty:
            ev = None
        try:
            while ev is not None:
                app.handle(ev)
                try:
                    ev = inbox.get_nowait()
                except queue.Empty:
                    ev = None
            t = app.clock()
            app.tick(t)
            if app.redraw_all:
                app.redraw_all = False
                drawer.forget()
            if keeper is not None and not stopping.is_set():
                keeper.check(t)                  # v0.9.22: the SD+ gone / back (was: one "reader STOPPED" line)
            drawer.update(*app.looks(t))
            app.publish(t)
        except Refused as exc:
            log.line("NOT SENT (app safety rule): %s" % exc)
        except Exception as exc:     # never let one bad event stop the app
            errors += 1
            if errors <= 10:
                log.line("APP ERROR (%d): %r - tell me this line.\n%s" % (errors, exc, traceback.format_exc()))


def make_sd_callbacks(inbox):
    def on_dial(deck, dial, event, value):
        inbox.put((now(), "dial", dial, getattr(event, "name", str(event)).upper(), value))

    def on_key(deck, key, state):
        inbox.put((now(), "key", key, bool(state)))

    def on_touch(deck, event, value):
        inbox.put((now(), "touch", getattr(event, "name", str(event)).upper(), dict(value or {})))

    return on_dial, on_key, on_touch


def make_midi_callback(inbox, sender, answer_pings=True):
    def received(event, data=None):
        t = now()
        msg = list(event[0])
        if msg == PING:
            if answer_pings:                  # v0.8: through the link, the link has already answered it
                try:
                    sender.send(PING_REPLY)   # answered at once, whatever the worker is doing
                except Exception:
                    pass
            inbox.put((t, "ping"))
        else:
            inbox.put((t, "midi", msg))
    return received


# ---- v0.6: the icon by the clock and its small window (AppKit; main thread only) ----------------------------------
GUI_OWNER = [None]            # the MenuBar the AppKit callbacks go to
GUI_CLASS = []                # the Objective-C target class - made once per process (PyObjC refuses a second one)
GUIDE_TEXT = """Do this once - Pro Tools keeps it:
1. Apps like SoundFlow may keep running: this app takes the Stream Deck + when it starts (if another program holds it, the app says which).
2. Start this app FIRST (Terminal, the run line), THEN Pro Tools. No MIDI track is needed for this.
3. Pro Tools > Setup > MIDI > MIDI Input Devices: tick %(to)s, OK.
4. Pro Tools > Setup > Peripherals > MIDI Controllers, row 1: choose HUI under Type, %(to)s under Receive From and %(from)s under Send To (they may sit under "Predefined"), OK.
5. Open a Pro-Q 4 window: the dot turns green.
6. Fine (hold the Fine key, turn knob 2) needs the Pro-Q 4 window at 100 %% size.

If this window says "Restart Pro Tools" (or Pro Tools says "HUI must be MIDI Controller #1"): quit Pro Tools and start it again - leave this app running.""" % {
    "to": PORT_TO_PRO_TOOLS, "from": PORT_FROM_PRO_TOOLS}
GUIDE_TEXT_LINK = """Do this once - Pro Tools keeps it:
1. Apps like SoundFlow may keep running: this app takes the Stream Deck + when it starts (if another program holds it, the app says which).
2. Start the FabPL link FIRST, in its own Terminal window, and leave it running:
   %(run)s
3. Then start Pro Tools. No MIDI track is needed for this.
4. Pro Tools > Setup > MIDI > MIDI Input Devices: tick %(to)s, OK.
5. Pro Tools > Setup > Peripherals > MIDI Controllers, row 1: choose HUI under Type, %(to)s under Receive From and %(from)s under Send To (they may sit under "Predefined"), OK.
6. Start the app.
7. Open a Pro-Q 4 window: the dot turns green.
8. Fine (hold the Fine key, turn knob 2) needs the Pro-Q 4 window at 100 %% size.

This app can quit and start again while Pro Tools runs: the link keeps Pro Tools' console. Only if the link itself was started after Pro Tools (this window says "Restart Pro Tools"): quit Pro Tools and start it again - leave the link running.""" % {
    "run": LINK_RUN_LINE, "to": PORT_TO_PRO_TOOLS, "from": PORT_FROM_PRO_TOOLS}
GUIDE_TEXT_APP = """Do this once - Pro Tools keeps it:
1. Apps like SoundFlow may keep running: FabPL takes the Stream Deck + when it starts (if another program holds it, FabPL says which).
2. Open Fabulous Plus Link (FabPL) BEFORE Pro Tools: it starts the FabPL link, which keeps running (hidden) until you log out.
3. Then start Pro Tools. No MIDI track is needed for this.
4. Pro Tools > Setup > MIDI > MIDI Input Devices: tick %(to)s, OK.
5. Pro Tools > Setup > Peripherals > MIDI Controllers, row 1: choose HUI under Type, %(to)s under Receive From and %(from)s under Send To (they may sit under "Predefined"), OK.
6. Open a Pro-Q 4 window: the dot turns green.
7. Fine (hold the Fine key, turn knob 2) needs the Pro-Q 4 window at 100 %% size.
8. The Band Picker, Range, Shape, Fine and Dynamics need macOS' Accessibility: System Settings > Privacy & Security > Accessibility, switch Fabulous Plus Link on (macOS asks at the first start); FabPL notices it within a few seconds. Switched on, but this window's note stays red (e.g. after FabPL was rebuilt or updated)? Select Fabulous Plus Link there, click -, then quit FabPL, open it again and allow it again.

FabPL can quit and open again while Pro Tools runs: the link keeps Pro Tools' console. Only if the link was started after Pro Tools (this window says "Restart Pro Tools"): quit Pro Tools and start it again - leave FabPL running.""" % {
    "to": PORT_TO_PRO_TOOLS, "from": PORT_FROM_PRO_TOOLS}                  # v0.9.12: FabPL.app (D1 A)
GUI_COLOURS = {"ready": "systemGreenColor", "busy": "systemOrangeColor", "red": "systemRedColor"}
GUI_KIND_WORDS = {"ready": "Ready - ", "busy": "Busy - ", "red": ""}
START_NOTE = "Start this app BEFORE Pro Tools (Pro Tools running? Quit it, start it again)."
START_NOTE_LINK = "Start the FabPL link BEFORE Pro Tools; this app can quit and start again any time."
START_NOTE_APP = "Open FabPL BEFORE Pro Tools (it starts the link); quit and open it again any time."
START_NOTE_NO_AX = ("Turn on Fabulous Plus Link under Privacy & Security > Accessibility. On already and still red? "
                    "Remove it there with -, then quit and open FabPL.")     # v0.9.16: two lines (the stale entry)
AX_TRUST = [None]               # v0.9.13: what macOS said at make_ax() (False = not allowed under Accessibility)
BUNDLE_NAME = [None]            # v0.9.18: the running FabPL.app's own name (main() reads it; None = APP_NAME)
ABOUT_TEXT = """Fabulous Plus Link (FabPL) %(version)s - the Stream Deck + app for FabFilter Pro-Q 4 in Pro Tools.
Copyright (c) 2026 Frode Løes Hvatum. Source-available under the MIT licence with the Commons Clause and one added condition (FabPL-LICENSE.txt in Contents/Resources/Licenses inside the app): free to use, also in paid work; not for sale; not open source. Not affiliated with or endorsed by FabFilter, Avid, Elgato, SoundFlow or the Python Software Foundation: their names only say what FabPL works with.
%(tested)s

Your settings: %(settings)s (the Expert button). FabPL's logs: %(logs)s.

FabPL.app carries Python and these parts, each under its own licence (the texts: Contents/Resources/Licenses inside the app): Python (PSF License; "Python" is a trademark of the Python Software Foundation), PyObjC (MIT), python-rtmidi and RtMidi (MIT), python-elgato-streamdeck (MIT), hidapi (BSD), Pillow (MIT-CMU) with the libraries it carries, py2app (MIT).
This software is based in part on the work of the Independent JPEG Group.
Portions of this software are copyright © %(freetype)s The FreeType Project (www.freetype.org). All rights reserved."""   # v0.9.17 (S7); v0.9.20: the copyright line + licence


def running_bundle_name():
    """v0.9.18 (S7f): the name of the FabPL.app this runs in, as macOS lists it under Accessibility - the dev build is
    "Fabulous Plus Link (dev)" (its own name and ID, fabpl_setup.py), the standalone APP_NAME. Only a FabPL bundle's own
    ID (local.fabpl. ...) counts: any other (Python itself) or no PyObjC = None (= APP_NAME)."""
    try:
        import Foundation
        b = Foundation.NSBundle.mainBundle()
        if not str(b.bundleIdentifier() or "").startswith("local.fabpl."):
            return None
        return str(b.objectForInfoDictionaryKey_("CFBundleName") or "").strip() or None
    except Exception:
        return None


def bundle_name():
    """v0.9.18: FabPL.app's name as macOS lists it (Accessibility, Input Monitoring): the running bundle's, else APP_NAME."""
    return BUNDLE_NAME[0] or APP_NAME


def as_named(text):
    """v0.9.18: a window text with APP_NAME made the running bundle's name (the dev build: "Fabulous Plus Link (dev)")."""
    name = bundle_name()
    return text.replace(APP_NAME, name) if name != APP_NAME and name not in text else text


def ax_who():
    """v0.9.13: who must be allowed under Accessibility - FabPL.app itself, or the Terminal the app runs in.
    v0.9.18: FabPL.app by the name macOS lists (the dev build's own name)."""
    return bundle_name() if BUNDLE[0] else "Terminal"


def about_text():
    """v0.9.17 (S7): the About text (the standalone's window) - the licence summary, the places, the parts' credits."""
    return ABOUT_TEXT % {"version": VERSION, "settings": settings_path(), "freetype": FREETYPE_YEAR,
                         "logs": os.path.expanduser(LOGS_DIR), "tested": TESTED_WITH}     # v0.9.28: the tested-with note


def guide_text():
    if PORTS == "link":
        return as_named(GUIDE_TEXT_APP) if BUNDLE[0] else GUIDE_TEXT_LINK    # v0.9.12: FabPL.app starts the link
    return GUIDE_TEXT


def start_note():
    if PORTS == "link":
        if BUNDLE[0] and AX_TRUST[0] is False:          # v0.9.13: FabPL.app without accessibility - the note says how
            return as_named(START_NOTE_NO_AX)           # v0.9.18: by the bundle's own name
        return START_NOTE_APP if BUNDLE[0] else START_NOTE_LINK
    return START_NOTE


def gui_call(name):
    """Every AppKit callback comes here: an error is logged (5 at most), never thrown back into AppKit."""
    gui = GUI_OWNER[0]
    if gui is None:
        return
    try:
        getattr(gui, name)()
    except Exception as exc:
        gui.errors += 1
        if gui.errors <= 5:
            gui.log.line("WINDOW ERROR (%d): %r - tell me this line.\n%s" % (gui.errors, exc, traceback.format_exc()))


def gui_target_class(Foundation):
    """The object the menu bar icon, the buttons and the timer call (selectors fplTick: / fplToggle: / ...)."""
    if not GUI_CLASS:
        class FabPLTarget(Foundation.NSObject):
            def fplTick_(self, timer):
                gui_call("tick")

            def fplToggle_(self, sender):
                gui_call("toggle")

            def fplGuide_(self, sender):
                gui_call("guide")

            def fplQuit_(self, sender):
                gui_call("ask_quit")

            def fplHide_(self, sender):
                gui_call("hide")

            def fplSettings_(self, sender):      # v0.9.17 (S7c): the standalone's Settings (v0.9.19: Expert) + About
                gui_call("settings")

            def fplAbout_(self, sender):
                gui_call("about")
        GUI_CLASS.append(FabPLTarget)
    return GUI_CLASS[0]


class MenuBar:
    """v0.6: the "FabPL" icon by the clock + the small window. Main thread only (AppKit). It shows view() - the App's
    gui_view tuple, which the worker replaces - and never calls the App; quitting goes through quit_req. The window is
    a non-activating panel: clicking it leaves Pro Tools the front app."""
    W, H = 460, 220

    def __init__(self, AppKit, Foundation, view, quit_req, log):
        self.ak, self.fd = AppKit, Foundation
        self.view = view
        self.quit_req = quit_req
        self.log = log
        self.conn = None              # v0.9.12: the LinkConn (run() gives it) - for QUIT_BOTH (line 291)
        self.errors = 0
        self.shown = None             # the view last drawn
        self.note_text = None         # v0.9.16: the note last drawn (start_note() can change while FabPL runs)
        self.modal = False            # an alert (guide / quit question) is open
        self.stopped = False
        self.placed = False
        self.nsapp = self.item = self.panel = self.timer = None
        self.clock = time.monotonic   # v0.9.22: the hide timer's clock (the bench gives its own)
        self.hide_at = None           # v0.9.22: when the start's hide timer hides the window (None = no timer)
        self.hide_button = None
        self.hide_text = None         # ... what the Hide button says now

    def k(self, name, default):
        return getattr(self.ak, name, default)

    def build(self):
        ak, fd = self.ak, self.fd
        self.nsapp = ak.NSApplication.sharedApplication()
        self.nsapp.setActivationPolicy_(self.k("NSApplicationActivationPolicyAccessory", 1))   # no Dock icon
        self.target = gui_target_class(fd).alloc().init()
        GUI_OWNER[0] = self
        self.item = ak.NSStatusBar.systemStatusBar().statusItemWithLength_(self.k("NSVariableStatusItemLength", -1.0))
        button = self.item.button()
        button.setTarget_(self.target)
        button.setAction_("fplToggle:")
        style = (self.k("NSWindowStyleMaskTitled", 1) | self.k("NSWindowStyleMaskClosable", 2) |
                 self.k("NSWindowStyleMaskUtilityWindow", 16) | self.k("NSWindowStyleMaskNonactivatingPanel", 128))
        self.panel = ak.NSPanel.alloc().initWithContentRect_styleMask_backing_defer_(
            fd.NSMakeRect(0, 0, self.W, self.H), style, self.k("NSBackingStoreBuffered", 2), False)
        self.panel.setTitle_("%s %s" % (bundle_name(), VERSION))      # v0.9.18: the dev build says so
        self.panel.setFloatingPanel_(True)
        self.panel.setHidesOnDeactivate_(False)
        self.panel.setReleasedWhenClosed_(False)
        self.panel.setBecomesKeyOnlyIfNeeded_(True)
        self.panel.setCollectionBehavior_(self.k("NSWindowCollectionBehaviorCanJoinAllSpaces", 1) |
                                          self.k("NSWindowCollectionBehaviorFullScreenAuxiliary", 256))   # also over a
        #                                                                     full-screen Pro Tools, on every desktop
        view = self.panel.contentView()
        top = self.H - 30
        self.dot = self.label(view, 10, top, 18, "●", 15, False)
        self.head = self.label(view, 30, top, self.W - 40, "Starting", 13, False, bold=True)
        self.line2 = self.label(view, 12, top - 20, self.W - 24, "")
        self.port = self.label(view, 12, top - 38, self.W - 24, "")
        self.separator(view, top - 48)
        self.lines = [self.label(view, 12, top - 66 - 18 * n, self.W - 24, "") for n in range(WINDOW_EVENTS)]
        self.separator(view, top - 66 - 18 * WINDOW_EVENTS + 6)
        try:                                     # v0.9.16: a wrapping label - the no-Accessibility note takes two lines
            self.note = ak.NSTextField.wrappingLabelWithString_("")
            self.note.setFont_(self.font(11, False))
            view.addSubview_(self.note)
        except Exception:
            self.note = self.label(view, 12, 44, self.W - 24, "", 11, False)
        self.set_note(start_note())
        if STANDALONE[0]:                        # v0.9.17 (S7c): the standalone also has Expert (settings.txt) + About
            row = (("HUI setup guide", "fplGuide:", 10, 128), ("Expert", "fplSettings:", 142, 82),
                   ("About", "fplAbout:", 228, 66), ("Hide", "fplHide:", 298, 74), ("Quit", "fplQuit:", 376, 74))
        else:
            row = (("HUI setup guide", "fplGuide:", 10, 150), ("Hide", "fplHide:", self.W - 196, 90),
                   ("Quit", "fplQuit:", self.W - 100, 90))
        for title, action, x, w in row:
            b = ak.NSButton.buttonWithTitle_target_action_(title, self.target, action)
            b.setFrame_(fd.NSMakeRect(x, 8, w, 30))
            view.addSubview_(b)
            if action == "fplHide:":
                self.hide_button = b
        self.timer = fd.NSTimer.timerWithTimeInterval_target_selector_userInfo_repeats_(
            GUI_TICK_S, self.target, "fplTick:", None, True)
        fd.NSRunLoop.currentRunLoop().addTimer_forMode_(self.timer, fd.NSRunLoopCommonModes)   # also while an alert is open
        self.tick()
        self.show()
        if WINDOW_HIDE_AFTER_S:                  # v0.9.22 (user): the start's window hides itself (line 296)
            self.hide_at = self.clock() + WINDOW_HIDE_AFTER_S
            self.count_down()

    def count_down(self):
        """v0.9.22 (the user: "Simply a timer for when the app starts. If the app is opened from the top bar by the clock
        it should not have the timer. The timer should replace the hide text on the button when counting down."): the
        Hide button shows the seconds left (HIDE_COUNT); at 0 the window hides as with Hide. Waits while an alert is
        open; the icon by the clock or a click on a window button ends the timer (the button says Hide again).
        v0.9.24 (the user: "switches back and forth between the count down and the word Hide. Every other second. And
        start at 30 seconds."): HIDE_TAKES_TURNS = the count on the start's own second (30 s), "Hide" the next, ..."""
        if self.hide_at is None:
            return
        left = self.hide_at - self.clock()
        if left <= 0:
            if self.modal:
                return
            self.log.line("(window hidden by its %g s start timer - the FabPL icon by the clock shows it again)" %
                          WINDOW_HIDE_AFTER_S)
            self.hide()
            return
        n = int(math.ceil(left))
        if HIDE_TAKES_TURNS and (int(math.ceil(WINDOW_HIDE_AFTER_S)) - n) % 2:
            self.set_hide_text("Hide")
        else:
            self.set_hide_text(HIDE_COUNT % n)

    def end_count(self):
        """v0.9.22: no more start timer - the Hide button says Hide again."""
        if self.hide_at is None:
            return
        self.hide_at = None
        self.set_hide_text("Hide")

    def set_hide_text(self, text):
        if text == self.hide_text or self.hide_button is None:
            return
        self.hide_text = text
        self.hide_button.setTitle_(text)

    def font(self, size, mono, bold=False):
        ak = self.ak
        try:
            if bold:
                return ak.NSFont.boldSystemFontOfSize_(size)
            if mono:
                return ak.NSFont.monospacedSystemFontOfSize_weight_(size, self.k("NSFontWeightRegular", 0.0))
            return ak.NSFont.systemFontOfSize_(size)
        except Exception:
            return ak.NSFont.systemFontOfSize_(size)

    def label(self, parent, x, y, w, text, size=11.0, mono=True, bold=False):
        f = self.ak.NSTextField.labelWithString_(text)
        f.setFrame_(self.fd.NSMakeRect(x, y, w, 18))
        f.setFont_(self.font(size, mono, bold))
        f.setLineBreakMode_(self.k("NSLineBreakByTruncatingTail", 4))
        parent.addSubview_(f)
        return f

    def separator(self, parent, y):
        box = self.ak.NSBox.alloc().initWithFrame_(self.fd.NSMakeRect(10, y, self.W - 20, 1))
        box.setBoxType_(self.k("NSBoxSeparator", 2))
        parent.addSubview_(box)

    def colour(self, kind):
        return getattr(self.ak.NSColor, GUI_COLOURS.get(kind, "systemOrangeColor"))()

    def set_title(self, kind):
        ak = self.ak
        title = ak.NSMutableAttributedString.alloc().initWithString_attributes_(
            "● ", {ak.NSForegroundColorAttributeName: self.colour(kind)})
        title.appendAttributedString_(ak.NSAttributedString.alloc().initWithString_(MENU_TITLE))
        self.item.button().setAttributedTitle_(title)

    def tick(self):
        if self.quit_req.is_set() and not self.modal:
            self.stop()
            return
        self.count_down()                        # v0.9.22: the start's hide timer (every tick, the view changed or not)
        v = self.view()
        if v is None:
            v = ("busy", "Starting", "", "", ())
        note = start_note()                      # v0.9.16: it changes while FabPL runs (Accessibility allowed later)
        if v == self.shown and note == self.note_text:
            return
        self.shown = v
        self.set_note(note)
        kind, head, line2, port, events = v
        self.set_title(kind)
        self.dot.setTextColor_(self.colour(kind))
        self.head.setStringValue_(GUI_KIND_WORDS.get(kind, "") + head)
        self.head.setTextColor_(self.colour("red") if kind == "red" else self.ak.NSColor.labelColor())
        self.line2.setStringValue_(line2 or "")
        self.port.setStringValue_(port or "")
        ev = list(events)[-WINDOW_EVENTS:]
        for n, f in enumerate(self.lines):
            f.setStringValue_(ev[n] if n < len(ev) else ("(no events yet)" if n == 0 else ""))
        restart = head == "Restart Pro Tools" or note == as_named(START_NOTE_NO_AX)   # v0.9.13: no AX = red
        self.note.setTextColor_(self.colour("red") if restart else self.ak.NSColor.secondaryLabelColor())

    def set_note(self, text):
        """v0.9.16: the bottom note. The no-Accessibility note gets two lines (it also says what to do when the switch is
        on already: a stale entry), every other note one line, cut with "..." as before."""
        if text == self.note_text:
            return
        self.note_text = text
        two = text == as_named(START_NOTE_NO_AX)
        self.note.setFrame_(self.fd.NSMakeRect(12, 40 if two else 44, self.W - 24, 32 if two else 18))
        self.note.setLineBreakMode_(self.k("NSLineBreakByWordWrapping", 0) if two else
                                    self.k("NSLineBreakByTruncatingTail", 4))
        self.note.setStringValue_(text)

    def show(self):
        if not self.placed:
            self.placed = True
            try:                                 # right under the icon, its right edge on the icon's right edge
                f = self.item.button().window().frame()
                self.panel.setFrameTopLeftPoint_(self.fd.NSMakePoint(
                    max(0.0, f.origin.x + f.size.width - self.W), f.origin.y))
            except Exception:
                self.panel.center()
        self.panel.orderFrontRegardless()

    def hide(self):
        self.end_count()                      # v0.9.22: the Hide button (or the timer itself) ends the timer
        self.panel.orderOut_(None)            # the icon by the clock shows it again

    def toggle(self):
        self.end_count()                      # v0.9.22: opened (or closed) from the icon by the clock = no timer
        if self.panel.isVisible():
            self.panel.orderOut_(None)
        else:
            self.show()

    def alert(self, title, text, buttons, body=None):
        a = self.ak.NSAlert.alloc().init()
        a.setMessageText_(title)
        a.setInformativeText_(text)
        if body is not None:                     # v0.9.11 (user): the guide wider and larger = its own text field
            try:
                a.setAccessoryView_(self.body_field(body))
            except Exception as exc:             # then the plain alert text, as before (narrow, small)
                a.setInformativeText_(body)
                self.log.line("(guide: the wide text field failed - %s: %s; shown the old way)" % (
                    type(exc).__name__, exc))
        for b in buttons:
            a.addButtonWithTitle_(b)
        self.modal = True
        try:
            self.nsapp.activateIgnoringOtherApps_(True)
            return a.runModal()
        finally:
            self.modal = False

    def body_field(self, text):
        """v0.9.11: a wrapping text field GUIDE_WIDTH points wide in GUIDE_FONT pt, as tall as its text; the alert
        grows to fit it (its own informative text stays narrow and 11 pt)."""
        f = self.ak.NSTextField.wrappingLabelWithString_(text)
        f.setFont_(self.font(GUIDE_FONT, False))
        f.setPreferredMaxLayoutWidth_(GUIDE_WIDTH)
        size = f.cell().cellSizeForBounds_(self.fd.NSMakeRect(0, 0, GUIDE_WIDTH, 10000))
        f.setFrame_(self.fd.NSMakeRect(0, 0, GUIDE_WIDTH, math.ceil(size.height)))
        return f

    def guide(self):
        self.end_count()                         # v0.9.22: a click in the window ends the start's hide timer
        self.alert("HUI setup for %s" % APP_NAME, "", ("OK",), body=guide_text())

    def settings(self):
        """v0.9.17 (S7c): settings.txt in TextEdit (written first if it is missing); FabPL reads it at its next start."""
        self.end_count()
        path, why = open_settings()
        self.log.line("(Expert in the window: %s)" % (                  # v0.9.19: the button's new name
            "%s opened in TextEdit - changes apply when FabPL opens again" % path if why is None else
            "%s could not be opened - %s" % (path, why)))

    def about(self):
        """v0.9.17 (S7): the About text in the wide text field (as the guide)."""
        self.end_count()
        self.alert("About %s" % APP_NAME, "", ("OK",), body=about_text())

    def ask_quit(self):
        self.end_count()
        conn = self.conn
        both = (PORTS == "link" and conn is not None and conn.connected() and
                link_can_stop(conn.link_name))   # v0.9.12 (D1 A): the third button - only a link that understands STOP
        if PORTS == "link":                      # v0.9.11: the link keeps the console (the old text was for own ports)
            text = "The SD+ goes blank. The FabPL link keeps Pro Tools' HUI console - start the app again any time."
            if both:                     # v0.9.14 (user): the button = QUIT_BOTH (line 291)
                text += (" \"%s\": the FabPL link and its HUI MIDI port \"%s\" stop too - Pro Tools loses its HUI "
                         "console until FabPL runs again and Pro Tools is restarted." % (QUIT_BOTH, PORT_TO_PRO_TOOLS))
        else:
            text = ("The SD+ goes blank and the FabPL ports close - Pro Tools loses its HUI console. Next time start "
                    "this app BEFORE Pro Tools.")
        answer = self.alert("Quit %s?" % APP_NAME, text, ("Quit", "Cancel") + ((QUIT_BOTH,) if both else ()))
        if answer == self.k("NSAlertFirstButtonReturn", 1000):
            self.log.line("(Quit in the window)")
            self.quit_req.set()
        elif both and answer == self.k("NSAlertThirdButtonReturn", 1002):
            sent = conn.stop_link()
            self.log.line("(%s in the window - %s)" % (QUIT_BOTH, "the link was told to stop" if sent else
                                                         "the link could not be told: it keeps running"))
            self.quit_req.set()

    def run(self):
        self.nsapp.run()

    def stop(self):
        """Ends run(). stop_ from a timer takes effect at the next event, so one is posted."""
        if self.stopped:
            return
        self.stopped = True
        self.nsapp.stop_(None)
        ev = self.ak.NSEvent.otherEventWithType_location_modifierFlags_timestamp_windowNumber_context_subtype_data1_data2_(
            self.k("NSEventTypeApplicationDefined", 15), self.fd.NSMakePoint(0, 0), 0, 0.0, 0, None, 0, 0, 0)
        self.nsapp.postEvent_atStart_(ev, True)

    def close(self):
        for job in (lambda: self.timer.invalidate(), lambda: self.panel.orderOut_(None),
                    lambda: self.ak.NSStatusBar.systemStatusBar().removeStatusItem_(self.item)):
            try:
                job()
            except Exception:
                pass
        GUI_OWNER[0] = None


def make_gui(app, quit_req, log):
    """v0.6: (MenuBar, "") or (None, why not). Needs PyObjC's AppKit (in the venv since session 23)."""
    try:
        import AppKit
        import Foundation
    except Exception as exc:
        return None, "no AppKit (%s)" % exc
    gui = MenuBar(AppKit, Foundation, lambda: app.gui_view, quit_req, log)
    try:
        gui.build()
    except Exception as exc:
        gui.close()
        return None, "the window could not be made (%s: %s)" % (type(exc).__name__, exc)
    return gui, ""


def install_sigint(quit_req):
    """While the window runs the main thread, Ctrl+C in Terminal = quit (Python runs the handler at the next tick)."""
    try:
        return signal.signal(signal.SIGINT, lambda signum, frame: quit_req.set())
    except Exception:
        return None


def restore_sigint(old):
    if old is not None:
        try:
            signal.signal(signal.SIGINT, old)
        except Exception:
            pass


def stdin_lines(quit_req, fd=None):
    """v0.6: the Terminal reader for the keys thread while the window runs. It looks at stdin every 0.2 s (select) and
    gives up when quit_req is set - unlike input(), which would still hold stdin when the app ends (Python can then
    stop with "could not acquire lock for <stdin>" at exit). Returns "" once quitting; EOFError at the end of input."""
    buf = [b""]

    def read_line():
        f = sys.stdin.fileno() if fd is None else fd
        while not quit_req.is_set():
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


def terminal_sd(line):
    """v0.8.1: the Terminal SD+. A k / n / w line -> (what, plan) with plan = [(seconds to wait first, event)], the events
    exactly as the SD+'s own callbacks put them in the inbox (without the time); a refusal text; or None = not such a line.
    k5 = key 5 tapped; k8 1.3 = key 8 held 1.3 s; n1 +3 / n1 -3 = knob 1, 3 clicks right / left; wr / wl = a swipe in
    from the right / left border. v0.9: f2 +3 -3 = TERM_FINE_DELAY_S to click on Pro Tools (Fine needs it in front),
    then the Fine key (KEY_ACTIONS "fine") held, TERM_FINE_AIM_S later knob 2 3 clicks right, then 3 left (the second
    group may be left out), TERM_CLICK_GAP_S apart, the key let go TERM_FINE_END_S after the last click. (f alone = the
    Fine test, below.)"""
    low = (line or "").strip().lower()
    if re.match(r"^f\s*\d", low):
        m = re.match(r"^f\s*(\d+)\s+([+-]?\d+)(?:\s+([+-]?\d+))?$", low)
        if not m:
            return "Terminal SD+: f2 +3 -3 = hold the Fine key, knob 2 three clicks right, then three left."
        fine = [k for k, a in sorted(KEY_ACTIONS.items()) if a == "fine"]
        if not fine:
            return "Terminal SD+: no key is \"fine\" in KEY_ACTIONS (line 36)."
        k = int(m.group(1))
        groups = [int(g) for g in m.groups()[1:] if g is not None]
        if not 1 <= k <= KNOBS:
            return "Terminal SD+: there is no knob %d (knobs 1-%d)." % (k, KNOBS)
        if any(n == 0 or abs(n) > TERM_CLICKS_MAX for n in groups):
            return "Terminal SD+: turn a knob 1 to %d clicks (+ right, - left)." % TERM_CLICKS_MAX
        plan = [(TERM_FINE_DELAY_S, ("key", fine[0] - 1, True))]
        for n in groups:
            for _ in range(abs(n)):
                plan.append((TERM_FINE_AIM_S if len(plan) == 1 else TERM_CLICK_GAP_S,
                             ("dial", k - 1, "TURN", 1 if n > 0 else -1)))
        plan.append((TERM_FINE_END_S, ("key", fine[0] - 1, False)))
        what = ("CLICK ON THE Pro-Q 4 WINDOW NOW, then hands off - in %g s: Fine key %d held, after %g s knob %d %s, %g s "
                "apart, let go %g s after the last click" % (TERM_FINE_DELAY_S, fine[0], TERM_FINE_AIM_S, k,
                                                             " then ".join("%+d" % n for n in groups), TERM_CLICK_GAP_S,
                                                             TERM_FINE_END_S))
        return what, plan
    m = re.match(r"^p\s*(\d+)$", low)            # v0.9.25: p1 = preset 1 (the SD+ is on loan: test by Terminal)
    if m:
        k = int(m.group(1))
        keys = [n for n, a in sorted(KEY_ACTIONS.items()) if a == "presets"]
        if not keys:
            return "Terminal SD+: no key is \"presets\" in KEY_ACTIONS (line 36)."
        if not 1 <= k <= min(len(PRESETS), KEYS):
            return "Terminal SD+: there is no preset %d on a key (presets 1-%d)." % (k, min(len(PRESETS), KEYS))
        what = ("CLICK ON THE Pro-Q 4 WINDOW'S TITLE BAR NOW, then hands off the mouse - in %g s: key %d (Presets), %g s "
                "later key %d (%s)" % (TERM_FINE_DELAY_S, keys[0], TERM_PRESET_GAP_S, k, PRESETS[k - 1][0]))
        return what, [(TERM_FINE_DELAY_S, ("key", keys[0] - 1, True)), (TERM_KEY_TAP_S, ("key", keys[0] - 1, False)),
                      (TERM_PRESET_GAP_S, ("key", k - 1, True)), (TERM_KEY_TAP_S, ("key", k - 1, False))]
    m = re.match(r"^k\s*(\d+)(?:\s+(\d+(?:\.\d+)?))?$", low)
    if m:
        k = int(m.group(1))
        hold = float(m.group(2)) if m.group(2) else TERM_KEY_TAP_S
        if not 1 <= k <= KEYS:
            return "Terminal SD+: there is no key %d (keys 1-%d)." % (k, KEYS)
        if not 0 < hold <= TERM_KEY_MAX_S:
            return "Terminal SD+: hold a key more than 0 and at most %g s." % TERM_KEY_MAX_S
        what = "key %d %s" % (k, "tapped" if m.group(2) is None else "held %g s" % hold)
        return what, [(0.0, ("key", k - 1, True)), (hold, ("key", k - 1, False))]
    m = re.match(r"^n\s*(\d+)\s+([+-]?\d+)$", low)
    if m:
        k, n = int(m.group(1)), int(m.group(2))
        if not 1 <= k <= KNOBS:
            return "Terminal SD+: there is no knob %d (knobs 1-%d)." % (k, KNOBS)
        if n == 0 or abs(n) > TERM_CLICKS_MAX:
            return "Terminal SD+: turn a knob 1 to %d clicks (+ right, - left)." % TERM_CLICKS_MAX
        step = 1 if n > 0 else -1
        what = "knob %d %+d click%s, %g s apart" % (k, n, "" if abs(n) == 1 else "s", TERM_CLICK_GAP_S)
        return what, [(0.0 if j == 0 else TERM_CLICK_GAP_S, ("dial", k - 1, "TURN", step)) for j in range(abs(n))]
    m = re.match(r"^w\s*([a-z])$", low)
    if m:
        if m.group(1) not in TERM_SWIPES:
            return "Terminal SD+: wr = a swipe in from the right border, wl = from the left border."
        x, x2 = TERM_SWIPES[m.group(1)]
        what = "swipe in from the %s border (x %d -> %d)" % ("right" if m.group(1) == "r" else "left", x, x2)
        return what, [(0.0, ("touch", "DRAG", {"x": x, "y": 50, "x_out": x2, "y_out": 50}))]
    return None


def terminal_sd_run(what, plan, inbox, say, quit_req):
    """v0.8.1: put the Terminal SD+'s events in the inbox at their times (on the Terminal keys' thread). Quitting meanwhile
    = only the key let-goes still go in (no key stays held)."""
    say("TERMINAL SD+: %s" % what)
    for wait_s, ev in plan:
        if wait_s > 0 and quit_req.wait(wait_s):
            for _, rest in plan:
                if rest[0] == "key" and rest[2] is False:
                    inbox.put((now(),) + rest)
            return
        inbox.put((now(),) + ev)


def terminal_keys(read_line, inbox, say, quit_req):
    """The Terminal keys (q s t f h). v0.6: on their own thread while the window runs on the main thread; q, the end of
    input or Ctrl+C sets quit_req. A line typed after the window's Quit does nothing."""
    try:
        while not quit_req.is_set():
            try:
                line = read_line()
            except EOFError:
                if not quit_req.is_set():
                    say("(input closed - quitting)")
                break
            except KeyboardInterrupt:
                say("(Ctrl+C - quitting)")
                break
            if quit_req.is_set():
                break
            letters = [c for c in (line or "").strip().lower() if not c.isspace()]
            if "q" in letters:
                break
            tm = re.match(r"^\s*t\s*(\d{1,2})?\s*$", (line or "").lower())
            if tm:
                reply = queue.Queue()
                inbox.put((now(), "cmd", "pq4 test", reply, int(tm.group(1)) if tm.group(1) else None))
                try:
                    text = reply.get(timeout=1.0)
                    if text:
                        say(text)
                except queue.Empty:
                    say("(no answer: the app's worker does not answer - tell me)")
                continue
            sd = terminal_sd(line)                # v0.8.1: the Terminal SD+ (k / n / w)
            if sd is not None:
                if isinstance(sd, str):
                    say(sd)
                else:
                    inbox.put((now(), "cmd", "terminal sd"))      # v0.9.25: it stands in for a missing SD+
                    terminal_sd_run(sd[0], sd[1], inbox, say, quit_req)
                continue
            for c in letters:
                if c == "s":
                    reply = queue.Queue()
                    inbox.put((now(), "cmd", "status", reply))
                    try:
                        for text in reply.get(timeout=1.0):
                            say(text)
                    except queue.Empty:
                        say("(no status: the app's worker does not answer - tell me)")
                elif c == "f":
                    reply = queue.Queue()
                    inbox.put((now(), "cmd", "fine test", reply))
                    try:
                        text = reply.get(timeout=1.0)
                        if text:
                            say(text)
                    except queue.Empty:
                        say("(no answer: the app's worker does not answer - tell me)")
                elif c in ("h", "?"):
                    say(HELP)
                else:
                    say("Unknown key \"%s\" - h + Return = help." % c)
    finally:
        quit_req.set()


# ---- Outside world (the bench replaces these) -------------------------------------------
def on_mac():
    return platform.system() == "Darwin"


def running_app_names():
    """Names of the running Mac apps, or None if they cannot be read."""
    try:
        from AppKit import NSWorkspace
        apps = NSWorkspace.sharedWorkspace().runningApplications()
        return [str(a.localizedName() or "") for a in apps]
    except Exception:
        return None


def pro_tools_pids():
    """Pro Tools' process id(s): pgrep first (a Terminal program's NSWorkspace list may be stale), then NSWorkspace."""
    pids = []
    try:
        out = subprocess.run(["pgrep", "-x", PRO_TOOLS_NAME], capture_output=True, text=True, timeout=2).stdout
        pids = [int(x) for x in out.split() if x.isdigit()]
    except Exception:
        pass
    if not pids:
        try:
            from AppKit import NSWorkspace
            for a in NSWorkspace.sharedWorkspace().runningApplications():
                if str(a.localizedName() or "") == PRO_TOOLS_NAME:
                    pids.append(int(a.processIdentifier()))
        except Exception:
            pass
    return pids


def make_ax(prompt=True):
    """(Ax, None), or (None, why not). v0.9.13: as FabPL.app (BUNDLE) it asks with the prompt option - macOS shows its own
    question and puts Fabulous Plus Link into its Accessibility list (switched off); AX_TRUST[0] = what macOS said.
    v0.9.16: prompt=False (App.ax_recheck, every AX_RECHECK_S) = the plain check only - macOS' question once per start."""
    try:
        import ApplicationServices as AS
    except Exception as exc:
        return None, "macOS accessibility (PyObjC ApplicationServices) is not available (%s)" % exc
    asked = False
    try:
        if BUNDLE[0] and prompt:
            trusted = bool(AS.AXIsProcessTrustedWithOptions({AS.kAXTrustedCheckOptionPrompt: True}))
            asked = not trusted
        else:
            trusted = bool(AS.AXIsProcessTrusted())
    except Exception:
        trusted = True
    AX_TRUST[0] = trusted
    if not trusted:
        return None, "%s is not allowed under System Settings > Privacy & Security > Accessibility%s" % (ax_who(), (
            " (macOS was asked to show its question: switch %s on there - FabPL asks macOS again every %g s and starts "
            "AX by itself; on already? remove it there with -, then quit FabPL and open it again)" % (
                ax_who(), AX_RECHECK_S) if AX_RECHECK_S else
            " (macOS was asked to show its question: switch %s on there, then quit FabPL and open it again)" % ax_who())
            if asked else "")
    api = {"copy": AS.AXUIElementCopyAttributeValue, "perform": AS.AXUIElementPerformAction,
           "app": AS.AXUIElementCreateApplication, "timeout": getattr(AS, "AXUIElementSetMessagingTimeout", None),
           "pids": pro_tools_pids}
    return Ax(api), None


def make_pointer(ax):
    """(Mouse, Screen, None), or (None, None, why not): what Fine by scrolls needs (Quartz + accessibility)."""
    if ax is None:
        return None, None, "AX is not available"
    try:
        import Quartz
    except Exception as exc:
        return None, None, "pyobjc Quartz is not available (%s) - in Terminal: %s" % (exc, QUARTZ_LINE)
    try:
        import ApplicationServices as AS
    except Exception as exc:
        return None, None, "macOS accessibility (PyObjC ApplicationServices) is not available (%s)" % exc
    mouse = Mouse(Quartz)
    try:
        mouse.self_test()
    except Exception as exc:
        return None, None, "pointer / scroll events cannot be made (%r)" % exc
    return mouse, Screen(AS, ax), None


def front_app_name():
    """The front app's name through accessibility (ax_who() must be allowed), or None."""
    try:
        from ApplicationServices import AXUIElementCreateSystemWide, AXUIElementCopyAttributeValue
        err, app = AXUIElementCopyAttributeValue(AXUIElementCreateSystemWide(), "AXFocusedApplication", None)
        if err != 0 or app is None:
            return None
        err, title = AXUIElementCopyAttributeValue(app, "AXTitle", None)
        return str(title) if err == 0 and title is not None else None
    except Exception:
        return None


class HidC:
    """The C functions of the hidapi library inside the pip package 'hidapi' (module hid)."""

    def __init__(self, path):
        self.lib = ctypes.CDLL(path)
        self.lib.hid_darwin_set_open_exclusive.argtypes = [ctypes.c_int]
        self.lib.hid_darwin_set_open_exclusive.restype = None
        self.lib.hid_error.argtypes = [ctypes.c_void_p]
        self.lib.hid_error.restype = ctypes.c_wchar_p

    def set_exclusive(self, value):
        self.lib.hid_darwin_set_open_exclusive(1 if value else 0)

    def last_error(self):
        try:
            return self.lib.hid_error(None) or ""
        except Exception:
            return ""

    def device_error(self, handle):
        """v0.9.26: hid_error() of one open device (the streamdeck package loads this same library file, so its handle
        is valid here) - the IOReturn text of that device's last failed call."""
        return self.lib.hid_error(handle) or ""


def open_hid_c_library(hid_module):
    return HidC(hid_module.__file__)


def install_find_library_hook(path):
    """Make the streamdeck package load hidapi from the pip package instead of Homebrew."""
    original = ctypes.util.find_library

    def find_library(name):
        if name in HIDAPI_NAMES:
            return path
        return original(name)

    ctypes.util.find_library = find_library
    return original


def skip_homebrew_lookup():
    try:
        from StreamDeck.Transport.LibUSBHIDAPI import LibUSBHIDAPI
        LibUSBHIDAPI.Library.HOMEBREW_PREFIX = "(not used: hidapi comes from the pip package)"
    except Exception:
        pass


def load_libraries():
    """A dict of what is needed, or a text saying what is missing."""
    missing = "The package '%s' is missing. In Terminal run:\n    %s\nthen the app's line again."
    if STANDALONE[0]:                    # v0.9.17: the standalone carries its packages - nothing to install (%.0s = the
        missing = "The package '%s' is missing from FabPL.app - this copy of the app is incomplete: get it again.%.0s"
        #                                                                         install line, left out)
    if rtmidi is None:
        return missing % ("python-rtmidi", INSTALL_LINE)
    try:
        import hid
    except ImportError:
        return missing % ("hidapi", INSTALL_LINE)
    path = getattr(hid, "__file__", "") or ""
    if not hasattr(hid, "device") or not path.endswith((".so", ".dylib", ".pyd")):
        return ("A different package called 'hid' is installed, not 'hidapi'. In Terminal run:\n"
                "    %s -m pip uninstall -y hid\n    %s\nthen the app's line again." % (
                    command_path(sys.executable or "python3"), INSTALL_LINE))
    try:
        from StreamDeck.DeviceManager import DeviceManager
    except ImportError:
        return missing % ("streamdeck", INSTALL_LINE)
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        return missing % ("pillow", INSTALL_LINE)
    return {"hid": hid, "DeviceManager": DeviceManager, "Image": Image, "ImageDraw": ImageDraw, "ImageFont": ImageFont}


def owner_apps_running(names):
    found = []
    for needle, label in OWNER_APPS:
        hits = [n for n in (names or []) if needle in n.lower()]
        if hits:
            found.append((label, hits))
    return found


def owner_text(owners):
    """v0.8.2: the running apps that may hold the SD+, for a line: 'SoundFlow (SoundFlow) and the Elgato ...'."""
    return " and ".join("%s (%s)" % (label, ", ".join(sorted(set(hits)))) for label, hits in owners)


def open_failure_kind(exc, err, owners=()):
    """v0.9.22: why the SD+ did not open - "blocked" (macOS: Input Monitoring), "owners" (a program of the start rule
    runs), "busy" (held by another program) or "other". v0.9.26: "write" = it opened, then its first write failed with
    no busy code - not another program's doing, so a running SoundFlow is not blamed (session 70)."""
    e = ("%s %s" % (err or "", exc)).lower()
    if IORETURN_NOT_PERMITTED in e or "not permitted" in e:
        return "blocked"
    busy = IORETURN_BUSY in e or "exclusive" in e
    if SD_WRITE_FAILED in e and not busy:
        return "write"
    if owners:
        return "owners"
    if busy:
        return "busy"
    return "other"


def open_failure_text(exc, err, owners=()):
    """The log's text when the SD+ is there but did not open. v0.9.22: FabPL tries again by itself (SD_RECHECK_S), so
    quitting the other program is enough - no restart; macOS' Input Monitoring still needs FabPL opened again."""
    head = "Could not open the Stream Deck + (%s). hidapi says: %s" % (exc, err or "(nothing)")
    kind = open_failure_kind(exc, err, owners)
    again = "FabPL tries again every %g s and takes the SD+ when it is free (no restart)." % SD_RECHECK_S
    if kind == "owners":                 # v0.8.2: the start rule tried the SD+ although they run - name who holds it
        why = "%s %s the SD+ for itself. Quit it - %s" % (
            owner_text(owners), "are running - one of them holds" if len(owners) > 1 else "is running and holds", again)
        if any(label == "SoundFlow" for label, hits in owners):
            why += (" SoundFlow: its icon by the clock > Quit; no icon there = its background part, which starts with Pro "
                    "Tools: quit Pro Tools, then open it again after FabPL has the SD+.")
    elif kind == "busy":
        why = ("Another program holds the SD+ for itself - SoundFlow, the Elgato Stream Deck app or the SD+ probe "
               "is probably still running. Quit it - " + again)
    elif kind == "blocked":
        why = ("macOS blocked it. Open System Settings > Privacy & Security > Input Monitoring, switch %s on, then "
               "open FabPL again." % bundle_name() if BUNDLE[0] else    # v0.9.14: FabPL.app is the one to allow
               "macOS blocked it. Open System Settings > Privacy & Security > Input Monitoring, switch Terminal on, "
               "quit Terminal (Cmd+Q), open it again and start the app again.")
    elif kind == "write":                # v0.9.26 (session 70): seen 3 times, each after a re-plug into a USB hub
        why = ("macOS opened the SD+ but refused FabPL's first write to it - no other program's doing. Seen after the "
               "SD+ was plugged into a USB hub while the Mac ran: macOS then gave it a fallback driver. Plug it into a "
               "USB port on the Mac itself, or restart the Mac with it plugged in; FabPL looks again every %g s and "
               "takes it by itself." % SD_RECHECK_S)   # (session 70, test 87: a port on the Mac itself = the right driver)
    else:
        why = "Unplug the SD+ and plug it in again - %s If it keeps failing, send me this." % again
    return head + "\n" + why


def open_failure_view(exc, err, owners=()):
    """v0.9.22: the window's red (head, detail) when the SD+ is there but did not open (short: one window line)."""
    kind = open_failure_kind(exc, err, owners)
    if kind == "blocked":
        return "Stream Deck + blocked by macOS", "Input Monitoring: switch %s on, then open %s again" % (
            ax_who(), "FabPL" if BUNDLE[0] else "Terminal")
    if kind == "owners":
        return "Stream Deck + in use", "%s holds it - quit it, FabPL then takes it" % " or ".join(
            label for label, hits in owners)
    if kind == "busy":
        return "Stream Deck + in use", "Another program holds it - quit it, FabPL then takes it"
    if kind == "write":                  # v0.9.26
        return "Stream Deck + not writable", "Plug it into a port on the Mac itself, or restart the Mac"
    return "Stream Deck + not opened", "Unplug it, plug it in again - FabPL takes it by itself"


def close_port(port):
    for name in ("cancel_callback", "close_port", "delete"):
        fn = getattr(port, name, None)
        if fn:
            try:
                fn()
            except Exception:
                pass


HELP_SD_FORMAT = """On the SD+ (v0.5): Mode key tap = Standard <-> Dynamics, held 1 s = Fab Q4. Standard: knobs Gain / Frequency / Q /
Shape; hold Fine = the pointer goes onto the band's Hz value in Pro-Q 4, knob 2 fine-tunes Frequency, knob 4 = Slope.
Dynamics: knobs Dynamic Range / Threshold / Attack / Release. Swipe in from the strip's right border = %s, from the
left border = %s. Keys (Standard): %s. Presets (v0.9.25): pick one = a new band set to it - FabPL double-clicks the
band's dot in Pro-Q 4 and types its Hz (move the mouse = stop)."""


def help_texts():
    """v0.9.17: (HELP_SD, HELP) from the settings as they are now - the standalone's settings.txt may change
    KEY_ACTIONS / KEY_TITLES / SWIPE_IN_FROM_* (so the two texts are not in settings.txt)."""
    sd = HELP_SD_FORMAT % (SWIPE_IN_FROM_RIGHT, SWIPE_IN_FROM_LEFT, ", ".join(
        "%d %s%s" % (k, KEY_TITLES.get(k, a), " (hold)" if a == "fine" else "") for k, a in sorted(KEY_ACTIONS.items())))
    return sd, HELP_KEYS + sd


def use_help_texts():
    global HELP_SD, HELP
    HELP_SD, HELP = help_texts()


#   v0.9.14: FabPL.app logs only HELP_SD at start (it has no Terminal keys); a Terminal start logs all of HELP
HELP_KEYS = """Type a letter and press Return (click in this Terminal window first):
  The window: click the FabPL icon by the clock = show / hide it (its Quit = q).
  s  status      h  this help      q  quit (blanks the SD+; through the FabPL link Pro Tools keeps its console)
  f  Fine test: the app turns knob 2 (Frequency) itself, with and without Fine (~1 min; then click on Pro Tools)
  t  Pro-Q 4 test (t4 = on band 4): the app presses its own keys and turns its own knobs - Shape, On/Off, Solo,
     Dynamics knobs + keys, Audition, Mode key, Fine + Slope - reads Pro-Q 4 back and puts every value back (~1.5 min)
  The Terminal SD+ (v0.8.1): k5 = tap key 5, k8 1.3 = hold key 8 1.3 s (= Fab Q4), n1 +3 / n1 -3 = knob 1 three
     clicks right / left, wr / wl = swipe in from the right / left border; f2 +3 -3 (v0.9, Standard mode) = 5 s to click
     on the Pro-Q 4 window, then hold Fine, knob 2 three clicks right then three left, then let go; p1 / p2 (v0.9.25) =
     5 s to click the Pro-Q 4 window's title bar, then key 2 (Presets) and key 1 / 2 = that preset
"""
HELP_SD, HELP = help_texts()


# ---- v0.9.12: FabPL.app (fabpl_bundle.py, py2app) - no Terminal ----------------------------------------------------
def start_dialog(text):
    """FabPL.app has no Terminal: a start problem is shown in a dialog (one OK button). False = AppKit missing."""
    try:
        import AppKit
        nsapp = AppKit.NSApplication.sharedApplication()
        nsapp.setActivationPolicy_(getattr(AppKit, "NSApplicationActivationPolicyAccessory", 1))
        a = AppKit.NSAlert.alloc().init()
        a.setMessageText_("%s could not start" % APP_NAME)
        a.setInformativeText_(text)
        a.addButtonWithTitle_("OK")
        nsapp.activateIgnoringOtherApps_(True)
        a.runModal()
        return True
    except Exception:
        return False


def refuse(text, bundle=False):
    """A start problem: printed (Terminal); FabPL.app: also in the log (NOT STARTED) and a dialog. Returns 2."""
    print(text)
    if bundle:
        log = Log(LOG_FILE, now())
        log.line("NOT STARTED (FabPL.app): " + text, False)
        log.close()
        start_dialog(text)
    return 2


def bundle_executable():
    """FabPL.app's own program (Contents/MacOS/FabPL); started with --link it is the link. None = not known."""
    try:
        import Foundation
        path = Foundation.NSBundle.mainBundle().executablePath()
    except Exception:
        return None
    return str(path) if path else None


def start_link(conn, exe, popen=None, clock=None, pause=None):
    """D1 A: no link running -> FabPL.app starts it as its own program in a new session (it keeps running when the app
    quits, until logout or QUIT_BOTH, line 291), then connects within LINK_START_S. None = connected; else why
    not (a text for the user)."""
    clock = clock or time.monotonic
    pause = pause or time.sleep
    if not exe:
        return "FabPL.app could not find its own program to start the FabPL link with."
    try:
        (popen or subprocess.Popen)([exe, "--link"], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                    stderr=subprocess.DEVNULL, start_new_session=True, close_fds=True)
    except (OSError, ValueError) as exc:
        return "The FabPL link could not be started (%s: %s)." % (type(exc).__name__, exc)
    end = clock() + LINK_START_S
    while True:
        why = conn.connect()
        if why is None or not conn.absent:
            return why
        if clock() >= end:
            return ("The FabPL link did not start within %g s (LINK_START_S, line 290). Its log "
                    "%s says why." % (LINK_START_S, link_log_name()))
        pause(0.1)


def install_sigterm(quit_req):
    """FabPL.app: SIGTERM (kill) = quit cleanly (the SD+ blanked), as Ctrl+C does in Terminal."""
    try:
        return signal.signal(signal.SIGTERM, lambda signum, frame: quit_req.set())
    except Exception:
        return None


def restore_sigterm(old):
    if old is not None:
        try:
            signal.signal(signal.SIGTERM, old)
        except Exception:
            pass


# ---- v0.9.17 (S7): the standalone FabPL.app - its places, the one-link check (v0.9.29: no settings dialog) --------------
OTHER_LINK_TEXT = ('The MIDI port "%(port)s" is there, but no FabPL link answers at %(sock)s: another FabPL runs from '
                   'another place - a Terminal link, the other FabPL.app (the dev build or the standalone: each keeps its '
                   'link in its own folder), or a FabPL with its own ports. Only one may run (both want the SD+ and the '
                   'port): quit that one (its window: Quit > "%(both)s"; a Terminal link: q + Return in its window), '
                   'then start FabPL again and restart Pro Tools.')


def in_app_bundle(path=None):
    """v0.9.17 (S7): True = this code runs from INSIDE an .app - the standalone build (py2app without -A). The alias
    build is an .app too (sys.frozen "macosx_app" in both, test 66), but its fabpl.py resolves to the source folder."""
    return ".app/Contents/" in os.path.realpath(path or __file__)


def use_places(bundle):
    """v0.9.17 (S7a, the user's decision a): the STANDALONE FabPL.app keeps its log in LOGS_DIR and the link's socket
    (with settings.txt) in SUPPORT_DIR; Terminal and the alias build keep this file's folder (v0.9.23: folder_places).
    -> STANDALONE[0]."""
    global LOG_FILE, LINK_SOCKET
    STANDALONE[0] = bool(bundle) and in_app_bundle()
    if STANDALONE[0]:
        LOG_FILE = os.path.join(LOGS_DIR, "fabpl_log.txt")
        LINK_SOCKET = os.path.join(SUPPORT_DIR, "fabpl_link.sock")      # = fabpl_link.py's (v3.2) in the standalone
    return STANDALONE[0]


def link_log_name():
    return os.path.join(LOGS_DIR, "fabpl_link_log.txt") if STANDALONE[0] else "fabpl_link_log.txt"


def other_link_text():
    """v0.9.17 (S7b): the port is there but no link answers at this app's socket = another FabPL runs elsewhere."""
    return OTHER_LINK_TEXT % {"port": PORT_TO_PRO_TOOLS, "sock": LINK_SOCKET, "both": QUIT_BOTH}


def tested_with_dialog():
    """v0.9.28 (session 72, the user): the standalone's FIRST start (settings.txt written; v0.9.29: or one another
    version wrote) - an alert says what FabPL was tested with (TESTED_WITH_TITLE + TESTED_WITH), one OK. -> True =
    shown, False = no alert could be shown. (v0.9.29: the settings dialog that stood here is gone - no question.)"""
    try:
        import AppKit
        nsapp = AppKit.NSApplication.sharedApplication()
        nsapp.setActivationPolicy_(getattr(AppKit, "NSApplicationActivationPolicyAccessory", 1))
        a = AppKit.NSAlert.alloc().init()
        a.setMessageText_("%s: %s" % (APP_NAME, TESTED_WITH_TITLE))
        a.setInformativeText_(TESTED_WITH)
        a.addButtonWithTitle_("OK")
        nsapp.activateIgnoringOtherApps_(True)
        a.runModal()
        return True
    except Exception:
        return False


# ---- Main -------------------------------------------------------------------------------
def main(argv=None, read_line=input):
    argv = sys.argv[1:] if argv is None else argv
    force = "force" in [a.lower() for a in argv]
    bundle = BUNDLE[0] = "bundle" in [a.lower() for a in argv]     # v0.9.12: started as FabPL.app (no Terminal)
    BUNDLE_NAME[0] = running_bundle_name() if bundle else None     # v0.9.18: the dev build's own name in the texts
    standalone = use_places(bundle)      # v0.9.17 (S7a): the standalone FabPL.app keeps its files in ~/Library
    print("%s (%s) %s - Python %s%s" % (APP_NAME, MENU_TITLE, VERSION, sys.version.split()[0],
                                         (" - FabPL.app" + (" (standalone)" if standalone else "")) if bundle else ""))
    if not on_mac():
        return refuse("This app runs on the Mac only (it makes macOS virtual MIDI ports and opens the SD+).", bundle)
    if sys.version_info < (3, 10):
        return refuse("Python 3.10 or newer is needed. Start the app with:\n    %s" % RUN_LINE, bundle)
    notes = []
    if standalone:                       # v0.9.17 (S7c): settings.txt in place of fabpl.py's lines 33-298
        notes = load_settings()          # v0.9.29: never a question, never a stop (a bad file = backed up)
    problems = settings_problems()
    if problems:
        return refuse("Settings: " + "; ".join(problems) + ".", bundle)
    libs = load_libraries()
    if isinstance(libs, str):
        return refuse(libs, bundle)
    owners = [] if force else owner_apps_running(running_app_names())
    if owners:                           # v0.8.2: the start rule - try to open the SD+ first, refuse only if that fails
        print("Running: %s - it may hold the Stream Deck +. Trying to open the SD+ first ..." % owner_text(owners))
    api = getattr(rtmidi, "API_MACOSX_CORE", getattr(rtmidi, "API_UNSPECIFIED", 0))
    look_in = rtmidi.MidiIn(api, CLIENT_NAME + " check")
    look_out = rtmidi.MidiOut(api, CLIENT_NAME + " check")
    try:
        sources = [str(p) for p in look_in.get_ports()]
        destinations = [str(p) for p in look_out.get_ports()]
    finally:
        close_port(look_in)
        close_port(look_out)
    old = sorted(set(p for p in sources + destinations if any(o in p for o in OLD_PORTS)))
    if old:
        return refuse("The old ports %s exist - the old Fab Q4 app (sfs_fabq4_app.py) or the HUI read-back probe runs in "
                      "another Terminal window. Quit that one first (q + Return there), then start this app again." %
                      ", ".join("\"%s\"" % p for p in old), bundle)
    conn = None
    link_started = False
    if PORTS == "link":                  # v0.8: through the FabPL link - it owns the ports (no "already exist" check)
        conn = LinkConn()
        why = conn.connect()
        if why is not None and conn.absent and (any(PORT_TO_PRO_TOOLS in p for p in sources) or
                                                any(PORT_FROM_PRO_TOOLS in p for p in destinations)):
            return refuse(other_link_text(), bundle)     # v0.9.17 (S7b): one link only - never a second port
        if why is not None and bundle and conn.absent:   # v0.9.12 (D1 A): FabPL.app starts the link itself
            print("No FabPL link running - FabPL.app starts it ...")
            why = start_link(conn, bundle_executable())
            link_started = why is None
        if why is not None:
            return refuse(why, bundle)
    elif any(PORT_TO_PRO_TOOLS in p for p in sources) or any(PORT_FROM_PRO_TOOLS in p for p in destinations):
        return refuse("The ports \"%s\" already exist - %s or the FabPL link runs in another Terminal window. Quit that "
                      "one first (q + Return there, or Quit in its window), then start the app again. (With the link "
                      "running, set line 81 PORTS = \"link\".)" % (PORT_TO_PRO_TOOLS, APP_NAME), bundle)
    log = Log(LOG_FILE, now())
    try:
        for text in notes:               # v0.9.17: what settings.txt changed (or that it was written / backed up)
            log.line(text)
        if link_started:
            log.line("FabPL.app started the FabPL link (%s) - it keeps running when FabPL quits (until logout, or "
                     "\"%s\")." % (conn.link_name, QUIT_BOTH))
        rc = run(libs, api, log, read_line, conn, owners, bundle)
        if bundle and rc == 2:           # v0.9.12: no Terminal - the reason in a dialog too
            start_dialog(log.reason or log.last)
        return rc
    finally:
        log.close()
        if conn is not None:
            conn.close()


def run(libs, api, log, read_line, conn=None, owners=(), bundle=False):
    say = log.line
    hidc = open_hid_c_library(libs["hid"])
    skip_homebrew_lookup()
    inbox = queue.Queue()
    keeper = DeckKeeper(libs, hidc, inbox, log, owners)   # v0.9.22: no SD+ = FabPL runs on, red, and takes it later
    keeper.find(now())
    stopping = threading.Event()
    threads = []
    out_port = in_port = None
    drawer = app = None
    try:
        beside = ""
        if owners and keeper.deck is not None:     # v0.8.2: the start rule - it opened although they run
            beside = "%s run%s beside this app" % (owner_text(owners), "" if len(owners) > 1 else "s")
            say("%s%s - the SD+ opened for this app alone, so it stays this app's until q." % (beside, (
                " (SoundFlow's background part starts with Pro Tools)" if any(
                    label == "SoundFlow" for label, hits in owners) else "")))
        if conn is not None:             # v0.8: the FabPL link stands in for the two ports
            out_port, in_port = LinkOut(conn), LinkIn(conn)
            conn.notify = lambda what, text: inbox.put((now(), "link", what, text))
        else:
            out_port = rtmidi.MidiOut(api, CLIENT_NAME)
            in_port = rtmidi.MidiIn(api, CLIENT_NAME)
            out_port.open_virtual_port(PORT_TO_PRO_TOOLS)
            in_port.open_virtual_port(PORT_FROM_PRO_TOOLS)
        in_port.ignore_types(sysex=False, timing=True, active_sense=True)
        sender = Sender(out_port)
        ax, why = make_ax() if USE_AX else (None, "USE_AX is False")
        say("AX: " + ("ready - the band keys skip unused bands; next band past the last band in use adds one" if ax else
                      why + " - the band keys step through every band (as in v0)"))
        mouse = screen = None
        if FINE_BY_SCROLL:
            mouse, screen, pwhy = make_pointer(ax)
            say("Fine: " + ("hold the Fine key = the pointer goes onto the band's Hz value in Pro-Q 4 and knob 2 makes tiny "
                            "scrolls there (pointer moves + wheel only, never a click); move the mouse = stop at once"
                            if mouse else pwhy + " - Fine works as in v0.3 (1 HUI unit per click)"))
        stepper = AxStepper(ax, inbox.put, now, threaded=True) if ax is not None else None
        app = App(sender, now, log, front_app_name, ax=ax, mouse=mouse, screen=screen, stepper=stepper)
        app.link = conn
        keeper.app = app
        app.sd_missing = keeper.missing
        LAST_APP[0] = app
        if ax is None and USE_AX and AX_RECHECK_S:        # v0.9.16: not allowed at start - App.ax_recheck asks again

            def ax_later():
                got, gwhy = make_ax(prompt=False)
                if got is None:
                    return None
                m, s, pwhy = make_pointer(got) if FINE_BY_SCROLL else (None, None, "FINE_BY_SCROLL (line 55) is False")
                st = AxStepper(got, inbox.put, now, threaded=True)
                threading.Thread(target=st.run, args=(stopping,), daemon=True).start()
                return got, m, s, st, pwhy
            app.ax_later = ax_later
        app.beside = beside              # v0.8.2: the start rule - window line at the first Ready, status line (s)
        say("Layout %s: mode key %s; knob 4 = %s; AX steps (Shape, Dynamics) on their own thread%s" % (
            VERSION, ", ".join(str(k) for k, a in sorted(KEY_ACTIONS.items()) if a == "mode") or "none",
            "Shape (Slope while Fine is held)" if KNOB_4 == "shape" else "Slope", "" if stepper else " - no AX: none"))
        drawer = Drawer(keeper.deck, Pics(libs), log)
        keeper.drawer = drawer
        app.drawer = drawer
        in_port.set_callback(make_midi_callback(inbox, sender, answer_pings=conn is None))
        threads.append(threading.Thread(target=worker, args=(app, inbox, stopping, drawer, keeper, log), daemon=True))
        threads.append(threading.Thread(target=drawer.run, args=(stopping,), daemon=True))
        if app.stepper is not None and app.stepper.threaded:
            threads.append(threading.Thread(target=app.stepper.run, args=(stopping,), daemon=True))
        for th in threads:
            th.start()
        if conn is not None:
            say("Connected to the FabPL link (%s): it owns the ports \"%s\" and answers Pro Tools' pings - this app can "
                "quit and start again without a Pro Tools restart." % (conn.link_name, PORT_TO_PRO_TOOLS))
            say("Pro Tools: Setup > Peripherals > MIDI Controllers row 1 = \"%s\" / \"%s\"; start Pro Tools AFTER the "
                "link. Waiting for Pro Tools through the link ..." % (PORT_TO_PRO_TOOLS, PORT_FROM_PRO_TOOLS))
        else:
            say("Ports made: \"%s\" (Pro Tools Receive From) and \"%s\" (Pro Tools Send To)." % (
                PORT_TO_PRO_TOOLS, PORT_FROM_PRO_TOOLS))
            say("Pro Tools: Setup > Peripherals > MIDI Controllers row 1 = those two ports; start Pro Tools AFTER the "
                "app. Waiting for Pro Tools' first ping ...")
        say(HELP_SD if bundle else HELP)      # v0.9.14: FabPL.app has no Terminal keys - not their help

        quit_req = threading.Event()
        gui, gwhy = make_gui(app, quit_req, log) if SHOW_MENU_BAR else (None, "SHOW_MENU_BAR (line 71) is False")
        if gui is None and bundle:       # v0.9.12: FabPL.app without its window could never be quit
            log.reason = "FabPL.app needs its window (%s) - it has no Terminal to quit it from." % gwhy
            say(log.reason)
            return 2
        say("Window: " + ("the FabPL icon is by the clock - click it to show / hide the window (%s)" % (
            "FabPL.app: its Quit is the way out" if bundle else "Terminal keys still work") if gui is not None else
                          gwhy + " - Terminal only"))
        if gui is None:
            terminal_keys(read_line, inbox, say, quit_req)
        elif bundle:                     # v0.9.12: no Terminal - no keys thread (an empty input would quit at once)
            gui.conn = conn
            old_sigterm = install_sigterm(quit_req)
            try:
                gui.run()
            finally:
                quit_req.set()
                restore_sigterm(old_sigterm)
                gui.close()
        else:
            gui.conn = conn
            reader = stdin_lines(quit_req) if read_line is input else read_line      # (the bench gives its own)
            keys = threading.Thread(target=terminal_keys, args=(reader, inbox, say, quit_req), daemon=True)
            keys.start()
            old_sigint = install_sigint(quit_req)
            try:
                gui.run()
            finally:
                quit_req.set()
                restore_sigint(old_sigint)
                gui.close()
                keys.join(1.0)
    finally:
        keeper.closing = True            # v0.9.22: the worker takes no new SD+ from here on
        keeper.detach()
        if in_port is not None:
            close_port(in_port)
        stopping.set()
        if drawer is not None:
            drawer.wake.set()
        for th in threads:
            th.join(1.0)
        keeper.detach()                  # (an SD+ taken by a tick that ran while quitting)
        if drawer is not None and keeper.deck is not None:
            drawer.use(keeper.deck)
            try:
                drawer.blank()
            except Exception as exc:
                say("(could not blank the SD+: %s)" % exc)
        if keeper.deck is not None:
            try:
                keeper.deck.close()
            except Exception as exc:
                say("(closing the SD+: %s)" % exc)
        if app is not None and out_port is not None:
            try:
                app.release_fine(now())
            except Exception as exc:
                say("(could not let go of ALT/FINE: %s)" % exc)
        if out_port is not None:
            close_port(out_port)
        if app is not None:
            for text in app.status_lines(now()):
                say(text)
        if conn is not None:
            say("App stopped: the SD+ is blank and free. The FabPL link keeps Pro Tools' console - start the app again "
                "any time (no Pro Tools restart).")           # v0.9.10: no "back to SoundFlow" (it may run beside)
        else:
            say("App stopped: the SD+ is blank and free, the ports are gone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
