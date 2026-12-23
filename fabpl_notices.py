# Copyright (c) 2026 Frode Løes Hvatum - source-available: see LICENSE (MIT licence + Commons Clause + one added condition)
"""
fabpl_notices.py - writes fabpl_THIRD_PARTY_NOTICES.txt from the STANDALONE build's own licence folder
(dist/standalone/Fabulous Plus Link.app/Contents/Resources/Licenses, made by fabpl_setup.py), so the notices hold
exactly the texts the app carries. Run it from this folder after each standalone build:

    env/bin/python fabpl_notices.py

Reads only that folder; writes only the notices file beside this file: fabpl_THIRD_PARTY_NOTICES.txt, or
THIRD_PARTY_NOTICES where that one is there instead (the public repository's name). Opens nothing, starts nothing.
(Session 65 as tmp/sfs_notices.py; session 67: a file of its own, its paths from this file's folder, for the public
source - the README's "Source files".)
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.realpath(__file__))
LICENSES = os.path.join(HERE, "dist", "standalone", "Fabulous Plus Link.app", "Contents", "Resources", "Licenses")
OUT = os.path.join(HERE, "fabpl_THIRD_PARTY_NOTICES.txt")
if not os.path.exists(OUT) and os.path.exists(os.path.join(HERE, "THIRD_PARTY_NOTICES")):
    OUT = os.path.join(HERE, "THIRD_PARTY_NOTICES")   # the public repository keeps GitHub's name
ORDER = ("Python-LICENSE.txt", "Python-incorporated-software.txt", "PyObjC-LICENSE.txt",
         "python-rtmidi-and-RtMidi-LICENSE.md", "python-elgato-streamdeck-LICENSE.txt",
         "hidapi-python-LICENSE-choice.txt", "hidapi-python-LICENSE-bsd.txt",
         "libhidapi-LICENSE-choice.txt", "libhidapi-LICENSE-bsd.txt", "Pillow-LICENSE.txt", "py2app-LICENSE.txt")
OWN = "FabPL-LICENSE.txt"     # FabPL's own licence (fabpl_setup.py since session 65) - in the folder, NOT a third party
RULE = "=" * 80
HEAD = """THIRD-PARTY NOTICES - Fabulous Plus Link (FabPL)

FabPL's own code is covered by its LICENSE file. The FabPL app (Fabulous Plus Link.app) also carries the parts below,
each under its own licence - FabPL's LICENSE does not cover them. Where a part lets its user choose a licence, FabPL
takes the one named here. The same texts are inside the app: Contents/Resources/Licenses.
Written from the licence folder of the FabPL %s build.

"""


def read(name):
    with open(os.path.join(LICENSES, name), encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n").replace("\r", "\n").rstrip() + "\n"


def main():
    if not os.path.isdir(LICENSES):
        print("STOPPED - no licence folder at %s (build the standalone first)" % os.path.relpath(LICENSES, HERE))
        return 1
    found = set(os.listdir(LICENSES))
    expected = set(ORDER) | {"README.txt", OWN}
    if found != expected:
        print("STOPPED - the licence folder holds %s; expected %s" % (sorted(found), sorted(expected)))
        return 1
    index = read("README.txt").split("\n")
    version = re.search(r"FabPL\) (v\d+\.\d+\.\d+)", index[0])
    if not version:
        print("STOPPED - README.txt line 1 names no FabPL version: %r" % index[0])
        return 1
    first = [i for i, line in enumerate(index) if line.startswith(ORDER[0])]
    if not first:
        print("STOPPED - README.txt has no index line for %s" % ORDER[0])
        return 1
    body = "\n".join(index[first[0]:]).rstrip() + "\n"   # the build's own index (versions) + the two credit lines
    parts = [HEAD % version.group(1), body]
    for n, name in enumerate(ORDER, 1):
        parts.append("\n%s\n%d. %s\n%s\n\n%s" % (RULE, n, name, RULE, read(name)))
    text = "".join(parts)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(text)
    print("%s written: %d files, %d bytes, from the FabPL %s build" % (os.path.basename(OUT), len(ORDER),
                                                                       len(text.encode("utf-8")), version.group(1)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
