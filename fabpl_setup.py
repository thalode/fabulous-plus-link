# Copyright (c) 2026 Frode Løes Hvatum - source-available: see LICENSE (MIT licence + Commons Clause + one added condition)
"""
fabpl_setup.py - py2app's setup file for FabPL.app (session 58, packaging step S2; session 63, S7 step 2: two builds).
Run from this folder (env/ = the Python venv with py2app and FabPL's packages):

    env/bin/python fabpl_setup.py py2app -A     the DEV build (alias): dist/Fabulous Plus Link (dev).app, its own name and
                                                ID local.fabpl.FabPL.dev (the user, session 61) - it runs the source
                                                files here in place (this Mac only; code edits need no rebuild). The
                                                user's daily app.
    env/bin/python fabpl_setup.py py2app        the STANDALONE build: dist/standalone/Fabulous Plus Link.app, ID
                                                local.fabpl.FabPL - carries its own Python and packages (for other Macs):
                                                + Resources/fabpl_settings.txt (a fresh settings.txt WITH fabpl.py's
                                                comments, from fabpl.settings_template) + Resources/Licenses (FabPL's own
                                                licence FabPL-LICENSE.txt from fabpl_LICENSE.txt or LICENSE + the parts'
                                                licence texts - the About text names this folder; Python's incorporated
                                                software from fabpl_python_license.rst). Apple Silicon only (arm64).
                                                Session 66: then tidied (tidy_standalone) - no user name of this Mac in
                                                it; session 67: nor Frameworks' unused copies of Pillow's libraries.
                                                Then: env/bin/python fabpl_notices.py (THIRD_PARTY_NOTICES from it).

Writes build/ and dist/ here (both left out of git; the standalone into build/standalone + dist/standalone). Its temp
files go into tmp/py2app_work (never /var/folders). The standalone build reads Python's own files from
/Library/Frameworks/Python.framework (the user's OK, session 61) - env/bin/python runs from there.
The bundle's start file is fabpl_bundle.py (the app; with --link the link; --check = where it runs from, what it loads).
Names and IDs are fixed - macOS ties its permissions to them. Only one of the two apps may run at a time (both want the
SD+ and the one link). Icon (the user's, session 58): fabpl_icon.icns. The version = fabpl.py's.
Session 73 (S3): the STANDALONE is signed with ONE fixed certificate (SIGN_CERT below, "FabPL Code Signing" in the
licensor's login keychain, valid to 2045-03-08), so its designated requirement names the ID + the certificate, the same in
every build - macOS' Accessibility entry should then survive an update. Never lose the certificate's private key. No such
certificate here (a public clone)? Set SIGN_CERT = "" = signed ad hoc.
An ad-hoc signature (the dev build; the standalone up to v0.9.30's first build) = a new cdhash per rebuild: macOS' old
Accessibility entry no longer matches, and switching it on does not help (tccd: "Failed to match existing code
requirement", test 67): remove it with "-" under Privacy & Security > Accessibility, open the app, allow it again.
"""
import importlib.metadata
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, "tmp", "py2app_work")
os.makedirs(WORK, exist_ok=True)
tempfile.tempdir = WORK
os.environ["TMPDIR"] = WORK + os.sep                 # also for the programs py2app starts (codesign)
os.chdir(HERE)

from setuptools import setup                          # noqa: E402 (after the temp folder is set)

ALIAS = any(a in ("-A", "--alias") for a in sys.argv[1:])   # -A = the dev build; without it = the standalone

APP_NAME = "Fabulous Plus Link"                       # the standalone (other Macs): Finder, permissions, Login Items
BUNDLE_ID = "local.fabpl.FabPL"                       # claims no web address; fixed from S3 on
DEV_NAME = "Fabulous Plus Link (dev)"                 # the alias build (session 61, decision S7f): its own name ...
DEV_ID = "local.fabpl.FabPL.dev"                      # ... and its own ID, so the two never share a permission entry
DEV_DIST = "dist"                                     # the dev build: dist/Fabulous Plus Link (dev).app
STANDALONE_DIST = os.path.join("dist", "standalone")  # the standalone: dist/standalone/Fabulous Plus Link.app
STANDALONE_BUILD = os.path.join("build", "standalone")       # ... py2app's work folder for it
STANDALONE_RES = os.path.join("build", "standalone_res")     # ... the files made here for its Resources
REMOVED_DIR = os.path.join("build", "standalone_removed")    # session 66: what tidy_standalone() takes out of the app
OLD_ALIAS = os.path.join("dist", APP_NAME + ".app")   # the alias build of sessions 58-62 (it had the standalone's ID)
EXCLUDES = ["tkinter", "_tkinter", "test", "pip", "setuptools", "_distutils_hack"]   # not used by FabPL (no GUI toolkit
#                                                       but AppKit, no tests, no installer) - keeps Tcl/Tk out (S7e)
VERSION = re.search(r'^VERSION = "v([0-9.]+)"', open(os.path.join(HERE, "fabpl.py"), encoding="utf-8").read(),
                    re.M).group(1)                    # = fabpl.py's VERSION without the "v" (read, so it never drifts)
ICON = "fabpl_icon.icns"                              # FabPL's own icon (session 66); Finder, permissions, dialogs
COPYRIGHT = "Copyright (c) 2026 Frode Løes Hvatum"    # session 65 (S7 step 4): the licensor's line (the user) - must
#                                                       stand in the licence file and in fabpl.py's About text
FABPL_LICENSE = ("FabPL-LICENSE.txt", ("fabpl_LICENSE.txt", "LICENSE"))   # FabPL's own licence INSIDE the app too (MIT:
#                                                       the notice in all copies): (its name in Resources/Licenses, the
#                                                       file here - session 67: "LICENSE" in the public repository)
LICENSE_MUST_HOLD = ("“Commons Clause” License Condition v1.0", "Licensor: Frode Løes Hvatum",
                     "Additional condition by the Licensor (part of this licence):", "MIT License")
SIGN_NAME = "FabPL Code Signing"                      # session 73: the standalone's certificate (its name, for messages)
SIGN_CERT = "377D1C9653FD94DBC3F0A443B2D50CA80FBD7010"   # ... its SHA-1 fingerprint (a copy with the same name does not
#                                                       count); "" = sign ad hoc (no certificate)

# The parts FabPL.app carries and their licence files (session 57's licence findings, sfs_app_plan.md): (file name in
# Resources/Licenses, the pip package, a piece of the licence file's path inside its dist-info). Missing = no build.
PACKAGE_LICENSES = [
    ("PyObjC-LICENSE.txt", "pyobjc-framework-Cocoa", "licenses/LICENSE.txt"),   # pyobjc-core carries no file: the same
    #                                                                             MIT text (Ronald Oussoren) as Cocoa's
    ("python-rtmidi-and-RtMidi-LICENSE.md", "python-rtmidi", "LICENSE.md"),     # both notices in one file
    ("python-elgato-streamdeck-LICENSE.txt", "streamdeck", "licenses/LICENSE"),
    ("hidapi-python-LICENSE-choice.txt", "hidapi", "licenses/LICENSE.txt"),     # cython-hidapi: GPLv3 / BSD / original
    ("hidapi-python-LICENSE-bsd.txt", "hidapi", "licenses/LICENSE-bsd.txt"),    # ... FabPL takes the BSD licence
    ("Pillow-LICENSE.txt", "pillow", "licenses/LICENSE"),                       # + the libraries Pillow carries (FreeType
    #                                                                             under its FTL, libjpeg = IJG, ...)
    ("py2app-LICENSE.txt", "py2app", "licenses/LICENSE.txt"),                   # its start-up stub is in every bundle
]
PYTHON_LICENSE = ("Python-LICENSE.txt", os.path.join(sys.base_prefix, "lib", "python%d.%d" % sys.version_info[:2],
                                                     "LICENSE.txt"))           # PSF License + Python's history
# Python's LICENSE.txt does NOT hold the licences of the software Python carries (session 63, S7e: the standalone has
# OpenSSL 3.0's libssl / libcrypto = Apache 2.0, and expat, libffi, zlib, libmpdec, ... inside Python's modules). They
# are in CPython's Doc/license.rst, kept here verbatim for this Python (tag v3.12.10, fetched 2026-12-16 from
# https://raw.githubusercontent.com/python/cpython/v3.12.10/Doc/license.rst). Another Python in env/ = no build.
PYTHON_INCORPORATED = ("Python-incorporated-software.txt", "fabpl_python_license.rst", "3.12.10")
STANDALONE_ARCH = "arm64"            # the standalone's start-up stub: Pillow's libraries, hid and rtmidi are arm64 only
#                                      (the pip wheels) - an Intel Mac then gets macOS' own "not supported on this Mac"

# libhidapi (the C library compiled into hidapi's hid.cpython-312-darwin.so) - not in the wheel's dist-info. Verbatim
# from https://raw.githubusercontent.com/libusb/hidapi/master/LICENSE.txt and LICENSE-bsd.txt (fetched 2026-12-16).
LIBHIDAPI_CHOICE = """HIDAPI can be used under one of three licenses.

1. The GNU General Public License, version 3.0, in LICENSE-gpl3.txt
2. A BSD-Style License, in LICENSE-bsd.txt.
3. The more liberal original HIDAPI license. LICENSE-orig.txt

The license chosen is at the discretion of the user of HIDAPI. For example:
1. An author of GPL software would likely use HIDAPI under the terms of the
GPL.

2. An author of commercial closed-source software would likely use HIDAPI
under the terms of the BSD-style license or the original HIDAPI license.

"""
LIBHIDAPI_BSD = """Copyright (c) 2010, Alan Ott, Signal 11 Software
All rights reserved.

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

    * Redistributions of source code must retain the above copyright notice,
      this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright
      notice, this list of conditions and the following disclaimer in the
      documentation and/or other materials provided with the distribution.
    * Neither the name of Signal 11 Software nor the names of its
      contributors may be used to endorse or promote products derived from
      this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE
LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR
CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF
SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS
INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN
CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE)
ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
POSSIBILITY OF SUCH DAMAGE.
"""
LICENSES_README = """Licenses - the parts Fabulous Plus Link (FabPL) %(version)s carries, each under its own licence.
FabPL's own code: %(copyright)s - the MIT licence with the Commons Clause and one added condition
(FabPL-LICENSE.txt in this folder) - source-available, not open source.
Where a part lets its user choose a licence, FabPL takes the one named here.

Python-LICENSE.txt                      Python %(python)s - PSF License v2 (and Python's history).
                                        "Python" is a trademark of the Python Software Foundation.
Python-incorporated-software.txt        The software Python carries, each under its own licence (CPython's
                                        Doc/license.rst for %(python)s): %(openssl)s (Apache License 2.0 -
                                        libssl / libcrypto in Contents/Frameworks), expat, libffi, zlib, libmpdec,
                                        SipHash, dtoa, Mersenne Twister and the others listed there.
PyObjC-LICENSE.txt                      PyObjC %(pyobjc)s (pyobjc-core and the Cocoa, Quartz, ApplicationServices,
                                        CoreText wrappers) - MIT.
python-rtmidi-and-RtMidi-LICENSE.md     python-rtmidi %(rtmidi)s - MIT; RtMidi (compiled into it) - its modified MIT.
python-elgato-streamdeck-LICENSE.txt    streamdeck %(streamdeck)s (python-elgato-streamdeck) - MIT.
hidapi-python-LICENSE-choice.txt        hidapi %(hidapi)s (cython-hidapi): GPLv3, BSD or its original licence -
hidapi-python-LICENSE-bsd.txt           FabPL takes the BSD licence (this file).
libhidapi-LICENSE-choice.txt            HIDAPI, the C library compiled into hidapi's module: GPLv3, BSD or its
libhidapi-LICENSE-bsd.txt               original licence - FabPL takes the BSD licence (this file).
Pillow-LICENSE.txt                      Pillow %(pillow)s - MIT-CMU, followed by the licences of the libraries it
                                        carries (FreeType under the FreeType License (FTL), libjpeg (IJG), libpng,
                                        libtiff, libwebp, zlib, ...).
py2app-LICENSE.txt                      py2app %(py2app)s (the app's start-up stub) - MIT.

This software is based in part on the work of the Independent JPEG Group.
Portions of this software are copyright © %(freetype)s The FreeType Project (www.freetype.org). All rights reserved.
"""


def stop(text):
    print("fabpl_setup.py: STOPPED - " + text)
    sys.exit(1)


def write_text(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def package_file(package, piece):
    """The licence file of an installed package (its dist-info), or None."""
    try:
        dist = importlib.metadata.distribution(package)
    except importlib.metadata.PackageNotFoundError:
        return None, None
    for f in dist.files or ():
        if str(f).replace(os.sep, "/").endswith(".dist-info/" + piece):
            return str(dist.locate_file(f)), dist.version
    return None, dist.version


def make_standalone_resources():
    """The standalone's own Resources files, made in STANDALONE_RES: fabpl_settings.txt + Licenses/. -> their paths."""
    sys.path.insert(0, HERE)
    import fabpl                                      # opens nothing at import (the benches load it the same way)
    with open(os.path.join(HERE, "fabpl.py"), encoding="utf-8") as f:
        source = f.read()
    text = fabpl.settings_template(source)
    found, problems = fabpl.settings_check(text)      # a fresh settings.txt must read back clean (the app's own check),
    names = fabpl.settings_names()                    # ... with every setting
    if problems or sorted(found) != sorted(names):
        stop("the settings template does not read back clean (%d problems, %d of %d settings): %s" % (
            len(problems), len(found), len(names), problems[:3]))
    if "/%s/" % os.path.basename(HERE) in text or "~/Desktop" in text:     # session 67: this folder's name, not fixed
        stop("the settings template names this folder or ~/Desktop (a path from this Mac)")
    lic = os.path.join(STANDALONE_RES, "Licenses")
    os.makedirs(lic, exist_ok=True)
    expected = {fabpl.SETTINGS_TEMPLATE, "Licenses"}
    extra = sorted(set(os.listdir(STANDALONE_RES)) - expected)
    if extra:
        stop("%s holds files this script does not make (%s) - move them to _to_delete/ first" % (STANDALONE_RES, extra))
    template = os.path.join(STANDALONE_RES, fabpl.SETTINGS_TEMPLATE)
    write_text(template, text)
    versions = {"version": fabpl.VERSION, "freetype": fabpl.FREETYPE_YEAR, "python": sys.version.split()[0],
                "copyright": COPYRIGHT}
    made = {"README.txt"}
    name, paths = FABPL_LICENSE                       # session 65: FabPL's own licence, checked, inside the app
    there = [p for p in paths if os.path.isfile(os.path.join(HERE, p))]
    if not there:
        stop("FabPL's own licence (%s) is not here" % " or ".join(paths))
    path = there[0]
    with open(os.path.join(HERE, path), encoding="utf-8") as f:
        text = f.read()
    missing = [s for s in (COPYRIGHT,) + LICENSE_MUST_HOLD if s not in text]
    if missing:
        stop("%s does not hold %s" % (path, missing))
    if COPYRIGHT not in fabpl.ABOUT_TEXT or "one added condition" not in fabpl.ABOUT_TEXT:
        stop("fabpl.py's About text does not name %r and the added condition" % COPYRIGHT)
    write_text(os.path.join(lic, name), text)
    made.add(name)
    for name, package, piece in PACKAGE_LICENSES:
        path, version = package_file(package, piece)
        if path is None:
            stop("no licence file %s for the package %s in env/" % (piece, package))
        with open(path, encoding="utf-8") as f:
            write_text(os.path.join(lic, name), f.read())
        made.add(name)
        versions[{"pyobjc-framework-Cocoa": "pyobjc", "python-rtmidi": "rtmidi"}.get(package, package)] = version
    name, path = PYTHON_LICENSE
    if not os.path.isfile(path):
        stop("Python's own LICENSE.txt is not at %s" % path)
    with open(path, encoding="utf-8") as f:
        write_text(os.path.join(lic, name), f.read())
    made.add(name)
    name, path, version = PYTHON_INCORPORATED
    if sys.version.split()[0] != version:
        stop("%s is Python %s's licence page, env/ runs Python %s - fetch Doc/license.rst for v%s (see "
             "PYTHON_INCORPORATED)" % (path, version, sys.version.split()[0], sys.version.split()[0]))
    with open(os.path.join(HERE, path), encoding="utf-8") as f:
        text = f.read()
    if "OpenSSL" not in text or "Apache License" not in text:
        stop("%s does not hold the OpenSSL licence (Apache License 2.0)" % path)
    write_text(os.path.join(lic, name), text)
    made.add(name)
    import ssl
    versions["openssl"] = " ".join(ssl.OPENSSL_VERSION.split()[:2])    # e.g. "OpenSSL 3.0.16"
    write_text(os.path.join(lic, "libhidapi-LICENSE-choice.txt"), LIBHIDAPI_CHOICE)
    write_text(os.path.join(lic, "libhidapi-LICENSE-bsd.txt"), LIBHIDAPI_BSD)
    made |= {"libhidapi-LICENSE-choice.txt", "libhidapi-LICENSE-bsd.txt"}
    write_text(os.path.join(lic, "README.txt"), LICENSES_README % versions)
    extra = sorted(set(os.listdir(lic)) - made)
    if extra:
        stop("%s holds files this script does not make (%s) - move them to _to_delete/ first" % (lic, extra))
    print("fabpl_setup.py: %s (%d settings) + Licenses/ (%d files) made in %s" % (
        fabpl.SETTINGS_TEMPLATE, len(names), len(made), STANDALONE_RES))
    return [template, lic]


MACHO_MAGIC = (b"\xcf\xfa\xed\xfe", b"\xce\xfa\xed\xfe", b"\xca\xfe\xba\xbe", b"\xbe\xba\xfe\xca")   # 64 / 32 bit, fat


def macho_loads(path, exec_dir):
    """Session 67: what a Mach-O file loads, as real paths (otool -L; its own name line skipped; @loader_path = its
    folder, @executable_path = Contents/MacOS; /usr/lib and /System = macOS's own, left out) + the @rpath names."""
    import subprocess
    ids = set(line.strip() for line in subprocess.run(["otool", "-D", path], capture_output=True,
                                                       text=True).stdout.splitlines()[1:] if line.strip())
    found, rpath = set(), set()
    for line in subprocess.run(["otool", "-L", path], capture_output=True, text=True).stdout.splitlines():
        if not line.startswith("\t"):
            continue
        target = line.strip().split(" (")[0]
        if target in ids:
            continue
        if target.startswith("@loader_path/"):
            found.add(os.path.realpath(os.path.join(os.path.dirname(path), target[len("@loader_path/"):])))
        elif target.startswith("@executable_path/"):
            found.add(os.path.realpath(os.path.join(exec_dir, target[len("@executable_path/"):])))
        elif target.startswith("@rpath/"):
            rpath.add(os.path.basename(target))
    return found, rpath


def unused_framework_libraries(app):
    """Session 67 (S8 prep): py2app copies Pillow's libraries into Contents/Frameworks as well, but Pillow's modules load
    their own copies in lib-dynload/PIL/.dylibs (@loader_path/.dylibs) - 13 files, 5 MB, that nothing loads (found with
    tmp/sfs_dylib_refs.py). The loads are followed from the ROOTS = every Mach-O file but Frameworks' top-level .dylib
    files. -> (the Frameworks .dylib files no root reaches, that no @rpath names and that the app holds another copy of;
    the loads that point at no file)."""
    contents = os.path.join(app, "Contents")
    frameworks = os.path.join(contents, "Frameworks")
    exec_dir = os.path.join(contents, "MacOS")
    fw = {os.path.realpath(os.path.join(frameworks, n)): n for n in os.listdir(frameworks) if n.endswith(".dylib")}
    graph, roots, rpath, elsewhere = {}, [], set(), set()
    for folder, dirs, files in os.walk(app):
        for name in files:
            path = os.path.join(folder, name)
            if os.path.islink(path):
                continue
            with open(path, "rb") as f:
                if f.read(4) not in MACHO_MAGIC:
                    continue
            real = os.path.realpath(path)
            graph[real], names = macho_loads(path, exec_dir)
            rpath |= names
            if real not in fw:
                roots.append(real)
                elsewhere.add(name)
    reached, todo = set(), list(roots)
    while todo:
        for target in graph.get(todo.pop(), ()):
            if target not in reached:
                reached.add(target)
                todo.append(target)
    dangling = sorted("%s -> %s" % (os.path.relpath(s, app), os.path.relpath(t, app))
                      for s, targets in graph.items() for t in targets if not os.path.exists(t))
    unused = sorted(n for p, n in fw.items() if p not in reached and n not in rpath and n in elsewhere)
    return unused, dangling


def check_sign_cert():
    """Session 73: the certificate must be in the keychain BEFORE the build starts; missing = no build (never a silent
    ad-hoc signature: it would cost every user the Accessibility entry). Lists untrusted ones too (self-signed)."""
    import subprocess
    if not SIGN_CERT:
        return
    found = subprocess.run(["security", "find-identity", "-p", "codesigning"], capture_output=True, text=True)
    if SIGN_CERT not in found.stdout:
        stop('the certificate "%s" (%s) with its private key is not in the keychain - no build. Without it, set '
             'SIGN_CERT = "" (ad hoc)' % (SIGN_NAME, SIGN_CERT))


def sign_app(app):
    """Session 73: signs app with SIGN_CERT ("" = ad hoc, as py2app), checks the seal, and that the designated requirement
    names the ID + the certificate and no cdhash. "flags" is not kept: py2app's signature carries the ad-hoc flag.
    Returns the designated requirement."""
    import subprocess
    sign = subprocess.run(["codesign", "-s", SIGN_CERT or "-", "--preserve-metadata=identifier,entitlements",
                           "--timestamp=none", "-f", app], capture_output=True, text=True)
    if sign.returncode != 0:
        stop("signing failed: %s" % (sign.stderr.strip() or sign.returncode))
    check = subprocess.run(["codesign", "--verify", "--strict", app], capture_output=True, text=True)
    if check.returncode != 0:
        stop("the signature does not verify: %s" % (check.stderr.strip() or check.returncode))
    shown = subprocess.run(["codesign", "-d", "-r-", app], capture_output=True, text=True)
    lines = [n for n in (shown.stdout + shown.stderr).splitlines() if "designated =>" in n]
    rule = lines[0].split("designated =>", 1)[1].strip() if lines else ""
    if SIGN_CERT and ("cdhash" in rule or SIGN_CERT.lower() not in rule.lower() or '"%s"' % BUNDLE_ID not in rule):
        stop("the designated requirement does not name the ID and the certificate: %s" % (rule or "none"))
    return rule


def tidy_standalone():
    """Session 66 (the user: "Remove the Macs user name from everywhere in the app"): py2app leaves this Mac's home folder
    name in two places of the standalone - Info.plist's PythonInfoDict > PythonExecutable (the build's own Python path:
    information only, nothing reads it) and Resources/__pycache__/site.cpython-312.pyc (py2app copies its template's
    cache, made inside env/; the app starts from Resources/site.pyc). The key is dropped, the cache moved to
    REMOVED_DIR (nothing deleted), the app signed again (sign_app: the certificate), the seal checked - then every file, also
    inside python312.zip, is searched for the name: found = STOPPED.
    Session 67 (S8 prep): first Frameworks' unused library copies (unused_framework_libraries) move to REMOVED_DIR too;
    a load that then points at no file = STOPPED (put them back from there)."""
    import plistlib
    import shutil
    import time
    import zipfile
    app = os.path.join(STANDALONE_DIST, APP_NAME + ".app")
    if not os.path.isdir(app):
        stop("%s was not built" % app)
    info_path = os.path.join(app, "Contents", "Info.plist")
    with open(info_path, "rb") as f:
        info = plistlib.load(f)
    dropped = info.get("PythonInfoDict", {}).pop("PythonExecutable", None)
    with open(info_path, "wb") as f:
        plistlib.dump(info, f)
    cache = os.path.join(app, "Contents", "Resources", "__pycache__")
    moved = None
    if os.path.isdir(cache):
        odd = [n for n in os.listdir(cache) if not re.match(r"site\.cpython-\d+\.pyc$", n)]
        if odd:
            stop("%s holds more than py2app's site cache (%s) - look at it first" % (cache, odd))
        moved = os.path.join(REMOVED_DIR, "__pycache__ " + time.strftime("%Y-%m-%d %H.%M.%S"))
        os.makedirs(REMOVED_DIR, exist_ok=True)
        shutil.move(cache, moved)
    unused, dangling = unused_framework_libraries(app)          # session 67: Pillow's libraries carried twice
    if dangling:
        stop("before the tidy, loads point at no file: %s" % ", ".join(dangling[:5]))
    fw_moved, fw_bytes = None, 0
    if unused:
        fw_moved = os.path.join(REMOVED_DIR, "Frameworks " + time.strftime("%Y-%m-%d %H.%M.%S"))
        os.makedirs(fw_moved, exist_ok=True)
        for name in unused:
            path = os.path.join(app, "Contents", "Frameworks", name)
            fw_bytes += os.path.getsize(path)
            shutil.move(path, os.path.join(fw_moved, name))
        left, dangling = unused_framework_libraries(app)
        if dangling:
            stop("after moving Frameworks' unused copies, loads point at no file: %s - put the files back from %s" % (
                ", ".join(dangling[:5]), fw_moved))
    rule = sign_app(app)
    user = os.path.basename(os.path.expanduser("~")).encode()
    hits = []
    for folder, dirs, files in os.walk(app):
        for name in files:
            path = os.path.join(folder, name)
            if os.path.islink(path):
                continue
            with open(path, "rb") as f:
                data = f.read()
            if user in data:
                hits.append(os.path.relpath(path, app))
            if name.endswith(".zip"):
                with zipfile.ZipFile(path) as z:
                    hits += ["%s > %s" % (os.path.relpath(path, app), n) for n in z.namelist() if user in z.read(n)]
    if hits:
        stop("this Mac's user name is still inside the app: %s" % ", ".join(hits))
    print("fabpl_setup.py: tidied - Info.plist PythonExecutable %s; %s; %s; signed again (%s), the seal verifies; "
          "this Mac's user name is in no file of the app (python312.zip searched too)" % (
              "dropped" if dropped else "was not there", "the site cache moved to %s" % moved if moved else
              "no site cache", "%d unused Frameworks copies (%d bytes: %s) moved to %s" % (
                  len(unused), fw_bytes, ", ".join(unused), fw_moved) if unused else "no unused Frameworks copies",
              SIGN_NAME if SIGN_CERT else "ad hoc"))
    print("fabpl_setup.py: the designated requirement (the same in every build = the permissions stay): %s" % rule)


def plist(name, bundle_id):
    return {
        "CFBundleName": name,
        "CFBundleDisplayName": name,
        "CFBundleIdentifier": bundle_id,
        "CFBundleShortVersionString": VERSION,
        "CFBundleVersion": VERSION,
        "LSUIElement": True,                          # a menu bar app: no Dock icon (as the app's Accessory policy)
        "LSMinimumSystemVersion": "13.0",
        "NSHumanReadableCopyright": COPYRIGHT + " - MIT licence with the Commons Clause and one added condition",
    }


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    if ALIAS:
        options = {"plist": plist(DEV_NAME, DEV_ID), "iconfile": ICON, "dist_dir": DEV_DIST}
        print("fabpl_setup.py: the DEV build (alias) -> %s/%s.app, ID %s" % (DEV_DIST, DEV_NAME, DEV_ID))
        if os.path.isdir(OLD_ALIAS):
            print("fabpl_setup.py: note - %s (the alias build of sessions 58-62, ID %s) is still here: quit it, then "
                  "move it to _to_delete/ (it would share its ID with the standalone)" % (OLD_ALIAS, BUNDLE_ID))
    else:
        check_sign_cert()                             # session 73: before the ~3 min build, not after it
        options = {"plist": plist(APP_NAME, BUNDLE_ID), "iconfile": ICON, "dist_dir": STANDALONE_DIST,
                   "bdist_base": STANDALONE_BUILD, "excludes": EXCLUDES, "resources": make_standalone_resources(),
                   "arch": STANDALONE_ARCH}
        print("fabpl_setup.py: the STANDALONE build -> %s/%s.app, ID %s" % (STANDALONE_DIST, APP_NAME, BUNDLE_ID))
    setup(
        name="FabPL",
        version=VERSION,
        app=["fabpl_bundle.py"],
        options={"py2app": options},
    )
    if not ALIAS and "py2app" in sys.argv[1:]:
        tidy_standalone()                             # session 66: no user name of this Mac inside the standalone
