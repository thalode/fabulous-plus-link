# Fabulous Plus Link (FabPL)

A free Mac app that turns the **Elgato Stream Deck +** into a hands-on controller for **FabFilter Pro-Q 4** in
**Avid Pro Tools**: the four knobs move the current band's Gain, Frequency, Q and Shape (or its dynamics), the keys pick
and switch bands, and the touch strip shows the band's values in its Pro-Q 4 colour.

© 2026 Frode Løes Hvatum - free to use, also in paid work; not for sale (see [Licence](#licence)).

FabPL is not affiliated with or endorsed by FabFilter, Avid, Elgato, SoundFlow or the Python Software Foundation.
Their names are used only to say what FabPL works with; the names belong to their owners.

## What it does

| Stream Deck + | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Top keys, Standard mode | Band Picker | Presets | On/Off | Solo Band |
| Top keys, Dynamics mode | Band Picker | Presets | - | Solo Band |
| Bottom keys, Standard mode | Fine (hold) | Range | - | Dynamics |
| Bottom keys, Dynamics mode | Spectral | Audition (hold) | Bypass Dynamics | Back |
| Knobs, Standard mode | Gain | Frequency (Fine held: tiny Hz steps) | Q | Shape (Fine held: Slope) |
| Knobs, Dynamics mode | Dynamic Range | Threshold | Attack | Release |

- **Key 8** says where a tap takes you: **Dynamics** (from Standard mode) or **Back** (from Dynamics mode); held for 1
  second it re-syncs FabPL with Pro Tools and Pro-Q 4.
- **Band Picker** (key 1, in the touch strip's colour) shows all 24 bands, 11 at a time: pick one (an unused one is
  added). **On/Off** (Standard mode) switches the current band on or off; **Solo Band** solos it (the band's own state
  shows in Pro-Q 4, not on these two keys).
- **Presets** (key 2) shows two presets: **Low Cut 80** (Low Cut, 80 Hz, 18 dB/oct, Q 1.000) and **High Cut 20k** (High
  Cut, 20 kHz, 18 dB/oct, Q 1.000). A pick adds a new band - band 1 / band 11, or the lowest unused band when that one is
  in use - and sets it; FabPL types the frequency for you: it double-clicks the band's dot in Pro-Q 4 and types the
  number (move the mouse and it stops at once). Presets need the Pro-Q 4 plug-in window (not AudioSuite) at **100 %
  size**, in front with its title bar clicked.
- **Range** steps Pro-Q 4's display range: 12, 30, 3 dB.
- **Fine** (hold key 5): knob 2 moves the band's frequency in tiny steps, knob 4 becomes Slope. Fine moves the mouse
  pointer onto Pro-Q 4's frequency value and scrolls there; move the mouse and it stops at once. The tiny steps work on
  Bell and Notch bands; on other shapes Fine gives the smallest normal step. Fine needs the Pro-Q 4 window at **100 %
  size**.
- **Spectral** and **Bypass Dynamics** switch the band's dynamics; **Audition** is on while you hold the key. The four
  Dynamics knobs take bigger steps the faster you turn them.
- **Touch strip**: swipe in from its right or left edge for the next or previous band in use (it stops at the last and
  the first band in use; it never adds a band - the Band Picker does).
- **AudioSuite**: with an AudioSuite Pro-Q 4 window in front, the knobs and On/Off / Solo Band work on that window.
- The **FabPL icon by the clock** shows a dot: green = ready, orange = busy, red = needs you. Click it for a small window
  with what to do next, the last events and the buttons **HUI setup guide**, **Expert** (settings), **Hide** and
  **Quit**. When FabPL opens, the window hides itself after 30 seconds (the Hide button shows the seconds left and
  "Hide" in turn); opened from the icon, it stays until you hide it.
- **No Stream Deck +** (not plugged in, unplugged, or held by another program): the dot turns red and the window says
  what to do. FabPL keeps looking and takes the Stream Deck + by itself as soon as it is there - no restart.
- **"Stream Deck + not writable"**: macOS opened the Stream Deck + but refused to let FabPL draw on it. Seen after the
  Stream Deck + was plugged into a USB hub while the Mac was running (macOS then gave it a fallback driver). Plug it into
  a USB port on the Mac itself - FabPL takes it by itself - or restart the Mac with it plugged in.

### How it works

- FabPL talks to the Stream Deck + directly over USB; the Elgato Stream Deck app is not used.
- It is its own HUI control surface in Pro Tools, over two virtual MIDI ports named **Fabulous_Plus_HUI_Link**. A small
  helper inside the app, the *FabPL link*, makes those ports. FabPL starts it, and it keeps running (hidden) until you log
  out, so Pro Tools keeps its control surface when FabPL quits and opens again.
- It reads Pro-Q 4's values through macOS Accessibility and changes only a short list of them that way: a new band,
  Shape, the display range, the dynamics values and switches, Audition, a preset band's frequency (a few steps, to move
  its dot clear of the others before the typing) - and in AudioSuite mode the knobs' values and On/Off / Solo Band.
- It sends MIDI only to its own ports and listens to no other MIDI input. Fine moves the pointer and scrolls. The only
  click and keys FabPL sends are a preset's: one double-click on the new band's dot, then the digits and Return. It never
  drags.

## Requirements

- A Mac with **Apple Silicon** (M1 or later). Intel Macs are not supported: some parts the app carries are built for
  Apple Silicon only.
- **macOS 13 Ventura or later** (tested on macOS 14.8 only).
- **Elgato Stream Deck +** (the model with four knobs and a touch strip). Other Stream Deck models are not supported.
- **Avid Pro Tools** and **FabFilter Pro-Q 4** (on an insert, or as AudioSuite).
- Your Mac account's home folder name (as in /Users/*name*) must be **34 characters or fewer**: the FabPL link's
  connection file lives in your Library folder, and macOS allows such a path at most 104 characters.
- Tested on one setup only: macOS 14.8 Sonoma, Pro Tools 2026.4.1, Pro-Q 4, Stream Deck +, Apple M2 Max. Other versions
  are untested.
- FabPL has only been tested with a Stream Deck + updated by the Elgato Stream Deck app 7.6.1 or older. A newer Elgato
  app may update the Stream Deck +'s firmware, and FabPL may then not work as tested. FabPL says this at its first
  start, and again the first time a new version opens.

## Install and first start

1. Download the app from this project's **Releases** page, unzip it, and drag **Fabulous Plus Link.app** to your
   Applications folder.
2. **Open it the first time.** FabPL is free and has no paid Apple developer signature, so macOS asks once:
   - macOS 14: Control-click (or right-click) the app, choose **Open**, then click **Open** in the dialog.
   - macOS 15 or later: double-click the app and click **Done** in the warning. Then open System Settings > Privacy &
     Security, scroll down to the line about Fabulous Plus Link, click **Open Anyway** and confirm.
3. **Accessibility.** macOS asks at the first start: System Settings > Privacy & Security > Accessibility, switch
   **Fabulous Plus Link** on. FabPL notices within a few seconds. The Band Picker, Presets, Range, Shape, Fine, Dynamics
   mode and AudioSuite need it.
   - Switched on, but the note in FabPL's window stays red? Select Fabulous Plus Link
     in that list, click **-**, quit FabPL, open it again and allow it again.
4. **Quit the Elgato Stream Deck app** (and keep it from starting at login): only one program can hold the Stream
   Deck +. If another program holds it, FabPL's window says which. SoundFlow may keep running.

## Set up Pro Tools (once - Pro Tools keeps it)

1. Open FabPL **before** Pro Tools (it starts the FabPL link, which makes the MIDI ports).
2. Pro Tools > Setup > MIDI > MIDI Input Devices: tick **Fabulous_Plus_HUI_Link**, OK. Do this first: without it the
   port is missing from the list in step 3.
3. Pro Tools > Setup > Peripherals > MIDI Controllers, **row 1**: Type **HUI**, Receive From
   **Fabulous_Plus_HUI_Link**, Send To **Fabulous_Plus_HUI_Link** (they may sit under "Predefined"), OK.
4. Open a Pro-Q 4 window: the dot by the clock turns green.

The same steps are in FabPL's window: **HUI setup guide**.

## Every day

- Open FabPL before Pro Tools. FabPL can quit and open again while Pro Tools runs: the link keeps Pro Tools' control
  surface.
- If FabPL's window says **Restart Pro Tools** (or Pro Tools says "HUI must be MIDI Controller #1"): quit Pro Tools and
  start it again; leave FabPL running.
- **Quit** in FabPL's window asks how:
  - **Quit** stops FabPL; the link stays until you log out.
  - **Quit FabPL and the HUI MIDI Port** stops both. Pro Tools then has no control surface until FabPL runs again and
    Pro Tools is restarted.

## Settings and logs

- **Expert** in FabPL's window opens the settings file in TextEdit:
  ~/Library/Application Support/Fabulous Plus Link/settings.txt. Each setting has a comment. FabPL reads the file when
  it opens. If a line is wrong, or the file was written by another version of FabPL, FabPL asks nothing: it keeps the
  file beside the new one as settings backup.txt (one backup only; an older one is replaced), writes a fresh
  settings.txt and uses the shipped values. After an update, copy your changes over from the backup if you want them.
- Logs: ~/Library/Logs/Fabulous Plus Link/ (fabpl_log.txt and fabpl_link_log.txt; Console.app shows them too).

## Uninstall

1. Quit FabPL with **Quit FabPL and the HUI MIDI Port**.
2. Delete Fabulous Plus Link.app.
3. Delete the folders ~/Library/Application Support/Fabulous Plus Link and ~/Library/Logs/Fabulous Plus Link.
4. System Settings > Privacy & Security > Accessibility: select Fabulous Plus Link, click **-**.
5. Pro Tools > Setup > Peripherals > MIDI Controllers: set row 1 back to none.

## Feedback

FabPL is free, and support is not promised. Bug reports and ideas are welcome on this project's **Issues** page. Please
include your macOS, Pro Tools and Pro-Q 4 versions and the lines from fabpl_log.txt around the problem. Read them
before posting: the log can contain Pro Tools track names.

## Source files

FabPL is written in Python. The files:

- **fabpl.py** - the app. **fabpl_link.py** - the FabPL link.
- **fabpl_harness.py**, **fabpl_link_harness.py** - dry-run test benches: they check the logic with fakes, without Pro
  Tools or a Stream Deck (for example `env/bin/python fabpl_harness.py fabpl.py`; with `--mutants` they also run broken
  copies of the code, each of which must fail).
- **fabpl_bundle.py** (the app bundle's start file), **fabpl_setup.py** (the py2app build), **fabpl_notices.py**
  (writes THIRD_PARTY_NOTICES from the built app), **fabpl_icon.png** / **fabpl_icon.icns** (the icon),
  **fabpl_python_license.rst** (Python's licence page; the build puts it inside the app).

The comments in the code mention sessions, tests and rounds: they refer to the author's own work log, which is not
published.

### Running from source

The files can be in any folder: FabPL keeps its socket file and logs beside them. On a Mac with Apple Silicon and
Python 3.10 or later:

1. In Terminal, in that folder: `python3 -m venv env`, then
   `env/bin/python -m pip install streamdeck hidapi pillow python-rtmidi pyobjc-framework-Cocoa pyobjc-framework-Quartz pyobjc-framework-ApplicationServices`.
2. Start the link in its own Terminal window: `env/bin/python fabpl_link.py`. Then start Pro Tools (set up as above),
   then the app in another Terminal window: `env/bin/python fabpl.py`.
3. Terminal (not Fabulous Plus Link) then needs Accessibility. The settings are the named lines at the top of
   fabpl.py; the logs are fabpl_log.txt and fabpl_link_log.txt beside the files.
4. To build the app yourself: set `SIGN_CERT = ""` near the top of fabpl_setup.py (the author's signing certificate is
   only on the author's Mac), run `env/bin/python -m pip install py2app`, then `env/bin/python fabpl_setup.py py2app` (the
   app lands in dist/standalone/). The build expects Python 3.12 from python.org: see the notes at the top of
   fabpl_setup.py.

## Licence

FabPL is **source-available, not open source**. Its licence is the MIT licence with the Commons Clause and one added
condition: see [LICENSE](LICENSE). In short (the LICENSE file is what counts):

- Free to use for everyone, also in paid work (for example mixing a client's film).
- Free to copy, change and share, as long as the licence goes along.
- Not for sale: nobody may sell FabPL, a changed copy, or any product or service that contains FabPL or a part of it.

The parts the app carries (Python, PyObjC, python-rtmidi and RtMidi, python-elgato-streamdeck, hidapi, Pillow and the
libraries it carries, py2app) keep their own licences: see [THIRD_PARTY_NOTICES](THIRD_PARTY_NOTICES).
"Python" is a trademark of the Python Software Foundation.

This software is based in part on the work of the Independent JPEG Group.
Portions of this software are copyright © 2026 The FreeType Project (www.freetype.org). All rights reserved.
