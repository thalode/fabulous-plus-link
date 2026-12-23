# Copyright (c) 2026 Frode Løes Hvatum - source-available: see LICENSE (MIT licence + Commons Clause + one added condition)
"""
fabpl_bundle.py - the start file of FabPL.app (session 58, packaging step S2; py2app builds the app around this file with
fabpl_setup.py). One app, two programs (decision D1 A):
- opened from Finder / Login Items = the FabPL app (fabpl.py) in "bundle" mode: no Terminal; it starts the link when
  none is running; its window's Quit is the way out;
- started by the app with --link = the FabPL link (fabpl_link.py) in "bundle" mode: no Terminal; it outlives the app
  (until logout or the window's "Quit FabPL and the link");
- --check = print where it runs from (Python, the bundle, the files it would load; session 62: standalone or alias and
  where its log / socket / settings.txt go; session 63: the packages loaded as the app loads them, a key picture drawn,
  every loaded library from outside the bundle and macOS) and stop. It opens nothing: no MIDI, no Stream Deck, no Pro
  Tools - safe to run beside a running FabPL.
A crash on the way is shown in a dialog (FabPL.app has no Terminal) and written to the log.
"""
import os
import sys
import traceback

HERE = os.path.dirname(os.path.realpath(__file__))   # alias build: the source folder (the bundle links here); else Resources
if HERE not in sys.path:
    sys.path.insert(0, HERE)


def check():
    """--check: where FabPL.app runs from. Nothing is opened."""
    import importlib.util
    print("FabPL.app check")
    print("  sys.executable :", sys.executable)
    print("  sys.argv       :", sys.argv)
    print("  sys.frozen     :", getattr(sys, "frozen", None))
    print("  RESOURCEPATH   :", os.environ.get("RESOURCEPATH"))
    print("  this file      :", os.path.realpath(__file__))
    try:
        import Foundation
        print("  NSBundle exe   :", Foundation.NSBundle.mainBundle().executablePath())
        print("  NSBundle id    :", Foundation.NSBundle.mainBundle().bundleIdentifier())
    except Exception as exc:
        print("  NSBundle       : (%s: %s)" % (type(exc).__name__, exc))
    for name in ("fabpl", "fabpl_link", "rtmidi", "StreamDeck", "hid", "PIL", "AppKit"):
        spec = importlib.util.find_spec(name)
        print("  %-14s : %s" % (name, spec.origin if spec else "NOT FOUND"))
    try:                                 # session 62 (S7): standalone or alias, and where its files go
        import fabpl
        import fabpl_link
        standalone = fabpl.use_places(True)
        fabpl_link.use_places(True)
        print("  standalone     :", standalone, "(fabpl.py inside the bundle)" if standalone else "(the alias build)")
        print("  app log        :", os.path.expanduser(fabpl.LOG_FILE))
        print("  link socket    :", os.path.expanduser(fabpl.LINK_SOCKET), "| the link's:",
              os.path.expanduser(fabpl_link.SOCKET_FILE))
        print("  link log       :", os.path.expanduser(fabpl_link.LOG_FILE))
        if standalone:
            print("  settings.txt   :", fabpl.settings_path())
            print("  settings copy  :", os.path.join(os.environ.get("RESOURCEPATH") or "?", fabpl.SETTINGS_TEMPLATE),
                  "(there)" if os.path.isfile(os.path.join(os.environ.get("RESOURCEPATH") or "?",
                                                           fabpl.SETTINGS_TEMPLATE)) else "(MISSING)")
    except Exception as exc:
        print("  places         : (%s: %s)" % (type(exc).__name__, exc))
    check_libraries()
    return 0


def where(module):
    """A module's file - py2app's loader for a compiled module may leave out __file__ (PIL._imaging): then its spec."""
    return getattr(module, "__file__", None) or getattr(getattr(module, "__spec__", None), "origin", None) or "?"


def check_libraries():
    """--check, session 63 (S7e): load what the app loads at start (fabpl.load_libraries = imports only: no MIDI client,
    no SD+, no HID device), draw a key picture as the app does (Pillow's FreeType font + JPEG), then list every loaded
    library that lies outside this bundle and outside macOS - the standalone must show none. Nothing is opened."""
    try:
        import io
        import fabpl
        libs = fabpl.load_libraries()
        if isinstance(libs, str):
            print("  libraries      : NOT LOADED -", libs.splitlines()[0])
            return
        import PIL
        import rtmidi
        print("  hid (.so)      :", where(libs["hid"]))
        print("  rtmidi         :", where(getattr(rtmidi, "_rtmidi", rtmidi)))
        print("  Pillow         :", PIL.__version__, "|", where(libs["Image"].core))
        font = libs["ImageFont"].load_default(size=20)       # as fabpl.py Painter.font: FreeType, else a bitmap font
        img = libs["Image"].new("RGB", (120, 120), (0, 0, 0))
        libs["ImageDraw"].Draw(img).text((8, 40), "FabPL", font=font, fill=(255, 255, 255))
        buf = io.BytesIO()
        img.save(buf, "JPEG", quality=fabpl.JPEG_QUALITY)
        print("  key picture    : %s, JPEG %d bytes" % (type(font).__name__, len(buf.getvalue())))
    except Exception as exc:
        print("  libraries      : (%s: %s)" % (type(exc).__name__, exc))
        return
    try:                                 # what dyld has loaded: the bundle's own files + macOS only, for the standalone
        import ctypes
        dyld = ctypes.CDLL(None)
        dyld._dyld_get_image_name.restype = ctypes.c_char_p
        dyld._dyld_get_image_name.argtypes = [ctypes.c_uint32]
        names = [dyld._dyld_get_image_name(i).decode("utf-8", "replace") for i in range(dyld._dyld_image_count())]
        res = os.environ.get("RESOURCEPATH") or ""
        app = res[:res.find(".app/") + 5] if ".app/" in res else "(no bundle)"
        mine = [n for n in names if os.path.realpath(n).startswith(os.path.realpath(app))]
        outside = [n for n in names if n not in mine and not n.startswith(("/System/", "/usr/lib/"))]
        print("  loaded         : %d libraries - %d from the bundle, %d from macOS, %d from elsewhere" % (
            len(names), len(mine), len(names) - len(mine) - len(outside), len(outside)))
        for n in outside:
            print("    elsewhere    :", n)
    except Exception as exc:
        print("  loaded         : (%s: %s)" % (type(exc).__name__, exc))


def crashed(what):
    """A crash with no Terminal: the traceback to the log, a dialog with its last line."""
    text = traceback.format_exc()
    print(text)
    try:
        import fabpl
        fabpl.use_places(True)           # session 62 (S7): the standalone's log is in ~/Library (no source folder there)
        log = fabpl.Log(fabpl.LOG_FILE, fabpl.now())
        log.line("FabPL.app (%s) STOPPED WITH AN ERROR - tell me this:\n%s" % (what, text), False)
        log.close()
        if what == "app":
            fabpl.start_dialog("FabPL stopped with an error (written to fabpl_log.txt):\n" +
                               text.strip().splitlines()[-1])
    except Exception:
        pass
    return 1


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if "--check" in argv:
        return check()
    if "--link" in argv:
        try:
            import fabpl_link
            return fabpl_link.main(["bundle"])
        except Exception:
            return crashed("link")
    try:
        import fabpl
        return fabpl.main(["bundle"])
    except Exception:
        return crashed("app")


if __name__ == "__main__":
    sys.exit(main())
