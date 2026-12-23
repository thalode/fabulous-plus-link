# Copyright (c) 2026 Frode Løes Hvatum - source-available: see LICENSE (MIT licence + Commons Clause + one added condition)
"""
fabpl_harness.py - dry-run bench for fabpl.py = Fabulous Plus Link (was sfs_fabq4_app_harness.py rev 9; rev 10, session
34; renamed from sfs_fabpl_harness.py in rev 28). Built in the claude.ai sandbox; since rev 15 it runs on the Mac too:

    env/bin/python fabpl_harness.py fabpl.py             all checks (exit 0 = all pass)
    env/bin/python fabpl_harness.py fabpl.py --mutants   also broken copies; each must FAIL
                                                   (--parallel=N, default 4)
    (since rev 16 the bench keeps its temp folders in tmp/ beside it itself: BENCH_TMP at the top)
    (rev 17, session 42: part T = v0.8.1's Terminal SD+ - the k / n / w lines - and its broken copies)
    (rev 18, session 44: part S = v0.8.2's start rule - SoundFlow / Elgato running: the SD+ is tried first)
    (rev 19, session 46: part F = v0.9's spot hunt - the Gui draws the box by the edge rule or a per-band override
     (sides=), V6 / V10 / V11 / V13 / FAS8-FAS10 hunt now; box_side, memory, nothing / other moved, the f2 line)
    (rev 20, session 46: v0.9.1 - the Gui flips the box at the user's measured points (156.6 pt above / 158.1 pt below
     the 0 dB line); F1 +8.09 dB at 12 dB = above, F1b the measured flips, F4 four bands between v0.9's and the real flip)
    (rev 21, session 48: v0.9.2's wake scroll - the Gui can be ASLEEP (asleep=: every scroll under 13 px dropped until
     a bigger one, round 50; wake_on= "any" / "moved" / "consumed" / "graph" = where it wakes and whether that scroll
     counts); part WK (WK1-WK16; its comments say W1-W16): the wake scroll on a sleeping / awake Pro-Q 4, its way, read,
     way back, the test again after a wake that moved nothing, the awake rule, the revisit of unproven spots, let go /
     mouse / quit with it out, the round-48 runner's regexes on the new lines, settings lines 251-253, tests 51.1 / 51.3
     / 51.4 replayed; V13 / V25 / F8-F10 / FAS8-9 updated;
     --only=<prefix> runs just the broken copies whose names start so, e.g. --only=v092)
    (rev 22, session 49: v0.9.3's READ Display Range - the fake Gui lists "Display Range" only with range_ax= ("shown" =
     the drawn range as '%d dB', "error", or a fixed text), so every older scenario keeps v0.9.2's guess; part RR (RR1-RR9):
     read 30 / 12, run B's 48.5 + the runner's regexes, test 51.1 read, a band past the read range refused (+ 3 -> 6 dB,
     exactly at the range aimed), the memory only at the range read now, the other range last ('12 dB' over a 30 dB
     graph), unreadable / odd texts = the guess, no widening line when read, AudioSuite shift kept; 12 new broken copies)
    (rev 23, session 53: v0.9.4's RANGE KEY - the fake Gui steps its "Display Range" by AX (perform: 3 / 6 / 12 / 30 dB,
     AXValue 0-3; range_step= "ok" / "refuse" / "stuck" / "reverse"; GuiAS passes it on); part RK (RK1-RK9): the helpers
     + settings, the cycle 12 -> 30 -> 3 -> 12 (1 / 3 / 2 steps, '...' meanwhile, no HUI / scroll / move), ignored while
     Fine is on the Hz value, the amber banner of a refused Fine hold + key 6 amber + a press during that hold, 3 dB +20
     = twice, refused / stuck / reverse / unreadable / not listed / RANGE_STEPS_MAX, Fine at once after key 6 (the
     switch is not flushed), AudioSuite, Pro-Q 4's own menu seen by the 1 s read, the banner colours; X2 / RR4 / RR4b /
     WK13 / F15 / E1 / XE1 / GU1 updated; one v093 copy re-aimed; 24 new broken copies)
    (rev 24, session 53: v0.9.5's QUICK STOP - line 68 AX_WAITING_MAX 4 -> 1; part QS: QS1 an AudioSuite fast twist =
     the same pace, after the last report <= 2 steps within 0.11 s; QS2 the old 4 runs on >= 4 steps / >= 0.19 s (test
     59); QS3 settings (rows no longer tied to line 68: 1 <= slow <= fast <= 20); X1 / AS1 bad rows fast 21; X14 / AS5 /
     FAS3 / F14 one step per quick report; F15 / E1 / XE1 / GU1 -> v0.9.5; 2 new broken copies)
    (rev 25, session 54: v0.9.6's DEEP CUTS - the user: "Finetuning is available as long as the ball is visible (-22dB)";
     the fake Gui draws a dot only down to FLOOR_PT (392.5 pt under the 0 dB line: the screenshot's -22.07 dB in the 12 dB
     view sat 392.2 pt down) and its value box never lower than BOX_FLOOR_TOP (box top 181 pt under the 0 dB line = the
     Hz row's middle at 189.5, measured in both screenshots 2026-12-14); part DC (DC1-DC8): drawn() / range_presses /
     hints / settings lines 258-260, the user's AudioSuite gains of test 60's log (-12.06 ... -15.40, all refused by
     v0.9.5) now aimed with the box stopped, -20 dB in the insert and AudioSuite windows (Hz value y exactly 0 dB line +
     189.5), -22.00 aimed / -22.10 refused + banner + key 6 = 30 dB view, the 3 dB view (-5.0 aimed, -6.0 = 12 dB view
     once; +3.5 still refused), -15 dB at 3 dB = 'once for the 12 dB view' + banner 'visible now'; WK13 lines 258-261;
     F15 / E1 / XE1 / GU1 -> v0.9.6; 3 v093 copies re-aimed; 13 new broken copies)
    (rev 26, session 54: v0.9.7's KEYS - the user: "Remove the red background from the strip and button 8 when the app
     can't find a Q4"; "Make the Band 1 button also add Band 1 if it is not active (like ... Band 1 in the Band
     selector)"; "Could the buttons of the band selector then reflect the colors of the band balls?" (screenshot of the 24
     dots, measured into BAND_COLOURS). Part KC (KC1-KC7): band_colour / ink / BAND_COLOURS, the calm look of "No Pro-Q 4
     in front" (strip dark, key 8 and the Range key not red / amber; the other plug-in case too), a real fault stays
     red, the old layout's Fab Q4 key, the picker's colours (looks + pixels: fill, white frame on the current band, a
     ring on an unused one, fields), key 1 in AudioSuite mode adds band 1, key 1 on band 1 = nothing; U54 / X4 (+ X4b)
     rewritten (key 1 adds an unused band 1), AS8 no longer presses key 1, Z2 slices the colour off, v062 copy re-aimed;
     F15 / E1 / XE1 / GU1 -> v0.9.7; 16 new broken copies)
    (rev 27, session 55: v0.9.8's CALM - the user (test 62): "It should be like that when it is notifying me about other
     things pro tools related also. Have this look for when 'pro tools dialog' pops up also." + the picker: "Drop the
     colored backgrounds for the bands that are active, and make them instead like the inactive bands, but fill their
     cirlce/ball instead. And make the font slightly lighter. Keep the button 12 'back' as is." Part KD (KD1-KD6):
     CALM_HEADS + 4 (dialog, session loading, not connected before the first ping and when the pings stop, the
     AudioSuite window gone) calm; link stopped / two AudioSuite windows / no parameter list stay red; PICK_TEXT (line
     287) checked. KC1 ink() gone, KC3 = 'Restart Pro Tools' (pings stopping is calm now), KC4 = dark keys / fields,
     filled ball in use, ring unused, the text lighter in use (peak()), Back as before; E1 the first strip calm;
     F15 / E1 / XE1 / GU1 -> v0.9.8; 2 v097 copies dropped (ink, unused key filled); 13 new broken copies)
    (rev 28, session 56: v0.9.9 = ALL CALM + THE PORT NAME + THE RENAME - the user: "Make all of those notifications calm
     too. ... I want it to be called Fabulous_Plus_HUI_Link. And purge the sfs part of the sfs_fabpl." Part KF (KF1-KF7):
     CALM (line 281) True = every NOT READY state calm (Restart Pro Tools, link stopped, cannot hear, Not in Parameter
     mode, Insert screen, Not on a band page, Band change stopped, Fine stopped, two AudioSuite windows, no parameter
     list), CALM = False = every one red as v0.9.6 (Fab Q4 key too); the setting checked; the MIDI names (app lines 101-103
     = the link's 37-39 = PORT_NAME below), the texts that name them (status, window guides) and their Pillow widths; the
     file names (socket, log, run lines = fabpl*). KC3 / KD1 / KD5 / KD6 / U17 rewritten (now calm; CALM = False red);
     E1 / E3 (+ E3d) / KE1 / KE6 / GU6 / K2 / K3 / K4 / W9 the new port name; F15 / E1 / XE1 / GU1 -> v0.9.9; 5 copies
     dropped (v097 every red calm, the 4 v098 CALM_HEADS ones), 2 re-aimed (v097 never calm, v06 old port names); 18
     new broken copies v099)
    (rev 29, session 56: v0.9.10 = THE GUIDE (test 64.6: "one selects the midiport ... Simply say 'Start the app' ... The
     app is supposed to be able to coexist with Soundflow"); part KG (KG1-KG5): both guides' step 1 (SoundFlow may keep
     running), the MIDI Controllers step "choose ...", no "Back to SoundFlow", link step 6 "Start the app." + step 7,
     the own-ports quit text (link mode: KE1); F15 / GU6 / KF6 updated, 1 copy re-aimed; 8 new broken copies v0910)
    (rev 30, session 56: v0.9.11 = THE WIDE GUIDE ("wider so there are fewer line breaks ... 'Apps like Soundflow may
     keep running:' ... drop the last paragraph ... the font a bit larger"); the fake NSAlert takes an accessory view,
     the fake NSTextField a wrapping label with a preferred width and a cell height (17 pt a line, ~7 pt a character);
     part KH (KH1-KH5): lines 288-289 + refusals, the guide in its own field (680 pt, 13 pt, as tall as its text, the
     alert text empty), the field failing = the old way + a log line, the Quit question in link mode, the own guide
     too; GU6 reads the field; KG1 / KG3 the new step 1 / no last paragraph; F15 v0.9.11; 4 v0910 copies re-aimed; 14
     new broken copies v0911)
    (rev 31, session 58: v0.9.12 + link v3 = FabPL.app (packaging step S2, "Fabulous Plus Link.app"): run_main(bundle=)
     + r.dialogs (start_dialog recorded, never a real alert); LinkHandle(bundle=) = the link as the app starts it; part KI
     (KI1-KI8): line 290 LINK_START_S, link_can_stop (v3+), start_link (own program + --link, new session, DEVNULL, the
     wait, a refusal at once, no program, a failing start), the Quit question's third button (STOP once / plain Quit /
     Cancel / not sent / link v2 / gone / own ports), the guides + start notes + the 100 % line, the link-lost text,
     the STOP frame b"S", SIGTERM; part KJ (KJ1-KJ7, end to end): no link -> the app starts the REAL link v3 and "Quit
     FabPL and the link" stops it, an existing link used and kept, the third button in a Terminal start, no SD+ /
     no window / link never up = dialogs, a Terminal start never starts the link, a refusal before the log; F15 /
     KE1 / KF4 = v0.9.12 / link v3; 5 copies re-aimed; 30 new broken copies v0912)
    (rev 32, session 58: v0.9.13 after test 66 (FabPL.app had no Accessibility and macOS never asked): part KK (KK1-KK6):
     make_ax with a fake ApplicationServices - FabPL.app asks with the prompt option, Terminal only checks; the texts name
     Fabulous Plus Link / Terminal (ax_who); the window's red note START_NOTE_NO_AX; the guide's step 8; "Pro Tools
     dialog" without its hint line; F15 v0.9.13; new broken copies v0913)
    (rev 33, session 59: v0.9.14 after test 68 (the user: the strip in the current band's colour, key 8 = "Standard" /
     "Dynamics" without green, the 3rd Quit button "Quit FabPL and the HUI MIDI Port"; the log text fixes): part KL
     (KL1-KL8): lines 291-293 + refusals; text_on / blend on all 24 colours; the strip's looks + pictures (black / white
     text, busy dimmed, the setting off, AudioSuite, the picker unchanged); key 8's looks + picture (dark, not clipped);
     no LINK LOST after the app's STOP; the link's own advice not doubled; FabPL.app logs the SD+ help only; the
     Accessibility / Input Monitoring texts name FabPL.app; X2 / KC2 / E1 / KI4 / KJ1-KJ3 / F15 updated; new broken
     copies v0914)
    (rev 34, session 60: v0.9.15 after test 69 (the user: "Band 1 to 8 ... too bright on the strip as background colors
     ... lower the intensity for 1-8 a bit"; 9 and up and the picker's circles fine): part KM (KM1-KM5): line 294
     STRIP_DIM_1_8 + refusals; strip_colour = bands 1-8 mixed toward black, 9-24 as Pro-Q 4; the strip's looks + pictures
     on the darker ground (text still black / white, whichever reads better, >= 4.5 : 1); the picker keeps the full
     colours; KL3 / E1 / F15 / KL8 updated; new broken copies v0915)
    (rev 35, session 60: v0.9.16 = AX LATER - part KN (KN1-KN8); rev 36, session 62: v0.9.17 + link v3.2 = the
     STANDALONE FabPL.app (S7 step 1; the user's decisions a-e of session 61) - part KO (KO1-KO12): lines 33-298 kept,
     the S7 block from 299; in_app_bundle (an alias's real path = not) + use_places (log in LOGS_DIR, socket in
     SUPPORT_DIR = the link's; the alias build / Terminal: the source folder); settings.txt = 230 names (lines 33-298
     without the 14 left out + 7 window texts), the template from fabpl.py (comments, block headers, expressions as
     values, no path of this Mac) and without it, every problem named by line (syntax, unknown, fixed, twice, not
     plain, import, +=, kinds, settings_problems without fabpl.py's line numbers), good changes used; load_settings
     (written when missing, changes + missing lines said, the help follows the key titles, Reset = old file kept,
     Edit = TextEdit + no start, no dialog, unreadable, never over a file, Resources' copy first); the dialog (8 lines at most, the two buttons); the window's
     Settings / About (standalone only); the standalone's start texts; KO9 one link only (S7b, Terminal + FabPL.app);
     KO10 the real main() as the standalone with the real link at SUPPORT_DIR's socket (first start, a changed value,
     Edit, Reset, the alias build untouched); LINK_VERSION; KE1 / KF4 / KJ1 / F15 / KN7 updated; 54 new copies v0917)
    (rev 37, session 63: v0.9.18 = DEV NAME (S7 step 2: the dev build "Fabulous Plus Link (dev)" has its own ID) - part
     KR (KR1-KR5): running_bundle_name (a FabPL bundle's own CFBundleName only; Python itself / no PyObjC = None); the
     dev build's texts (ax_who, make_ax's why, the red two-line note, the guide's steps 2 + 8, the window title, Input
     Monitoring); the standalone and Terminal unchanged; main() reads the name as FabPL.app only; F15 / KO12 updated;
     5 copies re-aimed; 15 new copies v0918)
    (rev 38, session 64: v0.9.19 = EXPERT (the user, after test 72: "Rename Settings button to Expert") - the
     standalone's button, its log line, the About text and the first-start note say Expert; KO6 / KO8 / KO10 / F15 /
     KO12 / KR5 updated (KO8's About also checks the button's name); 5 new copies v0919)
    (rev 39, session 65: v0.9.20 = LICENSE (S7 step 4; the licensor = the user, "Frode Løes Hvatum") - the About
     text: the copyright line, "the Commons Clause and one added condition", FabPL-LICENSE.txt, free in paid work /
     not for sale; F15 / KO12 / KR5 updated, KO8b new; 8 version copies re-aimed; 5 new copies v0920)
    (rev 40, session 66: v0.9.21 = BAND PICKER KEY (the user: key 1 "Band Picker" in the strip's colour, key 2 blank,
     key 8 "Dynamics" / "Back", swipes only between the bands in use) - load(..., "v0.5") = V0920_LAYOUT (the layout
     shipped v0.5-v0.9.20, NEW_BAND_PAST_LAST True, key 8's titles "Standard" / "Dynamics") so the older parts test what
     they tested; layout "shipped" for ko_module, KO10 and part KS (KS1-KS10: settings, key 1's look + picture + two
     lines, key 2 nothing, key 8, swipes stop at the ends, the picker still adds, AudioSuite, texts); F15 / WK13 / KK4 /
     KN3 / KO5 / KO12 / KR5 updated; 11 copies re-aimed; 20 new copies v0921; full run 649 of 649)
    (rev 41, session 66: v0.9.22 = NO SD+ RED (DeckKeeper: red + a window text, taken by itself), the start's HIDE
     TIMER, NOTCH FINE, SETTINGS UPDATE at a new version - fakes: Btn.setTitle_, FakeDeck.connected(), the graph's
     dot_db (a Notch on 0 dB); E4 / E4b / E4c, S2-S6 / S2b / S8 / KJ4 rewritten (FabPL runs red, no dialog); KN1 / KO1 /
     KO3 / KO4 (lines 296-303, 233 names); part KT (KT1-KT9 + KT8b); 15 copies re-aimed; 54 new copies v0922; full run
     703 of 703 with KT8b)
    (rev 42, session 67: v0.9.23 = OWN FOLDER (S8 prep; the user: "Let Paths follow the files' own folder") - the
     bench's own bench_folder / bench_shown / bench_cmd / bench_lines: every path check expects the tested file's own
     folder (a broken copy runs from a temp folder; the link from beside the bench, compared after L.folder_places);
     K3 / KE2 / KF5 / KO2 / KO4 rewritten; part KU (KU1-KU8): the lines, at import, through a link, another folder +
     Python with spaces, the home folder, shown_path / command_path, a full path kept, the wrong-'hid' text, a socket
     path too long; no folder name of this Mac in the bench; 15 copies re-aimed; 15 new copies v0923; full run 718 of
     718)
    (rev 43, session 67: v0.9.24 = HIDE TAKES TURNS (the user after test 75: the count and "Hide" in turn, a second
     each, from 30 s) - KO1 / KT1 / KT7 (line 296 = 30), KT2 on the plain count (HIDE_TAKES_TURNS False) at 30 s; part
     KV (KV1-KV5): the lines, 30 s in turn to the end, an odd + a fractional start, turns off, Hide on a "Hide" second;
     14 copies re-aimed; 8 new copies v0924)
    (rev 44, session 69: v0.9.25 = PRESETS (the user, session 68: key 2 "Presets", Low Cut 80 / High Cut 20k, 18 dB/oct,
     Q 1.000, band 1 / 11 else the lowest unused; the Hz TYPED) - gui_modules(typing=True) makes left-button down / up,
     click states and key events (else still forbidden); GuiP = Pro-Q 4 for the presets (AX steps on Used / Enabled /
     Shape / Frequency, Slope + Q = SimPT's HUI values with a read lag, AXFocusedWindow, a double-click on a dot opens its
     field, digits + Return set it, a miss on empty graph adds a band); part PR (PR1-PR47): settings, the picker, the
     whole run, every refusal, the mouse / a Mac key / the focus / a window at each stage, a miss, no field, a wrong
     value, another change, HUI not moving / the wrong way, nudges, the strip, Terminal p1, the Mouse's events, quit /
     Pro Tools restart, the texts, PR43 a Terminal SD+ line stands in for a missing SD+ (the SD+ on loan), PR44-PR47
     tests 79-80's Q 3.918 (GuiP frac: AX 360 read '1.001' - Q 1.000 sits between two AX units; the nearest Q within
     PRESET_NEAR_PCT, else one HUI unit toward it), PR48-PR49 faster (Slope + Q in one round, polled; the read-back once
     the Hz settled - GuiP glide; SimPT.knob_applied: the AX lag counts only messages that reached a value), PR50 the
     rest check watched from the start (no extra PRESET_STILL_S when the hand is off the mouse; a late move = the full
     rest from it; still moving = stopped); KS1 / KS2 / KS4 / KS8 / KS9 / KO5 / F13 / F15 = key 2 Presets; 19 copies
     re-aimed; 90 new copies v0925)
    (rev 45, session 70: v0.9.26 = KEY 8 CALM (the user after test 74: "Remove that Dynamics flashes orange when I
     swipe") + SD+ WRITE (tests 85-86: after a re-plug macOS gives the SD+ a fallback driver; the open works, its first
     write fails) - KL4 busy = dark; FakeDeck open_error "write" (a handle, then "Failed to write out report (-1)"),
     FakeHidC.device_error; part KW (KW1-KW8): key 8 through a real swipe / band key in both modes, the kinds, the texts,
     the window lines, DeckKeeper reads the device's own error + closes the half-open SD+, the edge cases, the real
     main(); 4 copies re-aimed; new copies v0926)
    (rev 46, session 71: v0.9.27 = SOLO BAND + DYNAMICS BURST (the user after the standalone round of session 70: key 3
     blank in Dynamics mode, key 4 "Solo Band" without Dsbl / Enbl - after test 89 key 3 On/Off too -, acceleration on
     the four Dynamics knobs) - BurstAx
     (the AX thread's own path: each step moves a fake clock on); part KX (KX1-KX13): the lines + settings, the keys in
     both modes (key 3 pressed in Dynamics = nothing), the 'Solo Band' picture, a medium click = 2 steps in one burst, a
     fast click 4 asked / 2 done at line 367 = 0.1 (4 at 0.2), a fast twist (no run-on), slow clicks, a turn back / a
     mode change halt a burst, the ends, do_burst on the thread (pace, a refusal, halted, late, the first step always),
     AudioSuite knobs unchanged + its Dynamics bursts, a v0.9.26 settings.txt updated by itself; AS7 / KO5 / KS1 / KS9 /
     F15 -> v0.9.27; new copies v0927)
    (rev 47, session 72: v0.9.28 = the TESTED-WITH NOTE (the user after reading about Elgato's Stream Deck 8.0: tested
     only with the Elgato app 7.6.1; a newer one may update the SD+'s firmware) - part KY (KY1-KY9: the lines, the alert,
     the first start only, not shown / not written, About; KY10-KY11 in e2e_checks_v0917: the real main() as the
     standalone, first and second start, the alias build); KO6 + F15 -> v0.9.28; new copies v0928)
    (rev 48, session 72: v0.9.29 = SETTINGS BACKUP (the user: "take a backup of the old settings file without asking and
     drop the question ... Only 1 generation of backups ... backwards compability to the settings file is also not
     important") + LONG TRACK NAMES (the colleague's log: Pro Tools shortens a long name on the HUI display) - part KZ
     (KZ1-KZ9: the lines, the head, the old code gone, another version / a bad line / an unreadable file = "settings
     backup.txt" + a fresh file + the shipped values, ONE backup, a backup that fails, the note at a new version; KZ10
     in e2e_checks_v0917; KZ11-KZ12 same_track + a rig on the colleague's two names); KO4 / KO6 / KO10 / KT6 / KV1 / KX13 / KY4-KY11 re-aimed; KO7 /
     KT7 / KT8 (the dialog, v0.9.22's update) gone; F15 -> v0.9.29; the v0917 / v0922 copies of the gone code dropped;
     new copies v0929)
    (rev 49, session 72: v0.9.30 = TRACK SWITCH (the colleague's second log: Synk 1's window, then Reference Audio's -
     Pro Tools shows no new Insert screen, the old name was compared = all bands, as in v0): the Insert screen's name
     counts for the first window found after it, then the found window's track - part KZ13-KZ15; the user after test
     93: an open Bands / Presets picker is made again for the new window (picker_follow) - KZ16-KZ17 (SimPT
     switch_in_param); PR7 split (name fresh / used up); F15 -> v0.9.30; new copies v0930)
    (rev 50, session 73: v0.9.31 = NUMPAD DIGITS (the user: SoundFlow has functions on the numbers above the letters):
     a preset's Hz typed with the numpad's key numbers - PR1b, PR3; F15 -> v0.9.31; new copies v0931)

Part U (simulated clock, 1 ms steps): SimPT = a fake Pro Tools HUI console built on what was measured
(rounds 19-22): pings every 1 s; Insert mode with the "Insert 1-4  TR n" screen (blinking insert optional);
INSERT/PARAM toggles and lands on page 1; page messages: pages = ceil(size / 20), at most 4 messages per
run (63s not limited), a run ends 1.1 s after the last page message or on a change of direction; the page
number on the display 15 ms later; row 1 swaps to the switch names 1.2 s after a page change; knobs 1-20
steps = 1 unit each, value on the display 70 ms later; SELECT 1-4 toggle the band's switches; dialogs,
"Session loading", "HUI must be MIDI Controller #1", pings stopping, a window switch dropping to Insert mode,
no plug-in window. It also loses / shortens chosen page messages. The REAL App class runs against it.
Part E (real time, real threads): the REAL main() with a fake 'rtmidi' module, fake 'StreamDeck' / 'hid'
packages and SimPT pumped in real time; Pillow is real (picture colours decoded).
Part X (rev 6, v0.5): the user's layout (load(..., "v0.5"); every older part runs with the v0.4 layout, OLD_LAYOUT),
FakeAxWorld5 (Shape stops at the ends, Dynamics parameters 0-719 in 5-unit steps, switches 0 / 1, value texts), the
inline AX stepper (a job is busy for AX_STEP_COST_S of the simulated clock): keys, Mode tap / hold, Shape knob, Fine +
Slope (D8), Dynamics knobs (cap, direction change, ends), Spectral / Bypass Dynamics / Audition, the Bands picker.
Part Z (rev 7, v0.5.1): the Pro-Q 4 test (Terminal t): every part on FakeAxWorld5, SD+ use stops it, Audition off at a
stop, refusals, the Fine + Slope part on the fake Pro-Q 4 graph.
Rev 8 (v0.5.2, session 33): U37 = only pings -> busy "Pro Tools is starting" for the first HINT_AFTER_PINGS pings, red
after; X18 key 7 shows the BYPASS state (on = Dynamics Enabled 0); Z6 END names same-step text drift; the fakes have the
real 10 shapes (round 35b: AX texts Bell ... All Pass; the HUI short name of the 10th, "AllP", is a guess).
Rev 9 (v0.5.3, session 33): U37c = INSERT/PARAM light ON + an empty display (the app started while Pro Tools already ran,
round 36 at 21:17) -> red "Restart Pro Tools", no press.
Rev 10 (v0.6 Fabulous Plus Link, session 34): ports "FabPL" (old SFS ports = refused); Part W = the window's events
(knob twists, AX steps merged, switches, mode, band change, red / ready, cap 3, port line, the view); Part G = a fake
AppKit / Foundation (status item, non-activating panel, labels, buttons, alerts, timers, a run loop that only returns
after stop_ + a posted event) behind the REAL MenuBar: GU unit checks, GE real main() (run on the main thread, quit by
Terminal q / the window's Quit (asks) / Ctrl+C, guide, no quit while an alert is open, build failure -> Terminal only).
Rev 11 (v0.6.1, session 34): the watch (Pro-Q 4 read every WATCH_S: mouse changes become lines, the same value merges
into its line wherever it is, a new window = a new baseline, the app's own switches not twice), the Hide button.
Rev 12 (v0.6.2, session 35): Part Z - FREQUENCY_RAMP (knob 2's speed curve; Gain stays straight), a new band that comes
back switched off is switched on through AX ("Enabled" up, read back; stuck = said), the Bands picker shows all 24 bands
(unused ones dim "+ add"; picking one = Used + Enabled + go there; pages of 11 by band number). FakeAxWorld steps
"Band n Enabled" (stuck_enabled = ignored).
Rev 13 (v0.7, session 37): FREQUENCY_RAMP 4 shipped (U5, Z1: 1 1 1 2 4 10 10; ramp 2 kept as a variant); Part AS (run
FIRST) = AudioSuite mode: FakeAxWorldAS (an "Audio Suite: FabFilter Pro-Q 4" window with its own bands (SimPT track "AS"),
group PluginView, no Track Selector / Insert pop-ups; AXWindows front first; AXFocusedWindow; close / reopen; two windows)
and GuiAS (the fake Pro-Q 4 graph in a 1150 x 825 AudioSuite window) - knobs / keys / bands / picker / Dynamics by AX,
never a HUI message, the focused window decides, back to HUI, Fab Q4, red states, Fine scrolls + Slope by AX. Window-list
reads count as "finds" only when Ax.find makes them (the app's window poll reads the list every 0.25 s).
Rev 14 (v0.7.1, session 38): the fake graph has Pro-Q 4's display range (Gui db_range / y0 / widen; GuiAS = 12 dB, 0 dB at
y 370, widens like Pro-Q 4 when a Bell / shelf / Flat Tilt is past it - the AudioSuite screenshot of 2026-12-11); FAS-U /
FAS-S range_for, dot_xy, settings lines 79-80; FAS4 = round 43 replayed (12 dB, bands +4.21 / +2.96 dB: must hit the Hz
row); FAS5 widened to 30; FAS6 a Low Cut's gain does not widen; FAS7 line 80 = 6; FAS8 a wrong line 80 stops safely; FAS9
an insert at 12 dB (line 79); FAS10 other dots placed with the same range.
Rev 15 (session 39, the project moved to Claude Code on the Mac): run_all() first blocks the macOS frameworks the app
imports (MAC_FRAMEWORKS: AppKit, Foundation, Quartz, ApplicationServices + PyObjC's core), so every scenario sees the
machine the bench was built on. Without the block, part E's real main() found the real PyObjC on the Mac: a real FabPL
icon by the clock in each run, real accessibility reads of Pro Tools, real Quartz events made, and E3c / E10 / E11 / E12
("no AppKit / AX / Quartz here") failed. A fake put into sys.modules (part G's AppKit) still wins. B0 checks the block.
Checks logic only - never the real SD+, MIDI, Pro Tools or macOS.
"""

import ast
import contextlib
import queue
import re
import signal
import socket
import heapq
import importlib.util
import io
import os
import shlex
import subprocess
import sys
import tempfile
import threading
import time
import types
import math

# Rev 16 (session 41): every temp folder of this bench goes into tmp/ (the folder beside this file). The TMPDIR
# of .claude/settings.json does not reach the commands (session 40), so the bench sets it itself. The --mutants runs
# start this file again (same lines) and inherit TMPDIR too.
BENCH_TMP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tmp")
os.makedirs(BENCH_TMP, exist_ok=True)
tempfile.tempdir = BENCH_TMP
os.environ["TMPDIR"] = BENCH_TMP + os.sep

FAIL_FAST = False
PORT_NAME = "Fabulous_Plus_HUI_Link"     # rev 28 (v0.9.9, the user 2026-12-15): the MIDI names Pro Tools lists (was "FabPL")
VERSION = "v0.9.31"                      # rev 50: the app version this bench expects (F15 / E1 / XE1 / GU1)
LINK_VERSION = "v3.3"                    # rev 42: the link version beside it (KE1 / KF4 / KJ1)
QUIT_BOTH_TEXT = "Quit FabPL and the HUI MIDI Port"   # rev 33 (the user, session 59): the Quit question's 3rd button


# Rev 42 (v0.9.23 = OWN FOLDER): the bench's own idea of a file's folder and how the texts show it - written apart from
# fabpl.py's shown_path / command_path, so a broken copy of those cannot pass by agreeing with itself. A broken copy
# runs from a temp folder: every path check expects THAT file's folder, never a fixed one.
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


def bench_lines(path):
    """What fabpl.py at path must show: (socket, log, link run line, app run line, install line, quartz line)."""
    f, py = bench_folder(path), bench_cmd(sys.executable)
    return (bench_shown(os.path.join(f, "fabpl_link.sock")), bench_shown(os.path.join(f, "fabpl_log.txt")),
            "%s %s/fabpl_link.py" % (py, bench_cmd(f)), "%s %s/fabpl.py" % (py, bench_cmd(f)),
            "%s -m pip install streamdeck hidapi pillow python-rtmidi" % py, "%s -m pip install pyobjc-framework-Quartz" % py)

# Rev 15: macOS frameworks the bench never lets the app import (top-level names; PyObjC's core included).
MAC_FRAMEWORKS = ("AppKit", "Foundation", "Quartz", "ApplicationServices", "CoreFoundation", "objc", "PyObjCTools")


class NoMacFrameworks:
    """sys.meta_path finder: importing a macOS framework fails, as on a machine without PyObjC. sys.modules is read
    before any finder, so a fake put there (part G's AppKit / Foundation) still wins."""

    def find_spec(self, name, path=None, target=None):
        if name.split(".")[0] in MAC_FRAMEWORKS:
            raise ModuleNotFoundError("No module named %r (the bench blocks macOS frameworks)" % name, name=name)
        return None


def block_mac_frameworks():
    """Put NoMacFrameworks first in sys.meta_path (once). Stops when a real framework is already imported."""
    real = sorted(n for n, m in sys.modules.items() if n.split(".")[0] in MAC_FRAMEWORKS and m is not None)
    if real:
        raise SystemExit("bench: macOS frameworks already imported before the block (%s) - stopped" % ", ".join(real))
    if not any(isinstance(f, NoMacFrameworks) for f in sys.meta_path):
        sys.meta_path.insert(0, NoMacFrameworks())


def blocked_imports():
    """Names in MAC_FRAMEWORKS that the block refuses right now (B0)."""
    out = []
    for name in MAC_FRAMEWORKS:
        try:
            importlib.import_module(name)
        except ImportError:
            out.append(name)
    return out


def called_from(name, depth=8):
    """True when a function called name is among the callers (the fakes count Ax.find's window-list reads only)."""
    f = sys._getframe(2)
    for _ in range(depth):
        if f is None:
            return False
        if f.f_code.co_name == name:
            return True
        f = f.f_back
    return False
RESULTS = []


class Stop(Exception):
    pass


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok)))
    if not ok:
        print("  FAIL %s %s" % (name, detail))
        if FAIL_FAST:
            raise Stop(name)


OLD_LAYOUT = {"KEY_ACTIONS": {1: "previous band", 2: "next band", 3: "band 1", 5: "fine", 8: "fab q4"},
              "KEY_TITLES": {1: "< Band", 2: "Band >", 3: "Band 1", 5: "Fine", 8: "Fab Q4"},
              "KNOB_PRESSES": {1: "on off", 2: "solo", 3: "next shape", 4: None},
              "KEY_ACTIONS_DYNAMICS": {1: "previous band", 2: "next band", 3: "band 1", 8: "fab q4"},
              "KNOB_4": "slope", "NEW_BAND_PAST_LAST": True}
# rev 40 (v0.9.21, session 66): the layout shipped v0.5 - v0.9.20 (key 1 Band 1, key 2 Bands, a swipe past the last band
# in use adds one). Key 8's titles "Standard" / "Dynamics" = what v0.9.14 - v0.9.20 drew there (v0.9.21 draws the title).
V0920_LAYOUT = {"KEY_ACTIONS": {1: "band 1", 2: "bands", 3: "on off", 4: "solo", 5: "fine", 6: "range", 8: "mode"},
                "KEY_TITLES": {1: "Band 1", 2: "Bands", 3: "On/Off", 4: "Solo", 5: "Fine", 6: "Range", 8: "Standard"},
                "KEY_ACTIONS_DYNAMICS": {1: "band 1", 2: "bands", 3: "on off", 4: "solo", 5: "spectral", 6: "audition",
                                         7: "dynamics bypass", 8: "mode"},
                "KEY_TITLES_DYNAMICS": {1: "Band 1", 2: "Bands", 3: "On/Off", 4: "Solo", 5: "Spectral", 6: "Audition",
                                        7: "Byp Dyn", 8: "Dynamics"},
                "NEW_BAND_PAST_LAST": True}


def load(path, tag="t", layout="v0.4"):
    """layout "v0.4" = the v0.4 keys / knob presses / knob 4 Slope (the v0-v0.4 scenarios); "v0.5" = the layout shipped
    v0.5 - v0.9.20 (rev 40: V0920_LAYOUT); "shipped" (rev 40) = as fabpl.py has it."""
    spec = importlib.util.spec_from_file_location("fabq4_%s_%d" % (tag, time.time_ns()), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if layout in ("v0.4", "v0.5"):
        for k, v in (OLD_LAYOUT if layout == "v0.4" else V0920_LAYOUT).items():
            setattr(mod, k, dict(v) if isinstance(v, dict) else v)
        if layout == "v0.5":
            mod.use_help_texts()     # the SD+ help follows the key titles (as settings.txt's do at a standalone start)
    mod.PORTS = "own"           # rev 16: every part before rev 16 runs with the app's own ports (v0.7.1); part K = link
    return mod


PING = [0x90, 0x00, 0x00]
PING_REPLY = [0x90, 0x00, 0x7F]
HDR = [0xF0, 0x00, 0x00, 0x66, 0x05, 0x00]


def disp(zone, text):
    text = (text + " " * 10)[:10]
    return HDR + [0x12, zone] + [ord(c) for c in text] + [0xF7]


def zones_of(row1, row2):
    r1 = (row1 + " " * 40)[:40]
    r2 = (row2 + " " * 40)[:40]
    return [r1[i:i + 10] for i in range(0, 40, 10)] + [r2[i:i + 10] for i in range(0, 40, 10)]


# ---- A fake Pro Tools HUI console ------------------------------------------------------------
class SimPT:
    SHAPES = ["Bell", "LoSh", "LoCt", "HiSh", "HiCt", "Ntch", "BPas", "TShf", "FlTl", "AllP"]   # AllP: not seen on the Mac
    ABBR = {"FabFilter Pro-Q 4": "FbFltrPQ4", "FabFilter Pro-C 2": "FbFltrPC2"}

    def __init__(self, clock, start="insert", front=("TR 1", "FabFilter Pro-Q 4", 1), display_ms=15, knob_ms=70,
                 light_ms=5, swap_s=1.2, run_cap=4, reset_ms=1100, lost_extends=True, dir_resets=True,
                 big_free=True, blink=False, press_ignored=0, drop=(), drop_all=False, partial=None,
                 silent=False, fine_factor=1.0, fine_needs_fixed=False, f5_light=False, f5_sticky=False,
                 fixed_one_unit=False, fixed_scale=1, drop_knob=()):
        self.clock = clock
        self.lock = threading.RLock()
        self.heap = []
        self.seq = 0
        self.front = front
        self.param = False
        self.page = 1
        self.pages = 51
        self.display_ms = display_ms
        self.knob_ms = knob_ms
        self.light_ms = light_ms
        self.swap_s = swap_s
        self.run_cap = run_cap
        self.reset_ms = reset_ms
        self.lost_extends = lost_extends
        self.dir_resets = dir_resets
        self.big_free = big_free
        self.blink = blink
        self.press_ignored = press_ignored
        self.drop = set(drop)
        self.drop_all = drop_all
        self.partial = dict(partial or {})
        self.silent = silent
        self.run_left = run_cap
        self.run_last = -1e9
        self.run_dir = None
        self.serial = 0
        self.zone = None
        self.shown = [""] * 8
        self.saved = None
        self.pinging = True
        self.next_ping = clock() + 0.05
        self.bands = {}
        self.page_msgs = 0
        self.scrolls = []          # (t, dir, size, pages moved)
        self.lost = 0
        self.presses = []          # (t, port)
        self.knob_msgs = []        # (t, knob 1-4, steps)
        self.knob_applied = []     # rev 44: (t, knob 1-4, band, the change it made) - messages that reached a band value
        self.knob_on_even = 0
        self.scroll_in_insert = 0
        self.knob_in_insert = 0
        self.replies = 0
        self.pages_seen = []       # pages reached, in order
        self.fine_factor = fine_factor   # what one knob step moves while ALT/FINE is held (1.0 = no effect)
        self.alt = False
        self.alt_log = []          # (t, held)
        self.other_keys = []       # zone 08 ports other than 4 (undo, save ...): must stay empty
        self.fine_needs_fixed = fine_needs_fixed   # True = ALT/FINE only refines in fixed mode (Avid's HUI guide)
        self.f5_light = f5_light   # True = Pro Tools lights F5 in fixed mode (not known for the real one)
        self.fixed = False         # F5 toggles plug-in knobs fixed <-> velocity
        self.f5_log = []           # (t, fixed after the press)
        self.other_fkeys = []      # zone 1b ports other than 4 (F1-F4, F6-F8): must stay empty
        self.f5_sticky = f5_sticky             # True = only the first F5 press counts (Pro Tools stuck in fixed mode)
        self.fixed_one_unit = fixed_one_unit   # True = in fixed mode every knob message moves 1 unit, whatever its size
        self.fixed_scale = fixed_scale         # units per step in fixed mode (5 = coarser than velocity mode)
        self.drop_knob = set(drop_knob)        # knob messages (1 = the first) Pro Tools loses
        self.knob_count = 0
        if silent:
            return
        if start == "param":
            self.param = True
            self.at(0.01, self.light_msgs(True))
            self.param_screen(0.01)
        else:
            self.at(0.01, self.light_msgs(False))
            self.insert_screen(0.01)

    # -- plumbing ---------------------------------------------------------------------
    def at(self, delay, item):
        with self.lock:
            self.seq += 1
            heapq.heappush(self.heap, (self.clock() + delay, self.seq, item))

    def due(self, now):
        out = []
        with self.lock:
            if self.pinging and now >= self.next_ping:
                out.append(list(PING))
                self.next_ping += 1.0
            while self.heap and self.heap[0][0] <= now:
                _, _, item = heapq.heappop(self.heap)
                if callable(item):
                    out += item()
                else:
                    out += item
        return out

    def light_msgs(self, on, port=0):
        return [[0xB0, 0x0C, 0x1C], [0xB0, 0x2C, (0x40 if on else 0) + port]]

    def show(self, delay, zones):
        msgs = []
        for z, text in enumerate(zones):
            text = (text + " " * 10)[:10]
            self.shown[z] = text
            msgs.append(disp(z, text))
        self.at(delay, msgs)

    # -- the plug-in -----------------------------------------------------------------
    def track(self):
        return self.front[0] if self.front else "?"

    def band(self, b, track=None):
        key = (track or self.track(), b)
        if key not in self.bands:
            self.bands[key] = {"gain": 470 if b == 1 else 400, "freq": 207, "q": 400, "slope": 100, "en": True,
                               "used": b <= 3, "solo": False, "shape": 0}
        return self.bands[key]

    def gain_text(self, b):
        db = -30 + self.band(b)["gain"] * 60.0 / 719
        return "%dGn %s" % (b, ("%+.2f" % db) if abs(db) < 10 else ("%+.1f" % db))

    def freq_text(self, b):
        f = 10.0 * 3000.0 ** (self.band(b)["freq"] / 719.0)
        v = ("%.1f" % f) if f < 100 else (("%d." % int(round(f))) if f < 1000 else "%.2fk" % (f / 1000.0))
        return "%dFrq %s" % (b, v)

    def q_text(self, b):
        return "B%d Q %.2f" % (b, 0.025 * 1600.0 ** (self.band(b)["q"] / 719.0))

    def slope_text(self, b):
        return "%dSlp %d d" % (b, int(self.band(b)["slope"] * 96 / 719))

    def switch_zones(self, b):
        s = self.band(b)
        return ["%dEnb %s" % (b, "Enbl" if s["en"] else "Dsbl"), "%dUsd %s" % (b, "Used" if s["used"] else "Unsd"),
                "%dSol %s" % (b, "Solo" if s["solo"] else "Dsbl"), "%dShp %s" % (b, self.SHAPES[s["shape"]])]

    def header_zones(self):
        name = self.front[1] if self.front else "?"
        ins = self.front[2] if self.front else 1
        row1 = ("Page %2d/%d" % (self.page, self.pages)).ljust(10) + ("   " + name).ljust(20)[:20] + \
            ("   (Ins %d)" % ins).ljust(10)
        return [row1[i:i + 10] for i in range(0, 40, 10)]

    def param_screen(self, delay):
        b = (self.page + 1) // 2
        if self.front and "Pro-Q 4" not in self.front[1]:
            row2 = ["Thrsh -20", "Ratio 4.0", "Attck 10m", "Rels  100"]
        elif self.page % 2:
            row2 = [self.gain_text(b), self.freq_text(b), self.q_text(b), self.slope_text(b)]
        else:
            row2 = ["%dDRn 0.00" % b, "%dThr Auto" % b, "%dStP Str " % b, "%dSpk A(LF" % b]
        self.show(delay, self.header_zones() + row2)
        self.serial += 1
        serial = self.serial
        page = self.page
        self.pages_seen.append(page)

        def swap():
            with self.lock:
                if self.serial != serial or not self.param:
                    return []
                if page % 2:
                    zones = self.switch_zones((page + 1) // 2)
                else:
                    zones = ["%dDEn DEnb" % b, "%dESC Off" % b, "", ""]
                out = []
                for z, text in enumerate(zones):
                    text = (text + " " * 10)[:10]
                    self.shown[z] = text
                    out.append(disp(z, text))
                return out
        self.at(delay + self.swap_s, swap)

    def insert_screen(self, delay):
        if self.front is None:
            self.show(delay, zones_of("Press a channel strip's INSERT switch", "to assign an insert."))
            return
        track, name, ins = self.front
        names = ["No Insert"] * 4
        names[(ins - 1) % 4] = self.ABBR.get(name, name[:9])
        self.show(delay, ["Insert 1-4", "    " + track, "", ""] + names)
        if self.blink:
            z = 4 + (ins - 1) % 4
            serial = self.serial = self.serial + 1
            for k in range(6):
                start = delay + 0.3 + k * 0.78

                def blank(z=z, serial=serial):
                    return [disp(z, "")] if self.serial == serial and not self.param else []

                def back(z=z, serial=serial):
                    return [disp(z, self.shown[z])] if self.serial == serial and not self.param else []
                self.at(start, blank)
                self.at(start + 0.27, back)

    # -- what the app sends ------------------------------------------------------------
    def receive(self, msg):
        with self.lock:
            self._receive(list(msg))

    def _receive(self, msg):
        if msg == PING_REPLY:
            self.replies += 1
            return
        if len(msg) != 3 or msg[0] != 0xB0:
            return
        cc, v = msg[1], msg[2]
        if cc == 0x0F:
            self.zone = v
        elif cc == 0x2F:
            if self.zone == 0x1C and v & 0x40:
                self.button(v & 0x0F)
            elif self.zone == 0x08 and (v & 0x0F) == 4:
                self.alt = bool(v & 0x40)
                self.alt_log.append((self.clock(), self.alt))
            elif self.zone == 0x08:
                self.other_keys.append(v)
            elif self.zone == 0x1B and (v & 0x0F) == 4:
                if v & 0x40:
                    if not (self.f5_sticky and self.f5_log):
                        self.fixed = not self.fixed
                    self.f5_log.append((self.clock(), self.fixed))
                    if self.f5_light:
                        self.at(self.light_ms / 1000.0, [[0xB0, 0x0C, 0x1B], [0xB0, 0x2C, (0x40 if self.fixed else 0) + 4]])
            elif self.zone == 0x1B:
                self.other_fkeys.append(v)
        elif cc == 0x4C:
            self.scroll(1 if v > 0x40 else -1, (v - 0x40) if v > 0x40 else v)
        elif 0x48 <= cc <= 0x4B:
            self.knob(cc - 0x47, (v - 0x40) if v > 0x40 else -v)

    def button(self, port):
        now = self.clock()
        self.presses.append((now, port))
        if port == 0:
            if self.press_ignored > 0:
                self.press_ignored -= 1
                return
            if self.param:
                self.param = False
                self.serial += 1
                self.at(self.light_ms / 1000.0, self.light_msgs(False))
                self.insert_screen(self.display_ms / 1000.0)
            elif self.front is not None:
                self.param = True
                self.page = 1
                self.at(self.light_ms / 1000.0, self.light_msgs(True))
                self.param_screen(self.display_ms / 1000.0)
            return
        if not self.param or self.page % 2 == 0:
            return
        b = (self.page + 1) // 2
        s = self.band(b)
        key = {2: "en", 3: "used", 4: "solo"}.get(port)
        if key:
            s[key] = not s[key]
        elif port == 5:
            s["shape"] = (s["shape"] + 1) % len(self.SHAPES)
        if not self.shown[0].startswith("Page"):
            zi = {2: 0, 3: 1, 4: 2, 5: 3}[port]
            text = (self.switch_zones(b)[zi] + " " * 10)[:10]
            self.shown[zi] = text
            self.at(0.02, [disp(zi, text)])

    def scroll(self, direction, size):
        now = self.clock()
        if not self.param:
            self.scroll_in_insert += 1
            return
        self.page_msgs += 1
        idx = self.page_msgs
        if self.drop_all or idx in self.drop:
            self.lost += 1
            if self.lost_extends:
                self.run_last = now
            self.scrolls.append((now, direction, size, 0))
            return
        n = self.partial.get(idx, max(1, -(-size // 20)))
        if self.run_cap is not None:
            if (now - self.run_last) * 1000.0 >= self.reset_ms or (self.dir_resets and direction != self.run_dir):
                self.run_left = self.run_cap
                self.run_dir = direction
            limited = not (self.big_free and size == 63)
            if limited and self.run_left <= 0:
                n = 0
            if self.lost_extends or n > 0:
                self.run_last = now
            if n == 0:
                self.lost += 1
                self.scrolls.append((now, direction, size, 0))
                return
            if limited:
                self.run_left -= 1
        new = min(self.pages, max(1, self.page + direction * n))
        self.scrolls.append((now, direction, size, abs(new - self.page)))
        if new == self.page:
            return
        self.page = new
        self.param_screen(self.display_ms / 1000.0)

    def knob(self, k, steps):
        now = self.clock()
        self.knob_msgs.append((now, k, steps))
        if not self.param:
            self.knob_in_insert += 1
            return
        if self.page % 2 == 0:
            self.knob_on_even += 1
            return
        if self.front and "Pro-Q 4" not in self.front[1]:
            return
        b = (self.page + 1) // 2
        name = ["gain", "freq", "q", "slope"][k - 1]
        n = abs(steps)
        units = n if n <= 20 else int(round(n * (1 + 0.55 * (n / 63.0) ** 2)))
        self.knob_count += 1
        if self.knob_count in self.drop_knob:
            return
        if self.fixed:
            units = 1 if self.fixed_one_unit else units * self.fixed_scale
        if self.alt and (self.fixed or not self.fine_needs_fixed):
            units = units * self.fine_factor
        s = self.band(b)
        old = s[name]
        s[name] = min(719, max(0, s[name] + (units if steps > 0 else -units)))
        self.knob_applied.append((now, k, b, s[name] - old))      # rev 44: what a knob message really did
        text = [self.gain_text, self.freq_text, self.q_text, self.slope_text][k - 1](b)
        self.shown[3 + k] = (text + " " * 10)[:10]
        self.at(self.knob_ms / 1000.0, [disp(3 + k, text)])

    # -- things the user does in Pro Tools ----------------------------------------------
    def switch_window(self, track, name="FabFilter Pro-Q 4", ins=1):
        with self.lock:
            self.front = (track, name, ins)
            if self.param:
                self.param = False
                self.at(self.light_ms / 1000.0, self.light_msgs(False))
            self.serial += 1
            self.insert_screen(self.display_ms / 1000.0)

    def switch_in_param(self, track, name="FabFilter Pro-Q 4", ins=1):
        """rev 49 (the user's and the colleague's logs, session 72): another plug-in window to the front while the
        console is in Parameter mode - Pro Tools stays there, shows the new plug-in's page 1 and NO Insert screen (so no
        track name)."""
        with self.lock:
            self.front = (track, name, ins)
            self.page = 1
            self.param_screen(self.display_ms / 1000.0)

    def close_windows(self):
        with self.lock:
            self.front = None
            if self.param:
                self.param = False
                self.at(self.light_ms / 1000.0, self.light_msgs(False))
            self.serial += 1
            self.insert_screen(self.display_ms / 1000.0)

    def dialog(self, on):
        with self.lock:
            if on:
                self.saved = list(self.shown)
                self.show(0.01, zones_of("Pro Tools has a dialog onscreen!", "Enter = OK, F8/Esc = Cancel"))
            else:
                self.show(0.01, self.saved)

    def text(self, row1, row2):
        with self.lock:
            self.show(0.01, zones_of(row1, row2))

    def set_page(self, page):
        with self.lock:
            self.page = page
            self.param_screen(0.01)

    def odd_light_on_insert_screen(self):
        with self.lock:
            self.serial += 1
            self.insert_screen(0.01)


# ---- A fake accessibility tree (v0.1): Pro-Q 4 windows backed by SimPT's band state ---------
class FakeEl:
    def __init__(self, world, kind, **kw):
        self.world = world
        self.gen = world.gen
        self.kind = kind
        self.kw = kw


class FakeAxWorld:
    """Pro Tools' AX tree as test 1 / round 20 saw it: windows "Plug-in: FabFilter Pro-Q 4" > header (Track
    Selector, Insert Position selector pop-ups) + group FXTDMEditView > "Band n Used / Gain / Frequency / Q /
    Slope" (values from SimPT). reopen() kills every element: ghost="zero" = old ones still read (0), as
    SoundFlow saw; ghost="error" = old ones answer with an error."""
    PARAMS = ("Used", "Enabled", "Frequency", "Gain", "Q", "Shape", "Slope", "Solo")

    def __init__(self, sim, windows=(("TR 1", "a"),), popups=True, group=True, stuck=False, ghost="error",
                 pids=(4242,), readable=True, name_key="AXTitle", unreadable=()):
        self.sim = sim
        self.windows = list(windows)
        self.popups = popups
        self.group = group
        self.stuck = stuck
        self.ghost = ghost
        self.pids = list(pids)
        self.readable = readable
        self.name_key = name_key
        self.unreadable = set(unreadable)   # (track, band) whose "Used" answers with an error
        self.gen = 0
        self.steps = []          # (track, name, action)
        self.finds = 0           # window lists read

    def api(self):
        return {"copy": self.copy, "perform": self.perform, "app": lambda pid: ("app", pid),
                "timeout": lambda el, s: 0, "pids": lambda: list(self.pids)}

    def reopen(self):
        self.gen += 1

    def win(self, track, letter):
        return FakeEl(self, "win", track=track, letter=letter)

    def value(self, el):
        track, band, name = el.kw["track"], el.kw["band"], el.kw["name"]
        s = self.sim.band(band, track)
        return {"Used": 1 if s["used"] else 0, "Enabled": 1 if s["en"] else 0, "Frequency": s["freq"],
                "Gain": s["gain"], "Q": s["q"], "Shape": s["shape"], "Slope": s["slope"],
                "Solo": 1 if s["solo"] else 0}[name]

    def copy(self, el, name, _none):
        if isinstance(el, tuple):
            if name == "AXWindows":
                if not self.readable or el[1] not in self.pids:
                    return (-25204, None)
                if called_from("find"):
                    self.finds += 1
                return (0, [FakeEl(self, "other", title="Edit: scratch")] +
                        [self.win(tr, le) for tr, le in self.windows])
            return (-25205, None)
        if el.gen != self.gen:
            if self.ghost == "zero" and name in ("AXValue", "AXTitle"):
                return (0, 0 if name == "AXValue" else "Plug-in: FabFilter Pro-Q 4")
            return (-25202, None)
        k, kw = el.kind, el.kw
        if k == "other":
            return (0, kw["title"]) if name == "AXTitle" else (-25205, None)
        if k == "win":
            if name == "AXTitle":
                return (0, "Plug-in: FabFilter Pro-Q 4")
            if name == "AXChildren":
                kids = [FakeEl(self, "hdr", track=kw["track"], letter=kw["letter"])]
                if self.group:
                    kids.append(FakeEl(self, "frame", track=kw["track"]))
                return (0, kids)
            return (-25205, None)
        if k == "hdr":
            if name == "AXChildren":
                if not self.popups:
                    return (0, [])
                return (0, [FakeEl(self, "pop", title="Track Selector", value=kw["track"]),
                            FakeEl(self, "pop", title="Insert Position selector", value=kw["letter"]),
                            FakeEl(self, "pop", title="Target button", value="1")])
            return (-25205, None)
        if k == "pop":
            if name == "AXTitle":
                return (0, kw["title"])
            if name == "AXValue":
                return (0, kw["value"])
            return (-25205, None)
        if k == "frame":
            if name == "AXChildren":
                return (0, [FakeEl(self, "view", track=kw["track"])])
            return (-25205, None)
        if k == "view":
            if name == self.name_key or (name == "AXTitle" and self.name_key == "AXTitle"):
                return (0, "FXTDMEditView")
            if name == "AXChildren":
                kids = [FakeEl(self, "param", track=kw["track"], band=0, name="Master Bypass")]
                for b in range(1, 25):
                    for pn in self.PARAMS:
                        kids.append(FakeEl(self, "param", track=kw["track"], band=b, name=pn))
                return (0, kids)
            return (-25205, None)
        if k == "param":
            if name == "AXTitle":
                return (0, "Master Bypass" if kw["band"] == 0 else "Band %d %s" % (kw["band"], kw["name"]))
            if name == "AXValue":
                if kw["name"] == "Used" and (kw["track"], kw["band"]) in self.unreadable:
                    return (-25212, None)
                return (0, 0 if kw["band"] == 0 else self.value(el))
            return (-25205, None)
        return (-25205, None)

    def perform(self, el, action):
        if isinstance(el, tuple) or el.gen != self.gen or el.kind != "param":
            return -25202
        self.steps.append((el.kw["track"], "Band %d %s" % (el.kw["band"], el.kw["name"]), action))
        if el.kw["name"] == "Used" and action == "AXIncrement" and not self.stuck:
            self.sim.band(el.kw["band"], el.kw["track"])["used"] = True
        if el.kw["name"] == "Enabled" and not getattr(self, "stuck_enabled", False):
            self.sim.band(el.kw["band"], el.kw["track"])["en"] = action == "AXIncrement"
        return 0


# ---- Part U: the App class on a simulated clock -------------------------------------------
class FakeClock:
    def __init__(self, t=100.0):
        self.t = t

    def __call__(self):
        return self.t


class SimOut:
    def __init__(self, rig):
        self.rig = rig

    def send_message(self, msg):
        self.rig.sent.append((self.rig.clock.t, list(msg)))
        self.rig.sim.receive(msg)


class Rig:
    def __init__(self, p, ax=None, **kw):
        self.p = p
        self.clock = FakeClock()
        self.tmp = tempfile.mkdtemp(prefix="fabq4_u_")
        self.out = io.StringIO()
        with contextlib.redirect_stdout(self.out):
            self.log = p.Log(os.path.join(self.tmp, "log.txt"), self.clock.t)
        self.sim = SimPT(self.clock, **kw)
        self.sent = []
        self.sender = p.Sender(SimOut(self))
        self.front_name = "Pro Tools"
        self.axw = FakeAxWorld(self.sim, **ax) if ax is not None else None
        self.app = p.App(self.sender, self.clock, self.log, front_app=lambda: self.front_name,
                         ax=p.Ax(self.axw.api()) if self.axw else None)
        self.refused = []
        self.max_progress = None
        self.progress_seen = False
        self.looks = None

    def run(self, seconds):
        end = self.clock.t + seconds
        with contextlib.redirect_stdout(self.out):
            while self.clock.t < end - 1e-9:
                self.clock.t = round(self.clock.t + 0.001, 6)
                t = self.clock.t
                for msg in self.sim.due(t):
                    if msg == PING:
                        self.sender.send(PING_REPLY)
                        self.app.handle((t, "ping"))
                    else:
                        self.app.handle((t, "midi", msg))
                self.app.tick(t)
                if int(round(t * 1000)) % 10 == 0:
                    self.looks = self.app.looks(t)
                    pr = self.looks[1][0][5]
                    if pr is not None:
                        self.progress_seen = True

    def do(self, ev):
        with contextlib.redirect_stdout(self.out):
            try:
                self.app.handle((self.clock.t,) + ev)
            except self.p.Refused as exc:      # the real worker logs these; here they fail U41
                self.refused.append(str(exc))

    def turn(self, knob, amount):
        self.do(("dial", knob - 1, "TURN", amount))

    def push(self, knob):
        self.do(("dial", knob - 1, "PUSH", True))
        self.do(("dial", knob - 1, "PUSH", False))

    def key(self, n):
        self.do(("key", n - 1, True))
        self.do(("key", n - 1, False))

    def hold(self, n, down):
        self.do(("key", n - 1, down))

    def alt_msgs(self, m=0):
        out = []
        zone = None
        for x in self.since(m):
            if x[:2] == [0xB0, 0x0F]:
                zone = x[2]
            elif x[:2] == [0xB0, 0x2F] and zone == 0x08:
                out.append(x[2])
        return out

    def f5_msgs(self, m=0):
        out = []
        zone = None
        for x in self.since(m):
            if x[:2] == [0xB0, 0x0F]:
                zone = x[2]
            elif x[:2] == [0xB0, 0x2F] and zone == 0x1B:
                out.append(x[2])
        return out

    def swipe(self, x, x2):
        self.do(("touch", "DRAG", {"x": x, "y": 50, "x_out": x2, "y_out": 50}))

    def status(self):
        return self.app.status(self.clock.t)

    def until(self, cond, max_s):
        end = self.clock.t + max_s
        while self.clock.t < end:
            if cond():
                return True
            self.run(0.01)
        return cond()

    def ready(self, max_s=2.0):
        return self.until(lambda: self.status()[0] == "ready", max_s)

    def fields(self):
        self.looks = self.app.looks(self.clock.t)
        return self.looks[1]

    def mark(self):
        return len(self.sent)

    def since(self, m):
        return [msg for _, msg in self.sent[m:]]

    def scroll_msgs(self, m=0):
        return [x for x in self.since(m) if x[0] == 0xB0 and x[1] == 0x4C]

    def knob_msgs(self, m=0):
        return [x for x in self.since(m) if x[0] == 0xB0 and 0x48 <= x[1] <= 0x4B]

    def ports_pressed(self, m=0):
        out = []
        zone = None
        for x in self.since(m):
            if x[:2] == [0xB0, 0x0F]:
                zone = x[2]
            elif x[:2] == [0xB0, 0x2F] and zone == 0x1C and x[2] & 0x40:
                out.append(x[2] & 0x0F)
        return out

    def logtext(self):
        with open(os.path.join(self.tmp, "log.txt"), encoding="utf-8") as f:
            return f.read()


def settings(p, **kw):
    old = {k: getattr(p, k) for k in kw}
    for k, v in kw.items():
        setattr(p, k, v)
    return old


def max_knob_step(rig):
    steps = [x[2] & 0x3F for x in rig.knob_msgs()]
    return max(steps) if steps else 0


def unit_checks(path):
    p = load(path, "u")
    defaults = {k: getattr(p, k) for k in ("SWIPE_IN_FROM_RIGHT", "SWIPE_IN_FROM_LEFT", "KNOB_FREQUENCY",
                                            "REQUIRE_PRO_TOOLS_FRONT", "LOST_AFTER_MS")}

    def reset():
        settings(p, **defaults)

    def started(**kw):
        r = Rig(p, **kw)
        ok = r.ready(2.0)
        return r, ok

    # U1 start-up: Insert screen -> exactly one INSERT/PARAM press -> band 1, values on the strip
    r, ok = started()
    check("U1 ready after start", ok, r.status())
    check("U1 one INSERT/PARAM press", r.ports_pressed() == [0], r.ports_pressed())
    f = r.fields()
    check("U1 Gain value", f[0][2] == "+9.22", f[0])
    check("U1 Frequency value", f[1][2] == "100", f[1])
    check("U1 Q value", f[2][2] == r.sim.q_text(1).split()[-1], (f[2], r.sim.q_text(1)))
    check("U1 Slope value", f[3][2] == "13 d", f[3])
    check("U1 titles", f[0][1] == "GAIN  band 1" and f[1][1] == "FREQ  band 1", (f[0][1], f[1][1]))
    check("U1 bottoms before the swap", f[0][3] == "On/Off: ...", f[0][3])
    r.run(1.6)
    f = r.fields()
    check("U1 switch states after the swap", [x[3] for x in f] == ["On/Off: Enbl", "Solo: Dsbl", "Shape: Bell",
                                                                    "Used: Used"], [x[3] for x in f])
    r.run(3.0)
    check("U1 still one press after 3 s", r.ports_pressed() == [0], r.ports_pressed())
    check("U1 no strip banner when ready", r.app.looks(r.clock.t)[0] is None)
    check("U1 log says READY", "READY: Band 1" in r.logtext())

    # U2 slow clicks: 2 units each, back exactly; the strip shows Pro Tools' value
    r, ok = started()
    m = r.mark()
    for _ in range(10):
        r.turn(1, 1)
        r.run(0.6)
    check("U2 slow +10 clicks = +20 units", r.sim.band(1)["gain"] == 490, r.sim.band(1)["gain"])
    check("U2 one 2-step message per click", r.knob_msgs(m) == [[0xB0, 0x48, 0x42]] * 10, r.knob_msgs(m)[:3])
    check("U2 strip shows Pro Tools' gain", r.fields()[0][2] == r.sim.gain_text(1).split()[-1],
          (r.fields()[0][2], r.sim.gain_text(1)))
    for _ in range(10):
        r.turn(1, -1)
        r.run(0.6)
    check("U2 back exactly", r.sim.band(1)["gain"] == 470, r.sim.band(1)["gain"])
    check("U2 strip back to +9.22", r.fields()[0][2] == "+9.22", r.fields()[0][2])

    # U3 a fast twist: first click slow, then fast; the same back returns exactly
    r, ok = started()
    for i in range(10):
        r.turn(2, 1)
        r.run(0.05)
    check("U3 fast Frequency +1 + 9 x 10 units", r.sim.band(1)["freq"] == 207 + 91, r.sim.band(1)["freq"])
    r.run(0.6)
    for i in range(10):
        r.turn(2, -1)
        r.run(0.05)
    check("U3 fast back exactly", r.sim.band(1)["freq"] == 207, r.sim.band(1)["freq"])
    # U39 a pause of 0.5 s makes the next click slow again
    r.run(0.5)
    r.turn(2, 1)
    r.run(0.2)
    check("U39 after a pause: slow again", r.sim.band(1)["freq"] == 208, r.sim.band(1)["freq"])

    # U4 summed clicks, split messages, cap
    r, ok = started()
    m = r.mark()
    r.turn(2, 3)
    r.run(0.2)
    check("U4 one report of 3 = fast 30 units", r.sim.band(1)["freq"] == 237, r.sim.band(1)["freq"])
    check("U4 split 20 + 10", r.knob_msgs(m) == [[0xB0, 0x49, 0x54], [0xB0, 0x49, 0x4A]], r.knob_msgs(m))
    m = r.mark()
    r.turn(4, -30)
    r.run(0.2)
    km = r.knob_msgs(m)
    check("U4 cap 120 units = 6 messages of 20", km == [[0xB0, 0x4B, 20]] * 6, km)
    check("U32 no knob message above 20 steps", max_knob_step(r) <= 20, max_knob_step(r))

    # U5 between slow and fast: 200 ms per click on Frequency = 4 units
    r, ok = started()
    r.turn(2, 1)
    r.run(0.2)
    r.turn(2, 1)
    r.run(0.2)
    check("U5 in between (200 ms) = 1 + 1 (v0.7 FREQUENCY_RAMP 4; 2 = 1 + 2, straight = 1 + 4)", r.sim.band(1)["freq"] == 209,
          r.sim.band(1)["freq"])

    # U6 invert
    settings(p, KNOB_FREQUENCY=("Frequency", 1, 10, True))
    r, ok = started()
    r.turn(2, 1)
    r.run(0.2)
    check("U6 invert: right turn lowers", r.sim.band(1)["freq"] == 206, r.sim.band(1)["freq"])
    reset()

    # U7 / U8 next and previous band: ONE message of 30 each way
    r, ok = started()
    m = r.mark()
    r.key(2)
    ok = r.ready(0.4)
    check("U7 next band ready within 0.4 s", ok, r.status())
    check("U7 one message of 30", r.scroll_msgs(m) == [[0xB0, 0x4C, 0x5E]], r.scroll_msgs(m))
    check("U7 page 3, title band 2", r.sim.page == 3 and r.fields()[0][1] == "GAIN  band 2", (r.sim.page, r.fields()[0]))
    check("U7 band 2 values", r.fields()[0][2] == r.sim.gain_text(2).split()[-1], r.fields()[0])
    check("U28 a short band change shows no progress bar", not r.progress_seen)
    m = r.mark()
    r.key(1)
    r.ready(0.4)
    check("U8 previous band: one message of 30 back", r.scroll_msgs(m) == [[0xB0, 0x4C, 0x1E]], r.scroll_msgs(m))
    check("U8 page 1", r.sim.page == 1)
    m = r.mark()
    r.key(1)
    r.run(0.3)
    check("U15 previous at band 1 sends nothing", r.scroll_msgs(m) == [], r.scroll_msgs(m))

    # U9 band 24 -> Band 1 key
    r, ok = started()
    r.sim.set_page(47)
    r.run(0.2)
    r.ready(1.0)
    check("U9 on band 24", r.fields()[0][1] == "GAIN  band 24", r.fields()[0])
    m = r.mark()
    r.key(2)
    r.run(0.3)
    check("U14 next at band 24 sends nothing", r.scroll_msgs(m) == [], r.scroll_msgs(m))
    t0 = r.clock.t
    r.key(3)
    ok = r.until(lambda: r.sim.page == 1 and r.status()[0] == "ready", 3.0)
    took = r.clock.t - t0
    check("U9 band 24 -> 1 reached", ok, (r.sim.page, r.status()))
    check("U9 within 1.0 s", took < 1.0, took)
    check("U9 no lost message", r.sim.lost == 0 and r.app.counts["lost page messages"] == 0, r.sim.lost)
    check("U9 at most 16 messages", len(r.scroll_msgs(m)) <= 16, len(r.scroll_msgs(m)))

    # U10 rapid Next presses: 8 presses 100 ms apart -> band 9, nothing lost (the run limit is planned for)
    r, ok = started()
    for _ in range(8):
        r.key(2)
        r.run(0.1)
    ok = r.until(lambda: r.status()[0] == "ready", 3.0)
    check("U10 8 x next -> page 17", ok and r.sim.page == 17, (r.sim.page, r.status()))
    check("U10 no lost message", r.sim.lost == 0 and r.app.counts["lost page messages"] == 0,
          (r.sim.lost, r.app.travels))
    check("U10 knobs never on an even page", r.sim.knob_on_even == 0)

    # U11 a lost page message is seen and made good
    r, ok = started(drop={2})
    r.key(2)
    r.run(0.05)
    r.key(2)
    ok = r.until(lambda: r.status()[0] == "ready", 3.0)
    check("U11 lost message: still page 5", ok and r.sim.page == 5, (r.sim.page, r.status(), list(r.app.travels)))
    check("U11 the loss was counted", r.app.counts["lost page messages"] == 1, r.app.counts)

    # U12 a message that moves 1 page instead of 2 (even page) is finished to the band page
    r, ok = started(partial={1: 1})
    r.key(2)
    ok = r.until(lambda: r.status()[0] == "ready", 2.0)
    check("U12 partial move finished on page 3", ok and r.sim.page == 3, (r.sim.page, r.sim.pages_seen))

    # U13 idle on an even page -> back to the band page
    r, ok = started()
    r.sim.set_page(4)
    r.run(0.03)
    ok = r.until(lambda: r.status()[0] == "ready", 2.0)
    check("U13 page 4 corrected to page 3", ok and r.sim.page == 3, (r.sim.page, r.status()))
    check("U13 log names the correction", "not a band page" in r.logtext())

    # U16 window switch TR 1 -> TR 2: Insert mode, ONE press, band 1 of TR 2
    r, ok = started()
    r.key(2)
    r.ready(0.5)
    r.sim.switch_window("TR 2", ins=2)
    r.run(0.05)
    check("U16 busy right after the switch", r.status()[0] != "ready", r.status())
    ok = r.ready(2.0)
    check("U16 ready again", ok, r.status())
    check("U16 two presses in all (start + switch)", r.ports_pressed() == [0, 0], r.ports_pressed())
    check("U16 band 1 of TR 2", r.sim.page == 1 and r.app.hui.plugin.endswith("(Ins 2)"), (r.sim.page, r.app.hui.plugin))
    r.run(3.0)
    check("U16 no further press", r.ports_pressed() == [0, 0], r.ports_pressed())
    r.sim.switch_window("TR 1")
    r.run(0.05)
    r.ready(2.0)
    check("U16 and back to TR 1 (3 presses)", r.ports_pressed() == [0, 0, 0] and r.status()[0] == "ready",
          (r.ports_pressed(), r.status()))

    # U17 a press that does not take: red, NO second press by itself; Fab Q4 presses once
    r = Rig(p, press_ignored=1)
    r.run(2.0)
    check("U17 red after the press failed", r.status()[:2] == ("red", "Not in Parameter mode"), r.status())
    r.run(3.0)
    check("U17 still exactly one press", r.ports_pressed() == [0], r.ports_pressed())
    check("U17 strip shows the banner (rev 28: calm, CALM line 281)", r.app.looks(r.clock.t)[0] == (
        "Not in Parameter mode", "Press Fab Q4", "calm"), r.app.looks(r.clock.t)[0])
    r.key(8)
    ok = r.ready(1.0)
    check("U17 Fab Q4 -> one press -> ready", ok and r.ports_pressed() == [0, 0], (r.ports_pressed(), r.status()))

    # U18 Fab Q4 in Parameter mode: no INSERT/PARAM (toggle)
    r, ok = started()
    m = r.mark()
    r.key(8)
    r.run(1.0)
    check("U18 Fab Q4 in Parameter mode sends nothing", r.since(m) == [] or all(x == PING_REPLY for x in r.since(m)),
          r.since(m))
    check("U18 still ready", r.status()[0] == "ready", r.status())

    # U19 no plug-in window: red, no press; a Pro-Q 4 window -> one press -> ready
    r = Rig(p, front=None)
    r.run(3.0)
    check("U19 red: No Pro-Q 4 in front", r.status()[:2] == ("red", "No Pro-Q 4 in front"), r.status())
    check("U19 no press", r.ports_pressed() == [], r.ports_pressed())
    r.sim.switch_window("TR 1")
    ok = r.ready(2.0)
    check("U19 window -> one press -> ready", ok and r.ports_pressed() == [0], (r.ports_pressed(), r.status()))

    # U20 another plug-in: red, knobs / keys / presses send nothing
    r, ok = started()
    r.sim.switch_window("TR 3", "FabFilter Pro-C 2", 2)
    r.run(1.0)
    check("U20 red: No Pro-Q 4 in front", r.status()[:2] == ("red", "No Pro-Q 4 in front"), r.status())
    check("U20 the plug-in name is shown", "Pro-C 2" in r.status()[2], r.status())
    m = r.mark()
    r.turn(1, 1)
    r.key(2)
    r.push(1)
    r.swipe(782, 720)
    r.run(0.5)
    check("U20 nothing sent for knob / key / press / swipe", r.since(m) == [] or all(
        x == PING_REPLY for x in r.since(m)), r.since(m))
    r.sim.switch_window("TR 1")
    check("U20 back to a Pro-Q 4 -> ready", r.ready(2.0), r.status())

    # U21 dialog / U22 texts
    r, ok = started()
    r.sim.dialog(True)
    r.run(0.2)
    check("U21 red: Pro Tools dialog", r.status()[:2] == ("red", "Pro Tools dialog"), r.status())
    m = r.mark()
    r.turn(1, 1)
    r.run(0.2)
    check("U21 knob sends nothing during a dialog", r.knob_msgs(m) == [])
    r.sim.dialog(False)
    check("U21 ready after the dialog", r.ready(1.0), r.status())
    r = Rig(p, silent=True)
    r.sim.at(0.01, [[0xB0, 0x0C, 0x1C], [0xB0, 0x2C, 0x00]])
    r.sim.text("HUI must be MIDI Controller #1", "to assign/edit inserts.")
    r.run(1.5)
    check("U22 red: Restart Pro Tools", r.status()[:2] == ("red", "Restart Pro Tools"), r.status())
    check("U22 no press", r.ports_pressed() == [])
    r.sim.text("Session loading, please wait..", "")
    r.run(0.3)
    check("U22 red: Session loading", r.status()[:2] == ("red", "Session loading"), r.status())

    # U23 pings stop
    r, ok = started()
    r.sim.pinging = False
    r.run(3.2)
    check("U23 red: not connected", r.status()[:2] == ("red", "Pro Tools not connected"), r.status())
    m = r.mark()
    r.turn(1, 1)
    r.key(2)
    r.run(0.2)
    check("U23 nothing sent", r.since(m) == [], r.since(m))

    # U24 knob presses: SELECT 1 / 3 / 4, knob 4 nothing, never SELECT 2
    r, ok = started()
    r.run(1.5)
    m = r.mark()
    r.push(1)
    r.run(0.1)
    r.push(2)
    r.push(3)
    r.push(4)
    r.run(0.3)
    check("U24 ports 2, 4, 5", r.ports_pressed(m) == [2, 4, 5], r.ports_pressed(m))
    check("U41 nothing refused by the allow list", r.refused == [], r.refused)
    s = r.sim.band(1)
    check("U24 Pro Tools: off, solo, next shape", (s["en"], s["solo"], s["shape"], s["used"]) == (False, True, 1, True), s)
    f = r.fields()
    check("U34 strip shows the new switch states", [x[3] for x in f[:3]] == ["On/Off: Dsbl", "Solo: Solo", "Shape: LoSh"],
          [x[3] for x in f])
    r.key(2)
    r.push(1)
    r.run(0.4)
    check("U24 press during a band change sends nothing", r.ports_pressed(m) == [2, 4, 5], r.ports_pressed(m))

    # U25 swipes from the borders only
    r, ok = started()
    r.swipe(782, 720)
    r.ready(0.5)
    check("U25 in from the right = next", r.sim.page == 3, r.sim.page)
    m = r.mark()
    for x, x2 in ((300, 400), (500, 420), (700, 780), (100, 30)):
        r.swipe(x, x2)
        r.run(0.3)
    check("U25 swipes that do not start at a border send nothing", r.scroll_msgs(m) == [] and r.sim.page == 3,
          (r.scroll_msgs(m), r.sim.page))
    r.swipe(22, 100)
    r.ready(0.5)
    check("U25 in from the left = previous", r.sim.page == 1, r.sim.page)
    m = r.mark()
    r.swipe(400, 300)
    r.swipe(770, 799)
    r.swipe(10, 5)
    r.do(("touch", "SHORT", {"x": 790, "y": 50}))
    r.do(("touch", "LONG", {"x": 10, "y": 50}))
    r.run(0.4)
    check("U25 middle / wrong-way swipes and taps send nothing", r.scroll_msgs(m) == [] and r.ports_pressed(m) == [],
          r.since(m))
    settings(p, SWIPE_IN_FROM_RIGHT="previous band", SWIPE_IN_FROM_LEFT="next band")
    r.swipe(22, 100)
    r.ready(0.5)
    check("U25 flipped: in from the left = next", r.sim.page == 3, r.sim.page)
    reset()

    # U26 the allow list
    class Dummy:
        def send_message(self, msg):
            pass
    snd = p.Sender(Dummy())
    bad = [[[0xB0, 0x0F, 0x1C], [0xB0, 0x2F, 0x43]], [[0xB0, 0x0F, 0x0E], [0xB0, 0x2F, 0x44]],
           [[0xB0, 0x0F, 0x1C], [0xB0, 0x2F, 0x46]], [[0xB0, 0x4C, 0x40]], [[0xB0, 0x48, 0x00]],
           [[0x90, 0x3C, 0x7F]], [[0xB0, 0x4D, 0x41]], [[0xB0, 0x0F, 0x1C], [0xB0, 0x2F, 0x13]]]
    refused = 0
    for seq in bad:
        try:
            for msg in seq:
                snd.send(msg)
        except p.Refused:
            refused += 1
    check("U26 refused: SELECT 2, other zones, bypass, size 0, notes, other pots", refused == len(bad), refused)
    try:
        for msg in ([0xB0, 0x48, 0x41], [0xB0, 0x4B, 0x14], [0xB0, 0x4C, 0x7F], [0xB0, 0x4C, 0x3F], PING_REPLY,
                    [0xB0, 0x0F, 0x1C], [0xB0, 0x2F, 0x40], [0xB0, 0x2F, 0x00], [0xB0, 0x2F, 0x45]):
            snd.send(msg)
        allowed = True
    except p.Refused as exc:
        allowed = str(exc)
    check("U26 allowed: knobs, pages, ping answer, INSERT/PARAM, SELECT 4", allowed is True, allowed)

    # U27 REQUIRE_PRO_TOOLS_FRONT
    settings(p, REQUIRE_PRO_TOOLS_FRONT=True)
    r, ok = started()
    r.front_name = "Finder"
    r.run(0.3)
    m = r.mark()
    r.turn(1, 1)
    r.key(2)
    r.run(0.3)
    check("U27 Finder in front: nothing sent", r.knob_msgs(m) == [] and r.scroll_msgs(m) == [], r.since(m))
    check("U27 log says why", "not the front app" in r.logtext())
    r.front_name = "Pro Tools"
    r.run(0.3)
    r.turn(1, 1)
    r.run(0.2)
    check("U27 Pro Tools in front: knob works", len(r.knob_msgs(m)) == 1, r.knob_msgs(m))
    reset()

    # U28-U30 a slow Pro Tools: progress bar, knobs ignored, keys extend the target
    settings(p, LOST_AFTER_MS=1500)
    r, ok = started(display_ms=900)
    m = r.mark()
    r.key(2)
    r.run(0.3)
    r.turn(1, 1)
    r.key(2)
    r.run(0.1)
    r.key(2)
    for _ in range(5):
        r.key(2)
        r.run(0.05)
    ok = r.until(lambda: r.status()[0] == "ready", 8.0)
    check("U30 keys during a band change extend it (8 x next -> page 17)", ok and r.sim.page == 17,
          (r.sim.page, r.status()))
    check("U29 knob turn during the band change ignored", r.knob_msgs(m) == [] and
          r.app.counts["ignored knob turn"] == 1, (r.knob_msgs(m), r.app.counts))
    check("U28 long band change showed the progress bar", r.progress_seen)
    check("U28 no bar once ready", r.fields()[0][5] is None)
    reset()

    # U31 window switch in the middle of a band change
    settings(p, LOST_AFTER_MS=1500)
    r, ok = started(display_ms=400)
    r.key(2)
    r.key(2)
    r.run(0.1)
    r.sim.switch_window("TR 2", ins=2)
    ok = r.ready(3.0)
    check("U31 band change stopped, Parameter mode again, page 1", ok and r.sim.page == 1, (r.sim.page, r.status()))
    check("U31 log: stopped", "left Parameter mode" in r.logtext())
    reset()

    # U35 blinking insert name: still one press
    r = Rig(p, blink=True)
    r.run(0.25)
    ok = r.ready(3.0)
    r.run(2.0)
    check("U35 blinking Insert screen: one press, ready", ok and r.ports_pressed() == [0], r.ports_pressed())

    # U36 an Insert screen while the light is ON: red, no press by itself; Fab Q4 sorts it out
    r, ok = started()
    r.sim.odd_light_on_insert_screen()
    r.run(1.0)
    check("U36 red: Insert screen, light ON", r.status()[:2] == ("red", "Insert screen, light ON"), r.status())
    check("U36 no press by itself", r.ports_pressed() == [0], r.ports_pressed())

    # U37 pings, but Pro Tools cannot hear the app (v0.5.2: a starting Pro Tools pings with nothing else for 5-17 s -
    # busy "Pro Tools is starting" first, the red hint only after HINT_AFTER_PINGS pings)
    r = Rig(p, silent=True)
    r.run(5.5)
    check("U37 5 pings only: busy, Pro Tools starting (no red hint yet)", r.status() ==
          ("busy", "Waiting for Pro Tools", "Pro Tools is starting (pings only so far)"), r.status())
    r.run(p.HINT_AFTER_PINGS - 4.0)
    check("U37 red: cannot hear the app", r.status()[:2] == ("red", "Pro Tools cannot hear the app"), r.status())
    # U37c (v0.5.3) the app started while Pro Tools already ran: light ON but an empty display (round 36, 21:17) -
    # Fab Q4 cannot help (a toggle): red "Restart Pro Tools", nothing pressed
    r = Rig(p, silent=True)
    r.sim.at(0.01, r.sim.light_msgs(True))
    r.run(1.0)
    check("U37c first: busy waiting for the page number", r.status()[:2] == ("busy", "Waiting for the page number"),
          r.status())
    r.run(2.5)
    check("U37c light ON + empty display: red 'Restart Pro Tools'", r.status() == (
        "red", "Restart Pro Tools", "Pro Tools was running before the app - quit it, start it again") and
        r.ports_pressed() == [], (r.status(), r.ports_pressed()))

    # U38 every page message lost: the band change stops, red; Fab Q4 clears it
    r, ok = started(drop_all=True)
    r.key(2)
    r.run(5.0)
    check("U38 red: band change stopped", r.status()[:2] == ("red", "Band change stopped"), r.status())
    check("U38 3 messages tried", len(r.scroll_msgs()) == 3, r.scroll_msgs())
    m = r.mark()
    r.turn(1, 1)
    r.run(0.2)
    check("U38 knobs ignored while red", r.knob_msgs(m) == [])
    r.key(8)
    check("U38 Fab Q4 clears it (page 1 is a band page)", r.ready(0.5), r.status())

    # U40 a stricter Pro Tools (1 message per run, no new run on a direction change): the pause makes it good
    r, ok = started(run_cap=1, dir_resets=False, big_free=False)
    r.key(2)
    r.run(0.1)
    r.key(2)
    ok = r.until(lambda: r.status()[0] == "ready", 6.0)
    check("U40 strict Pro Tools: still reaches band 3 (page 5)", ok and r.sim.page == 5,
          (r.sim.page, r.status(), list(r.app.travels)))
    check("U40 it paused (|) after a lost message", " | " in r.app.travels[-1], list(r.app.travels))

    # U42 Pro Tools gone and back (restart): the old display / light are forgotten; one press; ready
    r, ok = started()
    r.key(2)
    r.ready(0.5)
    r.sim.pinging = False
    r.run(3.5)
    with r.sim.lock:
        r.sim.param = False
        r.sim.front = ("TR 1", "FabFilter Pro-Q 4", 1)
        r.sim.pinging = True
        r.sim.next_ping = r.clock.t + 0.01
    r.run(0.05)
    check("U42 back after a restart: not ready on the old state", r.status()[0] != "ready", r.status())
    check("U42 log: starting fresh", "starting fresh" in r.logtext())
    r.sim.at(0.2, r.sim.light_msgs(False))
    r.sim.insert_screen(0.2)
    ok = r.ready(2.0)
    check("U42 the new Insert screen -> one more press -> band 1", ok and r.ports_pressed() == [0, 0] and r.sim.page == 1,
          (r.ports_pressed(), r.sim.page, r.status()))

    # U33 settings check
    check("U33 defaults pass", p.settings_problems() == [], p.settings_problems())
    for name, value in (("KNOB_GAIN", ("Gain", 9, 2, False)), ("SWIPE_IN_FROM_RIGHT", "next"),
                        ("KEY_ACTIONS", {9: "band 1"}), ("KNOB_PRESSES", {2: "used"}),
                        ("FAST_CLICK_MS", 500), ("MAX_STEPS_PER_MESSAGE", 64)):
        old = settings(p, **{name: value})
        check("U33 %s refused" % name, p.settings_problems() != [], value)
        settings(p, **old)


# ---- Part U, v0.1: Fine key + ALT/FINE, AX bands in use, New Band ----------------------------
def unit_checks_v01(path):
    p = load(path, "v")
    # v0.4 ships F5 / ALT/FINE OFF (lines 38-39); these v0.1-v0.3 scenarios test that code with both switched ON
    p.FINE_SENDS_ALT_FINE = True
    p.FINE_PRESSES_F5 = True

    def make(used=None, ax=None, tracks=("TR 1",), **kw):
        r = Rig(p, ax=ax, **kw)
        if used is not None:
            for tr in tracks:
                for b in range(1, 25):
                    r.sim.band(b, tr)["used"] = b in (used[tr] if isinstance(used, dict) else used)
        return r

    def go(r, max_s=2.0):
        return r.ready(max_s)

    # U43 Fine held: ALT/FINE down, 1 unit per click even when fast; let go: ALT/FINE up, fast again
    r = make()
    go(r)
    r.run(0.2)
    m = r.mark()
    r.hold(5, True)
    check("U43 ALT/FINE down on Fine", r.alt_msgs(m) == [0x44] and r.sim.alt is True, (r.alt_msgs(m), r.sim.alt))
    f0 = r.sim.band(1)["freq"]
    for _ in range(6):
        r.turn(2, 1)
        r.run(0.05)
    r.turn(2, 3)
    r.run(0.2)
    check("U43 Fine: 1 unit per click at any speed", r.sim.band(1)["freq"] == f0 + 9 and
          all(x[2] & 0x3F <= 3 for x in r.knob_msgs(m)), (r.sim.band(1)["freq"] - f0, r.knob_msgs(m)))
    looks = r.app.looks(r.clock.t)[2][4]
    check("U43 Fine key drawn held (F5 + ALT/FINE)", looks == ("Fine", "F5+ALT", "down"), looks)
    r.hold(5, False)
    check("U43 ALT/FINE up on let go", r.alt_msgs(m) == [0x44, 0x04] and r.sim.alt is False, r.alt_msgs(m))
    check("U43 Fine key drawn normal again", r.app.looks(r.clock.t)[2][4] == ("Fine", "hold", "key"),
          r.app.looks(r.clock.t)[2][4])
    f1 = r.sim.band(1)["freq"]
    for _ in range(3):
        r.turn(2, 1)
        r.run(0.05)
    check("U43 without Fine fast clicks are big again", r.sim.band(1)["freq"] - f1 > 3, r.sim.band(1)["freq"] - f1)
    log = r.logtext()
    check("U43 log lines", "FINE on: 1 unit per click" in log and "HUI ALT/FINE held (Fine)" in log and
          "HUI F5 pressed (Fine): plug-in knobs in fixed mode" in log and
          "FINE off + HUI ALT/FINE let go + HUI F5 pressed again (velocity mode)" in log and
          " FINE + F5 + ALT/FINE -> +1 units" in log, log[-700:])
    check("U43 no other zone-08 switch (undo / save) ever", r.sim.other_keys == [], r.sim.other_keys)
    check("U43 no other function key (F1-F4, F6-F8) ever", r.sim.other_fkeys == [], r.sim.other_fkeys)
    check("U43 nothing refused", r.refused == [], r.refused)

    # U44 Pro Tools' ALT/FINE finer than a unit (factor 0.1): 10 Fine clicks = 1 unit; the log's TWIST line says so
    r = make(ax={}, fine_factor=0.1)
    go(r)
    r.run(0.3)
    f0 = r.sim.band(1)["freq"]
    r.hold(5, True)
    for _ in range(10):
        r.turn(2, 1)
        r.run(0.5)
    r.hold(5, False)
    r.run(0.2)
    check("U44 Pro Tools moved 1 unit for 10 Fine clicks", abs(r.sim.band(1)["freq"] - f0 - 1.0) < 1e-6,
          r.sim.band(1)["freq"] - f0)
    log = r.logtext()
    check("U44 one TWIST line for the whole Fine hold", log.count("TWIST knob 2 Frequency band 1: +10 clicks in 10 "
          "reports, +10 units sent (FINE + F5 fixed + ALT/FINE held) - AX 207 -> 208 (+1 units)") == 1,
          [l for l in log.splitlines() if "TWIST" in l])
    m = r.mark()
    for _ in range(4):
        r.turn(2, 1)
        r.run(0.6)
    r.run(1.2)
    log = r.logtext()
    check("U44 slow clicks without Fine: one TWIST line, 4 units", "TWIST knob 2 Frequency band 1: +4 clicks in 4 reports, "
          "+4 units sent - AX 208 -> 212 (+4 units)" in log, [l for l in log.splitlines() if "TWIST" in l])

    # U45 while ALT/FINE is held: band keys, swipes, knob presses, Fab Q4 send nothing
    r = make()
    go(r)
    r.run(1.5)
    r.hold(5, True)
    m = r.mark()
    r.key(2)
    r.swipe(782, 720)
    r.push(1)
    r.key(8)
    r.run(0.5)
    sent = [x for x in r.since(m) if x != PING_REPLY]
    check("U45 nothing sent while ALT/FINE is held", sent == [] and r.sim.page == 1, sent)
    check("U45 log says let go of Fine", r.logtext().count("let go of Fine first") >= 4, r.logtext()[-500:])
    r.hold(5, False)
    r.key(2)
    r.ready(1.0)
    check("U45 after letting go the band key works", r.sim.page == 3, r.sim.page)

    # U46 FINE_SENDS_ALT_FINE = False and FINE_PRESSES_F5 = False: no zone-08 / 1b message at all, still 1 unit per
    # click, band keys work
    old = settings(p, FINE_SENDS_ALT_FINE=False, FINE_PRESSES_F5=False)
    r = make()
    go(r)
    m = r.mark()
    r.hold(5, True)
    for _ in range(5):
        r.turn(1, 1)
        r.run(0.05)
    r.key(2)
    r.ready(1.0)
    r.hold(5, False)
    check("U46 no ALT/FINE sent", r.alt_msgs(m) == [] and r.sim.alt_log == [], r.alt_msgs(m))
    check("U46 no F5 sent", r.f5_msgs(m) == [] and r.sim.f5_log == [], r.f5_msgs(m))
    check("U46 1 unit per click", all(x[2] == 0x41 for x in r.knob_msgs(m)), r.knob_msgs(m))
    check("U46 band key works while Fine is held (no ALT/FINE)", r.sim.page == 3, r.sim.page)
    settings(p, **old)

    # U47 the allow list: zone 08 port 4 only
    class Dummy:
        def send_message(self, msg):
            pass
    bad = 0
    for seq in ([[0xB0, 0x0F, 0x08], [0xB0, 0x2F, 0x43]], [[0xB0, 0x0F, 0x08], [0xB0, 0x2F, 0x47]],
                [[0xB0, 0x0F, 0x08], [0xB0, 0x2F, 0x40]], [[0xB0, 0x0F, 0x08], [0xB0, 0x2F, 0x45]],
                [[0xB0, 0x0F, 0x08], [0xB0, 0x2F, 0x42]], [[0xB0, 0x0F, 0x09], [0xB0, 0x2F, 0x44]]):
        snd = p.Sender(Dummy())
        try:
            for msg in seq:
                snd.send(msg)
        except p.Refused:
            bad += 1
    check("U47 refused: undo, save, ctrl, option, edit mode, zone 09", bad == 6, bad)
    snd = p.Sender(Dummy())
    try:
        for msg in ([0xB0, 0x0F, 0x08], [0xB0, 0x2F, 0x44], [0xB0, 0x0F, 0x08], [0xB0, 0x2F, 0x04]):
            snd.send(msg)
        ok = True
    except p.Refused as exc:
        ok = str(exc)
    check("U47 allowed: ALT/FINE on / off", ok is True, ok)

    # U48 release at quit
    r = make()
    go(r)
    m = r.mark()
    with contextlib.redirect_stdout(r.out):
        r.app.release_fine(r.clock.t)
    check("U48 nothing to let go when Fine is not held", r.alt_msgs(m) == [], r.alt_msgs(m))
    r.hold(5, True)
    with contextlib.redirect_stdout(r.out):
        r.app.release_fine(r.clock.t)
    check("U48 quit lets go of ALT/FINE", r.alt_msgs(m) == [0x44, 0x04] and r.sim.alt is False, r.alt_msgs(m))
    check("U48 quit presses F5 again (velocity mode)", r.f5_msgs(m) == [0x44, 0x04, 0x44, 0x04] and r.sim.fixed is False
          and r.app.f5_on is False and "HUI F5 pressed again (quit)" in r.logtext(), (r.f5_msgs(m), r.sim.fixed))

    # U49 AX: band keys skip unused bands (in use 1, 3, 6); previous at the lowest band in use does nothing
    r = make(used=[1, 3, 6], ax={})
    go(r)
    trail = []
    for k in (2, 2, 1, 1):
        r.key(k)
        r.ready(2.0)
        r.run(0.1)
        trail.append(r.sim.page)
    check("U49 1 -> 3 -> 6 -> 3 -> 1", trail == [5, 11, 5, 1], trail)
    m = r.mark()
    r.key(1)
    r.run(0.3)
    check("U49 previous at the lowest band in use: nothing", r.scroll_msgs(m) == [] and
          "band 1 is the lowest band in use - nothing to do (in use: 1, 3, 6)" in r.logtext(), r.scroll_msgs(m))
    check("U49 no AX step (only reads)", r.axw.steps == [], r.axw.steps)
    check("U49 log: window found + bands in use", "AX: the console's Pro-Q 4 = window of TR 1, insert a" in r.logtext()
          and "AX: bands in use: 1, 3, 6" in r.logtext(), r.logtext()[-800:])

    # U50 New Band: on band 3 of 1-3, next band = band 4 switched on through AX, the knobs on it
    r = make(used=[1, 2, 3], ax={})
    go(r)
    r.key(2)
    r.ready(1.0)
    r.key(2)
    r.ready(1.0)
    m = r.mark()
    r.swipe(782, 720)
    r.ready(2.0)
    r.run(0.1)
    check("U50 band 4 switched on through AX (one step)", r.axw.steps == [("TR 1", "Band 4 Used", "AXIncrement")],
          r.axw.steps)
    check("U50 band 4 in use in Pro-Q 4, console on its page", r.sim.band(4)["used"] and r.sim.page == 7,
          (r.sim.band(4)["used"], r.sim.page))
    check("U50 log", "NEW BAND (swipe in from the right border): band 4 switched on in Pro-Q 4 (in use before: 1, 2, 3)"
          in r.logtext() and "band 4 reads Used 1 - going there" in r.logtext(), r.logtext()[-600:])
    f = r.fields()
    check("U50 strip: band 4, not unused", f[0][1] == "GAIN  band 4", f[0][1])
    r.turn(1, 1)
    r.run(0.3)
    check("U50 the knobs move band 4", r.sim.band(4)["gain"] == 402, r.sim.band(4)["gain"])
    r.key(2)
    r.ready(2.0)
    check("U50 Band > adds band 5 the same way", r.sim.page == 9 and r.sim.band(5)["used"], r.sim.page)

    # U51 'after highest': in use 1 and 5 -> from band 5 the new band is 6, not 2; unreadable Used = in use
    r = make(used=[1, 5], ax={})
    go(r)
    r.key(2)
    r.ready(2.0)
    check("U51 1 -> 5 (2-4 unused)", r.sim.page == 9, r.sim.page)
    r.key(2)
    r.ready(2.0)
    check("U51 new band 6, not 2", r.sim.page == 11 and r.sim.band(6)["used"] and not r.sim.band(2)["used"],
          (r.sim.page, r.axw.steps))
    r = make(used=[1, 2, 3], ax={"unreadable": [("TR 1", 4)]})
    go(r)
    r.key(2)
    r.ready(1.0)
    r.key(2)
    r.ready(1.0)
    r.key(2)
    r.ready(2.0)
    check("U51 an unreadable band counts as in use (3 -> 4, nothing added)", r.sim.page == 7 and r.axw.steps == [],
          (r.sim.page, r.axw.steps))
    r.key(2)
    r.ready(2.0)
    check("U51 ... and is never taken for a new one (4 -> new 5)", r.sim.page == 9 and
          r.axw.steps == [("TR 1", "Band 5 Used", "AXIncrement")], (r.sim.page, r.axw.steps))

    # U52 all 24 in use: next at band 24 adds nothing
    r = make(used=list(range(1, 25)), ax={})
    go(r)
    r.key(3)
    r.sim.set_page(47)
    r.run(0.1)
    r.ready(2.0)
    m = r.mark()
    r.key(2)
    r.run(0.4)
    check("U52 all in use: nothing added, nothing sent", r.axw.steps == [] and r.scroll_msgs(m) == [] and
          "all 24 bands are in use" in r.logtext(), r.axw.steps)

    # U53 Used does not switch on: "did NOT add", knobs stay, busy meanwhile (turns ignored)
    r = make(used=[1], ax={"stuck": True})
    go(r)
    m = r.mark()
    r.key(2)
    r.run(0.1)
    check("U53 busy while waiting for Used", r.status()[:2] == ("busy", "New Band"), r.status())
    r.turn(1, 1)
    r.run(0.6)
    check("U53 knob ignored while adding", r.knob_msgs(m) == [], r.knob_msgs(m))
    check("U53 did NOT add, no page message, ready on band 1", "did NOT add band 2" in r.logtext() and
          r.scroll_msgs(m) == [] and r.status()[0] == "ready" and r.sim.page == 1, (r.status(), r.scroll_msgs(m)))

    # U54 band 1 unused is marked on the strip; rev 26 (v0.9.7, user 2026-12-14): the Band 1 key ADDS band 1 when it
    # is unused (as the Bands picker; v0.9.6 went to the first band in use, band 3); then previous = nothing
    r = make(used=[3, 4], ax={})
    go(r)
    r.run(0.1)
    f = r.fields()
    check("U54 strip marks an unused band", f[0][1] == "GAIN  band 1 (unused)", f[0][1])
    m = r.mark()
    r.key(3)
    r.ready(2.0)
    r.run(0.3)
    check("U54 Band 1 key, band 1 unused: band 1 added (Used 1), the knobs stay on page 1, no page message",
          r.sim.page == 1 and r.sim.band(1)["used"] and r.scroll_msgs(m) == [] and
          "band 1 is not in use - adding it (in use: 3, 4)" in r.logtext() and
          "NEW BAND (key 3): band 1 switched on in Pro-Q 4 (in use before: 3, 4)" in r.logtext(),
          (r.sim.page, r.sim.band(1)["used"], r.logtext()[-500:]))
    check("U54 no mark on a band in use", r.fields()[0][1] == "GAIN  band 1", r.fields()[0][1])
    r.key(1)
    r.run(0.3)
    check("U54 previous from the lowest band in use: nothing", r.sim.page == 1, r.sim.page)

    # U55 AX finds no Pro-Q 4 window / no list / Pro Tools unreadable -> v0 bands (every band, nothing added)
    for name, ax in (("no window", {"windows": ()}), ("no parameter list", {"group": False}),
                     ("Pro Tools unreadable", {"readable": False}), ("no Pro Tools pid", {"pids": ()})):
        r = make(used=[1], ax=ax)
        go(r)
        r.key(2)
        r.ready(1.0)
        check("U55 %s: v0 next band (2), nothing added" % name, r.sim.page == 3 and r.axw.steps == [] and
              "the band keys step through every band (as in v0)" in r.logtext(), (r.sim.page, r.logtext()[-300:]))

    # U56 two Pro-Q 4 windows (TR 1 a, TR 2 a): the console's one is found by the Insert screen's track name
    used = {"TR 1": [1, 2, 3], "TR 2": [1, 4]}
    r = make(used=used, tracks=("TR 1", "TR 2"), ax={"windows": (("TR 1", "a"), ("TR 2", "a"))})
    go(r)
    r.key(2)
    r.ready(1.0)
    check("U56 TR 1: 1 -> 2", r.sim.page == 3, r.sim.page)
    r.sim.switch_window("TR 2")
    r.run(0.5)
    go(r)
    r.key(2)
    r.ready(2.0)
    check("U56 TR 2 in front: 1 -> 4 (TR 2's bands)", r.sim.page == 7, r.sim.page)
    check("U56 log names TR 2's window", "window of TR 2, insert a" in r.logtext(), r.logtext()[-500:])
    r = make(used=used, tracks=("TR 1", "TR 2"), ax={"windows": (("TR 1", "a"), ("TR 2", "b"))}, start="param",
             front=("TR 2", "FabFilter Pro-Q 4", 2))
    go(r)
    r.key(2)
    r.ready(2.0)
    check("U56 no Insert screen seen: the insert letter decides (b = Ins 2 -> TR 2)", r.sim.page == 7, r.sim.page)

    # U57 two windows on the same insert and no track name known: AX refuses to guess -> v0 bands
    r = make(used=used, tracks=("TR 1", "TR 2"), ax={"windows": (("TR 1", "a"), ("TR 2", "a"))}, start="param",
             front=("TR 2", "FabFilter Pro-Q 4", 1))
    go(r)
    r.key(2)
    r.ready(2.0)
    check("U57 cannot tell -> v0 next band, nothing added", r.sim.page == 3 and r.axw.steps == [] and
          "2 Pro-Q 4 windows are open - cannot tell" in r.logtext(), (r.sim.page, r.logtext()[-400:]))
    r = make(used=[1, 2, 3], ax={"windows": (("TR 2", "a"),)})
    go(r)
    r.key(2)
    r.ready(2.0)
    check("U57 the only Pro-Q 4 window is another track's: refused -> v0", "the only Pro-Q 4 window is on TR 2" in
          r.logtext() and r.sim.page == 3, r.logtext()[-300:])

    # U58 a reopened window: old elements read 0 (as SoundFlow saw) -> found again once, right bands
    r = make(used=[1, 3], ax={"ghost": "zero"})
    go(r)
    r.run(0.2)
    finds = r.axw.finds
    r.axw.reopen()
    r.key(2)
    r.ready(2.0)
    check("U58 ghost zeros: found again, 1 -> 3", r.sim.page == 5 and r.axw.finds > finds and r.axw.steps == [],
          (r.sim.page, r.axw.steps))
    # U59 ... old elements answer with an error -> found again
    r = make(used=[1, 3], ax={"ghost": "error"})
    go(r)
    r.run(0.2)
    r.axw.reopen()
    r.key(2)
    r.ready(2.0)
    check("U59 dead elements: found again, 1 -> 3", r.sim.page == 5 and r.axw.steps == [], (r.sim.page, r.axw.steps))
    # U59b the parameter group named by AXDescription
    r = make(used=[1, 3], ax={"name_key": "AXDescription"})
    go(r)
    r.key(2)
    r.ready(2.0)
    check("U59 group found by AXDescription", r.sim.page == 5, r.sim.page)

    # U60 the swipe border (round 23: 11 swipes started 41-80 px / 715-759 px in and were ignored)
    r = make()
    go(r)
    pages = []
    for x, x2 in ((759, 701), (715, 612), (41, 97), (80, 138), (459, 406), (101, 160), (699, 640)):
        r.swipe(x, x2)
        r.ready(1.0)
        r.run(0.1)
        pages.append(r.sim.page)
    check("U60 round-23 swipes count; middle ones (459, 101, 699) do not", pages == [3, 5, 3, 1, 1, 1, 1], pages)

    # U62 Fine pressed during a band change: ALT/FINE only after it; a window switch with ALT/FINE held: no
    # INSERT/PARAM press until Fine is let go, then exactly one
    r = make(swap_s=1.2)
    go(r)
    r.sim.run_cap = 0                     # every page message is lost: the band change runs for a while
    m = r.mark()
    r.key(2)
    r.run(0.05)
    r.hold(5, True)
    r.run(0.2)
    check("U62 no ALT/FINE or F5 during a band change", r.alt_msgs(m) == [] and r.f5_msgs(m) == [],
          (r.alt_msgs(m), r.f5_msgs(m)))
    r.until(lambda: r.app.travel is None, 6.0)
    r.run(0.05)
    check("U62 F5 + ALT/FINE once the band change ended", r.alt_msgs(m) == [0x44] and r.f5_msgs(m) == [0x44, 0x04]
          and r.app.travel is None, (r.alt_msgs(m), r.f5_msgs(m), r.status()))
    r.sim.run_cap = 4
    r.hold(5, False)
    r.key(8)
    r.ready(2.0)
    r.hold(5, True)
    m = r.mark()
    r.sim.switch_window("TR 2")
    r.run(0.8)
    check("U62 window switch with ALT/FINE held: no INSERT/PARAM press", r.ports_pressed(m) == [] and
          r.status()[2].startswith("let go of Fine"), (r.ports_pressed(m), r.status()))
    r.hold(5, False)
    r.ready(2.0)
    check("U62 let go: one INSERT/PARAM press, ready on TR 2", r.ports_pressed(m) == [0] and r.status()[0] == "ready",
          (r.ports_pressed(m), r.status()))
    sent = [x for x in r.since(m) if x[:2] == [0xB0, 0x4C]]
    alts = r.alt_msgs(m)
    check("U62 no page message while ALT/FINE was held", alts == [0x04] or alts == [], (alts, sent))

    # U61 a window switch makes the app find the window again (a new Parameter-mode entry)
    r = make(used={"TR 1": [1, 2], "TR 2": [1, 2]}, tracks=("TR 1", "TR 2"),
             ax={"windows": (("TR 1", "a"), ("TR 2", "a"))})
    go(r)
    r.run(0.2)
    finds = r.axw.finds
    r.sim.switch_window("TR 2")
    r.run(0.5)
    go(r)
    r.run(0.2)
    check("U61 window list read again after the switch", r.axw.finds > finds, (finds, r.axw.finds))
    check("U61 settings check passes", p.settings_problems() == [], p.settings_problems())
    for name, value in (("FINE_SENDS_ALT_FINE", "yes"), ("USE_AX", "on"), ("KEY_ACTIONS", {5: "fine", 6: "fine"})):
        old = settings(p, **{name: value})
        check("U61 %s refused" % name, p.settings_problems() != [], value)
        settings(p, **old)

    # ---- v0.2: F5 (fixed mode) while Fine is held ------------------------------------------
    def order(r, m):
        """Fine's switch messages in sent order: 'F5' per F5 press, 'ALT+' / 'ALT-' for ALT/FINE."""
        out = []
        zone = None
        for x in r.since(m):
            if x[:2] == [0xB0, 0x0F]:
                zone = x[2]
            elif x[:2] == [0xB0, 0x2F] and zone == 0x1B and x[2] == 0x44:
                out.append("F5")
            elif x[:2] == [0xB0, 0x2F] and zone == 0x08:
                out.append("ALT+" if x[2] & 0x40 else "ALT-")
        return out

    # U63 Fine down: F5 pressed (press + release) BEFORE ALT/FINE is held; let go: ALT/FINE up, THEN F5 again
    r = make()
    go(r)
    r.run(0.2)
    m = r.mark()
    r.hold(5, True)
    check("U63 Fine down: F5 then ALT/FINE", order(r, m) == ["F5", "ALT+"] and r.sim.fixed is True and r.sim.alt is True,
          (order(r, m), r.sim.fixed))
    check("U63 F5 = one press and release", r.f5_msgs(m) == [0x44, 0x04], r.f5_msgs(m))
    s_ = " ".join(r.app.status_lines(r.clock.t))
    check("U63 status says F5 fixed mode ON", "HUI F5 fixed mode ON" in s_ and "HUI ALT/FINE HELD" in s_, s_[-200:])
    r.turn(2, 1)
    r.run(0.3)
    r.hold(5, False)
    check("U63 let go: ALT/FINE up, then F5 again", order(r, m) == ["F5", "ALT+", "ALT-", "F5"] and
          r.sim.fixed is False and r.sim.alt is False and r.app.f5_on is False, (order(r, m), r.sim.fixed))
    r.hold(5, True)
    r.hold(5, False)
    check("U63 a second hold: two more F5 presses, velocity mode at the end", r.sim.f5_log[-1][1] is False and
          len(r.sim.f5_log) == 4, r.sim.f5_log)
    check("U63 nothing refused", r.refused == [], r.refused)

    # U64 ALT/FINE refines ONLY in fixed mode (Avid's guide, modelled): with F5, 10 Fine clicks = 1 unit
    r = make(ax={}, fine_factor=0.1, fine_needs_fixed=True)
    go(r)
    r.run(0.3)
    f0 = r.sim.band(1)["freq"]
    r.hold(5, True)
    for _ in range(10):
        r.turn(2, 1)
        r.run(0.5)
    r.hold(5, False)
    r.run(0.2)
    check("U64 fixed mode + ALT/FINE: 10 Fine clicks moved 1 unit", abs(r.sim.band(1)["freq"] - f0 - 1.0) < 1e-6,
          r.sim.band(1)["freq"] - f0)
    log = r.logtext()
    check("U64 TWIST line names F5 fixed + ALT/FINE", "+10 units sent (FINE + F5 fixed + ALT/FINE held) - AX 207 -> 208 "
          "(+1 units)" in log, [l for l in log.splitlines() if "TWIST" in l])
    check("U64 back in velocity mode after Fine", r.sim.fixed is False, r.sim.f5_log)

    # U65 FINE_PRESSES_F5 = False: v0.1 behaviour - ALT/FINE only, no zone-1b message
    old = settings(p, FINE_PRESSES_F5=False)
    r = make(fine_factor=0.1, fine_needs_fixed=True)
    go(r)
    r.run(0.2)
    m = r.mark()
    f0 = r.sim.band(1)["freq"]
    r.hold(5, True)
    for _ in range(10):
        r.turn(2, 1)
        r.run(0.5)
    r.hold(5, False)
    check("U65 no F5 sent", r.f5_msgs(m) == [] and r.sim.f5_log == [], r.f5_msgs(m))
    check("U65 ALT/FINE held and let go", r.alt_msgs(m) == [0x44, 0x04], r.alt_msgs(m))
    check("U65 velocity mode: ALT/FINE does not refine (10 units)", r.sim.band(1)["freq"] - f0 == 10,
          r.sim.band(1)["freq"] - f0)
    settings(p, **old)

    # U66 F5 only (FINE_SENDS_ALT_FINE = False): F5 twice, no zone 08; band keys / Fab Q4 refused while F5 is on
    old = settings(p, FINE_SENDS_ALT_FINE=False)
    r = make()
    go(r)
    r.run(1.5)
    m = r.mark()
    r.hold(5, True)
    looks = r.app.looks(r.clock.t)[2][4]
    m2 = r.mark()
    r.key(2)
    r.key(8)
    r.push(1)
    r.run(0.3)
    sent = [x for x in r.since(m2) if x != PING_REPLY]
    check("U66 F5 on, no ALT/FINE", r.f5_msgs(m) == [0x44, 0x04] and r.alt_msgs(m) == [] and r.sim.fixed is True,
          (r.f5_msgs(m), r.alt_msgs(m)))
    check("U66 key drawn F5", looks == ("Fine", "F5", "down"), looks)
    check("U66 nothing else sent while F5 is on", sent == [] and r.sim.page == 1, sent)
    check("U66 log says F5 fixed mode is on", r.logtext().count("let go of Fine first (F5 fixed mode is on)") == 3,
          r.logtext()[-400:])
    r.hold(5, False)
    check("U66 let go: F5 again", r.f5_msgs(m) == [0x44, 0x04, 0x44, 0x04] and r.sim.fixed is False, r.f5_msgs(m))
    r.key(2)
    r.ready(1.0)
    check("U66 band key works after letting go", r.sim.page == 3, r.sim.page)
    settings(p, **old)

    # U67 Fine held before Parameter mode: INSERT/PARAM first, F5 only once the light is ON
    r = make()
    r.hold(5, True)
    r.run(0.02)
    check("U67 no F5 before Parameter mode", r.f5_msgs() == [] and r.app.f5_on is False, r.f5_msgs())
    r.until(lambda: r.app.f5_on, 2.0)
    seq = []
    zone = None
    for x in r.since(0):
        if x[:2] == [0xB0, 0x0F]:
            zone = x[2]
        elif x[:2] == [0xB0, 0x2F] and x[2] & 0x40:
            seq.append((zone, x[2] & 0x0F))
    check("U67 INSERT/PARAM pressed, then F5, then ALT/FINE", seq == [(0x1C, 0), (0x1B, 4), (0x08, 4)], seq)
    check("U67 F5 pressed in Parameter mode", r.app.hui.param_mode() is True and r.sim.fixed is True, r.status())
    r.hold(5, False)

    # U68 quit with Fine held: ALT/FINE up and F5 again
    r = make()
    go(r)
    r.hold(5, True)
    m = r.mark()
    with contextlib.redirect_stdout(r.out):
        r.app.release_fine(r.clock.t)
    check("U68 quit: ALT/FINE up then F5", order(r, m) == ["ALT-", "F5"] and r.sim.fixed is False and r.sim.alt is False,
          order(r, m))
    log = r.logtext()
    check("U68 quit lines", "HUI ALT/FINE let go (quit)" in log and
          "HUI F5 pressed again (quit): plug-in knobs back in velocity mode" in log, log[-300:])

    # U69 Pro Tools restarts while F5 is on (Fine still held): F5 forgotten, pressed again for the held Fine;
    # let go -> velocity mode
    r = make()
    go(r)
    r.hold(5, True)
    r.run(0.1)
    r.sim.pinging = False
    r.run(3.5)
    with r.sim.lock:
        r.sim.param = False
        r.sim.fixed = False                   # a restarted Pro Tools: velocity mode
        r.sim.alt = False
        r.sim.front = ("TR 1", "FabFilter Pro-Q 4", 1)
        r.sim.pinging = True
        r.sim.next_ping = r.clock.t + 0.01
    r.run(0.05)
    check("U69 F5 forgotten after the restart", r.app.f5_on is False and
          "Pro Tools came back while Fine had F5 on - assumed back in velocity mode" in r.logtext(), r.logtext()[-300:])
    r.sim.at(0.2, r.sim.light_msgs(False))
    r.sim.insert_screen(0.2)
    r.until(lambda: r.app.f5_on, 3.0)
    check("U69 Fine still held: F5 + ALT/FINE again in Parameter mode", r.sim.fixed is True and r.sim.alt is True and
          r.app.hui.param_mode() is True, (r.sim.f5_log, r.status()))
    r.hold(5, False)
    check("U69 let go: velocity mode", r.sim.fixed is False and r.sim.alt is False, r.sim.f5_log)

    # U70 the allow list: zone 1b port 4 (F5) only
    class Dummy2:
        def send_message(self, msg):
            pass
    bad = 0
    for seq in ([[0xB0, 0x0F, 0x1B], [0xB0, 0x2F, 0x40]], [[0xB0, 0x0F, 0x1B], [0xB0, 0x2F, 0x43]],
                [[0xB0, 0x0F, 0x1B], [0xB0, 0x2F, 0x45]], [[0xB0, 0x0F, 0x1B], [0xB0, 0x2F, 0x47]],
                [[0xB0, 0x0F, 0x1A], [0xB0, 0x2F, 0x44]], [[0xB0, 0x0F, 0x1B], [0xB0, 0x2F, 0x03]]):
        snd = p.Sender(Dummy2())
        try:
            for msg in seq:
                snd.send(msg)
        except p.Refused:
            bad += 1
    check("U70 refused: F1, F4, F6, F8/ESC, zone 1a, F4 release", bad == 6, bad)
    snd = p.Sender(Dummy2())
    try:
        for msg in ([0xB0, 0x0F, 0x1B], [0xB0, 0x2F, 0x44], [0xB0, 0x0F, 0x1B], [0xB0, 0x2F, 0x04]):
            snd.send(msg)
        ok = True
    except p.Refused as exc:
        ok = str(exc)
    check("U70 allowed: F5 press / release", ok is True, ok)

    # U71 Pro Tools lights F5 in fixed mode (if it does): the log shows it (zone 1b and 08 lights are logged)
    r = make(f5_light=True)
    go(r)
    r.hold(5, True)
    r.run(0.1)
    r.hold(5, False)
    r.run(0.1)
    log = r.logtext()
    check("U71 F5 light logged on and off", "light zone 1b port 4 ON" in log and "light zone 1b port 4 off" in log,
          [l for l in log.splitlines() if "light zone" in l][-4:])

    # ---- v0.3: the Fine test (Terminal key f) - the app turns knob 2 itself ----------------------
    old_ft = settings(p, FINE_TEST_DELAY_S=0.5, FINE_TEST_GAP_S=0.45)

    def ftest(r):
        q = queue.Queue()
        r.do(("cmd", "fine test", q))
        return q.get_nowait()

    def ft_lines(r):
        return [l.split("] ", 1)[1] for l in r.logtext().splitlines() if "FINE TEST" in l or "VERDICT" in l
                or l.split("] ", 1)[-1].startswith(("  A", "  B", "  C", "  D", "  E", "  End", "E:", "WARNING"))]

    # U72 the whole test: ALT/FINE refines only in fixed mode (factor 0.1) -> B finer, C / D not, E normal, put back
    r = make(ax={}, fine_factor=0.1, fine_needs_fixed=True)
    go(r)
    r.run(0.2)
    m = r.mark()
    reply = ftest(r)
    check("U72 started (no text back, the intro is logged)", reply == "" and r.app.test is not None, reply)
    r.until(lambda: r.app.test is None, 80.0)
    log = r.logtext()
    L = ft_lines(r)
    check("U72 finished", "FINE TEST: done." in log and r.app.test is None, L[-5:])
    check("U72 A: 10 clicks +10, back +0", any(l.startswith("  A  no Fine") and "10 clicks right: +10, back: +0" in l
                                               for l in L), L)
    check("U72 B: +1 for 10 Fine clicks", any(l.startswith("  B  Fine with F5 fixed mode + ALT/FINE") and
                                              "10 clicks right: +1, back: +0" in l for l in L), L)
    check("U72 verdicts", "VERDICT B: FINER - 0.10 units per click (without Fine 1.00)" in L and
          "VERDICT C: not finer - 1.00 units per click (without Fine 1.00)" in L and
          "VERDICT D: not finer - 1.00 units per click (without Fine 1.00)" in L, [l for l in L if "VERDICT" in l])
    check("U72 E normal after Fine", "E: the knobs are back to normal after Fine (sent +60, moved +60)." in L, L[-4:])
    check("U72 end back at the start", "  End: AX 207, start 207 - back where it started" in L, L[-4:])
    check("U72 Pro Tools left in velocity mode, ALT/FINE up", r.sim.fixed is False and r.sim.alt is False and
          [x[1] for x in r.sim.f5_log] == [True, False, True, False], r.sim.f5_log)
    check("U72 settings restored", (p.FINE_SENDS_ALT_FINE, p.FINE_PRESSES_F5) == (True, True),
          (p.FINE_SENDS_ALT_FINE, p.FINE_PRESSES_F5))
    check("U72 only knob 2, F5, ALT/FINE sent; no INSERT/PARAM, no page message", r.scroll_msgs(m) == [] and
          r.ports_pressed(m) == [] and all(x[1] == 0x49 for x in r.knob_msgs(m)) and r.sim.other_fkeys == [] and
          r.sim.other_keys == [] and r.refused == [], (r.scroll_msgs(m), r.ports_pressed(m), r.refused))
    check("U72 Fine key drawn normal at the end", r.app.looks(r.clock.t)[2][4] == ("Fine", "hold", "key"),
          r.app.looks(r.clock.t)[2][4])

    # U73 no variant finer (Pro Tools ignores ALT/FINE): three 'not finer' and the summary line
    r = make(ax={})
    go(r)
    ftest(r)
    r.until(lambda: r.app.test is None, 80.0)
    L = ft_lines(r)
    check("U73 no variant finer", sum(1 for l in L if l.startswith("VERDICT ") and "not finer" in l) == 3 and
          "VERDICT: no Fine variant gave finer steps than 1 unit per click." in L, [l for l in L if "VERDICT" in l])

    # U74 refusals: no AX, unused band, Pro Tools not in front, too close to the top, a second start
    r = make()
    go(r)
    m = r.mark()
    reply = ftest(r)
    r.run(2.0)
    check("U74 no AX: not started", reply.startswith("Fine test: not started - it reads Pro-Q 4's exact value through AX")
          and r.app.test is None and r.knob_msgs(m) == [], reply)
    r = make(used=[2, 3], ax={})
    go(r)
    m = r.mark()
    ftest(r)
    r.until(lambda: r.app.test is None, 5.0)
    check("U74 band 1 unused: stopped, nothing sent", "band 1 is not in use" in r.logtext() and r.knob_msgs(m) == [],
          r.logtext()[-300:])
    r = make(ax={})
    go(r)
    r.front_name = "Terminal"
    m = r.mark()
    ftest(r)
    r.run(10.0)
    check("U74 waits while Terminal is in front", r.app.test is not None and r.knob_msgs(m) == [] and
          "waiting for Pro Tools to be the front app (now: Terminal)" in r.logtext(), r.logtext()[-300:])
    r.run(12.0)
    check("U74 Pro Tools not in front within 20 s: stopped, nothing sent", r.app.test is None and r.knob_msgs(m) == [] and
          "Pro Tools was not brought to the front within 20 s" in r.logtext(), r.logtext()[-300:])
    r = make(ax={})
    r.sim.band(1)["freq"] = 690
    go(r)
    m = r.mark()
    ftest(r)
    r.until(lambda: r.app.test is None, 5.0)
    check("U74 near the top: stopped, nothing sent", "too close to an end" in r.logtext() and r.knob_msgs(m) == [],
          r.logtext()[-300:])
    r = make(ax={})
    go(r)
    ftest(r)
    check("U74 a second f while it runs", ftest(r) == "Fine test: already running.")

    # U75 a window switch during part C (F5 only): stopped, Fine let go (F5 back, ALT/FINE up), settings restored
    r = make(ax={}, tracks=("TR 1", "TR 2"), used={"TR 1": [1, 2], "TR 2": [1, 2]})
    go(r)
    ftest(r)
    r.until(lambda: r.app.test is not None and r.app.test["part"] == "C" and r.app.f5_on, 60.0)
    check("U75 part C running: F5 on, ALT/FINE up, line 38 off for the test", r.app.f5_on and not r.app.alt_held and
          p.FINE_SENDS_ALT_FINE is False, (r.app.f5_on, r.app.alt_held))
    r.sim.switch_window("TR 2")
    r.until(lambda: r.app.test is None, 3.0)
    log = r.logtext()
    check("U75 stopped", "FINE TEST STOPPED: Insert mode" in log and "Pro-Q 4's frequency started at AX 207" in log,
          log[-400:])
    check("U75 Fine let go: velocity mode, ALT/FINE up", r.sim.fixed is False and r.sim.alt is False and
          not r.app.fine and not r.app.held(), r.sim.f5_log)
    check("U75 settings restored", (p.FINE_SENDS_ALT_FINE, p.FINE_PRESSES_F5) == (True, True),
          (p.FINE_SENDS_ALT_FINE, p.FINE_PRESSES_F5))
    check("U75 then ready on TR 2 as usual", r.ready(3.0), r.status())

    # U76 the SD+ is used during the test: stopped; the SD+ event itself is handled as usual
    r = make(ax={})
    go(r)
    ftest(r)
    r.until(lambda: r.app.test is not None and r.app.test["part"] == "A" and r.app.test["k"] >= 3, 20.0)
    g0 = r.sim.band(1)["gain"]
    r.turn(1, 1)
    r.run(0.3)
    check("U76 SD+ used: stopped", r.app.test is None and "FINE TEST STOPPED: the SD+ was used during the test" in
          r.logtext(), r.logtext()[-300:])
    check("U76 the knob turn itself still works", r.sim.band(1)["gain"] == g0 + 2, r.sim.band(1)["gain"] - g0)

    # U77 Pro Tools stuck in fixed mode (the second F5 press does nothing; a message = 1 unit): E warns
    r = make(ax={}, f5_sticky=True, fixed_one_unit=True)
    go(r)
    ftest(r)
    r.until(lambda: r.app.test is None, 80.0)
    L = ft_lines(r)
    check("U77 warning after Fine", any(l.startswith("WARNING E: after Fine the knob moved +3 for +60 units sent") for l in L),
          L[-5:])

    # U78 a knob message lost at the end (E's last step back): put back with single steps
    r = make(ax={}, drop_knob=(86,))      # A-D 80 messages, E 3 + 3: the last one lost
    go(r)
    ftest(r)
    r.until(lambda: r.app.test is None, 90.0)
    L = ft_lines(r)
    check("U78 put back: 20 single steps, then at the start", "FINE TEST: AX 227, start 207 - putting it back: 20 single "
          "step(s)" in L and "  End: AX 207, start 207 - back where it started" in L, L[-6:])

    # U79 a coarse fixed mode (5 units per step): the part stops early (> 30 units) and goes back the same clicks
    r = make(ax={}, fixed_scale=5)
    go(r)
    ftest(r)
    top = [207]

    def watch():
        if r.app.test is not None and r.app.test["part"] in ("A", "B", "C", "D"):
            top[0] = max(top[0], r.sim.band(1)["freq"])
        return r.app.test is None
    r.until(watch, 80.0)
    L = ft_lines(r)
    check("U79 stops early after 7 clicks", "FINE TEST B: moved +35 units after 7 clicks - more than 30: going back now" in L,
          [l for l in L if "moved" in l])
    check("U79 parts A-D never more than 40 units up", top[0] <= 207 + 40, top[0])
    check("U79 B: 7 clicks, back to +0; 5 units per click", any(l.startswith("  B ") and "7 clicks right: +35, back: +0" in l
                                                                for l in L) and
          "VERDICT B: not finer - 5.00 units per click (without Fine 1.00)" in L, L)
    check("U79 end back at the start", "  End: AX 207, start 207 - back where it started" in L, L[-4:])
    settings(p, **old_ft)



# ---- Part U, v0.4: Fine by scrolls - fake Pro-Q 4 graph, fake Quartz + ApplicationServices --------------
CMD, SHIFT, OPT, CTRL = 0x100000, 0x20000, 0x80000, 0x40000
MOVED_EV = 5
REAL5 = {1: (51.302, 18.25), 2: (210.88, 9.31), 3: (478.81, -7.84), 4: (1029.4, 8.09), 5: (2941.0, -2.87)}
WIN_FRAME = (807.0, 29.0, 1150.0, 793.0)
HOME = (300.0, 1200.0)


def gx(f):
    return 648.7 + 316.8 * math.log10(f / 1000.0)


def gy(g):
    return 371.5 - 7.10 * g


class GPt:
    def __init__(self, a, b, size=False):
        if size:
            self.width, self.height = a, b
        else:
            self.x, self.y = a, b


class GAXV:
    """Like PyObjC's AXValueRef for a point / size."""

    def __init__(self, kind, a, b):
        self.kind, self.a, self.b = kind, a, b

    def __str__(self):
        if self.kind == "point":
            return "<AXValue {value = x:%f y:%f type = kAXValueCGPointType}>" % (self.a, self.b)
        return "<AXValue {value = w:%f h:%f type = kAXValueCGSizeType}>" % (self.a, self.b)


class GEl:
    def __init__(self, kind, **kw):
        self.kind = kind
        self.kw = kw


class Gui:
    """Pro-Q 4 as rounds 29-32 saw it, behind the REAL Ax / Screen / Mouse: the AX tree (window, pop-ups,
    FXTDMEditView, parameters with AXValue + AXValueDescription), the window frame, Pro Tools' AXFrontmost, hit tests;
    the graph: hovering a dot shows its value box (above it for a boost, below for a cut; rev 19: the other side near
    the range lines, or as the sides override says); Command + pixel scroll on
    the box's Hz row = rate % per pixel; on its dB row = Gain; on a dot = Gain; on empty graph = the last hovered
    band's Gain (round 31). Mouse button / modifier state, a covering window, a frozen pointer, hooks."""
    PARAMS = ("Used", "Enabled", "Frequency", "Gain", "Q", "Shape", "Slope", "Solo", "Dynamic Range",
              "Stereo Placement", "Dynamics Enabled", "Threshold")
    GLOBALS = ("Master Bypass", "Gain Scale", "Output Level")
    WAKE_PX = 13                      # rev 21: rounds 50.1 / 50.3 - 12 px dropped, 15 / 20 px moved the Frequency and woke it
    FLOOR_PT = 392.5                  # rev 25: a dot deeper than this under the 0 dB line is not drawn (no hover; -22.07 dB
    #                                   in the 12 dB view sat 392.2 pt down and was drawn, screenshot 2026-12-14)
    BOX_FLOOR_TOP = 181.0             # rev 25: the value box's top never lower than this under the 0 dB line (its Hz row
    #                                   181-198, middle 189.5 = both screenshots 2026-12-14; = v0.9.1's flip line + 32)

    def __init__(self, clock, windows=1, frame=WIN_FRAME, front=True, hit="same", cover=None, buttons=False, keys=0,
                 hands_api=True, freeze=False, rate=0.078, redirect=None, swallow=0, empty_gain=True, pointer=HOME,
                 late=0.0, shapes=None, gains=None, freqs=None, db_range=30.0, y0=371.5, widen=False, sides=None,
                 asleep=False, wake_on="any", range_ax=None, range_step="ok"):
        self.clock = clock
        self.range_step = range_step  # rev 23 (v0.9.4): AX steps on "Display Range": "ok" (3 / 6 / 12 / 30 dB, AXValue
        #                               0-3), "refuse" (Pro Tools refuses), "stuck" (taken, nothing moves), "reverse"
        self.range_actions = []       # ... (clock, action, range before) per AX step on it
        self.range_reads = 0          # rev 22: reads of "Display Range" (AXValue or its text)
        self.range_ax = range_ax      # rev 22 (v0.9.3): Pro-Q 4's AX "Display Range": None = not listed (every older
        #                               scenario: v0.9.2's guess); "shown" = '%d dB' of the range drawn (session 47:
        #                               '12 dB', AXValue 2.0); "error" = listed, every read fails; any other text = that
        #                               text whatever is drawn (a view the AX text does not match)
        self.asleep = asleep          # rev 21: after a pick in its range menu (round 50): every scroll under WAKE_PX px is
        #                               dropped; one of WAKE_PX or more is applied as usual and wakes it ...
        self.wake_on = wake_on        # ... "any" = wherever it lands (51.2); "moved" = only if it moved something;
        #                               "consumed" = it wakes Pro-Q 4 but is not applied itself (test 51.3);
        #                               "graph" = dropped on the value box, applied + wakes elsewhere (test 51.4)
        self.sides = dict(sides or {})  # rev 19: band -> "above" / "below" = where its box is, whatever the edge rule says
        self.db_range = db_range      # rev 14: Pro-Q 4's display range (the dB chip); 30 = rounds 29-32
        self.y0 = y0                  # dot y at 0 dB (insert fit 371.5; AudioSuite screenshot 2026-12-11: 370.0)
        self.widen = widen            # Pro-Q 4 widens the range by itself when a gain-shape band is past it
        self.windows = windows
        self.frame = tuple(frame)
        self.front = front
        self.hit = hit
        self.cover = cover
        self.buttons = buttons
        self.keys = keys
        self.hands_api = hands_api
        self.freeze = freeze
        self.rate = rate
        self.redirect = redirect
        self.swallow = swallow
        self.empty_gain = empty_gain
        self.pointer = list(pointer)
        self.late = late
        self.bands = {}
        for b in range(1, 25):
            f, g = REAL5.get(b, (1000.0, 0.0))
            self.bands[b] = {"Used": 1 if b in REAL5 else 0, "Enabled": 1, "Frequency": f, "Gain": g, "Q": 1.25,
                             "Shape": 0, "Slope": 12.0, "Solo": 0, "Dynamic Range": 0.0, "Stereo Placement": 2,
                             "Dynamics Enabled": 0, "Threshold": 0.0}
        for b, v in (shapes or {}).items():
            self.bands[b]["Shape"] = v
        for b, v in (gains or {}).items():
            self.bands[b]["Gain"] = v
        for b, v in (freqs or {}).items():
            self.bands[b]["Frequency"] = v
        self.globals = {"Master Bypass": 0, "Gain Scale": 100.0, "Output Level": 0.0}
        self.box_band = None
        self.last_hover = None
        self.queued = []              # (due, band, factor) late frequency changes
        self.events = []              # scrolls: dicts unit, amount, flags, at, applied
        self.moves = []               # pointer moves: dicts at, type, flags
        self.forbidden = []
        self.pointer_hook = None
        self.event_hooks = {}
        self.move_hooks = {}
        self.dead = False             # Pro Tools restarted: every read fails

    # -- AX tree for the real Ax class ------------------------------------------------------------
    def api(self):
        return {"copy": self.copy, "perform": self.perform, "app": lambda pid: ("app", pid),
                "timeout": lambda el, s: 0, "pids": lambda: [4242]}

    def perform(self, el, action):
        """rev 23 (v0.9.4): AX steps on "Display Range" only (every other AX action is refused, as before): one step = the
        next of 3 / 6 / 12 / 30 dB (round 50.2: AXValue 2.0 = '12 dB', ONE AXIncrement = '30 dB'), stops at the ends;
        range_step "refuse" / "stuck" / "reverse" (AXIncrement goes down)."""
        if self.dead or isinstance(el, tuple) or el.kind != "param" or el.kw.get("name") != "Display Range":
            return -25202
        self.range_actions.append((self.clock.t, action, self.db_range))
        if self.range_step == "refuse":
            return -25202
        if self.range_step == "stuck":
            return 0
        d = 1 if action == "AXIncrement" else -1
        if self.range_step == "reverse":
            d = -d
        order = (3.0, 6.0, 12.0, 30.0)
        self.db_range = order[max(0, min(3, order.index(float(self.db_range)) + d))]
        return 0

    def win_frame(self, k):
        return self.frame if k == 0 else (40.0, 40.0, 1150.0, 793.0)

    def value_text(self, name, band):
        self.settle()
        if band == 0 and name == "Display Range":       # rev 22
            if self.range_ax == "shown":
                shown = self.shown_range()
                return float((3, 6, 12, 30).index(int(shown))), "%d dB" % shown
            return 0.0, self.range_ax
        if band == 0:
            v = self.globals[name]
            return float(v), "%g" % v
        v = self.bands[band][name]
        if name == "Frequency":
            return float(round(719.0 * math.log(v / 10.0) / math.log(3000.0))), (
                ("%.5g kHz" % (v / 1000.0)) if v >= 10000 else ("%.5g Hz" % v))
        if name == "Gain":
            return float(round((v + 30.0) * 719.0 / 60.0)), "%+.2f dB" % v
        if name == "Q":
            return float(round(v * 100)), "%.3f" % v
        if name == "Shape":
            return float(v), "Bell" if v == 0 else "Shape %d" % v
        return float(v), "%g" % v

    def copy(self, el, name, _none):
        if self.dead:
            return (-25204, None)
        if isinstance(el, tuple):
            if name == "AXWindows":
                return (0, [GEl("other")] + [GEl("win", k=k) for k in range(self.windows)])
            if name == "AXFrontmost":
                return (0, bool(self.front))
            return (-25205, None)
        k, kw = el.kind, el.kw
        if k in ("win", "other"):
            fr = self.win_frame(kw["k"]) if k == "win" else (0.0, 0.0, 2560.0, 1440.0)
            if name == "AXTitle":
                return (0, "Plug-in: FabFilter Pro-Q 4" if k == "win" else "Edit: scratch")
            if name == "AXRole":
                return (0, "AXWindow")
            if name == "AXPosition":
                return (0, GAXV("point", fr[0], fr[1]))
            if name == "AXSize":
                return (0, GAXV("size", fr[2], fr[3]))
            if name == "AXChildren" and k == "win":
                return (0, [GEl("hdr", k=kw["k"]), GEl("grp")])
            return (-25205, None)
        if k == "hdr":
            if name == "AXChildren":
                tr = "TR 1" if kw["k"] == 0 else "TR 2"
                return (0, [GEl("pop", title="Track Selector", value=tr),
                            GEl("pop", title="Insert Position selector", value="a")])
            return (-25205, None)
        if k == "pop":
            if name == "AXTitle":
                return (0, kw["title"])
            if name == "AXValue":
                return (0, kw["value"])
            return (-25205, None)
        if k == "grp":
            if name == "AXChildren":
                return (0, [GEl("view")])
            return (-25205, None)
        if k == "view":
            if name == "AXTitle":
                return (0, "FXTDMEditView")
            if name == "AXChildren":
                kids = [GEl("param", band=0, name=n) for n in self.GLOBALS]
                kids += [GEl("param", band=b, name=n) for b in range(1, 25) for n in self.PARAMS]
                if self.range_ax is not None:
                    kids.append(GEl("param", band=0, name="Display Range"))
                return (0, kids)
            return (-25205, None)
        if k == "param":
            if name == "AXTitle":
                return (0, kw["name"] if kw["band"] == 0 else "Band %d %s" % (kw["band"], kw["name"]))
            if name in ("AXValue", "AXValueDescription") and kw["name"] == "Display Range":
                self.range_reads += 1
                if self.range_ax == "error":
                    return (-25205, None)
            if name in ("AXValue", "AXValueDescription"):
                num, text = self.value_text(kw["name"], kw["band"])
                return (0, num if name == "AXValue" else text)
            return (-25205, None)
        if k == "hit":
            if name == "AXWindow":
                return (0, GEl("win", k=0)) if self.hit == "same" else (0, GEl("other"))
            if name == "AXRole":
                return (0, "AXGroup")
            return (-25205, None)
        if k == "cover":
            if name == "AXWindow":
                return (0, GEl("other"))
            return (-25205, None)
        return (-25205, None)

    # -- the graph ----------------------------------------------------------------------------------
    def settle(self):
        now_t = self.clock()
        keep = []
        for due, b, factor in self.queued:
            if now_t >= due:
                self.bands[b]["Frequency"] *= factor
            else:
                keep.append((due, b, factor))
        self.queued = keep

    def rel(self, p):
        return p[0] - self.frame[0], p[1] - self.frame[1]

    def shown_range(self):
        """The range Pro-Q 4 shows: db_range, or (widen) the next wider one when a Bell / shelf / Flat Tilt is past it."""
        if not self.widen:
            return self.db_range
        top = max([abs(v["Gain"]) for v in self.bands.values() if v["Used"] and v["Shape"] in (0, 1, 3, 7, 8)] + [0.0])
        for c in (3, 6, 12, 30):
            if c >= self.db_range and top <= c + 0.005:
                return c
        return 30

    def dot_db(self, b):
        """rev 41 (v0.9.22, the user: "The window where the freq is for removing is the same as when the band ball is at
        0db"): a Notch (Shape 5) draws its dot on the 0 dB line, whatever its Gain says."""
        return 0.0 if self.bands[b]["Shape"] == 5 else self.bands[b]["Gain"]

    def dot(self, b):
        return gx(self.bands[b]["Frequency"]), self.y0 - 213.0 / self.shown_range() * self.dot_db(b)

    def near_dot(self, r):
        for b in range(1, 25):
            if self.bands[b]["Used"]:
                d = self.dot(b)
                if d[1] - self.y0 > self.FLOOR_PT:          # rev 25: below the graph's bottom = not drawn
                    continue
                if math.hypot(d[0] - r[0], d[1] - r[1]) <= 7.0:
                    return b
        return None

    def box_side(self, b):
        """Rev 20 (user 2026-12-12): above the dot for a boost / 0 dB, below for a cut - the other side when the dot is
        156.6 pt above / 158.1 pt below the 0 dB line or more (12 dB: +8.83 / -8.91; 30 dB: +22.05 / -22.29); a band in
        sides = that side."""
        if b in self.sides:
            return self.sides[b]
        h = self.y0 - self.dot(b)[1]
        if self.dot_db(b) > -0.005:                       # rev 41: a Notch = 0 dB
            return "below" if h >= 156.6 else "above"
        return "above" if -h >= 158.1 else "below"

    def box_row(self, b, r):
        dx, dy = self.dot(b)
        top = dy + 21 if self.box_side(b) == "below" else dy - 69
        top = min(top, self.y0 + self.BOX_FLOOR_TOP)      # rev 25: a deep cut's box stops
        if not (dx - 62 <= r[0] <= dx + 65 and top <= r[1] <= top + 48):
            return None
        k = r[1] - top
        return "hz" if k < 17 else ("db" if k < 31 else "q")

    def update_hover(self):
        r = self.rel(self.pointer)
        b = self.near_dot(r)
        if b is not None:
            self.box_band = b
            self.last_hover = b
        elif self.box_band is not None and self.box_row(self.box_band, r):
            pass
        else:
            self.box_band = None

    def apply(self, rec):
        if self.swallow > 0:
            self.swallow -= 1
            return
        if self.asleep:
            if abs(rec["amount"]) < self.WAKE_PX:
                return
            if self.wake_on == "consumed":    # test 51.3: woken, but this scroll itself moves nothing
                self.asleep = False
                return
            if self.wake_on == "graph" and self.box_band is not None and self.box_row(self.box_band,
                                                                                      self.rel(rec["at"])):
                return                        # test 51.4: on the value box even a big one is dropped (still asleep)
            was = repr((self.bands, self.queued))
            self.move(rec)
            self.asleep = self.wake_on == "moved" and repr((self.bands, self.queued)) == was
            return
        self.move(rec)

    def move(self, rec):
        """One applied scroll (rev 21: split from apply)."""
        sign = 1 if rec["amount"] > 0 else -1
        r = self.rel(rec["at"])
        b = self.box_band
        if b is not None:
            part = self.box_row(b, r)
            if part == "hz":
                tb = self.redirect or b
                rate = (self.rate if rec["flags"] == CMD else 0.8 if rec["flags"] == 0 else 0.0) * abs(rec["amount"])
                factor = (1 + rate / 100.0) if sign > 0 else 1.0 / (1 + rate / 100.0)
                if self.late:
                    self.queued.append((self.clock() + self.late, tb, factor))
                else:
                    self.bands[tb]["Frequency"] *= factor
                return
            if part == "db":
                self.bands[b]["Gain"] += 0.01 * sign * abs(rec["amount"])
                return
            if part == "q":
                self.bands[b]["Q"] *= 1.001 ** sign
                return
        d = self.near_dot(r)
        if d is not None:
            self.bands[d]["Gain"] += 0.024 * sign
            return
        if self.empty_gain and self.last_hover is not None and rec["flags"] & CMD:
            self.bands[self.last_hover]["Gain"] += 0.03 * sign

    def post(self, ev):
        n = len(self.events) + 1
        rec = {"unit": ev.unit, "amount": ev.amount, "flags": ev.flags, "at": ev.at, "applied": False, "t": self.clock()}
        self.events.append(rec)
        if ev.unit != 0 or ev.count != 1:
            self.forbidden.append("scroll unit %s count %s" % (ev.unit, ev.count))
        if ev.flags is not None and ev.at is not None and not self.dead:
            self.apply(rec)
            rec["applied"] = True
        hook = self.event_hooks.get(n)
        if hook:
            hook(self)

    def post_move(self, ev):
        n = len(self.moves) + 1
        self.moves.append({"at": ev.point, "type": ev.type, "flags": ev.flags, "t": self.clock()})
        if ev.type != MOVED_EV:
            return
        if not self.freeze:
            self.pointer = [ev.point[0], ev.point[1]]
            self.update_hover()
        hook = self.move_hooks.get(n)
        if hook:
            hook(self)

    def spot(self, b, below=None):
        d = self.dot(b)
        below = self.box_side(b) == "below" if below is None else below
        off = (-10.0, 32.0) if below else (-6.0, -62.0)
        return self.frame[0] + d[0] + off[0], self.frame[1] + min(d[1] + off[1], self.y0 + self.BOX_FLOOR_TOP + 8.5)


class GScroll:
    def __init__(self, unit, count, wheels):
        self.unit, self.count, self.wheels = unit, count, wheels
        self.amount = wheels[0] if wheels else 0
        self.flags = None
        self.at = None


class GMove:
    def __init__(self, typ, point, button):
        self.type = typ
        self.point = (float(point[0]), float(point[1]))
        self.button = button
        self.flags = None


def gui_modules(g, typing=False):
    """rev 44: typing=True (part PR, v0.9.25 presets) = left-button down / up events, click states and key events are
    made and go to g.post_click / g.post_key; False = every one of them is forbidden, as before."""
    q = types.ModuleType("Quartz")
    q.kCGScrollEventUnitPixel = 0
    q.kCGScrollEventUnitLine = 1
    q.kCGHIDEventTap = 0
    q.kCGEventFlagMaskCommand = CMD
    q.kCGEventFlagMaskShift = SHIFT
    q.kCGEventFlagMaskAlternate = OPT
    q.kCGEventFlagMaskControl = CTRL
    q.kCGEventMouseMoved = MOVED_EV
    q.kCGEventLeftMouseDown = 1
    q.kCGEventLeftMouseUp = 2
    q.kCGEventLeftMouseDragged = 6
    q.kCGMouseButtonLeft = 0
    q.kCGMouseButtonRight = 1
    q.kCGMouseButtonCenter = 2

    def get_location(e):
        if g.pointer_hook:
            g.pointer_hook(g)
        return GPt(g.pointer[0], g.pointer[1])

    def set_flags(ev, f):
        ev.flags = f

    def create_mouse(src, typ, point, button):
        if typ != MOVED_EV and not (typing and typ in (DOWN_EV, UP_EV) and button == 0):
            g.forbidden.append("mouse event type %s" % typ)
        return GMove(typ, point, button)

    def post(tap, ev):
        if typing and isinstance(ev, GKey):
            g.post_key(ev)
        elif typing and isinstance(ev, GMove) and ev.type in (DOWN_EV, UP_EV):
            g.post_click(ev)
        elif isinstance(ev, GMove):
            g.post_move(ev)
        else:
            g.post(ev)

    def set_field(ev, field, v):
        if field == CLICK_STATE:
            ev.state = v
        else:
            g.forbidden.append("event field %s" % field)

    q.CGEventCreate = lambda src: object()
    q.CGEventGetLocation = get_location
    q.CGEventCreateScrollWheelEvent = lambda src, unit, count, *wheels: GScroll(unit, count, wheels)
    q.CGEventCreateMouseEvent = create_mouse
    q.CGEventSetFlags = set_flags
    q.CGEventGetFlags = lambda ev: ev.flags or 0
    q.CGEventSetLocation = lambda ev, at: setattr(ev, "at", tuple(at))
    q.CGEventPost = post
    for name in ("CGWarpMouseCursorPosition", "CGEventCreateKeyboardEvent", "CGDisplayMoveCursorToPoint",
                 "CGEventPostToPid", "CGAssociateMouseAndMouseCursorPosition", "CGEventSetType"):
        setattr(q, name, (lambda n: (lambda *a, **k: g.forbidden.append(n)))(name))
    if typing:
        q.kCGMouseEventClickState = CLICK_STATE
        q.CGEventSetIntegerValueField = set_field
        q.CGEventCreateKeyboardEvent = lambda src, code, down: GKey(code, down)
        q.CGEventKeyboardSetUnicodeString = lambda ev, n, ch: setattr(ev, "ch", ch)
    if g.hands_api:
        q.kCGEventSourceStateHIDSystemState = 1
        q.CGEventSourceButtonState = lambda state, b: bool(g.buttons) and b == 0
        q.CGEventSourceFlagsState = lambda state: g.keys

    AS = types.ModuleType("ApplicationServices")
    AS.kAXValueCGPointType = 1
    AS.kAXValueCGSizeType = 2
    AS.AXValueGetValue = lambda v, const, out: (True, GPt(v.a, v.b, size=(const == 2)))
    AS.AXUIElementCreateSystemWide = lambda: "SYS"

    def at_position(sysel, x, y, out):
        if g.cover and g.cover[0] <= x <= g.cover[2] and g.cover[1] <= y <= g.cover[3]:
            return 0, GEl("cover")
        if g.hit == "unknown":
            return -25204, None
        return 0, GEl("hit")

    AS.AXUIElementCopyElementAtPosition = at_position
    AS.AXUIElementGetPid = lambda el, out: (0, 4242 if el.kind == "hit" else 977)
    return q, AS


def rig4(p, gui=None, band=4, **kw):
    """A Rig with the real App, Ax (on Gui's tree), Mouse (fake Quartz) and Screen (fake ApplicationServices); the
    console ready on band n's page."""
    r = Rig(p, **kw)
    g = Gui(r.clock, **(gui or {}))
    q, AS = gui_modules(g)
    ax = p.Ax(g.api())
    r.gui = g
    r.app = p.App(r.sender, r.clock, r.log, front_app=lambda: r.front_name, ax=ax, mouse=p.Mouse(q),
                  screen=p.Screen(AS, ax))
    r.ready(2.0)
    if band != 1:
        r.sim.set_page(2 * band - 1)
        r.run(0.3)
    r.ready(2.0)
    r.run(1.4)
    return r


def unit_checks_v04(path):
    p = load(path, "w")
    all_forbidden = []
    all_moves = []
    all_scrolls = []

    def note(r):
        all_forbidden.extend(r.gui.forbidden)
        all_moves.extend(r.gui.moves)
        all_scrolls.extend(r.gui.events)

    def aim_on(r, max_s=1.5):
        r.hold(5, True)
        return r.until(lambda: r.app.aim is not None and r.app.aim.state == "on", max_s)

    def hz(r, b=4):
        r.gui.settle()
        return r.gui.bands[b]["Frequency"]

    def slow(r, n, k=2, gap=0.5, amount=1):
        for _ in range(n):
            r.turn(k, amount)
            r.run(gap)

    # V1 HIT: band 4 (+8.09 dB): 6 moves to the dot, ONE onto the Hz value, slow clicks = 1 px scrolls, pointer back
    r = rig4(p)
    check("V1 console ready on band 4", r.status()[:2] == ("ready", "Band 4"), r.status())
    m = r.mark()
    t0 = r.clock.t
    ok = aim_on(r)
    took = r.clock.t - t0
    g = r.gui
    check("V1 on the Hz value", ok, (r.app.aim and r.app.aim.state, r.logtext()[-600:]))
    check("V1 aim took ~0.75 s (still 0.2 + path + hover 0.35 + box 0.15)", 0.65 <= took <= 1.0, took)
    check("V1 7 pointer moves (6 to the dot, ONE onto the Hz value), no scroll yet", len(g.moves) == 7 and
          not g.events, (len(g.moves), len(g.events)))
    dot = (WIN_FRAME[0] + gx(1029.4), WIN_FRAME[1] + gy(8.09))
    check("V1 6th move on the dot", math.hypot(g.moves[5]["at"][0] - dot[0], g.moves[5]["at"][1] - dot[1]) < 0.01,
          (g.moves[5]["at"], dot))
    check("V1 7th move on the Hz value above the dot", math.hypot(g.moves[6]["at"][0] - (dot[0] - 6),
                                                                  g.moves[6]["at"][1] - (dot[1] - 62)) < 0.01,
          g.moves[6]["at"])
    check("V1 every move a plain move (type MOVED, no modifier)", all(x["type"] == MOVED_EV and x["flags"] == 0
                                                                      for x in g.moves), g.moves)
    f = r.fields()
    check("V1 strip: exact Hz on knob 2 + FINE", f[1][1] == "FREQ  band 4  FINE" and f[1][2] == "1029.4 Hz" and
          f[1][4] == "ready", f[1])
    check("V1 other knobs dimmed", all(f[i][4] == "busy" for i in (0, 2, 3)), [x[4] for x in f])
    check("V1 Fine key says on Hz", r.app.looks(r.clock.t)[2][4] == ("Fine", "on Hz", "down"),
          r.app.looks(r.clock.t)[2][4])
    f0 = hz(r)
    slow(r, 3)
    check("V1 3 slow clicks = 3 scrolls of +1 px, Command only, on the Hz value", [(e["amount"], e["flags"]) for e in
          g.events] == [(1, CMD)] * 3 and all(e["at"] == g.moves[6]["at"] for e in g.events), g.events)
    check("V1 Frequency +0.234 %", abs(hz(r) / f0 - 1.00078 ** 3) < 1e-6, hz(r) / f0)
    check("V1 no HUI knob message during Fine", r.knob_msgs(m) == [], r.knob_msgs(m))
    check("V1 strip shows the new exact Hz", r.fields()[1][2] == "%.5g Hz" % hz(r), (r.fields()[1], hz(r)))
    slow(r, 3, amount=-1)
    check("V1 3 clicks back = -1 px each, Frequency back", [e["amount"] for e in g.events[3:]] == [-1] * 3 and
          abs(hz(r) - f0) < 1e-9, (g.events[3:], hz(r), f0))
    r.hold(5, False)
    r.run(0.1)
    check("V1 let go: ONE move back home", len(g.moves) == 8 and tuple(g.pointer) == HOME, (len(g.moves), g.pointer))
    log = r.logtext()
    check("V1 log: aiming, on, off with pointer back", "FINE: aiming at band 4's Hz value (1029.4 Hz +8.09 dB" in log and
          "FINE: on band 4's Hz value (1029.4 Hz)" in log and "FINE off: band 4 - 6 scrolls (6 px)" in log and
          "pointer back where it was (300, 1200)" in log, log[-900:])
    check("V1 Fine key normal again, aim gone, status ready", r.app.aim is None and r.status()[0] == "ready" and
          r.app.looks(r.clock.t)[2][4] == ("Fine", "hold", "key"), (r.app.aim, r.status()))
    check("V1 nothing refused, no APP ERROR", r.refused == [] and "APP ERROR" not in log, r.refused)
    note(r)

    # V2 a cut (band 3, -7.84 dB): box BELOW the dot - Hz value at dot + (-10, +32)
    r = rig4(p, band=3)
    ok = aim_on(r)
    g = r.gui
    spot = g.spot(3)
    check("V2 cut: on the Hz value below the dot", ok and math.hypot(g.moves[6]["at"][0] - spot[0],
                                                                     g.moves[6]["at"][1] - spot[1]) < 0.01,
          (ok, g.moves[6:7], spot))
    f0 = hz(r, 3)
    slow(r, 2)
    check("V2 cut: Frequency +2 x 0.078 %, Gain untouched", abs(hz(r, 3) / f0 - 1.00078 ** 2) < 1e-6 and
          g.bands[3]["Gain"] == -7.84, (hz(r, 3) / f0, g.bands[3]["Gain"]))
    r.hold(5, False)
    r.run(0.1)
    check("V2 pointer back", tuple(g.pointer) == HOME, g.pointer)
    note(r)

    # V3 quick clicks: up to FINE_PX_FAST (4) px per click; scrolls of at most 8 px; one check per scroll
    r = rig4(p)
    aim_on(r)
    g = r.gui
    f0 = hz(r)
    for _ in range(6):
        r.turn(2, 1)
        r.run(0.05)
    r.run(1.0)
    px = sum(e["amount"] for e in g.events)
    check("V3 quick clicks: more pixels than clicks (1 + 5 x 4 = 21 px)", px == 21, [e["amount"] for e in g.events])
    check("V3 no scroll above 8 px", all(abs(e["amount"]) <= 8 for e in g.events), [e["amount"] for e in g.events])
    gaps = [b["t"] - a["t"] for a, b in zip(g.events, g.events[1:])]
    check("V3 scrolls at least FINE_CHECK_S apart (each one checked)", all(x >= 0.099 for x in gaps), gaps)
    check("V3 Frequency moved 21 x 0.078 %", abs(hz(r) / f0 - 1.00078 ** 21) < 1e-4, hz(r) / f0)
    r.hold(5, False)
    r.run(0.1)
    note(r)
    old = settings(p, FINE_PX_FAST=1)
    r = rig4(p)
    aim_on(r)
    for _ in range(6):
        r.turn(2, 1)
        r.run(0.05)
    r.run(1.0)
    check("V3 FINE_PX_FAST = 1: always 1 px per click", sum(e["amount"] for e in r.gui.events) == 6,
          [e["amount"] for e in r.gui.events])
    r.hold(5, False)
    r.run(0.1)
    note(r)
    settings(p, **old)

    # V4 down + inverted knob
    r = rig4(p)
    aim_on(r)
    f0 = hz(r)
    slow(r, 2, amount=-1)
    check("V4 left = down", [e["amount"] for e in r.gui.events] == [-1, -1] and hz(r) < f0, r.gui.events)
    r.hold(5, False)
    r.run(0.1)
    note(r)
    old = settings(p, KNOB_FREQUENCY=("Frequency", 1, 10, True))
    r = rig4(p)
    aim_on(r)
    slow(r, 1)
    check("V4 invert: right = down", [e["amount"] for e in r.gui.events] == [-1], r.gui.events)
    r.hold(5, False)
    r.run(0.1)
    note(r)
    settings(p, **old)

    # V5 clicks during the aim wait, then go out as soon as the pointer is on the Hz value
    r = rig4(p)
    r.hold(5, True)
    r.run(0.1)
    r.turn(2, 1)
    r.run(0.5)
    r.turn(2, 1)
    check("V5 nothing scrolled while aiming", r.gui.events == [], r.gui.events)
    r.until(lambda: r.app.aim.state == "on", 1.0)
    r.run(0.3)
    check("V5 the waiting clicks go out once on the Hz value (2 px)", sum(e["amount"] for e in r.gui.events) == 2,
          r.gui.events)
    r.hold(5, False)
    r.run(0.1)
    note(r)

    # V6 refusals: nothing moved, this hold = 1 HUI unit per click, the strip says why
    def refused(name, short, gui=None, band=4, before=None, text=None):
        r = rig4(p, gui=gui, band=band)
        if before:
            before(r)
        m = r.mark()
        r.hold(5, True)
        r.run(0.6)
        u0 = r.sim.band(band)["freq"]
        r.turn(2, 1)
        r.run(0.3)
        f = r.fields()
        log = r.logtext()
        check("V6 %s: nothing moved or scrolled" % name, r.gui.moves == [] and r.gui.events == [],
              (r.gui.moves, r.gui.events))
        check("V6 %s: HUI Fine instead (1 unit)" % name, r.app.aim is None and r.sim.band(band)["freq"] == u0 + 1 and
              r.knob_msgs(m) == [[0xB0, 0x49, 0x41]], (r.app.aim, r.sim.band(band)["freq"] - u0, r.knob_msgs(m)))
        check("V6 %s: strip note" % name, f[1][3] == "HUI Fine: " + short, f[1])
        check("V6 %s: log says why" % name, "This Fine hold works as in v0.3" in log and (text is None or text in log),
              log[-500:])
        r.hold(5, False)
        r.run(0.1)
        check("V6 %s: let go - still nothing moved" % name, r.gui.moves == [], r.gui.moves)
        note(r)
        return r

    refused("not a Bell", "not a Bell", gui={"shapes": {4: 3}}, text="band 4 is not a Bell or a Notch (Shape 3")  # rev 41
    # (rev 19: 0.00 dB is aimed since v0.9 - part F)
    refused("window size", "window size", gui={"frame": (807.0, 29.0, 1380.0, 950.0)}, text="1380 x 950 points")
    refused("two windows", "2+ windows", gui={"windows": 2}, text="2 Pro-Q 4 windows are open")
    refused("Pro Tools not in front", "PT not in front", gui={"front": False})
    spot4 = (WIN_FRAME[0] + gx(1029.4) - 6, WIN_FRAME[1] + gy(8.09) - 62)
    refused("covered Hz value", "covered", gui={"cover": (spot4[0] - 3, spot4[1] - 3, spot4[0] + 3, spot4[1] + 3)},
            text="at the Hz value: another window is there")
    refused("covered dot", "covered", gui={"cover": (spot4[0] + 3, spot4[1] + 59, spot4[0] + 9, spot4[1] + 65)},
            text="at the dot: another window is there")
    refused("button down", "button down", gui={"buttons": True})
    refused("Mac key held", "Mac key held", gui={"keys": SHIFT})
    refused("button state unreadable", "button unknown", gui={"hands_api": False})
    # (rev 19: +24 dB is aimed below its dot since v0.9 - part F)
    refused("dot off graph", "dot off graph", band=1, gui={"freqs": {1: 15.0}}, text="band 1's dot (x 71) is outside the graph")
    refused("dots too close", "dots too close", gui={"freqs": {5: 1032.0}, "gains": {5: 8.2}})

    def wiggle(r):
        r.gui.pointer_hook = lambda g: g.pointer.__setitem__(0, g.pointer[0] + 3.0)
    refused("mouse moving", "mouse moving", before=wiggle)

    # V7 mouse taken on the way to the dot: STOP at once, nothing more, pointer left, knob 2 ignored
    r = rig4(p)
    g = r.gui
    g.move_hooks[3] = lambda gg: gg.pointer.__setitem__(1, gg.pointer[1] + 40.0)
    r.hold(5, True)
    r.run(1.0)
    n = len(g.moves)
    check("V7 taken on the way: no move after the grab", n == 3, n)
    check("V7 red: Fine stopped", r.status()[:2] == ("red", "Fine stopped") and "you moved the mouse" in r.status()[2],
          r.status())
    r.turn(2, 1)
    r.run(0.3)
    check("V7 knob 2 ignored after the stop (no scroll, no HUI)", g.events == [] and r.knob_msgs() == [],
          (g.events, r.knob_msgs()))
    r.hold(5, False)
    r.run(0.1)
    check("V7 let go: pointer left where you have it", len(g.moves) == n and "left where it is" in r.logtext(),
          len(g.moves))
    check("V7 status ready again", r.status()[0] == "ready", r.status())
    note(r)

    # V8 mouse taken while on the Hz value (between clicks)
    r = rig4(p)
    aim_on(r)
    g = r.gui
    slow(r, 1)
    g.pointer[0] += 25.0
    r.run(0.05)
    slow(r, 2)
    check("V8 taken on the Hz value: no more scrolls", len(g.events) == 1 and r.app.aim.state == "taken",
          (len(g.events), r.app.aim and r.app.aim.state))
    r.hold(5, False)
    r.run(0.1)
    check("V8 pointer not moved back", len(g.moves) == 7, len(g.moves))
    note(r)

    # V9 button pressed during the hover: STOP, and never a move with the button down (= no drag)
    r = rig4(p)
    g = r.gui
    g.move_hooks[6] = lambda gg: setattr(gg, "buttons", True)
    r.hold(5, True)
    r.run(1.0)
    check("V9 button during the hover: stopped, no jump onto the Hz value", len(g.moves) == 6 and
          r.app.aim.state == "taken", (len(g.moves), r.app.aim and r.app.aim.state))
    r.hold(5, False)
    r.run(0.1)
    check("V9 no move back with the button down (no drag)", len(g.moves) == 6, len(g.moves))
    note(r)
    r = rig4(p)
    aim_on(r)
    g = r.gui
    g.buttons = True
    r.run(0.05)
    r.hold(5, False)
    r.run(0.1)
    check("V9 button while on the Hz value: let go moves nothing", len(g.moves) == 7 and "you have the mouse" in
          r.logtext(), (len(g.moves), r.logtext()[-300:]))
    note(r)

    # V9b button pressed BETWEEN two moves on the way: the next move would be a drag - none is sent
    r = rig4(p)
    g = r.gui
    g.move_hooks[2] = lambda gg: setattr(gg, "buttons", True)
    r.hold(5, True)
    r.run(1.0)
    check("V9b button on the way: no move after it (no drag)", len(g.moves) == 2 and r.app.aim.state == "taken",
          (len(g.moves), r.app.aim and r.app.aim.state))
    r.hold(5, False)
    r.run(0.1)
    check("V9b let go: still no move", len(g.moves) == 2, len(g.moves))
    note(r)
    # V9c button pressed and let go again while on the Hz value: stopped, and the pointer stays where it is
    r = rig4(p)
    aim_on(r)
    g = r.gui
    g.buttons = True
    r.run(0.05)
    g.buttons = False
    r.run(0.05)
    r.hold(5, False)
    r.run(0.1)
    check("V9c button pressed + released: pointer not moved back (you had the mouse)", len(g.moves) == 7 and
          r.app.aim is None, len(g.moves))
    note(r)

    # V10 wrong spot (rev 19: every spot): each test scroll moves Gain -> ONE opposite scroll, the next spot; after 4
    # spots stopped (red) "not found", Gain back exactly, pointer back on let go
    old = settings(p, HZ_SPOT=(-6.0, -48.0))
    r = rig4(p)
    aim_on(r)
    g = r.gui
    slow(r, 1)
    r.run(4.0)
    check("V10 4 spots, each test undone: +1 -1 x 4 (one click hunts all spots)", [e["amount"] for e in g.events] ==
          [1, -1] * 4, [e["amount"] for e in g.events])
    check("V10 Gain back exactly, Frequency untouched", abs(g.bands[4]["Gain"] - 8.09) < 1e-9 and
          g.bands[4]["Frequency"] == 1029.4, g.bands[4])
    check("V10 red: Fine stopped", r.status()[:2] == ("red", "Fine stopped"), r.status())
    log = r.logtext()
    check("V10 log: each spot undone, then STOPPED not found",
          "spot 1 of 4 (30 dB above) is not the Hz value - Band 4 Gain changed: '+8.09 dB' -> '+8.10 dB'" in log and
          log.count("UNDO: ONE opposite scroll sent - everything is back") == 4 and
          "FINE STOPPED: the Hz value was not found - 4 spots tested (30 dB above: Band 4 Gain moved, undone; 30 dB "
          "below: Band 4 Gain moved, undone; 12 dB above: Band 4 Gain moved, undone; 12 dB below: Band 4 Gain moved, "
          "undone)" in log, log[-1500:])      # rev 20: +8.09 at 12 dB = above first (the flip is at +8.83)
    check("V10 strip / status say Hz value not found", "Hz value not found" in r.status()[2], r.status())
    slow(r, 2)
    check("V10 knob 2 ignored after the stop", len(g.events) == 8, len(g.events))
    r.hold(5, False)
    r.run(0.1)
    check("V10 let go: pointer back", tuple(g.pointer) == HOME, g.pointer)
    check("V10 window line short (the spot list stays in the log)", any(
        e["text"] == "Fine STOPPED: the Hz value was not found - 4 spots tested" for e in r.app.events),
        [e["text"] for e in r.app.events])
    note(r)
    settings(p, **old)

    # V11 another band's Frequency moves on the Hz row -> undone, the other spots tried (each undone), stopped
    r = rig4(p, gui={"redirect": 2})
    aim_on(r)
    g = r.gui
    f2 = g.bands[2]["Frequency"]
    slow(r, 1)
    r.run(4.0)
    check("V11 other band moved -> undone, 4 spots, stopped", [e["amount"] for e in g.events] == [1, -1] * 4 and
          abs(g.bands[2]["Frequency"] - f2) < 1e-9 and abs(g.bands[4]["Gain"] - 8.09) < 1e-9 and
          r.app.aim.state == "stopped" and "not found - 4 spots tested (30 dB above: Band 2 Frequency moved, undone;"
          in r.logtext(), ([e["amount"] for e in g.events], r.app.aim.state, r.logtext()[-600:]))
    r.hold(5, False)
    r.run(0.1)
    note(r)

    # V12 too big a move (Command lost: 0.8 % per pixel) -> undone, stopped
    r = rig4(p, gui={"rate": 0.8})
    aim_on(r)
    g = r.gui
    f0 = hz(r)
    slow(r, 1)
    r.run(0.3)
    check("V12 0.8 %% per px -> undone + stopped", [e["amount"] for e in g.events] == [1, -1] and
          abs(hz(r) - f0) < 1e-9 and r.app.aim.state == "stopped" and "expected about 0.08 % per pixel" in r.logtext(),
          (g.events, hz(r) / f0, r.logtext()[-400:]))
    r.hold(5, False)
    r.run(0.1)
    note(r)

    # V13 scrolls that move nothing (rev 19: a spot's test that moves nothing = the next spot): 4 tests, then stopped
    # "not found", no undo (rev 21: each spot = test + ONE wake scroll of -20 (band 4 is above the middle) + the test
    # again - nothing moved, so nothing to scroll back and Pro-Q 4 not known to be awake: every spot gets one)
    r = rig4(p, gui={"swallow": 99})
    aim_on(r)
    slow(r, 6)
    r.run(5.0)
    check("V13 4 spots that moved nothing (test, wake scroll, test) -> stopped 'not found', no undo",
          [e["amount"] for e in r.gui.events] == [1, -20, 1] * 4 and r.app.aim.state == "stopped" and
          "the Hz value was not found - 4 spots tested (30 dB above: nothing moved, also after a 20 px wake scroll; 30 dB "
          "below: nothing moved, also after a 20 px wake scroll;" in r.logtext() and "UNDO" not in r.logtext(),
          ([e["amount"] for e in r.gui.events], r.app.aim.state, r.logtext()[-500:]))
    r.hold(5, False)
    r.run(0.1)
    note(r)
    # V13b after the hit the old rule still holds: FINE_NO_MOVE_STOP scrolls in a row that move nothing = stop
    r = rig4(p)
    r.gui.event_hooks[1] = lambda gg: setattr(gg, "swallow", 99)
    aim_on(r)
    slow(r, 6)
    check("V13b hit on spot 1, then 4 scrolls that moved nothing -> stopped", len(r.gui.events) == 5 and
          r.app.aim.state == "stopped" and "hit on spot 1 of 4" in r.logtext() and
          "4 scrolls in a row moved nothing" in r.logtext(), (len(r.gui.events), r.app.aim.state))
    r.hold(5, False)
    r.run(0.1)
    note(r)

    # V14 Pro-Q 4 reports late (0.15 s): no false stop, every pixel counted
    r = rig4(p, gui={"late": 0.15})
    aim_on(r)
    f0 = hz(r)
    for _ in range(4):
        r.turn(2, 1)
        r.run(0.12)
    r.run(1.0)
    check("V14 late values: no stop", r.app.aim.state == "on", (r.app.aim.state, r.logtext()[-400:]))
    px = sum(e["amount"] for e in r.gui.events)
    check("V14 Frequency moved as many pixels as sent", abs(hz(r) / f0 - 1.00078 ** px) < 1e-4 and px >= 4,
          (px, hz(r) / f0))
    r.hold(5, False)
    r.run(0.3)
    note(r)

    # V15-V17 the window moves / Pro Tools loses the front / a window covers the Hz value: stop before the scroll
    for name, change in (("window moved", lambda g: setattr(g, "frame", (817.0, 29.0, 1150.0, 793.0))),
                         ("Pro Tools not in front", lambda g: setattr(g, "front", False)),
                         ("covered", lambda g: setattr(g, "cover", (0.0, 0.0, 3000.0, 3000.0)))):
        r = rig4(p)
        aim_on(r)
        g = r.gui
        slow(r, 1)
        change(g)
        slow(r, 2)
        check("V15 %s: no scroll after it, stopped" % name, len(g.events) == 1 and r.app.aim.state == "stopped",
              (len(g.events), r.app.aim.state, r.logtext()[-300:]))
        r.hold(5, False)
        r.run(0.1)
        check("V15 %s: pointer back on let go" % name, tuple(g.pointer) == HOME, g.pointer)
        note(r)

    # V15b after a stop the hand takes the mouse, then lets go of Fine: the pointer is NOT moved back
    for name, hand in (("pointer moved", lambda g: g.pointer.__setitem__(0, g.pointer[0] + 60.0)),
                       ("button down", lambda g: setattr(g, "buttons", True))):
        r = rig4(p)
        aim_on(r)
        g = r.gui
        slow(r, 1)
        g.front = False
        slow(r, 1)
        check("V15b %s: stopped first" % name, r.app.aim.state == "stopped", r.app.aim.state)
        n = len(g.moves)
        hand(g)
        r.run(0.1)
        r.hold(5, False)
        r.run(0.1)
        check("V15b %s after the stop: let go moves nothing" % name, len(g.moves) == n and "left where it is" in
              r.logtext(), (len(g.moves), n, r.logtext()[-300:]))
        note(r)
    # V15c the hit test cannot tell any more AND the window moved: the frame check alone stops it
    r = rig4(p)
    aim_on(r)
    g = r.gui
    slow(r, 1)
    g.hit = "unknown"
    g.frame = (847.0, 29.0, 1150.0, 793.0)
    slow(r, 2)
    check("V15c window moved (hit test unsure): no scroll after it", len(g.events) == 1 and
          r.app.aim.state == "stopped" and "moved or changed size" in r.logtext(), (len(g.events), r.app.aim.state))
    r.hold(5, False)
    r.run(0.1)
    note(r)

    # V18 let go during the hover: pointer back at once, nothing scrolled
    r = rig4(p)
    r.hold(5, True)
    r.run(0.4)
    check("V18 hovering", r.app.aim.state == "hover", r.app.aim.state)
    r.turn(2, 1)
    r.hold(5, False)
    r.run(0.5)
    check("V18 let go mid-aim: back, nothing scrolled, no HUI", tuple(r.gui.pointer) == HOME and r.gui.events == [] and
          r.knob_msgs() == [] and r.app.aim is None, (r.gui.pointer, r.gui.events))
    note(r)

    # V19 let go while a scroll waits for its check: the check runs, then the pointer goes back
    r = rig4(p, gui={"redirect": 2})
    aim_on(r)
    r.turn(2, 1)
    r.run(0.02)
    r.hold(5, False)
    check("V19 pointer still on the Hz value while the check is due", tuple(r.gui.pointer) != HOME, r.gui.pointer)
    r.run(0.4)
    check("V19 the check still caught the bad change and undid it, then pointer back",
          [e["amount"] for e in r.gui.events] == [1, -1] and tuple(r.gui.pointer) == HOME and r.app.aim is None,
          (r.gui.events, r.gui.pointer))
    note(r)

    # V20 other knobs wait while Fine is on the Hz value; V21 band keys, swipes, presses, Fab Q4 refused
    r = rig4(p)
    aim_on(r)
    m = r.mark()
    r.turn(1, 1)
    r.turn(3, -2)
    r.push(1)
    r.key(2)
    r.swipe(790, 700)
    r.key(8)
    r.run(0.5)
    log = r.logtext()
    check("V20 other knobs: nothing sent", r.knob_msgs(m) == [] and r.gui.events == [], r.knob_msgs(m))
    check("V20 log says only knob 2 works", "knob 1 ignored - while Fine is on the Hz value only knob 2" in log, log[-600:])
    check("V21 band key / swipe / knob press / Fab Q4: nothing sent", [x for x in r.since(m) if x != PING_REPLY] == []
          and r.scroll_msgs(m) == [], r.since(m))
    check("V21 log says let go of Fine first", log.count("let go of Fine first (Fine is on Pro-Q 4's Hz value)") >= 3,
          log[-800:])
    r.hold(5, False)
    r.run(0.1)
    note(r)

    # V22 quit while Fine is on the Hz value: pointer back
    r = rig4(p)
    aim_on(r)
    r.app.release_fine(r.clock.t)
    check("V22 quit: pointer back", tuple(r.gui.pointer) == HOME and r.app.aim is None, r.gui.pointer)
    note(r)

    # V23 defaults: F5 / ALT/FINE off; no pointer kit = 1 HUI unit, no F5 / ALT
    check("V23 lines 38-39 off by default", p.FINE_SENDS_ALT_FINE is False and p.FINE_PRESSES_F5 is False)
    r = Rig(p)
    r.ready(2.0)
    m = r.mark()
    r.hold(5, True)
    u0 = r.sim.band(1)["freq"]
    for _ in range(4):
        r.turn(2, 1)
        r.run(0.05)
    r.hold(5, False)
    r.run(0.2)
    check("V23 no pointer: 1 unit per click, no F5 / ALT/FINE", r.sim.band(1)["freq"] == u0 + 4 and r.f5_msgs(m) == []
          and r.alt_msgs(m) == [], (r.sim.band(1)["freq"] - u0, r.f5_msgs(m), r.alt_msgs(m)))
    check("V23 log says why", "FINE on: 1 unit per click (no AX)" in r.logtext(), r.logtext()[-300:])
    for bad in ({"FINE_PX_SLOW": 0}, {"FINE_PX_FAST": 9}, {"FINE_PX_SLOW": 3, "FINE_PX_FAST": 2},
                {"FINE_BY_SCROLL": "yes"}):
        old = settings(p, **bad)
        check("V23 settings check %s" % bad, any("FINE_" in x for x in p.settings_problems()), p.settings_problems())
        settings(p, **old)

    # V24 FINE_BY_SCROLL False: v0.3's Fine although the pointer could aim
    old = settings(p, FINE_BY_SCROLL=False)
    r = rig4(p)
    m = r.mark()
    r.hold(5, True)
    r.run(1.0)
    r.turn(2, 1)
    r.run(0.2)
    check("V24 FINE_BY_SCROLL False: no pointer move, HUI 1 unit", r.gui.moves == [] and
          r.knob_msgs(m) == [[0xB0, 0x49, 0x41]], (r.gui.moves, r.knob_msgs(m)))
    r.hold(5, False)
    note(r)
    settings(p, **old)

    # V26 a value changes while the pointer moves: stop before any scroll
    r = rig4(p)
    g = r.gui
    g.move_hooks[4] = lambda gg: gg.bands[2].__setitem__("Gain", 9.5)
    r.hold(5, True)
    r.run(1.0)
    r.turn(2, 1)
    r.run(0.3)
    check("V26 change while moving: stopped, nothing scrolled", g.events == [] and r.app.aim.state == "stopped" and
          "changed while the pointer moved" in r.logtext(), (g.events, r.app.aim.state))
    r.hold(5, False)
    r.run(0.1)
    check("V26 pointer back", tuple(g.pointer) == HOME, g.pointer)
    note(r)

    # V27 stop when you stop: pixels waiting are capped; little goes out after the last click
    r = rig4(p)
    aim_on(r)
    g = r.gui
    for _ in range(12):
        r.turn(2, 3)
        r.run(0.01)
    t_last = r.clock.t
    r.run(2.0)
    after = [e for e in g.events if e["t"] > t_last]
    check("V27 waiting pixels capped: every pixel asked is sent or dropped (144)", r.app.aim.dropped > 0 and
          sum(e["amount"] for e in g.events) + r.app.aim.dropped == 144,
          (r.app.aim.dropped, sum(e["amount"] for e in g.events)))
    check("V27 after the last click: at most 5 more scrolls (~0.5 s)", len(after) <= 5, len(after))
    r.hold(5, False)
    r.run(0.1)
    check("V27 log counts the dropped pixels", "px dropped (clicks came faster than the checks)" in r.logtext(),
          r.logtext()[-300:])
    note(r)

    # V28 Fine pressed during a band change: aims once the console is ready on the new band
    r = rig4(p, band=1)
    r.key(2)
    r.hold(5, True)
    ok = r.until(lambda: r.app.aim is not None and r.app.aim.state == "on", 2.0)
    check("V28 aims after the band change, on band 2", ok and r.app.aim.band == 2, (ok, r.app.aim and r.app.aim.band))
    r.hold(5, False)
    r.run(0.1)
    note(r)

    # V29 the console leaves the band (window switch / page change): stop before the next scroll
    r = rig4(p)
    aim_on(r)
    slow(r, 1)
    r.sim.set_page(9)
    r.run(0.3)
    slow(r, 1)
    check("V29 page changed: no scroll, stopped", len(r.gui.events) == 1 and r.app.aim.state == "stopped",
          (len(r.gui.events), r.app.aim.state))
    r.hold(5, False)
    r.run(0.1)
    note(r)

    # V30 an error inside Fine: stopped, nothing more scrolled, the app goes on; pointer back on let go
    r = rig4(p)
    aim_on(r)
    def boom(*a):
        raise RuntimeError("boom")
    r.app.aim.check_changes = boom
    slow(r, 3)
    check("V30 app error: one scroll, then stopped", len(r.gui.events) == 1 and r.app.aim.state == "stopped" and
          "APP ERROR in Fine" in r.logtext(), (len(r.gui.events), r.app.aim.state))
    r.hold(5, False)
    r.run(0.1)
    check("V30 pointer back, app ready", tuple(r.gui.pointer) == HOME and r.status()[0] == "ready", r.status())
    note(r)

    # V31 Pro Tools gone mid-way (reads fail): stopped, pointer back
    r = rig4(p)
    aim_on(r)
    slow(r, 1)
    r.gui.dead = True
    slow(r, 1)
    check("V31 Pro-Q 4 unreadable: stopped", r.app.aim.state == "stopped" and len(r.gui.events) <= 2,
          (r.app.aim.state, len(r.gui.events)))
    r.hold(5, False)
    r.run(0.1)
    note(r)

    # V32 a second Fine hold aims again (the pointer was put back)
    r = rig4(p)
    aim_on(r)
    slow(r, 1)
    r.hold(5, False)
    r.run(0.3)
    ok = aim_on(r)
    slow(r, 1)
    r.hold(5, False)
    r.run(0.1)
    check("V32 second hold: aims again (14 + 2 moves), 2 scrolls", ok and len(r.gui.moves) == 16 and
          len(r.gui.events) == 2, (ok, len(r.gui.moves), len(r.gui.events)))
    note(r)

    # V25 safety over EVERY v0.4 scenario: never a button / drag / warp / key; moves plain; scrolls pixel + Command
    check("V25 never a button, drag, warp or key (all scenarios)", all_forbidden == [], all_forbidden[:5])
    check("V25 every pointer move plain (MOVED, flags 0)", all(x["type"] == MOVED_EV and x["flags"] == 0
                                                               for x in all_moves), [x for x in all_moves
                                                                                     if x["flags"] != 0][:3])
    check("V25 every scroll: pixel, Command only, at most 8 px - or a wake scroll's 20 px (rev 21)", all(
        e["unit"] == 0 and e["flags"] == CMD and (1 <= abs(e["amount"]) <= 8 or abs(e["amount"]) == 20)
        for e in all_scrolls), [e for e in all_scrolls if e["flags"] != CMD or not (
            1 <= abs(e["amount"]) <= 8 or abs(e["amount"]) == 20)][:3])
    big = [i for i, e in enumerate(all_scrolls) if abs(e["amount"]) == 20]
    check("V25 two 20 px scrolls in a row are always a wake scroll and its way back / undo (opposite) (rev 21)",
          all(all_scrolls[i]["amount"] == -all_scrolls[i + 1]["amount"] for i in big if i + 1 in big), big[:8])
    check("V25 scenarios ran", len(all_moves) > 150 and len(all_scrolls) > 40, (len(all_moves), len(all_scrolls)))


# ---- Part X, v0.5: the user's layout, Dynamics mode, the Bands picker, AX steps off the worker --------------
class FakeAxWorld5(FakeAxWorld):
    """v0.1's fake AX tree + Shape steps (one shape per step, STOPS at the first / last shape - no wrap, round 22),
    the Dynamics parameters (0-719, 5 units per step) and switches (0 / 1), AXValueDescription texts; every step is
    recorded with the clock time and the thread it ran on."""
    PARAMS = FakeAxWorld.PARAMS + ("Dynamic Range", "Threshold", "Attack", "Release", "Spectral Enabled",
                                   "Dynamics Enabled", "Side Chain Audition", "Dynamics Auto")
    EXTRA = {"Dynamic Range": 360, "Threshold": 719, "Attack": 360, "Release": 360, "Spectral Enabled": 0,
             "Dynamics Enabled": 1, "Side Chain Audition": 0, "Dynamics Auto": 1}
    SWITCHES = ("Spectral Enabled", "Dynamics Enabled", "Side Chain Audition")
    # Pro Tools' AXValueDescription of "Band n Shape" 0-9 (round 35b, 2026-12-05; one more step at All Pass did not move)
    SHAPE_TEXTS = ["Bell", "Low Shelf", "Low Cut", "High Shelf", "High Cut", "Notch", "Band Pass", "Tilt Shelf",
                   "Flat Tilt", "All Pass"]

    def __init__(self, sim, clock=None, **kw):
        FakeAxWorld.__init__(self, sim, **kw)
        self.clock = clock
        self.times = []
        self.threads = []
        self.untouched = {}       # name -> text shown until the parameter is first stepped (Pro-Q 4's off-grid start)
        self.touched = set()

    def value(self, el):
        name = el.kw["name"]
        if name in self.EXTRA:
            return self.sim.band(el.kw["band"], el.kw["track"]).setdefault(name, self.EXTRA[name])
        return FakeAxWorld.value(self, el)

    def desc(self, el):
        name, v = el.kw["name"], self.value(el)
        if name in self.untouched and (el.kw["band"], el.kw["track"], name) not in self.touched:
            return self.untouched[name]
        if name == "Shape":
            return self.SHAPE_TEXTS[int(v)]
        if name == "Frequency":
            return "%.5g Hz" % (10.0 * 3000.0 ** (v / 719.0))
        if name == "Dynamic Range":
            return "%+.2f dB" % (-30 + v * 60.0 / 719)
        if name in self.SWITCHES:
            return "On" if v else "Off"
        return "%g %%" % round(v * 100.0 / 719, 1)

    def copy(self, el, name, _none):
        if name == "AXValueDescription" and not isinstance(el, tuple) and el.kind == "param" and \
                el.gen == self.gen and el.kw["band"]:
            return (0, self.desc(el))
        return FakeAxWorld.copy(self, el, name, _none)

    def perform(self, el, action):
        rc = FakeAxWorld.perform(self, el, action)
        if rc != 0:
            return rc
        self.times.append(self.clock.t if self.clock else time.perf_counter())
        self.threads.append(threading.current_thread().name)
        name = el.kw["name"]
        self.touched.add((el.kw["band"], el.kw["track"], name))
        s = self.sim.band(el.kw["band"], el.kw["track"])
        d = 1 if action == "AXIncrement" else -1
        if name == "Shape":
            s["shape"] = max(0, min(len(self.sim.SHAPES) - 1, s["shape"] + d))
        elif name in self.SWITCHES:
            s[name] = max(0, min(1, self.value(el) + d))
        elif name in self.EXTRA:
            s[name] = max(0, min(719, self.value(el) + 5 * d))
        return 0

    def stepped(self, name):
        return [a for tr, n, a in self.steps if n == name]


def rig5(p, used=(1, 2, 3, 4, 5), band=1, **kw):
    r = Rig(p, **kw)
    r.axw = FakeAxWorld5(r.sim, clock=r.clock)
    for b in range(1, 25):
        r.sim.band(b)["used"] = b in used
    r.app = p.App(r.sender, r.clock, r.log, front_app=lambda: r.front_name, ax=p.Ax(r.axw.api()))
    r.ready(2.0)
    if band != 1:
        r.sim.set_page(2 * band - 1)
        r.run(0.3)
        r.ready(2.0)
    r.run(1.4)
    return r


def unit_checks_v05(path):
    p = load(path, "x", "v0.5")

    def keys(r):
        return r.app.looks(r.clock.t)[2]

    def page(r):
        return r.sim.page

    # X1 settings: the shipped v0.5 layout passes; broken tables are caught
    check("X1 shipped settings pass", p.settings_problems() == [] and p.KNOB_4 == "shape" and
          p.KEY_ACTIONS[8] == "mode" and p.KEY_ACTIONS_DYNAMICS[6] == "audition", p.settings_problems())
    for name, value, needle in (("KEY_ACTIONS_DYNAMICS", {1: "band 1"}, "both need a \"mode\""),
                                ("KEY_ACTIONS_DYNAMICS", {5: "fine", 8: "mode"}, "no \"fine\" key"),
                                ("KNOB_4", "slop", "KNOB_4 must be"),
                                ("KNOB_ATTACK", ("Attack", 2, 21, False), "Attack: slow and fast"),     # rev 24: 20
                                ("FAB_Q4_HOLD_S", 0.1, "FAB_Q4_HOLD_S")):
        old = settings(p, **{name: value})
        check("X1 settings catch %s %r" % (name, value), any(needle in x for x in p.settings_problems()),
              p.settings_problems())
        settings(p, **old)

    # X2 Standard keys as on the user's sheet; the Mode key shows the mode and the console's state
    r = rig5(p)
    k = keys(r)
    check("X2 Standard key titles (rev 33: key 8 names the mode)",
          [x[0] for x in k] == ["Band 1", "Bands", "On/Off", "Solo", "Fine", "Range", "", "Standard"], [x[0] for x in k])
    check("X2 Mode key (rev 33, v0.9.14): 'Standard', no sub line, dark when ready (no green), MODE_KEY_FONT",
          k[7] == ("Standard", "", "key", None, p.MODE_KEY_FONT), k[7])
    f = r.fields()
    check("X2 strip: knob 4 = SHAPE (value from AX), bottoms On/Off / Solo", f[3][1].startswith("SHAPE  band 1") and
          f[3][2] == "Bell" and f[0][3].startswith("On/Off:") and f[1][3].startswith("Solo:"), f)

    # X3 keys 3 / 4 = SELECT 1 / 3 (On/Off, Solo) on the band page; knob presses do nothing now
    m = r.mark()
    r.key(3)
    r.run(0.2)
    r.key(4)
    r.run(0.2)
    r.push(1)
    r.push(3)
    r.run(0.2)
    check("X3 key 3 = SELECT 1, key 4 = SELECT 3, presses nothing", r.ports_pressed(m) == [2, 4] and
          r.sim.band(1)["en"] is False and r.sim.band(1)["solo"] is True, r.ports_pressed(m))
    r.key(3)
    r.key(4)
    r.run(0.2)

    # X4 key 1 from band 5, bands 2 / 3 / 5 in use: rev 26 (v0.9.7) band 1 is added and the knobs go there (v0.9.6:
    # the first band in use, band 2); X4b band 1 in use: key 1 from band 5 = band 1
    r4 = rig5(p, used=(2, 3, 5), band=5)
    r4.key(1)
    r4.run(1.5)
    check("X4 key 1, band 1 unused: added (Used 1) and the knobs go there (page 1)", page(r4) == 1 and
          r4.sim.band(1)["used"] and "NEW BAND (key 1): band 1 switched on in Pro-Q 4 (in use before: 2, 3, 5)" in
          r4.logtext(), (page(r4), r4.logtext()[-500:]))
    r4 = rig5(p, used=(1, 3, 5), band=5)
    r4.key(1)
    r4.run(1.0)
    check("X4b key 1, band 1 in use: band 5 -> 1, nothing added", page(r4) == 1 and
          "BAND 1 (key 1): band 5 -> 1" in r4.logtext() and "NEW BAND" not in r4.logtext(), (page(r4), r4.logtext()[-400:]))

    # X5 knob 4 = Shape: one AX step per click, on the stepper, no HUI knob message
    m = r.mark()
    r.turn(4, 1)
    r.run(0.2)
    check("X5 knob 4 = one AXIncrement on Shape, no HUI", r.axw.stepped("Band 1 Shape") == ["AXIncrement"] and
          r.sim.band(1)["shape"] == 1 and r.knob_msgs(m) == [], (r.axw.steps[-3:], r.knob_msgs(m)))
    check("X5 strip shows the new shape", r.fields()[3][2] == FakeAxWorld5.SHAPE_TEXTS[1], r.fields()[3])
    # X6 clicks during a step are dropped (one shape per click)
    n0 = len(r.axw.stepped("Band 1 Shape"))
    r.turn(4, 1)
    r.turn(4, 1)
    r.run(0.01)
    r.turn(4, 1)
    r.run(0.3)
    check("X6 clicks while a Shape step waits are dropped", len(r.axw.stepped("Band 1 Shape")) == n0 + 1 and
          r.sim.band(1)["shape"] == 2 and r.app.counts["shape clicks dropped"] == 2,
          (r.axw.stepped("Band 1 Shape"), r.app.counts["shape clicks dropped"]))
    # X7 the ends: at the last shape one step finds the end, then no more steps that way; at Bell no step down
    r.sim.band(1)["shape"] = len(r.sim.SHAPES) - 1
    r.run(1.2)
    n0 = len(r.axw.steps)
    r.turn(4, 1)
    r.run(0.3)
    r.turn(4, 1)
    r.run(0.3)
    check("X7 last shape: one step finds the end, the next click sends nothing", len(r.axw.steps) == n0 + 1 and
          "at the top" in r.logtext(), r.axw.steps[n0:])
    r.turn(4, -1)
    r.run(0.3)
    check("X7 down from the last shape works", r.axw.steps[-1][2] == "AXDecrement" and
          r.sim.band(1)["shape"] == len(r.sim.SHAPES) - 2, r.axw.steps[-1])
    r.sim.band(1)["shape"] = 0
    r.run(1.2)
    n0 = len(r.axw.steps)
    r.turn(4, -1)
    r.run(0.3)
    check("X7 at Bell (0): no step down", len(r.axw.steps) == n0, r.axw.steps[n0:])

    # X8 Fine held (no pointer here = HUI Fine): knob 4 = Slope over HUI at Slope's own speed, knob 2 1 unit, no Shape
    m = r.mark()
    n0 = len(r.axw.steps)
    r.hold(5, True)
    r.run(0.3)
    r.turn(4, 1)
    r.run(0.6)
    r.turn(2, 1)
    r.run(0.3)
    km = r.knob_msgs(m)
    check("X8 Fine + knob 4 = Slope (5 units, HUI), knob 2 = 1 unit, no AX step", [0xB0, 0x4B, 0x45] in km and
          [0xB0, 0x49, 0x41] in km and len(r.axw.steps) == n0, (km, r.axw.steps[n0:]))
    check("X8 strip field 4 = SLOPE while Fine is held", r.fields()[3][1].startswith("SLOPE"), r.fields()[3])
    # X12 no mode change while Fine is held
    r.key(8)
    r.run(0.1)
    check("X12 Mode refused while Fine is held", r.app.mode == "standard" and "MODE ignored - let go of Fine" in
          r.logtext(), r.app.mode)
    r.hold(5, False)
    r.run(0.3)

    # X9 Mode tap: Dynamics and back; key titles follow
    r.key(8)
    r.run(0.1)
    k = keys(r)
    check("X9 tap = Dynamics; keys 5-7 Spectral / Audition / Bypass Dynamics; key 8 says 'Dynamics' (rev 33)",
          r.app.mode == "dynamics" and [x[0] for x in k[4:]] == ["Spectral", "Audition", "Byp Dyn", "Dynamics"] and
          k[7][1] == "", k)
    r.run(0.3)
    f = r.fields()
    check("X30 Dynamics strip: titles, AX values, switch bottoms", [x[1].split()[0] for x in f] ==
          ["DYN", "THRESHOLD", "ATTACK", "RELEASE"] and f[0][2].endswith("dB") and f[0][3] == "Dynamics: on" and
          f[1][3] == "Spectral: off" and f[2][3] == "Audition: off", f)
    check("X30 log: the Dynamics value texts (round 35)", "AX VALUES band 1: Dynamic Range 360 '+0.04 dB'" in r.logtext()
          and "Dynamics Auto 1" in r.logtext(), [l for l in r.logtext().splitlines() if "AX VALUES" in l][:2])
    # X13 Dynamics knobs = AX steps on the four parameters, never HUI
    m = r.mark()
    for kn in (1, 2, 3, 4):
        r.turn(kn, 1 if kn != 2 else -1)
        r.run(0.6)
    b = r.sim.band(1)
    check("X13 knobs 1-4 = Dynamic Range / Threshold / Attack / Release by AX, no HUI", r.knob_msgs(m) == [] and
          (b["Dynamic Range"], b["Threshold"], b["Attack"], b["Release"]) == (365, 714, 365, 365),
          (b, r.knob_msgs(m)))
    # X16 Threshold at the top (719): no step up
    r.run(1.2)
    b["Threshold"] = 719
    r.run(1.2)
    n0 = len(r.axw.steps)
    r.turn(2, 1)
    r.run(0.3)
    check("X16 Threshold at 719: no step up", len(r.axw.steps) == n0, r.axw.steps[n0:])
    # X14 a fast twist: waiting steps capped (stop when you stop)
    n0 = len(r.axw.stepped("Band 1 Attack"))
    for _ in range(6):
        r.turn(3, 3)
        r.run(0.05)
    t_stop = r.clock.t
    r.run(0.6)
    done = r.axw.stepped("Band 1 Attack")[n0:]
    late = [x for x in r.axw.times if x > t_stop + 0.11]       # rev 24 (v0.9.5, line 68 = 1): 1 waiting + 1 running
    check("X14 fast twist (line 68 = 1): 5-7 steps for 18 clicks in 6 reports, none later than 2 x 50 ms after the "
          "last report", 5 <= len(done) <= 7 and not late, (len(done), late, r.app.stepper.dropped))
    # X15 a change of direction drops the waiting steps (rev 24: with line 68 = 4 for this scenario - at 1 the running
    # step leaves nothing waiting to drop; the shipped 1 is part QS)
    old = settings(p, AX_WAITING_MAX=4)
    r.turn(3, 3)
    r.run(0.001)
    r.turn(3, -1)
    r.run(0.5)
    settings(p, **old)
    tail = r.axw.stepped("Band 1 Attack")[-2:]
    check("X15 direction change: the old waiting steps are dropped", tail[-1] == "AXDecrement" and
          r.axw.stepped("Band 1 Attack").count("AXDecrement") == 1, r.axw.stepped("Band 1 Attack")[-5:])
    # X17 / X18 Spectral and Bypass Dynamics toggle (read back, shown on the key)
    r.key(5)
    r.run(0.2)
    k = keys(r)
    check("X17 key 5 = Spectral on (read back, key 'on')", b["Spectral Enabled"] == 1 and k[4][1] == "on" and
          "Band 1 Spectral Enabled = 1" in r.logtext(), (b.get("Spectral Enabled"), k[4]))
    r.key(5)
    r.run(0.2)
    check("X17 again = off", b["Spectral Enabled"] == 0 and keys(r)[4][1] == "off", keys(r)[4])
    r.key(7)
    r.run(0.2)
    check("X18 key 7 = Dynamics Enabled over (1 -> 0): the key shows bypass 'on'", b["Dynamics Enabled"] == 0 and
          keys(r)[6][1] == "on", keys(r)[6])
    r.key(7)
    r.run(0.2)
    check("X18 again = Dynamics Enabled 1: bypass 'off'", b["Dynamics Enabled"] == 1 and keys(r)[6][1] == "off",
          keys(r)[6])
    # X19 Audition while held
    r.hold(6, True)
    r.run(0.2)
    on = b["Side Chain Audition"]
    look = keys(r)[5]
    r.hold(6, False)
    r.run(0.2)
    check("X19 Audition on while key 6 is held, off when let go", on == 1 and look[1] == "ON" and
          b["Side Chain Audition"] == 0, (on, look, b["Side Chain Audition"]))
    # X20 Audition held + Mode tap: off; X21 held + swipe to the next band: off
    r.hold(6, True)
    r.run(0.2)
    r.key(8)
    r.run(0.3)
    check("X20 Audition off at a mode change", r.app.mode == "standard" and b["Side Chain Audition"] == 0 and
          "AUDITION off (mode change)" in r.logtext(), b)
    r.hold(6, False)
    r.key(8)
    r.run(0.3)
    r.hold(6, True)
    r.run(0.2)
    r.swipe(782, 720)
    r.run(1.0)
    check("X21 Audition off at a band change", page(r) == 3 and b["Side Chain Audition"] == 0 and
          "AUDITION off (band change)" in r.logtext(), (page(r), b["Side Chain Audition"]))
    r.hold(6, False)
    r.run(0.2)
    # X22 Audition held at quit: switched off right there
    r.hold(6, True)
    r.run(0.2)
    b2 = r.sim.band(2)
    was = b2["Side Chain Audition"]
    r.app.release_fine(r.clock.t)
    check("X22 quit with Audition held: off at once", was == 1 and b2["Side Chain Audition"] == 0 and
          "AUDITION off (quit)" in r.logtext(), (was, b2["Side Chain Audition"]))

    # X23 the Bands picker: keys = bands in use + Hz, current green, knobs wait, a key picks + closes
    r = rig5(p)
    r.key(2)
    r.run(0.05)
    k = keys(r)
    f = r.fields()
    check("X23 picker: keys 1-5 = bands in use with Hz, band 1 green, keys 6-8 = unused bands 6-8 (v0.6.2)",
          [x[0] for x in k] == ["Band %d" % n for n in range(1, 9)] and k[0][2] == "ready" and k[1][2] == "key" and
          k[0][1].endswith("Hz") and [x[2] for x in k[5:]] == ["unused"] * 3, k)
    check("X23 picker: strip fields 1-3 = unused bands 9-11, field 4 = Back", [x[2] for x in f] ==
          ["Band 9", "Band 10", "Band 11", "Back"] and f[0][4] == "unused", f)
    m = r.mark()
    n0 = len(r.axw.steps)
    r.turn(1, 1)
    r.turn(4, 1)
    r.push(1)
    r.run(0.3)
    check("X23 picker: knobs and presses wait", r.knob_msgs(m) == [] and len(r.axw.steps) == n0 and
          r.ports_pressed(m) == [], r.since(m))
    r.key(3)
    r.run(1.0)
    check("X23 key 3 in the picker = band 3, picker closed", r.app.picker is None and page(r) == 5, page(r))
    # X24 Back (strip field 4)
    r.key(2)
    r.run(0.05)
    r.do(("touch", "SHORT", {"x": 700, "y": 50}))
    r.run(0.5)
    check("X24 Back closes, no band change", r.app.picker is None and page(r) == 5, page(r))
    # X25 13 bands in use: 11 per view, swipe = next 11, strip field taps = slots 9-11
    r = rig5(p, used=tuple(range(1, 14)))
    r.key(2)
    r.run(0.05)
    f = r.fields()
    check("X25 13 bands: fields 1-3 = bands 9-11, field 4 says 1-11 of 24", [x[2] for x in f[:3]] ==
          ["Band 9", "Band 10", "Band 11"] and "of 24" in f[3][3], f)
    r.swipe(782, 720)
    r.run(0.05)
    k = keys(r)
    check("X25 swipe = bands 12-19 (12-13 in use, 14 unused)", [x[0] for x in k[:3]] == ["Band 12", "Band 13", "Band 14"]
          and [x[2] for x in k[:3]] == ["key", "key", "unused"], k)
    r.swipe(782, 720)
    r.run(0.05)
    k = keys(r)
    check("X25 swipe again = bands 23-24, the rest empty", [x[0] for x in k[:3]] == ["Band 23", "Band 24", ""], k)
    r.do(("touch", "SHORT", {"x": 100, "y": 50}))
    r.run(0.05)
    check("X25 empty field: picker stays", r.app.picker is not None and "is empty" in r.logtext(), None)
    r.swipe(782, 720)
    r.run(0.05)
    check("X25 no swipe past band 24", r.app.picker is not None and r.app.picker["first"] == 22 and
          "no more bands (band 24 is the last)" in r.logtext(), r.app.picker["first"])
    r.swipe(20, 90)
    r.run(0.05)
    r.swipe(20, 90)
    r.run(0.05)
    r.do(("touch", "SHORT", {"x": 300, "y": 50}))
    r.run(2.5)
    check("X25 field 2 = band 10", r.app.picker is None and page(r) == 19, page(r))
    # X26 picker refused while Fine is held
    r.hold(5, True)
    r.run(0.1)
    r.key(2)
    r.run(0.1)
    check("X26 no picker while Fine is held", r.app.picker is None, None)
    r.hold(5, False)
    r.run(0.2)
    # X27 picker closes when another Pro-Q 4 window comes to the front
    r.key(2)
    r.run(0.05)
    r.axw.windows = [("TR 2", "a")]
    r.sim.switch_window("TR 2")
    r.run(2.0)
    check("X27 window switch closes the picker", r.app.picker is None and "another Pro-Q 4 window" in r.logtext(),
          r.app.picker)

    # X28 no AX: Dynamics mode refused, picker = bands 1-11 of all 24
    r = Rig(p)
    r.ready(2.0)
    r.run(1.4)
    r.key(8)
    r.run(0.1)
    check("X28 no AX: Mode stays Standard", r.app.mode == "standard" and "Dynamics mode needs AX" in r.logtext(), None)
    r.key(2)
    r.run(0.05)
    check("X28 no AX: picker shows bands 1-8 on the keys", [x[0] for x in keys(r)] ==
          ["Band %d" % n for n in range(1, 9)], keys(r))
    r.do(("touch", "SHORT", {"x": 700, "y": 50}))
    m = r.mark()
    r.turn(4, 1)
    r.run(0.3)
    check("X28 no AX: knob 4 says why, sends nothing", r.knob_msgs(m) == [] and "KNOB 4 Shape ignored - no AX" in
          r.logtext(), r.knob_msgs(m))

    # X10 Mode key held 1 s = Fab Q4 (in Parameter mode: no INSERT/PARAM press - it is a toggle), mode unchanged
    r = rig5(p)
    m = r.mark()
    r.hold(8, True)
    r.run(0.5)
    mid = keys(r)[7]
    r.run(0.7)
    r.hold(8, False)
    r.run(0.2)
    check("X10 Mode held 1 s = Fab Q4, mode stays", r.app.mode == "standard" and "MODE key held" in r.logtext() and
          "FAB Q4: in Parameter mode" in r.logtext() and 0 not in r.ports_pressed(m) and mid[1] == "hold: Fab Q4",
          (mid, r.ports_pressed(m)))
    # X10b ... and in Insert mode it presses INSERT/PARAM
    r.sim.button(0)
    r.run(0.05)
    r.app.fix_failed_row1 = r.sim.shown[0] + r.sim.shown[1] + r.sim.shown[2] + r.sim.shown[3]
    m = r.mark()
    r.hold(8, True)
    r.run(1.1)
    r.hold(8, False)
    r.run(0.5)
    check("X10b Mode held in Insert mode = INSERT/PARAM pressed", 0 in r.ports_pressed(m), r.ports_pressed(m))

    # X36 the red banner names the Mode key (there is no Fab Q4 key in the v0.5 layout)
    r.app.travel_failed = "page 3 - press Fab Q4"
    banner = r.app.looks(r.clock.t)[0]
    r.app.travel_failed = None
    check("X36 red banner: 'hold Mode 1 s (= Fab Q4)'", banner is not None and "hold Mode 1 s (= Fab Q4)" in banner[1],
          banner)
    # X31 Fine on the Hz value + knob 4 = Slope over HUI (D8): scrolls go on, no stop, no undo
    p4 = load(path, "x4", "v0.5")
    r = rig4(p4)
    g = r.gui
    orig = r.sim.knob

    def knob(k, steps):
        orig(k, steps)
        if k == 4:
            g.bands[4]["Slope"] += steps
    r.sim.knob = knob
    r.hold(5, True)
    ok = r.until(lambda: r.app.aim is not None and r.app.aim.state == "on", 1.5)
    f0 = g.bands[4]["Frequency"]
    for _ in range(3):
        r.turn(2, 1)
        r.run(0.5)
    m = r.mark()
    r.turn(4, 1)
    r.run(0.5)
    for _ in range(3):
        r.turn(2, 1)
        r.run(0.5)
    aim = r.app.aim
    check("X31 Fine + knob 4: Slope over HUI, scrolls go on, no stop", ok and [0xB0, 0x4B, 0x45] in r.knob_msgs(m) and
          aim is not None and aim.state == "on" and len(g.events) == 6 and g.bands[4]["Frequency"] > f0 and
          "FINE STOPPED" not in r.logtext(), (ok, r.knob_msgs(m), aim and aim.state, len(g.events)))
    # X35 Slope, then a pause longer than the grace time, then a scroll: the new snapshot already has the new Slope
    r.turn(4, 1)
    r.run(1.6)
    r.turn(2, 1)
    r.run(0.5)
    check("X35 Slope + a long pause + a scroll: no stop (snapshot taken after Slope)", r.app.aim is not None and
          r.app.aim.state == "on" and "FINE STOPPED" not in r.logtext(), r.app.aim and r.app.aim.state)
    # X32 a LATE Slope change (shows only at the next scroll) is not a reason to stop
    late = [0]
    origpost = g.post

    def post(ev):
        if late[0]:
            g.bands[4]["Slope"] += late[0]
            late[0] = 0
        return origpost(ev)
    g.post = post
    r.sim.knob = orig
    r.turn(4, 1)
    late[0] = 5
    r.run(0.4)
    r.turn(2, 1)
    r.run(0.5)
    check("X32 late Slope change during the grace time: no stop", r.app.aim is not None and r.app.aim.state == "on" and
          "FINE STOPPED" not in r.logtext(), r.app.aim and r.app.aim.state)
    r.hold(5, False)
    r.run(0.5)
    check("X31 FINE off summary counts the Slope units", "Slope 15 units over HUI" in r.logtext(),
          [l for l in r.logtext().splitlines() if "FINE off" in l][-1:])
    # X33 Slope while Fine is still aiming: ignored (no message)
    r.hold(5, True)
    r.run(0.05)
    m = r.mark()
    r.turn(4, 1)
    r.run(1.0)
    check("X33 knob 4 while Fine aims: ignored", [x for x in r.knob_msgs(m) if x[1] == 0x4B] == [] and
          "Fine is still aiming" in r.logtext(), r.knob_msgs(m))
    r.hold(5, False)
    r.run(0.5)
    # X34 Fine down drops waiting AX steps and waits for the AX thread
    r = rig5(p)
    r.turn(4, 1)
    r.app.stepper.steps(("knob", 9), r.app.ax_cache["params"]["Band 1 Q"], "Band 1 Q", 3, 4, {"band": 1, "entry": 0})
    r.hold(5, True)
    r.run(0.4)
    check("X34 Fine down: waiting AX steps dropped", r.axw.stepped("Band 1 Q") == [] and r.app.stepper.idle(),
          r.axw.stepped("Band 1 Q"))
    r.hold(5, False)


def unit_checks_v051(path):
    """Part Z (v0.5.1): the Pro-Q 4 test (Terminal t) - the app presses its own keys and turns its own knobs."""
    p = load(path, "z", "v0.5")

    def qtest(r, band=None, parts=None):
        q = queue.Queue()
        with contextlib.redirect_stdout(r.out):
            q.put(r.app.pq4_test_start(r.clock.t, band, parts))
        return q.get_nowait()

    def res(r):
        return [l.split("] ", 1)[1] for l in r.logtext().splitlines() if "PQ4 TEST" in l or l.split("] ", 1)[-1]
                .startswith("  ")]

    # Z1 the whole test on band 4: every part reads Pro-Q 4 back, every value ends where it started
    r = rig5(p)
    m = r.mark()
    check("Z1 started", qtest(r, 4) == "" and r.app.qtest is not None)
    done = r.until(lambda: r.app.qtest is None, 120.0)
    L = res(r)
    text = "\n".join(L)
    check("Z1 finished", done and "PQ4 TEST: done." in text, L[-4:])
    check("Z1 v0.6 window: the last event = the test's end", r.app.events and
          r.app.events[-1]["text"] == "Pro-Q 4 test: every value back", [e["text"] for e in r.app.events])
    check("Z1 went to band 4 first", "PQ4 TEST band 4 (TR 1 insert a) start:" in text, L[:3])
    check("Z1 Shape: all 10 shapes, the end found, back to Bell", "Shape: 0 'Bell' -> 1 'Low Shelf' ->" in text and
          "9 'All Pass'; the last shape (one more step did not move)" in text and "Shape back: Shape 0 'Bell'" in text,
          [l for l in L if "Shape" in l])
    check("Z1 On/Off key: 1 -> 0 -> 1; Solo key: 0 -> 1 -> 0", "On/Off 1st press: Enabled 0" in text and
          "On/Off 2nd press: Enabled 1" in text and "Solo 1st press: Solo 1" in text and "Solo 2nd press: Solo 0" in text,
          [l for l in L if "press" in l])
    check("Z1 four Dynamics knobs out and back (Threshold left first)", text.count(" -> 2 clicks back -> ") == 8 and
          "NOT BACK" not in text and "knob 2 Threshold: 719 '100 %' -> 2 clicks left -> 709" in text,
          [l for l in L if "knob" in l])
    check("Z1 Spectral and Bypass Dynamics keys read back", "Spectral Enabled 1st press: Spectral Enabled 1 'On'" in text
          and "Spectral Enabled 2nd press: Spectral Enabled 0 'Off'" in text and
          "Dynamics Enabled 1st press: Dynamics Enabled 0 'Off'" in text, [l for l in L if "Enabled" in l])
    check("Z1 Audition: on while held, off after", "Audition (held 1.5 s): 0 'Off' -> while held 1 'On' -> let go 0 'Off'"
          in text, [l for l in L if "Audition" in l])
    check("Z1 Mode key held: Fab Q4, mode unchanged", "Fab Q4 fired, mode unchanged" in text, [l for l in L if "Mode" in l])
    check("Z1 no pointer here: Fine part skipped", "Fine + Slope: SKIPPED" in text, [l for l in L if "Fine" in l])
    check("Z1 no text-drift note when every text matches", "hair off" not in text, [l for l in L if "END" in l])
    check("Z1 END: every value back, Standard mode, nothing held", "END: every value is back where it started" in text and
          r.app.mode == "standard" and not r.app.fine and r.app.audition is None and not any(r.app.keys_down), L[-3:])
    check("Z1 only SELECT 1 / 3 pressed, no HUI knob message", sorted(set(r.ports_pressed(m))) == [2, 4] and
          r.knob_msgs(m) == [] and r.refused == [], (r.ports_pressed(m), r.knob_msgs(m)))
    # Z2 the SD+ used during the Dynamics part: stopped at once, Standard mode again
    r = rig5(p)
    qtest(r, None, ("dynamics",))
    r.until(lambda: r.app.qtest is not None and r.app.qtest["part"] == "dynamics" and r.app.mode == "dynamics", 20.0)
    r.run(1.0)
    n = len(r.axw.steps)
    r.turn(1, 1)
    r.run(2.0)
    check("Z2 SD+ used: stopped, Standard mode, nothing more stepped", r.app.qtest is None and r.app.mode == "standard"
          and "PQ4 TEST STOPPED (part dynamics): the SD+ was used" in r.logtext() and len(r.axw.steps) <= n + 1,
          (r.app.mode, r.logtext()[-300:]))
    # Z3 stopped while the test holds Audition: Audition off
    r = rig5(p)
    qtest(r, None, ("dynamics",))
    r.until(lambda: r.app.audition is not None, 40.0)
    r.run(0.3)
    on = r.sim.band(1).get("Side Chain Audition")
    r.do(("touch", "SHORT", {"x": 300, "y": 50}))
    r.run(0.5)
    check("Z3 stopped during Audition: switched off", on == 1 and r.sim.band(1)["Side Chain Audition"] == 0 and
          "AUDITION off (key let go)" in r.logtext() and
          r.app.audition is None and r.app.qtest is None, (on, r.sim.band(1)["Side Chain Audition"]))
    # Z4 refusals: no AX; band not in use
    r = Rig(p)
    r.ready(2.0)
    check("Z4 no AX: not started", qtest(r).startswith("Pro-Q 4 test: not started - it needs AX"), None)
    r = rig5(p, used=(1, 2))
    qtest(r, 9)
    r.until(lambda: r.app.qtest is None, 15.0)
    check("Z4 band 9 not in use: stopped before any press", "band 9 is not in use" in r.logtext() and r.axw.steps == [],
          r.logtext()[-300:])
    # Z5 Fine + Slope on the real Fine path (fake Pro-Q 4 graph): on the Hz value, scrolls, Slope over HUI, all back
    p4 = load(path, "z4", "v0.5")
    r = rig4(p4)
    m = r.mark()
    qtest(r, None, ("fine",))
    r.until(lambda: r.app.qtest is None, 30.0)
    text = "\n".join(res(r))
    check("Z5 Fine part: on the Hz value, 12 scrolls, Slope 2 + 2 clicks over HUI, END back", "Fine: on the Hz value" in
          text and len(r.gui.events) == 12 and [x for x in r.knob_msgs(m) if x[1] == 0x4B] ==
          [[0xB0, 0x4B, 0x45]] * 2 + [[0xB0, 0x4B, 0x05]] * 2 and "END: every value is back where it started" in text and
          "FINE STOPPED" not in r.logtext() and tuple(r.gui.pointer) == HOME, (text[-600:], len(r.gui.events)))

    # Z6 (v0.5.2) the same steps back, but Pro-Q 4's text a hair off (round 35b: Dynamic Range '0.00 dB' -> '+0.04 dB'
    # at the same AX value 360): END says every value is back AND names the text
    r = rig5(p)
    r.axw.untouched = {"Dynamic Range": "0.00 dB"}
    qtest(r, None, ("dynamics",))
    r.until(lambda: r.app.qtest is None, 60.0)
    text = "\n".join(res(r))
    check("Z6 END: back, the text drift named", "END: every value is back where it started (same steps; Pro-Q 4's text "
          "a hair off: Dynamic Range '+0.04 dB' (was '0.00 dB') - Pro Tools' 720-step grid)" in text,
          [l for l in text.splitlines() if "END" in l or "Dynamic Range" in l])


def e2e_checks_v05(path):
    """Real threads: the AX steps run on the AX thread (never the worker); quit switches Audition off."""
    holder = {}

    def fake_ax(world, mod):
        w5 = FakeAxWorld5(world.sim)
        for b in range(1, 25):
            world.sim.band(b, "TR 1")["used"] = b <= 3
        holder["w5"] = w5
        return mod.Ax(w5.api()), ""

    def key(n, down=None):
        if down is None:
            return lambda w, m: (w.deck.key_cb(w.deck, n - 1, True), w.deck.key_cb(w.deck, n - 1, False))
        return lambda w, m: w.deck.key_cb(w.deck, n - 1, down)

    def start_pt(w, m):
        w.sim.next_ping = time.perf_counter() + 0.02
        w.sim.at(0.01, [])
        w.pt_on = True

    turn = lambda k, n: (lambda w, m: w.deck.dial_cb(w.deck, k - 1, EnumLike("TURN"), n))
    r = run_main(path, [0.3, start_pt, wait_ready(3.0), 1.6, key(8), 0.6, turn(1, 1), 0.4, turn(1, 1), 0.4,
                        key(6, True), 0.4, "q"], pt_on=False, layout="v0.5", fake_ax=fake_ax)
    w5 = holder.get("w5")
    steps = w5.stepped("Band 1 Dynamic Range") if w5 else []
    check("XE1 Dynamics knob steps ran on the AX thread, not the worker", steps == ["AXIncrement"] * 2 and w5 and
          all("(run)" in n for (tr, nm, a), n in zip(w5.steps, w5.threads) if nm == "Band 1 Dynamic Range") and
          "APP ERROR" not in r.log, (steps, w5 and w5.threads, r.log[-300:]))
    check("XE1 quit with Audition held: off", w5 and r.world.sim.band(1, "TR 1").get("Side Chain Audition") == 0 and
          "AUDITION off (quit)" in r.log and w5.stepped("Band 1 Side Chain Audition") == ["AXIncrement", "AXDecrement"],
          (w5 and w5.stepped("Band 1 Side Chain Audition"), r.log[-500:]))
    check("XE1 start line names the layout", "Layout %s: mode key 8; knob 4 = Shape" % VERSION in r.log, r.log[:600])


# ---- Part E: the real main() with fake packages, in real time -------------------------------
class EnumLike:
    def __init__(self, name):
        self.name = name


TURN, PUSH = EnumLike("TURN"), EnumLike("PUSH")
SHORT, LONG, DRAG = EnumLike("SHORT"), EnumLike("LONG"), EnumLike("DRAG")


class TransportError(Exception):
    pass


class FakeThread:
    def __init__(self, world):
        self.world = world
        self.running = True

    def is_alive(self):
        return self.running


class FakeDeck:
    def __init__(self, world, kind="Stream Deck +"):
        self.world = world
        self.kind = kind
        self.read_poll_hz = 20
        self.read_thread = None
        self.dial_cb = self.key_cb = self.touch_cb = None
        self.writes = []
        self.lock = threading.RLock()
        self.closed = False
        self.present = True              # rev 41 (v0.9.22): connected() = still on USB (False: gone, the reader not told)

    def deck_type(self):
        return self.kind

    def connected(self):
        return self.present

    def set_poll_frequency(self, hz):
        self.world.order.append("poll %d" % hz)
        self.read_poll_hz = hz

    def open(self):
        self.world.order.append("open")
        if self.world.open_error == "write":    # rev 45 (session 70): the library opened the handle, then its first
            self.device = types.SimpleNamespace(device_handle=4242)    # write failed - the handle stays open
            raise TransportError("Failed to write out report (-1)")
        if self.world.open_error:
            raise TransportError("Could not open HID device.")
        self.read_thread = FakeThread(self.world)

    def close(self):
        self.world.order.append("close")
        if self.world.close_error:              # rev 45
            raise TransportError(self.world.close_error)
        self.closed = True
        if getattr(self, "device", None) is not None:
            self.device.device_handle = None

    def _setup_reader(self, cb):
        if cb is None and self.read_thread:
            self.read_thread.running = False
            self.world.order.append("reader stop")

    def get_serial_number(self):
        return "FAKE123"

    def get_firmware_version(self):
        return "1.0"

    def set_brightness(self, p):
        self.writes.append(("brightness", p))

    def set_key_image(self, k, data):
        self.writes.append(("key", k, data, time.perf_counter()))

    def set_touchscreen_image(self, data, x=0, y=0, w=0, h=0):
        self.writes.append(("strip", x, w, data, time.perf_counter()))

    def set_dial_callback(self, cb):
        self.dial_cb = cb

    def set_key_callback(self, cb):
        self.key_cb = cb

    def set_touchscreen_callback(self, cb):
        self.touch_cb = cb

    def __enter__(self):
        self.lock.acquire()
        return self

    def __exit__(self, *a):
        self.lock.release()


class FakeHidC:
    def __init__(self, world):
        self.world = world

    def set_exclusive(self, v):
        self.world.order.append("exclusive %d" % (1 if v else 0))

    def last_error(self):
        return self.world.hid_error

    def device_error(self, handle):          # rev 45 (v0.9.26): hid_error(handle) of one open device
        self.world.order.append("device error %s" % handle)
        if self.world.device_error == "raise":
            raise OSError("hid_error failed")
        return self.world.device_error


class World:
    def __init__(self):
        self.order = []
        self.open_error = False
        self.hid_error = ""
        self.device_error = ""            # rev 45: what hid_error(handle) says (hidapi: "Success" when nothing failed)
        self.close_error = ""             # rev 45: deck.close() raises this
        self.decks = []
        self.sources = []
        self.destinations = []
        self.opened = []
        self.closed = []
        self.in_cb = None
        self.ignore = None
        self.sent = []
        self.sim = None
        self.pt_on = False
        self.pump_stop = threading.Event()

    @property
    def deck(self):
        return self.decks[0]


def fake_rtmidi(world):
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
            world.in_cb = fn
            world.in_owner = self

        def cancel_callback(self):            # rev 16: only the port that set it (the app's port check vs the link)
            if getattr(world, "in_owner", None) in (None, self):
                world.in_cb = None
                world.in_owner = None
            world.closed.append(("in callback", self.name))

        def close_port(self):
            world.closed.append(("in", self.name))

        def delete(self):
            pass

    class MidiOut:
        def __init__(self, api=None, name=""):
            self.name = name

        def get_ports(self):
            return list(world.destinations)

        def open_virtual_port(self, name):
            world.opened.append(("out", name, self.name))

        def send_message(self, msg):
            world.sent.append(list(msg))
            if world.sim is not None:
                world.sim.receive(list(msg))

        def close_port(self):
            world.closed.append(("out", self.name))

        def delete(self):
            pass

    mod.MidiIn = MidiIn
    mod.MidiOut = MidiOut
    return mod


def install_fakes(world, missing=()):
    for name in list(sys.modules):
        if name == "hid" or name == "StreamDeck" or name.startswith("StreamDeck."):
            del sys.modules[name]
    hid = types.ModuleType("hid")
    hid.__file__ = "/fake/site-packages/hid.cpython-312-darwin.so"
    hid.device = type("device", (), {})
    dm = types.ModuleType("StreamDeck.DeviceManager")

    class DeviceManager:
        def __init__(self, transport=None):
            world.order.append("transport %s" % transport)

        def enumerate(self):
            return list(world.decks)

    dm.DeviceManager = DeviceManager
    lib = types.ModuleType("StreamDeck.Transport.LibUSBHIDAPI")

    class LibUSBHIDAPI:
        class Library:
            HOMEBREW_PREFIX = None

    lib.LibUSBHIDAPI = LibUSBHIDAPI
    mods = {"hid": hid, "StreamDeck": types.ModuleType("StreamDeck"), "StreamDeck.DeviceManager": dm,
            "StreamDeck.Transport": types.ModuleType("StreamDeck.Transport"),
            "StreamDeck.Transport.LibUSBHIDAPI": lib}
    for name, mod in mods.items():
        sys.modules[name] = None if name in missing else mod


def uninstall_fakes():
    for name in list(sys.modules):
        if name == "hid" or name == "StreamDeck" or name.startswith("StreamDeck."):
            del sys.modules[name]


def pump(world):
    while not world.pump_stop.is_set():
        sim = world.sim
        if sim is not None and world.pt_on and world.in_cb is not None:   # Pro Tools runs once a step starts it
            for msg in sim.due(time.perf_counter()):
                cb = world.in_cb
                if cb is not None:
                    cb((msg, 0.0), None)
        time.sleep(0.001)


class ERun:
    pass


def run_main(path, steps, apps=(), decks=("Stream Deck +",), open_error=False, hid_error="", sources=(),
             missing=(), no_rtmidi=False, mac=True, sim_kw=None, patch=None, log_bytes=0, pt_on=True, layout="v0.4",
             fake_ax=None, world=None, link=None, bundle=False):
    """rev 16: world = reuse a World (its SimPT = the same Pro Tools); link = a LinkHandle -> PORTS "link" through it
    (the caller runs the pump then: Pro Tools keeps pinging the link between app runs). rev 31: bundle = started as
    FabPL.app (argv "bundle"); every start dialog is recorded in r.dialogs (never a real AppKit alert)."""
    mod = load(path, "e", layout)
    dialogs = []
    mod.start_dialog = lambda text: dialogs.append(text) or True
    own_pump = link is None
    world = world or World()
    world.open_error = open_error
    world.hid_error = hid_error
    world.decks = [FakeDeck(world, k) for k in decks]
    world.sources = list(sources)
    tmp = tempfile.mkdtemp(prefix="fabq4_e_")
    mod.LOG_FILE = os.path.join(tmp, "log.txt")
    if log_bytes:
        with open(mod.LOG_FILE, "w") as f:
            line = "old line " + "x" * 90 + "\n"
            f.write(line * (log_bytes // len(line)))
            f.write("LAST OLD LINE\n")
    mod.rtmidi = None if no_rtmidi else fake_rtmidi(world)
    mod.on_mac = lambda: mac
    mod.running_app_names = lambda: list(apps)
    mod.open_hid_c_library = lambda hid_module: FakeHidC(world)
    mod.front_app_name = lambda: "Pro Tools"
    if link is not None:
        mod.PORTS = "link"
        mod.LINK_SOCKET = link.sock
    for k, v in (patch or {}).items():
        setattr(mod, k, v)
    install_fakes(world, missing)
    if world.sim is None:
        world.sim = SimPT(time.perf_counter, **(sim_kw or {}))
    if fake_ax is not None:
        mod.make_ax = lambda prompt=True: fake_ax(world, mod)        # rev 35: v0.9.16's make_ax(prompt=False)
    th = None
    if own_pump:
        world.pt_on = pt_on
        th = threading.Thread(target=pump, args=(world,), daemon=True)
        th.start()
    queue_steps = list(steps)

    def read_line():
        while queue_steps:
            step = queue_steps.pop(0)
            if isinstance(step, str):
                return step
            if isinstance(step, (int, float)):
                time.sleep(step)
            elif step is EOFError:
                raise EOFError()
            else:
                step(world, mod)
        raise EOFError()

    out = io.StringIO()
    r = ERun()
    try:
        with contextlib.redirect_stdout(out):
            r.rc = mod.main([a for a in ("force",) if "force" in apps] + (["bundle"] if bundle else []), read_line)
    finally:
        if th is not None:
            world.pump_stop.set()
            th.join(1.0)
        uninstall_fakes()
    r.dialogs = dialogs
    r.out = out.getvalue()
    r.world = world
    r.mod = mod
    r.log = open(mod.LOG_FILE, encoding="utf-8").read() if os.path.exists(mod.LOG_FILE) else ""
    return r


def wait_ready(max_s=3.0):
    def step(world, mod):
        end = time.time() + max_s
        while time.time() < end:
            app = mod.LAST_APP[0]
            if app is not None and app.state and app.state[0] == "ready":
                return
            time.sleep(0.01)
    return step


def sd(fn):
    return fn


def pixel(data, xy):
    from PIL import Image
    return Image.open(io.BytesIO(data)).convert("RGB").getpixel(xy)


def near(c1, c2, tol=30):
    return all(abs(a - b) <= tol for a, b in zip(c1, c2))


def peak(data, box):
    """rev 27: the brightest pixel's grey level ((r + g + b) / 3) in box (x0, y0, x1, y1) of a picture."""
    from PIL import Image
    img = Image.open(io.BytesIO(data)).convert("RGB").crop(box)
    return max(sum(img.getpixel((x, y))) / 3.0 for x in range(img.width) for y in range(img.height))


def e2e_checks(path):
    def turn(k, n):
        return lambda w, m: w.deck.dial_cb(w.deck, k - 1, TURN, n)

    def push(k):
        def step(w, m):
            w.deck.dial_cb(w.deck, k - 1, PUSH, True)
            w.deck.dial_cb(w.deck, k - 1, PUSH, False)
        return step

    def key(n):
        def step(w, m):
            w.deck.key_cb(w.deck, n - 1, True)
            w.deck.key_cb(w.deck, n - 1, False)
        return step

    def swipe(x, x2):
        return lambda w, m: w.deck.touch_cb(w.deck, DRAG, {"x": x, "y": 50, "x_out": x2, "y_out": 50})

    strips_before = {}

    def note_strip(name):
        def step(w, m):
            strips_before[name] = len([x for x in w.deck.writes if x[0] == "strip"])
        return step

    def start_pt(w, m):
        w.sim.next_ping = time.perf_counter() + 0.02
        w.sim.at(0.01, [])
        w.pt_on = True

    steps = [0.3, note_strip("start"), start_pt, wait_ready(3.0), 0.2, note_strip("ready"),
             turn(1, 1), 0.6, turn(1, 1), 0.6, turn(1, 1), 0.3,
             key(2), 0.5, swipe(782, 720), 0.5, push(1), 0.3, "s", 0.3, "q"]
    r = run_main(path, steps, pt_on=False)
    w = r.world
    sim = w.sim
    check("E1 main returned 0", r.rc == 0, r.rc)
    check("E1 ports by name (rev 28: %s)" % PORT_NAME, ("out", PORT_NAME, PORT_NAME) in w.opened and
          ("in", PORT_NAME, PORT_NAME) in w.opened, w.opened)
    check("E1 SysEx not ignored", w.ignore is not None and w.ignore.get("sysex") is False, w.ignore)
    check("E1 exclusive open at 500 Hz", w.order[:1] == ["transport libusb"] and "exclusive 1" in w.order and
          "poll 500" in w.order and "open" in w.order, w.order)
    check("E1 pings answered", sim.replies >= 1, sim.replies)
    check("E1 one INSERT/PARAM press", [pt for _, pt in sim.presses].count(0) == 1, sim.presses)
    check("E1 3 slow clicks = +6 units", sim.band(1, "TR 1")["gain"] == 476, sim.band(1, "TR 1")["gain"])
    check("E1 key + swipe = band 3 (page 5)", sim.page == 5, sim.page)
    check("E1 knob 1 press = SELECT 1 on band 3", [pt for _, pt in sim.presses][1:] == [2] and
          sim.band(3, "TR 1")["en"] is False, sim.presses)
    strips = [x for x in w.deck.writes if x[0] == "strip"]
    first = strips[0] if strips else None
    check("E1 banner before Pro Tools: calm (rev 27, v0.9.8: 'Pro Tools not connected' = dark, not red)",
          first is not None and first[2] == 800 and near(pixel(first[3], (5, 5)), (24, 24, 24), 12),
          first[:3] if first else None)
    fields = [x for x in strips if x[2] == 200 and x[3] is not None]
    check("E1 field pictures drawn in band 3's colour (rev 33, v0.9.14: the strip = the current band's colour; rev 34, "
          "v0.9.15: a quarter darker, #c63be1 -> (148, 44, 169))",
          fields and near(pixel(fields[-1][3], (190, 10)), (148, 44, 169)), fields and pixel(fields[-1][3], (190, 10)))
    keys = [x for x in w.deck.writes if x[0] == "key" and x[2] is not None]
    k8 = [x for x in keys if x[1] == 7]
    check("E1 Fab Q4 key green when ready", k8 and near(pixel(k8[-1][2], (5, 5)), (0, 95, 45)), len(k8))
    check("E1 unused key black", any(x[1] == 5 and near(pixel(x[2], (60, 60)), (0, 0, 0)) for x in keys))
    tail = w.deck.writes[-9:]
    check("E1 quit blanks the strip and the 8 keys", tail[0][:2] == ("strip", 0) and tail[0][3] is None and
          all(x[0] == "key" and x[2] is None for x in tail[1:]), [x[:2] for x in tail])
    check("E1 SD+ closed, reader stopped", w.deck.closed and "reader stop" in w.order, w.order)
    check("E1 MIDI callback cancelled, ports closed", ("in callback", PORT_NAME) in w.closed and
          ("out", PORT_NAME) in w.closed, w.closed)
    check("E1 log header + status", "==== SFS Fabulous Plus Link %s started" % VERSION in r.log and "STATUS:" in r.log,
          r.log[:200])
    check("E1 Terminal shows READY", "READY: Band 1" in r.out and "READY: Band 3" in r.out)
    check("E1 no app error", "APP ERROR" not in r.log and "Drawing failed" not in r.log,
          [l for l in r.log.splitlines() if "ERROR" in l or "failed" in l][:3])

    r = run_main(path, ["q"], apps=("SoundFlow",))         # rev 18 (v0.8.2): the start rule - the SD+ is tried first
    check("E2 SoundFlow running, the SD+ opens: the app runs (no refusal)", r.rc == 0 and "open" in r.world.order and
          "Running: SoundFlow (SoundFlow) - it may hold the Stream Deck +. Trying to open the SD+ first" in r.out,
          (r.rc, r.world.order, r.out[:300]))
    r = run_main(path, ["q"], apps=("SoundFlow", "force"))
    check("E2 force opens anyway (the running apps not even checked)", r.rc == 0 and "open" in r.world.order and
          "Trying to open the SD+ first" not in r.out and "runs beside this app" not in r.log, (r.rc, r.world.order))
    r = run_main(path, ["q"], sources=(PORT_NAME,))
    check("E3 ports exist: refused", r.rc == 2 and "already exist" in r.out and "open" not in r.world.order, r.out)
    r = run_main(path, ["q"], sources=("FabPL",))       # rev 28: the old link v1's ports do not stop the app (new name)
    check("E3d rev 28: an old 'FabPL' port (link v1) is not taken for this app's ports", r.rc == 0 and
          "already exist" not in r.out and "open" in r.world.order, (r.rc, r.out[-300:]))
    r = run_main(path, ["q"], sources=("SFS HUI Output",))
    check("E3b old app's ports exist: refused, named", r.rc == 2 and "old ports \"SFS HUI Output\"" in r.out and
          "sfs_fabq4_app.py" in r.out and "open" not in r.world.order, r.out)
    check("E3c no AppKit here: Terminal only, said once", "Window: no AppKit" in run_main(path, ["q"]).log, "")
    # rev 41 (v0.9.22, the user: no SD+ = the red light + a text, as for Pro Tools): FabPL runs on and looks again
    r = run_main(path, [1.3, "q"], decks=("Stream Deck XL",), patch={"SD_RECHECK_S": 0.5})
    app = r.mod.LAST_APP[0]
    check("E4 no SD+ (rev 41): FabPL runs on (rc 0), red 'No Stream Deck +' + what to do; the log says it once although "
          "it looked 3 times; nothing opened", r.rc == 0 and app is not None and app.sd_missing == (
              "No Stream Deck +", "Plug in the Stream Deck + - FabPL takes it by itself") and
          r.log.count("No Stream Deck + found (found: Stream Deck XL) - FabPL looks for it every 0.5 s") == 1 and
          r.world.order.count("transport libusb") >= 3 and "open" not in r.world.order and
          "NOT READY: No Stream Deck +" in r.log and "Drawing failed" not in r.log and "APP ERROR" not in r.log,
          (r.rc, app and app.sd_missing, r.world.order[:8], r.log[-300:]))

    def plug(w, m):
        w.decks.append(FakeDeck(w))
    r = run_main(path, [0.4, plug, 1.2, "q"], decks=(), patch={"SD_RECHECK_S": 0.5})
    app = r.mod.LAST_APP[0]
    check("E4b plugged in while FabPL runs: taken by itself (opened, exclusive), the log says so, the red is gone, its "
          "keys drawn, blanked + closed at q", r.rc == 0 and "open" in r.world.order and "exclusive 1" in r.world.order
          and "(FabPL took it by itself - no restart)" in r.log and app.sd_missing is None and
          any(w[0] == "key" for w in r.world.deck.writes) and r.world.deck.closed and
          any(e["text"] == "Stream Deck + found - FabPL took it" for e in app.events), (r.rc, r.world.order, r.log[-400:]))
    seen = {}

    def unplug(w, m):
        w.deck.read_thread.running = False       # the library's reader ends when the SD+ goes (TransportError)
        w.decks.clear()

    def look(w, m):
        seen["missing"] = m.LAST_APP[0].sd_missing
    r = run_main(path, [0.4, unplug, 0.3, look, plug, 1.2, "q"], patch={"SD_RECHECK_S": 0.5})
    app = r.mod.LAST_APP[0]
    check("E4c unplugged while FabPL runs: red 'Stream Deck + unplugged' (the old deck closed), plugged in again = taken "
          "again by itself", r.rc == 0 and seen.get("missing") == ("Stream Deck + unplugged",
                                                                     "Plug it in again - FabPL takes it by itself") and
          "The Stream Deck + is gone (its reader stopped" in r.log and r.world.order.count("open") == 2 and
          r.world.order.count("close") == 2 and app.sd_missing is None and "Type q and Return" not in r.log,
          (seen, r.world.order, r.log[-500:]))
    r = run_main(path, [1.3, "q"], open_error=True, hid_error="e00002c5 exclusive access", patch={"SD_RECHECK_S": 0.5})
    app = r.mod.LAST_APP[0]
    check("E4 busy SD+ explained (rev 41): runs on, red 'Stream Deck + in use'; the log's text once, FabPL tries again "
          "(no 'start the app again')", r.rc == 0 and r.log.count("Another program holds the SD+") == 1 and
          r.world.order.count("open") >= 3 and "FabPL tries again every 0.5 s and takes the SD+ when it is free" in r.log
          and app.sd_missing == ("Stream Deck + in use", "Another program holds it - quit it, FabPL then takes it"),
          (r.rc, app and app.sd_missing, r.log[-300:]))
    r = run_main(path, ["q"], no_rtmidi=True)
    check("E5 python-rtmidi missing", r.rc == 2 and "python-rtmidi" in r.out and "open" not in r.world.order)
    r = run_main(path, ["q"], missing=("StreamDeck.DeviceManager",))
    check("E5 streamdeck missing", r.rc == 2 and "'streamdeck' is missing" in r.out, r.out[-200:])
    r = run_main(path, ["q"], mac=False)
    check("E6 not a Mac", r.rc == 2 and "Mac only" in r.out)
    r = run_main(path, [0.3])
    check("E7 end of input quits cleanly", r.rc == 0 and r.world.deck.closed and r.world.deck.writes[-1][2] is None,
          r.rc)
    r = run_main(path, ["q"], log_bytes=2500000)
    size = os.path.getsize(r.mod.LOG_FILE)
    check("E8 log cut to its tail", size < 1700000 and "(older lines cut at start)" in r.log[:40] and
          "LAST OLD LINE" in r.log, size)
    r = run_main(path, ["q"], patch={"KNOB_GAIN": ("Gain", 9, 2, False)})
    check("E9 bad settings refused", r.rc == 2 and "Settings:" in r.out and "open" not in r.world.order, r.out[-200:])

    def hold(n, down):
        return lambda w, m: w.deck.key_cb(w.deck, n - 1, down)
    r = run_main(path, [0.3, start_pt, wait_ready(3.0), 0.2, hold(5, True), 0.2, turn(2, 1), 0.3, "q"], pt_on=False,
                 patch={"FINE_SENDS_ALT_FINE": True, "FINE_PRESSES_F5": True})
    sim = r.world.sim
    check("E10 Fine held: ALT/FINE down, 1 unit", sim.alt_log[:1] and sim.alt_log[0][1] is True and
          sim.band(1, "TR 1")["freq"] == 208, (sim.alt_log, sim.band(1, "TR 1")["freq"]))
    check("E10 quit with Fine held lets go of ALT/FINE", len(sim.alt_log) == 2 and sim.alt_log[-1][1] is False and
          "HUI ALT/FINE let go (quit)" in r.log, (sim.alt_log, r.log[-400:]))
    check("E10 quit with Fine held: F5 pressed again (velocity mode)", [x[1] for x in sim.f5_log] == [True, False] and
          "HUI F5 pressed again (quit)" in r.log, (sim.f5_log, r.log[-400:]))
    r2 = run_main(path, [0.3, start_pt, wait_ready(3.0), 0.2, "f", 0.3, "q"], pt_on=False)
    check("E11 f without AX: not started, the app goes on", r2.rc == 0 and "Fine test: not started" in r2.out and
          "APP ERROR" not in r2.log, r2.out[-300:])
    check("E12 no AX / Quartz here: Fine says once why it is v0.3's Fine", r.log.count(
        "- Fine works as in v0.3 (1 HUI unit per click)") == 1 and "FINE on: 1 unit per click (no AX)" in r.log,
        [l for l in r.log.splitlines() if "Fine" in l or "FINE" in l][:4])
    check("E10 no AX on this machine: said once, v0 bands", r.log.count("AX: macOS accessibility") == 1 and
          "as in v0" in r.log, [l for l in r.log.splitlines() if "AX" in l][:3])


# ---- Part W (rev 10, v0.6): the window's events and view --------------------------------------------------------
CLOCK_RE = re.compile(r"^\d\d:\d\d:\d\d  ")


def unit_checks_v06(path):
    p = load(path, "w", "v0.5")

    def texts(r):
        return [e["text"] for e in r.app.events]

    # W1 a knob twist = one line with Pro Tools' value texts before / after, once the twist is over
    r = rig5(p)
    r.app.events.clear()
    r.turn(1, 1)
    r.run(0.5)
    r.turn(1, 1)
    r.run(0.4)
    check("W1 v0.6.1: the line shows while the knob turns (the watch)", len(texts(r)) == 1 and
          texts(r)[0].startswith("band 1 Gain "), texts(r))
    r.run(1.2)
    t1 = texts(r)
    check("W1 twist ended: 'band 1 Gain <before> -> <after>' from AX texts", len(t1) == 1 and
          t1[0].startswith("band 1 Gain ") and " -> " in t1[0] and "?" not in t1[0] and
          t1[0].split(" -> ")[0][len("band 1 Gain "):] != t1[0].split(" -> ")[1], t1)
    first_before = t1[0].split(" -> ")[0] if t1 else ""
    # W2 the same knob again within EVENT_MERGE_S: the same line, first value kept
    r.turn(1, -1)
    r.run(0.4)
    r.turn(1, -1)
    r.run(1.2)
    t2 = texts(r)
    check("W2 back again soon: still ONE line, first value kept, ends where it started", len(t2) == 1 and
          t2[0].startswith(first_before + " -> ") and t2[0].split(" -> ")[1] == first_before[len("band 1 Gain "):],
          t2)
    # W3 another knob = a new line; W4 at most WINDOW_EVENTS lines
    r.turn(3, 1)
    r.run(1.3)
    check("W3 another knob = a new line", len(texts(r)) == 2 and texts(r)[1].startswith("band 1 Q "), texts(r))
    r.run(p.EVENT_MERGE_S + 0.5)
    r.turn(1, 1)
    r.run(1.3)
    r.turn(2, 1)
    r.run(1.3)
    check("W4 only the last %d kept; the same knob after EVENT_MERGE_S = a new line" % p.WINDOW_EVENTS,
          len(texts(r)) == 3 and texts(r)[0].startswith("band 1 Q ") and texts(r)[1].startswith("band 1 Gain ") and
          texts(r)[2].startswith("band 1 Frequency "), texts(r))
    # W5 Mode key tap = a line; Dynamics knob AX steps merge into one line
    r.key(8)
    r.run(0.5)
    check("W5 mode change line", texts(r)[-1] == "Mode: Dynamics", texts(r))
    for _ in range(3):
        r.turn(2, -1)
        r.run(0.5)
    r.run(0.5)
    thr = [x for x in texts(r) if x.startswith("band 1 Threshold")]
    check("W5 three Threshold steps = ONE line, first text kept", len(r.axw.stepped("Band 1 Threshold")) == 3 and
          len(thr) == 1 and thr[0].count(" -> ") == 1 and "?" not in thr[0], (thr, r.axw.stepped("Band 1 Threshold")))
    # W6 Dynamics keys: switches read back
    r.key(5)
    r.run(1.2)
    check("W6 Spectral key: 'band 1 Spectral: <text>', once (the watch does not repeat it)",
          texts(r)[-1].startswith("band 1 Spectral: ") and sum(x.startswith("band 1 Spectral") for x in texts(r)) == 1,
          texts(r))
    r.key(5)
    r.run(0.5)
    r.key(7)
    r.run(0.5)
    check("W6 Bypass Dynamics key: 'band 1 Dynamics: <text>'", texts(r)[-1].startswith("band 1 Dynamics: "), texts(r))
    r.key(7)
    r.run(0.5)
    r.key(8)
    r.run(0.5)
    # W7 On/Off key + a band change
    r.key(3)
    r.run(0.8)
    check("W7 On/Off key: the read-back line 'band 1 On/Off: ...'", texts(r)[-1].startswith("band 1 On/Off: ") and
          not any("pressed" in x for x in texts(r)), texts(r))
    r.key(3)
    r.run(0.8)
    r.swipe(790, 700)
    r.run(1.5)
    check("W7 band change line", texts(r)[-1] == "band 1 -> 2", texts(r))
    # W8 the view: ready, band, where, mode, port line, the event lines with the time
    r.app.publish(r.clock.t, force=True)
    v = r.app.gui_view
    check("W8 view: ready, 'Band 2', Pro-Q 4 + mode, Pro Tools talks, 3 timed lines", v is not None and
          v[0] == "ready" and v[1] == "Band 2" and "Pro-Q 4" in v[2] and v[2].endswith("Standard mode") and
          v[3] == "Pro Tools talks to FabPL (HUI, row 1)" and len(v[4]) == 3 and
          all(CLOCK_RE.match(x) for x in v[4]) and v[4][-1].endswith("band 1 -> 2"), v)
    n = len(texts(r))
    r.app.gui_next = r.clock.t + 10
    r.app.events.append({"key": None, "t": r.clock.t, "before": None, "clock": "00:00:00", "text": "x"})
    r.app.publish(r.clock.t)
    check("W8 no new view before GUI_PUBLISH_S", r.app.gui_view == v, n)
    r.app.events.pop()
    # W9 red / ready lines (once each), port line texts
    h = r.app.hui
    keep = h.last_ping
    h.last_ping = r.clock.t - 10
    r.app.note_state(r.clock.t)
    fp = h.first_ping
    h.first_ping = None                    # the same red headline with another detail: no second line
    r.app.note_state(r.clock.t)
    h.first_ping = fp
    red = texts(r)[-1]
    pl = r.app.port_line(r.clock.t)
    h.last_ping = keep
    r.app.note_state(r.clock.t)
    check("W9 red once, then ready again", red == "NOT READY: Pro Tools not connected" and texts(r).count(red) == 1 and
          texts(r)[-1] == "ready - Band 2" and texts(r)[-2] == red, texts(r))
    check("W9 port line when the pings stop", pl == "Pro Tools stopped pinging FabPL 10 s ago", pl)
    a = p.App(r.sender, r.clock, r.log)
    check("W9 port line before any ping (rev 28: the port named)", a.port_line(r.clock.t) ==
          "\"%s\" ports open - no ping from Pro Tools yet" % PORT_NAME, a.port_line(r.clock.t))
    a.hui.ping(r.clock.t)
    check("W9 port line with pings only", a.port_line(r.clock.t).startswith("Pro Tools pings FabPL - nothing else"),
          a.port_line(r.clock.t))
    # W11 v0.6.1 changes made in Pro-Q 4 with the mouse (the fake's values changed behind the app's back)
    r.app.events.clear()
    for _ in range(2):
        r.sim.band(3)["gain"] += 20
        r.sim.band(3)["freq"] += 10
        r.run(0.6)
    check("W11 mouse: Gain + Frequency of band 3 = TWO lines, updated in place (not alternating)",
          sorted(x.split(" ")[2] for x in texts(r)) == ["Frequency", "Gain"] and all(x.startswith("band 3 ") and
                                                                                       " -> " in x for x in texts(r)),
          texts(r))
    r.sim.band(7)["used"] = True
    r.run(0.6)
    check("W11 a band added in Pro-Q 4", texts(r)[-1] == "band 7 added", texts(r))
    r.sim.band(2)["solo"] = True
    r.run(0.6)
    check("W11 Solo switched in Pro-Q 4", texts(r)[-1].startswith("band 2 Solo: "), texts(r))
    e = r.app.param_entries
    n = len(r.app.events)
    r.app.param_entries = e + 1
    r.app.watch_result({"Band 3 Gain": (1.0, "a"), "Band 3 Q": (2.0, "b")}, e + 1, r.clock.t)
    r.app.param_entries = e
    check("W11 another window: its first read is the baseline, no line", len(r.app.events) == n and
          r.app.events[-1]["text"].startswith("band 2 Solo"), texts(r))
    # W10 the red banner's Fab Q4 text in the window too
    a.status = lambda t: ("red", "Not on a band page", "Press Fab Q4")
    a.publish(r.clock.t, force=True)
    check("W10 window: 'Hold Mode 1 s (= Fab Q4)', not 'Press Fab Q4'", a.gui_view[2] == "Hold Mode 1 s (= Fab Q4)",
          a.gui_view)


# ---- Part G (rev 10, v0.6): a fake AppKit behind the REAL MenuBar ---------------------------------------------
class GuiWorld:
    def __init__(self, answers=(), script=(), fail=None, modal_s=0.0, max_run_s=15.0):
        self.answers = list(answers)
        self.script = sorted(script, key=lambda x: x[0])
        self.fail = fail
        self.modal_s = modal_s
        self.max_run_s = max_run_s
        self.calls = []
        self.timers = []
        self.items = []
        self.removed = []
        self.buttons = []
        self.panels = []
        self.alerts = []
        self.labels = []
        self.cell_sizes = []            # rev 30: (width asked, height given) of each text-height question
        self.titles = []
        self.posted = []
        self.stop_calls = []
        self.sets = 0
        self.policy = None
        self.activated = 0
        self.run_thread = None
        self.hung = False
        self.run_end = None

    def fire_timers(self, modal=False):
        now = time.time()
        for tm in list(self.timers):
            if tm.valid and (not modal or tm.mode == "kCFRunLoopCommonModes") and now >= tm.next:
                tm.next = now + tm.interval
                getattr(tm.target, tm.sel.replace(":", "_"))(tm)

    def press(self, obj):
        getattr(obj.target, obj.action.replace(":", "_"))(obj)

    def do(self, action):
        if action == "click icon":
            self.press(self.items[-1].btn)
        elif action.startswith("click "):
            self.press([b for b in self.buttons if b.title == action[6:]][-1])
        elif action == "sigint":
            h = signal.getsignal(signal.SIGINT)
            if callable(h):
                h(signal.SIGINT, None)


def fake_appkit(gw):
    AK = types.ModuleType("AppKit")
    FD = types.ModuleType("Foundation")

    def note(name, *args):
        gw.calls.append((name,) + args)
        if gw.fail == name:
            raise RuntimeError("fake failure in " + name)

    class Rect:
        def __init__(self, x, y, w, h):
            self.origin = types.SimpleNamespace(x=x, y=y)
            self.size = types.SimpleNamespace(width=w, height=h)

    class Alloc:
        @classmethod
        def alloc(cls):
            return cls.__new__(cls)

        def init(self):
            return self

    FD.NSObject = Alloc
    FD.NSMakeRect = lambda x, y, w, h: Rect(x, y, w, h)
    FD.NSMakePoint = lambda x, y: (x, y)
    FD.NSRunLoopCommonModes = "kCFRunLoopCommonModes"

    class Timer:
        def __init__(self, interval, target, sel, repeats):
            self.interval, self.target, self.sel, self.repeats = interval, target, sel, repeats
            self.valid = True
            self.mode = None
            self.next = time.time() + interval

        def invalidate(self):
            self.valid = False
            note("timer invalidate")

    FD.NSTimer = types.SimpleNamespace(timerWithTimeInterval_target_selector_userInfo_repeats_=lambda i, t, s, u, r:
                                       Timer(i, t, s, r))

    class RunLoop:
        def addTimer_forMode_(self, tm, mode):
            tm.mode = mode
            gw.timers.append(tm)

    FD.NSRunLoop = types.SimpleNamespace(currentRunLoop=lambda: RunLoop())
    for name, value in (("NSWindowStyleMaskTitled", 1), ("NSWindowStyleMaskClosable", 2),
                        ("NSWindowStyleMaskUtilityWindow", 16), ("NSWindowStyleMaskNonactivatingPanel", 128),
                        ("NSBackingStoreBuffered", 2), ("NSVariableStatusItemLength", -1.0),
                        ("NSApplicationActivationPolicyAccessory", 1), ("NSEventTypeApplicationDefined", 15),
                        ("NSAlertFirstButtonReturn", 1000), ("NSForegroundColorAttributeName", "NSColor"),
                        ("NSLineBreakByTruncatingTail", 4), ("NSBoxSeparator", 2), ("NSFontWeightRegular", 0.0)):
        setattr(AK, name, value)
    AK.NSColor = type("NSColor", (), dict((n, staticmethod(lambda n=n: n)) for n in (
        "systemGreenColor", "systemOrangeColor", "systemRedColor", "labelColor", "secondaryLabelColor")))
    AK.NSFont = type("NSFont", (), dict((n, staticmethod(lambda *a, n=n: (n,) + a)) for n in (
        "monospacedSystemFontOfSize_weight_", "boldSystemFontOfSize_", "systemFontOfSize_")))

    class View:
        def __init__(self):
            self.subs = []

        def addSubview_(self, v):
            self.subs.append(v)

    class Label:
        def __init__(self, text):
            self.text, self.colour, self.frame = text, None, None
            gw.labels.append(self)

        def setFrame_(self, r):
            self.frame = r

        def setFont_(self, f):
            self.font = f

        def setLineBreakMode_(self, m):
            self.lb = m

        def setStringValue_(self, s):
            note("setStringValue_")
            gw.sets += 1
            self.text = s

        def setTextColor_(self, c):
            self.colour = c

        def setPreferredMaxLayoutWidth_(self, w):         # rev 30 (v0.9.11): the guide's wide text field
            self.max_w = w

        def cell(self):
            return Cell(self)

    class Cell:
        """rev 30: a text's height for a width - 17 pt per line, ~7 pt per character (enough for the bench)."""
        def __init__(self, label):
            self.label = label

        def cellSizeForBounds_(self, r):
            note("cellSizeForBounds_")
            w = int(r.size.width)
            lines = sum(1 + (len(x) * 7) // max(1, w) for x in self.label.text.split("\n"))
            gw.cell_sizes.append((w, 17.0 * lines))
            return types.SimpleNamespace(width=float(w), height=17.0 * lines)

    def wrapping(s):
        note("wrappingLabelWithString_")
        f = Label(s)
        f.wrapping = True
        return f

    AK.NSTextField = types.SimpleNamespace(labelWithString_=lambda s: Label(s), wrappingLabelWithString_=wrapping)

    class Btn:
        def __init__(self, title, target, action):
            self.title, self.target, self.action = title, target, action
            self.shown = title           # rev 41 (v0.9.22): what the button says now (setTitle_); title = what it was made
            self.retitles = []           # with ("click Hide" finds it by that, whatever it says)
            gw.buttons.append(self)

        def setFrame_(self, r):
            self.frame = r

        def setTitle_(self, t):          # rev 41: the hide timer's countdown on the Hide button
            self.shown = t
            self.retitles.append(t)

    AK.NSButton = types.SimpleNamespace(buttonWithTitle_target_action_=lambda t, tg, a: Btn(t, tg, a))

    class Box(Alloc):
        def initWithFrame_(self, r):
            self.frame = r
            return self

        def setBoxType_(self, k):
            self.kind = k

    AK.NSBox = Box

    class AStr(Alloc):
        def initWithString_attributes_(self, s, attrs):
            self.parts = [(s, attrs.get("NSColor"))]
            return self

        def initWithString_(self, s):
            self.parts = [(s, None)]
            return self

        def appendAttributedString_(self, other):
            self.parts = self.parts + other.parts

    AK.NSAttributedString = AStr
    AK.NSMutableAttributedString = AStr

    class Win:
        def frame(self):
            return Rect(1500.0, 875.0, 60.0, 24.0)

    class SBButton:
        def __init__(self):
            self.target = self.action = None

        def setTarget_(self, t):
            self.target = t

        def setAction_(self, a):
            self.action = a

        def setAttributedTitle_(self, s):
            gw.titles.append(list(s.parts))

        def window(self):
            return Win()

    class Item:
        def __init__(self, length):
            self.length = length
            self.btn = SBButton()

        def button(self):
            return self.btn

    class Bar:
        def statusItemWithLength_(self, length):
            note("statusItemWithLength_", length)
            it = Item(length)
            gw.items.append(it)
            return it

        def removeStatusItem_(self, it):
            note("removeStatusItem_")
            gw.removed.append(it)

    bar = Bar()
    AK.NSStatusBar = types.SimpleNamespace(systemStatusBar=lambda: bar)

    class Panel(Alloc):
        def initWithContentRect_styleMask_backing_defer_(self, rect, style, backing, defer):
            note("NSPanel", style)
            self.rect, self.style, self.visible, self.top_left, self.centered = rect, style, False, None, False
            self.view = View()
            self.flags = {}
            gw.panels.append(self)
            return self

        def __getattr__(self, name):
            if name.startswith("set") and name.endswith("_"):
                return lambda v: self.flags.__setitem__(name, v)
            raise AttributeError(name)

        def contentView(self):
            return self.view

        def setFrameTopLeftPoint_(self, pt):
            self.top_left = pt

        def center(self):
            self.centered = True

        def orderFrontRegardless(self):
            note("orderFrontRegardless")
            self.visible = True

        def orderOut_(self, s):
            note("orderOut_")
            self.visible = False

        def isVisible(self):
            return self.visible

    AK.NSPanel = Panel

    class Alert(Alloc):
        def init(self):
            self.title, self.text, self.buttons, self.accessory = "", "", [], None
            return self

        def setMessageText_(self, s):
            self.title = s

        def setInformativeText_(self, s):
            self.text = s

        def setAccessoryView_(self, v):                    # rev 30 (v0.9.11)
            note("setAccessoryView_")
            self.accessory = v

        def addButtonWithTitle_(self, b):
            self.buttons.append(b)

        def runModal(self):
            rec = {"title": self.title, "text": self.text, "buttons": list(self.buttons), "open": time.time()}
            acc = self.accessory
            if acc is not None:                            # rev 30: the guide's text field
                rec.update(body=acc.text, body_font=getattr(acc, "font", None), body_width=getattr(acc, "max_w", None),
                           body_frame=(acc.frame.size.width, acc.frame.size.height) if acc.frame else None,
                           body_wraps=getattr(acc, "wrapping", False))
            gw.alerts.append(rec)
            end = time.time() + gw.modal_s
            while time.time() < end:              # a modal loop: only common-mode timers fire
                gw.fire_timers(modal=True)
                time.sleep(0.005)
            rec["close"] = time.time()
            return gw.answers.pop(0) if gw.answers else 1000

    AK.NSAlert = Alert
    AK.NSEvent = types.SimpleNamespace(
        otherEventWithType_location_modifierFlags_timestamp_windowNumber_context_subtype_data1_data2_=lambda *a:
        ("event", a[0]))

    class NSApp:
        stop_flag = False
        post_after_stop = False

        def setActivationPolicy_(self, pol):
            gw.policy = pol

        def activateIgnoringOtherApps_(self, f):
            gw.activated += 1

        def stop_(self, s):
            gw.stop_calls.append(time.time())
            self.stop_flag = True

        def postEvent_atStart_(self, ev, at_start):
            gw.posted.append(ev)
            if self.stop_flag:
                self.post_after_stop = True

        def run(self):
            gw.run_thread = threading.current_thread().name
            t0 = time.time()
            script = list(gw.script)
            while True:
                now = time.time()
                if now - t0 > gw.max_run_s:
                    gw.hung = True
                    break
                gw.fire_timers()
                while script and now - t0 >= script[0][0]:
                    gw.do(script.pop(0)[1])
                if self.stop_flag and self.post_after_stop:
                    break
                time.sleep(0.005)
            gw.run_end = time.time()

    nsapp = NSApp()
    AK.NSApplication = types.SimpleNamespace(sharedApplication=lambda: nsapp)
    return AK, FD


def with_appkit(gw, fn):
    AK, FD = fake_appkit(gw)
    old = (sys.modules.get("AppKit"), sys.modules.get("Foundation"))
    sys.modules["AppKit"], sys.modules["Foundation"] = AK, FD
    try:
        return fn()
    finally:
        for name, mod in zip(("AppKit", "Foundation"), old):
            if mod is None:
                sys.modules.pop(name, None)
            else:
                sys.modules[name] = mod


class ListLog:
    def __init__(self):
        self.lines = []

    def line(self, text, show=True, t=None):
        self.lines.append(text)


def gui_unit_checks(path):
    p = load(path, "g", "v0.5")
    gw = GuiWorld(answers=[1001, 1000])
    view = {"v": None}
    quit_req = threading.Event()
    log = ListLog()
    AK, FD = fake_appkit(gw)
    gui = p.MenuBar(AK, FD, lambda: view["v"], quit_req, log)
    gui.build()
    pan = gw.panels[0]
    check("GU1 no Dock icon; one status item; panel titled, floating, non-activating", gw.policy == 1 and
          len(gw.items) == 1 and pan.style & 128 and pan.style & 1 and pan.flags.get("setTitle_") ==
          "Fabulous Plus Link " + VERSION and pan.flags.get("setFloatingPanel_") is True and
          pan.flags.get("setHidesOnDeactivate_") is False, (gw.policy, pan.style, pan.flags))
    check("GU1 timer every GUI_TICK_S in the common modes; the icon toggles", len(gw.timers) == 1 and
          gw.timers[0].interval == p.GUI_TICK_S and gw.timers[0].mode == "kCFRunLoopCommonModes" and
          gw.timers[0].sel == "fplTick:" and gw.items[0].btn.action == "fplToggle:", gw.timers)
    check("GU1 shown at start, right under the icon", pan.visible and pan.top_left == (1560.0 - p.MenuBar.W, 875.0),
          pan.top_left)
    check("GU1 buttons: HUI setup guide + Hide + Quit", [b.title for b in gw.buttons] ==
          ["HUI setup guide", "Hide", "Quit"] and [b.action for b in gw.buttons] == ["fplGuide:", "fplHide:", "fplQuit:"],
          [b.title for b in gw.buttons])
    check("GU1 before any view: orange 'Starting'", gw.titles[-1] == [("\u25cf ", "systemOrangeColor"), ("FabPL", None)]
          and gui.head.text == "Busy - Starting" and gui.lines[0].text == "(no events yet)", (gw.titles[-1], gui.head.text))

    def show(v):
        view["v"] = v
        gui.tick()

    show(("ready", "Band 4", "FabFilter Pro-Q 4 (Ins 1), TR 1 - Standard mode", "Pro Tools talks to FabPL (HUI, row 1)",
          ("22:41:01  a", "22:41:02  b", "22:41:03  c", "22:41:04  d", "22:41:05  e")))
    check("GU2 ready: green dot by 'FabPL', 'Ready - Band 4', lines 2-3", gw.titles[-1] ==
          [("\u25cf ", "systemGreenColor"), ("FabPL", None)] and gui.head.text == "Ready - Band 4" and
          gui.dot.colour == "systemGreenColor" and gui.line2.text.endswith("Standard mode") and
          gui.port.text.startswith("Pro Tools talks"), (gw.titles[-1], gui.head.text))
    check("GU2 only the last 3 events, oldest first", [x.text for x in gui.lines] ==
          ["22:41:03  c", "22:41:04  d", "22:41:05  e"], [x.text for x in gui.lines])
    n = gw.sets
    gui.tick()
    check("GU3 the same view again: nothing redrawn", gw.sets == n, gw.sets - n)
    show(("red", "Restart Pro Tools", "Pro Tools was running before the app - quit it, start it again", "x", ()))
    check("GU4 'Restart Pro Tools': red dot + headline + red start note", gw.titles[-1][0][1] == "systemRedColor" and
          gui.head.text == "Restart Pro Tools" and gui.head.colour == "systemRedColor" and
          gui.note.colour == "systemRedColor" and "BEFORE Pro Tools" in gui.note.text, (gui.head.text, gui.note.colour))
    show(("busy", "Band change", "to band 3", "x", ()))
    check("GU4 busy: orange, start note grey again", gw.titles[-1][0][1] == "systemOrangeColor" and
          gui.note.colour == "secondaryLabelColor" and gui.head.text == "Busy - Band change", gui.head.text)
    gw.press(gw.items[0].btn)
    v1 = pan.visible
    gw.press(gw.items[0].btn)
    check("GU5 icon click hides, again shows", v1 is False and pan.visible is True, (v1, pan.visible))
    gw.press(gw.buttons[1])
    v2 = pan.visible
    gw.press(gw.items[0].btn)
    check("GU5 Hide button hides; the icon shows it again", v2 is False and pan.visible is True, (v2, pan.visible))
    gw.press(gw.buttons[0])
    al = gw.alerts[-1] if gw.alerts else {}
    body = al.get("body") or ""                  # rev 30 (v0.9.11): the guide sits in its own wide text field
    check("GU6 guide: the port steps (rev 28: %s), start first, restart hint, OK only, brought to the front; rev 30: in "
          "the wide text field, the alert's own text empty" % PORT_NAME,
          al.get("title") == "HUI setup for Fabulous Plus Link" and al.get("text") == "" and
          "tick %s, OK" % PORT_NAME in body and
          "%s under Receive From and %s under Send To" % (PORT_NAME, PORT_NAME) in body and
          "FabPL," not in body and "FIRST" in body and
          "Restart Pro Tools" in body and "No MIDI track is needed" in body and
          al.get("buttons") == ["OK"] and gw.activated == 1 and
          not gui.modal, al)
    gw.answers = [1001]
    gw.press(gw.buttons[2])
    check("GU7 Quit asks first; Cancel = nothing", gw.alerts[-1]["buttons"] == ["Quit", "Cancel"] and
          not quit_req.is_set() and gw.stop_calls == [], gw.alerts[-1])
    gw.answers = [1000]
    gw.press(gw.buttons[2])
    check("GU7 Quit = quit asked for, logged", quit_req.is_set() and "(Quit in the window)" in log.lines, log.lines)
    gui.modal = True
    gui.tick()
    check("GU8 no stop while an alert is open", gw.stop_calls == [], gw.stop_calls)
    gui.modal = False
    gui.tick()
    gui.tick()
    check("GU8 quit: stop_ once + an application-defined event posted", len(gw.stop_calls) == 1 and
          gw.posted == [("event", 15)], (gw.stop_calls, gw.posted))
    gw.fail = "setStringValue_"
    gui.shown = None
    quit_req.clear()
    gui.stopped = False
    for _ in range(7):
        gui.shown = None
        gw.press(types.SimpleNamespace(target=gw.timers[0].target, action="fplTick:"))
    errs = [x for x in log.lines if x.startswith("WINDOW ERROR")]
    check("GU9 an error in the window is logged (5 at most), never thrown", len(errs) == 5 and
          "fake failure" in errs[0], len(errs))
    gw.fail = None
    gui.close()
    check("GU10 close: timer stopped, icon removed, owner cleared", gw.removed == gw.items and
          not gw.timers[0].valid and p.GUI_OWNER[0] is None, (gw.removed, gw.timers[0].valid))
    gw2 = GuiWorld(fail="NSPanel")
    g2, why = with_appkit(gw2, lambda: p.make_gui(types.SimpleNamespace(gui_view=None), threading.Event(), ListLog()))
    check("GU11 window cannot be made: None + why, icon removed again", g2 is None and
          "could not be made" in why and gw2.removed == gw2.items and len(gw2.items) == 1, (why, gw2.removed))


def stdin_checks(path):
    """GK: the keys thread's Terminal reader (select on a pipe instead of the real stdin)."""
    p = load(path, "k", "v0.5")
    rfd, wfd = os.pipe()
    q = threading.Event()
    read_line = p.stdin_lines(q, rfd)
    os.write(wfd, b"t4\nq")
    a = read_line()
    os.write(wfd, b"\n")
    b = read_line()
    check("GK1 whole lines, split at Return", (a, b) == ("t4", "q"), (a, b))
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
    check("GK2 quitting ends a waiting read within ~0.2 s (no stdin held at exit)", not th.is_alive() and
          out.get("line") == "" and out.get("s", 9) < 0.9, out)
    q2 = threading.Event()
    r2 = p.stdin_lines(q2, rfd)
    os.close(wfd)
    try:
        r2()
        eof = False
    except EOFError:
        eof = True
    os.close(rfd)
    check("GK3 end of input = EOFError (the app quits as before)", eof, eof)


def e2e_checks_v06(path):
    """Real main(), real threads, the fake AppKit: the window runs on the main thread."""
    def start_pt(w, m):
        w.sim.next_ping = time.perf_counter() + 0.02
        w.sim.at(0.01, [])
        w.pt_on = True

    def gui_run(steps, gw, **kw):
        return with_appkit(gw, lambda: run_main(path, steps, pt_on=False, layout="v0.5", **kw))

    # GE1 Terminal q while the window runs
    gw = GuiWorld()
    t0 = time.time()
    r = gui_run([0.3, start_pt, wait_ready(3.0), 0.8, "q"], gw)
    check("GE1 the window ran on the MAIN thread; q ended it quickly", r.rc == 0 and
          gw.run_thread == threading.main_thread().name and not gw.hung and time.time() - t0 < 8 and
          "Window: the FabPL icon is by the clock" in r.log, (r.rc, gw.run_thread, gw.hung, r.log[-300:]))
    check("GE1 icon went green while ready; removed at the end; app stopped as before",
          any(ti[0][1] == "systemGreenColor" for ti in gw.titles) and gw.removed == gw.items and
          "App stopped" in r.log and "APP ERROR" not in r.log and "WINDOW ERROR" not in r.log, gw.titles[-3:])
    check("GE1 the window showed 'Pro Tools talks to FabPL' and an event line",
          any(l.text == "Pro Tools talks to FabPL (HUI, row 1)" for l in gw.labels) and
          any(CLOCK_RE.match(l.text or "") for l in gw.labels), [l.text for l in gw.labels][:12])
    # GE2 the window's Quit: Cancel first, then Quit
    gw = GuiWorld(answers=[1001, 1000], script=[(1.5, "click Quit"), (2.0, "click Quit")])
    t0 = time.time()
    r = gui_run([0.3, start_pt, 30.0, "q"], gw)
    check("GE2 Quit in the window (after a Cancel) ends the app", r.rc == 0 and not gw.hung and
          time.time() - t0 < 8 and "(Quit in the window)" in r.log and len(gw.alerts) == 2 and
          "App stopped" in r.log, (r.rc, gw.hung, len(gw.alerts), r.log[-300:]))
    # GE3 Ctrl+C while the window runs; the old handler is back afterwards
    before = signal.getsignal(signal.SIGINT)
    gw = GuiWorld(script=[(1.0, "sigint")])
    r = gui_run([0.3, start_pt, 30.0, "q"], gw)
    check("GE3 Ctrl+C = quit; Ctrl+C handler restored", r.rc == 0 and not gw.hung and "App stopped" in r.log and
          signal.getsignal(signal.SIGINT) is before, (gw.hung, signal.getsignal(signal.SIGINT)))
    # GE4 Terminal q while the guide is open: the app waits until it is closed
    gw = GuiWorld(script=[(0.8, "click HUI setup guide")], modal_s=1.5)
    r = gui_run([0.3, start_pt, 1.0, "q"], gw)
    al = gw.alerts[0] if gw.alerts else {}
    check("GE4 q while the guide is open: stops only after it is closed", r.rc == 0 and not gw.hung and al and
          gw.stop_calls and gw.stop_calls[0] >= al["close"], (gw.stop_calls, al))
    # GE5 the window cannot be made -> Terminal only, keys work
    gw = GuiWorld(fail="NSPanel")
    r = gui_run([0.3, start_pt, wait_ready(3.0), "s", "q"], gw)
    check("GE5 window failed: said, Terminal only, s and q work", r.rc == 0 and gw.run_thread is None and
          "the window could not be made" in r.log and "Terminal only" in r.log and "STATUS:" in r.log,
          r.log[-400:])
    # GE6 SHOW_MENU_BAR False: AppKit never touched
    gw = GuiWorld()
    r = gui_run([0.3, "q"], gw, patch={"SHOW_MENU_BAR": False})
    check("GE6 SHOW_MENU_BAR False: no icon, said", r.rc == 0 and gw.items == [] and gw.policy is None and
          "SHOW_MENU_BAR (line 71) is False - Terminal only" in r.log, r.log[-300:])

# ---- Broken copies ---------------------------------------------------------------------------
MUTANTS = [
    ("auto press repeats on the same screen", "self.fix_failed_row1 = h.rows()[0]\n                self.fix = None",
     "self.fix = None"),
    ("knob messages not split", "n = min(left, MAX_STEPS_PER_MESSAGE)", "n = min(left, MAX_DELTA)"),
    ("knobs act while busy", 'elif kind == "ready" or (allow_busy_travel', 'elif kind != "red" or (allow_busy_travel'),
    ("pages one at a time", "self.scroll(toward, SIZE_FOR_PAGES[min(remaining, PAGES_PER_BIG)], t)",
     "self.scroll(toward, SIZE_FOR_PAGES[1], t)"),
    ("lost message never seen", 'elif t - p["t"] >= LOST_AFTER_MS / 1000.0:', "elif False:"),
    ("even page not corrected", "if h.page % 2 == 1 and h.page <= MAX_PAGE:\n            return", "return"),
    ("swipes anywhere", "if x <= SWIPE_BORDER_PX and dx > 0:", "if dx > 0:"),
    ("solo on SELECT 2", 'SELECT_PORTS = {"on off": 2, "solo": 4,', 'SELECT_PORTS = {"on off": 2, "solo": 3,'),
    ("SELECT 2 allowed", "ALLOWED_PORTS = (PORT_INSERT_PARAM, 2, 4, 5)", "ALLOWED_PORTS = (PORT_INSERT_PARAM, 2, 3, 4, 5)"),
    ("Fab Q4 toggles in Parameter mode", 'if h.param_mode() is True and not h.rows()[0].startswith("Insert"):',
     "if False:"),
    ("dialog not seen", '("dialog onscreen", ', '("dialog onscreen!!", '),
    ("always slow", "return fast, per", "return slow, per"),
    ("plug-in not checked", 'if PLUGIN_MATCH not in h.plugin:\n            return "red"',
     'if False:\n            return "red"'),
    ("lost pings ignored", "if not h.connected(t):\n            return \"red\"", "if False:\n            return \"red\""),
    ("run forgotten per band change", '        self.travel_failed = None\n        self.travel = {"target"',
     '        self.travel_failed = None\n        self.run_dir = None\n        self.travel = {"target"'),
    ("quit does not blank", "                drawer.blank()\n", "                pass\n"),
    ("pings not answered", ("                    sender.send(PING_REPLY)   # answered at once, whatever the worker is doing",
                            "            self.send(PING_REPLY)"),
     ("                    pass", "            pass")),
    ("front app ignored", "        if not REQUIRE_PRO_TOOLS_FRONT:\n            return True", "        return True"),
    ("speed curve upside down", "        frac = (1000.0 / per - lo) / (hi - lo)", "        frac = (hi - 1000.0 / per) / (hi - lo)"),
    ("no cap", "units = min(abs(amount) * upc, MAX_UNITS_PER_REPORT)", "units = abs(amount) * upc"),
    ("open loop paging", 'if h.page_version > p["pv0"]:', "if True:"),
    ("swipe default flipped", 'SWIPE_IN_FROM_RIGHT = "next band"', 'SWIPE_IN_FROM_RIGHT = "previous band"'),
    ("presses without a check", '        if not self.can_act("knob press", t):\n            return\n', ""),
    ("stopped band change not red", 'self.travel_failed = "page %s - press Fab Q4" % page', "pass"),
    ("cannot-hear hint missing", "if h.pings >= HINT_AFTER_PINGS:", "if False:"),
    ("restart not forgotten", "if gap is not None and gap >= PING_LOST_S:", "if False:"),
    ("no pause after a short run", '                tr["wait_until"] = self.last_scroll + RUN_PAUSE_MS / 1000.0',
     '                self.scroll(toward, SIZE_FOR_PAGES[1], t)\n                return'),
    # v0.1
    ("Fine does not slow the knob", "upc = 1                       # Fine held", "upc = upc                     # Fine held"),
    ("Fine switches not sent", "            self.alt_due = FINE_SENDS_ALT_FINE or FINE_PRESSES_F5\n            self.say(",
     "            self.alt_due = False\n            self.say("),
    ("ALT/FINE never let go", "                self.alt_switch(False)\n                extra = \" + HUI ALT/FINE let go\"",
     "                extra = \" + HUI ALT/FINE let go\""),
    ("UNDO allowed in zone 08", "v in (PORT_ALT_FINE, 0x40 + PORT_ALT_FINE)", "(v & 0x0F) in (3, PORT_ALT_FINE)"),
    ("ALT/FINE left held at quit", "                app.release_fine(now())", "                pass"),
    ("band keys while ALT/FINE is held",
     '            self.say("%s (%s) ignored - let go of Fine first (%s)" % (action, source, self.held_what()), t)\n            return',
     '            pass'),
    ("unused bands not skipped", "above = [n for n in in_use if n > now_band]",
     "above = [n for n in range(now_band + 1, MAX_BAND + 1)]"),
    ("previous goes below the lowest in use", "below = [n for n in in_use if n < now_band]",
     "below = [n for n in range(1, now_band)]"),
    ("New Band = lowest free", "([n for n in free if n > top] or free)", "(free)"),
    ("New Band not read back", "if v is not None and v >= 1:", "if True:"),
    ("unreadable Used counted unused", "in_use = [n for n, v in enumerate(vals, 1) if v != 0]\n        listing",
     "in_use = [n for n, v in enumerate(vals, 1) if v]\n        listing"),
    ("AX window picked without the track", "and (track is None or (x[1] and same_track(x[1], track)))]", "]"),
    ("no new search after a window switch", 'c["entry"] == self.param_entries and self.ax.attr', "self.ax.attr"),
    ("all-zero bands trusted", "            if any(v for v in vals):\n                break", "            break"),
    ("knobs act while adding a band", '        if self.pending_new is not None:\n            return "busy", "New Band"',
     '        if False:\n            return "busy", "New Band"'),
    ("swipe border back to 40", "SWIPE_BORDER_PX = 100", "SWIPE_BORDER_PX = 40"),
    ("ALT/FINE during a band change", "self.hui.connected(t) and self.travel is None and \\\n", "self.hui.connected(t) and \\\n"),
    ("INSERT/PARAM pressed with ALT/FINE held", "        if self.held():                          # no INSERT/PARAM", "        if False:                          # no INSERT/PARAM"),
    ("one window trusted whatever it says", "            if (want and letter and letter != want) or (track and tr and "
     "not same_track(tr, track)):", "            if False:"),
    # v0.2
    ("F5 not pressed", "            if FINE_PRESSES_F5:\n                self.f5_press(True)",
     "            if False:\n                self.f5_press(True)"),
    ("F5 not pressed again on let go", "            if self.f5_on:\n                self.f5_press(False)\n                extra",
     "            if self.f5_on:\n                extra"),
    ("F5 after ALT/FINE", ("            if FINE_PRESSES_F5:\n                self.f5_press(True)\n                self.say(\"HUI F5 pressed (Fine): plug-in knobs in fixed mode\", t)\n",
                           "                self.say(\"HUI ALT/FINE held (Fine)\", t)\n"),
     ("", "                self.say(\"HUI ALT/FINE held (Fine)\", t)\n            if FINE_PRESSES_F5:\n                self.f5_press(True)\n                self.say(\"HUI F5 pressed (Fine): plug-in knobs in fixed mode\", t)\n")),
    ("F5 left on at quit", "        if self.f5_on:\n            self.f5_press(False)\n            self.say(\"HUI F5 pressed again (quit)",
     "        if False:\n            self.f5_press(False)\n            self.say(\"HUI F5 pressed again (quit)"),
    ("all F-keys allowed", "self.button_zone == ZONE_FKEYS and v in (PORT_F5, 0x40 + PORT_F5)",
     "self.button_zone == ZONE_FKEYS and (v & 0x0F) < 8"),
    ("F5 outside Parameter mode", "                (not FINE_PRESSES_F5 or self.hui.param_mode() is True):",
     "                True:"),
    ("band keys while F5 is on", "        return self.alt_held or self.f5_on", "        return self.alt_held"),
    ("F5 kept over a restart", "            self.f5_on = False\n            self.alt_due = self.fine",
     "            self.alt_due = self.fine"),
    # v0.3
    ("test leaves Fine held when stopped", "        if self.fine:\n            self.ft_fine(False, t)\n        g = globals()",
     "        g = globals()"),
    ("test settings not restored when stopped",
     '        g = globals()\n        g["FINE_SENDS_ALT_FINE"], g["FINE_PRESSES_F5"] = ft["saved"]\n        if why:',
     '        if why:'),
    ("test does not wait for Pro Tools in front", 'if name is None or "pro tools" in name.lower():', "if True:"),
    ("SD+ use does not stop the test", 'if self.test is not None and kind in ("dial", "key", "touch"):', "if False:"),
    ("no early stop", "abs(v - p0) > FINE_TEST_MAX_MOVE and", "False and"),
    ("verdict always finer", "if per < 0.6 * per_a:", "if True:"),
    ("no E warning", "abs(moved_e) < 0.8 * abs(sent_e):", "False:"),
    ("no put back", "elif abs(steps) <= FINE_TEST_PUT_BACK_MAX:", "elif False:"),
    ("unused band not refused", "            if self.band_unused(ft[\"band\"]):", "            if False:"),
    ("back always the full count", 'n = FINE_TEST_CLICKS if kind == "clicks" else ft["done"]', "n = FINE_TEST_CLICKS"),
    # v0.4: Fine by scrolls
    ("v04 put: no button check", 'if self.mouse.hands()[0] is not False:\n            raise PointerTaken("a mouse button is down (or cannot be read)")',
     'if False:\n            raise PointerTaken("a mouse button is down (or cannot be read)")'),
    ("v04 restore although the mouse was taken", "if self.last_put is None or dist(at, self.last_put) > MOVED_PT:\n            return \"left",
     "if self.last_put is None:\n            return \"left"),
    ("v04 restore with a button down (drag)", 'if self.mouse.hands()[0] is not False:\n            return "left where it is',
     'if False:\n            return "left where it is'),
    ("v04 no undo", 'self.stop(t, str(exc), "undo")\n            self.undo = exc', 'self.stop(t, str(exc), "stopped")'),
    ("v04 undo the same way", "self.mouse.scroll(-exc.px, self.spot)", "self.mouse.scroll(exc.px, self.spot)"),
    ("v04 scroll without Command", "q.CGEventSetFlags(ev, q.kCGEventFlagMaskCommand)", "q.CGEventSetFlags(ev, 0)"),
    ("v04 warp instead of a move", "        self.moves += 1\n        self.q.CGEventPost(self.q.kCGHIDEventTap, ev)",
     "        self.moves += 1\n        self.q.CGWarpMouseCursorPosition((x, y))"),
    ("v04 move with a button flag", "        q.CGEventSetFlags(ev, 0)                   # no modifier",
     "        q.CGEventSetFlags(ev, q.kCGEventFlagMaskCommand)                   # no modifier"),
    ("v04 no cheap guard", "        if self.last_put is None or self.arrive is not None:\n            return\n        at = self.mouse.pointer()",
     "        return\n        at = self.mouse.pointer()"),
    ("v04 other parameters not checked", 'bad = [(n, a, b) for n, a, b in changed if n != "Band %d Frequency" % self.band]',
     "bad = []"),
    ("v04 no per-pixel limit", "if abs(pct) > FINE_MAX_PCT_PER_PX * pixels:", "if False:"),
    ("v04 no hit test before scrolls", "        if same is False:\n            raise Halt(why.replace(",
     "        if False:\n            raise Halt(why.replace("),
    ("v04 no frame check before scrolls", 'if self.screen.frame(self.c["win"]) != self.frame:', "if False:"),
    ("v04 no front check before scrolls", '            raise Halt("Pro Tools is not the front app" if front is False else',
     '            pass\n        if False:\n            raise Halt("Pro Tools is not the front app" if front is False else'),
    ("v04 pointer not back on let go", 'where = "left where it is - you have the mouse" if self.state == "taken" else self.restore(t)',
     'where = "kept"'),
    ("v04 pointer back after you took it", 'where = "left where it is - you have the mouse" if self.state == "taken" else self.restore(t)',
     "where = self.restore(t)"),
    ("v04 box side ignored", 'off = HZ_SPOT if side == "above" else HZ_SPOT_BELOW', "off = HZ_SPOT"),
    ("v04 any shape aimed", "if shape is None or shape not in (BELL, NOTCH):", "if shape is None:"),   # rev 41: re-aimed
    ("v04 other knobs scroll too", "        if i != FINE_TEST_KNOB:\n            self.fine_ignore(", "        if False:\n            self.fine_ignore("),
    ("v04 waiting pixels not capped", "room = FINE_PENDING_MAX_PX - abs(self.pending + px)", "room = 9999"),
    ("v04 band keys during Fine", "return self.alt_held or self.f5_on or self.aim is not None", "return self.alt_held or self.f5_on"),
    ("v04 no still check", "if dist(self.mouse.pointer(), self.home) > STILL_PT:", "if False:"),
    ("v04 Pro Tools front not checked before aiming", '        if front is not True:\n            self.refuse("Pro Tools is not the front app"',
     '        if False:\n            self.refuse("Pro Tools is not the front app"'),
    ("v04 arrival never checked", "        if self.arrive is None:\n            return True\n        p, deadline = self.arrive",
     "        return True\n        p, deadline = self.arrive"),
    ("v04 app error not caught", "        except Exception as exc:              # never leave the pointer to chance",
     "        except ZeroDivisionError as exc:              # never leave the pointer to chance"),
    ("v04 scroll never checked", 'self.inflight = {"px": px, "before": self.snap, "due": t + FINE_CHECK_S, "undo": False}',
     "self.inflight = None"),
    ("v04 no stop when nothing moves", "if self.no_move >= FINE_NO_MOVE_STOP:", "if False:"),
    ("v04 band / window change not checked", "if self.app.param_entries != self.entry or self.app.cur_band() != self.band:",
     "if False:"),
    ("v04 quit leaves the pointer", "        if self.aim is not None:\n            self.aim.quit(t)\n            self.aim = None",
     "        if self.aim is not None:\n            self.aim = None"),
    ("v04 checked too early", '"due": t + FINE_CHECK_S, "undo": False}', '"due": t, "undo": False}'),
    ("v04 change while moving not checked", "        if during:\n            raise Halt(", "        if False:\n            raise Halt("),
    ("v04 F5 / ALT left on", ("FINE_SENDS_ALT_FINE = False ", "FINE_PRESSES_F5 = False "), ("FINE_SENDS_ALT_FINE = True ", "FINE_PRESSES_F5 = True ")),
    ("v04 refusal leaves knob 2 dead", "        if self.aim is aim:\n            self.aim = None\n        self.fine_note = aim.short",
     "        self.fine_note = aim.short"),
    ("F-key lights not logged", "elif self.led_zone in (ZONE_PLUGIN, ZONE_FKEYS, ZONE_KEYS) and was != on:",
     "elif self.led_zone == ZONE_PLUGIN and was != on:"),

    # v0.5: the user's layout, Dynamics mode, the Bands picker, AX steps on their own thread
    ("v051 SD+ use does not stop the Pro-Q 4 test", 'if self.qtest is not None and kind in ("dial", "key", "touch"):',
     "if False:"),
    ("v051 test stop leaves Audition on", 'if self.keys_down[i] and self.key_down_action[i] in ("fine", "audition"):',
     'if self.keys_down[i] and self.key_down_action[i] in ("fine",):'),
    ("v051 Shape not put back", 'if qt["k"] >= qt.get("shape_steps", 0):', "if True:"),
    ("v051 test stop leaves Dynamics mode", 'if qt["mode0"] == "standard" and self.mode == "dynamics" and not self.fine:',
     "if False:"),
    ("v05 banner still says Press Fab Q4", 'if banner is not None and "fab q4" not in KEY_ACTIONS.values()',
     "if False"),
    ("v05 Shape past the last shape (end ignored)", " or (sign > 0 and value >= AX_MAX) or end == value):",
     " or (sign > 0 and value >= AX_MAX)):"),
    ("v05 Shape steps down from Bell", "if value is not None and ((sign < 0 and value <= 0) or ", "if value is not None and ("),
    ("v05 Threshold top ignored", "(sign < 0 and value <= 0) or (sign > 0 and value >= AX_MAX) or end",
     "(sign < 0 and value <= 0) or end"),
    ("v05 Shape clicks during a step queued", '            if self.stepper.pending(key):\n                self.counts["shape clicks dropped"]',
     '            if False:\n                self.counts["shape clicks dropped"]'),
    ("v05 Dynamics waiting steps not capped",                                                  # rev 46: re-aimed
     "            steps = sign * min(abs(amount) * per_click, cap)\n            left = self.stepper.steps(key, el, \"Band %d %s\" % (band, name), steps, cap, info, burst=kind == \"dyn\")",
     "            steps = sign * abs(amount) * per_click\n            left = self.stepper.steps(key, el, \"Band %d %s\" % (band, name), steps, 99, info, burst=kind == \"dyn\")"),
    ("v05 direction change keeps waiting steps", 'if job is None or job["kind"] != "steps" or (job["left"] > 0) != (steps > 0):',
     'if job is None or job["kind"] != "steps":'),
    ("v05 Audition not off at a mode change", '        self.audition_off(t, "mode change")      # (after the flush',
     '        pass      # (after the flush'),
    ("v051 flush drops switches (Audition off)",            # rev 23: v0.9.4 keeps the Range key's job too
     'drop = [k for k, job in self.jobs.items() if job["kind"] not in ("switch", "range")]', "drop = list(self.jobs)"),
    ("v05 Audition not off at a band change", '        self.audition_off(t, "band change")\n        self.band_go(target, action, t)',
     '        self.band_go(target, action, t)'),
    ("v05 Audition left on at quit", '            res = self.stepper.do({"kind": "switch", "el": a["el"], "want": 0}, None)',
     '            res = {}'),
    ("v05 Audition stays on when the key is let go", '        if not down:\n            self.audition_off(t, "key let go")\n            return',
     '        if not down:\n            return'),
    ("v05 Spectral key on the wrong parameter", 'DYN_KEYS = {"spectral": "Spectral Enabled",', 'DYN_KEYS = {"spectral": "Spectral Density",'),
    ("v05 mode change while Fine is held", '        if self.fine or self.held():\n            self.say("MODE ignored',
     '        if False:\n            self.say("MODE ignored'),
    ("v05 Fab Q4 on a tap", "        if held_s >= FAB_Q4_HOLD_S:\n            self.mode_key_fired = True",
     "        if True:\n            self.mode_key_fired = True"),
    ("v05 knobs act while the picker shows", '        if self.picker is not None:\n            self.ax_ignore("knob %d ignored - the Bands picker',
     '        if False:\n            self.ax_ignore("knob %d ignored - the Bands picker'),
    ("v05 picker fields = slots 1-3", "        self.picker_slot(KEYS + field, ", "        self.picker_slot(field, "),
    ("v05 picker stays open after a pick", '        self.picker_close(t, "picked band %d with %s" % (band, source))\n', ""),
    ("v05 picker opens with the Fine key held", '        if self.fine or self.held():\n            self.say("BANDS ignored',
     '        if self.held():\n            self.say("BANDS ignored'),
    ("v05 picker stays after a window switch", 'if self.picker is not None and self.picker["entry"] != self.param_entries:',
     "if False:"),
    ("v05 Dynamics knobs over HUI", '        if self.mode == "dynamics":\n            return "dyn"\n', ""),
    ("v05 Fine + knob 4 = Shape", 'if i == 3 and KNOB_4 == "shape" and not self.fine:', 'if i == 3 and KNOB_4 == "shape":'),
    ("v05 Fine slows Slope to 1 unit", 'if self.fine and not (i == 3 and KNOB_4 == "shape"):', "if self.fine:"),
    ("v05 no new snapshot after Slope", "        if self.resnap:\n            self.resnap_check()",
     "        if False:\n            self.resnap_check()"),
    ("v05 no grace for a late Slope", '            bad = [x for x in bad if x[0] != "Band %d Slope" % self.band]',
     "            pass"),
    ("v05 Fine down keeps waiting AX steps", '            if self.stepper is not None and self.stepper.flush():\n                self.say("FINE: waiting',
     '            if False:\n                self.say("FINE: waiting'),
    ("v05 AX steps in the worker", "        stepper = AxStepper(ax, inbox.put, now, threaded=True) if ax is not None else None",
     "        stepper = None"),
    # v0.5.2
    ("v052 hint after 5 pings again", "HINT_AFTER_PINGS = 30 ", "HINT_AFTER_PINGS = 5  "),
    ("v052 no 'Pro Tools is starting' state",
     '            return "busy", "Waiting for Pro Tools", "Pro Tools is starting (pings only so far)"\n', ""),
    ("v052 bypass key shows Dynamics Enabled", '(v < 1 if action == "dynamics bypass" else v >= 1)', "(v >= 1)"),
    ("v053 empty display not named", "            if not (rows[0] + rows[1]).strip():      # v0.5.3",
     "            if False:      # v0.5.3"),
    ("v052 END text drift not said", "            if texts:\n                back +=", "            if False:\n                back +="),
    # rev 10 (v0.6)
    ("v06 old port names", 'PORT_TO_PRO_TOOLS = CLIENT_NAME', 'PORT_TO_PRO_TOOLS = "SFS HUI Output"'),   # rev 28 re-aimed
    ("v06 old ports not refused", "    if old:\n        return refuse(\"The old ports",          # rev 31: re-aimed
     "    if False:\n        return refuse(\"The old ports"),
    ("v06 events never merged", 'e["key"] == key and t - e["t"] <= EVENT_MERGE_S', 'False'),
    ("v06 merge forgets the first value", '            before = last["before"]\n            self.events.remove',
     '            pass\n            self.events.remove'),
    ("v06 events not capped", "self.events = collections.deque(maxlen=WINDOW_EVENTS)",
     "self.events = collections.deque(maxlen=50)"),
    # (rev 11: "twist line without AX texts" dropped - the watch gives the same texts since v0.6.1, so it is not a fault)
    ("v06 AX steps a line each", 'key=("val", band, short),', 'key=None,'),
    ("v06 no mode line", '        self.event("Mode: %s" %', '        str("Mode: %s" %'),
    ("v06 red said every time", 'if kind == "red" and head != self.red_said:', 'if kind == "red":'),
    ("v06 worker never publishes", "            app.publish(t)\n", "            pass\n"),
    ("v06 window activates (steals focus)", 'self.k("NSWindowStyleMaskNonactivatingPanel", 128))',
     'self.k("NSWindowStyleMaskTitled", 1))'),
    ("v06 stop without an event", "        self.nsapp.postEvent_atStart_(ev, True)", "        pass"),
    ("v06 quit while an alert is open", "if self.quit_req.is_set() and not self.modal:", "if self.quit_req.is_set():"),
    ("v06 quit without asking", "        if answer == self.k(\"NSAlertFirstButtonReturn\", 1000):", "        if True:"),
    ("v06 window run off the main thread", "            old_sigint = install_sigint(quit_req)\n            try:\n"
     "                gui.run()", "            old_sigint = install_sigint(quit_req)\n            try:\n"
     "                threading.Thread(target=gui.run).start()"),                         # rev 31: re-aimed (2 runs now)
    ("v06 Ctrl+C handler not restored", "                restore_sigint(old_sigint)\n", "                pass\n"),
    ("v06 window error thrown", "    except Exception as exc:\n        gui.errors += 1",
     "    except ZeroDivisionError as exc:\n        gui.errors += 1"),
    ("v06 timer not in common modes", "fd.NSRunLoopCommonModes)   # also while", '"kCFRunLoopDefaultMode")   # also while'),
    ("v06 all events shown", "ev = list(events)[-WINDOW_EVENTS:]", "ev = list(events)"),
    ("v06 no fallback when the window fails", "    except Exception as exc:\n        gui.close()\n        return None",
     "    except ZeroDivisionError as exc:\n        gui.close()\n        return None"),
    ("v06 stdin reader ignores quitting", "        while not quit_req.is_set():\n            if b",
     "        while True:\n            if b"),
    ("v06 stdin reader blocks", "ready, _, _ = select.select([f], [], [], 0.2)", "ready = [f]"),
    ("v061 watch never reads", '        if els:\n            self.stepper.read(("watch",)',
     '        if False:\n            self.stepper.read(("watch",)'),
    ("v061 no baseline on a new window", ("            self.watch_vals = {}\n", "if first or old is None"),
     ("            pass\n", "if old is None")),
    ("v061 the app's switch reported twice", '            self.watch_note(full, res["after"], res.get("desc", ""), entry)\n',
     ""),
    ("v061 merge only with the last line", "same = [e for e in self.events if key", "same = [e for e in list(self.events)[-1:] if key"),
    ("v061 Hide does nothing", "        self.panel.orderOut_(None)            # the icon", "        pass            # the icon"),
    ("v06 keys thread never quits", "    finally:\n        quit_req.set()\n", "    finally:\n        pass\n"),
    # v0.6.2: Frequency ramp, new band switched on, the picker shows all bands
    ("v062 ramp ignored", "            frac **= FREQUENCY_RAMP", "            pass"),
    ("v062 ramp on every knob", "        if name == KNOB_FREQUENCY[0]:\n            frac **=", "        if True:\n            frac **="),
    ("v062 new band not switched on", '            more = self.enable_new(pn["band"], t)', '            more = ""'),
    ("v062 switch-on not read back", 'if self.ax.step(el, "AXIncrement") and (self.ax.number(el) or 0) >= 1:',
     'if self.ax.step(el, "AXIncrement"):'),
    ("v062 unused band picked = only go there", '        if band not in p["used"]:\n            self.picker_close(t, "picked unused',
     '        if False:\n            self.picker_close(t, "picked unused'),
    ("v062 picker shows only bands in use", "        bands = list(range(1, MAX_BAND + 1))          # v0.6.2",
     "        bands = list(range(1, MAX_BAND + 1)) if vals is None else [n for n, v in enumerate(vals, 1) if v != 0]  #"),
    ("v062 picker always opens on bands 1-11",
     "        first = ((cur - 1) // PICKER_SLOTS) * PICKER_SLOTS if cur in bands else 0", "        first = 0"),
    ("v062 picked band ignored ('after highest' instead)", "pick = ([band] if band in free else []) if band is not None else ",
     "pick = "),
    ("v062 unused key looks like a band in use", 'keys.append(("Band %d" % n, "+ add", "unused", band_colour(n)))',
     'keys.append(("Band %d" % n, "", "key", band_colour(n)))'),                  # rev 26: v0.9.7's colour
    ("v062 FREQUENCY_RAMP not checked", '        problems.append("FREQUENCY_RAMP must be', '        str("FREQUENCY_RAMP must be'),
]


MUTANTS += [
    ("v071 dB range ignored (always 30)", "DOT_Y_RANGE_PT / float(db_range) * db", "DOT_Y_RANGE_PT / 30.0 * db"),
    ("v071 AudioSuite uses the insert range", "setting = DB_RANGE_AUDIOSUITE if audiosuite else DB_RANGE_INSERT",
     "setting = DB_RANGE_INSERT"),
    ("v071 no widening", "if r >= setting and top <= r + 0.005:", "if r >= setting:"),
    ("v071 widening at exactly the range", "if r >= setting and top <= r + 0.005:", "if r >= setting and top < r:"),
    ("v071 widening counts every shape", "if shape in GAIN_SHAPES and abs(db) > top:", "if abs(db) > top:"),
    ("v071 AudioSuite shift ignored", 'return rng, (AS_DOT_SHIFT if audiosuite else (0.0, 0.0)), ""',
     'return rng, (0.0, 0.0), ""'),
    ("v071 shift on insert windows too", 'return rng, (AS_DOT_SHIFT if audiosuite else (0.0, 0.0)), ""',
     'return rng, AS_DOT_SHIFT, ""'),
    ("v071 range settings not checked", "if isinstance(value, bool) or value not in DB_RANGES:", "if False:"),
    ("v071 other dots at 30 dB", "o = dot_xy(ohz, 0.0 if oshape == NOTCH else odb, rng, shift)",
     "o = dot_xy(ohz, 0.0 if oshape == NOTCH else odb)"),                                       # rev 41: re-aimed
    ("v071 widening not said", "if rng != setting and self.said_range != (rng, who):", "if False:"),
    ("v07 AudioSuite windows not recognised", 'elif low.replace(" ", "").startswith(AS_TITLE):\n                out.append',
     'elif False:\n                out.append'),
    ("v07 window poll never runs", "        self.suite_poll(t)                       # v0.7:", "        pass  #"),
    ("v07 focused insert window ignored", 'if PLUGIN_MATCH.lower() in low and low.startswith("plug"):\n            front = "insert"',
     'if False:\n            front = "insert"'),
    ("v07 AudioSuite knobs over HUI", 'return "hui" if self.suite is None else "as"', 'return "hui"'),
    ("v07 HUI not blocked", '        if self.suite is None:\n            return False\n        self.counts["HUI NOT SENT',
     '        if True:\n            return False\n        self.counts["HUI NOT SENT'),
    ("v07 new AudioSuite window keeps the entry", '        if not kept:\n            self.suites += 1',
     '        if False:\n            self.suites += 1'),
    ("v07 two AudioSuite windows accepted", "            if len(suites) > 1:", "            if False:"),
    ("v07 band change pages HUI in AudioSuite", '        if self.suite is None:\n            self.start_travel(target, why, t)',
     '        if True:\n            self.start_travel(target, why, t)'),
    ("v07 switch keys over HUI in AudioSuite", "        if self.suite is not None:\n            self.as_switch(i, action, t)\n",
     "        if False:\n            self.as_switch(i, action, t)\n"),
    ("v07 Fine: AudioSuite window size refused", 'size = AS_WINDOW_SIZE if self.c.get("kind") == "audiosuite" else WINDOW_SIZE',
     "size = WINDOW_SIZE"),
    ("v07 refused Fine: knob 2 still steps", 'if self.suite is not None and self.fine and i == FINE_TEST_KNOB and self.mode',
     'if False and self.fine and i == FINE_TEST_KNOB and self.mode'),
    ("v07 Fine Slope over HUI in AudioSuite", '        if self.suite is None:\n            self.send_knob(3, units)',
     '        if True:\n            self.send_knob(3, units)'),
    ("v07 scroll does not wait for Slope's AX steps", 'return self.suite is not None and self.stepper is not None and self.stepper.pending',
     "return False and self.stepper.pending"),
    ("v07 AudioSuite band not remembered", 's["band"] = last if last in in_use else (in_use[0] if in_use else 1)',
     's["band"] = in_use[0] if in_use else 1'),
    ("v07 band change left running", '        if self.travel:\n            self.end_travel(t, "an AudioSuite window came',
     '        if False:\n            self.end_travel(t, "an AudioSuite window came'),
    ("v07 strip: HUI fields too", "for i, row in enumerate(knob_table() if self.suite is None else ()):",
     "for i, row in enumerate(knob_table()):"),
    ("v07 Fab Q4 not AudioSuite-aware", '        if self.suite is not None:               # v0.7: nothing to the HUI console',
     '        if False:               # v0.7: nothing to the HUI console'),
    ("v07 On/Off / Solo key state from HUI", "if action in SELECT_PORTS and self.suite is not None:", "if False:"),
    ("v07 Terminal test in AudioSuite", 'return "Pro-Q 4 test: not started - AudioSuite mode', 'pass  # "Pro-Q 4 test'),
    ("v07 ALT/FINE in AudioSuite", "        if self.suite is not None:               # v0.7: never in AudioSuite mode\n            return",
     "        pass"),
    ("v07 AudioSuite target = the insert window", 'return s["target"] if s is not None else self.__dict__.get("_hui_cache")',
     'return self.__dict__.get("_hui_cache")'),
    ("v07 one entry for both windows", 'return s["entry"] if s is not None else self.hui_entries', "return self.hui_entries"),
    ("v07 AudioSuite band keys page HUI", "            base = 2 * (self.suite[\"band\"] or 1) - 1", "            pass"),
]

# rev 16 (v0.8): the FabPL link
MUTANTS += [
    ("v08 plug-in name needs the page row again", "            return None\n        if self.header and self.header != self.plugin:",
     "            return None\n        if not re.match(PAGE_PATTERN, self.rows()[0]):\n            return None\n"
     "        if self.header and self.header != self.plugin:"),
    ("v08 pings answered through the link too", "            if answer_pings:                  # v0.8",
     "            if True:                  # v0.8"),
    ("v08 link lost not red", "        if self.link_lost is not None:\n            return \"red\", \"FabPL link stopped\"",
     "        if False:\n            return \"red\", \"FabPL link stopped\""),
    ("v08 link back keeps red", "            self.link_lost = None\n            self.link_back = True\n",
     "            self.link_back = True\n"),         # rev 18: the v0.8.2 line sits between them now
    ("v08 link mode makes its own ports", "    if PORTS == \"link\":                  # v0.8: through the FabPL link",
     "    if False:                  # v0.8: through the FabPL link"),
    ("v08 run ignores the link", "        if conn is not None:             # v0.8: the FabPL link stands in",
     "        if False:             # v0.8: the FabPL link stands in"),
    ("v08 refusal taken as OK", "        if kind != b\"O\":\n            s.close()", "        if False:\n            s.close()"),
    ("v08 reconnect without GO", "        self.retry_note = \"\"\n        self.send_raw(link_frame(b\"G\"))",
     "        self.retry_note = \"\""),
    ("v08 link pings dropped", "        elif kind == b\"P\":\n            if cb is not None:\n                cb((list(PING), 0.0), None)",
     "        elif kind == b\"P\":\n            pass"),
    ("v08 quit leaves the socket open", "        self.wake.set()\n        with self.lock:\n            s, self.sock = self.sock, None",
     "        self.wake.set()\n        with self.lock:\n            s = None"),
    ("v08 restart text says app", "\"link\" if PORTS == \"link\" else \"app\")", "\"app\" if PORTS == \"link\" else \"app\")"),
    ("v08 frames off by one", "            body = self.buf[2:2 + n]\n            self.buf = self.buf[2 + n:]",
     "            body = self.buf[2:1 + n]\n            self.buf = self.buf[1 + n:]"),
    ("v08 no link: own ports silently", "        if why is not None:\n            return refuse(why, bundle)",
     "        if why is not None:\n            conn = None"),                              # rev 31: re-aimed
    ("v08 own-mode refusal forgets the link", "or the FabPL link runs in another Terminal window",
     "runs in another Terminal window"),
    ("v08 GO never sent at start", "        self.callback = callback\n        self.send_raw(link_frame(b\"G\"))",
     "        self.callback = callback"),
    ("v08 app.link not set", "        app.link = conn\n", ""),
    ("v08 lost not reported", "        if self.notify is not None:\n            self.notify(\"lost\", text)", "        pass"),
    ("v08 port line ignores a lost link", "        if self.link_lost is not None:\n            return \"The FabPL link is gone",
     "        if False:\n            return \"The FabPL link is gone"),
    ("v08 settings: any PORTS accepted", "    if PORTS not in (\"link\", \"own\"):", "    if False:"),
    ("v08 shipped with own ports", "PORTS = \"link\"                  # v0.8", "PORTS = \"own\"                  # v0.8"),
]
# rev 17 (v0.8.1): the Terminal SD+
MUTANTS += [
    ("v081 key index not 0-based", "[(0.0, (\"key\", k - 1, True)), (hold, (\"key\", k - 1, False))]",
     "[(0.0, (\"key\", k, True)), (hold, (\"key\", k, False))]"),
    ("v081 hold time ignored", "(hold, (\"key\", k - 1, False))", "(TERM_KEY_TAP_S, (\"key\", k - 1, False))"),
    ("v081 key 0 not refused", "        if not 1 <= k <= KEYS:", "        if not 0 <= k <= KEYS:"),
    ("v081 long hold not refused", "        if not 0 < hold <= TERM_KEY_MAX_S:", "        if not 0 < hold:"),
    ("v081 knob always right", "        step = 1 if n > 0 else -1", "        step = 1"),
    ("v081 one click short", "(\"dial\", k - 1, \"TURN\", step)) for j in range(abs(n))]",
     "(\"dial\", k - 1, \"TURN\", step)) for j in range(abs(n) - 1)]"),
    ("v081 clicks not spaced", "(0.0 if j == 0 else TERM_CLICK_GAP_S, (\"dial\"", "(0.0, (\"dial\""),
    ("v081 click limit not kept", "if n == 0 or abs(n) > TERM_CLICKS_MAX:", "if n == 0 or abs(n) > 99:"),
    ("v081 swipe sides swapped", "        x, x2 = TERM_SWIPES[m.group(1)]", "        x2, x = TERM_SWIPES[m.group(1)]"),
    ("v081 quit in a hold leaves the key held", "                if rest[0] == \"key\" and rest[2] is False:",
     "                if False:"),
    ("v081 quit not seen between events", "        if wait_s > 0 and quit_req.wait(wait_s):",
     "        if wait_s > 0 and time.sleep(wait_s):"),
    ("v081 run line not said", "    say(\"TERMINAL SD+: %s\" % what)\n", "\n"),
    ("v081 not wired into the Terminal keys", "            sd = terminal_sd(line)                # v0.8.1",
     "            sd = None                # v0.8.1"),
    ("v081 refusal not said", "                if isinstance(sd, str):\n                    say(sd)",
     "                if isinstance(sd, str):\n                    pass"),
]
# rev 18 (v0.8.2): the start rule - SoundFlow / the Elgato app running = try the SD+ first
MUTANTS += [
    ("v082 owners refused before the try", "Trying to open the SD+ first ...\" % owner_text(owners))\n",
     "Trying to open the SD+ first ...\" % owner_text(owners))\n        return 2\n"),
    ("v082 force still looks at the apps", "    owners = [] if force else owner_apps_running(running_app_names())",
     "    owners = owner_apps_running(running_app_names())"),
    ("v082 owners not passed to run", "        rc = run(libs, api, log, read_line, conn, owners, bundle)",
     "        rc = run(libs, api, log, read_line, conn, (), bundle)"),                       # rev 31: re-aimed
    ("v082 failure text not told the owners",                                                  # rev 41: re-aimed
     "            return self.gone(t, head, detail, open_failure_text(exc, err, self.owners))",
     "            return self.gone(t, head, detail, open_failure_text(exc, err))"),
    ("v082 owner blamed for a macOS block",                                                   # rev 45: re-aimed
     '    if IORETURN_NOT_PERMITTED in e or "not permitted" in e:\n        return "blocked"\n    busy =',
     '    if owners:\n        return "owners"\n'
     '    if IORETURN_NOT_PERMITTED in e or "not permitted" in e:\n        return "blocked"\n    busy ='),
    ("v082 SoundFlow advice for any owner", "        if any(label == \"SoundFlow\" for label, hits in owners):\n"
     "            why +=", "        if True:\n            why +="),
    ("v082 two owners: 'is running and holds'", "\"are running - one of them holds\" if len(owners) > 1 else ", ""),
    ("v082 beside line not said", "            say(\"%s%s - the SD+ opened for this app alone",
     "            (lambda *a: None)(\"%s%s - the SD+ opened for this app alone"),
    ("v082 window note never put in", "                self.event(self.beside + \" - the SD+ is this app's\", t)",
     "                pass"),
    ("v082 window note at the start (scrolls off)", "        app.beside = beside              # v0.8.2",
     "        app.beside = beside; app.beside_said = True; app.event(beside, now())              # v0.8.2"),
    ("v082 status line missing", "            lines.append(\"SD+: opened for this app alone; %s\" % self.beside)",
     "            pass"),
    ("v082 owner_text without process names", "\"%s (%s)\" % (label, \", \".join(sorted(set(hits))))",
     "\"%s\" % label"),
    ("v082 link-back text never used", "                if PORTS == \"link\" and self.link_back:",
     "                if False:"),
    ("v082 link-back text also for own ports", "                if PORTS == \"link\" and self.link_back:",
     "                if self.link_back:"),
    ("v082 link back not noted", "            self.link_back = True\n", ""),
    ("v082 link back noted at start", "        self.link_back = False        # v0.8.2",
     "        self.link_back = True        # v0.8.2"),
    ("v082 quit status says GONE","                    \"closed by this app (q)\" if getattr(c, \"closing\", False) "
     "else      # v0.8.2: the quit status\n", ""),
]


# rev 19 (v0.9): the spot hunt ("v04 0 dB aimed" dropped - 0.00 dB is aimed now)
MUTANTS += [
    ("v09 boost box never flips", 'return "below" if off >= BOX_FLIP_PT[0] else "above"', 'return "above"'),
    ("v09 cut box never flips", 'return "above" if -off >= BOX_FLIP_PT[1] else "below"', 'return "below"'),
    ("v09 0 dB guessed below", "    if db > -0.005:\n        return \"below\" if off",
     "    if db > 0.005:\n        return \"below\" if off"),
    ("v09 no other side", 'for s in (side, "below" if side == "above" else "above"):', "for s in (side,):"),
    ("v09 only the guessed range",
     "for rng in first + (self.app.fine_ranges.get(self.win), guess, self.setting) + tuple(FINE_SPOT_RANGES):",
     "for rng in (guess,):"),
    ("v09 no memory", "mem = self.app.fine_spots.get((self.win, band))", "mem = None"),
    ("v09 memory not stored", "        self.app.fine_spots[(self.win, self.band)] = (sp[\"range\"]",
     "        (sp[\"range\"]"),
    ("v09 memory used although the Gain changed", "if mem is not None and mem[2] == gain_text and (",
     "if mem is not None and ("),
    ("v09 window range not remembered", "        self.app.fine_ranges[self.win] = sp[\"range\"]\n", ""),
    ("v09 test read too early", '"due": t + FINE_SPOT_WAIT_S, "undo": False, "test": True}',
     '"due": t + FINE_CHECK_S, "undo": False, "test": True}'),
    ("v09 nothing moved = stop", '                self.next_spot(self.app.clock(), "nothing moved" + (", also after a '
     '%d px wake scroll" % FINE_WAKE_PX\n                                                                    if inf.get('
     '"retest") else ""))', '                raise Halt("nothing moved")'),
    ("v09 other moved = stop", 'if inf.get("test") and exc.kind == "other":', "if False:"),
    ("v09 too far = hunt on", 'if inf.get("test") and exc.kind == "other":', 'if inf.get("test"):'),
    ("v09 click lost on a miss", "                self.pending += inf[\"px\"]     # the click", "                pass     # the click"),
    ("v09 click lost after an undo", "            self.pending += 0 if exc.wake else exc.px      # v0.9.2: a wake scroll's "
     "undo: the click was kept already\n            self.next_spot(", "            self.next_spot("),
    ("v09 spot cap ignored", "            if len(spots) >= FINE_SPOT_TESTS:\n                break", "            pass"),
    ("v09 hunt goes on after let go", "        if self.release:\n            self.finish(t)\n            return\n"
     "        again = self.awake", "        again = self.awake"),
    ("v09 the same place tested twice", "            if any(dist(sp[\"dot\"], o[\"dot\"]) < 1.0 and dist(sp[\"spot\"], o[\"spot\"]) "
     "< 1.0 for o in spots):\n                continue", "            if False:\n                continue"),
    ("v09 a skipped spot ends the plan", "                skipped.append((\"%d dB %s\" % (rng, side), why, short))\n"
     "                continue", "                return None, why, short"),
    ("v09 re-aim box check vs the first snapshot", "last, now_snap = self.snap, self.snapshot()",
     "last, now_snap = self.before, self.snapshot()"),
    ("v09 hunt undo never sent", '        self.undo = exc\n        self.state = "back"', '        self.undo = exc\n        self.state = "stopped"'),
    ("v09 found never set", "        self.found = True\n", ""),
    ("v09 test = every waiting pixel", "px = min(FINE_SPOT_PX, abs(self.pending)) * (1 if self.pending > 0 else -1)",
     "px = self.pending"),
    ("v09 covered next spot not checked", "            good, why = self.proq_at(self.frame, rel)\n            if not good:\n"
     "                self.stop(t, \"spot %d", "            good, why = True, \"\"\n            if not good:\n"
     "                self.stop(t, \"spot %d"),
    ("v09 undo-not-back goes on hunting", "        if exc.hunt and not wrong:", "        if exc.hunt:"),
    ("v09 f line holds the wrong key", 'plan = [(TERM_FINE_DELAY_S, ("key", fine[0] - 1, True))]',
     'plan = [(TERM_FINE_DELAY_S, ("key", fine[0], True))]'),
    ("v09 f line: no time to click on Pro Tools", 'plan = [(TERM_FINE_DELAY_S, ("key", fine[0] - 1, True))]',
     'plan = [(0.0, ("key", fine[0] - 1, True))]'),
    ("v09 f line: no aim wait", "(TERM_FINE_AIM_S if len(plan) == 1 else TERM_CLICK_GAP_S,", "(TERM_CLICK_GAP_S,"),
    ("v09 f line: second group dropped", "groups = [int(g) for g in m.groups()[1:] if g is not None]",
     "groups = [int(m.group(2))]"),
    ("v09 f line never lets go", "        plan.append((TERM_FINE_END_S, (\"key\", fine[0] - 1, False)))\n", ""),
    ("v09 f2 alone = the Fine test", '    if re.match(r"^f\\s*\\d", low):', "    if False:"),
]

# rev 20 (v0.9.1): the measured box side (user 2026-12-12)
MUTANTS += [
    ("v091 v0.9's early flip (+-142 pt)", "BOX_FLIP_PT = (156.6, 158.1)", "BOX_FLIP_PT = (142.0, 142.0)"),
    ("v091 boost flip uses the cut value", 'return "below" if off >= BOX_FLIP_PT[0] else "above"',
     'return "below" if off >= BOX_FLIP_PT[1] else "above"'),
    ("v091 cut flip uses the boost value", 'return "above" if -off >= BOX_FLIP_PT[1] else "below"',
     'return "above" if -off >= BOX_FLIP_PT[0] else "below"'),
    ("v091 height ignores the range", "off = db * DOT_Y_RANGE_PT / float(db_range)",
     "off = db * DOT_Y_RANGE_PT / 30.0"),
]

# rev 21 (v0.9.2): the wake scroll (round 50: an asleep Pro-Q 4 drops single scrolls under ~13 px)
MUTANTS += [
    ("v092 no wake scroll", 'if FINE_WAKE_PX > 0 and not self.awake and not inf.get("retest"):', "if False:"),
    ("v092 wake although awake", 'if FINE_WAKE_PX > 0 and not self.awake and not inf.get("retest"):',
     'if FINE_WAKE_PX > 0 and not inf.get("retest"):'),
    ("v092 FINE_WAKE_PX 0 still wakes", 'if FINE_WAKE_PX > 0 and not self.awake and not inf.get("retest"):',
     'if not self.awake and not inf.get("retest"):'),
    ("v092 a test's move does not mark awake", "            self.awake = True                 # v0.9.2: it moved", "#"),
    ("v092 wake always up", "px = FINE_WAKE_PX if at is None or at < AX_MAX / 2.0 else -FINE_WAKE_PX",
     "px = FINE_WAKE_PX"),
    ("v092 wake toward the nearer end", "px = FINE_WAKE_PX if at is None or at < AX_MAX / 2.0 else -FINE_WAKE_PX",
     "px = -FINE_WAKE_PX if at is None or at < AX_MAX / 2.0 else FINE_WAKE_PX"),
    ("v092 wake on the dot", 'self.mouse.scroll(w["px"], self.spot)', 'self.mouse.scroll(w["px"], self.dot)'),
    ("v092 let go before the wake ignored", "            if self.release:                  # let go before the wake",
     "            if False:                  # let go before the wake"),
    ("v092 wake read at once", 'w["phase"], w["due"] = "check", t + FINE_SPOT_WAIT_S', 'w["phase"], w["due"] = "check", t'),
    ("v092 way back read at once", 'w["phase"], w["due"] = "back", t + FINE_SPOT_WAIT_S',
     'w["phase"], w["due"] = "back", t'),
    ("v092 no way back", '        self.mouse.scroll(-w["px"], self.spot)\n        self.backs += 1', "        self.backs += 1"),
    ("v092 way back the same way", '        self.mouse.scroll(-w["px"], self.spot)\n        self.backs += 1',
     '        self.mouse.scroll(w["px"], self.spot)\n        self.backs += 1'),
    ("v092 way back unguarded", "        try:\n            self.guard_full()\n        except Halt as g:\n"
     "            self.wake = None", "        try:\n            pass\n        except Halt as g:\n            self.wake = None"),
    ("v092 quit leaves the wake scroll", '        if self.state == "wake" and self.wake["phase"] == "check":    # v0.9.2: '
     "the wake scroll's change must not stay\n            self.wake_back(t)\n", ""),
    ("v092 way back not checked", "        if bad:\n            self.stop(t, \"the wake scroll's way back",
     "        if False:\n            self.stop(t, \"the wake scroll's way back"),
    ("v092 other parameters ignored", "bad = [n for n in off if n != name]", "bad = []"),
    ("v092 Frequency off ignored", "if pct is None or abs(pct) > FINE_WAKE_BACK_PCT:", "if pct is None:"),
    ("v092 wake moved nothing = stop", '            self.state, self.retest = "on", True',
     '            raise Halt("nothing moved")'),
    ("v092 no second test after a wake that moved nothing", '            self.state, self.retest = "on", True',
     '            self.state, self.retest = "on", False'),
    ("v092 wake again after the second test", 'if FINE_WAKE_PX > 0 and not self.awake and not inf.get("retest"):',
     "if FINE_WAKE_PX > 0 and not self.awake:"),
    ("v092 mark not carried to the test", 'self.inflight["retest"], self.retest = self.retest, False',
     "self.retest = False"),
    ("v092 mark never cleared", 'self.inflight["retest"], self.retest = self.retest, False',
     'self.inflight["retest"] = self.retest'),
    ("v092 second test's hit without its note", 'self.spot_hit(self.app.clock(), "after" if inf.get("retest") else "")',
     "self.spot_hit(self.app.clock())"),
    ("v092 second test's miss without its note", '"nothing moved" + (", also after a %d px wake scroll" % FINE_WAKE_PX',
     '"nothing moved" + ("" % ()'),
    ("v092 wake moved another parameter = stop", '            if exc.kind == "other":\n                exc.wake = True',
     '            if False:\n                exc.wake = True'),
    ("v092 wake undo adds a click", "self.pending += 0 if exc.wake else exc.px", "self.pending += exc.px"),
    ("v092 wake undo not marked", "                exc.wake = True\n", ""),
    ("v092 wake too far goes on", 'exc.what += " by the wake scroll"\n                self.spot_undo(exc)\n'
     "                return\n            raise", 'exc.what += " by the wake scroll"\n                self.spot_undo(exc)\n'
     "                return\n            return"),
    ("v092 hit note missing", '(" %s the wake scroll (Pro-Q 4 was asleep)" % woke) if woke else ""', '""'),
    ("v092 hit not marked as the wake's", 'self.spot_hit(t, "by")', "self.spot_hit(t)"),
    ("v092 wake not counted", "            self.wakes += 1\n", ""),
    ("v092 FINE off hides the wake", 'FINE_WAKE_PX, self.backs)) if self.wakes else "",',
     'FINE_WAKE_PX, self.backs)) if False else "",'),
    ("v092 wake 15 px", "FINE_WAKE_PX = 20 ", "FINE_WAKE_PX = 15 "),
    ("v092 no revisit", "again = self.awake and bool(self.unproven)", "again = False"),
    ("v092 revisit although asleep", "again = self.awake and bool(self.unproven)", "again = bool(self.unproven)"),
    ("v092 nothing-moved spots not kept", "            self.unproven.append(old)\n", "            pass\n"),
    ("v092 awake misses kept too", 'if not self.awake and what.startswith("nothing moved"):',
     'if what.startswith("nothing moved"):'),
    ("v092 revisit message missing", '" once more (Pro-Q 4 is awake now)" if again else ""', '""'),
    ("v092 first-spot line on every spot 1", "        if not self.tried:                    # v0.9.2: the first spot",
     "        if self.k == 0:                    # v0.9.2: the first spot"),
]


# rev 22 (v0.9.3): Fine aims with the READ Display Range
MUTANTS += [
    ("v093 range never read", "        self.shown, self.shown_text = self.read_range()",
     "        self.shown, self.shown_text = None, \"\""),
    ("v093 wrong parameter name", 'RANGE_PARAM = "Display Range"', 'RANGE_PARAM = "Display range"'),
    ("v093 read range not first", "first = (self.shown,) if self.shown is not None else ()", "first = ()"),
    ("v093 memory of another range first", " and (self.shown is None or mem[0] == self.shown):", ":"),
    ("v093 band past the range aimed", "if self.shown is not None and not drawn(db, self.shown):",   # rev 25: v0.9.6
     "if False:"),
    ("v093 band at the range refused", "        return db <= rng + 0.005\n", "        return db < rng\n"),  # rev 25
    ("v093 refusal names 30 dB always", "range_key_hint(self.shown, db)",       # rev 23: v0.9.4's text; rev 25: signed
     "range_key_hint(DB_RANGES[-1], db)"),
    ("v093 text without dB taken", 'if value is None or unit != "dB" or abs', "if value is None or abs"),
    ("v093 any number taken", " or int(round(value)) not in DB_RANGES:", ":"),
    ("v093 AudioSuite shift lost when read", 'return self.shown, (AS_DOT_SHIFT if audiosuite else (0.0, 0.0)), ""',
     'return self.shown, (0.0, 0.0), ""'),
    ("v093 read range widened like the guess", "        if self.shown is not None:\n            return self.shown, (",
     "        if self.shown is not None and False:\n            return self.shown, ("),
    ("v093 no range note", '        self.app.say("FINE SPOT: " + self.range_note(), t, show=False)     # v0.9.3\n', ""),
]


# rev 23 (v0.9.4): the Range key + the Fine banner
MUTANTS += [
    ("v094 key 6 not the Range key", '5: "fine", 6: "range", 8: "mode"}   # Standard',
     '5: "fine", 8: "mode"}   # Standard'),                                                   # rev 41: re-aimed
    ("v094 cycle does not wrap", "RANGE_KEY_CYCLE[(RANGE_KEY_CYCLE.index(shown) + 1) % len(RANGE_KEY_CYCLE)]",
     "RANGE_KEY_CYCLE[min(RANGE_KEY_CYCLE.index(shown) + 1, len(RANGE_KEY_CYCLE) - 1)]"),
    ("v094 range off the cycle stays", "    return RANGE_KEY_CYCLE[0]\n", "    return shown\n"),
    ("v094 presses counted from 2", "    for n in range(1, len(RANGE_KEY_CYCLE) + 1):",
     "    for n in range(2, len(RANGE_KEY_CYCLE) + 2):"),
    ("v094 once / twice swapped", '{1: "once", 2: "twice"}', '{1: "twice", 2: "once"}'),
    ("v094 hint never names the key", 'keys = [k for k, a in sorted(KEY_ACTIONS.items()) if a == "range"]', "keys = []"),
    ("v094 no direction turn", "            if now == shown or abs(now - want) > abs(shown - want):\n",
     "            if False:\n"),
    ("v094 no turn when it did not move", "if now == shown or abs(now - want)", "if abs(now - want)"),
    ("v094 stuck never stops", "            if still >= 2:", "            if still >= 99:"),
    ("v094 no step cap", '            if res["steps"] >= RANGE_STEPS_MAX:', "            if False:"),
    ("v094 refused step taken", '            if not ax.step(el, "AXIncrement" if up else "AXDecrement"):',
     '            if not ax.step(el, "AXIncrement" if up else "AXDecrement") and False:'),
    ("v094 no read back after a step", "            text = self.range_read(el, text)\n", ""),
    ("v094 Fine's flush drops the switch", 'job["kind"] not in ("switch", "range")]', 'job["kind"] != "switch"]'),
    ("v094 range key while Fine is on Hz", "        label = self.key_title(i)\n        if self.held():",
     "        label = self.key_title(i)\n        if False:"),
    ("v094 range key refused in a refused hold", "        label = self.key_title(i)\n        if self.held():",
     "        label = self.key_title(i)\n        if self.fine or self.held():"),
    ("v094 no Fine banner", "            banner = self.fine_banner()          # v0.9.4", "            banner = None  #"),
    ("v094 Fine banner red", '        fine = len(look) > 2 and look[2] in ("fine", "preset")', "        fine = False"),   # rev 44
    ("v094 banner not told of the switch", '            now = past["now"] = range_of(after)',
     "            now = range_of(after)"),
    ("v094 key face not from the reads", '                self.range_seen = (entry, res["vals"][RANGE_PARAM][1] or "")',
     "                pass"),
    ("v094 no periodic range read", '            els[RANGE_PARAM] = c["params"].get(RANGE_PARAM)     # v0.9.4',
     "            pass  #"),
    ("v094 cycle setting unchecked", "    if not (isinstance(RANGE_KEY_CYCLE, tuple) and RANGE_KEY_CYCLE and",
     "    if False and (isinstance(RANGE_KEY_CYCLE, tuple) and RANGE_KEY_CYCLE and"),
    ("v094 no '...' while switching", '                    sub = "..."\n', "                    sub = sub\n"),
    ("v094 failed switch not counted", '            self.counts["range keys failed"] += 1', "            pass"),
    ("v094 range result not handled", '        if kind == "range":                       # v0.9.4: the Range key\n'
     "            self.range_done(res, info, t)\n            return\n", ""),
]


# rev 24 (v0.9.5): the quick stop (line 68 = 1)
MUTANTS += [
    ("v095 the line of 4 back", "AX_WAITING_MAX = 1              # v0.9.5", "AX_WAITING_MAX = 4              # v0.9.5"),
    ("v095 rows tied to line 68 again", "1 <= slow <= fast <= 20):    # v0.9.5: not line 68",
     "1 <= slow <= fast <= AX_WAITING_MAX):"),
]


# rev 25 (v0.9.6): deep cuts - Fine while the dot is drawn (line 258), the value box stops (line 260)
MUTANTS += [
    ("v096 cut floor = the view again", "    return db >= CUT_FLOOR_DB * rng / 12.0 - 0.005\n",
     "    return db >= -rng - 0.005\n"),
    ("v096 floor not scaled by the view", "    return db >= CUT_FLOOR_DB * rng / 12.0 - 0.005\n",
     "    return db >= CUT_FLOOR_DB - 0.005\n"),
    ("v096 floor setting -12", "CUT_FLOOR_DB = -22.0             # v0.9.6", "CUT_FLOOR_DB = -12.0             # v0.9.6"),
    ("v096 no box floor", "min(dot[1] + off[1], DOT_Y_0DB + shift[1] + HZ_SPOT_FLOOR_PT))", "dot[1] + off[1])"),
    ("v096 box floor without the AudioSuite shift", "min(dot[1] + off[1], DOT_Y_0DB + shift[1] + HZ_SPOT_FLOOR_PT))",
     "min(dot[1] + off[1], DOT_Y_0DB + HZ_SPOT_FLOOR_PT))"),
    ("v096 box floor 10 pt off", "HZ_SPOT_FLOOR_PT = 189.5", "HZ_SPOT_FLOOR_PT = 199.5"),
    ("v096 old DOT_Y bottom", "DOT_Y = (150.0, 770.0)", "DOT_Y = (150.0, 600.0)"),
    ("v096 presses by |gain|", "        if drawn(db, r):\n            return n, r\n",
     "        if abs(db) <= r + 0.005:\n            return n, r\n"),
    ("v096 no-key hint by |gain|", "x >= shown and drawn(db, x)", "x >= shown and abs(db) <= x + 0.005"),
    ("v096 banner by |gain|", '        now = past["now"]\n        if now is not None and drawn(past["db"], now):',
     '        now = past["now"]\n        if now is not None and abs(past["db"]) <= now + 0.005:'),
    ("v096 range switch log by |gain|",
     '= range_of(after)\n            if now is not None and drawn(past["db"], now):',
     '= range_of(after)\n            if now is not None and abs(past["db"]) <= now + 0.005:'),
    ("v096 floor setting unchecked", "bottom <= CUT_FLOOR_DB <= -12.0):", "-99 <= CUT_FLOOR_DB <= 99):"),
    ("v096 box floor setting unchecked", "100.0 <= HZ_SPOT_FLOOR_PT <= 300.0):", "0 <= HZ_SPOT_FLOOR_PT <= 999):"),
]


# rev 26 (v0.9.7): key 1 adds an unused band 1; "No Pro-Q 4 in front" drawn calm; the picker in Pro-Q 4's band colours
MUTANTS += [
    ("v097 key 1 = first band in use again", "        if vals[0] == 0:                         # v0.9.7",
     "        if False:                         # v0.9.7"),
    ("v097 key 1 adds after the highest band", "            self.new_band(vals, now_band, source, t, band=1)\n",
     "            self.new_band(vals, now_band, source, t)\n"),
    ("v097 key 1 adds a band in use", "        if vals[0] == 0:                         # v0.9.7",
     "        if True:                         # v0.9.7"),
    ("v097 never calm", '        calm = kind == "red" and CALM ', "        calm = False "),   # rev 28 re-aimed
    # rev 28: "v097 every red calm" dropped - every red calm is v0.9.9's design
    ("v097 key 8 red when calm", '"key" if calm or kind != "red" else kind,   # v0.9.7: calm = not red',  # rev 45
     "kind,   # v0.9.7: calm = not red"),
    ("v097 calm banner taken for Fine's", 'banner is not None and banner[2:] == ("fine",) else',
     "banner is not None and len(banner) > 2 else"),
    ("v097 calm strip drawn red", 'COLOURS["busy" if fine else "field" if calm else "red"]',
     'COLOURS["busy" if fine else "red"]'),
    ("v097 Fab Q4 key red when calm", '"press"}[kind], "key" if calm else kind))', '"press"}[kind], kind))'),
    ("v097 picker keys without colour", '"ready" if n == p["cur"] else "key", band_colour(n)))',
     '"ready" if n == p["cur"] else "key"))'),
    ("v097 the next band's colour", "    h = BAND_COLOURS[n - 1].lstrip", "    h = BAND_COLOURS[n % len(BAND_COLOURS)].lstrip"),
    ("v097 band key drawn plain", "        if colour is not None:\n            return self.band_key(",
     "        if False:\n            return self.band_key("),
    ("v097 band field drawn plain", "        if colour is not None:\n            return self.band_field(",
     "        if False:\n            return self.band_field("),
    ("v097 no frame on the current band", '        if style == "ready":\n            d.rectangle([0, 0, KEY_PX - 1',
     '        if False:\n            d.rectangle([0, 0, KEY_PX - 1'),
]


# rev 27 (v0.9.8): Pro Tools' own states calm (CALM_HEADS + 4); the picker dark with filled / ring balls, PICK_TEXT
MUTANTS += [
    # rev 28: the 4 CALM_HEADS copies (dialog / session loading / not connected / AudioSuite window gone red) dropped -
    # v0.9.9 has no list (CALM, line 281); part KF covers every state
    ("v098 used band key filled again", '(KEY_PX, KEY_PX), COLOURS["unused"])',
     '(KEY_PX, KEY_PX), COLOURS["unused"] if unused else colour)'),
    ("v098 used band field filled again", '(FIELD_W, STRIP_H), COLOURS["unused"])',
     '(FIELD_W, STRIP_H), COLOURS["unused"] if unused else colour)'),
    ("v098 used key ball a ring", "[KEY_PX - 37, 11, KEY_PX - 15, 33], outline=colour, width=3, fill=None if unused else",
     "[KEY_PX - 37, 11, KEY_PX - 15, 33], outline=colour, width=3, fill=None if True else"),
    ("v098 used field ball a ring", "[FIELD_W - 37, 11, FIELD_W - 15, 33], outline=colour, width=3, fill=None if unused",
     "[FIELD_W - 37, 11, FIELD_W - 15, 33], outline=colour, width=3, fill=None if True"),
    ("v098 unused key ball filled", "[KEY_PX - 37, 11, KEY_PX - 15, 33], outline=colour, width=3, fill=None if unused else",
     "[KEY_PX - 37, 11, KEY_PX - 15, 33], outline=colour, width=3, fill=None if False else"),
    ("v098 unused field ball filled", "[FIELD_W - 37, 11, FIELD_W - 15, 33], outline=colour, width=3, fill=None if unused",
     "[FIELD_W - 37, 11, FIELD_W - 15, 33], outline=colour, width=3, fill=None if False"),
    ("v098 key text not lighter", 'COLOURS["unused"])\n        d = self.ImageDraw.Draw(img)\n        fg = PICK_TEXT["unused" '
     'if unused else "used"]\n        d.text((12, 34)', 'COLOURS["unused"])\n        d = self.ImageDraw.Draw(img)\n'
     '        fg = PICK_TEXT["unused"]\n        d.text((12, 34)'),
    ("v098 field text not lighter", 'COLOURS["unused"])\n        d = self.ImageDraw.Draw(img)\n        fg = PICK_TEXT["unused" '
     'if unused else "used"]\n        d.text((10, 6)', 'COLOURS["unused"])\n        d = self.ImageDraw.Draw(img)\n'
     '        fg = PICK_TEXT["unused"]\n        d.text((10, 6)'),
    ("v098 PICK_TEXT unchecked", "    if not (isinstance(PICK_TEXT, dict) and", "    if False and not (isinstance(PICK_TEXT, dict) and"),
]


# rev 28 (v0.9.9): every NOT READY state calm (CALM, line 281); the MIDI name Fabulous_Plus_HUI_Link; the fabpl* names
MUTANTS += [
    ("v099 CALM ignored", '        calm = kind == "red" and CALM ', '        calm = kind == "red" '),
    ("v099 CALM setting unchecked", "    if not isinstance(CALM, bool):          # v0.9.9", "    if False:          # v0.9.9"),
    ("v099 CALM shipped off", "CALM = True                     # v0.9.9", "CALM = False                    # v0.9.9"),
    ("v099 key 8 never red", '"key" if calm or kind != "red" else kind,   # v0.9.7: calm = not red',  # rev 45
     '"key",   # v0.9.7: calm = not red'),
    ("v099 Fab Q4 key never red", '"press"}[kind], "key" if calm else kind))', '"press"}[kind], "key"))'),
    ("v099 strip never red", 'COLOURS["busy" if fine else "field" if calm else "red"]', 'COLOURS["busy" if fine else "field"]'),
    ("v099 client name old", 'CLIENT_NAME = "Fabulous_Plus_HUI_Link"   # v0.9.9', 'CLIENT_NAME = "FabPL"   # v0.9.9'),
    ("v099 Send To port old", "PORT_FROM_PRO_TOOLS = CLIENT_NAME ", 'PORT_FROM_PRO_TOOLS = "FabPL" '),
    ("v099 row 1 text old (link)", '"Start Pro Tools AFTER the link - row 1 = " + PORT_TO_PRO_TOOLS',
     '"Start Pro Tools AFTER the link - row 1 = FabPL"'),
    ("v099 row 1 text old (own)", '"Start Pro Tools - MIDI Controllers row 1 = " + PORT_TO_PRO_TOOLS',
     '"Start Pro Tools - MIDI Controllers row 1 = FabPL"'),
    ("v099 tick text old", '"Setup > MIDI > MIDI Input Devices: tick " + PORT_TO_PRO_TOOLS',
     '"Setup > MIDI > MIDI Input Devices: tick FabPL"'),
    ("v099 own guide old names", '%(to)s under Receive From and %(from)s under Send To (they may sit under "Predefined"), '
     'OK.\n5. Open', 'FabPL under Receive From and FabPL under Send To (they may sit under "Predefined"), OK.\n5. Open'),
    ("v099 link guide old tick", "   %(run)s\n3. Then start Pro Tools. No MIDI track is needed for this.\n"
     "4. Pro Tools > Setup > MIDI > MIDI Input Devices: tick %(to)s, OK.",                 # rev 31: re-aimed (the app
     "   %(run)s\n3. Then start Pro Tools. No MIDI track is needed for this.\n"            # guide has the same step)
     "4. Pro Tools > Setup > MIDI > MIDI Input Devices: tick FabPL, OK."),
    ("v099 port line old", 'return "\\"%s\\" ports open - no ping from Pro Tools yet" % PORT_TO_PRO_TOOLS',
     'return "FabPL ports open - no ping from Pro Tools yet"'),
    ("v099 socket old name", 'LINK_SOCKET = "fabpl_link.sock"', 'LINK_SOCKET = "sfs_fabpl_link.sock"'),   # rev 42:
    ("v099 log old name", 'LOG_FILE = "fabpl_log.txt"', 'LOG_FILE = "sfs_fabpl_log.txt"'),     # re-aimed (v0.9.23 lines)
    ("v099 run line old", 'RUN_LINE = "%(python)s %(folder)s/fabpl.py"', 'RUN_LINE = "%(python)s %(folder)s/sfs_fabpl.py"'),
    ("v099 link run line old", 'LINK_RUN_LINE = "%(python)s %(folder)s/fabpl_link.py"',
     'LINK_RUN_LINE = "%(python)s %(folder)s/sfs_fabpl_link.py"'),
]


# rev 29 (v0.9.10): the HUI setup guides (test 64.6) and the quit texts - SoundFlow may run beside the app
MUTANTS += [
    ("v0910 own guide step 1 old", 'GUIDE_TEXT = """Do this once - Pro Tools keeps it:\n1. Apps like SoundFlow may keep '
     'running', 'GUIDE_TEXT = """Do this once - Pro Tools keeps it:\n1. Quit SoundFlow (its icon by the clock > Quit): it '
     'holds the SD+. Apps like SoundFlow may keep running'),                                    # rev 30 re-aimed
    ("v0910 link guide step 1 old", 'GUIDE_TEXT_LINK = """Do this once - Pro Tools keeps it:\n1. Apps like SoundFlow may '
     'keep running', 'GUIDE_TEXT_LINK = """Do this once - Pro Tools keeps it:\n1. Quit SoundFlow (its icon by the clock > '
     'Quit): it holds the SD+. Apps like SoundFlow may keep running'),                          # rev 30 re-aimed
    ("v0910 link guide step 5 typed", 'row 1: choose HUI under Type, %(to)s under Receive From and %(from)s under Send To '
     '(they may sit under "Predefined"), OK.\n6. Start', 'row 1: Type HUI, Receive From %(to)s, Send To %(from)s (they may '
     'sit under "Predefined"), OK.\n6. Start'),
    ("v0910 link guide step 6 long", "6. Start the app.\n7.", "6. Start this app - any time, before or after Pro Tools.\n7."),
    ("v0910 link guide bottom old", 'leave the link running.""" % {',                           # rev 30 re-aimed
     "leave the link running.\n\nBack to SoundFlow: Quit here and in the link's window (q), start SoundFlow, then row 1 back "
     'to SoundFlow HUI Output / SoundFlow HUI Input.""" % {'),
    ("v0910 own guide bottom old", 'leave this app running.""" % {',                            # rev 30 re-aimed
     "leave this app running.\n\nBack to SoundFlow: Quit here, start SoundFlow, then row 1 back to SoundFlow HUI Output / "
     'SoundFlow HUI Input.""" % {'),
    ("v0910 link quit text back to SoundFlow", '"any time (no Pro Tools restart).")',
     '"any time (no Pro Tools restart). To go back to SoundFlow: quit the link too (q in its window).")'),
    ("v0910 own quit text back to SoundFlow", 'say("App stopped: the SD+ is blank and free, the ports are gone.")',
     'say("App stopped: the SD+ is blank and free, the ports are gone. To go back to SoundFlow: start SoundFlow.")'),
]


# rev 30 (v0.9.11): the wide guide (its own text field, lines 288-289), step 1 "Apps like SoundFlow", no last paragraph,
# the window's Quit question in link mode
MUTANTS += [
    ("v0911 own guide 'Apps like' dropped", 'GUIDE_TEXT = """Do this once - Pro Tools keeps it:\n1. Apps like SoundFlow',
     'GUIDE_TEXT = """Do this once - Pro Tools keeps it:\n1. SoundFlow'),
    ("v0911 link guide 'Apps like' dropped", 'GUIDE_TEXT_LINK = """Do this once - Pro Tools keeps it:\n1. Apps like '
     'SoundFlow', 'GUIDE_TEXT_LINK = """Do this once - Pro Tools keeps it:\n1. SoundFlow'),
    ("v0911 link guide last paragraph back", 'leave the link running.""" % {',
     "leave the link running.\n\nSoundFlow can run at the same time. While this app runs, the Stream Deck + is this "
     'app\'s; after Quit it is free again.""" % {'),
    ("v0911 own guide last paragraph back", 'leave this app running.""" % {',
     "leave this app running.\n\nSoundFlow can run at the same time. While this app runs, the Stream Deck + is this "
     'app\'s; after Quit it is free again.""" % {'),
    ("v0911 guide narrow again", '        self.alert("HUI setup for %s" % APP_NAME, "", ("OK",), body=guide_text())',
     '        self.alert("HUI setup for %s" % APP_NAME, guide_text(), ("OK",))'),
    ("v0911 width not asked", "        f.setPreferredMaxLayoutWidth_(GUIDE_WIDTH)", "        f.setPreferredMaxLayoutWidth_(300)"),
    ("v0911 frame narrow", "self.fd.NSMakeRect(0, 0, GUIDE_WIDTH, math.ceil(size.height))",
     "self.fd.NSMakeRect(0, 0, 300, math.ceil(size.height))"),
    ("v0911 height for the wrong width", "cellSizeForBounds_(self.fd.NSMakeRect(0, 0, GUIDE_WIDTH, 10000))",
     "cellSizeForBounds_(self.fd.NSMakeRect(0, 0, 300, 10000))"),
    ("v0911 height fixed", "GUIDE_WIDTH, math.ceil(size.height)))", "GUIDE_WIDTH, 200))"),
    ("v0911 font size ignored", "        f.setFont_(self.font(GUIDE_FONT, False))", "        f.setFont_(self.font(11, False))"),
    ("v0911 no fallback text", "            except Exception as exc:             # then the plain alert text, as before "
     "(narrow, small)\n                a.setInformativeText_(body)", "            except Exception as exc:             # "
     "then the plain alert text, as before (narrow, small)\n                pass"),
    ("v0911 width unchecked", "    if not (isinstance(GUIDE_WIDTH, int)", "    if False and not (isinstance(GUIDE_WIDTH, int)"),
    ("v0911 font unchecked", "    if not (isinstance(GUIDE_FONT, (int, float))",
     "    if False and not (isinstance(GUIDE_FONT, (int, float))"),
    ("v0911 Quit question old in link mode", '        if PORTS == "link":                      # v0.9.11: the link keeps',
     '        if False:                      # v0.9.11: the link keeps'),
]


def mutate(src, old, new):
    olds = old if isinstance(old, tuple) else (old,)
    news = new if isinstance(new, tuple) else (new,)
    for o, n in zip(olds, news):
        if src.count(o) != 1:
            raise SystemExit("mutant text not found exactly once: %r (%d)" % (o, src.count(o)))
        src = src.replace(o, n)
    return src


# ---- Part AS, v0.7: AudioSuite mode ----------------------------------------------------------------------------
class FakeAxWorldAS(FakeAxWorld5):
    """FakeAxWorld5 + an AudioSuite Pro-Q 4 window as round 39 saw it: title "Audio Suite: FabFilter Pro-Q 4", its own
    Pro-Q 4 (SimPT bands under the track "AS"), parts Plugin Selector / Render (no Track Selector / Insert pop-ups),
    group PluginView at depth 1 with the same parameter names. order = Pro Tools' AXWindows front first ("as", "as2",
    "ins", "edit"); focus = AXFocusedWindow ("as" / "ins" / "edit"; None = unreadable). close_as() kills its elements.
    Gain / Frequency / Q / Slope step 5 units (0-719); Solo switches."""
    STEPS5 = {"Gain": "gain", "Frequency": "freq", "Q": "q", "Slope": "slope"}

    def __init__(self, sim, clock=None, order=("ins", "edit"), focus=None, as_group="PluginView", **kw):
        FakeAxWorld5.__init__(self, sim, clock=clock, **kw)
        self.order = list(order)
        self.focus = focus
        self.as_group = as_group
        self.ag = 0

    def close_as(self):
        self.ag += 1

    def as_el(self, kind, **kw):
        return FakeEl(self, kind, ag=self.ag, **kw)

    def desc(self, el):
        name, v = el.kw["name"], self.value(el)
        if name == "Gain":
            return "%+.2f dB" % (-30 + v * 60.0 / 719)
        if name == "Q":
            return "%.3f" % (0.025 * 1600.0 ** (v / 719.0))
        if name in ("Enabled", "Solo"):
            return "On" if v else "Off"
        return FakeAxWorld5.desc(self, el)

    def copy(self, el, name, _none):
        if isinstance(el, tuple):
            if name == "AXWindows":
                if not self.readable or el[1] not in self.pids:
                    return (-25204, None)
                if called_from("find"):
                    self.finds += 1
                out = []
                for w in self.order:
                    if w == "edit":
                        out.append(FakeEl(self, "other", title="Edit: scratch"))
                    elif w == "ins":
                        out += [self.win(tr, le) for tr, le in self.windows]
                    else:
                        out.append(self.as_el("aswin", n=w))
                return (0, out)
            if name == "AXFocusedWindow":
                if self.focus is None or not self.readable:
                    return (-25205, None)
                return (0, {"edit": FakeEl(self, "other", title="Edit: scratch"), "as": self.as_el("aswin", n="as"),
                            "ins": self.win(*self.windows[0])}[self.focus])
            return (-25205, None)
        if el.kw.get("ag") is not None and el.kw["ag"] != self.ag:
            return (-25202, None)
        if el.kind == "aswin":
            if name == "AXTitle":
                return (0, "Audio Suite: FabFilter Pro-Q 4")
            if name == "AXChildren":
                kids = [self.as_el("pop", title="Plugin Selector", value="FabFilter Pro-Q 4"),
                        self.as_el("pop", title="Render", value="")]
                if self.as_group:
                    kids.append(self.as_el("asview"))
                return (0, kids)
            return (-25205, None)
        if el.kind == "asview":
            if name == "AXTitle":
                return (0, self.as_group)
            if name == "AXChildren":
                kids = [self.as_el("param", track="AS", band=0, name="Master Bypass")]
                kids += [self.as_el("param", track="AS", band=b, name=pn) for b in range(1, 25) for pn in self.PARAMS]
                return (0, kids)
            return (-25205, None)
        return FakeAxWorld5.copy(self, el, name, _none)

    def perform(self, el, action):
        if not isinstance(el, tuple) and el.kw.get("ag") is not None and el.kw["ag"] != self.ag:
            return -25202
        rc = FakeAxWorld5.perform(self, el, action)
        if rc != 0:
            return rc
        name, d = el.kw["name"], 1 if action == "AXIncrement" else -1
        s = self.sim.band(el.kw["band"], el.kw["track"])
        if name in self.STEPS5:
            s[self.STEPS5[name]] = max(0, min(719, s[self.STEPS5[name]] + 5 * d))
        elif name == "Solo":
            s["solo"] = d > 0
        return 0

    def as_steps(self):
        return [(n, a) for tr, n, a in self.steps if tr == "AS"]


def rig_as(p, used=(1, 2, 3, 4, 5), as_used=(2, 4, 6), order=("ins", "edit"), focus=None, as_group="PluginView", **kw):
    r = Rig(p, **kw)
    r.axw = FakeAxWorldAS(r.sim, clock=r.clock, order=order, focus=focus, as_group=as_group)
    for b in range(1, 25):
        r.sim.band(b)["used"] = b in used
        a = r.sim.band(b, "AS")
        a["used"] = b in as_used
        a["gain"], a["freq"], a["q"] = 500, 300, 300           # (not the insert's values: a mix-up shows)
    r.app = p.App(r.sender, r.clock, r.log, front_app=lambda: r.front_name, ax=p.Ax(r.axw.api()))
    r.ready(2.0)
    r.run(1.4)
    return r


AS_FRAME = (807.0, 29.0, 1150.0, 825.0)


class GuiAS(Gui):
    """The fake Pro-Q 4 graph in an AudioSuite window: window 0 = "Audio Suite: FabFilter Pro-Q 4", 1150 x 825, group
    PluginView at depth 1 (window 1, if any, = an insert window); "Band n Slope" steps 0.5 dB/oct (times recorded);
    every scroll's time recorded."""

    def __init__(self, clock, frame=AS_FRAME, db_range=12.0, y0=370.0, widen=True, **kw):
        Gui.__init__(self, clock, frame=frame, db_range=db_range, y0=y0, widen=widen, **kw)
        self.slope_times = []
        self.scroll_times = []

    def api(self):
        a = Gui.api(self)
        a["perform"] = self.perform
        return a

    def perform(self, el, action):
        if not self.dead and el.kind == "param" and el.kw["name"] == "Display Range":     # rev 23 (v0.9.4)
            return Gui.perform(self, el, action)
        if self.dead or el.kind != "param" or el.kw["name"] != "Slope":
            return -25202
        self.bands[el.kw["band"]]["Slope"] += 0.5 if action == "AXIncrement" else -0.5
        self.slope_times.append(self.clock.t)
        return 0

    def post(self, ev):
        self.scroll_times.append(self.clock.t)
        return Gui.post(self, ev)

    def copy(self, el, name, _none):
        if not isinstance(el, tuple) and not self.dead:
            if el.kind == "win" and el.kw["k"] == 0:
                if name == "AXTitle":
                    return (0, "Audio Suite: FabFilter Pro-Q 4")
                if name == "AXChildren":
                    return (0, [GEl("asview")])
            if el.kind == "asview":
                if name == "AXTitle":
                    return (0, "PluginView")
                if name == "AXChildren":
                    return Gui.copy(self, GEl("view"), name, _none)
                return (-25205, None)
        return Gui.copy(self, el, name, _none)


def rig_as4(p, gui=None, band=4, **kw):
    """rig4 with the AudioSuite graph: AudioSuite mode on band n (the band last used in AudioSuite mode)."""
    r = Rig(p, **kw)
    g = GuiAS(r.clock, **(gui or {}))
    q, AS = gui_modules(g)
    ax = p.Ax(g.api())
    r.gui = g
    r.app = p.App(r.sender, r.clock, r.log, front_app=lambda: r.front_name, ax=ax, mouse=p.Mouse(q),
                  screen=p.Screen(AS, ax))
    r.app.suite_band = band
    r.ready(2.0)
    r.run(1.4)
    return r


def unit_checks_v07(path):
    p = load(path, "as", "v0.5")

    def fields(r):
        return r.app.looks(r.clock.t)[1]

    def keys(r):
        return r.app.looks(r.clock.t)[2]

    def hui_sent(r, m):
        """Every HUI message the app sent after mark m except the ping answer."""
        return [x for x in r.since(m) if list(x) != [0x90, 0x00, 0x7F]]

    def front(r, order, focus=None):
        r.axw.order, r.axw.focus = list(order), focus
        r.run(0.6)

    asb = lambda r, b: r.sim.band(b, "AS")

    # AS1 settings: shipped rows pass; broken ones are refused
    check("AS1 shipped: AUDIOSUITE True, AudioSuite knob rows 1 / 4, settings pass", p.AUDIOSUITE is True and
          p.KNOB_AS_FREQUENCY == ("Frequency", 1, 4, False) and p.settings_problems() == [], p.settings_problems())
    for name, bad in (("KNOB_AS_GAIN", ("Gain", 0, 4, False)), ("KNOB_AS_Q", ("Q", 2, 21, False)),     # rev 24: 20
                      ("KNOB_AS_SLOPE", ("Slope", "1", 4, False)), ("AUDIOSUITE", "yes")):
        old = settings(p, **{name: bad})
        probs = p.settings_problems()
        settings(p, **old)
        check("AS1 %s %r refused" % (name, bad), probs != [], probs)

    # AS2 insert window in front (an AudioSuite window open behind it): HUI as before
    r = rig_as(p, order=("ins", "as", "edit"))
    check("AS2 insert in front: HUI mode, ready on band 1", r.app.suite is None and r.status()[:2] == ("ready", "Band 1"),
          r.status())
    m = r.mark()
    r.turn(1, 1)
    r.run(0.3)
    check("AS2 knob 1 = a HUI knob message; AudioSuite values untouched", r.knob_msgs(m) and not r.axw.as_steps() and
          asb(r, 2)["gain"] == 500, (r.knob_msgs(m), r.axw.as_steps()))

    # AS3 the AudioSuite window comes to the front: AudioSuite mode on its first band in use, nothing to the console
    m = r.mark()
    ev0 = len(r.app.events)
    front(r, ("as", "ins", "edit"))
    check("AS3 AudioSuite mode within 0.6 s: ready 'AudioSuite band 2'", r.app.suite is not None and
          r.status()[:2] == ("ready", "AudioSuite band 2"), r.status())
    check("AS3 log + window event say so", "AUDIOSUITE MODE: an AudioSuite Pro-Q 4 window is in front" in r.logtext() and
          any(e.get("text") == "AudioSuite mode" for e in r.app.events), list(r.app.events))
    r.run(1.5)
    texts = [e.get("text", "") for e in r.app.events]
    after = texts[texts.index("AudioSuite mode") + 1:] if "AudioSuite mode" in texts else texts
    check("AS3 the watch starts a new baseline (no 'changed' lines from the insert's values)",
          not any("Gain" in x or "Frequency" in x for x in after), texts)
    check("AS3 nothing sent to the HUI console but the ping answer", hui_sent(r, m) == [], hui_sent(r, m))

    # AS4 knobs: AX steps on the AudioSuite Pro-Q 4 (5 units), never a HUI knob message, the insert untouched
    m = r.mark()
    ins = dict(r.sim.band(2))
    r.turn(1, 1)
    r.run(0.6)
    r.turn(2, 1)
    r.run(0.6)
    r.turn(3, -1)
    r.run(0.6)
    check("AS4 Gain / Frequency up 5, Q down 5 on AudioSuite band 2", (asb(r, 2)["gain"], asb(r, 2)["freq"],
          asb(r, 2)["q"]) == (505, 305, 295), (asb(r, 2)["gain"], asb(r, 2)["freq"], asb(r, 2)["q"]))
    check("AS4 no HUI message at all; the insert's band 2 unchanged", hui_sent(r, m) == [] and
          dict(r.sim.band(2)) == ins, hui_sent(r, m))
    # AS5 a quick report of 3 clicks = the fast rate, capped at AX_WAITING_MAX steps (rev 24: line 68 = 1)
    r.turn(2, 3)
    r.run(1.0)
    check("AS5 3 quick clicks on Frequency = 1 AX step (line 68 = 1) = +5 units", asb(r, 2)["freq"] == 310,
          asb(r, 2)["freq"])
    # AS6 knob 4 = Shape (one shape per click), value text on the strip
    r.turn(4, 1)
    r.run(1.3)
    f = fields(r)
    check("AS6 knob 4 = Shape: Bell -> Low Shelf on the AudioSuite band", asb(r, 2)["shape"] == 1 and
          f[3][2] == "Low Shelf", (asb(r, 2)["shape"], f[3]))
    # AS9 the strip: four fields from AX, the AudioSuite tag, On/Off + Solo below
    check("AS9 4 fields, titles 'GAIN  AS band 2' ... , values = Pro Tools' texts", len(f) == 4 and
          f[0][1] == "GAIN  AS band 2" and f[1][1].startswith("FREQ  AS band 2") and f[0][2] == "+12.14 dB" and
          f[2][3] == "AudioSuite" and f[0][3] == "On/Off: on" and f[1][3] == "Solo: off", f)

    # AS7 keys On/Off and Solo: AX switches on the AudioSuite band, state on the keys; no SELECT
    m = r.mark()
    r.key(3)
    r.run(0.4)
    r.key(4)
    r.run(1.3)
    k = keys(r)
    shipped_ns, p.KEY_NO_STATUS = p.KEY_NO_STATUS, ()   # rev 46: line 364 empty = every switch key shows its state
    k_all = keys(r)
    p.KEY_NO_STATUS = shipped_ns
    check("AS7 On/Off -> Enabled 0, Solo -> 1 (AX), no HUI SELECT", not asb(r, 2)["en"] and asb(r, 2)["solo"] and
          hui_sent(r, m) == [], (asb(r, 2)["en"], asb(r, 2)["solo"], hui_sent(r, m)))
    check("AS7 keys show no state: On/Off and Solo nothing (rev 46, v0.9.27: line 364 KEY_NO_STATUS - the user: no "
          "Dsbl / Enbl) - with line 364 empty 'off' / 'on' as before", k[2][1] == "" and k[3][1] == "" and
          k_all[2][1] == "off" and k_all[3][1] == "on", (k[:4], k_all[:4]))
    r.key(3)
    r.key(4)
    r.run(0.5)

    # AS8 swipes and the picker: the app's own band, at once, no page messages (rev 26: the Band 1 key now ADDS an
    # unused band 1 - part KC's KC5 - so it is no longer pressed here)
    m = r.mark()
    r.swipe(790, 700)
    r.run(0.1)
    b1 = r.app.suite["band"]
    r.swipe(790, 700)
    r.run(0.1)
    b2 = r.app.suite["band"]
    r.swipe(790, 700)
    r.run(0.8)
    check("AS8 swipes: 2 -> 4 -> 6 at once, then past the last = band 7 added (Used + On) and the knobs there",
          (b1, b2, r.app.suite["band"]) == (4, 6, 7) and asb(r, 7)["used"] and asb(r, 7)["en"],
          (b1, b2, r.app.suite["band"]))
    r.swipe(10, 100)
    r.run(0.1)
    check("AS8 swipe from the left = previous band in use (6)", r.app.suite["band"] == 6, r.app.suite["band"])
    r.key(2)
    r.run(0.1)
    k = keys(r)
    check("AS8 picker: AudioSuite bands (2, 4, 6, 7 in use; 1 '+ add'), current 6", k[1][0] == "Band 2" and
          k[0][1] == "+ add" and k[5][2] == "ready", k)
    r.key(4)
    r.run(0.3)
    check("AS8 picked band 4: there at once", r.app.suite["band"] == 4 and r.app.picker is None, r.app.suite["band"])
    r.key(2)
    r.run(0.1)
    r.key(1)
    r.run(0.8)
    check("AS8 picked unused band 1 = added + the knobs there", r.app.suite["band"] == 1 and asb(r, 1)["used"],
          r.app.suite["band"])
    check("AS8 no page / knob / switch message for any of it", hui_sent(r, m) == [], hui_sent(r, m))
    r.key(2)
    r.run(0.1)
    r.key(4)
    r.run(0.3)

    # AS10 Dynamics mode on the AudioSuite band: knobs, Spectral, Audition (held) by AX
    m = r.mark()
    r.key(8)
    r.run(0.1)
    r.hold(8, False)
    r.run(0.2)
    dr0 = asb(r, 4).get("Dynamic Range", 360)
    r.turn(1, 1)
    r.run(0.5)
    r.key(5)
    r.run(0.5)
    r.hold(6, True)
    r.run(0.5)
    aud = asb(r, 4).get("Side Chain Audition")
    r.hold(6, False)
    r.run(0.5)
    check("AS10 Dynamics: Dynamic Range +5, Spectral on, Audition on while held then off - on AudioSuite band 4",
          r.app.mode == "dynamics" and asb(r, 4)["Dynamic Range"] == dr0 + 5 and asb(r, 4)["Spectral Enabled"] == 1 and
          aud == 1 and asb(r, 4)["Side Chain Audition"] == 0 and hui_sent(r, m) == [],
          (r.app.mode, asb(r, 4).get("Dynamic Range"), asb(r, 4).get("Spectral Enabled"), aud, hui_sent(r, m)))
    r.key(5)
    r.key(8)
    r.run(0.1)
    r.hold(8, False)
    r.run(0.3)

    # AS16 Fab Q4 (Mode held 1 s) in AudioSuite mode: the window read again, nothing to the console
    m = r.mark()
    r.hold(8, True)
    r.run(1.2)
    r.hold(8, False)
    r.run(0.3)
    check("AS16 Fab Q4 in AudioSuite mode: no INSERT/PARAM, said so", hui_sent(r, m) == [] and
          "FAB Q4 (AudioSuite mode)" in r.logtext() and r.app.mode == "standard", hui_sent(r, m))

    # AS19 the Terminal tests need the HUI console
    check("AS19 t / f refused in AudioSuite mode", "AudioSuite mode" in r.app.pq4_test_start(r.clock.t) and
          "AudioSuite mode" in r.app.fine_test_start(r.clock.t) and r.app.qtest is None and r.app.test is None)
    # the safety net: no HUI knob / button message even when asked directly
    m = r.mark()
    r.app.send_knob(0, 3)
    r.app.press_button(2)
    check("AS4b AudioSuite mode: send_knob / press_button send nothing (counted)", hui_sent(r, m) == [] and
          any(k.startswith("HUI NOT SENT") for k in r.app.counts), hui_sent(r, m))

    # AS11 back to the insert window: HUI again; then AudioSuite again = the band used last there (4)
    m = r.mark()
    front(r, ("ins", "as", "edit"))
    r.ready(2.0)
    check("AS11 insert in front again: HUI mode", r.app.suite is None and r.status()[0] == "ready" and
          r.status()[1].startswith("Band "), r.status())
    r.turn(1, 1)
    r.run(0.3)
    check("AS11 knob 1 = HUI again", r.knob_msgs(m) != [] and r.knob_msgs(m) != 0, r.knob_msgs(m))
    front(r, ("as", "ins", "edit"))
    check("AS11 AudioSuite again: band 4 (used last), not the first band in use", r.app.suite is not None and
          r.app.suite["band"] == 4, r.app.suite and r.app.suite["band"])

    # AS12 the focused window decides; else the first Pro-Q 4 window in AXWindows order
    front(r, ("as", "ins", "edit"), focus="ins")
    s1 = r.app.suite is None
    front(r, ("ins", "as", "edit"), focus="as")
    s2 = r.app.suite is not None
    front(r, ("edit", "as", "ins"), focus="edit")
    s3 = r.app.suite is not None
    front(r, ("edit", "ins", "as"), focus="edit")
    s4 = r.app.suite is None
    check("AS12 focused insert = HUI; focused AudioSuite = AudioSuite; Edit focused = the first Pro-Q 4 in the list",
          s1 and s2 and s3 and s4, (s1, s2, s3, s4))
    check("AS12 the window picture is logged", "WINDOWS: Pro-Q 4 in front = audiosuite (Pro-Q 4 windows, front first: "
          "audiosuite, insert; focused window: 'Edit: scratch')" in r.logtext(), [l for l in r.logtext().splitlines() if "WINDOWS" in l][-3:])

    # AS13 two AudioSuite Pro-Q 4 windows: red, knobs do nothing; one closed -> ready again
    front(r, ("as", "as2", "ins", "edit"), focus=None)
    m = r.mark()
    g0 = asb(r, 4)["gain"]
    r.turn(1, 1)
    r.run(0.4)
    check("AS13 two AudioSuite windows: red, the knob does nothing", r.status()[0] == "red" and
          "2 AudioSuite windows" in r.status()[1] and asb(r, 4)["gain"] == g0 and hui_sent(r, m) == [], r.status())
    front(r, ("as", "ins", "edit"))
    check("AS13 one closed: ready again", r.status()[0] == "ready", r.status())

    # AS15 the AudioSuite window closed and opened again: found again, a new entry, band 4 kept
    e0 = r.app.param_entries
    r.axw.close_as()
    r.run(0.6)
    check("AS15 reopened: a new entry, ready on band 4", r.app.param_entries != e0 and r.app.suite["band"] == 4 and
          r.status()[0] == "ready", (e0, r.app.param_entries, r.status()))

    # AS17 a HUI band change under way when the AudioSuite window comes up: stopped, no more page messages
    r2 = rig_as(p, order=("ins", "edit"))
    r2.key(2)
    r2.run(0.05)
    r2.key(5)            # band 5 in the picker (keys 1-8 = bands 1-8)
    r2.axw.order = ["as", "ins", "edit"]
    r2.app.suite_due = 0                     # (the window poll at the next tick: the band change is still under way)
    under_way = r2.app.travel is not None
    r2.run(0.01)
    m = r2.mark()
    r2.run(1.5)
    check("AS17 band change ended on entering AudioSuite mode; no page message after", under_way and r2.app.travel is None and
          r2.scroll_msgs(m) in (0, []), (r2.app.travel, r2.scroll_msgs(m)))

    # AS14 no PluginView group: red; a group named FXTDMEditView is accepted too
    r3 = rig_as(p, order=("as", "ins", "edit"), as_group=None)
    check("AS14 no parameter list: red 'AudioSuite: cannot read the window'", r3.status()[0] == "red" and
          "cannot read the window" in r3.status()[1], r3.status())
    r3 = rig_as(p, order=("as", "ins", "edit"), as_group="FXTDMEditView")
    check("AS14 group FXTDMEditView: ready", r3.status()[:2] == ("ready", "AudioSuite band 2"), r3.status())

    # AS18 AUDIOSUITE False: an AudioSuite window in front is ignored (HUI as in v0.6.2)
    old = settings(p, AUDIOSUITE=False)
    r4 = rig_as(p, order=("as", "ins", "edit"))
    m = r4.mark()
    r4.turn(1, 1)
    r4.run(0.3)
    settings(p, **old)
    check("AS18 AUDIOSUITE False: HUI mode, knob 1 = HUI", r4.app.suite is None and r4.knob_msgs(m), r4.status())

    # AS22 Pro Tools gone: AudioSuite mode ends; the window list is tried again only every 2 s
    r.axw.readable = False
    r.run(0.6)
    check("AS22 Pro Tools' windows unreadable: AudioSuite mode off", r.app.suite is None, r.app.suite)
    r.axw.readable = True

    # AS20 Fine held in AudioSuite mode without a pointer (no Quartz here): no HUI Fine - knob 2 waits, knob 4 = Slope
    # by AX, knob 1 = Gain by AX; with FINE_SENDS_ALT_FINE on, still no ALT/FINE
    old = settings(p, FINE_SENDS_ALT_FINE=True)
    r5 = rig_as(p, order=("as", "ins", "edit"))
    m = r5.mark()
    f0, s0, g0 = asb(r5, 2)["freq"], asb(r5, 2)["slope"], asb(r5, 2)["gain"]
    r5.hold(5, True)
    r5.run(0.3)
    r5.turn(2, 1)
    r5.run(0.5)
    r5.turn(4, 1)
    r5.run(0.5)
    r5.turn(1, 1)
    r5.run(0.5)
    r5.hold(5, False)
    r5.run(0.3)
    settings(p, **old)
    check("AS20 Fine without a pointer: said, knob 2 no step, Slope +5 and Gain +5 by AX, no HUI (no ALT/FINE)",
          "FINE on: no Hz scrolls (no pointer)" in r5.logtext() and asb(r5, 2)["freq"] == f0 and
          asb(r5, 2)["slope"] == s0 + 5 and asb(r5, 2)["gain"] == g0 + 5 and hui_sent(r5, m) == [],
          (asb(r5, 2)["freq"] - f0, asb(r5, 2)["slope"] - s0, asb(r5, 2)["gain"] - g0, hui_sent(r5, m)))

    # AS21 a knob press set to a HUI switch: ignored in AudioSuite mode
    old = settings(p, KNOB_PRESSES={1: "on off", 2: None, 3: None, 4: None})
    m = r5.mark()
    r5.push(1)
    r5.run(0.3)
    settings(p, **old)
    check("AS21 knob press (HUI SELECT) ignored in AudioSuite mode", hui_sent(r5, m) == [] and
          "AudioSuite mode (knob presses" in r5.logtext(), hui_sent(r5, m))

    # FAS1 Fine in the AudioSuite window (1150 x 825): aimed, scrolls on band 4's Hz value, no HUI, pointer back
    r = rig_as4(p, band=4)
    m = r.mark()
    hz0 = r.gui.bands[4]["Frequency"]
    r.hold(5, True)
    r.until(lambda: r.app.aim is not None and r.app.aim.state == "on", 2.0)
    on = r.app.aim is not None and r.app.aim.state == "on"
    for _ in range(3):
        r.turn(2, 1)
        r.run(0.5)
    hz1 = r.gui.bands[4]["Frequency"]
    r.hold(5, False)
    r.run(0.5)
    check("FAS1 AudioSuite mode on band 4, Fine on the Hz value", r.app.suite is not None and on, r.logtext()[-600:])
    check("FAS1 3 clicks = 3 px up: Frequency +0.2 .. +0.3 %", 0.002 < hz1 / hz0 - 1 < 0.003, (hz0, hz1))
    check("FAS1 no HUI message; pointer back home", hui_sent(r, m) == [] and tuple(r.gui.pointer) == HOME,
          (hui_sent(r, m), r.gui.pointer))
    # FAS3 Fine + knob 4 = Slope by AX steps; the next scroll waits for them
    r.hold(5, True)
    r.until(lambda: r.app.aim is not None and r.app.aim.state == "on", 2.0)
    sl0 = r.gui.bands[4]["Slope"]
    n0 = len(r.gui.scroll_times)
    old = settings(p, AX_WAITING_MAX=4)          # rev 24: 4 Slope steps waiting, so the scroll's wait shows (QS = 1)
    r.turn(4, 3)
    r.turn(2, 1)
    r.run(1.0)
    settings(p, **old)
    later = r.gui.scroll_times[n0:]
    check("FAS3 Slope +4 AX steps (line 68 = 4 here), Fine still on", r.gui.bands[4]["Slope"] == sl0 + 2.0 and
          r.app.aim is not None and r.app.aim.state == "on", (r.gui.bands[4]["Slope"], r.app.aim and r.app.aim.state))
    check("FAS3 the scroll after it came after the last Slope step", later and r.gui.slope_times and
          min(later) > max(r.gui.slope_times), (later, r.gui.slope_times))
    r.hold(5, False)
    r.run(0.5)
    # FAS2 an AudioSuite window of the insert size: refused, knob 2 waits (no HUI Fine in AudioSuite mode)
    r = rig_as4(p, gui={"frame": (807.0, 29.0, 1150.0, 793.0)}, band=4)
    m = r.mark()
    r.hold(5, True)
    r.run(0.6)
    r.turn(2, 1)
    r.run(0.3)
    check("FAS2 wrong size: not aimed (1150 x 825 wanted), knob 2 no HUI message", r.app.aim is None and
          "not 1150 x 825" in r.logtext() and hui_sent(r, m) == [], (r.app.aim, hui_sent(r, m)))
    r.hold(5, False)
    r.run(0.3)

    # ---- rev 14 (v0.7.1): Fine aims by Pro-Q 4's display range (round 43: the AudioSuite window showed 12 dB) ----
    check("FAS-U range_for: 12 stays for 8.09 / 12.00 dB, 12.01 -> 30, 3 with 4 dB -> 6, 6 with 0 -> 6, 30 -> 30",
          [p.range_for(12, 8.09), p.range_for(12, 12.0), p.range_for(12, 12.01), p.range_for(3, 4.0),
           p.range_for(6, 0.0), p.range_for(30, 0.0)] == [12, 12, 30, 6, 6, 30],
          [p.range_for(12, 8.09), p.range_for(12, 12.0), p.range_for(12, 12.01), p.range_for(3, 4.0),
           p.range_for(6, 0.0), p.range_for(30, 0.0)])
    d30, d12 = p.dot_xy(1000.0, 6.0), p.dot_xy(1000.0, 6.0, 12, (0.0, -1.5))
    check("FAS-U dot_xy: 30 dB = the round 29 geometry; 12 dB + AudioSuite shift = 370 - 17.75 x dB",
          abs(d30[1] - (371.5 - 7.10 * 6.0)) < 0.01 and abs(d12[1] - (370.0 - 17.75 * 6.0)) < 0.01 and
          abs(d12[0] - 648.7) < 0.01, (d30, d12))
    for name, bad in (("DB_RANGE_INSERT", 10), ("DB_RANGE_AUDIOSUITE", True), ("DB_RANGE_AUDIOSUITE", "12")):
        old = settings(p, **{name: bad})
        probs = p.settings_problems()
        settings(p, **old)
        check("FAS-S %s = %r refused at start" % (name, bad),
              any(x.startswith(name + " must be 3, 6, 12 or 30") for x in probs), probs)
    check("FAS-S the shipped settings: 30 / 12, no problem", p.DB_RANGE_INSERT == 30 and p.DB_RANGE_AUDIOSUITE == 12
          and not [x for x in p.settings_problems() if "DB_RANGE" in x], p.settings_problems())

    R43 = {"gains": {1: 4.21, 2: 2.96}, "freqs": {1: 211.39, 2: 1000.0}}       # round 43's AudioSuite bands 1-2

    def fine3(r, band, clicks=3, wait=0.0):
        """Hold Fine, 3 knob-2 clicks, (rev 21) wait, let go: (on, Hz before / after, Gain / Q of the band before /
        after)."""
        b0 = dict(r.gui.bands[band])
        r.hold(5, True)
        r.until(lambda: r.app.aim is not None and r.app.aim.state == "on", 2.0)
        on = r.app.aim is not None and r.app.aim.state == "on"
        dot = r.app.aim.dot if r.app.aim is not None else None
        for _ in range(clicks):
            r.turn(2, 1)
            r.run(0.5)
        r.run(wait)
        state = r.app.aim.state if r.app.aim is not None else None
        b1 = dict(r.gui.bands[band])
        r.hold(5, False)
        r.run(0.5)
        return on, state, dot, b0, b1

    # FAS4 round 43 replayed: AudioSuite 12 dB, band 1 (+4.21 dB) and band 2 (+2.96 dB) - the scrolls hit the Hz row
    for band in (1, 2):
        r = rig_as4(p, gui=R43, band=band)
        on, state, dot, b0, b1 = fine3(r, band)
        want_y = AS_FRAME[1] + 370.0 - 213.0 / 12 * R43["gains"][band]
        check("FAS4 band %d (%+.2f dB, 12 dB range): aimed at the real dot (y %.1f), 3 px = Frequency +0.2 .. +0.3 %%, "
              "Gain and Q untouched, still on" % (band, R43["gains"][band], want_y),
              on and state == "on" and dot is not None and abs(dot[1] - want_y) < 0.05 and
              0.002 < b1["Frequency"] / b0["Frequency"] - 1 < 0.003 and b1["Gain"] == b0["Gain"] and b1["Q"] == b0["Q"],
              (on, state, dot, want_y, b0["Frequency"], b1["Frequency"], b0["Gain"], b1["Gain"], b0["Q"], b1["Q"],
               r.logtext()[-500:]))
        check("FAS4 band %d: the aim line names the range; the first spot hit (rev 19)" % band,
              "range 12 dB)" in r.logtext() and "hit on spot 1 of" in r.logtext(), r.logtext()[-400:])
        check("FAS4 band %d: no undo, no HUI, pointer home" % band, "UNDO" not in r.logtext() and
              tuple(r.gui.pointer) == HOME, (r.gui.pointer,))

    # FAS5 a band past 12 dB (REAL5 band 1 +18.25): Pro-Q 4 shows 30 dB -> the app aims at 30 dB, and says why
    r = rig_as4(p, band=4)
    on, state, dot, b0, b1 = fine3(r, 4)
    check("FAS5 widened to 30 dB (band 1 +18.25): aimed at the 30 dB dot, Frequency +0.2 .. +0.3 %",
          on and state == "on" and abs(dot[1] - (AS_FRAME[1] + 370.0 - 7.10 * 8.09)) < 0.05 and
          0.002 < b1["Frequency"] / b0["Frequency"] - 1 < 0.003, (on, state, dot, b0["Frequency"], b1["Frequency"]))
    check("FAS5 the log says band 1 widened the AudioSuite range 12 -> 30",
          "band 1 is at +18.25 dB, past the AudioSuite window's 12 dB range (line 80) - aiming as if Pro-Q 4 shows 30 dB"
          in r.logtext() and "range 30 dB)" in r.logtext(), r.logtext()[-700:])

    # FAS6 a Low Cut's stored Gain (+18.25) does not widen (cuts draw no gain): stays 12 dB, hit
    r = rig_as4(p, gui={"shapes": {1: 2}}, band=4)
    on, state, dot, b0, b1 = fine3(r, 4)
    check("FAS6 band 1 a Low Cut (Gain +18.25 unused): 12 dB kept, band 4 hit",
          on and state == "on" and abs(dot[1] - (AS_FRAME[1] + 370.0 - 213.0 / 12 * 8.09)) < 0.05 and
          0.002 < b1["Frequency"] / b0["Frequency"] - 1 < 0.003 and "range 12 dB)" in r.logtext(),
          (on, state, dot, b0["Frequency"], b1["Frequency"]))

    # FAS7 line 80 = 6 and Pro-Q 4 at 6 dB: the setting is used
    old = settings(p, DB_RANGE_AUDIOSUITE=6)
    r = rig_as4(p, gui={"db_range": 6.0, "gains": {1: 3.0, 2: 2.0, 3: -5.0, 4: 5.5}}, band=2)
    on, state, dot, b0, b1 = fine3(r, 2)
    settings(p, **old)
    check("FAS7 DB_RANGE_AUDIOSUITE 6 on a 6 dB Pro-Q 4: band 2 (+2.00 dB) hit, 'range 6 dB'",
          on and state == "on" and abs(dot[1] - (AS_FRAME[1] + 370.0 - 213.0 / 6 * 2.0)) < 0.05 and
          0.002 < b1["Frequency"] / b0["Frequency"] - 1 < 0.003 and "range 6 dB)" in r.logtext(),
          (on, state, dot, b0["Frequency"], b1["Frequency"]))

    # FAS8 a wrong line 80 (30 while Pro-Q 4 shows 12) - rev 19: the 30 dB spots move nothing, spot 3 (12 dB above)
    # hits; every click counted (5 px); Gain / Q untouched. The window remembers 12: band 2 then hits on spot 1.
    # (rev 21: each 30 dB spot also gets a wake pair + a second test - 1.5 s more before the let go)
    old = settings(p, DB_RANGE_AUDIOSUITE=30)
    r = rig_as4(p, gui=R43, band=1)
    on, state, dot, b0, b1 = fine3(r, 1, clicks=5, wait=1.5)
    log = r.logtext()
    check("FAS8 wrong range setting: found on spot 3 (12 dB above, the real dot y 295) after the 2 spots at 30 dB; 5 "
          "clicks = Frequency +0.35 .. +0.45 %, Gain / Q as before",
          state == "on" and "hit on spot 3 of 4 (12 dB above) - band 1's Hz value at 429, 233 in the window (dot 435, "
          "295, box above the dot, range 12 dB)" in log and "FINE SPOT: spot 1 (30 dB above)" in log and
          "FINE SPOT: spot 2 (30 dB below)" in log and 0.0035 < b1["Frequency"] / b0["Frequency"] - 1 < 0.0045 and
          abs(b1["Gain"] - b0["Gain"]) < 1e-9 and b1["Q"] == b0["Q"], (on, state, b0, b1, log[-900:]))
    m0 = len(log)
    r.swipe(790, 700)                         # next band in use = band 2 (AudioSuite mode: at once)
    r.run(0.5)
    on_two = r.app.cur_band() == 2
    on, state, dot, b0, b1 = fine3(r, 2)
    log2 = r.logtext()[m0:]
    settings(p, **old)
    check("FAS8 the window remembers 12 dB: band 2 (no memory of its own) hits on spot 1 at 12 dB",
          on_two and state == "on" and "hit on spot 1 of 4 (12 dB above)" in log2 and
          0.002 < b1["Frequency"] / b0["Frequency"] - 1 < 0.003, (state, b0["Frequency"], b1["Frequency"], log2[-700:]))

    # FAS9 an INSERT Pro-Q 4 at 12 dB: line 79 = 12 hits; line 79 = 30 (shipped) finds it at 12 dB (rev 19)
    g12 = {"db_range": 12.0, "gains": {1: 4.21, 2: 2.96}}
    old = settings(p, DB_RANGE_INSERT=12)
    r = rig4(p, gui=g12, band=4)
    on, state, dot, b0, b1 = fine3(r, 4)
    settings(p, **old)
    check("FAS9 insert at 12 dB with DB_RANGE_INSERT 12: band 4 hit, no AudioSuite shift (dot y 371.5 - 17.75 x 8.09)",
          r.app.suite is None and on and state == "on" and
          abs(dot[1] - (WIN_FRAME[1] + 371.5 - 213.0 / 12 * 8.09)) < 0.05 and
          0.002 < b1["Frequency"] / b0["Frequency"] - 1 < 0.003, (r.app.suite, on, state, dot, b0["Frequency"],
                                                                   b1["Frequency"]))
    r = rig4(p, gui=g12, band=4)
    on, state, dot, b0, b1 = fine3(r, 4, clicks=5, wait=1.5)       # rev 21: + wake pairs on the 30 dB spots
    check("FAS9 insert at 12 dB with the shipped 30 (rev 20): found on spot 3 (12 dB above - +8.09 is under the flip at "
          "+8.83), 5 px = +0.35 .. +0.45 %, Gain / Q unchanged",
          state == "on" and "hit on spot 3 of 4 (12 dB above) - band 4's Hz value at 647, 166 in the window (dot 653, "
          "228, box above the dot, range 12 dB)" in r.logtext() and
          0.0035 < b1["Frequency"] / b0["Frequency"] - 1 < 0.0045 and abs(b1["Gain"] - b0["Gain"]) < 1e-9 and
          b1["Q"] == b0["Q"], (on, state, b0, b1, r.logtext()[-600:]))

    # FAS10 the other dots are placed with the same range (rev 19: a spot too close is SKIPPED): band 5 right under band
    # 4's Hz value above the dot at 12 dB -> "12 dB above" skipped (logged); the other side (12 dB below) hits
    # (rev 20: +8.09 at 12 dB is guessed above now - the Gui is told "below" so the skip still leads to a hit)
    r = rig_as4(p, gui={"freqs": {5: 1000.0}, "gains": {1: 4.21, 2: 2.96, 5: 11.27}, "sides": {4: "below"}}, band=4)
    on, state, dot, b0, b1 = fine3(r, 4)
    log = r.logtext()
    check("FAS10 band 5's dot (12 dB) next to band 4's Hz value above: that spot skipped + logged, spot 1 (12 dB below) "
          "hit", state == "on" and "FINE SPOT: skipped 12 dB above - band 5's dot (649, 170) is too close to band 4's "
          "Hz value" in log and "Spot 1 of 3; then 30 dB above, 30 dB below" in log and "hit on spot 1 of 3 (12 dB below)"
          in log and 0.002 < b1["Frequency"] / b0["Frequency"] - 1 < 0.003, (state, log[-900:]))
    # FAS10b every spot too close (band 5 on band 4's dot at every range): refused with the first reason, nothing moved
    r = rig_as4(p, gui={"freqs": {5: 1029.4}, "gains": {1: 4.21, 2: 2.96, 5: 8.2}}, band=4)
    r.hold(5, True)
    r.run(0.6)
    r.turn(2, 1)
    r.run(0.3)
    check("FAS10b every spot too close: refused (band 5's dot too close to band 4's dot), no move, no scroll",
          r.app.aim is None and "is too close to band 4's dot" in r.logtext() and not r.gui.events and not r.gui.moves,
          (r.app.aim, r.logtext()[-400:], len(r.gui.events)))
    r.hold(5, False)
    r.run(0.3)


# ---- Part Z, v0.6.2: Frequency ramp, a new band is switched on, the picker shows all 24 bands ---------------
def unit_checks_v062(path):
    p = load(path, "z", "v0.5")

    def keys(r):
        return r.app.looks(r.clock.t)[2]

    def units_at(r, knob, gap):
        """Units sent for the second of two clicks gap s apart (after a pause, so the first one is slow)."""
        r.run(0.7)
        r.turn(knob, 1)
        r.run(gap)
        r.turn(knob, 1)
        r.run(0.05)
        got = re.findall(r"KNOB %d \S+ \+1 click \(\d+ ms per click\) -> \+(\d+) units" % knob, r.logtext())
        return int(got[-1]) if got else None

    # Z1 the Frequency ramp: 2 (shipped) = gentler in between; slow and fast unchanged; Gain stays straight
    check("Z1 shipped FREQUENCY_RAMP 4 (v0.7, round 41), settings pass", p.FREQUENCY_RAMP == 4.0 and
          p.settings_problems() == [], p.settings_problems())
    r = rig5(p)
    got = [units_at(r, 2, g) for g in (0.4, 0.3, 0.2, 0.15, 0.125, 0.1, 0.05)]
    check("Z1 Frequency at 400 / 300 / 200 / 150 / 125 / 100 / 50 ms = 1 1 1 2 4 10 10", got == [1, 1, 1, 2, 4, 10, 10],
          got)
    old = settings(p, FREQUENCY_RAMP=2.0)
    got = [units_at(r, 2, g) for g in (0.4, 0.3, 0.2, 0.15, 0.125, 0.1, 0.05)]
    settings(p, **old)
    check("Z1 FREQUENCY_RAMP 2 = v0.6.2's 1 1 2 4 6 10 10", got == [1, 1, 2, 4, 6, 10, 10], got)
    gain = units_at(r, 1, 0.2)
    check("Z1 Gain at 200 ms unchanged (straight: 2 + 6 x 1/3 = 4)", gain == 4, gain)
    old = settings(p, FREQUENCY_RAMP=1)
    got = [units_at(r, 2, g) for g in (0.4, 0.3, 0.2, 0.15, 0.125, 0.1)]
    settings(p, **old)
    check("Z1 FREQUENCY_RAMP 1 = v0.6.1's straight line 1 2 4 6 8 10", got == [1, 2, 4, 6, 8, 10], got)
    for bad in (0.5, 5, "2", True):
        old = settings(p, FREQUENCY_RAMP=bad)
        probs = p.settings_problems()
        settings(p, **old)
        check("Z1 FREQUENCY_RAMP %r refused" % (bad,), any("FREQUENCY_RAMP" in x for x in probs), probs)

    # Z2 the picker shows all 24 bands: in use with Hz, unused dim "+ add"; field 4 = 1-11 of 24
    r = rig5(p, used=(1, 2, 3, 4, 5))
    r.key(2)
    r.run(0.05)
    k, f = keys(r), r.fields()
    check("Z2 keys = bands 1-8, 6-8 unused '+ add'", [x[0] for x in k] == ["Band %d" % n for n in range(1, 9)] and
          [x[1:3] for x in k[5:]] == [("+ add", "unused")] * 3 and k[0][2] == "ready", k)     # rev 26: x[3] = colour
    check("Z2 fields 1-3 = bands 9-11 unused, field 4 '1-11 of 24, swipe'", [x[2] for x in f] ==
          ["Band 9", "Band 10", "Band 11", "Back"] and f[0][3] == "unused - tap adds" and f[3][3] == "1-11 of 24, swipe", f)
    check("Z2 log names in use and unused", "in use 1 " in r.logtext() and "unused 6, 7, 8" in r.logtext() and
          "an unused band = add it" in r.logtext(), r.logtext()[-400:])

    # Z3 picking unused band 7 that comes back switched off: Used + Enabled up, read back, knobs go there
    r.sim.band(7)["en"] = False
    n0 = len(r.axw.steps)
    r.key(7)
    r.run(1.5)
    st = [(n, a) for tr, n, a in r.axw.steps[n0:]]
    check("Z3 key 7 = band 7 added AND switched on (Used, then Enabled)", st == [("Band 7 Used", "AXIncrement"),
          ("Band 7 Enabled", "AXIncrement")] and r.sim.band(7)["used"] and r.sim.band(7)["en"], st)
    check("Z3 picker closed, knobs on band 7", r.app.picker is None and r.sim.page == 13, r.sim.page)
    check("Z3 log + window line", "NEW BAND (picker, key 7): band 7 switched on" in r.logtext() and
          "came back switched OFF - switched it on (Enabled 0 -> 1)" in r.logtext() and
          any("band 7 added (switched on)" in str(e) for e in r.app.events), list(r.app.events)[-3:])
    check("Z3 no other band added", not r.sim.band(6)["used"] and not r.sim.band(8)["used"], None)

    # Z4 an unused band that is still switched on: only Used is stepped
    r = rig5(p, used=(1, 2, 3))
    r.key(2)
    r.run(0.05)
    n0 = len(r.axw.steps)
    r.do(("touch", "SHORT", {"x": 300, "y": 50}))       # strip field 2 = band 10
    r.run(2.5)
    st = [(n, a) for tr, n, a in r.axw.steps[n0:]]
    check("Z4 field 2 = band 10 added, Enabled already on = not stepped", st == [("Band 10 Used", "AXIncrement")] and
          r.sim.page == 19 and r.app.picker is None, (st, r.sim.page))

    # Z5 a swipe past the last band in use: the new band is switched on too
    r = rig5(p, used=(1, 2, 3, 4, 5), band=5)
    r.sim.band(6)["en"] = False
    n0 = len(r.axw.steps)
    r.swipe(782, 720)
    r.run(1.5)
    st = [(n, a) for tr, n, a in r.axw.steps[n0:]]
    check("Z5 swipe past band 5 = band 6 added and switched on", st == [("Band 6 Used", "AXIncrement"),
          ("Band 6 Enabled", "AXIncrement")] and r.sim.band(6)["en"] and r.sim.page == 11, (st, r.sim.page))

    # Z6 the switch-on does not take: said, the band is still gone to
    r = rig5(p, used=(1, 2, 3, 4, 5), band=5)
    r.sim.band(6)["en"] = False
    r.axw.stuck_enabled = True
    r.swipe(782, 720)
    r.run(1.5)
    check("Z6 stuck Enabled: said, knobs still on band 6", "could not be switched on through AX - press On/Off" in
          r.logtext() and r.sim.page == 11 and any("still OFF" in str(e) for e in r.app.events),
          (r.sim.page, list(r.app.events)[-2:]))

    # Z7 the picker opens on the 11 that hold the current band; an unused band on page 2 is added there
    r = rig5(p, used=tuple(range(1, 15)), band=14)
    r.key(2)
    r.run(0.05)
    k = keys(r)
    check("Z7 on band 14: picker shows bands 12-19, band 14 green", [x[0] for x in k] ==
          ["Band %d" % n for n in range(12, 20)] and k[2][2] == "ready" and k[3][2] == "unused", k)
    r.key(5)                                             # band 16, unused
    r.run(2.5)
    check("Z7 key 5 there = band 16 added, page 31", r.sim.band(16)["used"] and r.sim.page == 31, r.sim.page)

    # Z8 no band in use at all: the picker still opens; key 1 adds band 1
    r = rig5(p, used=())
    r.key(2)
    r.run(0.05)
    k = keys(r)
    check("Z8 no band in use: picker opens, all unused", r.app.picker is not None and
          all(x[2] == "unused" for x in k), k)
    r.key(4)
    r.run(1.5)
    check("Z8 key 4 = band 4 added, knobs there", r.sim.band(4)["used"] and r.sim.page == 7, r.sim.page)

    # Z9 a band in use (switched off) picked: just go there - never switched on by the picker
    r = rig5(p, used=(1, 2, 3, 4, 5))
    r.sim.band(3)["en"] = False
    r.key(2)
    r.run(0.05)
    n0 = len(r.axw.steps)
    r.key(3)
    r.run(1.0)
    check("Z9 band 3 in use but off: gone to, not switched on, no AX step", r.sim.page == 5 and
          not r.sim.band(3)["en"] and len(r.axw.steps) == n0, (r.sim.page, r.axw.steps[n0:]))

    # Z10 no AX: the picker = every band as before (no '+ add'); a pick only goes there
    r = Rig(p)
    r.ready(2.0)
    r.run(1.4)
    r.key(2)
    r.run(0.05)
    k = keys(r)
    check("Z10 no AX: no band marked unused", all(x[2] != "unused" for x in k), k)


# ---- Part K, rev 16 (v0.8): the FabPL link ----------------------------------------------------------------------
LINK_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fabpl_link.py")      # rev 28: was sfs_fabpl_link.py


def k_wait(cond, timeout=3.0):
    end = time.time() + timeout
    while time.time() < end:
        if cond():
            return True
        time.sleep(0.005)
    return bool(cond())


def load_link(tag="k"):
    spec = importlib.util.spec_from_file_location("fabpl_link_%s_%d" % (tag, time.time_ns()), LINK_FILE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class LinkHandle:
    """The REAL link (fabpl_link.py beside this bench) running its main() on a thread, on a part-E World (its fake
    rtmidi = the same Pro Tools the app would see). keys: put "q" to quit it."""

    def __init__(self, world, sock=None, bundle=False):
        L = load_link()
        self.L = L
        d = tempfile.mkdtemp(prefix="fabpl_k_")
        self.sock = sock or os.path.join(d, "fabpl_link.sock")
        L.SOCKET_FILE = self.sock
        L.LOG_FILE = os.path.join(d, "link_log.txt")
        L.rtmidi = fake_rtmidi(world)
        L.on_mac = lambda: True
        self.lines = []
        L.echo = self.lines.append
        self.link = None
        base = L.Link
        handle = self

        class Recorded(base):
            def __init__(self, *a, **kw):
                base.__init__(self, *a, **kw)
                handle.link = self
        L.Link = Recorded
        self.keys = queue.Queue()
        self.rc = None

        def go():                         # rev 31: bundle = as FabPL.app starts it (no Terminal; ends on STOP)
            self.rc = L.main(["bundle"], None) if bundle else L.main([], self.keys.get)
        self.thread = threading.Thread(target=go, daemon=True)
        self.thread.start()
        self.up = k_wait(lambda: self.link is not None and os.path.exists(self.sock) and world.in_cb is not None)

    def said(self, part):
        return any(part in x for x in self.lines)

    def quit(self):
        self.keys.put("q")
        self.thread.join(5.0)


class FakeConn:
    def __init__(self, up=True):
        self.up = up
        self.link_name = "FabPL link v1"
        self.sent, self.dropped, self.lost_count, self.retry_note = 3, 1, 2, ""

    def connected(self):
        return self.up


def unit_checks_v08(path):
    src_lines = open(path, encoding="utf-8").read().split("\n")
    check("K1 line 81 = PORTS \"link\" (the shipped default)", src_lines[80].startswith('PORTS = "link"'), src_lines[80])
    p = load(path, "k1")
    p.PORTS = "both"
    check("K1 PORTS other than link / own: refused, line 81 named",
          any("PORTS (line 81)" in x for x in p.settings_problems()), p.settings_problems())
    for v in ("link", "own"):
        p.PORTS = v
        check("K1 PORTS \"%s\" accepted" % v, not any("PORTS" in x for x in p.settings_problems()))

    # K2 link mode: the texts name the link
    p = load(path, "k2", "v0.5")
    p.PORTS = "link"
    r = Rig(p, silent=True)
    r.sim.pinging = False
    r.run(0.5)
    check("K2 link mode, no ping: start Pro Tools AFTER the link", r.status() == (
        "red", "Pro Tools not connected", "Start Pro Tools AFTER the link - row 1 = " + PORT_NAME), r.status())
    check("K2 port line: connected to the link, no ping yet", r.app.port_line(r.clock.t) ==
          "Connected to the FabPL link - no ping from Pro Tools yet", r.app.port_line(r.clock.t))
    r = Rig(p, silent=True)
    r.sim.at(0.01, r.sim.light_msgs(True))
    r.run(3.5)
    check("K2 light ON + empty display: Pro Tools ran before the LINK", r.status() == (
        "red", "Restart Pro Tools", "Pro Tools was running before the link - quit it, start it again"), r.status())
    p.PORTS = "own"
    r = Rig(p, silent=True)
    r.sim.pinging = False
    r.run(0.5)
    check("K2 own ports: the v0.7.1 texts (rev 28: the port named)", r.status()[2] ==
          "Start Pro Tools - MIDI Controllers row 1 = " + PORT_NAME and r.app.port_line(r.clock.t) ==
          "\"%s\" ports open - no ping from Pro Tools yet" % PORT_NAME, (r.status(), r.app.port_line(r.clock.t)))

    # K3 the link goes away and comes back (the app's "link" events)
    p.PORTS = "link"
    r = Rig(p)
    ok = r.ready(3.0)
    r.do(("link", "lost", "the FabPL link quit - test"))
    check("K3 link lost: red 'FabPL link stopped' at once", ok and r.status() == (
        "red", "FabPL link stopped", "Start the link again, then restart Pro Tools"), r.status())
    check("K3 ... the port line says it is gone", r.app.port_line(r.clock.t) ==
          "The FabPL link is gone - trying again every %d s" % p.LINK_RETRY_S, r.app.port_line(r.clock.t))
    log = open(os.path.join(r.tmp, "log.txt"), encoding="utf-8").read()
    check("K3 ... logged with why and the link's run line (rev 42: this file's folder)", "FabPL LINK LOST: the FabPL "
          "link quit - test" in log and bench_lines(path)[2] in log, log[-300:])
    check("K3 ... an event line", any(e["text"] == "FabPL link lost" for e in r.app.events), r.app.events)
    r.do(("link", "back", "FabPL link v1"))
    r.run(1.5)
    check("K3 link back: ready again, said", r.status()[0] == "ready" and
          any(e["text"] == "FabPL link back" for e in r.app.events), r.status())

    # K4 status lines name the port kind
    r.app.link = FakeConn()
    s_ = r.app.status_lines(r.clock.t)
    check("K4 status: through the link, connected, counts", any(
        x == "Ports: through the FabPL link - connected (FabPL link v1); 3 sent, 1 dropped while it was gone, lost 2 "
             "time(s)" for x in s_), s_)
    r.app.link = FakeConn(up=False)
    check("K4 status: the link gone", any("Ports: through the FabPL link - GONE (trying again)" in x
                                          for x in r.app.status_lines(r.clock.t)))
    p.PORTS = "own"
    check("K4 status: own ports (rev 28: %s)" % PORT_NAME, any(x.startswith("Ports: the app's own \"%s\" ports" %
                                                                            PORT_NAME) for x in r.app.status_lines(r.clock.t)))

    # K5 through the link the app does not answer pings (the link has)
    q = queue.Queue()
    sent = []

    class S:
        def send(self, m):
            sent.append(list(m))
    cb = p.make_midi_callback(q, S(), answer_pings=False)
    cb((PING, 0.0))
    cb(([0xB0, 0x0C, 0x1C], 0.0))
    got = [q.get_nowait()[1:] for _ in range(q.qsize())]
    check("K5 link: a ping goes to the worker, no answer sent", sent == [] and got == [("ping",),
                                                                                       ("midi", [0xB0, 0x0C, 0x1C])],
          (sent, got))
    p.make_midi_callback(q, S())((PING, 0.0))
    check("K5 own ports: the ping is answered at once", sent == [PING_REPLY], sent)

    # K6 v0.8: the plug-in name settles also when row 1 already shows the switch names (the link's replay)
    h = p.Hui(lambda m: None)
    h.handle([0xB0, 0x0C, 0x1C, 0xB0, 0x2C, 0x40], 0.0)
    for z, text in enumerate(zones_of("Page  1/51 FabFilter Pro-Q 4 (Ins 1)", "1Gn +9.22")):
        h.handle(disp(z, text), 0.0)
    for z, text in enumerate(zones_of("1Enb Enbl 1Usd Used 1Sol Off  1Shp Bell", "1Gn +9.22")[:4]):
        h.handle(disp(z, text), 0.02)
    check("K6 page row then switch names at once: page 1, plug-in name settles", h.settle_plugin(0.5) ==
          "FabFilter Pro-Q 4 (Ins 1)" and h.page == 1 and h.rows()[0].startswith("1Enb"), (h.page, h.plugin, h.rows()))

    # K7 the socket frames: the app's and the link's are the same
    L = load_link("k7")
    f = p.link_frame(b"M", [0xB0, 0x0F, 0x08])
    check("K7 the app's frame = the link's frame", f == L.frame(L.K_MIDI, [0xB0, 0x0F, 0x08]), f)
    fr = p.LinkFrames()
    got = []
    for b in L.frame(L.K_OK, b"FabPL link v1") + L.frame(L.K_PING) + L.frame(L.K_MIDI, disp(0, "x")):
        got += fr.feed(bytes([b]))
    check("K7 the app reads the link's frames (byte by byte)", got == [(b"O", b"FabPL link v1"), (b"P", b""),
                                                                       (b"M", bytes(disp(0, "x")))], got)
    try:
        p.LinkFrames().feed(bytes([0, 0]))
        ok = False
    except ValueError:
        ok = True
    check("K7 a bad frame length = ValueError", ok)
    check("K7 the protocol names match", p.LINK_PROTOCOL == L.PROTOCOL and
          os.path.basename(p.LINK_SOCKET) == os.path.basename(L.SOCKET_FILE), (p.LINK_PROTOCOL, L.PROTOCOL))


def e2e_checks_v08(path):
    def turn(k, n):
        return lambda w, m: w.deck.dial_cb(w.deck, k - 1, TURN, n)

    marks = {}

    def mark(name):
        def step(w, m):
            marks[name] = time.time()
        return step

    def note_presses(name):
        def step(w, m):
            marks[name] = list(w.sim.presses)
        return step

    # KE1 = round 45.2 on the bench: link, Pro Tools, app; q; app again WITHOUT a Pro Tools restart
    world = World()
    world.sim = SimPT(time.perf_counter)
    link = LinkHandle(world)
    check("KE1 the link is up (ports, socket file)", link.up, link.lines[-3:])
    world.pt_on = True
    pump_th = threading.Thread(target=pump, args=(world,), daemon=True)
    pump_th.start()
    k_wait(lambda: link.said("first HUI ping"), 3.0)
    r1 = run_main(path, [wait_ready(4.0), mark("ready1"), 0.2, turn(1, 1), 0.6, "s", 0.3, note_presses("p1"), "q"],
                  world=world, link=link, layout="v0.5")
    sim = world.sim
    check("KE1 run 1: main returned 0, ready, through the link", r1.rc == 0 and "READY: Band 1" in r1.out and
          "Connected to the FabPL link" in r1.log, (r1.rc, r1.log[-400:]))
    check("KE1 run 1: the app opened no MIDI port of its own (rev 28: the link's ports = %s)" % PORT_NAME,
          not any(x[1] == PORT_NAME and x[2] == PORT_NAME and x[0] in ("in", "out") for x in world.opened[2:]) and
          world.opened[:2] == [("out", PORT_NAME, PORT_NAME), ("in", PORT_NAME, PORT_NAME)], world.opened)
    check("KE1 run 1: one click = +2 units, through the link", sim.band(1, "TR 1")["gain"] == 472,
          sim.band(1, "TR 1")["gain"])
    check("KE1 run 1: status names the link (rev 36: %s)" % LINK_VERSION,
          "Ports: through the FabPL link - connected (FabPL link %s)" % LINK_VERSION in
          r1.log and "it owns the ports \"%s\"" % PORT_NAME in r1.log, r1.log[-600:])
    check("KE1 run 1: pings answered by the link only (the app sent none)", sim.replies >= 2 and link.link.counts[
        "app ping answers dropped (the link answers)"] == 0, (sim.replies, dict(link.link.counts)))
    check("KE1 run 1: the quit text says the link keeps the console", "The FabPL link keeps Pro Tools' console" in r1.log)
    check("KE1 run 1 (rev 29, v0.9.10): the quit text no longer says 'go back to SoundFlow' (it may run beside)",
          "back to SoundFlow" not in r1.log, [x for x in r1.log.splitlines() if "SoundFlow" in x][:2])
    k_wait(lambda: link.said("App left"), 2.0)
    check("KE1 the link saw the app leave", link.said("App left") and link.link.client is None)
    replies = sim.replies
    time.sleep(1.6)                                  # Pro Tools runs on alone: row 1 shows the switch names by now
    check("KE1 between the runs Pro Tools still gets its ping answers", sim.replies > replies, (replies, sim.replies))
    check("KE1 row 1 shows the switch names now (the replay must show the page row first)",
          sim.shown[0].startswith("1") and link.link.mirror.page_on, sim.shown[:4])
    r2 = run_main(path, [mark("start2"), wait_ready(3.0), mark("ready2"), 0.2, turn(1, 1), 0.6, "q"], world=world,
                  link=link, layout="v0.5")
    took = marks.get("ready2", 99) - marks.get("start2", 0)
    check("KE1 run 2 (no Pro Tools restart): ready at once from the link's replay", r2.rc == 0 and
          "READY: Band 1" in r2.out and took < 1.0, (r2.rc, round(took, 2), r2.out[-300:]))
    check("KE1 run 2: no INSERT/PARAM press needed", list(sim.presses) == marks.get("p1"), sim.presses)
    check("KE1 run 2: the plug-in name came back too", "FabFilter Pro-Q 4" in (r2.mod.LAST_APP[0].hui.plugin or ""),
          r2.mod.LAST_APP[0].hui.plugin)
    check("KE1 run 2: the knob works (+2 units more)", sim.band(1, "TR 1")["gain"] == 474, sim.band(1, "TR 1")["gain"])
    check("KE1 no app error in either run", "APP ERROR" not in r1.log + r2.log and "NOT SENT" not in r1.log + r2.log,
          [x for x in (r1.log + r2.log).splitlines() if "ERROR" in x or "NOT SENT" in x][:3])

    # KE3 a second app while one is connected: refused by the link, nothing opened
    other = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    other.settimeout(2.0)
    other.connect(link.sock)
    other.sendall(link.L.frame(link.L.K_HELLO, (link.L.PROTOCOL + " bench other app").encode()))
    k_wait(lambda: link.link.client is not None, 2.0)
    r3 = run_main(path, ["q"], world=world, link=link, layout="v0.5")
    check("KE3 another app is connected: refused with the link's reason, SD+ not opened", r3.rc == 2 and
          "refused this app" in r3.out and "another FabPL app" in r3.out and "bench other app" in r3.out,
          (r3.rc, r3.out[-300:]))
    other.close()
    k_wait(lambda: link.link.client is None, 2.0)

    # KE5 the link quits while the app runs: red at once; the link again: the app connects by itself
    got = {}

    def kill_link(w, m):
        link.quit()
        app = m.LAST_APP[0]
        k_wait(lambda: app.link_lost is not None, 3.0)
        got["state"] = app.status(m.now())

    def new_link(w, m):
        got["link2"] = LinkHandle(w, sock=link.sock)
        app = m.LAST_APP[0]
        got["back"] = k_wait(lambda: app.link_lost is None, 3.0)
        t_back = m.now()
        got["pings"] = k_wait(lambda: app.hui.last_ping is not None and app.hui.last_ping > t_back, 3.0)

    r5 = run_main(path, [wait_ready(4.0), kill_link, new_link, 0.2, "q"], world=world, link=link, layout="v0.5",
                  patch={"LINK_RETRY_S": 0.2})
    check("KE5 link quit: the app turns red 'FabPL link stopped'", got.get("state") == (
        "red", "FabPL link stopped", "Start the link again, then restart Pro Tools"), got.get("state"))
    check("KE5 ... the log has the link's own quit text", "FabPL LINK LOST: the FabPL link quit" in r5.log,
          [x for x in r5.log.splitlines() if "LINK" in x][:2])
    check("KE5 the link again: the app connected by itself, and gets Pro Tools' pings through it",
          got.get("back") and got.get("pings") and "FabPL link back" in r5.log, (got.get("back"), got.get("pings")))
    check("KE5 the app quit cleanly", r5.rc == 0 and "APP ERROR" not in r5.log, r5.rc)
    link2 = got.get("link2")
    if link2 is not None:
        link2.quit()
    world.pump_stop.set()
    pump_th.join(1.0)
    check("KE5 the links quit cleanly (socket file gone)", link.rc == 0 and (link2 is None or link2.rc == 0) and
          not os.path.exists(link.sock), (link.rc, link2.rc if link2 else None))

    # KE2 link mode but no link: a clear refusal with the link's run line, nothing opened
    d = tempfile.mkdtemp(prefix="fabpl_k_")
    r = run_main(path, ["q"], patch={"PORTS": "link", "LINK_SOCKET": os.path.join(d, "none.sock")})
    check("KE2 no link running: refused, the link's run line shown, SD+ not opened", r.rc == 2 and
          "The FabPL link is not running" in r.out and bench_lines(path)[2] in r.out and "open" not in r.world.order,
          (r.rc, r.out[-300:]))
    # KE6 own ports while the link (or another app) holds the ports (rev 28: Fabulous_Plus_HUI_Link): refused, line 81
    r = run_main(path, ["q"], sources=(PORT_NAME,))
    check("KE6 own ports, %s taken: refused, names the link and line 81" % PORT_NAME, r.rc == 2 and
          "already exist" in r.out and "FabPL link" in r.out and "line 81 PORTS = \"link\"" in r.out, r.out[-300:])


# ---- Part T, rev 17 (v0.8.1): the Terminal SD+ (k / n / w lines) ------------------------------------------------
def unit_checks_v081(path):
    p = load(path, "t81", "v0.5")
    sd = p.terminal_sd
    r = sd("k5")
    check("T1 k5 = key 5 down, up TERM_KEY_TAP_S later (key index 4, as the SD+'s callback)",
          r == ("key 5 tapped", [(0.0, ("key", 4, True)), (p.TERM_KEY_TAP_S, ("key", 4, False))]), r)
    r = sd("k8 1.3")
    check("T2 k8 1.3 = key 8 held 1.3 s", r == ("key 8 held 1.3 s", [(0.0, ("key", 7, True)), (1.3, ("key", 7, False))]), r)
    r = sd("  K 8   1.3 ")
    check("T3 spaces and capitals accepted", isinstance(r, tuple) and r[1][1] == (1.3, ("key", 7, False)), r)
    bad = {"k9": "no key 9", "k0": "no key 0", "k5 6": "at most 5 s", "k5 0": "more than 0", "n5 +1": "no knob 5",
           "n1 0": "1 to 30 clicks", "n1 +31": "1 to 30 clicks", "n0 -1": "no knob 0", "wx": "wr = a swipe"}
    got = {k: sd(k) for k in bad}
    check("T4 bad k / n / w lines: a refusal text each, no events", all(isinstance(got[k], str) and bad[k] in got[k]
                                                                         for k in bad), got)
    r = sd("n1 +3")
    check("T5 n1 +3 = 3 TURN +1 events on dial 0, TERM_CLICK_GAP_S apart", r == (
        "knob 1 +3 clicks, 0.5 s apart", [(0.0, ("dial", 0, "TURN", 1)), (0.5, ("dial", 0, "TURN", 1)),
                                          (0.5, ("dial", 0, "TURN", 1))]), r)
    r = sd("n2 -2")
    check("T5 n2 -2 = 2 TURN -1 events on dial 1", r is not None and [e for _, e in r[1]] == [("dial", 1, "TURN", -1)] * 2,
          r)
    r = sd("n4 1")
    check("T5 n4 1 (no sign) = one click right on dial 3", r is not None and r[1] == [(0.0, ("dial", 3, "TURN", 1))], r)
    rr, rl = sd("wr"), sd("wl")
    check("T6 wr / wl = one DRAG from the right / left border", rr is not None and rl is not None and
          rr[1] == [(0.0, ("touch", "DRAG", {"x": 780, "y": 50, "x_out": 500, "y_out": 50}))] and
          rl[1] == [(0.0, ("touch", "DRAG", {"x": 20, "y": 50, "x_out": 300, "y_out": 50}))], (rr, rl))
    (xr, xr2), (xl, xl2) = p.TERM_SWIPES["r"], p.TERM_SWIPES["l"]
    check("T6 the swipes start inside the app's own border zones (SWIPE_BORDER_PX)",
          xr >= p.STRIP_W - p.SWIPE_BORDER_PX and xr2 < xr and xl <= p.SWIPE_BORDER_PX and xl2 > xl)
    others = ["q", "s", "t", "t4", "f", "h", "", "k", "n1", "w", "ks", "hello"]
    check("T7 other lines are not Terminal SD+ lines", all(sd(x) is None for x in others),
          [(x, sd(x)) for x in others if sd(x) is not None])
    # T8 terminal_sd_run: the events at their times, with the time first
    inbox, said, quit_req = queue.Queue(), [], threading.Event()
    t0 = time.time()
    p.terminal_sd_run("key 8 held 0.3 s", [(0.0, ("key", 7, True)), (0.3, ("key", 7, False))], inbox, said.append,
                      quit_req)
    took = time.time() - t0
    evs = [inbox.get_nowait() for _ in range(inbox.qsize())]
    check("T8 run: said once, key 8 down then up ~0.3 s later, each with a time first",
          said == ["TERMINAL SD+: key 8 held 0.3 s"] and [e[1:] for e in evs] == [("key", 7, True), ("key", 7, False)]
          and 0.28 <= took < 0.6 and all(isinstance(e[0], float) for e in evs), (said, evs, round(took, 2)))
    # T9 quit during a hold: returns at once, the let-go still goes in (no key stays held); clicks not yet sent are dropped
    inbox, said, quit_req = queue.Queue(), [], threading.Event()
    threading.Timer(0.1, quit_req.set).start()
    t0 = time.time()
    p.terminal_sd_run("key 8 held 3 s", [(0.0, ("key", 7, True)), (3.0, ("key", 7, False))], inbox, said.append, quit_req)
    took = time.time() - t0
    evs = [inbox.get_nowait()[1:] for _ in range(inbox.qsize())]
    check("T9 quit in a hold: back at once, key 8 let go", took < 1.0 and evs == [("key", 7, True), ("key", 7, False)],
          (round(took, 2), evs))
    inbox, quit_req = queue.Queue(), threading.Event()
    threading.Timer(0.1, quit_req.set).start()
    p.terminal_sd_run("knob", sd("n1 +3")[1], inbox, lambda s: None, quit_req)
    evs = [inbox.get_nowait()[1:] for _ in range(inbox.qsize())]
    check("T9 quit between clicks: the clicks not yet sent are dropped", evs == [("dial", 0, "TURN", 1)], evs)
    # T10 the Terminal keys' loop: k / n / w go in as events, refusals are said, q still quits
    inbox, said, quit_req = queue.Queue(), [], threading.Event()
    lines = ["k5", "k9", "wl", "q", "k6"]
    p.terminal_keys(lambda: lines.pop(0), inbox, said.append, quit_req)
    evs = [inbox.get_nowait()[1:] for _ in range(inbox.qsize())]
    check("T10 Terminal keys: k5 + wl as SD+ events (rev 44: each after ('cmd', 'terminal sd')), k9 refused, q quits (k6 "
          "after q not read)", evs == [("cmd", "terminal sd"), ("key", 4, True), ("key", 4, False), ("cmd", "terminal sd"),
                                       ("touch", "DRAG", {"x": 20, "y": 50, "x_out": 300, "y_out": 50})]
          and any("no key 9" in s for s in said) and lines == ["k6"] and quit_req.is_set(), (evs, said, lines))
    check("T11 HELP names the Terminal SD+", "k8 1.3 = hold key 8 1.3 s (= Fab Q4)" in p.HELP and "wr / wl" in p.HELP)


def e2e_checks_v081(path):
    """TE1: the Terminal SD+ through the link, as the round-45 runner uses it (layout as shipped)."""
    world = World()
    world.sim = SimPT(time.perf_counter)
    link = LinkHandle(world)
    world.pt_on = True
    pump_th = threading.Thread(target=pump, args=(world,), daemon=True)
    pump_th.start()
    k_wait(lambda: link.said("first HUI ping"), 3.0)
    got = {}

    def note(name):
        def step(w, m):
            app = m.LAST_APP[0]
            got[name] = (w.sim.band(1, "TR 1")["gain"], w.sim.page, app.mode, list(w.sim.presses))
        return step

    r = run_main(path, [wait_ready(4.0), note("start"), "n1 +3", 0.6, note("+3"), "n1 -1", 0.6, note("-1"), "k3", 0.5,
                        note("k3"), "wr", 0.8, note("wr"), "k8 1.3", 0.6, note("k8"), "k9", "s", 0.3, "q"],
                 world=world, link=link, layout="v0.5")
    sim = world.sim
    s0 = got.get("start", (None, None, None, []))
    check("TE1 ready through the link (band 1)", r.rc == 0 and "READY: Band 1" in r.out, (r.rc, r.out[-300:]))
    check("TE1 n1 +3 = 3 slow clicks = +6 units", got.get("+3", (None,))[0] == (s0[0] or 0) + 6, (s0, got.get("+3")))
    check("TE1 n1 -1 = one click back (-2 units)", got.get("-1", (None,))[0] == (s0[0] or 0) + 4, got.get("-1"))
    check("TE1 k3 = On/Off: SELECT 1 on band 1 (band 1 switched off)", got.get("k3") and
          [pt for _, pt in got["k3"][3][len(s0[3]):]] == [2] and sim.band(1, "TR 1")["en"] is False, got.get("k3"))
    check("TE1 wr = next band (page 3 = band 2)", got.get("wr", (None, None))[1] == 3, got.get("wr"))
    check("TE1 k8 1.3 = Fab Q4 (held), the mode stays Standard", got.get("k8") and got["k8"][2] == "standard" and
          "FAB Q4" in r.log and "TERMINAL SD+: key 8 held 1.3 s" in r.log,
          (got.get("k8"), [x for x in r.log.splitlines() if "FAB Q4" in x or "TERMINAL" in x][:6]))
    check("TE1 the log names each Terminal SD+ line and the knob / key / swipe it made",
          all(x in r.log for x in ("TERMINAL SD+: knob 1 +3 clicks", "TERMINAL SD+: key 3 tapped",
                                   "TERMINAL SD+: swipe in from the right border", "KNOB 1 Gain", "KEY 3: On/Off")),
          [x for x in r.log.splitlines() if "TERMINAL" in x or "KNOB" in x or "KEY" in x][:10])
    check("TE1 k9 refused in Terminal; no app error", "no key 9" in r.out and "APP ERROR" not in r.log, r.out[-300:])
    link.quit()
    world.pump_stop.set()
    pump_th.join(1.0)


# ---- Part S, rev 18 (v0.8.2): the start rule - SoundFlow / the Elgato app running = try the SD+ first --------------
def checks_v082(path):
    p = load(path, "s82")
    check("S0 owner_text names each app with its process names", p.owner_text(
        [("SoundFlow", ["SoundFlow Helper", "SoundFlow", "SoundFlow"]), ("the Elgato Stream Deck app", ["Stream Deck"])]) ==
        "SoundFlow (SoundFlow, SoundFlow Helper) and the Elgato Stream Deck app (Stream Deck)")
    busy = "e00002c5 exclusive access"
    # S1 SoundFlow runs, the SD+ opens: the app runs; log + window note say SoundFlow runs beside it
    r = run_main(path, [wait_ready(3.0), 0.2, "s", 0.3, "q"], apps=("SoundFlow",))
    app = r.mod.LAST_APP[0]
    check("S1 SoundFlow running, the SD+ opens: main returned 0, SD+ opened exclusively", r.rc == 0 and
          "exclusive 1" in r.world.order and "open" in r.world.order and r.world.deck.closed, (r.rc, r.world.order))
    check("S1 ... the log says SoundFlow runs beside the app and the SD+ is this app's", "SoundFlow (SoundFlow) runs "
          "beside this app (SoundFlow's background part starts with Pro Tools) - the SD+ opened for this app alone" in
          r.log, [x for x in r.log.splitlines() if "beside" in x or "SoundFlow" in x][:3])
    evs = [e["text"] for e in app.events] if app is not None else []
    check("S1 ... the window's note: one line, put in at the first Ready (after 'ready - Band 1', so it is not "
          "scrolled off at once)", evs.count("SoundFlow (SoundFlow) runs beside this app - the SD+ is this app's") == 1
          and evs.index("SoundFlow (SoundFlow) runs beside this app - the SD+ is this app's") > evs.index(
              "ready - Band 1") if "ready - Band 1" in evs else False, evs)
    check("S1 ... the status lines (s) say it", "SD+: opened for this app alone; SoundFlow (SoundFlow) runs beside this "
          "app" in r.log, [x for x in r.log.splitlines() if "SD+:" in x][:2])
    # S2 SoundFlow runs and holds the SD+ (the open fails): rev 41 (v0.9.22) FabPL runs on red, SoundFlow named, how to
    # free it - and it takes the SD+ by itself once it is free
    def view(r):
        a = r.mod.LAST_APP[0]
        return a.sd_missing if a is not None else "no app"
    r = run_main(path, [0.3, "q"], apps=("SoundFlow", "SoundFlow Helper"), open_error=True, hid_error=busy)
    check("S2 SoundFlow holds the SD+: FabPL runs on red after the try (rev 41), SoundFlow named (Terminal + log + "
          "window)", r.rc == 0 and "open" in r.world.order and "SoundFlow (SoundFlow, SoundFlow Helper) is running and "
          "holds the SD+ for itself. Quit it - FabPL tries again every 2 s and takes the SD+ when it is free (no "
          "restart)." in r.out and "holds the SD+ for itself" in r.log and view(r) == (
              "Stream Deck + in use", "SoundFlow holds it - quit it, FabPL then takes it"), (r.rc, view(r), r.out[-400:]))
    check("S2 ... how to quit SoundFlow and its background part", "SoundFlow: its icon by the clock > Quit; no icon "
          "there = its background part, which starts with Pro Tools: quit Pro Tools, then open it again after FabPL has "
          "the SD+." in r.out, r.out[-400:])
    check("S2 ... not the old unnamed text", "Another program holds" not in r.out, r.out[-400:])

    def free(w, m):
        w.open_error = False
    r = run_main(path, [0.3, free, 1.0, "q"], apps=("SoundFlow",), open_error=True, hid_error=busy,
                 patch={"SD_RECHECK_S": 0.5})
    check("S2b SoundFlow lets go of the SD+ while FabPL runs: FabPL takes it by itself, the red is gone", r.rc == 0 and
          r.world.order.count("open") >= 2 and view(r) is None and "(FabPL took it by itself - no restart)" in r.log,
          (r.rc, r.world.order, view(r)))
    # S3 the Elgato app holds it: named, no SoundFlow advice
    r = run_main(path, [0.3, "q"], apps=("Stream Deck",), open_error=True, hid_error=busy)
    check("S3 the Elgato app holds the SD+: it is named (log + window), no SoundFlow advice", r.rc == 0 and
          "the Elgato Stream Deck app (Stream Deck) is running and holds the SD+" in r.out and "SoundFlow: its icon" not
          in r.out and view(r) == ("Stream Deck + in use", "the Elgato Stream Deck app holds it - quit it, FabPL then "
                                                           "takes it"), (view(r), r.out[-400:]))
    # S4 both: "are running"
    r = run_main(path, [0.3, "q"], apps=("SoundFlow", "Stream Deck"), open_error=True, hid_error=busy)
    check("S4 both run: both named, 'are running - one of them holds the SD+'", r.rc == 0 and "SoundFlow (SoundFlow) and "
          "the Elgato Stream Deck app (Stream Deck) are running - one of them holds the SD+ for itself." in r.out and
          view(r)[1] == "SoundFlow or the Elgato Stream Deck app holds it - quit it, FabPL then takes it",
          (view(r), r.out[-400:]))
    # S5 SoundFlow runs but macOS blocks the SD+: the macOS text, not SoundFlow
    r = run_main(path, [0.3, "q"], apps=("SoundFlow",), open_error=True, hid_error="e00002e2 not permitted")
    check("S5 SoundFlow runs, macOS blocks it: the Input Monitoring text, SoundFlow not blamed; window: blocked by macOS",
          r.rc == 0 and "Input Monitoring" in r.out and "holds the SD+ for itself" not in r.out and view(r) == (
              "Stream Deck + blocked by macOS", "Input Monitoring: switch Terminal on, then open Terminal again"),
          (view(r), r.out[-400:]))
    # S6 force + the open fails: the old text (no owner looked up)
    r = run_main(path, [0.3, "q"], apps=("SoundFlow", "force"), open_error=True, hid_error=busy)
    check("S6 force + busy: the old 'Another program holds the SD+' text", r.rc == 0 and
          "Another program holds the SD+" in r.out and "is running and holds" not in r.out, r.out[-400:])
    # S7 the running apps cannot be read: no owners, the app runs
    r = run_main(path, [0.2, "q"], patch={"running_app_names": lambda: None})
    check("S7 running apps unreadable: the app runs, no owner note", r.rc == 0 and "open" in r.world.order and
          "Trying to open" not in r.out, (r.rc, r.out[:300]))
    # S10 the link started again while Pro Tools ran (round 47.1: Pro Tools pings the new link, re-sends its lights, but no
    # display - clicking Edit then the Pro-Q 4 window did not help) -> the red text says restart Pro Tools, why
    q = load(path, "s10", "v0.5")
    q.PORTS = "link"
    r = Rig(q, silent=True)
    r.do(("link", "back", "FabPL link v1"))
    r.sim.at(0.01, r.sim.light_msgs(True))
    r.run(3.5)
    check("S10 link back + light ON + empty display: red 'Restart Pro Tools - FabPL link back - quit Pro Tools, start it "
          "again'", r.status() == ("red", "Restart Pro Tools", "FabPL link back - quit Pro Tools, start it again"),
          r.status())
    log = open(os.path.join(r.tmp, "log.txt"), encoding="utf-8").read()
    check("S10 ... the link-back log line says a Pro Tools that ran all along must be restarted, a click does not help",
          "If Pro Tools ran all along: quit it and start it again" in log and "does not help" in log, log[-400:])
    q.PORTS = "own"
    check("S10 own ports (no link): the v0.5.3 text", r.status() == (
        "red", "Restart Pro Tools", "Pro Tools was running before the app - quit it, start it again"), r.status())
    q.PORTS = "link"
    r = Rig(q, silent=True)
    r.sim.at(0.01, r.sim.light_msgs(True))
    r.run(3.5)
    check("S10 link mode, no link-back in this run (app started after the link restart): the v0.8 text",
          r.status() == ("red", "Restart Pro Tools", "Pro Tools was running before the link - quit it, start it again"),
          r.status())
    # S8 through the link: a refused try leaves the link free - the next start (SD+ free) is Ready at once
    world = World()
    world.sim = SimPT(time.perf_counter)
    link = LinkHandle(world)
    world.pt_on = True
    pump_th = threading.Thread(target=pump, args=(world,), daemon=True)
    pump_th.start()
    k_wait(lambda: link.said("first HUI ping"), 3.0)
    r1 = run_main(path, ["q"], apps=("SoundFlow",), open_error=True, hid_error=busy, world=world, link=link,
                  layout="v0.5")
    left = k_wait(lambda: link.link.client is None, 2.0)
    check("S8 link mode, SoundFlow holds the SD+: FabPL ran red (rev 41), SoundFlow named, the link is free again after q",
          r1.rc == 0 and "SoundFlow (SoundFlow) is running and holds the SD+" in r1.out and left, (
              r1.rc, left, r1.out[-300:]))
    r2 = run_main(path, [wait_ready(4.0), 0.2, "q"], apps=("SoundFlow",), world=world, link=link, layout="v0.5")
    check("S8 ... the next start (SD+ free, SoundFlow still running) is Ready through the link", r2.rc == 0 and
          "READY: Band 1" in r2.out and "runs beside this app" in r2.log and "APP ERROR" not in r2.log,
          (r2.rc, r2.out[-300:]))
    check("S9 the quit status says the app closed the link connection itself (not 'GONE (trying again)')",
          "Ports: through the FabPL link - closed by this app (q); " in r2.log and "GONE" not in r2.log,
          [x for x in r2.log.splitlines() if "Ports:" in x])
    link.quit()
    world.pump_stop.set()
    pump_th.join(1.0)


# ---- Part F, rev 19 (v0.9): Fine finds the Hz value itself - the spot hunt --------------------------------------
def unit_checks_v09(path):
    p = load(path, "f9", "v0.5")

    def aim_on(r, max_s=1.5):
        r.hold(5, True)
        return r.until(lambda: r.app.aim is not None and r.app.aim.state == "on", max_s)

    def hz(r, b=4):
        r.gui.settle()
        return r.gui.bands[b]["Frequency"]

    def slow(r, n, k=2, gap=0.5, amount=1):
        for _ in range(n):
            r.turn(k, amount)
            r.run(gap)

    def amounts(r):
        return [e["amount"] for e in r.gui.events]

    def let_go(r, s=0.2):
        r.hold(5, False)
        r.run(s)

    # F1 box_side = the round-44 log: every hold that worked / missed fits "the other side past the range line"
    # (rev 20: +8.09 dB at 12 dB is ABOVE now - the user measured the flip at +8.83)
    AS = p.AS_DOT_SHIFT
    cases = [((4.21, 12, AS), "above"), ((-6.63, 12, AS), "below"), ((-7.47, 12, AS), "below"),
             ((-10.81, 12, AS), "above"), ((-11.64, 12, AS), "above"), ((-3.60, 30, (0.0, 0.0)), "below"),
             ((-25.30, 30, (0.0, 0.0)), "above"), ((-30.0, 30, (0.0, 0.0)), "above"), ((0.0, 30, (0.0, 0.0)), "above"),
             ((-0.004, 30, (0.0, 0.0)), "above"), ((8.09, 30, (0.0, 0.0)), "above"), ((8.09, 12, (0.0, 0.0)), "above"),
             ((24.0, 30, (0.0, 0.0)), "below"), ((-24.16, 30, AS), "above")]
    got = [(a, p.box_side(*a), want) for a, want in cases]
    check("F1 box_side: round 44's worked / missed holds (12 dB AudioSuite, 30 dB insert), 0 dB above, +24 dB below",
          all(g == w for _, g, w in got), [x for x in got if x[1] != x[2]])

    # F1b (rev 20) the user's measured flips (2026-12-12 screenshots): 12 dB +8.82 above / +8.83 below, -8.90 below /
    # -8.91 above; 30 dB about +22.05 / -22.29 (fuzz +-0.05 dB); the AudioSuite shift moves nothing
    cases = [((8.82, 12, (0.0, 0.0)), "above"), ((8.83, 12, (0.0, 0.0)), "below"), ((-8.90, 12, (0.0, 0.0)), "below"),
             ((-8.91, 12, (0.0, 0.0)), "above"), ((8.83, 12, AS), "below"), ((-8.90, 12, AS), "below"),
             ((22.0, 30, (0.0, 0.0)), "above"), ((22.1, 30, (0.0, 0.0)), "below"), ((-22.25, 30, (0.0, 0.0)), "below"),
             ((-22.29, 30, (0.0, 0.0)), "above"), ((8.5, 12, (0.0, 0.0)), "above"), ((-8.5, 12, (0.0, 0.0)), "below"),
             ((21.0, 30, (0.0, 0.0)), "above"), ((-21.5, 30, (0.0, 0.0)), "below")]
    got = [(a, p.box_side(*a), want) for a, want in cases]
    check("F1b box_side: the measured flips (12 dB +8.83 / -8.91, 30 dB +22.05 / -22.29), not v0.9's +-8.0 / +-20.0",
          all(g == w for _, g, w in got), [x for x in got if x[1] != x[2]])

    # F2 0.00 dB is aimed (box above); every range puts the dot in the same place = 2 spots (above, below), hit on 1
    r = rig4(p, gui={"gains": {4: 0.0}})
    ok = aim_on(r)
    f0 = hz(r)
    slow(r, 3)
    log = r.logtext()
    check("F2 0 dB: aimed, 'Spot 1 of 2; then 30 dB below', hit on spot 1, 3 px", ok and
          "Spot 1 of 2; then 30 dB below." in log and "hit on spot 1 of 2 (30 dB above)" in log and
          amounts(r) == [1, 1, 1] and abs(hz(r) / f0 - 1.00078 ** 3) < 1e-6, (ok, amounts(r), log[-700:]))
    let_go(r)

    # F3 +24 dB at 30 dB: the box above would leave the graph -> below; the spot above (y 139) skipped
    r = rig4(p, gui={"gains": {4: 24.0}})
    ok = aim_on(r)
    slow(r, 2)
    log = r.logtext()
    check("F3 +24 dB: aimed below the dot, spot 1 of 1 hit, the spot above skipped (off the graph)", ok and
          "box below the dot; range 30 dB). Spot 1 of 1." in log and "hit on spot 1 of 1 (30 dB below)" in log and
          "FINE SPOT: skipped 30 dB above - the Hz value above band 4's dot would be at y 139" in log and
          amounts(r) == [1, 1], (ok, amounts(r), log[-900:]))
    let_go(r)

    # F4 round 44 replayed: cuts near the bottom line hit on spot 1 (AudioSuite 12 dB; insert 30 dB)
    for name, rig, gui, band, side in (
            ("AudioSuite -11.64 dB (12 dB)", rig_as4, {"gains": {1: 4.21, 3: -11.64}}, 3, "12 dB above"),
            ("AudioSuite -10.81 dB (12 dB)", rig_as4, {"gains": {1: 4.21, 3: -10.81}}, 3, "12 dB above"),
            ("AudioSuite -6.63 dB (12 dB)", rig_as4, {"gains": {1: 4.21, 3: -6.63}}, 3, "12 dB below"),
            ("insert -25.30 dB (30 dB)", rig4, {"gains": {3: -25.30}}, 3, "30 dB above"),
            ("insert -30.00 dB (30 dB)", rig4, {"gains": {3: -30.0}}, 3, "30 dB above"),
            ("AudioSuite +8.50 dB (12 dB, rev 20: v0.9 guessed below)", rig_as4, {"gains": {1: 4.21, 3: 8.5}}, 3,
             "12 dB above"),
            ("AudioSuite -8.50 dB (12 dB, rev 20: v0.9 guessed above)", rig_as4, {"gains": {1: 4.21, 3: -8.5}}, 3,
             "12 dB below"),
            ("insert +21.00 dB (30 dB, rev 20: v0.9 guessed below)", rig4, {"gains": {3: 21.0}}, 3, "30 dB above"),
            ("insert -21.50 dB (30 dB, rev 20: v0.9 guessed above)", rig4, {"gains": {3: -21.5}}, 3, "30 dB below")):
        r = rig(p, gui=gui, band=band)
        ok = aim_on(r, 2.0)
        f0 = hz(r, band)
        g0 = r.gui.bands[band]["Gain"]
        slow(r, 2)
        log = r.logtext()
        check("F4 %s: hit on spot 1 (%s), 2 px, Gain untouched, no undo" % (name, side), ok and
              "hit on spot 1 of " in log and "(%s) - band %d's Hz value" % (side, band) in log and
              abs(hz(r, band) / f0 - 1.00078 ** 2) < 1e-6 and
              r.gui.bands[band]["Gain"] == g0 and "UNDO" not in log, (ok, amounts(r), log[-800:]))
        let_go(r)

    # F5 the guess is wrong (box drawn below a boost): the test on spot 1 moves Gain (empty graph) -> ONE undo -> spot 2
    # (30 dB below) hits with the SAME click; Gain back exactly
    r = rig4(p, gui={"sides": {4: "below"}})
    aim_on(r)
    f0 = hz(r)
    slow(r, 1)
    r.run(2.0)
    log = r.logtext()
    check("F5 guess wrong: +1 (Gain moved) -1 (undo) +1 (spot 2 hit); Frequency +1 px; Gain back", amounts(r) ==
          [1, -1, 1] and abs(hz(r) / f0 - 1.00078) < 1e-6 and abs(r.gui.bands[4]["Gain"] - 8.09) < 1e-9 and
          r.app.aim.state == "on", (amounts(r), hz(r) / f0, r.gui.bands[4]["Gain"], r.app.aim.state))
    check("F5 log: spot 1 not the Hz value, undo back, aiming at spot 2, hit on spot 2", all(x in log for x in (
        "spot 1 of 4 (30 dB above) is not the Hz value - Band 4 Gain changed",
        "UNDO: ONE opposite scroll sent - everything is back",
        "FINE SPOT: spot 1 (30 dB above) Band 4 Gain moved, undone - aiming at spot 2 of 4 (30 dB below)",
        "FINE SPOT: hit on spot 2 of 4 (30 dB below)")), log[-1200:])
    slow(r, 2)
    check("F5 after the hit: 1 px per slow click, no more tests", amounts(r)[3:] == [1, 1] and
          abs(hz(r) / f0 - 1.00078 ** 3) < 1e-6, (amounts(r), hz(r) / f0))
    let_go(r)
    check("F5 let go: pointer back", tuple(r.gui.pointer) == HOME and r.app.aim is None, r.gui.pointer)
    # F6 the next hold on the same band: the remembered spot first -> hit on spot 1, no undo
    n0, m0 = len(r.gui.events), len(r.logtext())
    aim_on(r)
    slow(r, 1)
    log = r.logtext()[m0:]
    check("F6 memory: the next hold starts on the spot that hit (30 dB below), hit on spot 1, no undo",
          "Spot 1 of 4 (it hit last time); then 30 dB above" in log and
          "hit on spot 1 of 4 (30 dB below, it hit last time)" in log and amounts(r)[n0:] == [1] and "UNDO" not in log,
          (amounts(r)[n0:], log[-800:]))
    let_go(r)
    # F7 the band's Gain changed since: the memory is not used (guess first again -> hit on spot 2)
    r.gui.bands[4]["Gain"] = 8.5
    n0, m0 = len(r.gui.events), len(r.logtext())
    aim_on(r)
    slow(r, 1)
    r.run(2.0)
    log = r.logtext()[m0:]
    check("F7 Gain text changed: memory not used, guess first, hit on spot 2", "it hit last time" not in log and
          "hit on spot 2 of 4 (30 dB below)" in log and amounts(r)[n0:] == [1, -1, 1], (amounts(r)[n0:], log[-800:]))
    let_go(r)

    # F8 nothing moved on spot 1 (no empty-graph Gain): the click is kept, spot 2 hits with it - one click = 1 px
    # (rev 21: spot 1 = test + ONE wake scroll -20 that moves nothing too + the test again - then spot 2)
    r = rig4(p, gui={"sides": {4: "below"}, "empty_gain": False})
    aim_on(r)
    f0 = hz(r)
    slow(r, 1)
    r.run(2.5)
    log = r.logtext()
    check("F8 nothing moved -> wake scroll + test again moved nothing -> next spot, the same click tests it: +1 px, no "
          "undo", amounts(r) == [1, -20, 1, 1] and abs(hz(r) / f0 - 1.00078) < 1e-6 and "UNDO" not in log and
          "FINE SPOT: spot 1 (30 dB above) nothing moved, also after a 20 px wake scroll - aiming at spot 2 of 4" in log and
          "hit on spot 2 of 4" in log, (amounts(r), hz(r) / f0, log[-700:]))
    let_go(r)

    # F9 let go mid-hunt: (a) while a test waits for its check (it moved nothing) -> no next spot, pointer back;
    # (b) on the way to spot 2 -> pointer back at once
    r = rig4(p, gui={"sides": {4: "below"}, "empty_gain": False})
    aim_on(r)
    r.turn(2, 1)
    r.run(0.05)
    waiting = r.app.aim.inflight is not None
    r.hold(5, False)
    r.run(0.6)
    log = r.logtext()
    check("F9a let go during a test: the check runs, no next spot, pointer back (7 moves + 1), 'let go before ...'",
          waiting and amounts(r) == [1] and len(r.gui.moves) == 8 and tuple(r.gui.pointer) == HOME and
          r.app.aim is None and "let go before the Hz value was found (1 spot tested: 30 dB above: nothing moved)" in log,
          (waiting, amounts(r), len(r.gui.moves), log[-500:]))
    r = rig4(p, gui={"sides": {4: "below"}, "empty_gain": False})
    aim_on(r)
    r.turn(2, 1)
    r.until(lambda: r.app.aim is not None and r.app.aim.state in ("path", "hover"), 1.0)
    moving = r.app.aim is not None and r.app.aim.state in ("path", "hover") and r.app.aim.k == 1
    r.hold(5, False)
    r.run(0.6)
    check("F9b let go on the way to spot 2: pointer back at once, nothing more scrolled (rev 21: after spot 1's wake "
          "scroll + its second test)", moving and amounts(r) == [1, -20, 1]
          and tuple(r.gui.pointer) == HOME and r.app.aim is None, (moving, amounts(r), r.gui.pointer))

    # F10 FINE_SPOT_TESTS = 2: two tests, then "not found - 2 spots tested"
    old = settings(p, FINE_SPOT_TESTS=2)
    r = rig4(p, gui={"swallow": 99})
    aim_on(r)
    slow(r, 4)
    r.run(1.0)
    settings(p, **old)
    check("F10 FINE_SPOT_TESTS 2: 2 spots (rev 21: test, wake scroll, test each), stopped 'not found - 2 spots tested'",
          amounts(r) == [1, -20, 1] * 2 and
          r.app.aim.state == "stopped" and "Spot 1 of 2;" in r.logtext() and
          "the Hz value was not found - 2 spots tested" in r.logtext(), (amounts(r), r.app.aim.state))
    let_go(r)

    # F11 the hunt's undo does not put everything back: stopped (no next spot), the log says so
    r = rig4(p, gui={"sides": {4: "below"}})
    r.gui.event_hooks[2] = lambda gg: gg.bands[2].__setitem__("Gain", gg.bands[2]["Gain"] + 1.0)
    aim_on(r)
    slow(r, 1)
    r.run(1.0)
    log = r.logtext()
    check("F11 undo not all back: stopped, no next spot", amounts(r) == [1, -1] and r.app.aim.state == "stopped" and
          "NOT everything is back: Band 2 Gain" in log and "and the undo did not put everything back" in log,
          (amounts(r), r.app.aim.state, log[-600:]))
    let_go(r)
    check("F11 let go: pointer back", tuple(r.gui.pointer) == HOME, r.gui.pointer)

    # F12 the next spot is covered by another window: stopped before the pointer goes there
    g0 = Gui(FakeClock(), sides={4: "below"})
    cx, cy = g0.spot(4)
    r = rig4(p, gui={"sides": {4: "below"}, "cover": (cx - 3, cy - 3, cx + 3, cy + 3)})
    aim_on(r)
    slow(r, 1)
    r.run(1.0)
    check("F12 spot 2 covered: stopped after spot 1's undo, the pointer not moved on",
          amounts(r) == [1, -1] and r.app.aim.state == "stopped" and len(r.gui.moves) == 7 and
          "spot 2 (30 dB below): at the Hz value: another window is there" in r.logtext(),
          (amounts(r), r.app.aim.state, len(r.gui.moves), r.logtext()[-400:]))
    let_go(r)

    # F13 the f2 line (Terminal SD+): the plan, refusals, and the plan run on the app
    sd = p.terminal_sd
    r13 = sd("f2 +3 -3")
    want = ([(5.0, ("key", 4, True)), (1.5, ("dial", 1, "TURN", 1)), (0.5, ("dial", 1, "TURN", 1)),
             (0.5, ("dial", 1, "TURN", 1))] + [(0.5, ("dial", 1, "TURN", -1))] * 3 + [(4.0, ("key", 4, False))])
    check("F13 f2 +3 -3 = 5 s to click on Pro Tools, Fine key 5 down, 1.5 s, 3 clicks right + 3 left 0.5 s apart, let "
          "go 4 s after the last", isinstance(r13, tuple) and r13[1] == want and "Fine key 5 held" in r13[0] and
          r13[0].startswith("CLICK ON THE Pro-Q 4 WINDOW NOW, then hands off - in 5 s"), r13)
    r13b = sd("F2  -2")
    check("F13 f2 -2 (one group, capitals, spaces): 2 clicks left, then let go", isinstance(r13b, tuple) and
          [e for _, e in r13b[1]] == [("key", 4, True), ("dial", 1, "TURN", -1), ("dial", 1, "TURN", -1),
                                      ("key", 4, False)], r13b)
    bad = {"f2": "f2 +3 -3 = hold the Fine key", "f5 +1": "no knob 5", "f2 +0": "1 to 30 clicks",
           "f2 +31": "1 to 30 clicks", "f2 +3 -3 +1": "f2 +3 -3 = hold", "f0 +1": "no knob 0"}
    got = {k: sd(k) for k in bad}
    check("F13 bad f lines: a refusal text each (f2 alone is NOT the Fine test)", all(
        isinstance(got[k], str) and bad[k] in got[k] for k in bad), got)
    check("F13 f alone is still the Fine test (not a Terminal SD+ line)", sd("f") is None, sd("f"))
    old = settings(p, KEY_ACTIONS={1: "band 1", 2: "bands", 3: "on off", 4: "solo", 8: "mode"})
    nofine = sd("f2 +1")
    settings(p, **old)
    check("F13 no Fine key in KEY_ACTIONS: refused", isinstance(nofine, str) and "no key is \"fine\"" in nofine, nofine)
    r = rig4(p)
    f0 = hz(r)
    for wait_s, ev in r13[1]:
        r.run(wait_s)
        r.do(ev)
    r.run(0.3)
    check("F13 the plan run on the app: aimed, hit on spot 1, +3 -3 px, Frequency back, pointer home, Fine off",
          amounts(r) == [1, 1, 1, -1, -1, -1] and abs(hz(r) - f0) < 1e-6 and tuple(r.gui.pointer) == HOME and
          r.app.aim is None and "hit on spot 1 of 4" in r.logtext() and "FINE off: band 4 - 6 scrolls" in r.logtext(),
          (amounts(r), hz(r) - f0, r.logtext()[-500:]))
    old = settings(p, TERM_FINE_DELAY_S=0.02, TERM_FINE_AIM_S=0.02, TERM_FINE_END_S=0.02)
    inbox, said, quit_req = queue.Queue(), [], threading.Event()
    lines = ["f2 +1", "f2", "q"]
    p.terminal_keys(lambda: lines.pop(0), inbox, said.append, quit_req)
    settings(p, **old)
    evs = [inbox.get_nowait()[1:] for _ in range(inbox.qsize())]
    check("F13 Terminal keys: f2 +1 = Fine key down, one knob-2 click, key up; f2 refused (no Fine test started)",
          evs == [("cmd", "terminal sd"), ("key", 4, True), ("dial", 1, "TURN", 1), ("key", 4, False)] and   # rev 44
          any("hold the Fine key" in s for s in said) and quit_req.is_set(), (evs, said))
    check("F13 HELP and the docstring name the f2 line", "f2 +3 -3 (v0.9, Standard mode)" in p.HELP and
          "f2 +3 -3 / p1 = the Terminal SD+" in p.__doc__, p.__doc__[:1500])      # rev 44: + p1

    # F14 Slope (knob 4) during the hunt (AudioSuite: AX steps): the re-aim's box check uses the newest snapshot, so a
    # Slope change from before the hunt is no "change while the pointer moved"
    r = rig_as4(p, gui={"sides": {4: "below"}}, band=4)
    aim_on(r, 2.0)
    sl0 = r.gui.bands[4]["Slope"]
    r.turn(4, 3)
    r.run(1.5)
    f0 = hz(r)
    r.turn(2, 1)
    r.run(2.0)
    log = r.logtext()
    check("F14 Slope first, then the hunt: spot 2 hit, Slope kept, no stop", r.gui.bands[4]["Slope"] == sl0 + 0.5 and
          r.app.aim is not None and r.app.aim.state == "on" and "hit on spot 2 of" in log and
          "changed while the pointer moved" not in log and abs(hz(r) / f0 - 1.00078) < 1e-6,
          (r.gui.bands[4]["Slope"], r.app.aim and r.app.aim.state, log[-800:]))
    let_go(r, 0.5)

    # F15 the version and the docstring
    check("F15 v0.9.31 (rev 50)", p.VERSION == VERSION and "v0.9: FINE FINDS Hz;" in p.__doc__ and
          "v0.9.1: BOX;" in p.__doc__ and "v0.9.2: WAKE;" in p.__doc__ and "v0.9.3: READ RANGE;" in p.__doc__ and
          "v0.9.4: RANGE KEY;" in p.__doc__ and "v0.9.5: STOP;" in p.__doc__ and "v0.9.6: CUTS;" in p.__doc__ and
          "v0.9.7: KEYS;" in p.__doc__ and "v0.9.8: CALM;" in p.__doc__ and "v0.9.9: ALL CALM;" in p.__doc__ and
          "v0.9.10: GUIDE;" in p.__doc__ and "v0.9.11: WIDE GUIDE; v0.9.12: FabPL.app; v0.9.13: AX ASK; "
          "v0.9.14: BAND STRIP; v0.9.15: DARKER 1-8; v0.9.16: AX LATER; v0.9.17: STANDALONE; v0.9.18: DEV NAME; "
          "v0.9.19: EXPERT; v0.9.20: LICENSE; v0.9.21: BAND PICKER KEY; v0.9.22: NO SD+ RED, HIDE TIMER, NOTCH FINE, "
          "SETTINGS UPDATE; v0.9.23: OWN FOLDER; v0.9.24: HIDE TAKES TURNS; v0.9.25: PRESETS; v0.9.26: KEY 8 CALM, "
          "SD+ WRITE; v0.9.27: SOLO BAND, DYNAMICS BURST; v0.9.28: TESTED-WITH NOTE; v0.9.29: SETTINGS BACKUP, LONG TRACK NAMES; "
          "v0.9.30: TRACK SWITCH; v0.9.31: NUMPAD DIGITS." in p.__doc__ and   # rev 50
          "Before:  nothing to quit - SoundFlow may run beside it" in p.__doc__ and
          "OR open FabPL.app (v0.9.12): it starts the link, no Terminal." in p.__doc__ and
          "Top keys (both modes): Band Picker (the\nstrip's colour;" in p.__doc__ and
          "| Presets | On/Off (Standard) | Solo Band." in p.__doc__ and "key 3 empty (v0.9.27)" in p.__doc__ and
          "a BURST per report, more the faster you turn" in p.__doc__ and         # rev 46
          "it stops at the last / first band in use" in p.__doc__ and "Key 6 = Range." in p.__doc__ and
          "fabpl.py - Fabulous Plus Link" in p.__doc__ and "(v0.9.31, session 73)" in p.__doc__ and
          "sfs_fabpl" not in p.__doc__ and 'Send To "%s"' % PORT_NAME in p.__doc__, p.VERSION)


def unit_checks_v092(path):
    """Rev 21 (v0.9.2): Fine's WAKE SCROLL - a Pro-Q 4 that is asleep (after a pick in its range menu, round 50) drops
    every scroll under 13 px until a bigger one; a spot's 1 px test that moved nothing (no scroll of the hold has moved
    anything yet) gets ONE 20 px scroll (away from the nearer end of the range), read 0.25 s later: this band's
    Frequency moved = found: the same back, read, checked; nothing = the next spot; another parameter = undo, next spot.
    (Session 48 first built a pair - 20 px out, back 50 ms later, test again: on the Mac it did NOT wake Pro-Q 4.)"""
    p = load(path, "f92", "v0.5")

    def aim_on(r, max_s=1.5):
        r.hold(5, True)
        return r.until(lambda: r.app.aim is not None and r.app.aim.state == "on", max_s)

    def hz(r, b=4):
        r.gui.settle()
        return r.gui.bands[b]["Frequency"]

    def slow(r, n, k=2, gap=0.5, amount=1):
        for _ in range(n):
            r.turn(k, amount)
            r.run(gap)

    def amounts(r):
        return [e["amount"] for e in r.gui.events]

    def let_go(r, s=0.2):
        r.hold(5, False)
        r.run(s)

    def until_tick(r, cond, max_s=2.0):
        """1 ms at a time (r.until runs 10 ticks between looks)."""
        end = r.clock.t + max_s
        while r.clock.t < end and not cond():
            r.run(0.001)
        return cond()

    def in_gap(r):
        """The wake scroll is out, its read not yet done."""
        a = r.app.aim
        return a is not None and a.state == "wake" and a.wake is not None and a.wake["phase"] == "check"

    spec = importlib.util.spec_from_file_location("r48_for_f92", os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                                              "sfs_round48_test.py"))  # not the copy's folder
    r48 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r48)

    def lines(log, start):
        return [x.split("] ", 1)[1] for x in log.splitlines() if "] " in x and x.split("] ", 1)[1].startswith(start)]

    # W1 asleep, the guessed spot right (band 4 +8.09 dB, box above): test dropped -> ONE wake scroll (-20: band 4 lies
    # above the middle of the range, so down) on the same spot -> read: its Frequency moved -> +20 back -> read -> hit;
    # the waiting clicks go on at 1 px each
    r = rig4(p, gui={"asleep": True})
    aim_on(r)
    f0, g0 = hz(r), r.gui.bands[4]["Gain"]
    slow(r, 3)
    r.run(1.0)
    log = r.logtext()
    ev = r.gui.events
    check("WK1 asleep: test, wake -20, back +20 (found), then the 3 clicks (3 px); Pro-Q 4 awake",
          amounts(r)[:3] == [1, -20, 20] and all(1 <= a <= 8 for a in amounts(r)[3:]) and sum(amounts(r)[3:]) == 3 and
          not r.gui.asleep and r.app.aim.state == "on" and r.app.aim.wakes == 1 and r.app.aim.backs == 1,
          (amounts(r), r.gui.asleep, r.app.aim.state, log[-900:]))
    check("WK1 Frequency +3 px (the wake left nothing), Gain untouched", abs(hz(r) / f0 - 1.00078 ** 3) < 2e-6 and
          r.gui.bands[4]["Gain"] == g0, (hz(r) / f0, r.gui.bands[4]["Gain"]))
    check("WK1 test, wake and back on one spot, each FINE_SPOT_WAIT_S (0.25 s) after the one before", len(ev) >= 3 and
          ev[0]["at"] == ev[1]["at"] == ev[2]["at"] and abs(ev[1]["t"] - ev[0]["t"] - 0.25) < 0.003 and
          abs(ev[2]["t"] - ev[1]["t"] - 0.25) < 0.003, [(e["amount"], e["at"], e["t"]) for e in ev[:3]])
    check("WK1 log: the wake scroll, what it moved, back as before, hit 'by the wake scroll'", all(x in log for x in (
        "FINE SPOT: spot 1 of 4 (30 dB above): the 1 px test moved nothing - ONE wake scroll of -20 px there (Pro-Q 4 "
        "may be asleep: after a pick in its range menu it drops single scrolls under ~13 px)",
        "FINE SPOT: the wake scroll moved band 4's Frequency '1029.4 Hz' -> '1013.6 Hz' (-1.53 %) - Pro-Q 4 was asleep "
        "and this is the Hz value; the same back (+20 px)",
        "FINE SPOT: wake scroll back - band 4's Frequency '1029.4 Hz' (as before)",
        "FINE SPOT: hit on spot 1 of 4 (30 dB above) by the wake scroll (Pro-Q 4 was asleep) - band 4's Hz value")) and
          "UNDO" not in log, log[-1200:])
    hit1 = lines(log, "FINE SPOT: hit")
    let_go(r)
    log = r.logtext()
    off1 = lines(log, "FINE off")
    check("WK1 FINE off: (4 px) + 1 wake scroll of 20 px (1 scrolled back); pointer back",
          "(4 px) + 1 wake scroll of 20 px (1 scrolled back), Frequency '1029.4 Hz' -> " in log and
          tuple(r.gui.pointer) == HOME, (off1, r.gui.pointer))
    # W2 the round-48 runner still reads these lines (its HIT_RE / OFF_RE / AIM_RE)
    m_hit = r48.HIT_RE.match(hit1[0]) if hit1 else None
    m_off = r48.OFF_RE.match(off1[-1]) if off1 else None
    aims = lines(log, "FINE: aiming")
    check("WK2 the round-48 runner reads the hit (spot 1 of 4, '30 dB above', no memory), FINE off and the aim lines",
          m_hit is not None and m_hit.groups() == ("1", "4", "30 dB above", None) and m_off is not None and
          m_off.group(1) == "4" and m_off.group(2) == "1029.4 Hz" and p.number_of(m_off.group(3))[0] > 1029.4 and
          aims and r48.AIM_RE.match(aims[-1]) is not None, (hit1, off1, aims[-1:]))
    # W3 a new pick in the range menu (asleep again): the next hold starts on the remembered spot - its test dropped,
    # the wake scroll finds it: "hit on spot 1 ... it hit last time" (= what the runner's hold 2 needs); the click 1 px
    r.gui.asleep = True
    n0, m0 = len(r.gui.events), len(r.logtext())
    aim_on(r)
    slow(r, 1)
    r.run(1.0)
    log = r.logtext()[m0:]
    hit3 = lines(log, "FINE SPOT: hit")
    m3 = r48.HIT_RE.match(hit3[0]) if hit3 else None
    check("WK3 asleep again, remembered spot: test, wake, back = hit on spot 1 (it hit last time), then the click; the "
          "runner's HIT_RE reads spot 1 + 'it hit last time'", amounts(r)[n0:] == [1, -20, 20, 1] and m3 is not None and
          m3.group(1) == "1" and m3.group(4) == ", it hit last time" and "by the wake scroll" in hit3[0],
          (amounts(r)[n0:], hit3))
    let_go(r)

    # W4 awake Pro-Q 4 = no wake pair at all (the test hits)
    r = rig4(p)
    aim_on(r)
    slow(r, 3)
    log = r.logtext()
    check("WK4 awake: no pair - [1, 1, 1], no 'wake' in the log", amounts(r) == [1, 1, 1] and "wake" not in log.lower()
          and r.app.aim.wakes == 0, (amounts(r), log[-400:]))
    let_go(r)
    check("WK4 FINE off without a wake pair", "FINE off: band 4 - 3 scrolls (3 px), Frequency" in r.logtext(),
          r.logtext()[-300:])

    # W5 asleep + the wrong guess (box drawn below): spot 1's wake scroll lands on empty graph = the last hovered band's
    # Gain moves (and Pro-Q 4 wakes) -> ONE undo (+20) -> spot 2's test hits (no wake: awake); the click kept ONCE
    r = rig4(p, gui={"asleep": True, "sides": {4: "below"}})
    aim_on(r)
    f0, g0 = hz(r), r.gui.bands[4]["Gain"]
    slow(r, 1)
    r.run(2.5)
    log = r.logtext()
    check("WK5 asleep + wrong spot: [1, -20, 20, 1] - wake moves Gain, undo, spot 2's test hits; Gain back, +1 px",
          amounts(r) == [1, -20, 20, 1] and abs(hz(r) / f0 - 1.00078) < 1e-6 and
          abs(r.gui.bands[4]["Gain"] - g0) < 1e-9 and r.app.aim.state == "on" and
          "spot 1 of 4 (30 dB above) is not the Hz value - Band 4 Gain changed" in log and
          "FINE SPOT: spot 1 (30 dB above) Band 4 Gain moved by the wake scroll, undone - aiming at spot 2 of 4" in log and
          "FINE SPOT: hit on spot 2 of 4 (30 dB below) - band 4" in log, (amounts(r), r.gui.bands[4]["Gain"], log[-1000:]))
    let_go(r)
    # W5b awake: once a scroll of the hold moved something, a test that moves nothing gets NO wake scroll
    r = rig4(p, gui={"sides": {4: "below"}})
    r.gui.event_hooks[2] = lambda gg: setattr(gg, "swallow", 99)     # after spot 1's undo every scroll is lost
    aim_on(r)
    slow(r, 1)
    r.run(4.0)
    log = r.logtext()
    check("WK5b awake (spot 1's test moved Gain): spots 2-4 move nothing - no wake scroll, [1, -1, 1, 1, 1], not found",
          amounts(r) == [1, -1, 1, 1, 1] and "wake" not in log.lower() and r.app.aim.state == "stopped" and
          "the Hz value was not found - 4 spots tested" in log, (amounts(r), r.app.aim.state, log[-600:]))
    let_go(r)

    # W6 the way back leaves another parameter changed: stopped, the Undo arrow named, nothing more scrolled
    r = rig4(p, gui={"asleep": True})
    r.gui.event_hooks[3] = lambda gg: gg.bands[2].__setitem__("Gain", gg.bands[2]["Gain"] + 1.0)
    aim_on(r)
    slow(r, 3)
    r.run(0.5)
    log = r.logtext()
    check("WK6 the way back left Band 2 Gain changed: stopped after [1, -20, 20], Undo arrow named",
          amounts(r) == [1, -20, 20] and r.app.aim.state == "stopped" and "the wake scroll's way back did not put "
          "everything back: Band 2 Gain '+10.31 dB' (was '+9.31 dB') - use the Undo arrow" in log,
          (amounts(r), r.app.aim.state, log[-600:]))
    let_go(r)
    check("WK6 let go: pointer back, FINE off says STOPPED", tuple(r.gui.pointer) == HOME and
          "STOPPED: the wake scroll's way back" in r.logtext(), r.logtext()[-400:])

    # W7 the way back not quite exact: +0.03 % = within FINE_WAKE_BACK_PCT (goes on); +0.1 % = stopped
    r = rig4(p, gui={"asleep": True})
    r.gui.event_hooks[3] = lambda gg: gg.bands[4].__setitem__("Frequency", gg.bands[4]["Frequency"] * 1.0003)
    aim_on(r)
    slow(r, 1)
    r.run(1.0)
    log = r.logtext()
    check("WK7 back within 0.05 % (+0.029 %): found, the click goes on, the note says 'within 0.05 %'",
          amounts(r) == [1, -20, 20, 1] and r.app.aim.state == "on" and "wake scroll back - band 4's Frequency "
          "'1029.7 Hz' (+0.029 % - within 0.05 %)" in log and "by the wake scroll" in log, (amounts(r), log[-600:]))
    let_go(r)
    r = rig4(p, gui={"asleep": True})
    r.gui.event_hooks[3] = lambda gg: gg.bands[4].__setitem__("Frequency", gg.bands[4]["Frequency"] * 1.001)
    aim_on(r)
    slow(r, 2)
    r.run(0.5)
    log = r.logtext()
    check("WK7b back 0.1 % off: stopped after [1, -20, 20], 'Band 4 Frequency '1030.4 Hz' (was '1029.4 Hz')'",
          amounts(r) == [1, -20, 20] and r.app.aim.state == "stopped" and
          "Band 4 Frequency '1030.4 Hz' (was '1029.4 Hz')" in log, (amounts(r), r.app.aim.state, log[-600:]))
    let_go(r)
    # W7c the same 0.1 % arriving LATE (0.15 s after the way back): the read FINE_SPOT_WAIT_S later still sees it
    r = rig4(p, gui={"asleep": True})
    r.gui.event_hooks[3] = lambda gg: gg.queued.append((gg.clock() + 0.15, 4, 1.001))
    aim_on(r)
    slow(r, 2)
    r.run(0.5)
    check("WK7c a late 0.1 % after the way back: still stopped (the read waits)", amounts(r) == [1, -20, 20] and
          r.app.aim.state == "stopped", (amounts(r), r.app.aim.state, r.logtext()[-500:]))
    let_go(r)
    # W7d the wake scroll moved this band's Frequency much too far (0.5 % per px): stopped + ONE undo (as any scroll)
    r = rig4(p, gui={"asleep": True, "rate": 0.5})
    aim_on(r)
    slow(r, 2)
    r.run(0.5)
    log = r.logtext()
    check("WK7d the wake scroll moved the Frequency 9 %: stopped, ONE undo [1, -20, 20], not 'found'",
          amounts(r) == [1, -20, 20] and r.app.aim.state == "stopped" and "one scroll of -20 px moved band 4's "
          "Frequency" in log and "hit on spot" not in log, (amounts(r), r.app.aim.state, log[-600:]))
    let_go(r)

    # W8 the wake scroll goes away from the nearer end of the Frequency range: band 2 (210.88 Hz, AX 274 of 719) up;
    # band 4 (AX 416) down - also when the click goes down
    r = rig4(p, gui={"asleep": True}, band=2)
    aim_on(r)
    slow(r, 1)
    r.run(1.0)
    check("WK8 band 2 (below the middle): [1, 20, -20, 1] - up, back, then the click", amounts(r) == [1, 20, -20, 1] and
          "hit on spot 1 of" in r.logtext() and "ONE wake scroll of +20 px there" in r.logtext(),
          (amounts(r), r.logtext()[-600:]))
    let_go(r)
    r = rig4(p, gui={"asleep": True})
    aim_on(r)
    f0 = hz(r)
    slow(r, 1, amount=-1)
    r.run(1.0)
    check("WK8 band 4 clicked DOWN: [-1, -20, 20, -1] - the wake's way by the range, not by the click; Frequency -1 px",
          amounts(r) == [-1, -20, 20, -1] and abs(hz(r) * 1.00078 / f0 - 1.0) < 1e-6, (amounts(r), hz(r) / f0))
    let_go(r)

    # W9 let go while the wake scroll is out (before its read): the read, the way back, the read - then done (found =
    # remembered); pointer back
    r = rig4(p, gui={"asleep": True})
    aim_on(r)
    f0 = hz(r)
    r.turn(2, 1)
    gap = until_tick(r, lambda: in_gap(r))
    label = r.app.aim.label() if gap else ""
    r.hold(5, False)
    r.run(0.8)
    log = r.logtext()
    check("WK9 let go with the wake scroll out: [1, -20, 20], Frequency as before, pointer back, Fine done, the spot "
          "remembered; the strip said 'aiming'",
          gap and label == "aiming" and amounts(r) == [1, -20, 20] and abs(hz(r) / f0 - 1.0) < 1e-9 and
          tuple(r.gui.pointer) == HOME and r.app.aim is None and "hit on spot 1 of 4 (30 dB above) by the wake" in log and
          len(r.app.fine_spots) == 1, (gap, label, amounts(r), hz(r) / f0, log[-600:]))
    # W9b let go just before the wake scroll goes out (the tick after the test's read): nothing more is sent
    r = rig4(p, gui={"asleep": True})
    aim_on(r)
    r.turn(2, 1)
    out = until_tick(r, lambda: r.app.aim is not None and r.app.aim.state == "wake")
    r.hold(5, False)
    r.run(0.6)
    check("WK9b let go before the wake scroll went out: only the test [1], pointer back, Fine done, 'let go before ...'",
          out and amounts(r) == [1] and tuple(r.gui.pointer) == HOME and r.app.aim is None and
          "let go before the Hz value was found (1 spot tested: 30 dB above: nothing moved)" in r.logtext(),
          (out, amounts(r), r.logtext()[-400:]))

    # W10 the mouse taken while the wake scroll is out: the way back is NOT sent (you have the mouse); Undo arrow named
    r = rig4(p, gui={"asleep": True})
    aim_on(r)
    r.turn(2, 1)
    gap = until_tick(r, lambda: in_gap(r))
    r.gui.pointer = [r.gui.pointer[0] + 40.0, r.gui.pointer[1]]
    r.run(0.4)
    log = r.logtext()
    check("WK10 pointer moved with the wake scroll out: [1, -20] only, state taken, 'way back (+20 px) was NOT sent' + "
          "Undo arrow", gap and amounts(r) == [1, -20] and r.app.aim.state == "taken" and
          "the wake scroll's way back (+20 px) was NOT sent - the pointer moved" in log and
          "about 1.6 % off: use the Undo arrow" in log, (gap, amounts(r), r.app.aim.state, log[-500:]))
    let_go(r)

    # W11 the app quits with the wake scroll out: the way back is sent first
    r = rig4(p, gui={"asleep": True})
    aim_on(r)
    f0 = hz(r)
    r.turn(2, 1)
    gap = until_tick(r, lambda: in_gap(r))
    with contextlib.redirect_stdout(r.out):
        r.app.release_fine(r.clock.t)
    check("WK11 quit in the gap: [1, -20, 20], Frequency as before, pointer back", gap and amounts(r) == [1, -20, 20] and
          abs(hz(r) / f0 - 1.0) < 1e-9 and tuple(r.gui.pointer) == HOME, (gap, amounts(r), r.gui.pointer))

    # W12 FINE_WAKE_PX 0 = no pair (v0.9.1): F8's spot that moves nothing -> the next spot at once
    old = settings(p, FINE_WAKE_PX=0)
    r = rig4(p, gui={"sides": {4: "below"}, "empty_gain": False})
    aim_on(r)
    slow(r, 1)
    r.run(2.0)
    settings(p, **old)
    check("WK12 FINE_WAKE_PX 0: [1, 1] - no pair, spot 2 hits", amounts(r) == [1, 1] and
          "hit on spot 2 of 4" in r.logtext() and "wake" not in r.logtext().lower(), (amounts(r), r.logtext()[-500:]))
    let_go(r)

    # W13 the settings lines the docs quote did not move; the three new ones are lines 251-253
    rows = open(path, encoding="utf-8").read().split("\n")
    want = {79: "DB_RANGE_INSERT = 30", 80: "DB_RANGE_AUDIOSUITE = 12", 81: 'PORTS = "link"', 229: "BOX_FLIP_PT = ",
            231: "FINE_SPOT_PX = 1", 232: "FINE_SPOT_WAIT_S = 0.25", 234: "WINDOW_SIZE = ", 235: "SIZE_TOL = ",
            247: "BELL = 0", 248: "WATCH = (", 250: "GLOBAL_WATCH = (", 251: "FINE_WAKE_PX = 20",
            252: "FINE_WAKE_BACK_PCT = 0.05", 253: "#  ", 254: 'RANGE_PARAM = "Display Range"',
            255: "RANGE_KEY_CYCLE = (12, 30, 3)", 256: "RANGE_STEPS_MAX = 6", 257: "RANGE_READ_WAIT_S = 0.4",
            258: "CUT_FLOOR_DB = -22.0", 259: "#  ", 260: "HZ_SPOT_FLOOR_PT = 189.5",       # rev 25 (v0.9.6)
            261: "PARENT_LEVELS = 15", 36: 'KEY_ACTIONS = {1: "bands"', 37: 'KEY_TITLES = {1: "Band Picker"',  # rev 40
            41: "NEW_BAND_PAST_LAST = False", 58: 'KEY_ACTIONS_DYNAMICS = {1: "bands"',
            69: 'KEY_TITLES_DYNAMICS = {1: "Band Picker"',
            244: "DOT_Y = (150.0, 770.0)", 68: "AX_WAITING_MAX = 1"}
    got = {n: rows[n - 1][:40] for n in want}
    check("WK13 settings lines: 79-81, 229-235, 247-250 where the docs quote them; the wake scroll on 251-253; v0.9.3 "
          "RANGE_PARAM on 254; v0.9.4 RANGE_KEY_CYCLE / RANGE_STEPS_MAX / RANGE_READ_WAIT_S on 255-257; v0.9.6 "
          "CUT_FLOOR_DB 258, HZ_SPOT_FLOOR_PT 260, DOT_Y 244 (770)",
          all(rows[n - 1].startswith(w) for n, w in want.items()), got)

    # W14 test 51.1 replayed: asleep at 12 dB, the app guesses 30 (line 79): the two 30 dB spots move nothing (test
    # and wake scroll each - no Gain under them here; a big scroll that moves nothing leaves this fake asleep), spot 3
    # (12 dB above) is found by its wake scroll
    r = rig4(p, gui={"asleep": True, "wake_on": "moved", "db_range": 12.0, "gains": {1: 4.21, 2: 2.96},
                     "empty_gain": False}, band=4)
    aim_on(r)
    f0 = hz(r)
    slow(r, 3)
    r.run(3.0)
    log = r.logtext()
    check("WK14 test 51.1 replayed: [1, -20, 1, 1, -20, 1, 1, -20, 20, ...] - found on spot 3 (12 dB above) by the wake "
          "scroll, all 3 clicks = +3 px", amounts(r)[:9] == [1, -20, 1, 1, -20, 1, 1, -20, 20] and
          sum(amounts(r)[9:]) == 3 and abs(hz(r) / f0 - 1.00078 ** 3) < 2e-6 and r.app.aim.state == "on" and
          "FINE SPOT: spot 1 (30 dB above) nothing moved, also after a 20 px wake scroll - aiming at spot 2 of 4" in log
          and "hit on spot 3 of 4 (12 dB above) by the wake scroll" in log, (amounts(r), hz(r) / f0, log[-900:]))
    let_go(r)

    # W15 test 51.3 replayed: asleep, the right spot, but the wake scroll only wakes Pro-Q 4 (moves nothing itself) ->
    # the test once more on the same spot hits: "after the wake scroll"; the runner's HIT_RE still reads it
    r = rig4(p, gui={"asleep": True, "wake_on": "consumed"})
    aim_on(r)
    f0 = hz(r)
    slow(r, 3)
    r.run(1.0)
    log = r.logtext()
    hit15 = lines(log, "FINE SPOT: hit")
    m15 = r48.HIT_RE.match(hit15[0]) if hit15 else None
    check("WK15 test 51.3 replayed: [1, -20, 1, ...] - the wake moved nothing, the test again hits on spot 1 'after the "
          "wake scroll', 3 clicks = +3 px, nothing scrolled back", amounts(r)[:3] == [1, -20, 1] and
          sum(amounts(r)[2:]) == 3 and abs(hz(r) / f0 - 1.00078 ** 3) < 2e-6 and r.app.aim.backs == 0 and
          "FINE SPOT: the wake scroll moved nothing - the 1 px test once more on spot 1 (30 dB above)" in log and
          m15 is not None and m15.groups()[:3] == ("1", "4", "30 dB above") and
          "after the wake scroll (Pro-Q 4 was asleep)" in hit15[0], (amounts(r), hz(r) / f0, log[-900:]))
    let_go(r)

    # W16 test 51.4 replayed: asleep; on the value box even the wake scroll is dropped (spot 1 = the Hz value: test,
    # wake, test again - nothing); spot 2 (empty graph below the dot): test nothing, its wake scroll moves the last
    # hovered band's Gain = AWAKE -> ONE undo -> spot 1 ONCE MORE (no wake: awake) -> hit; the 3 clicks = +3 px
    r = rig4(p, gui={"asleep": True, "wake_on": "graph"})
    aim_on(r)
    f0, g0 = hz(r), r.gui.bands[4]["Gain"]
    slow(r, 3)
    r.run(3.0)
    log = r.logtext()
    check("WK16 test 51.4 replayed: [1, -20, 1, 1, -20, 20, 1, ...] - spot 2's wake moved Gain (undone), spot 1 once "
          "more = hit; +3 px, Gain back", amounts(r)[:7] == [1, -20, 1, 1, -20, 20, 1] and sum(amounts(r)[6:]) == 3 and
          abs(hz(r) / f0 - 1.00078 ** 3) < 2e-6 and abs(r.gui.bands[4]["Gain"] - g0) < 1e-9 and
          r.app.aim.state == "on" and "- aiming at spot 1 of 4 (30 dB above) once more (Pro-Q 4 is awake now)" in log and
          "FINE SPOT: hit on spot 1 of 4 (30 dB above) - band 4" in log and log.count("FINE: on band 4's Hz value") == 1,
          (amounts(r), hz(r) / f0, log[-1200:]))
    tried = list(r.app.aim.tried) if r.app.aim is not None else None
    let_go(r)
    check("WK16 the hold's spot list: spot 1 nothing (+ wake + test again), spot 2 Gain undone, spot 1 once more HIT",
          tried == ["30 dB above: nothing moved, also after a 20 px wake scroll",
                    "30 dB below: Band 4 Gain moved by the wake scroll, undone", "30 dB above: HIT"], tried)


def unit_checks_v093(path):
    """Rev 22 (v0.9.3): Fine aims with Pro-Q 4's READ "Display Range" (AX; '12 dB', session 47) - no guess: the read
    range's two box sides first, the other ranges last (user card 2026-12-13 "Yes - other range last"); the spot memory
    only when it hit at the range read now; a band past the read range = refused (Pro-Q 4 draws no dot there); an
    unreadable / odd text = v0.9.2's guess list. The fake Gui lists "Display Range" only with range_ax= (rev 22)."""
    p = load(path, "f93", "v0.5")
    W12 = {1: 4.21, 2: 2.96}          # WK14's gains: every REAL5 band inside a 12 dB view

    def aim_on(r, max_s=1.5):
        r.hold(5, True)
        return r.until(lambda: r.app.aim is not None and r.app.aim.state == "on", max_s)

    def hz(r, b=4):
        r.gui.settle()
        return r.gui.bands[b]["Frequency"]

    def slow(r, n, k=2, gap=0.5):
        for _ in range(n):
            r.turn(k, 1)
            r.run(gap)

    def amounts(r):
        return [e["amount"] for e in r.gui.events]

    def let_go(r, s=0.2):
        r.hold(5, False)
        r.run(s)

    def lines(log, start):
        return [x.split("] ", 1)[1] for x in log.splitlines() if "] " in x and x.split("] ", 1)[1].startswith(start)]

    spec = importlib.util.spec_from_file_location("r48_for_f93", os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                                              "sfs_round48_test.py"))  # not the copy's folder
    r48 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r48)

    # RR1 the read range = what is drawn (30 dB, line 79 = 30 too): spot 1 '30 dB above' hits; the note says where the
    # range came from; Display Range was read
    r = rig4(p, gui={"range_ax": "shown"})
    aim_on(r)
    f0 = hz(r)
    slow(r, 3)
    log = r.logtext()
    check("RR1 read '30 dB': [1, 1, 1] = spot 1 (30 dB above) hit, +3 px; Display Range read",
          amounts(r) == [1, 1, 1] and abs(hz(r) / f0 - 1.00078 ** 3) < 2e-6 and r.gui.range_reads > 0 and
          "FINE SPOT: hit on spot 1 of 4 (30 dB above) - band 4" in log, (amounts(r), r.gui.range_reads, log[-700:]))
    check("RR1 the note: 'range 30 dB read from Pro-Q 4 ('30 dB', its Display Range) - its spots first, the other "
          "ranges last'; spots 30 above / 30 below / 12 above / 12 below",
          "FINE SPOT: range 30 dB read from Pro-Q 4 ('30 dB', its Display Range) - its spots first, the other ranges "
          "last" in log and "Spot 1 of 4; then 30 dB below, 12 dB above, 12 dB below." in log, log[-900:])
    let_go(r)

    # RR2 round 48 run B (48.5) the dB view on 12, line 79 = 30 (v0.9.2 hit only on spot 3, test 51.2): read 12 -> spot
    # 1 '12 dB above' hits at once; the runner's AIM_RE / HIT_RE / HIT_RANGE read it; hold 2 = 'it hit last time'
    r = rig4(p, gui={"range_ax": "shown", "db_range": 12.0, "gains": W12})
    aim_on(r)
    f0 = hz(r)
    slow(r, 3)
    log = r.logtext()
    hits, aims = lines(log, "FINE SPOT: hit"), lines(log, "FINE: aiming")
    mh = r48.HIT_RE.match(hits[0]) if hits else None
    ma = r48.AIM_RE.match(aims[0]) if aims else None
    check("RR2 12 dB view, line 79 = 30: [1, 1, 1] - spot 1 (12 dB above) hit, no 30 dB spot tested, no wake",
          amounts(r) == [1, 1, 1] and abs(hz(r) / f0 - 1.00078 ** 3) < 2e-6 and "wake" not in log.lower() and
          "Spot 1 of 4; then 12 dB below, 30 dB above, 30 dB below." in log, (amounts(r), log[-800:]))
    check("RR2 the round-48 runner: AIM_RE range 12, HIT_RE spot 1 of 4 '12 dB above' (= HIT_RANGE 48.5's 12 dB)",
          ma is not None and ma.group(2) == "12" and mh is not None and mh.groups() == ("1", "4", "12 dB above", None)
          and mh.group(3).startswith("%d dB" % r48.HIT_RANGE["48.5"]), (aims[:1], hits[:1]))
    let_go(r)
    m0 = len(r.logtext())
    aim_on(r)
    slow(r, 1)
    hits = lines(r.logtext()[m0:], "FINE SPOT: hit")
    mh = r48.HIT_RE.match(hits[0]) if hits else None
    check("RR2 hold 2: hit on spot 1 'it hit last time' (the runner's hold-2 rule)", mh is not None and
          mh.group(1) == "1" and mh.group(4) == ", it hit last time", hits[:1])
    let_go(r)

    # RR3 test 51.1 with the read range (WK14 replayed): asleep at 12 dB, line 79 = 30 - v0.9.2 needed 9 scrolls and 2
    # spots of empty graph; v0.9.3: the test, ONE wake scroll and its way back on spot 1, then the clicks
    r = rig4(p, gui={"range_ax": "shown", "asleep": True, "wake_on": "moved", "db_range": 12.0, "gains": W12,
                     "empty_gain": False})
    aim_on(r)
    f0 = hz(r)
    slow(r, 3)
    r.run(1.0)
    log = r.logtext()
    check("RR3 test 51.1 read: [1, -20, 20, ...] - found on spot 1 (12 dB above) by the wake scroll, +3 px",
          amounts(r)[:3] == [1, -20, 20] and sum(amounts(r)[3:]) == 3 and abs(hz(r) / f0 - 1.00078 ** 3) < 2e-6 and
          r.app.aim.wakes == 1 and "hit on spot 1 of 4 (12 dB above) by the wake scroll" in log,
          (amounts(r), hz(r) / f0, log[-800:]))
    let_go(r)

    # RR4 a band past the read range: 12 dB view, band 1 at +18.25 dB (REAL5) = no dot drawn -> refused before the
    # pointer moves (v0.3's Fine for this hold), the way out named; nothing scrolled
    r = rig4(p, gui={"range_ax": "shown", "db_range": 12.0}, band=1)
    r.hold(5, True)
    r.run(0.8)
    log = r.logtext()
    ref = [x for x in lines(log, "FINE: not on the Hz value")]
    mr = r48.REFUSED_RE.match(ref[0]) if ref else None
    check("RR4 band 1 +18.25 dB in a 12 dB view: refused, v0.9.4 'press key 6 (Range) once for the 30 dB view'; no "
          "scroll, no move",
          ref and ref[0].startswith("FINE: not on the Hz value - band 1 is at +18.25 dB, past the 12 dB range Pro-Q 4 "
                                    "shows (its Display Range) - its dot is not drawn; press key 6 (Range) once for the "
                                    "30 dB view. This Fine hold works as in v0.3") and
          r.gui.events == [] and r.gui.moves == [] and r.app.fine_note == "past the range" and mr is not None,
          (ref, len(r.gui.events), len(r.gui.moves), r.app.fine_note))
    let_go(r)
    # RR4b +4.00 dB in a 3 dB view -> 'to 6 dB' (the next range that holds it); RR4c exactly +12.00 dB at 12 = aimed
    r = rig4(p, gui={"range_ax": "shown", "db_range": 3.0, "gains": {1: 1.0, 2: 0.5, 3: -1.0, 4: 4.0, 5: -0.5}})
    r.hold(5, True)
    r.run(0.8)
    check("RR4b band 4 +4.00 dB in a 3 dB view: refused, v0.9.4 'press key 6 (Range) once for the 12 dB view' (the "
          "key's cycle 12 -> 30 -> 3 has no 6 dB)",
          "band 4 is at +4.00 dB, past the 3 dB range Pro-Q 4 shows (its Display Range) - its dot is not drawn; press "
          "key 6 (Range) once for the 12 dB view." in r.logtext() and r.gui.events == [], r.logtext()[-500:])
    let_go(r)
    r = rig4(p, gui={"range_ax": "shown", "db_range": 12.0, "gains": {1: 4.21, 2: 2.96, 4: 12.0}})
    aim_on(r)
    slow(r, 1)
    check("RR4c band 4 exactly +12.00 dB in a 12 dB view: aimed (box below), spot 1 hit",
          amounts(r) == [1] and "hit on spot 1 of" in r.logtext() and "(12 dB below)" in r.logtext() and
          "past the" not in r.logtext(), (amounts(r), r.logtext()[-600:]))
    let_go(r)

    # RR5 the memory belongs to a range: hold 1 in the 30 dB view hits (memory 30 above, window 30); the view goes to
    # 12 dB; hold 2 starts on the READ 12 dB spot - not the memory, not the window's 30; hold 3 (still 12) = the memory
    r = rig4(p, gui={"range_ax": "shown", "gains": W12})
    aim_on(r)
    slow(r, 1)
    hit1 = lines(r.logtext(), "FINE SPOT: hit")
    let_go(r)
    r.gui.db_range = 12.0
    m0, n0 = len(r.logtext()), len(r.gui.events)
    aim_on(r)
    slow(r, 1)
    log2 = r.logtext()[m0:]
    hit2, aim2 = lines(log2, "FINE SPOT: hit"), lines(log2, "FINE: aiming")
    let_go(r)
    m1, n1 = len(r.logtext()), len(r.gui.events)
    aim_on(r)
    slow(r, 1)
    hit3 = lines(r.logtext()[m1:], "FINE SPOT: hit")
    check("RR5 hold 1 (30 dB view) hit on spot 1 (30 dB above)", hit1 and hit1[0].startswith(
        "FINE SPOT: hit on spot 1 of 4 (30 dB above) - "), hit1[:1])
    check("RR5 hold 2 (view now 12 dB): aims at 12 dB first - no memory, hit on spot 1 (12 dB above), one scroll",
          aim2 and "range 12 dB). Spot 1 of 4; then 12 dB below, 30 dB above, 30 dB below." in aim2[0] and
          "(it hit last time)" not in aim2[0] and hit2 and hit2[0].startswith("FINE SPOT: hit on spot 1 of 4 (12 dB "
                                                                               "above) - ") and
          amounts(r)[n0:n1] == [1], (aim2[:1], hit2[:1], amounts(r)[n0:n1]))
    check("RR5 hold 3 (still 12 dB): the memory - hit on spot 1 (12 dB above, it hit last time)",
          hit3 and hit3[0].startswith("FINE SPOT: hit on spot 1 of 4 (12 dB above, it hit last time) - "), hit3[:1])
    let_go(r)

    # RR6 the user's choice "other range last": the AX text says '12 dB' but the graph draws 30 (never seen - the safety
    # net): both 12 dB spots move nothing (test, wake scroll, test again each), then spot 3 (30 dB above) hits
    r = rig4(p, gui={"range_ax": "12 dB", "empty_gain": False})
    aim_on(r, 4.0)
    f0, g0 = hz(r), r.gui.bands[4]["Gain"]
    slow(r, 1)
    r.run(3.0)
    log = r.logtext()
    check("RR6 AX '12 dB' over a 30 dB graph: 12 above, 12 below tested, hit on spot 3 of 4 (30 dB above); +1 px, "
          "Gain untouched", "hit on spot 3 of 4 (30 dB above)" in log and "range 12 dB read from Pro-Q 4 ('12 dB'" in log
          and r.app.aim is not None and r.app.aim.state == "on" and abs(hz(r) / f0 - 1.00078) < 1e-6 and
          r.gui.bands[4]["Gain"] == g0 and r.app.aim.tried[:2] == [
              "12 dB above: nothing moved, also after a 20 px wake scroll",
              "12 dB below: nothing moved, also after a 20 px wake scroll"],
          (amounts(r), r.app.aim and r.app.aim.tried, log[-900:]))
    let_go(r)

    # RR7 unreadable / odd texts = v0.9.2's guess (line 79 = 30) on a 30 dB graph: spot 1 (30 dB above) hits, and the
    # note says why; "20 dB" (not a Pro-Q 4 range) and "12" (no unit) are NOT taken as a range
    for ax_text, shown in ((None, "nothing read"), ("error", "nothing read"), ("Auto", "'Auto'"), ("20 dB", "'20 dB'"),
                           ("12", "'12'")):
        r = rig4(p, gui={"range_ax": ax_text})
        aim_on(r)
        slow(r, 1)
        log = r.logtext()
        check("RR7 Display Range %r: the guess as in v0.9.2 - spot 1 (30 dB above) hit, note '%s'" % (ax_text, shown),
              amounts(r) == [1] and "FINE SPOT: hit on spot 1 of 4 (30 dB above) - " in log and
              "FINE SPOT: Pro-Q 4's Display Range cannot be read (%s) - the range is guessed as in v0.9.2 (line 79 = 30 "
              "dB)" % shown in log and (ax_text is None or r.gui.range_reads > 0),
              (amounts(r), r.gui.range_reads, log[-700:]))
        let_go(r)

    # RR8 line 79 = 12 but Pro-Q 4 shows 30 (band 1 +18.25): v0.9.2 said "past the insert window's 12 dB range (line
    # 79) - aiming as if ... 30"; read: no such line, 30 dB first, hit on spot 1
    old = settings(p, DB_RANGE_INSERT=12)
    r = rig4(p, gui={"range_ax": "shown"})
    aim_on(r)
    slow(r, 1)
    settings(p, **old)
    log = r.logtext()
    check("RR8 line 79 = 12, read 30: no widening line, spot 1 (30 dB above) hit",
          amounts(r) == [1] and "past the insert window's" not in log and
          "FINE SPOT: hit on spot 1 of 4 (30 dB above) - " in log, (amounts(r), log[-700:]))
    let_go(r)

    # RR9 AudioSuite: line 80 = 30 but the window shows 12 (read) - round 43's bands: spot 1 at 12 dB with the
    # AudioSuite shift (0 dB line y 370), 3 px
    old = settings(p, DB_RANGE_AUDIOSUITE=30)
    r = rig_as4(p, gui={"range_ax": "shown", "gains": {1: 4.21, 2: 2.96}, "freqs": {1: 211.39, 2: 1000.0}}, band=1)
    aim_on(r)
    dot = r.app.aim.dot if r.app.aim is not None else None
    f0 = hz(r, 1)
    slow(r, 3)
    settings(p, **old)
    log = r.logtext()
    want_y = AS_FRAME[1] + 370.0 - 213.0 / 12 * 4.21
    check("RR9 AudioSuite, line 80 = 30, read 12: dot y %.1f (shift kept), spot 1 (12 dB above) hit, +3 px" % want_y,
          dot is not None and abs(dot[1] - want_y) < 0.05 and "FINE SPOT: hit on spot 1 of 4 (12 dB above) - " in log
          and amounts(r) == [1, 1, 1] and abs(hz(r, 1) / f0 - 1.00078 ** 3) < 2e-6, (dot, want_y, amounts(r), log[-700:]))
    let_go(r)


def unit_checks_v094(path):
    """Rev 23 (v0.9.4): THE RANGE KEY (key 6, Standard mode; user card 2026-12-14 "Key 6") - each press = Pro-Q 4's
    Display Range to the next of RANGE_KEY_CYCLE (12 -> 30 -> 3 -> 12 dB) by AX steps on the AX thread, each read back
    (round 50.2); not while Fine has the pointer on the Hz value; the key shows the range read. A Fine hold refused
    because the band's dot is past the view = the whole strip says so (amber banner; user, test 52.3b: "the display
    strip should say that Fine is offline until the dot is visible") and names the key's presses; a press during that
    hold updates the banner. The fake Gui steps its Display Range (range_step=, rev 23)."""
    p = load(path, "f94", "v0.5")
    W12 = {1: 4.21, 2: 2.96}          # every REAL5 band inside a 12 dB view

    def aim_on(r, max_s=1.5):
        r.hold(5, True)
        return r.until(lambda: r.app.aim is not None and r.app.aim.state == "on", max_s)

    def keys(r):
        return r.app.looks(r.clock.t)[2]

    def banner(r):
        return r.app.looks(r.clock.t)[0]

    def acts(r):
        return [a for _, a, _ in r.gui.range_actions]

    def press(r, s=0.3):
        r.key(6)
        r.run(s)

    # RK1 the helpers and the settings
    got = [p.next_range(x) for x in (12, 30, 3, 6, None)]
    check("RK1 next_range: 12 -> 30 -> 3 -> 12; 6 / None -> 12", got == [30, 3, 12, 12, 12], got)
    got = [p.range_presses(*a) for a in ((12, 18.25), (3, 20.0), (3, 4.0), (30, 31.0), (12, 12.0))]
    check("RK1 range_presses: 12 +18.25 = (1, 30); 3 +20 = (2, 30); 3 +4 = (1, 12); 30 +31 = none; 12 +12 = (1, 30)",
          got == [(1, 30), (2, 30), (1, 12), (None, None), (1, 30)], got)
    got = [p.range_of(x) for x in ("30 dB", "3 dB", "20 dB", "Auto", "12", "")]
    check("RK1 range_of: '30 dB' 30, '3 dB' 3; '20 dB' / 'Auto' / '12' / '' None", got == [30, 3, None, None, None, None],
          got)
    got = (p.range_key_hint(12, 18.25), p.range_key_hint(3, 20.0))
    check("RK1 hint: 'press key 6 (Range) once for the 30 dB view' / 'twice' from 3 dB",
          got == ("press key 6 (Range) once for the 30 dB view", "press key 6 (Range) twice for the 30 dB view"), got)
    old = settings(p, KEY_ACTIONS={1: "band 1", 2: "bands", 3: "on off", 4: "solo", 5: "fine", 8: "mode"})
    got = p.range_key_hint(12, 18.25)
    settings(p, **old)
    check("RK1 no Range key: v0.9.3's text ('switch Pro-Q 4's range to 30 dB')", got == "switch Pro-Q 4's range to 30 dB",
          got)
    check("RK1 shipped settings pass; key 6 = range; cycle (12, 30, 3)", p.settings_problems() == [] and
          p.KEY_ACTIONS[6] == "range" and p.KEY_TITLES[6] == "Range" and p.RANGE_KEY_CYCLE == (12, 30, 3),
          p.settings_problems())
    for name, value, needle in (("RANGE_KEY_CYCLE", (12, 12), "RANGE_KEY_CYCLE"),
                                ("RANGE_KEY_CYCLE", (12, 20), "RANGE_KEY_CYCLE"),
                                ("RANGE_KEY_CYCLE", (), "RANGE_KEY_CYCLE"),
                                ("RANGE_KEY_CYCLE", [12, 30], "RANGE_KEY_CYCLE"),
                                ("RANGE_STEPS_MAX", 0, "RANGE_STEPS_MAX"),
                                ("RANGE_READ_WAIT_S", 5, "RANGE_READ_WAIT_S"),
                                ("KEY_ACTIONS", {5: "fine", 6: "range", 7: "range", 8: "mode"},
                                 "only one key can be \"range\"")):
        old = settings(p, **{name: value})
        got = p.settings_problems()
        settings(p, **old)
        check("RK1 settings catch %s %r" % (name, value), any(needle in x for x in got), got)

    # RK2 the key cycles 12 -> 30 -> 3 -> 12 by AX steps, read back; '...' while it switches; nothing else is sent
    r = rig4(p, gui={"range_ax": "shown", "db_range": 12.0, "gains": W12})
    r.run(1.2)
    k = keys(r)[5]
    check("RK2 key 6 = 'Range', shows the range read ('12 dB')", k == ("Range", "12 dB", "key"), k)
    m = r.mark()
    ev0, mv0 = len(r.gui.events), len(r.gui.moves)
    r.key(6)
    r.run(0.01)
    k_wait = keys(r)[5]
    r.run(0.3)
    log = r.logtext()
    check("RK2 press 1: '12 dB' -> '30 dB' by ONE AXIncrement; '...' on the key meanwhile, then '30 dB'",
          r.gui.db_range == 30.0 and acts(r) == ["AXIncrement"] and k_wait[1] == "..." and keys(r)[5][1] == "30 dB" and
          "KEY 6 Range: Pro-Q 4's Display Range '12 dB' -> '30 dB' (1 AX step," in log,
          (r.gui.db_range, acts(r), k_wait, keys(r)[5], log[-600:]))
    press(r)
    check("RK2 press 2: '30 dB' -> '3 dB' by 3 AXDecrements", r.gui.db_range == 3.0 and
          acts(r)[1:] == ["AXDecrement"] * 3 and "'30 dB' -> '3 dB' (3 AX steps" in r.logtext(), (r.gui.db_range, acts(r)))
    press(r)
    check("RK2 press 3: '3 dB' -> '12 dB' by 2 AXIncrements", r.gui.db_range == 12.0 and
          acts(r)[4:] == ["AXIncrement"] * 2 and "'3 dB' -> '12 dB' (2 AX steps" in r.logtext(), (r.gui.db_range, acts(r)))
    st = "\n".join(r.app.status_lines(r.clock.t))
    check("RK2 no HUI knob / switch message, no scroll, no pointer move; 3 presses in the status line; window event",
          r.knob_msgs(m) == [] and r.ports_pressed(m) == [] and len(r.gui.events) == ev0 and len(r.gui.moves) == mv0 and
          "Range key (v0.9.4): key 6; Pro-Q 4's Display Range last read '12 dB'; 3 press(es), 0 not switched" in st and
          any("Range: 30 dB" in str(e) for e in r.app.events),
          (r.knob_msgs(m), r.ports_pressed(m), st[-300:]))
    check("RK2 HELP lists key 6 Range", "6 Range" in p.HELP, p.HELP[-400:])

    # RK3 Fine on the Hz value: key 6 is ignored (the new view would move the dot away from the pointer)
    r = rig4(p, gui={"range_ax": "shown"})
    on = aim_on(r)
    press(r)
    check("RK3 Fine on the Hz value: key 6 ignored, nothing stepped",
          on and r.gui.db_range == 30.0 and acts(r) == [] and
          "KEY 6 Range ignored - let go of Fine first (Fine is on Pro-Q 4's Hz value)" in r.logtext(),
          (on, r.gui.db_range, acts(r), r.logtext()[-400:]))
    r.hold(5, False)
    r.run(0.3)

    # RK4 a Fine hold refused as past the range (test 52.3b): the amber banner + key 6 amber; key 6 DURING the hold =
    # 30 dB, the banner says the dot is drawn now; let go = no banner; hold again = Fine aims at the 30 dB view
    r = rig4(p, gui={"range_ax": "shown", "db_range": 12.0}, band=1)
    r.hold(5, True)
    r.run(0.8)
    b, k = banner(r), keys(r)[5]
    check("RK4 band 1 +18.25 dB at 12 dB: amber banner 'No Fine: band 1 dot not visible' / '... past the 12 dB view - "
          "press key 6 (Range) once for the 30 dB view.'; key 6 amber",
          b is not None and len(b) == 3 and b[2] == "fine" and b[0] == "No Fine: band 1 dot not visible" and
          b[1].endswith(" dB is past the 12 dB view - press key 6 (Range) once for the 30 dB view.") and
          k[2] == "busy" and r.gui.events == [] and r.gui.moves == [], (b, k))
    press(r)
    b = banner(r)
    check("RK4 key 6 during the refused hold: 30 dB; banner 'Band 1 dot visible now (30 dB view)'; the log says so",
          r.gui.db_range == 30.0 and
          b == ("Band 1 dot visible now (30 dB view)", "Let go of Fine and hold it again to fine-tune.", "fine") and
          "FINE: the view is 30 dB now - band 1's dot (+18.25 dB) is drawn now: let go of Fine and hold it again" in
          r.logtext(), (r.gui.db_range, b, r.logtext()[-500:]))
    r.hold(5, False)
    r.run(0.3)
    check("RK4 let go: no banner; key 6 '30 dB', normal", banner(r) is None and keys(r)[5] == ("Range", "30 dB", "key"),
          (banner(r), keys(r)[5]))
    n0 = len(r.logtext())
    r.hold(5, True)
    r.run(0.8)
    later = r.logtext()[n0:]
    check("RK4 hold again: Fine reads the 30 dB view and is not refused", "FINE SPOT: range 30 dB read from Pro-Q 4" in
          later and "past the" not in later and banner(r) is None, later[-600:])
    r.hold(5, False)
    r.run(0.3)
    # RK4b +20 dB in a 3 dB view = 'twice'; one press (12 dB) = still not drawn, 'once for the 30 dB view'
    r = rig4(p, gui={"range_ax": "shown", "db_range": 3.0, "gains": {4: 20.0}})
    r.hold(5, True)
    r.run(0.8)
    b1 = banner(r)
    press(r)
    b2 = banner(r)
    check("RK4b +20 dB at 3 dB: 'twice for the 30 dB view'; one press = 12 dB, 'once for the 30 dB view', log 'still not "
          "drawn'", b1 is not None and b1[1] == "+20.0 dB is past the 3 dB view - press key 6 (Range) twice for the 30 dB "
          "view." and r.gui.db_range == 12.0 and b2 is not None and b2[0] == "No Fine: band 4 dot not visible" and
          b2[1] == "+20.0 dB is past the 12 dB view - press key 6 (Range) once for the 30 dB view." and
          "is still not drawn; press key 6 (Range) once for the 30 dB view" in r.logtext(), (b1, b2, r.gui.db_range))
    r.hold(5, False)
    r.run(0.3)

    # RK5 the ways a press fails: refused, stuck, unreadable, not listed, RANGE_STEPS_MAX; reverse still gets there
    for step, why, want in (("refuse", "Pro Tools refused an AX step on it", ["AXIncrement"]),
                            ("stuck", "two AX steps in a row did not move it ('12 dB')", ["AXIncrement", "AXDecrement"])):
        r = rig4(p, gui={"range_ax": "shown", "db_range": 12.0, "gains": W12, "range_step": step})
        r.run(1.2)
        press(r, 1.0)
        check("RK5 %s: NOT switched - '%s'; steps %s; still 12 dB; counted; the key '12 dB'" % (step, why, want),
              r.gui.db_range == 12.0 and acts(r) == want and
              "KEY 6 Range: Pro-Q 4's Display Range NOT switched - %s (it read '12 dB')" % why in r.logtext() and
              r.app.counts["range keys failed"] == 1 and keys(r)[5][1] == "12 dB",
              (r.gui.db_range, acts(r), r.app.counts["range keys failed"], r.logtext()[-400:]))
    r = rig4(p, gui={"range_ax": "shown", "db_range": 12.0, "gains": W12, "range_step": "reverse"})
    r.run(1.2)
    press(r)
    check("RK5 reverse (AXIncrement goes down): the step away turns the direction - 30 dB after 3 steps",
          r.gui.db_range == 30.0 and acts(r) == ["AXIncrement", "AXDecrement", "AXDecrement"] and
          "'12 dB' -> '30 dB' (3 AX steps" in r.logtext(), (r.gui.db_range, acts(r)))
    r = rig4(p, gui={"range_ax": "error", "db_range": 12.0, "gains": W12})
    r.run(1.2)
    press(r)
    check("RK5 unreadable: NOT switched - it cannot be read (''); no step", acts(r) == [] and
          "NOT switched - it cannot be read ('')" in r.logtext(), r.logtext()[-300:])
    r = rig4(p, gui={"db_range": 12.0, "gains": W12})
    r.run(1.2)
    press(r)
    check("RK5 not listed: 'KEY 6 Range ignored - Pro-Q 4 lists no \"Display Range\"'",
          'KEY 6 Range ignored - Pro-Q 4 lists no "Display Range"' in r.logtext() and r.app.counts["range keys"] == 0,
          r.logtext()[-300:])
    old = settings(p, RANGE_STEPS_MAX=1)
    r = rig4(p, gui={"range_ax": "shown", "db_range": 30.0})
    r.run(1.2)
    press(r)
    settings(p, **old)
    check("RK5 RANGE_STEPS_MAX 1, 30 -> 3: NOT switched after 1 step (now '12 dB')", r.gui.db_range == 12.0 and
          acts(r) == ["AXDecrement"] and "NOT switched - it reads '12 dB', not 3 dB, after 1 AX steps (it read '30 dB', "
          "now '12 dB')" in r.logtext(), (acts(r), r.logtext()[-300:]))

    # RK6 Fine held at once after key 6: Fine's flush keeps the switch, Fine waits for it and aims at the new view
    r = rig4(p, gui={"range_ax": "shown", "db_range": 12.0, "gains": W12})
    r.run(1.2)
    r.key(6)
    on = aim_on(r)
    check("RK6 Fine at once after key 6: the switch goes out, Fine reads the new 30 dB view", on and
          r.gui.db_range == 30.0 and "FINE SPOT: range 30 dB read from Pro-Q 4" in r.logtext(),
          (on, r.gui.db_range, r.logtext()[-600:]))
    r.hold(5, False)
    r.run(0.3)

    # RK7 AudioSuite mode: the AudioSuite window's range
    r = rig_as4(p, gui={"range_ax": "shown", "gains": W12, "freqs": {1: 211.39, 2: 1000.0}}, band=1)
    r.run(1.2)
    press(r)
    check("RK7 AudioSuite mode: key 6 switches the AudioSuite window's range (12 -> 30)",
          r.gui.db_range == 30.0 and "'12 dB' -> '30 dB' (1 AX step" in r.logtext(), (r.gui.db_range, r.logtext()[-400:]))

    # RK8 a pick in Pro-Q 4's own menu shows on key 6 by the 1 s read
    r = rig4(p, gui={"range_ax": "shown", "db_range": 12.0, "gains": W12})
    r.run(1.2)
    r.gui.db_range = 3.0
    r.run(1.3)
    check("RK8 Pro-Q 4's own menu picked 3 dB: key 6 shows '3 dB' within ~1 s, the log has it",
          keys(r)[5][1] == "3 dB" and "Display Range 0 '3 dB'" in r.logtext(), (keys(r)[5], r.logtext()[-300:]))

    # RK9 the Fine banner is amber, the NOT READY banner stays red
    from PIL import Image, ImageDraw, ImageFont
    pics = p.Pics({"Image": Image, "ImageDraw": ImageDraw, "ImageFont": ImageFont})
    amber = pixel(pics.banner(("No Fine: band 1 dot not visible", "x", "fine")), (5, 5))
    red = pixel(pics.banner(("Not in Parameter mode", "Press Fab Q4")), (5, 5))
    check("RK9 banner colours: Fine = amber (COLOURS busy), NOT READY = red", near(amber, p.COLOURS["busy"]) and
          near(red, p.COLOURS["red"]), (amber, red))


def unit_checks_v095(path):
    """Rev 24 (v0.9.5): THE QUICK STOP - line 68 AX_WAITING_MAX 4 -> 1 (user after test 59: "the band moves a bit after
    I have stopped twisting ... If it stopped quicker after I let go I think the feel would be better"; the log: the
    last AudioSuite Gain click at 272.145 s, 4 more steps to 272.371 s = 1.7 dB). An AX knob (AudioSuite Gain /
    Frequency / Q / Slope, the Dynamics knobs) keeps at most 1 step waiting beside the one running: after the last
    report at most 2 steps follow, within 2 x 50 ms; a fast twist keeps Pro Tools' pace (~1 step per 50 ms report).
    The knob rows' slow / fast are no longer tied to line 68 (1 <= slow <= fast <= 20)."""
    p = load(path, "q95", "v0.5")

    def twist(p, cap):
        """A fast AudioSuite Gain twist: 2 clicks every 50 ms (the SD+'s report clock) for 0.6 s, then hands off.
        Returns (steps during, steps after the last report, last step - last report in s, Gain units moved)."""
        old = settings(p, AX_WAITING_MAX=cap)
        r = rig_as(p, order=("as", "ins", "edit"))
        r.run(1.0)
        g0, n0 = r.sim.band(2, "AS")["gain"], len(r.axw.steps)
        t_last = None
        for _ in range(12):
            t_last = r.clock.t
            r.turn(1, 2)
            r.run(0.05)
        r.run(0.8)
        settings(p, **old)
        times = [t for (tr, n, a), t in zip(r.axw.steps[n0:], r.axw.times[n0:]) if tr == "AS" and n.endswith("Gain")]
        tail = [t for t in times if t > t_last + 1e-6]
        return (len(times) - len(tail), len(tail), (max(tail) - t_last) if tail else 0.0,
                r.sim.band(2, "AS")["gain"] - g0, r.app.suite is not None)

    # QS1 the shipped line 68 = 1: the fast twist keeps the pace, the tail is at most 2 steps within ~0.1 s
    during, tail, late, moved, suite = twist(p, p.AX_WAITING_MAX)
    check("QS1 line 68 = 1 (shipped): AudioSuite fast twist 0.6 s = 8-13 steps (the fake's pace; QS2: the same as "
          "with 4), after the last report <= 2 steps within 0.11 s", suite and p.AX_WAITING_MAX == 1 and
          8 <= during <= 13 and tail <= 2 and
          late <= 0.11 and moved == 5 * (during + tail), (during, tail, round(late, 3), moved))
    # QS2 the old line 68 = 4 (test 59's feel): the same twist runs on 4-5 steps, ~0.2 s and more after the last report
    during4, tail4, late4, moved4, _ = twist(p, 4)
    check("QS2 old line 68 = 4 (test 59): the same twist runs on >= 4 steps, >= 0.19 s after the last report (the "
          "run-on v0.9.5 removes)", tail4 >= 4 and late4 >= 0.19 and abs(during4 - during) <= 1,
          (during4, tail4, round(late4, 3), moved4))
    # QS3 settings: the shipped rows (fast 4) pass with line 68 = 1; line 68 and the rows are checked on their own
    check("QS3 shipped settings pass with line 68 = 1 and rows fast 4", p.settings_problems() == [] and
          p.KNOB_AS_GAIN[2] == 4 and p.KNOB_ATTACK[2] == 4, p.settings_problems())
    for name, value, needle in (("AX_WAITING_MAX", 0, "AX_WAITING_MAX"), ("AX_WAITING_MAX", 21, "AX_WAITING_MAX"),
                                ("AX_WAITING_MAX", 1.5, "AX_WAITING_MAX"),
                                ("KNOB_AS_GAIN", ("Gain", 5, 4, False), "Gain: slow and fast"),
                                ("KNOB_RELEASE", ("Release", 1, 21, False), "Release: slow and fast")):
        old = settings(p, **{name: value})
        got = p.settings_problems()
        settings(p, **old)
        check("QS3 settings catch %s %r" % (name, value), any(needle in x for x in got), got)
    old = settings(p, AX_WAITING_MAX=2, KNOB_AS_GAIN=("Gain", 1, 8, False))
    got = p.settings_problems()
    settings(p, **old)
    check("QS3 line 68 = 2 with a row fast 8 passes (no longer tied)", got == [], got)


def unit_checks_v096(path):
    """Rev 25 (v0.9.6): DEEP CUTS - the user (session 54): "Make the rule simple. Finetuning is available as long as the
    ball is visible (-22dB)". A cut's dot is drawn below the view's -range line down to the graph's bottom
    (CUT_FLOOR_DB line 258 in the 12 dB view, the other views in proportion); boosts keep v0.9.3's rule. A deep cut's
    value box stops: its Hz value never lower than HZ_SPOT_FLOOR_PT (line 260) under the 0 dB line (screenshots
    2026-12-14: -22.07 dB in the 12 dB AudioSuite view, box Hz row 189.5 pt under the 0 dB line with and without the band
    panel). The fake Gui draws dots down to FLOOR_PT and stops the box at BOX_FLOOR_TOP (rev 25)."""
    p = load(path, "dc6", "v0.5")
    W12 = {1: 4.21, 2: 2.96}          # every other REAL5 band inside a 12 dB view

    def aim_on(r, max_s=1.5):
        r.hold(5, True)
        return r.until(lambda: r.app.aim is not None and r.app.aim.state == "on", max_s)

    def hz(r, b=4):
        r.gui.settle()
        return r.gui.bands[b]["Frequency"]

    def slow(r, n, k=2, gap=0.5):
        for _ in range(n):
            r.turn(k, 1)
            r.run(gap)

    def amounts(r):
        return [e["amount"] for e in r.gui.events]

    def let_go(r, s=0.3):
        r.hold(5, False)
        r.run(s)

    def banner(r):
        return r.app.looks(r.clock.t)[0]

    def first_spot(r):
        a = r.app.aim
        return a.spots[0] if a is not None and a.spots else None

    # DC1 the helpers and the settings
    table = ((-22.0, 12, True), (-22.1, 12, False), (-12.06, 12, True), (12.0, 12, True), (12.1, 12, False),
             (-5.5, 3, True), (-5.6, 3, False), (-11.0, 6, True), (-11.1, 6, False), (-30.0, 30, True), (0.0, 3, True))
    got = [(db, rng, p.drawn(db, rng)) for db, rng, _ in table]
    check("DC1 drawn(): 12 dB view cuts to -22.0 (not -22.1), boosts to +12.0 (not +12.1); 3 dB -5.5; 6 dB -11; 30 dB "
          "every cut", got == list(table), [g for g, w in zip(got, table) if g != w])
    got = [p.range_presses(*a) for a in ((12, -25.0), (3, -8.0), (3, -25.0), (3, -15.0), (12, 18.25))]
    check("DC1 range_presses signed: 12 -25 = (1, 30); 3 -8 = (1, 12); 3 -25 = (2, 30); 3 -15 = (1, 12) (|gain| said "
          "twice); 12 +18.25 = (1, 30)", got == [(1, 30), (1, 12), (2, 30), (1, 12), (1, 30)], got)
    got = p.range_key_hint(3, -15.0)
    check("DC1 hint 3 dB -15: 'press key 6 (Range) once for the 12 dB view'",
          got == "press key 6 (Range) once for the 12 dB view", got)
    old = settings(p, KEY_ACTIONS={1: "band 1", 2: "bands", 3: "on off", 4: "solo", 5: "fine", 8: "mode"})
    got = (p.range_key_hint(3, -8.0), p.range_key_hint(12, -25.0))
    settings(p, **old)
    check("DC1 no Range key: 3 dB -8 = 'switch Pro-Q 4's range to 6 dB' (a 6 dB view draws it); 12 dB -25 = '30 dB'",
          got == ("switch Pro-Q 4's range to 6 dB", "switch Pro-Q 4's range to 30 dB"), got)
    check("DC1 shipped: CUT_FLOOR_DB -22.0, HZ_SPOT_FLOOR_PT 189.5, DOT_Y bottom 770; settings pass",
          p.CUT_FLOOR_DB == -22.0 and p.HZ_SPOT_FLOOR_PT == 189.5 and p.DOT_Y == (150.0, 770.0) and
          p.settings_problems() == [], p.settings_problems())
    check("DC1 the box floor = v0.9.1's cut flip line + the below box's Hz offset, within 1 pt (the same Pro-Q 4 rule)",
          abs(p.HZ_SPOT_FLOOR_PT - (p.BOX_FLIP_PT[1] + p.HZ_SPOT_BELOW[1])) < 1.0, p.HZ_SPOT_FLOOR_PT)
    for name, value in (("CUT_FLOOR_DB", -11.0), ("CUT_FLOOR_DB", -23.0), ("CUT_FLOOR_DB", True), ("CUT_FLOOR_DB", "x"),
                        ("HZ_SPOT_FLOOR_PT", 50.0), ("HZ_SPOT_FLOOR_PT", 400.0), ("HZ_SPOT_FLOOR_PT", "x")):
        old = settings(p, **{name: value})
        got = p.settings_problems()
        settings(p, **old)
        check("DC1 settings catch %s %r" % (name, value), any(name in x for x in got), got)
    old = settings(p, CUT_FLOOR_DB=-22.4)
    got = p.settings_problems()
    settings(p, **old)
    check("DC1 CUT_FLOOR_DB -22.4 passes (the graph's bottom, line 244, is -22.45)", got == [], got)

    # DC2 insert window, 12 dB view, band 4 at -20 dB (v0.9.5: refused): aimed, the box stopped - Hz value at the 0 dB
    # line + 189.5 (561.0), not dot - 62 (664.5); spot 1 hits, 3 clicks = 3 px
    r = rig4(p, gui={"range_ax": "shown", "db_range": 12.0, "gains": {**W12, 4: -20.0}})
    on = aim_on(r)
    sp = first_spot(r)
    f0 = hz(r)
    slow(r, 3)
    log = r.logtext()
    check("DC2 insert -20 dB at 12 dB: aimed on '12 dB above', dot y 726.5, Hz value y 561.0 (the box stops); [1, 1, 1] "
          "= spot 1 hit, +3 px; no refusal",
          on and sp is not None and sp["label"] == "12 dB above" and abs(sp["dot"][1] - 726.5) < 0.01 and
          abs(sp["spot"][1] - 561.0) < 0.01 and amounts(r) == [1, 1, 1] and abs(hz(r) / f0 - 1.00078 ** 3) < 2e-6 and
          "hit on spot 1 of" in log and "past the" not in log and banner(r) is None,
          (on, sp, amounts(r), log[-700:]))
    let_go(r)

    # DC3 the user's AudioSuite session (test 60's log, band 2 at 1960.1 Hz, 12 dB view): every gain v0.9.5 refused is
    # aimed now and spot 1 hits; above -14.17 dB the box still follows the dot (Hz value = dot - 62), below it stops
    for g in (-12.06, -13.31, -14.14, -14.98, -15.40):
        r = rig_as4(p, gui={"range_ax": "shown", "widen": False, "gains": {1: 4.21, 2: g}, "freqs": {2: 1960.1}},
                    band=2)
        on = aim_on(r)
        sp = first_spot(r)
        f0 = hz(r, 2)
        slow(r, 1)
        dot_y = 370.0 + 213.0 / 12.0 * -g
        want = min(dot_y - 62.0, 559.5)
        log = r.logtext()
        check("DC3 AudioSuite band 2 %+.2f dB at 12 dB: aimed, spot 1 '12 dB above' hits; Hz value y %.1f (%s)" % (
                  g, want, "box stopped" if want == 559.5 else "dot - 62"),
              on and sp is not None and sp["label"] == "12 dB above" and abs(sp["spot"][1] - want) < 0.01 and
              amounts(r) == [1] and abs(hz(r, 2) / f0 - 1.00078) < 2e-6 and "past the" not in log,
              (on, sp, amounts(r), log[-600:]))
        let_go(r)

    # DC4 the floor in the 12 dB view: -22.00 aimed (dot y 762.0, box stopped); -22.10 refused before the pointer moves,
    # the banner names key 6; key 6 during the hold = 30 dB, 'visible now'; hold again = aimed in the 30 dB view
    r = rig4(p, gui={"range_ax": "shown", "db_range": 12.0, "gains": {**W12, 4: -22.0}})
    on = aim_on(r)
    sp = first_spot(r)
    slow(r, 1)
    check("DC4 -22.00 dB at 12 dB: aimed (dot y 762.0, Hz value 561.0), spot 1 hits",
          on and sp is not None and abs(sp["dot"][1] - 762.0) < 0.01 and abs(sp["spot"][1] - 561.0) < 0.01 and
          amounts(r) == [1] and "hit on spot 1 of" in r.logtext(), (on, sp, amounts(r), r.logtext()[-500:]))
    let_go(r)
    r = rig4(p, gui={"range_ax": "shown", "db_range": 12.0, "gains": {**W12, 4: -22.1}})
    r.hold(5, True)
    r.run(0.8)
    b = banner(r)
    check("DC4 -22.10 dB at 12 dB: refused ('past the 12 dB range ... press key 6 (Range) once for the 30 dB view'), no "
          "move, no scroll; banner 'No Fine: band 4 dot not visible' / '-22.1 dB is past the 12 dB view - press key 6 "
          "(Range) once for the 30 dB view.'",
          "band 4 is at -22.10 dB, past the 12 dB range Pro-Q 4 shows (its Display Range) - its dot is not drawn; press "
          "key 6 (Range) once for the 30 dB view." in r.logtext() and r.gui.events == [] and r.gui.moves == [] and
          b == ("No Fine: band 4 dot not visible", "-22.1 dB is past the 12 dB view - press key 6 (Range) once for the "
                "30 dB view.", "fine"), (b, r.logtext()[-500:]))
    r.key(6)
    r.run(0.3)
    b = banner(r)
    check("DC4 key 6 in the refused hold: 30 dB; banner 'Band 4 dot visible now (30 dB view)'",
          r.gui.db_range == 30.0 and b is not None and b[0] == "Band 4 dot visible now (30 dB view)" and
          "band 4's dot (-22.10 dB) is drawn now" in r.logtext(), (r.gui.db_range, b))
    let_go(r)
    n0 = len(r.logtext())
    on = aim_on(r)
    slow(r, 1)
    later = r.logtext()[n0:]
    check("DC4 hold again: aimed in the 30 dB view (box below), spot 1 hits", on and "hit on spot 1 of" in later and
          "(30 dB below)" in later and "past the" not in later, later[-600:])
    let_go(r)

    # DC5 the 3 dB view: a cut is drawn to -5.5 dB (-5.0 aimed, box stopped); -6.0 refused = 'once for the 12 dB view';
    # a boost keeps v0.9.3's rule (+3.5 refused)
    r = rig4(p, gui={"range_ax": "shown", "db_range": 3.0, "gains": {**W12, 4: -5.0}})
    on = aim_on(r)
    sp = first_spot(r)
    slow(r, 1)
    check("DC5 -5.00 dB at 3 dB: aimed on '3 dB above' (dot 355 pt under 0 dB, Hz value 561.0), spot 1 hits",
          on and sp is not None and sp["label"] == "3 dB above" and abs(sp["spot"][1] - 561.0) < 0.01 and
          amounts(r) == [1] and "hit on spot 1 of" in r.logtext(), (on, sp, amounts(r), r.logtext()[-500:]))
    let_go(r)
    for g, want in ((-6.0, "band 4 is at -6.00 dB, past the 3 dB range"),
                    (3.5, "band 4 is at +3.50 dB, past the 3 dB range")):
        r = rig4(p, gui={"range_ax": "shown", "db_range": 3.0, "gains": {**W12, 4: g}})
        r.hold(5, True)
        r.run(0.8)
        check("DC5 %+.1f dB at 3 dB: refused, 'press key 6 (Range) once for the 12 dB view'; no move" % g,
              want in r.logtext() and "press key 6 (Range) once for the 12 dB view." in r.logtext() and
              r.gui.moves == [], r.logtext()[-500:])
        let_go(r)

    # DC6 -15 dB in the 3 dB view: the hint counts the cut floor ('once for the 12 dB view', |gain| said twice / 30);
    # key 6 = 12 dB -> 'visible now' (|gain| said not drawn); hold again = aimed in the 12 dB view, box stopped
    r = rig4(p, gui={"range_ax": "shown", "db_range": 3.0, "gains": {**W12, 4: -15.0}})
    r.hold(5, True)
    r.run(0.8)
    b1 = banner(r)
    r.key(6)
    r.run(0.3)
    b2 = banner(r)
    check("DC6 -15 dB at 3 dB: banner '... once for the 12 dB view.'; key 6 = 12 dB, 'Band 4 dot visible now (12 dB "
          "view)', log 'drawn now'",
          b1 is not None and b1[1] == "-15.0 dB is past the 3 dB view - press key 6 (Range) once for the 12 dB view." and
          r.gui.db_range == 12.0 and b2 is not None and b2[0] == "Band 4 dot visible now (12 dB view)" and
          "FINE: the view is 12 dB now - band 4's dot (-15.00 dB) is drawn now" in r.logtext(), (b1, b2, r.gui.db_range))
    let_go(r)
    n0 = len(r.logtext())
    on = aim_on(r)
    sp = first_spot(r)
    slow(r, 1)
    later = r.logtext()[n0:]
    check("DC6 hold again: aimed on '12 dB above', Hz value 561.0, spot 1 hits", on and sp is not None and
          sp["label"] == "12 dB above" and abs(sp["spot"][1] - 561.0) < 0.01 and "hit on spot 1 of" in later,
          (on, sp, later[-500:]))
    let_go(r)

    # DC7 AudioSuite -20 dB (the screenshots' window): the box floor keeps the AudioSuite shift - Hz value y 559.5 =
    # 370.0 + 189.5 (measured 559.5 in "With info pane"); dot y 725.0
    r = rig_as4(p, gui={"range_ax": "shown", "widen": False, "gains": {**W12, 4: -20.0}}, band=4)
    on = aim_on(r)
    sp = first_spot(r)
    slow(r, 1)
    check("DC7 AudioSuite -20 dB at 12 dB: dot y 725.0, Hz value y 559.5 (the AudioSuite 0 dB line 370.0 + 189.5), hit",
          on and sp is not None and abs(sp["dot"][1] - 725.0) < 0.01 and abs(sp["spot"][1] - 559.5) < 0.01 and
          amounts(r) == [1] and "hit on spot 1 of" in r.logtext(), (on, sp, amounts(r), r.logtext()[-500:]))
    let_go(r)

    # DC8 the fake follows the screenshots: a -20 dB box's Hz row middle at the 0 dB line + 189.5; a -22.07 dB dot is
    # drawn (hover), a -22.2 dB dot is not
    g = Gui(lambda: 0.0, db_range=12.0, gains={4: -20.0})
    mid = g.spot(4)[1] - g.frame[1] - g.y0
    rows = [g.box_row(4, (g.dot(4)[0] - 6.0, g.y0 + y)) for y in (182.0, 189.5, 197.0, 199.0)]
    g2 = Gui(lambda: 0.0, db_range=12.0, gains={4: -22.07})
    g3 = Gui(lambda: 0.0, db_range=12.0, gains={4: -22.2})
    check("DC8 fake: -20 dB box Hz row 181-198 under 0 dB (middle 189.5), dB row below; -22.07 dB dot drawn, -22.2 not",
          abs(mid - 189.5) < 0.01 and rows == ["hz", "hz", "hz", "db"] and g2.near_dot(g2.dot(4)) == 4 and
          g3.near_dot(g3.dot(4)) is None, (mid, rows))


def unit_checks_v097(path):
    """Rev 26 (v0.9.7): THE KEYS - "No Pro-Q 4 in front" (CALM_HEADS) is drawn calm: the strip dark (COLOURS field),
    key 8 (Mode, or the old layout's Fab Q4) and the Range key not red / amber - every other NOT READY state stays red;
    the Band 1 key ADDS an unused band 1 (as the Bands picker) and goes there; the picker's keys and fields carry the
    band's Pro-Q 4 colour (BAND_COLOURS, the user's screenshot 2026-12-14): in use = filled (ink() picks black / white
    text), the current band = a white frame, unused = dark with a ring of its colour."""
    p = load(path, "kc7", "v0.5")
    from PIL import Image, ImageDraw, ImageFont
    pics = p.Pics({"Image": Image, "ImageDraw": ImageDraw, "ImageFont": ImageFont})

    def looks(r):
        return r.app.looks(r.clock.t)

    # KC1 the colour helpers and the measured table
    got = [p.band_colour(n) for n in (1, 4, 8, 9, 24)]
    check("KC1 band_colour: 1 #4ce046, 4 #f72c33, 8 #09ffb0, 9 #6cb565, 24 #6ea793",
          got == [(0x4c, 0xe0, 0x46), (0xf7, 0x2c, 0x33), (0x09, 0xff, 0xb0), (0x6c, 0xb5, 0x65), (0x6e, 0xa7, 0x93)],
          got)
    check("KC1 band_colour: no band 0 / 25 / None", [p.band_colour(n) for n in (0, 25, None)] == [None] * 3)
    check("KC1 BAND_COLOURS: 24 '#rrggbb' texts", len(p.BAND_COLOURS) == 24 and
          all(re.match(r"#[0-9a-f]{6}$", c) for c in p.BAND_COLOURS), p.BAND_COLOURS)
    check("KC1 rev 27: ink() is gone (v0.9.8 draws every picker key dark)", not hasattr(p, "ink"))

    # KC2 no Pro-Q 4 window in front (U19's state): still NOT READY, but calm - the strip dark, key 8 'Standard' not red,
    # the Range key not amber; the picture: dark background, no red
    r = Rig(p, front=None)
    r.run(3.0)
    banner, _, keys = looks(r)
    check("KC2 no Pro-Q 4 in front: status red (nothing works), banner marked calm, key 8 ('Standard', '', 'key') "
          "(rev 33), key 6 'key'", r.status()[:2] == ("red", "No Pro-Q 4 in front") and
          banner == ("No Pro-Q 4 in front", "Bring a Pro-Q 4 window to the front", "calm") and
          keys[7][:3] == ("Standard", "", "key") and keys[5][2] == "key", (r.status(), banner, keys[5], keys[7]))
    px = pixel(pics.banner(banner), (5, 5))
    check("KC2 the calm strip is dark (COLOURS field), not red", near(px, p.COLOURS["field"], 12) and
          not near(px, p.COLOURS["red"]), px)
    # KC2b another plug-in in front (U20's state) = the same calm look
    r = Rig(p)
    r.ready(2.0)
    r.sim.switch_window("TR 3", "FabFilter Pro-C 2", 2)
    r.run(1.0)
    banner, _, keys = looks(r)
    check("KC2b another plug-in in front: calm too ('No Pro-Q 4 in front', the plug-in named), key 8 not red",
          banner is not None and banner[0] == "No Pro-Q 4 in front" and banner[2:] == ("calm",) and
          "Pro-C 2" in banner[1] and keys[7][2] == "key", (banner, keys[7]))

    # KC3 HUI not Controller #1 = 'Restart Pro Tools': rev 28 (v0.9.9, CALM line 281 True) calm too; CALM = False =
    # red strip, key 8 red (as v0.9.8 drew every fault)
    r = Rig(p, silent=True)
    r.sim.at(0.01, [[0xB0, 0x0C, 0x1C], [0xB0, 0x2C, 0x00]])
    r.sim.text("HUI must be MIDI Controller #1", "to assign/edit inserts.")
    r.run(1.5)
    banner, _, keys = looks(r)
    check("KC3 rev 28: HUI not Controller #1: status red, banner calm (CALM True), key 8 not red", r.status()[0] ==
          "red" and banner is not None and banner[0] == "Restart Pro Tools" and banner[2:] == ("calm",) and
          keys[7][2] == "key", (banner, keys[7]))
    check("KC3 rev 28: the picture is dark", near(pixel(pics.banner(banner), (5, 5)), p.COLOURS["field"], 12))
    p.CALM = False
    banner, _, keys = looks(r)
    p.CALM = True
    check("KC3 CALM = False: banner red (no 'calm'), key 8 red", banner is not None and
          banner[0] == "Restart Pro Tools" and len(banner) == 2 and keys[7][2] == "red", (banner, keys[7]))
    check("KC3 CALM = False: the picture is red", near(pixel(pics.banner(banner), (5, 5)), p.COLOURS["red"], 12))
    # KC3b the old layout's Fab Q4 key: not red when calm
    p4 = load(path, "kc7o")
    r = Rig(p4, front=None)
    r.run(3.0)
    keys = r.app.looks(r.clock.t)[2]
    fab = [k for k, a in zip(keys, [r.app.key_action(i) for i in range(p4.KEYS)]) if a == "fab q4"]
    check("KC3b old layout, no Pro-Q 4 in front: the Fab Q4 key is not red", fab and fab[0][2] == "key", fab)

    # KC4 the Bands picker in Pro-Q 4's colours: bands 1-5 in use (1 current), 6-8 unused; fields = bands 9-11
    r = rig5(p, used=(1, 2, 3, 4, 5, 10))
    r.key(2)
    r.run(0.05)
    _, fields, keys = looks(r)
    check("KC4 picker keys carry their band's colour: band 1 current ('ready'), band 2 'key', band 6 unused '+ add'",
          keys[0][2:] == ("ready", p.band_colour(1)) and keys[1][2:] == ("key", p.band_colour(2)) and
          keys[5][1:] == ("+ add", "unused", p.band_colour(6)), keys[:6])
    check("KC4 picker fields: band 9 unused + its colour, band 10 in use + its colour; Back plain",
          fields[0][2] == "Band 9" and fields[0][4] == "unused" and fields[0][6] == p.band_colour(9) and
          fields[1][2] == "Band 10" and fields[1][4] == "pick" and fields[1][6] == p.band_colour(10) and
          len(fields[3]) == 6, fields)
    # rev 27 (v0.9.8, user 2026-12-15): every band key / field dark; in use = a FILLED ball of its colour, unused = a ring;
    # the ball's middle (94, 22) on a key, (174, 22) on a field; the ring's left edge (84, 22) / (164, 22)
    k2, k1, k6 = pics.key(keys[1]), pics.key(keys[0]), pics.key(keys[5])
    check("KC4 key band 2 (in use): dark (corner area), its ball filled with #3c93e0",
          near(pixel(k2, (105, 105)), (0, 0, 0), 12) and near(pixel(k2, (94, 22)), p.band_colour(2)),
          (pixel(k2, (105, 105)), pixel(k2, (94, 22))))
    check("KC4 key band 1 (current): white frame at the edge, dark inside, its ball green",
          near(pixel(k1, (2, 2)), (255, 255, 255)) and near(pixel(k1, (100, 100)), (0, 0, 0), 12) and
          near(pixel(k1, (94, 22)), p.band_colour(1)), (pixel(k1, (2, 2)), pixel(k1, (100, 100)), pixel(k1, (94, 22))))
    check("KC4 key band 6 (unused): dark, a ring of #bbff38 at the top right, its middle dark",
          near(pixel(k6, (60, 110)), (0, 0, 0)) and near(pixel(k6, (84, 22)), p.band_colour(6), 45) and
          near(pixel(k6, (94, 22)), (0, 0, 0), 20), (pixel(k6, (60, 110)), pixel(k6, (84, 22)), pixel(k6, (94, 22))))
    f9, f10 = pics.field(fields[0]), pics.field(fields[1])
    check("KC4 field band 9 (unused): dark, a ring of #6cb565, its middle dark",
          near(pixel(f9, (150, 60)), (0, 0, 0)) and near(pixel(f9, (164, 22)), p.band_colour(9), 45) and
          near(pixel(f9, (174, 22)), (0, 0, 0), 20), (pixel(f9, (150, 60)), pixel(f9, (164, 22)), pixel(f9, (174, 22))))
    check("KC4 field band 10 (in use): dark, its ball filled with #618fb5",
          near(pixel(f10, (185, 60)), (0, 0, 0), 12) and near(pixel(f10, (174, 22)), p.band_colour(10)),
          (pixel(f10, (185, 60)), pixel(f10, (174, 22))))
    check("KC4 the Back field (strip field 4) as before: COLOURS field, no ball",
          near(pixel(pics.field(fields[3]), (150, 60)), p.COLOURS["field"], 12) and
          near(pixel(pics.field(fields[3]), (174, 22)), p.COLOURS["field"], 12),
          (pixel(pics.field(fields[3]), (150, 60)), pixel(pics.field(fields[3]), (174, 22))))
    # the text: in use PICK_TEXT "used" (lighter), unused "unused" - the brightest pixel of the band name
    lit = {"k2": peak(k2, (12, 34, 100, 64)), "k1": peak(k1, (12, 34, 100, 64)), "k6": peak(k6, (12, 34, 100, 64)),
           "f10": peak(f10, (10, 27, 150, 70)), "f9": peak(f9, (10, 27, 150, 70))}
    used, unused = sum(p.PICK_TEXT["used"]) / 3.0, sum(p.PICK_TEXT["unused"]) / 3.0
    check("KC4 the band names: in use (keys 2 / 1, field 10) about PICK_TEXT used (150), unused (key 6, field 9) about "
          "95 - in use lighter", all(abs(lit[k] - used) <= 25 for k in ("k2", "k1", "f10")) and
          all(abs(lit[k] - unused) <= 25 for k in ("k6", "f9")) and min(lit["k2"], lit["f10"]) > max(lit["k6"],
                                                                                                    lit["f9"]) + 30, lit)

    # KC5 AudioSuite mode (bands 2 / 4 / 6 in use, on band 2): key 1 adds band 1 there, the knobs go to it at once;
    # the insert and the HUI console untouched
    r = rig_as(p, order=("as", "ins", "edit"))
    r.run(0.6)
    m = r.mark()
    r.key(1)
    r.run(0.8)
    a1 = r.sim.band(1, "AS")
    check("KC5 AudioSuite, band 1 unused: key 1 adds it (Used + On) and the knobs are on band 1; no HUI message",
          r.app.suite is not None and a1["used"] and a1["en"] and r.app.suite["band"] == 1 and
          [x for x in r.since(m) if list(x) != [0x90, 0x00, 0x7F]] == [] and
          "band 1 is not in use - adding it (in use: 2, 4, 6)" in r.logtext(), (r.app.suite, a1, r.logtext()[-500:]))

    # KC6 band 1 in use and on it: key 1 = nothing (no band added)
    r = rig5(p)
    r.key(1)
    r.run(0.5)
    check("KC6 on band 1 (in use): key 1 = 'already on band 1', nothing added", "band 1 (key 1): already on band 1" in
          r.logtext() and "NEW BAND" not in r.logtext(), r.logtext()[-300:])

    # KC7 Pillow widths: the calm and picker texts fit their keys / fields (the Hz under a band name)
    font18, font38 = pics.font(18), pics.font(38)
    check("KC7 'Band 24' at 38 px fits a field (< 190 px); '+ add' at 18 px fits a key",
          font38.getlength("Band 24") < 190 and font18.getlength("+ add") < 100,
          (font38.getlength("Band 24"), font18.getlength("+ add")))


def unit_checks_v098(path):
    """Rev 27 (v0.9.8): CALM - the user (test 62.1, 2026-12-15): "It should be like that when it is notifying me about
    other things pro tools related also. Have this look for when 'pro tools dialog' pops up also." = CALM_HEADS (lines
    281-282) + "Pro Tools dialog", "Session loading", "Pro Tools not connected", "AudioSuite: window not found": the
    strip dark, key 8 not red; faults that need a fix stay red (Restart Pro Tools = KC3, FabPL link stopped, two
    AudioSuite windows, an unreadable AudioSuite window). PICK_TEXT (line 287) checked by settings_problems. The picker's
    new look (dark keys, filled / ring balls, lighter text in use) = KC4."""
    p = load(path, "kd8", "v0.5")
    from PIL import Image, ImageDraw, ImageFont
    pics = p.Pics({"Image": Image, "ImageDraw": ImageDraw, "ImageFont": ImageFont})

    def calm_ok(r, head, label):
        banner, _, keys = r.app.looks(r.clock.t)
        px = pixel(pics.banner(banner), (5, 5)) if banner is not None else None
        check("%s: status red '%s' (nothing works), banner calm, key 8 not red, the strip dark" % (label, head),
              r.status()[:2] == ("red", head) and banner is not None and banner[0] == head and
              banner[2:] == ("calm",) and keys[7][2] == "key" and near(px, p.COLOURS["field"], 12),
              (r.status(), banner, keys[7], px))

    def red_ok(r, head, label):
        """rev 28 (v0.9.9): a fault v0.9.8 drew red is calm now (CALM True); CALM = False = red as before."""
        banner, _, keys = r.app.looks(r.clock.t)
        check("%s: '%s' calm now (rev 28, CALM True), key 8 not red" % (label, head), r.status()[0] == "red" and
              banner is not None and head in banner[0] and banner[2:] == ("calm",) and keys[7][2] == "key",
              (banner, keys[7]))
        p.CALM = False
        banner, _, keys = r.app.looks(r.clock.t)
        p.CALM = True
        check("%s: CALM = False: '%s' red (no 'calm'), key 8 red" % (label, head), r.status()[0] == "red" and
              banner is not None and head in banner[0] and len(banner) == 2 and keys[7][2] == "red", (banner, keys[7]))

    # KD1 settings: rev 28 = CALM (line 281) instead of CALM_HEADS; PICK_TEXT; a broken PICK_TEXT is refused with its line
    check("KD1 rev 28: CALM_HEADS gone, CALM (line 281) shipped True", not hasattr(p, "CALM_HEADS") and p.CALM is True,
          getattr(p, "CALM", None))
    check("KD1 PICK_TEXT shipped: used (150, 150, 150), unused (95, 95, 95); settings pass",
          p.PICK_TEXT == {"used": (150, 150, 150), "unused": (95, 95, 95)} and p.settings_problems() == [],
          p.settings_problems())
    good = p.PICK_TEXT
    for bad in ({"used": (150, 150)}, {"used": (150, 150, 150), "unused": (95, 95, 300)}, "grey",
                {"used": (150, 150, 150), "unused": (95.0, 95, 95)}):
        p.PICK_TEXT = bad
        probs = p.settings_problems()
        check("KD1 PICK_TEXT %r refused, line 287 named" % (bad,), any("PICK_TEXT (line 287)" in x for x in probs),
              probs)
    p.PICK_TEXT = good

    # KD2 a Pro Tools dialog (U21's state) = calm; gone = ready
    r = Rig(p)
    r.ready(2.0)
    r.sim.dialog(True)
    r.run(0.2)
    calm_ok(r, "Pro Tools dialog", "KD2 a dialog")
    r.sim.dialog(False)
    check("KD2 dialog gone: ready again", r.ready(1.0), r.status())

    # KD3 Session loading (U22's text) = calm
    r.sim.text("Session loading, please wait..", "")
    r.run(0.3)
    calm_ok(r, "Session loading", "KD3 session loading")

    # KD4 Pro Tools not connected: before the first ping (Pro Tools not started) and when the pings stop = calm
    r = Rig(p)
    r.sim.pinging = False
    r.run(0.5)
    calm_ok(r, "Pro Tools not connected", "KD4 no ping yet")
    r = Rig(p)
    r.ready(2.0)
    r.sim.pinging = False
    r.run(3.2)
    calm_ok(r, "Pro Tools not connected", "KD4 the pings stop")

    # KD5 FabPL link stopped: rev 28 calm (CALM = False: red)
    r = Rig(p)
    r.ready(2.0)
    r.app.link_lost = "bench: the link closed the connection"
    red_ok(r, "FabPL link stopped", "KD5 link lost")

    # KD6 AudioSuite: the window gone for a moment (test 62's log 35236.205) = calm; two AudioSuite windows and an
    # unreadable window: rev 28 calm too (CALM = False: red)
    r = rig_as(p, order=("as", "ins", "edit"))
    r.app.suite_find(r.clock.t, suites=[])
    calm_ok(r, "AudioSuite: window not found", "KD6 AudioSuite window not found")
    r = rig_as(p, order=("as", "ins", "edit"))
    r.axw.order = ["as", "as2", "ins", "edit"]
    r.run(0.6)
    red_ok(r, "2 AudioSuite windows", "KD6 two AudioSuite windows")
    r = rig_as(p, order=("as", "ins", "edit"), as_group=None)
    red_ok(r, "cannot read the window", "KD6 no parameter list")


def unit_checks_v099(path):
    """Rev 28 (v0.9.9): ALL CALM + THE PORT NAME + THE RENAME - the user (2026-12-15): "Make all of those notifications
    calm too. ... I want it to be called Fabulous_Plus_HUI_Link. And purge the sfs part of the sfs_fabpl." Every
    NOT READY state (each 'return "red", <head>' in the app's source + RED_TEXTS + AudioSuite's) drawn calm while CALM
    (line 281) is True, red as v0.9.6 when False; the MIDI names of the app (101-103) and the link (37-39); the texts that
    name them and their widths; the file names (fabpl*)."""
    p = load(path, "kf9", "v0.5")
    L = load_link("kf9")
    from PIL import Image, ImageDraw, ImageFont
    pics = p.Pics({"Image": Image, "ImageDraw": ImageDraw, "ImageFont": ImageFont})
    src = open(path, encoding="utf-8").read()
    lsrc = open(LINK_FILE, encoding="utf-8").read()

    # KF1 the setting: shipped True, on line 281; not True / False = refused with its line
    lines = src.split("\n")
    check("KF1 line 281 = CALM = True (the shipped default)", lines[280].startswith("CALM = True ") and p.CALM is True and
          p.settings_problems() == [], (lines[280], p.settings_problems()))
    for bad in (1, 0, "yes", None):
        p.CALM = bad
        probs = p.settings_problems()
        check("KF1 CALM %r refused, line 281 named" % (bad,), any("CALM (line 281)" in x for x in probs), probs)
    p.CALM = True

    # KF2 every NOT READY head the app can say: calm with CALM True (strip dark, key 8 not red), red with CALM False
    heads = sorted(set(re.findall(r'return "red", "([^"]+)"', src)) | set(h for _, h, _ in p.RED_TEXTS) |
                   {"AudioSuite: 2 AudioSuite windows", "AudioSuite: cannot read the window"})
    heads = [h if h != "AudioSuite: " else "AudioSuite: window not found" for h in heads]
    check("KF2 the app's NOT READY heads found (>= 14, incl. Restart / link stopped / cannot hear / Fine stopped)",
          len(heads) >= 14 and all(h in heads for h in ("Restart Pro Tools", "FabPL link stopped", "Fine stopped",
                                                         "Pro Tools cannot hear the app", "Band change stopped",
                                                         "Insert screen, light ON", "Not on a band page")), heads)
    p4 = load(path, "kf9o")                  # the old layout: a Fab Q4 key
    r, r4 = rig5(p), Rig(p4, front=None)
    r4.run(0.5)
    wrong = []
    for head in heads:
        for rig, mod in ((r, p), (r4, p4)):
            rig.app.status = lambda t, head=head: ("red", head, "bench detail")
            for calm in (True, False):
                mod.CALM = calm
                banner, _, keys = rig.app.looks(rig.clock.t)
                acts = [rig.app.key_action(i) for i in range(mod.KEYS)]
                k = [kk for kk, a in zip(keys, acts) if a in ("mode", "fab q4")]
                px = pixel(pics.banner(banner), (5, 5))
                good = (banner is not None and banner[0] == head and k and (
                    (banner[2:] == ("calm",) and k[0][2] == "key" and near(px, p.COLOURS["field"], 12)) if calm else
                    (len(banner) == 2 and k[0][2] == "red" and near(px, p.COLOURS["red"], 12))))
                if not good:
                    wrong.append((head, mod is p4, calm, banner, k[:1], px))
            mod.CALM = True
    check("KF2 each of the %d heads: CALM True = calm (dark strip, Mode / Fab Q4 key not red); CALM False = red" %
          len(heads), not wrong, wrong[:4])

    # KF3 a real 'Pro Tools cannot hear the app' (pings, nothing else; HINT_AFTER_PINGS 2 here): calm, the port named
    p.HINT_AFTER_PINGS = 2
    r = Rig(p, silent=True)
    r.run(3.5)
    banner, _, keys = r.app.looks(r.clock.t)
    state = r.status()
    p.HINT_AFTER_PINGS = 30
    check("KF3 pings only: 'Pro Tools cannot hear the app' - tick %s; calm, key 8 not red" % PORT_NAME, state == (
        "red", "Pro Tools cannot hear the app", "Setup > MIDI > MIDI Input Devices: tick " + PORT_NAME) and
          banner is not None and banner[2:] == ("calm",) and keys[7][2] == "key", (state, banner, keys[7]))

    # KF4 the MIDI names: app lines 101-103 = link lines 37-39 = PORT_NAME; the link is v2
    ll = lsrc.split("\n")
    check("KF4 the MIDI names: app 101-103 = link 37-39 = %s (%d characters)" % (PORT_NAME, len(PORT_NAME)),
          p.CLIENT_NAME == p.PORT_TO_PRO_TOOLS == p.PORT_FROM_PRO_TOOLS == L.CLIENT_NAME == L.PORT_TO_PRO_TOOLS ==
          L.PORT_FROM_PRO_TOOLS == PORT_NAME, (p.CLIENT_NAME, p.PORT_TO_PRO_TOOLS, p.PORT_FROM_PRO_TOOLS,
                                               L.CLIENT_NAME, L.PORT_TO_PRO_TOOLS, L.PORT_FROM_PRO_TOOLS))
    check("KF4 ... on their lines (one name to change: app 101, link 37; the ports follow it)",
          lines[100].startswith('CLIENT_NAME = "%s"' % PORT_NAME) and lines[101].startswith(
              "PORT_TO_PRO_TOOLS = CLIENT_NAME ") and lines[102].startswith("PORT_FROM_PRO_TOOLS = CLIENT_NAME ") and
          ll[36].startswith('CLIENT_NAME = "%s"' % PORT_NAME) and ll[37].startswith("PORT_TO_PRO_TOOLS = CLIENT_NAME ")
          and ll[38].startswith("PORT_FROM_PRO_TOOLS = CLIENT_NAME "), (lines[100:103], ll[36:39]))
    check("KF4 the link is %s (rev 36), the protocol unchanged (fabpl-link-1, the app's = the link's)" % LINK_VERSION,
          L.VERSION == LINK_VERSION and p.link_can_stop("FabPL link %s" % L.VERSION) and
          L.PROTOCOL == p.LINK_PROTOCOL == "fabpl-link-1", (L.VERSION, L.PROTOCOL, p.LINK_PROTOCOL))

    # KF5 the file names (the user: purge the sfs part of sfs_fabpl)
    # rev 42 (v0.9.23): each in its own file's folder (a broken copy runs from a temp folder, the link from beside the
    # bench) - so the app and the link are compared with the link moved to the app's folder (L.folder_places)
    want, lf = bench_lines(path), bench_folder(LINK_FILE)
    check("KF5 socket fabpl_link.sock, logs fabpl_log.txt / fabpl_link_log.txt - each in its own file's folder",
          p.LINK_SOCKET == want[0] and p.LOG_FILE == want[1] and
          L.SOCKET_FILE == bench_shown(os.path.join(lf, "fabpl_link.sock")) and
          L.LOG_FILE == bench_shown(os.path.join(lf, "fabpl_link_log.txt")),
          (p.LINK_SOCKET, L.SOCKET_FILE, p.LOG_FILE, L.LOG_FILE))
    check("KF5 run lines: fabpl.py / fabpl_link.py in the app's folder with this Python", p.LINK_RUN_LINE == want[2] and
          p.RUN_LINE == want[3], (p.LINK_RUN_LINE, p.RUN_LINE, want[2:4]))
    L.folder_places(bench_folder(path))
    check("KF5 the link in the app's folder: the same socket, the same run lines (app RUN_LINE = link APP_RUN_LINE, app "
          "LINK_RUN_LINE = link RUN_LINE)", p.LINK_SOCKET == L.SOCKET_FILE and p.RUN_LINE == L.APP_RUN_LINE and
          p.LINK_RUN_LINE == L.RUN_LINE, (p.LINK_SOCKET, L.SOCKET_FILE, p.RUN_LINE, L.APP_RUN_LINE))
    L.folder_places()                        # back to the link's own folder for the checks below
    check("KF5 no 'sfs_fabpl' left in the app or the link", "sfs_fabpl" not in src and "sfs_fabpl" not in lsrc,
          [x for x in (src + lsrc).split("\n") if "sfs_fabpl" in x][:3])
    check("KF5 the bench runs from its new name beside fabpl.py / fabpl_link.py",
          os.path.basename(os.path.abspath(__file__)) == "fabpl_harness.py" and os.path.basename(LINK_FILE) ==
          "fabpl_link.py", (__file__, LINK_FILE))

    # KF6 the texts that name the ports: both window guides, the link's help; none says FabPL for a port
    for name, text in (("own", p.GUIDE_TEXT), ("link", p.GUIDE_TEXT_LINK)):
        check("KF6 the %s guide: tick %s; Receive From / Send To it; no 'FabPL,'" % (name, PORT_NAME),
              "MIDI Input Devices: tick %s, OK." % PORT_NAME in text and
              "%s under Receive From and %s under Send To (they may" % (PORT_NAME, PORT_NAME) in text and
              "FabPL," not in text and
              "%(" not in text, text)
    check("KF6 the link guide shows the link's run line (fabpl_link.py)", p.LINK_RUN_LINE in p.GUIDE_TEXT_LINK)
    check("KF6 the link's help: the ports '%s' go away; the app = fabpl.py + its run line" % PORT_NAME,
          'the ports "%s" go away' % PORT_NAME in L.HELP and "The app (fabpl.py)" in L.HELP and
          L.APP_RUN_LINE in L.HELP, L.HELP)

    # KF7 Pillow widths: every head fits the strip at 36 px, every detail that names the port at 18 px (760 px)
    f36, f18 = pics.font(36), pics.font(18)
    long_heads = [(h, round(f36.getlength(h))) for h in heads if f36.getlength(h) > 760]
    details = ["Start Pro Tools AFTER the link - row 1 = " + PORT_NAME,
               "Start Pro Tools - MIDI Controllers row 1 = " + PORT_NAME,
               "Setup > MIDI > MIDI Input Devices: tick " + PORT_NAME]
    long_details = [(d, round(f18.getlength(d))) for d in details if f18.getlength(d) > 760]
    check("KF7 every NOT READY head fits the strip (36 px, <= 760 px)", not long_heads, long_heads)
    check("KF7 the details that name %s fit (18 px, <= 760 px; widest %d px)" % (
        PORT_NAME, max(f18.getlength(d) for d in details)), not long_details, long_details)


def unit_checks_v0910(path):
    """Rev 29 (v0.9.10): THE GUIDE - the user (test 64.6, 2026-12-15): "5. one selects the midiport. There is no typing
    involved. 6. Simply say 'Start the app'. The bottom paragraph is incorrect now I think. The app is supposed to be able
    to coexist with Soundflow." Both HUI setup guides: step 1 = SoundFlow may keep running (no "Quit SoundFlow"); the
    MIDI Controllers step says "choose" (no "Type HUI, Receive From ..."); the link guide's step 6 = "Start the app.",
    step 7 = the green dot; no "Back to SoundFlow" paragraph (= "SoundFlow can run at the same time ..."); the quit texts
    (own ports here, link mode = KE1) no longer say "go back to SoundFlow"; docstring line 23."""
    p = load(path, "kg10", "v0.5")
    for name, text, step in (("own", p.GUIDE_TEXT, "4."), ("link", p.GUIDE_TEXT_LINK, "5.")):
        lines = text.split("\n")
        mc = [x for x in lines if "MIDI Controllers, row 1" in x]
        check("KG1 the %s guide: step 1 = Apps like SoundFlow may keep running (rev 30; no 'Quit SoundFlow')" % name,
              lines[1].startswith("1. Apps like SoundFlow may keep running: this app takes the Stream Deck + when it "
                                  "starts") and "Quit SoundFlow" not in text, lines[1])
        check("KG2 the %s guide: step %s MIDI Controllers = choose HUI under Type, %s under Receive From and Send To "
              "(no 'Type HUI,')" % (name, step, PORT_NAME), len(mc) == 1 and mc[0].startswith(step) and
              "choose HUI under Type, %s under Receive From and %s under Send To" % (PORT_NAME, PORT_NAME) in mc[0] and
              "Type HUI," not in text, mc)
        last = 'If this window says "Restart Pro Tools"' if name == "own" else "This app can quit and start again"
        check("KG3 the %s guide: no 'Back to SoundFlow'; rev 30: no last paragraph about SoundFlow (step 1 says it) - "
              "it ends with the restart paragraph" % name, "Back to SoundFlow" not in text and
              "back to SoundFlow" not in text and "SoundFlow can run at the same time" not in text and
              lines[-1].startswith(last) and text.count("SoundFlow") == 1, lines[-1])
    ll = p.GUIDE_TEXT_LINK.split("\n")
    check("KG4 the link guide: step 6 = 'Start the app.' (the user's words), step 7 = the green dot",
          "6. Start the app." in ll and "7. Open a Pro-Q 4 window: the dot turns green." in ll and
          not any(x.startswith("6. Start this app - any time") for x in ll), ll)
    r = run_main(path, ["q"])
    check("KG5 own ports, q: 'App stopped: the SD+ is blank and free, the ports are gone.' - no 'go back to SoundFlow'",
          r.rc == 0 and "App stopped: the SD+ is blank and free, the ports are gone." in r.log and
          "back to SoundFlow" not in r.log, [x for x in r.log.splitlines() if "App stopped" in x])


def unit_checks_v0911(path):
    """Rev 30 (v0.9.11): THE WIDE GUIDE - the user (2026-12-15): "I want the guide window to be wider so there are fewer
    line breaks. Make it say 'Apps like Soundflow may keep running:' etc and drop the last paragraph. It is stated in 1.
    And make the font a bit larger." The guide = an NSAlert whose own text is empty and whose accessory view is a
    wrapping text field GUIDE_WIDTH (line 288) points wide in GUIDE_FONT (line 289) pt, as tall as its text (the cell's
    height for that width); the text field failing = the old narrow alert text + a log line. The window's Quit question
    in link mode says the link keeps the console (the old text = own ports)."""
    p = load(path, "kh11", "v0.5")
    src = open(path, encoding="utf-8").read().split("\n")

    # KH1 the settings: lines 288-289 shipped 680 / 13; bad values refused with their line
    check("KH1 line 288 GUIDE_WIDTH = 680, line 289 GUIDE_FONT = 13; settings pass", src[287].startswith(
        "GUIDE_WIDTH = 680 ") and src[288].startswith("GUIDE_FONT = 13 ") and p.GUIDE_WIDTH == 680 and
          p.GUIDE_FONT == 13 and p.settings_problems() == [], (src[287:289], p.settings_problems()))
    for name, line, bads in (("GUIDE_WIDTH", 288, (399, 1401, 680.0, True, "wide")),
                             ("GUIDE_FONT", 289, (9, 21, True, "13"))):
        good = getattr(p, name)
        for bad in bads:
            setattr(p, name, bad)
            probs = p.settings_problems()
            check("KH1 %s %r refused, line %d named" % (name, bad, line), any("%s (line %d)" % (name, line) in x
                                                                              for x in probs), probs)
        setattr(p, name, good)

    def menu(ports, **kw):
        p.PORTS = ports
        gw = GuiWorld(**kw)
        log = ListLog()
        AK, FD = fake_appkit(gw)
        gui = p.MenuBar(AK, FD, lambda: None, threading.Event(), log)
        gui.build()
        return gw, gui, log

    # KH2 the guide (link mode): the alert's own text empty; the wide field carries guide_text(), 680 pt, 13 pt font
    gw, gui, log = menu("link")
    gui.guide()
    al = gw.alerts[-1] if gw.alerts else {}
    asked = gw.cell_sizes[-1] if gw.cell_sizes else (None, None)
    check("KH2 the guide: alert text empty; its own field = the link guide, wrapping, 680 pt wide (asked and framed), "
          "13 pt system font, as tall as its text", al.get("text") == "" and al.get("body") == p.GUIDE_TEXT_LINK and
          al.get("body_wraps") is True and al.get("body_width") == 680 and al.get("body_font") ==
          ("systemFontOfSize_", 13) and asked[0] == 680 and al.get("body_frame") == (680, math.ceil(asked[1])) and
          al.get("buttons") == ["OK"], (al, asked))
    check("KH2 at 680 pt the 1st step's line (~140 characters) takes 2 lines, not 4 as at ~300 pt (fewer breaks)",
          asked[1] is not None and asked[1] < 17.0 * sum(1 + len(x) * 7 // 300 for x in p.GUIDE_TEXT_LINK.split("\n")),
          asked)
    # KH3 the text field fails: the guide in the alert's own text (as v0.9.10), a log line, no crash
    gw, gui, log = menu("link", fail="wrappingLabelWithString_")
    gui.guide()
    al = gw.alerts[-1] if gw.alerts else {}
    check("KH3 the wide field fails: the guide shown the old way (alert text), said in the log", al.get("text") ==
          p.GUIDE_TEXT_LINK and "body" not in al and any("(guide: the wide text field failed" in x for x in log.lines),
          (al, log.lines))
    # KH4 the window's Quit question: link mode = the link keeps the console; own ports = the old text
    gw, gui, log = menu("link", answers=[1001])
    gui.ask_quit()
    link_q = gw.alerts[-1]["text"] if gw.alerts else ""
    gw, gui, log = menu("own", answers=[1001])
    gui.ask_quit()
    own_q = gw.alerts[-1]["text"] if gw.alerts else ""
    check("KH4 Quit question: link mode 'The FabPL link keeps Pro Tools' HUI console', no 'loses'; own ports as before",
          "The FabPL link keeps Pro Tools' HUI console" in link_q and "loses" not in link_q and
          "Pro Tools loses its HUI console" in own_q and "BEFORE Pro Tools" in own_q, (link_q, own_q))
    p.PORTS = "own"
    # KH5 the own-ports guide goes the same way (the field, empty alert text)
    gw, gui, log = menu("own")
    gui.guide()
    al = gw.alerts[-1] if gw.alerts else {}
    p.PORTS = "own"
    check("KH5 own ports: the own guide in the same wide field", al.get("text") == "" and al.get("body") ==
          p.GUIDE_TEXT and al.get("body_width") == 680, al)


class StopConn:
    """rev 31: a LinkConn stand-in for the Quit question: its name, connected or not, stop_link() recorded."""

    def __init__(self, name="FabPL link v3", up=True, sends=True):
        self.link_name, self.up, self.sends, self.stops = name, up, sends, 0

    def connected(self):
        return self.up

    def stop_link(self):
        self.stops += 1
        return self.sends


class ScriptConn:
    """rev 31: connect() answers from a script [(why, absent), ...] (the last one repeats)."""

    def __init__(self, script):
        self.script, self.calls, self.absent, self.link_name = list(script), 0, False, "FabPL link v3"

    def connect(self):
        why, self.absent = self.script[min(self.calls, len(self.script) - 1)]
        self.calls += 1
        return why


class SubprocessProxy:
    """rev 31: the app's subprocess module with a fake Popen (FabPL.app starting the link); the rest is the real one."""

    def __init__(self, popen):
        self.Popen = popen

    def __getattr__(self, name):
        return getattr(subprocess, name)


def unit_checks_v0912(path):
    """Rev 31 (v0.9.12 + link v3, session 58, packaging step S2): FabPL.app = fabpl_bundle.py -> main(["bundle"]): no
    Terminal; when no link runs the app starts it (its own program + --link, a new session) and waits LINK_START_S (NEW
    line 290); the Quit question gets "Quit FabPL and the link" (link v3+ connected only: the STOP message); start
    problems in a dialog + the log; the bundle guide / start note; D4's "100 % size" line in every guide."""
    p = load(path, "ki", "v0.5")
    src = open(path, encoding="utf-8").read().split("\n")
    # KI1 line 290 LINK_START_S, checked; the lines before it unchanged
    check("KI1 line 290 LINK_START_S = 5.0 (lines 288-289 unchanged); settings pass", src[289].startswith(
        "LINK_START_S = 5.0 ") and src[287].startswith("GUIDE_WIDTH = 680 ") and p.LINK_START_S == 5.0 and
          p.settings_problems() == [], (src[287:290], p.settings_problems()))
    for bad in (0.5, 31, True, "5"):
        p.LINK_START_S = bad
        probs = p.settings_problems()
        check("KI1 LINK_START_S %r refused, line 290 named" % (bad,), any("LINK_START_S (line 290)" in x for x in probs),
              probs)
    p.LINK_START_S = 5.0
    # KI2 which link understands STOP
    got = [p.link_can_stop(n) for n in ("FabPL link v1", "FabPL link v2", "FabPL link v3", "FabPL link v10", "", None)]
    check("KI2 STOP from link v3 on (v1 / v2 / '' / None: no)", got == [False, False, True, True, False, False], got)
    # KI3 start_link: the link's own program with --link, a new session, no input / output; waits, then connects
    calls, waits = [], []
    clock = [0.0]

    def popen(args, **kw):
        calls.append((list(args), kw))

    def pause(s):
        waits.append(s)
        clock[0] += s
    conn = ScriptConn([("no link", True), ("no link", True), (None, False)])
    why = p.start_link(conn, "/x/FabPL.app/Contents/MacOS/FabPL", popen=popen, clock=lambda: clock[0], pause=pause)
    kw = calls[0][1] if calls else {}
    check("KI3 the link started once: [its own program, '--link'], new session, stdin / stdout / stderr DEVNULL; "
          "connected on the 3rd try (0.1 s apart)", why is None and len(calls) == 1 and calls[0][0] ==
          ["/x/FabPL.app/Contents/MacOS/FabPL", "--link"] and kw.get("start_new_session") is True and
          kw.get("stdin") == kw.get("stdout") == kw.get("stderr") == subprocess.DEVNULL and conn.calls == 3 and
          waits == [0.1, 0.1], (why, calls, conn.calls, waits))
    calls[:], waits[:], clock[0] = [], [], 0.0
    conn = ScriptConn([("no link", True)])
    why = p.start_link(conn, "/x/FabPL", popen=popen, clock=lambda: clock[0], pause=pause)
    check("KI3 the link never answers: waited LINK_START_S (5 s), then a text naming LINK_START_S, line 290 and "
          "fabpl_link_log.txt", why is not None and "did not start within 5 s (LINK_START_S, line 290)" in why and
          "fabpl_link_log.txt" in why and 4.9 <= sum(waits) <= 5.2 and len(calls) == 1, (why, round(sum(waits), 2)))
    calls[:], waits[:], clock[0] = [], [], 0.0
    conn = ScriptConn([("no link", True), ("The FabPL link refused this app: another FabPL app.", False)])
    why = p.start_link(conn, "/x/FabPL", popen=popen, clock=lambda: clock[0], pause=pause)
    check("KI3 the link answers but refuses: that text at once (no more waiting)", why ==
          "The FabPL link refused this app: another FabPL app." and conn.calls == 2 and waits == [0.1], (why, waits))
    calls[:] = []
    why = p.start_link(ScriptConn([(None, False)]), None, popen=popen)
    check("KI3 its own program not known: said, nothing started", why is not None and
          "could not find its own program" in why and calls == [], why)

    def broken(args, **kw):
        raise OSError("no such file")
    why = p.start_link(ScriptConn([(None, False)]), "/x/FabPL", popen=broken)
    check("KI3 the start fails: said with the error", why is not None and "could not be started (OSError: no such file)"
          in why, why)

    # KI4 the Quit question
    def ask(ports, conn, answer):
        p.PORTS = ports
        gw = GuiWorld(answers=[answer])
        log = ListLog()
        AK, FD = fake_appkit(gw)
        q = threading.Event()
        gui = p.MenuBar(AK, FD, lambda: None, q, log)
        gui.build()
        gui.conn = conn
        gui.ask_quit()
        return (gw.alerts[-1] if gw.alerts else {}), q.is_set(), log.lines
    c = StopConn()
    al, quit_set, lines = ask("link", c, 1002)
    check("KI4 link v3 connected: three buttons Quit / Cancel / %s (rev 33); the text explains it, port named" %
          QUIT_BOTH_TEXT, al.get("buttons") == ["Quit", "Cancel", QUIT_BOTH_TEXT] and
          "\"%s\": the FabPL link and its HUI MIDI port \"%s\" stop too - Pro Tools loses its HUI console" % (
              QUIT_BOTH_TEXT, PORT_NAME) in al.get("text", ""), al)
    check("KI4 '%s': STOP sent once, the app quits, said" % QUIT_BOTH_TEXT, c.stops == 1 and quit_set and
          "(%s in the window - the link was told to stop)" % QUIT_BOTH_TEXT in lines, (c.stops, quit_set, lines))
    c = StopConn()
    al, quit_set, lines = ask("link", c, 1000)
    check("KI4 plain Quit: the app quits, no STOP", c.stops == 0 and quit_set and "(Quit in the window)" in lines,
          (c.stops, lines))
    c = StopConn()
    al, quit_set, lines = ask("link", c, 1001)
    check("KI4 Cancel: nothing", c.stops == 0 and not quit_set and lines == [], (c.stops, quit_set, lines))
    c = StopConn(sends=False)
    al, quit_set, lines = ask("link", c, 1002)
    check("KI4 STOP could not be sent: the app quits all the same, said", c.stops == 1 and quit_set and
          "(%s in the window - the link could not be told: it keeps running)" % QUIT_BOTH_TEXT in lines, lines)
    for name, conn, ports in (("link v2", StopConn("FabPL link v2"), "link"), ("link gone", StopConn(up=False), "link"),
                              ("no link object", None, "link"), ("own ports", StopConn(), "own")):
        al, quit_set, lines = ask(ports, conn, 1002)
        check("KI4 %s: two buttons only, no STOP (1002 = nothing)" % name, al.get("buttons") == ["Quit", "Cancel"] and
              (conn is None or conn.stops == 0) and not quit_set and QUIT_BOTH_TEXT not in al.get("text", ""),
              (al.get("buttons"), quit_set))
    p.PORTS = "own"
    # KI5 the guides and start notes: FabPL.app = its own guide; Terminal = as before; "100 % size" in every guide
    p.PORTS = "link"
    p.BUNDLE[0] = True
    app_guide, app_note = p.guide_text(), p.start_note()
    p.BUNDLE[0] = False
    term_guide, term_note = p.guide_text(), p.start_note()
    p.PORTS = "own"
    own_guide = p.guide_text()
    al = app_guide.split("\n")
    check("KI5 FabPL.app (link): its own guide - open FabPL BEFORE Pro Tools, it starts the link; no Terminal; the ports "
          "named; SoundFlow once; ends with the restart paragraph", app_guide == p.GUIDE_TEXT_APP and
          "2. Open Fabulous Plus Link (FabPL) BEFORE Pro Tools: it starts the FabPL link, which keeps running (hidden) "
          "until you log out." in al
          and "Terminal" not in app_guide and app_guide.count(PORT_NAME) == 3 and app_guide.count("SoundFlow") == 1 and
          al[-1].startswith("FabPL can quit and open again while Pro Tools runs"), al)
    check("KI5 FabPL.app start note; Terminal (link) = as before; own ports = as before", app_note ==
          "Open FabPL BEFORE Pro Tools (it starts the link); quit and open it again any time." and
          len(app_note) <= len(p.START_NOTE_LINK) and
          term_guide == p.GUIDE_TEXT_LINK and term_note == p.START_NOTE_LINK and own_guide == p.GUIDE_TEXT,
          (app_note, term_note))
    fine = "Fine (hold the Fine key, turn knob 2) needs the Pro-Q 4 window at 100 % size."
    check("KI5 D4: every guide has the '100 % size' line (own 6, link 8, app 7)", "6. " + fine in own_guide.split("\n")
          and "8. " + fine in term_guide.split("\n") and "7. " + fine in al and "%%" not in own_guide + term_guide +
          app_guide, [x for x in (own_guide + term_guide + app_guide).split("\n") if "100" in x])
    # KI6 the link lost: FabPL.app says to open FabPL again (it starts the link); Terminal: the link's run line
    texts = {}
    for bundle in (True, False):
        r = Rig(p, silent=True)
        p.BUNDLE[0] = bundle
        r.app.on_link("lost", "the link closed the connection", r.clock.t)
        texts[bundle] = [x for x in open(os.path.join(r.tmp, "log.txt"), encoding="utf-8").read().splitlines()
                         if "LINK LOST" in x]
    p.BUNDLE[0] = False
    check("KI6 link lost: FabPL.app = 'quit FabPL and open it again: it starts the link'; Terminal = the run line",
          len(texts[True]) == 1 and "quit FabPL and open it again: it starts the link" in texts[True][0] and
          p.LINK_RUN_LINE not in texts[True][0] and len(texts[False]) == 1 and p.LINK_RUN_LINE in texts[False][0],
          texts)
    # KI7 the STOP frame on the socket = b"S" (the link's K_STOP)
    conn = p.LinkConn(os.path.join(tempfile.mkdtemp(prefix="fabq4_ki_"), "x.sock"))
    a, b = socket.socketpair()
    conn.sock = a
    sent = conn.stop_link()
    b.settimeout(1.0)
    data = b.recv(64)
    L = load_link("ki7")
    check("KI7 stop_link sends one frame of kind b'S' = the link's K_STOP; no socket = False", sent is True and
          data == p.link_frame(b"S") and L.K_STOP == b"S" and p.LinkConn("/nonexistent").stop_link() is False,
          (sent, data))
    a.close()
    b.close()
    # KI8 SIGTERM (kill) = quit cleanly; the old handler comes back
    before = signal.getsignal(signal.SIGTERM)
    q = threading.Event()
    old = p.install_sigterm(q)
    h = signal.getsignal(signal.SIGTERM)
    if callable(h):
        h(signal.SIGTERM, None)
    p.restore_sigterm(old)
    check("KI8 SIGTERM handler: sets the quit request; the old one restored", h is not before and q.is_set() and
          signal.getsignal(signal.SIGTERM) is before, (h, q.is_set()))


def fake_app_services(trusted, calls, fail=False):
    """rev 32: a stand-in for PyObjC's ApplicationServices (the bench blocks the real one): records which trust check
    make_ax() asks - [("plain",)] = AXIsProcessTrusted(), [("options", {...})] = AXIsProcessTrustedWithOptions."""
    m = types.ModuleType("ApplicationServices")
    m.kAXTrustedCheckOptionPrompt = "AXTrustedCheckOptionPrompt"

    def plain():
        calls.append(("plain",))
        if fail:
            raise RuntimeError("fake failure")
        return trusted

    def options(opts):
        calls.append(("options", dict(opts)))
        if fail:
            raise RuntimeError("fake failure")
        return trusted
    m.AXIsProcessTrusted = plain
    m.AXIsProcessTrustedWithOptions = options
    for name in ("AXUIElementCopyAttributeValue", "AXUIElementPerformAction", "AXUIElementCreateApplication"):
        setattr(m, name, lambda *a: None)
    return m


def unit_checks_v0913(path):
    """Rev 32 (v0.9.13, session 58, after test 66): FabPL.app had no Accessibility and macOS never asked - the app only
    checked. Now FabPL.app asks with the prompt option (macOS shows its question and lists the app); a Terminal start
    only checks, as before. The texts name who must be allowed (ax_who); the window's note says how, in red; the guide
    has step 8; "Pro Tools dialog" has no hint line (the user)."""
    p = load(path, "kk", "v0.5")
    # KK1 make_ax: FabPL.app asks with the prompt option; Terminal only checks; the why names who
    results = {}
    for bundle, trusted, fail in ((True, False, False), (False, False, False), (True, True, False), (False, True, False),
                                  (True, False, True)):
        calls = []
        p.BUNDLE[0] = bundle
        p.AX_TRUST[0] = None
        old = sys.modules.get("ApplicationServices", "absent")
        sys.modules["ApplicationServices"] = fake_app_services(trusted, calls, fail)
        try:
            ax, why = p.make_ax()
        finally:
            if old == "absent":
                sys.modules.pop("ApplicationServices", None)
            else:
                sys.modules["ApplicationServices"] = old
        results[(bundle, trusted, fail)] = (ax, why, list(calls), p.AX_TRUST[0])
    p.BUNDLE[0] = False
    p.AX_TRUST[0] = None
    prompt = [("options", {"AXTrustedCheckOptionPrompt": True})]
    ax, why, calls, trust = results[(True, False, False)]
    check("KK1 FabPL.app, not allowed: asked WITH the prompt option (once, never the plain check); no Ax; the why names "
          "Fabulous Plus Link and says macOS was asked; AX_TRUST False", ax is None and calls == prompt and
          why == "Fabulous Plus Link is not allowed under System Settings > Privacy & Security > Accessibility (macOS "
          "was asked to show its question: switch Fabulous Plus Link on there - FabPL asks macOS again every 3 s and "
          "starts AX by itself; on already? remove it there with -, then quit FabPL and open it again)" and
          trust is False, (why, calls, trust))                                      # rev 35: v0.9.16's text
    ax, why, calls, trust = results[(False, False, False)]
    check("KK1 Terminal, not allowed: only the plain check (no prompt, as before); the why names Terminal, nothing asked; "
          "AX_TRUST False", ax is None and calls == [("plain",)] and why ==
          "Terminal is not allowed under System Settings > Privacy & Security > Accessibility" and trust is False,
          (why, calls, trust))
    ax, why, calls, trust = results[(True, True, False)]
    check("KK1 FabPL.app, allowed: an Ax, no why; AX_TRUST True", isinstance(ax, p.Ax) and why is None and
          calls == prompt and trust is True, (ax, why, calls, trust))
    ax, why, calls, trust = results[(False, True, False)]
    check("KK1 Terminal, allowed: an Ax, the plain check only; AX_TRUST True", isinstance(ax, p.Ax) and why is None and
          calls == [("plain",)] and trust is True, (ax, why, calls, trust))
    ax, why, calls, trust = results[(True, False, True)]
    check("KK1 the check fails: taken as allowed (as before)", isinstance(ax, p.Ax) and why is None and trust is True,
          (ax, why, calls, trust))
    # KK2 ax_who + the texts that name it: knob AX steps, the Mode key, the Range key
    got = {}
    for bundle in (True, False):
        p.BUNDLE[0] = bundle
        r = Rig(p)
        r.ready(2.0)
        el = r.app.ax_el("Shape", r.clock.t)
        r.app.toggle_mode(r.clock.t)
        r.key(6)
        lines = open(os.path.join(r.tmp, "log.txt"), encoding="utf-8").read().splitlines()
        said = [x.split("] ", 1)[-1] for x in lines if "MODE: Dynamics" in x or "KEY 6 Range ignored" in x]
        got[bundle] = (p.ax_who(), el[2], said)
    p.BUNDLE[0] = False
    check("KK2 FabPL.app: Fabulous Plus Link must be allowed (knob steps, Mode key, Range key)", got[True] == (
        "Fabulous Plus Link", "no AX (Fabulous Plus Link must be allowed under Accessibility)",
        ["MODE: Dynamics mode needs AX (Fabulous Plus Link allowed under Accessibility, USE_AX True) - the app stays in "
         "Standard mode", "KEY 6 Range ignored - no AX (Fabulous Plus Link must be allowed under Accessibility)"]),
        got[True])
    check("KK2 Terminal: Terminal must be allowed (as before)", got[False] == (
        "Terminal", "no AX (Terminal must be allowed under Accessibility)",
        ["MODE: Dynamics mode needs AX (Terminal allowed under Accessibility, USE_AX True) - the app stays in "
         "Standard mode", "KEY 6 Range ignored - no AX (Terminal must be allowed under Accessibility)"]), got[False])
    # KK3 the window's note: FabPL.app without accessibility = how to turn it on, in red; else as before
    notes = {}
    for bundle, trust in ((True, False), (True, True), (True, None), (False, False)):
        p.PORTS = "link"
        p.BUNDLE[0] = bundle
        p.AX_TRUST[0] = trust
        gw = GuiWorld()
        AK, FD = fake_appkit(gw)
        gui = p.MenuBar(AK, FD, lambda: None, threading.Event(), ListLog())
        gui.build()
        f = gui.note.frame
        notes[(bundle, trust)] = (gui.note.text, gui.note.colour, (f.origin.x, f.origin.y, f.size.width, f.size.height)
                                  if f is not None else None)
        gui.close()
    p.PORTS = "own"
    p.BUNDLE[0] = False
    p.AX_TRUST[0] = None
    check("KK3 FabPL.app, not allowed: the note says how (rev 35: + the stale entry), in red, on two lines (12, 40, "
          "436 x 32)", notes[(True, False)] == (p.START_NOTE_NO_AX, "systemRedColor", (12, 40, 436, 32)) and
          p.START_NOTE_NO_AX == "Turn on Fabulous Plus Link under Privacy & Security > Accessibility. On already and "
          "still red? Remove it there with -, then quit and open FabPL." and
          len(p.START_NOTE_NO_AX) <= 2 * len(p.START_NOTE_LINK), notes[(True, False)])
    grey = "secondaryLabelColor"
    one = (12, 44, 436, 18)
    check("KK3 FabPL.app allowed / not asked yet: its start note, not red; Terminal (not allowed): the link note, not red; "
          "one line (12, 44, 436 x 18) as before", notes[(True, True)] == (p.START_NOTE_APP, grey, one) and
          notes[(True, None)] == (p.START_NOTE_APP, grey, one) and
          notes[(False, False)] == (p.START_NOTE_LINK, grey, one), notes)
    # KK4 the FabPL.app guide: step 8 = Accessibility; the other guides unchanged
    al = p.GUIDE_TEXT_APP.split("\n")
    check("KK4 FabPL.app guide step 8: what needs Accessibility, where to switch Fabulous Plus Link on, reopen; the "
          "Terminal guides do not have it", "8. The Band Picker, Range, Shape, Fine and Dynamics need macOS' Accessibility: "
          "System Settings > Privacy & Security > Accessibility, switch Fabulous Plus Link on (macOS asks at the first "
          "start); FabPL notices it within a few seconds. Switched on, but this window's note stays red (e.g. after FabPL "
          "was rebuilt or updated)? Select Fabulous Plus Link there, click -, then quit FabPL, open it again and allow it "
          "again." in al and "Accessibility" not in p.GUIDE_TEXT_LINK and                      # rev 35: v0.9.16's step 8
          "Accessibility" not in p.GUIDE_TEXT, [x for x in al if x.startswith("8.")])
    # KK5 "Pro Tools dialog": no hint line (the user 2026-12-15) - the status, the strip, the window, the log
    r = Rig(p)
    r.ready(2.0)
    r.sim.dialog(True)
    r.run(0.2)
    banner = r.app.looks(r.clock.t)[0]
    lines = [x.split("] ", 1)[-1] for x in open(os.path.join(r.tmp, "log.txt"), encoding="utf-8").read().splitlines()]
    check("KK5 a Pro Tools dialog: 'Pro Tools dialog' with an empty hint (strip banner, log line without ' - ')",
          r.status() == ("red", "Pro Tools dialog", "") and banner == ("Pro Tools dialog", "", "calm") and
          "NOT READY: Pro Tools dialog" in lines and not any("Answer the dialog" in x for x in lines),
          (r.status(), banner, [x for x in lines if "dialog" in x]))
    check("KK5 the other Pro Tools texts keep their hints", [d for n, h, d in p.RED_TEXTS] == [
        "HUI must be MIDI Controller #1 - quit Pro Tools, start it again", "", "Wait for Pro Tools"], p.RED_TEXTS)
    # KK6 the version
    check("KK6 the version (rev 33: %s)" % VERSION, p.VERSION == VERSION, p.VERSION)


def wcag_contrast(a, b):
    """rev 33: the WCAG contrast ratio of two colours (the bench's own sum, not the app's)."""
    def lum(c):
        def ch(v):
            v = v / 255.0
            return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
        return 0.2126 * ch(c[0]) + 0.7152 * ch(c[1]) + 0.0722 * ch(c[2])
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def darkest(data, box):
    """rev 33: the darkest pixel's grey level ((r + g + b) / 3) in box (x0, y0, x1, y1) of a picture."""
    from PIL import Image
    img = Image.open(io.BytesIO(data)).convert("RGB").crop(box)
    return min(sum(img.getpixel((x, y))) / 3.0 for x in range(img.width) for y in range(img.height))


class FakeSock:
    """rev 33: a socket stand-in for LinkConn: sendall recorded, close does nothing."""

    def __init__(self):
        self.data = []

    def sendall(self, d):
        self.data.append(d)

    def close(self):
        pass


def unit_checks_v0914(path):
    """Rev 33 (v0.9.14, session 59, after test 68): the user's three changes - the strip in the current band's Pro-Q 4
    colour (black or white text, whichever reads better), key 8 = "Standard" / "Dynamics" without the green, the third
    Quit button "Quit FabPL and the HUI MIDI Port" (QUIT_BOTH) - and the log text fixes: no LINK LOST after the app's
    own STOP, the link's advice not doubled, FabPL.app logs only the SD+ help, the texts name FabPL.app."""
    p = load(path, "kl", "v0.5")
    from PIL import Image, ImageDraw, ImageFont
    pics = p.Pics({"Image": Image, "ImageDraw": ImageDraw, "ImageFont": ImageFont})
    src = open(path, encoding="utf-8").read().split("\n")
    # KL1 lines 291-293, checked; lines 288-290 unchanged
    check("KL1 lines 291-293 = QUIT_BOTH / STRIP_BAND_COLOUR True / MODE_KEY_FONT 22; lines 288-290 unchanged; settings "
          "pass", src[290].startswith('QUIT_BOTH = "%s"' % QUIT_BOTH_TEXT) and
          src[291].startswith("STRIP_BAND_COLOUR = True ") and src[292].startswith("MODE_KEY_FONT = 22 ") and
          src[287].startswith("GUIDE_WIDTH = 680 ") and src[288].startswith("GUIDE_FONT = 13 ") and
          src[289].startswith("LINK_START_S = 5.0 ") and p.QUIT_BOTH == QUIT_BOTH_TEXT and p.settings_problems() == [],
          (src[287:293], p.settings_problems()))
    for name, line, bads in (("QUIT_BOTH", 291, ("", "   ", "x" * 61, None, 3)),
                             ("STRIP_BAND_COLOUR", 292, (1, 0, "yes", None)),
                             ("MODE_KEY_FONT", 293, (11, 27, 22.0, True, "22", None))):
        good = getattr(p, name)
        for bad in bads:
            setattr(p, name, bad)
            probs = p.settings_problems()
            setattr(p, name, good)
            check("KL1 %s = %r refused, line %d named" % (name, bad, line),
                  any("%s (line %d)" % (name, line) in x for x in probs), probs)
    # KL2 text_on / blend
    inks = [p.text_on(p.band_colour(n)) for n in range(1, 25)]
    white = [n for n, c in enumerate(inks, 1) if c == (255, 255, 255)]
    check("KL2 text_on: black on every band colour except bands 5 and 13 (white)", white == [5, 13] and
          all(c in ((0, 0, 0), (255, 255, 255)) for c in inks), white)
    worst = min(wcag_contrast(p.text_on(p.band_colour(n)), p.band_colour(n)) for n in range(1, 25))
    check("KL2 every band's text reads at 4.5 : 1 or better (WCAG AA)", worst >= 4.5, round(worst, 2))
    check("KL2 text_on: black ground = white text, white ground = black; blend halfway / same colour",
          p.text_on((0, 0, 0)) == (255, 255, 255) and p.text_on((255, 255, 255)) == (0, 0, 0) and
          p.blend((0, 0, 0), (200, 100, 50), 0.5) == (100, 50, 25) and p.blend((10, 20, 30), (10, 20, 30), 0.7) ==
          (10, 20, 30), (p.blend((0, 0, 0), (200, 100, 50), 0.5),))
    # KL3 the strip in the current band's colour: looks, pictures, busy, the setting off, AudioSuite, the picker
    r = rig5(p)
    _, f1, _ = r.app.looks(r.clock.t)
    check("KL3 ready on band 1: the 4 fields carry band 1's strip colour (look[7]; rev 34: strip_colour); look[6] (the "
          "picker's) None",
          len(f1) == 4 and all(len(f) == 8 and f[6] is None and f[7] == p.strip_colour(1) for f in f1), f1)
    r5 = rig5(p, band=5)
    _, f5, _ = r5.app.looks(r5.clock.t)
    check("KL3 on band 5: band 5's strip colour", len(f5) == 4 and all(f[7] == p.strip_colour(5) for f in f5),
          [f[6:] for f in f5])
    img1, img5 = pics.field(f1[1]), pics.field(f5[1])
    check("KL3 band 1's picture: ground = its strip colour, the value text black",
          near(pixel(img1, (190, 10)), p.strip_colour(1), 12)
          and darkest(img1, (10, 27, 150, 70)) < 40, (pixel(img1, (190, 10)), darkest(img1, (10, 27, 150, 70))))
    check("KL3 band 5's picture: ground = its strip colour, the value text white",
          near(pixel(img5, (190, 10)), p.strip_colour(5), 12)
          and peak(img5, (10, 27, 150, 70)) > 215, (pixel(img5, (190, 10)), peak(img5, (10, 27, 150, 70))))
    busy = pics.field(f1[1][:4] + ("busy",) + f1[1][5:])
    half = sum(p.blend((0, 0, 0), p.strip_colour(1), 0.5)) / 3.0
    d = darkest(busy, (10, 27, 150, 70))
    check("KL3 a waiting field (busy, e.g. while Fine aims): the value dimmed halfway to the ground, not black",
          abs(d - half) <= 30 and d > 20, (d, half))       # rev 34: > 20 (was 40): the darker ground's JPEG edges
    p.STRIP_BAND_COLOUR = False
    _, foff, _ = r.app.looks(r.clock.t)
    p.STRIP_BAND_COLOUR = True
    check("KL3 STRIP_BAND_COLOUR False: the fields as in v0.9.13 (6 items), the picture dark (COLOURS field)",
          len(foff) == 4 and all(len(f) == 6 for f in foff) and
          near(pixel(pics.field(foff[1]), (190, 10)), p.COLOURS["field"], 12), [len(f) for f in foff])
    ra = rig_as(p, order=("as", "ins", "edit"))
    ra.run(0.6)
    _, fa, _ = ra.app.looks(ra.clock.t)
    sb = ra.app.suite["band"] if ra.app.suite else None
    check("KL3 AudioSuite mode: the fields carry the AudioSuite band's strip colour", sb is not None and len(fa) == 4 and
          all(len(f) == 8 and f[7] == p.strip_colour(sb) for f in fa), (sb, [f[6:] for f in fa]))
    r.key(2)
    r.run(0.05)
    _, pf, _ = r.app.looks(r.clock.t)
    check("KL3 the Bands picker unchanged: no strip colour (look[7]) on its fields", r.app.picker is not None and
          all(len(f) <= 7 for f in pf), [len(f) for f in pf])
    # KL4 key 8: names the mode, dark when ready, MODE_KEY_FONT, not cut off; held / busy / red as before
    r = rig5(p)
    k8 = r.app.looks(r.clock.t)[2][7]
    pic = pics.key(k8)
    check("KL4 key 8 ready: ('Standard', '', 'key', None, MODE_KEY_FONT); the picture dark (COLOURS key), not green",
          k8 == ("Standard", "", "key", None, p.MODE_KEY_FONT) and near(pixel(pic, (5, 5)), p.COLOURS["key"], 12) and
          not near(pixel(pic, (5, 5)), p.COLOURS["ready"], 20), (k8, pixel(pic, (5, 5))))
    r.key(8)
    r.run(0.3)
    kd = r.app.looks(r.clock.t)[2][7]
    check("KL4 tap = Dynamics: key 8 ('Dynamics', '', 'key')", r.app.mode == "dynamics" and
          kd[:3] == ("Dynamics", "", "key"), kd)
    for look in (k8, kd):
        img = pics.key(look)
        check("KL4 '%s' fits its key: nothing drawn in the last 8 px (at 26 px 'Dynamics' is 116 px and is cut off)" %
              look[0], peak(img, (p.KEY_PX - 8, 20, p.KEY_PX, 75)) < 80 and
              pics.font(p.MODE_KEY_FONT).getlength(look[0]) + 12 <= p.KEY_PX - 8,
              (peak(img, (p.KEY_PX - 8, 20, p.KEY_PX, 75)), pics.font(p.MODE_KEY_FONT).getlength(look[0])))
    r.hold(8, True)
    r.run(0.5)
    kh = r.app.looks(r.clock.t)[2][7]
    r.run(0.7)
    kf = r.app.looks(r.clock.t)[2][7]
    r.hold(8, False)
    r.run(0.2)
    check("KL4 held: 'hold: Fab Q4', then 'Fab Q4' after 1 s, 'down'; the mode stays", kh[1:3] == ("hold: Fab Q4", "down")
          and kf[1:3] == ("Fab Q4", "down") and r.app.mode == "dynamics", (kh, kf, r.app.mode))
    r = rig5(p)
    r.app.status = lambda t: ("busy", "Band change", "to band 2")
    kb = r.app.looks(r.clock.t)[2][7]
    r.app.status = lambda t: ("red", "Restart Pro Tools", "quit Pro Tools, start it again")
    kc = r.app.looks(r.clock.t)[2][7]
    p.CALM = False
    kr = r.app.looks(r.clock.t)[2][7]
    p.CALM = True
    check("KL4 busy = dark ('key'; rev 45, v0.9.26 - was amber: the user, session 70); NOT READY calm = dark ('key'); "
          "CALM False = red; the label stays 'Standard'", kb[:3] == ("Standard", "", "key") and kc[2] == "key" and
          kr[2] == "red", (kb, kc, kr))
    # KL5 the app's own STOP: the link's going away is not reported; without a STOP it is
    got = {}
    for stop, sock_at_stop in (("sent", True), ("none", True), ("not sent", False)):
        events = []
        c = p.LinkConn(path=os.path.join(BENCH_TMP, "fabpl_kl_none.sock"))
        c.notify = lambda what, text, ev=events: ev.append((what, text))
        c.sock = FakeSock() if sock_at_stop else None
        sent = c.stop_link() if stop != "none" else None
        c.sock = FakeSock()
        c.lost("the link closed the connection")
        got[stop] = (sent, c.stop_sent, events)
    check("KL5 after the app's STOP (sent): the link's going away is not reported", got["sent"] == (True, True, []),
          got["sent"])
    check("KL5 no STOP, or a STOP that could not be sent: the loss is reported as before",
          got["none"] == (None, False, [("lost", "the link closed the connection")]) and
          got["not sent"] == (False, False, [("lost", "the link closed the connection")]), (got["none"], got["not sent"]))
    # KL6 the LINK LOST line: the link's own advice not doubled; a bare reason gets the full advice
    quit_text = "the FabPL link quit - Pro Tools lost its console; start the link again, then restart Pro Tools"
    lost = {}
    for bundle in (True, False):
        p.BUNDLE[0] = bundle
        r = Rig(p)
        r.ready(2.0)
        r.app.on_link("lost", quit_text, r.clock.t)
        r.app.on_link("lost", "the link closed the connection", r.clock.t)
        lost[bundle] = [x.split("] ", 1)[-1] for x in open(os.path.join(r.tmp, "log.txt"), encoding="utf-8").read()
                        .splitlines() if "FabPL LINK LOST" in x]
    p.BUNDLE[0] = False
    how_app = "quit FabPL and open it again: it starts the link"
    check("KL6 FabPL.app: the link's quit text once + how to start the link; a bare reason = the full advice",
          lost[True] == ["FabPL LINK LOST: %s (to start the link: %s) - this app connects again by itself." % (
              quit_text, how_app), "FabPL LINK LOST: the link closed the connection. Pro Tools lost its console. Start "
              "the link again (%s), then restart Pro Tools - this app connects again by itself." % how_app], lost[True])
    check("KL6 Terminal: the same with the link's run line; 'Pro Tools lost its console' once per line",
          len(lost[False]) == 2 and all(x.count("Pro Tools lost its console") == 1 and x.count("restart Pro Tools") == 1
                                        and p.LINK_RUN_LINE in x for x in lost[False]), lost[False])
    # KL7 the texts name who must be allowed: FabPL.app or Terminal
    named = {}
    for bundle in (True, False):
        p.BUNDLE[0] = bundle
        try:
            p.Ax({"pids": lambda: []}).windows()
            why = None
        except p.AxProblem as exc:
            why = str(exc)
        r = Rig(p)
        r.app.front_app = lambda: None
        p.REQUIRE_PRO_TOOLS_FRONT = True
        r.app.front_cache = (-1e9, True)
        r.app.front_ok(r.clock.t)
        p.REQUIRE_PRO_TOOLS_FRONT = False
        said = [x.split("] ", 1)[-1] for x in open(os.path.join(r.tmp, "log.txt"), encoding="utf-8").read().splitlines()
                if "front app cannot be read" in x]
        named[bundle] = (why, said, p.open_failure_text(Exception("open failed"), "not permitted").split("\n")[1])
    p.BUNDLE[0] = False
    check("KL7 FabPL.app: Pro Tools' windows unreadable / the front app unreadable / Input Monitoring name Fabulous Plus "
          "Link", named[True] == (
              "Pro Tools' windows cannot be read (Pro Tools not found, or Fabulous Plus Link not allowed under "
              "Accessibility)", ["(The front app cannot be read - REQUIRE_PRO_TOOLS_FRONT is ignored. macOS: Privacy & "
                                 "Security > Accessibility must allow Fabulous Plus Link.)"],
              "macOS blocked it. Open System Settings > Privacy & Security > Input Monitoring, switch Fabulous Plus "
              "Link on, then open FabPL again."), named[True])
    check("KL7 Terminal: the same texts name Terminal (as before)", named[False] == (
        "Pro Tools' windows cannot be read (Pro Tools not found, or Terminal not allowed under Accessibility)",
        ["(The front app cannot be read - REQUIRE_PRO_TOOLS_FRONT is ignored. macOS: Privacy & Security > "
         "Accessibility must allow Terminal.)"],
        "macOS blocked it. Open System Settings > Privacy & Security > Input Monitoring, switch Terminal on, quit "
        "Terminal (Cmd+Q), open it again and start the app again."), named[False])
    # KL8 the version
    check("KL8 %s" % VERSION, p.VERSION == VERSION, p.VERSION)          # rev 34: the literal moved to KM5


def unit_checks_v0915(path):
    """Rev 34 (v0.9.15, session 60, after test 69): the user - "Band 1 to 8 is are too bright on the strip as background
    colors. The circles on the band picker are perfect though." / "The colors from 9 and up seem more muted. Please lower
    the instenisty for 1-8 a bit." -> line 294 STRIP_DIM_1_8 = 0.25: the strip's ground for bands 1-8 = the band's
    Pro-Q 4 colour mixed a quarter toward black (strip_colour); 9-24 and the picker as before."""
    p = load(path, "km", "v0.5")
    from PIL import Image, ImageDraw, ImageFont
    pics = p.Pics({"Image": Image, "ImageDraw": ImageDraw, "ImageFont": ImageFont})
    src = open(path, encoding="utf-8").read().split("\n")
    # KM1 line 294, checked; lines 291-293 unchanged; LAST_APP / BUNDLE / EVENT_NAMES one line down
    check("KM1 line 294 = STRIP_DIM_1_8 = 0.25; lines 291-293 unchanged; settings pass (rev 35: LAST_APP & co. = KN1)",
          src[293].startswith("STRIP_DIM_1_8 = 0.25 ") and
          src[290].startswith('QUIT_BOTH = "%s"' % QUIT_BOTH_TEXT) and src[291].startswith("STRIP_BAND_COLOUR = True ")
          and src[292].startswith("MODE_KEY_FONT = 22 ") and p.STRIP_DIM_1_8 == 0.25 and
          p.settings_problems() == [], (src[290:297], p.settings_problems()))
    for bad in (-0.1, 0.95, 1, True, False, "0.25", None):
        p.STRIP_DIM_1_8 = bad
        probs = p.settings_problems()
        p.STRIP_DIM_1_8 = 0.25
        check("KM1 STRIP_DIM_1_8 = %r refused, line 294 named" % (bad,),
              any("STRIP_DIM_1_8 (line 294)" in x for x in probs), probs)
    for good in (0, 0.0, 0.5, 0.9):
        p.STRIP_DIM_1_8 = good
        probs = p.settings_problems()
        p.STRIP_DIM_1_8 = 0.25
        check("KM1 STRIP_DIM_1_8 = %r accepted" % (good,), probs == [], probs)
    # KM2 strip_colour: 1-8 a quarter darker (each channel x 0.75, rounded), 9-24 as Pro-Q 4, no band = None
    want = {1: (57, 168, 52), 2: (45, 110, 168), 3: (148, 44, 169), 4: (185, 33, 38), 5: (72, 34, 181),
            6: (140, 191, 42), 7: (26, 139, 190), 8: (7, 191, 132)}
    got = {n: p.strip_colour(n) for n in range(1, 9)}
    check("KM2 strip_colour bands 1-8 = Pro-Q 4's colour x 0.75 (the bench's own numbers)", got == want, got)
    check("KM2 strip_colour bands 9-24 = Pro-Q 4's colour unchanged (already muted)",
          all(p.strip_colour(n) == p.band_colour(n) for n in range(9, 25)),
          [n for n in range(9, 25) if p.strip_colour(n) != p.band_colour(n)])
    check("KM2 strip_colour: no band 0 / 25 / None", [p.strip_colour(n) for n in (0, 25, None)] == [None] * 3)
    p.STRIP_DIM_1_8 = 0.5
    half = (p.strip_colour(1), p.strip_colour(8), p.strip_colour(9))
    p.STRIP_DIM_1_8 = 0
    none = [p.strip_colour(n) for n in range(1, 9)]
    p.STRIP_DIM_1_8 = 0.25
    check("KM2 line 294 is used: 0.5 = half (band 1 (38, 112, 35), band 8 (4 or 5, 128, 88)), band 9 unchanged; 0 = "
          "Pro-Q 4's colours", half[0] == (38, 112, 35) and half[1][1:] == (128, 88) and half[1][0] in (4, 5) and
          half[2] == p.band_colour(9) and none == [p.band_colour(n) for n in range(1, 9)], (half, none))
    # KM3 every band's strip text reads: black or white, >= 4.5 : 1; which bands get white
    inks = [p.text_on(p.strip_colour(n)) for n in range(1, 25)]
    white = [n for n, c in enumerate(inks, 1) if c == (255, 255, 255)]
    worst = min(wcag_contrast(p.text_on(p.strip_colour(n)), p.strip_colour(n)) for n in range(1, 25))
    check("KM3 the strip's text: white on bands 2, 3, 4, 5 and 13, black on the rest; every band >= 4.5 : 1",
          white == [2, 3, 4, 5, 13] and worst >= 4.5, (white, round(worst, 2)))
    # KM4 the looks + pictures: band 4 (now white text) and band 9 (unchanged); the picker keeps the full colours
    r4 = rig5(p, band=4)
    _, f4, _ = r4.app.looks(r4.clock.t)
    img4 = pics.field(f4[1])
    check("KM4 band 4: fields carry (185, 33, 38), the picture's ground so, the value text white",
          all(f[7] == (185, 33, 38) for f in f4) and near(pixel(img4, (190, 10)), (185, 33, 38), 12) and
          peak(img4, (10, 27, 150, 70)) > 215, ([f[7] for f in f4], pixel(img4, (190, 10))))
    r9 = rig5(p, used=(1, 2, 9), band=9)
    _, f9, _ = r9.app.looks(r9.clock.t)
    check("KM4 band 9: fields carry Pro-Q 4's #6cb565 unchanged", all(f[7] == (108, 181, 101) for f in f9),
          [f[7] for f in f9])
    r = rig5(p)
    r.key(2)
    r.run(0.05)
    keys = r.app.looks(r.clock.t)[2]
    check("KM4 the Bands picker: its keys still carry Pro-Q 4's full colours (band 1 #4ce046, band 2 #3c93e0)",
          r.app.picker is not None and keys[0][3] == (76, 224, 70) and keys[1][3] == (60, 147, 224),
          (keys[0], keys[1]))
    # KM5 the version
    check("KM5 %s" % VERSION, p.VERSION == VERSION, p.VERSION)          # rev 35: the literal moved to KN7


def unit_checks_v0916(path):
    """Rev 35 (v0.9.16, session 60, the user: "Do 3" = the two small things): (a) the red note and the guide's step 8
    also say what to do when the switch is on already (a stale entry: remove it with -, reopen); the note takes two
    lines; (b) no Accessibility at start = the app asks macOS again every AX_RECHECK_S (line 295) without its question
    and starts AX, Fine's pointer and the AX thread when it is allowed - no reopen."""
    p = load(path, "kn", "v0.5")
    src = open(path, encoding="utf-8").read().split("\n")
    # KN1 line 295, checked; LAST_APP / BUNDLE / EVENT_NAMES on 296-298; lines 291-294 unchanged
    check("KN1 line 295 = AX_RECHECK_S = 3.0; lines 291-294 unchanged; LAST_APP / BUNDLE / EVENT_NAMES on 296-298; "
          "settings pass", src[294].startswith("AX_RECHECK_S = 3.0 ") and
          src[290].startswith('QUIT_BOTH = "%s"' % QUIT_BOTH_TEXT) and src[291].startswith("STRIP_BAND_COLOUR = True ")
          and src[292].startswith("MODE_KEY_FONT = 22 ") and src[293].startswith("STRIP_DIM_1_8 = 0.25 ") and
          src[298].startswith("LAST_APP = ") and src[299].startswith("BUNDLE = ") and      # rev 41: v0.9.22's 3 lines
          src[300].startswith("EVENT_NAMES = ") and p.settings_problems() == [], (src[290:301], p.settings_problems()))
    for bad in (-1, 0.4, 61, True, False, "3", None):
        p.AX_RECHECK_S = bad
        probs = p.settings_problems()
        p.AX_RECHECK_S = 3.0
        check("KN1 AX_RECHECK_S = %r refused, line 295 named" % (bad,),
              any("AX_RECHECK_S (line 295)" in x for x in probs), probs)
    for good in (0, 0.5, 3, 60.0):
        p.AX_RECHECK_S = good
        probs = p.settings_problems()
        p.AX_RECHECK_S = 3.0
        check("KN1 AX_RECHECK_S = %r accepted" % (good,), probs == [], probs)
    # KN2 make_ax(prompt=False): the plain check only (macOS' question once per start); line 295 = 0: the old advice
    results = {}
    for bundle, trusted, prompt, recheck in ((True, False, False, 3.0), (True, True, False, 3.0),
                                             (True, False, True, 0)):
        calls = []
        p.BUNDLE[0] = bundle
        p.AX_TRUST[0] = None
        p.AX_RECHECK_S = recheck
        old = sys.modules.get("ApplicationServices", "absent")
        sys.modules["ApplicationServices"] = fake_app_services(trusted, calls, False)
        try:
            ax, why = p.make_ax(prompt=prompt)
        finally:
            if old == "absent":
                sys.modules.pop("ApplicationServices", None)
            else:
                sys.modules["ApplicationServices"] = old
        results[(bundle, trusted, prompt)] = (ax, why, list(calls), p.AX_TRUST[0])
    p.BUNDLE[0] = False
    p.AX_TRUST[0] = None
    p.AX_RECHECK_S = 3.0
    ax, why, calls, trust = results[(True, False, False)]
    check("KN2 FabPL.app, asked again, not allowed: the plain check only (no question), no Ax, nothing 'asked', AX_TRUST "
          "False", ax is None and calls == [("plain",)] and why == "Fabulous Plus Link is not allowed under System "
          "Settings > Privacy & Security > Accessibility" and trust is False, (why, calls, trust))
    ax, why, calls, trust = results[(True, True, False)]
    check("KN2 FabPL.app, asked again, allowed now: an Ax, the plain check only, AX_TRUST True (the note turns normal)",
          isinstance(ax, p.Ax) and why is None and calls == [("plain",)] and trust is True, (ax, why, calls, trust))
    ax, why, calls, trust = results[(True, False, True)]
    check("KN2 line 295 = 0 (never ask again): the start's advice = quit and open again (as v0.9.13)", ax is None and
          why == "Fabulous Plus Link is not allowed under System Settings > Privacy & Security > Accessibility (macOS "
          "was asked to show its question: switch Fabulous Plus Link on there, then quit FabPL and open it again)",
          why)

    # KN3 App.ax_recheck: every AX_RECHECK_S, then AX starts (Mode / Dynamics work), no more asking
    def rig_no_ax():
        r = Rig(p)
        r.axw = FakeAxWorld5(r.sim, clock=r.clock)
        for b in range(1, 25):
            r.sim.band(b)["used"] = b in (1, 2, 3)
        r.app = p.App(r.sender, r.clock, r.log, front_app=lambda: r.front_name, ax=None)
        return r

    def log_of(r):
        return [x.split("] ", 1)[-1] for x in open(os.path.join(r.tmp, "log.txt"), encoding="utf-8").read().splitlines()]

    r = rig_no_ax()
    asked = []
    state = {"allow": False}

    def later():
        asked.append(r.clock.t)
        return (p.Ax(r.axw.api()), None, None, None, "Quartz missing (bench)") if state["allow"] else None
    r.app.ax_later = later
    r.ready(2.0)
    t0 = r.clock.t
    r.run(7.0)
    r.app.toggle_mode(r.clock.t)
    gaps = [round(b - a, 3) for a, b in zip(asked, asked[1:])]
    check("KN3 not allowed: macOS asked again every 3 s (no AX, the app stays in Standard mode)", len(asked) >= 2 and
          all(abs(g - 3.0) <= 0.02 for g in gaps) and r.app.ax is None and r.app.mode == "standard",
          (len(asked), asked[:4], gaps[:4], t0))              # (short: a long detail fills the copy runner's pipe)
    state["allow"] = True
    r.run(3.1)
    n = len(asked)
    lines = log_of(r)
    ready = [x for x in lines if x.startswith("AX: ready now")]
    check("KN3 allowed: AX + a stepper (the bench: unthreaded) start, ax_later is dropped; one log line + one event",
          r.app.ax is not None and r.app.stepper is not None and not r.app.stepper.threaded and r.app.ax_later is None
          and ready == ["AX: ready now - Terminal was allowed under Accessibility while FabPL ran: the Band Picker, "
                        "Range, Shape, Dynamics (Fine: Quartz missing (bench) - 1 HUI unit per click) work without a "
                        "reopen"]
          and any("Accessibility allowed - AX ready" in e["text"] for e in r.app.events), (ready, n))
    r.run(7.0)
    r.app.toggle_mode(r.clock.t)
    r.run(0.3)
    check("KN3 after that: no more asking; the Mode key goes to Dynamics (it needed AX)", len(asked) == n and
          r.app.mode == "dynamics", (len(asked), n, r.app.mode))
    r = rig_no_ax()
    mouse, screen = object(), object()
    r.app.ax_later = lambda: (p.Ax(r.axw.api()), mouse, screen, None, None)
    r.ready(2.0)
    r.run(3.1)
    ready = [x for x in log_of(r) if x.startswith("AX: ready now")]
    check("KN3 with Fine's pointer: the app takes the pointer + screen too; the line says Fine by scrolls",
          r.app.mouse is mouse and r.app.screen is screen and ready == [
              "AX: ready now - Terminal was allowed under Accessibility while FabPL ran: the Band Picker, Range, Shape, "
              "Dynamics and Fine by scrolls work without a reopen"], (r.app.mouse, ready))
    # KN4 not while Fine is held; never with line 295 = 0; never when AX was there from the start
    r = rig_no_ax()
    held = []
    r.app.ax_later = lambda: held.append(r.clock.t)
    r.ready(2.0)
    r.app.fine = True
    r.run(7.0)
    during = len(held)
    r.app.fine = False
    r.run(0.2)
    check("KN4 Fine held: no asking (that hold keeps its HUI Fine); let go: asked at once", during == 0 and
          len(held) == 1, (during, len(held), held[:3]))
    p.AX_RECHECK_S = 0
    r = rig_no_ax()
    never = []
    r.app.ax_later = lambda: never.append(r.clock.t)
    r.ready(2.0)
    r.run(10.0)
    p.AX_RECHECK_S = 3.0
    r5 = rig5(p)
    r5.app.ax_later = lambda: never.append(-1)
    r5.run(7.0)
    check("KN4 line 295 = 0: never asked; AX there from the start: never asked", never == [], (len(never), never[:3]))
    # KN5 asking fails: one line, no more tries, the app runs on
    r = rig_no_ax()
    boom = []

    def fails():
        boom.append(r.clock.t)
        raise RuntimeError("boom")
    r.app.ax_later = fails
    r.ready(2.0)
    r.run(10.0)
    lines = log_of(r)
    check("KN5 asking again fails: one log line, no more tries, the app runs on", len(boom) == 1 and
          r.app.ax_later is None and [x for x in lines if "asking macOS again failed" in x] == [
              "AX: asking macOS again failed (RuntimeError('boom')) - no more tries; quit FabPL and open it again"] and
          r.status()[0] == "ready", (len(boom), boom[:3], r.status()))
    # KN6 the window's note follows: red on two lines while not allowed, the normal note on one line once allowed
    got = {}
    for fail in (None, "wrappingLabelWithString_"):
        p.PORTS = "link"
        p.BUNDLE[0] = True
        p.AX_TRUST[0] = False
        gw = GuiWorld(fail=fail)
        AK, FD = fake_appkit(gw)
        gui = p.MenuBar(AK, FD, lambda: None, threading.Event(), ListLog())
        gui.build()
        f = gui.note.frame
        before = (gui.note.text, gui.note.colour, (f.origin.x, f.origin.y, f.size.width, f.size.height),
                  getattr(gui.note, "wrapping", False))
        p.AX_TRUST[0] = True
        gui.tick()
        f = gui.note.frame
        after = (gui.note.text, gui.note.colour, (f.origin.x, f.origin.y, f.size.width, f.size.height))
        got[fail] = (before, after)
        gui.close()
    p.PORTS = "own"
    p.BUNDLE[0] = False
    p.AX_TRUST[0] = None
    check("KN6 the note: not allowed = red, two lines, a wrapping label; allowed later = the start note, grey, one line "
          "(the next tick - the view itself unchanged)", got[None] == (
              (p.START_NOTE_NO_AX, "systemRedColor", (12, 40, 436, 32), True),
              (p.START_NOTE_APP, "secondaryLabelColor", (12, 44, 436, 18))), got[None])
    check("KN6 no wrapping label (it fails): a plain label, the same texts and frames", got["wrappingLabelWithString_"] ==
          ((p.START_NOTE_NO_AX, "systemRedColor", (12, 40, 436, 32), False),
           (p.START_NOTE_APP, "secondaryLabelColor", (12, 44, 436, 18))), got["wrappingLabelWithString_"])
    # KN7 the version
    check("KN7 %s" % VERSION, p.VERSION == VERSION, p.VERSION)          # rev 36: the literal moved to KO12


def e2e_checks_v0916(path):
    """Rev 35: the real run() (real threads): no AX at start, macOS allows it 0.4 s later (line 295 at 0.5 s) - run()'s
    ax_later asks without the question, starts the AX thread; the Mode key then goes to Dynamics and a Dynamics knob
    step runs on that thread."""
    holder = {"allow": False}
    prompts = []
    world = World()

    def make_ax(prompt=True):
        prompts.append(prompt)
        if not holder["allow"]:
            return None, "Terminal is not allowed under System Settings > Privacy & Security > Accessibility"
        w5 = FakeAxWorld5(world.sim)
        for b in range(1, 25):
            world.sim.band(b, "TR 1")["used"] = b <= 3
        holder["w5"] = w5
        return holder["mod"].Ax(w5.api()), None

    def key(n):
        return lambda w, m: (w.deck.key_cb(w.deck, n - 1, True), w.deck.key_cb(w.deck, n - 1, False))

    def start_pt(w, m):
        w.sim.next_ping = time.perf_counter() + 0.02
        w.sim.at(0.01, [])
        w.pt_on = True

    def allow(w, m):
        holder["mod"] = m
        holder["allow"] = True

    turn = lambda k, n: (lambda w, m: w.deck.dial_cb(w.deck, k - 1, EnumLike("TURN"), n))
    r = run_main(path, [0.3, start_pt, wait_ready(3.0), key(8), 0.4, allow, 1.3, key(8), 0.6, turn(1, 1), 0.6, "q"],
                 pt_on=False, layout="v0.5", world=world, patch={"make_ax": make_ax, "AX_RECHECK_S": 0.5})
    w5 = holder.get("w5")
    log = r.log
    i_ready = log.find("AX: ready now - Terminal was allowed under Accessibility while FabPL ran")
    i_needs = log.find("MODE: Dynamics mode needs AX (Terminal allowed")
    i_dyn = log.find("MODE: DYNAMICS")
    check("KN8 real run: AX not allowed at start (asked with the question), then asked again without it until allowed",
          prompts[:1] == [True] and len(prompts) >= 2 and all(x is False for x in prompts[1:]) and i_ready > 0,
          (prompts, log[-600:]))
    check("KN8 real run: the Mode key needed AX before, goes to Dynamics after; the Dynamics knob step ran on the AX "
          "thread", 0 < i_needs < i_ready < i_dyn and w5 is not None and
          w5.stepped("Band 1 Dynamic Range") == ["AXIncrement"] and
          all("(run)" in n for (tr, nm, a), n in zip(w5.steps, w5.threads) if nm == "Band 1 Dynamic Range") and
          "APP ERROR" not in log, (i_needs, i_ready, i_dyn, w5 and w5.stepped("Band 1 Dynamic Range"), log[-600:]))


KO_LEFT_OUT = ("VERSION", "APP_NAME", "CLIENT_NAME", "PORT_TO_PRO_TOOLS", "PORT_FROM_PRO_TOOLS", "LINK_SOCKET",
               "LINK_PROTOCOL", "LINK_RUN_LINE", "LOG_FILE", "RUN_LINE", "INSTALL_LINE", "QUARTZ_LINE", "LAST_APP", "BUNDLE")
KO_WINDOW = ("GUIDE_TEXT", "GUIDE_TEXT_APP", "GUI_COLOURS", "GUI_KIND_WORDS", "START_NOTE", "START_NOTE_APP",
             "START_NOTE_NO_AX")


def ko_module(path, tag, sup=None):
    """rev 36: a fresh app module as shipped (rev 40: layout "shipped", PORTS "link"), its SUPPORT_DIR in a new temp
    folder, and a subprocess whose Popen only records (never a real TextEdit window; a check that needs the calls sets
    its own)."""
    p = load(path, tag, "shipped")
    p.subprocess = SubprocessProxy(lambda a, **kw: None)
    p.PORTS = "link"
    p.SUPPORT_DIR = sup or os.path.join(tempfile.mkdtemp(prefix="fabpl_ko_"), "Support", "Fabulous Plus Link")
    return p


def ko_line(text, start):
    """The 1-based number of the first line of text that starts with start (None = no such line)."""
    for n, line in enumerate(text.split("\n"), 1):
        if line.startswith(start):
            return n
    return None


def unit_checks_v0917(path):
    """Rev 36 (v0.9.17, session 62, S7 step 1 = the standalone FabPL.app for other Macs; the user's decisions of session
    61): (a) the STANDALONE (bundle + fabpl.py inside the .app) keeps its log in ~/Library/Logs/Fabulous Plus Link and
    the link's socket + settings.txt in ~/Library/Application Support/Fabulous Plus Link - Terminal and the alias build
    keep the source folder; (b) one link only: the port there but no link at this app's socket = refused (KO9, e2e); (c)
    settings.txt = every named setting but the ones left out (230), written from fabpl.py's lines with their comments,
    read with ast (nothing runs), kinds + settings_problems() checked; (d) a bad line = a dialog: "Reset to defaults"
    (the old file kept) / "Edit settings.txt" (TextEdit, FabPL does not start); the window's Settings + About buttons
    (standalone only); the About text's credits."""
    src = open(path, encoding="utf-8").read()
    lines = src.split("\n")
    p = ko_module(path, "ko1")
    # KO1 the lines: 33-298 where they were; the new names after line 298
    check("KO1 lines 33-295 unchanged (SWIPE 33, VERSION 99, AX_RECHECK_S 295); rev 41: v0.9.22's lines 296-298, "
          "EVENT_NAMES 301; the S7 block from 302",
          lines[32].startswith("SWIPE_IN_FROM_RIGHT = ") and lines[98] == 'VERSION = "%s"' % VERSION and
          lines[294].startswith("AX_RECHECK_S = 3.0 ") and lines[295].startswith("WINDOW_HIDE_AFTER_S = 30 ") and
          lines[296].startswith("SD_RECHECK_S = 2.0 ") and lines[297].startswith("NOTCH = 5 ") and
          lines[300].startswith("EVENT_NAMES = ") and
          lines[301].startswith("# ---- v0.9.17 (S7)") and lines[302].startswith("STANDALONE = [False] "), lines[294:304])
    check("KO1 the places: ~/Library/Application Support/Fabulous Plus Link + ~/Library/Logs/Fabulous Plus Link; "
          "settings.txt; FreeType 2026", load(path, "ko1b").SUPPORT_DIR == "~/Library/Application Support/Fabulous "
          "Plus Link" and p.LOGS_DIR == "~/Library/Logs/Fabulous Plus Link" and p.SETTINGS_FILE == "settings.txt" and
          p.SETTINGS_TEMPLATE == "fabpl_settings.txt" and p.FREETYPE_YEAR == "2026", (p.LOGS_DIR, p.SETTINGS_FILE))
    # KO2 in_app_bundle + use_places
    d = tempfile.mkdtemp(prefix="fabpl_ko_")
    real = os.path.join(d, "fabpl.py")
    with open(real, "w") as f:
        f.write("# a stand-in\n")
    alias = os.path.join(d, "Fabulous Plus Link.app", "Contents", "Resources")
    os.makedirs(alias)
    os.symlink(real, os.path.join(alias, "fabpl.py"))
    got = [p.in_app_bundle(x) for x in (
        "/Applications/Fabulous Plus Link.app/Contents/Resources/lib/python312.zip/fabpl.pyc",
        "/Users/x/Code/FabPL/fabpl.py", "/x/Notes.app/fabpl.py", os.path.join(alias, "fabpl.py"))]
    check("KO2 in_app_bundle: inside an .app's Contents = True; a source folder, an .app outside Contents, the alias "
          "build (a link to the source folder) = False", got == [True, False, False, False], got)
    out = {}
    for bundle, inside in ((True, True), (True, False), (False, True)):
        m = load(path, "ko2", "v0.5")
        m.in_app_bundle = lambda x=None, inside=inside: inside
        out[(bundle, inside)] = (m.use_places(bundle), m.STANDALONE[0], m.LOG_FILE, m.LINK_SOCKET, m.link_log_name())
    check("KO2 use_places: the standalone (bundle + inside) = log in LOGS_DIR, socket in SUPPORT_DIR (= the link's), "
          "the link's log named in full", out[(True, True)] == (
              True, True, "~/Library/Logs/Fabulous Plus Link/fabpl_log.txt",
              "~/Library/Application Support/Fabulous Plus Link/fabpl_link.sock",
              "~/Library/Logs/Fabulous Plus Link/fabpl_link_log.txt"), out[(True, True)])
    want = bench_lines(path)                 # rev 42 (v0.9.23): this file's own folder
    check("KO2 the alias build and a Terminal start: this file's folder (v0.9.23)", out[(True, False)] == out[
        (False, True)] == (False, False, want[1], want[0], "fabpl_link_log.txt"), out[(True, False)])
    # KO3 the names in settings.txt: lines 33-298 without the left-out ones, then the window texts
    order = [n.targets[0].id for n in ast.parse(src).body if isinstance(n, ast.Assign) and len(n.targets) == 1 and
             isinstance(n.targets[0], ast.Name)]
    want = [n for n in order[order.index("SWIPE_IN_FROM_RIGHT"):order.index("EVENT_NAMES") + 1] if n not in KO_LEFT_OUT]
    want += list(KO_WINDOW)
    names = p.settings_names()
    check("KO3 settings.txt holds 233 names in fabpl.py's order (lines 33-301 without the 14 left out, then the 7 "
          "window texts); not HELP_SD / HELP / ABOUT / the *_LINK texts / run-time state", names == want and
          len(names) == 233 and tuple(p.SETTINGS_LEFT_OUT) == KO_LEFT_OUT and not set(names) & {    # rev 41: 230 + 3
              "HELP_SD", "HELP", "ABOUT_TEXT", "GUIDE_TEXT_LINK", "START_NOTE_LINK", "GUI_OWNER", "GUI_CLASS", "AX_TRUST",
              "STANDALONE", "SUPPORT_DIR", "LOGS_DIR"}, (len(names), [n for n in names if n not in want][:5],
                                                         [n for n in want if n not in names][:5]))
    # KO4 the template from fabpl.py's text, and without it
    text = p.settings_template(src)
    found, problems = p.parse_settings(text)
    same = [n for n in names if n in found and found[n][0] == getattr(p, n)]
    check("KO4 the template from fabpl.py: every name once, no problem, every value = the shipped one, in order",
          problems == [] and len(found) == 233 and len(same) == 233 and
          [n for n, _ in sorted(found.items(), key=lambda x: x[1][1])] == names, (problems[:2], len(found), len(same)))
    heads = [ko_line(text, h) for h in ("# settings.txt - the settings of Fabulous Plus Link (FabPL), written by FabPL "
                                         + VERSION, "# ---- Settings (change only these)",
                                         "# ---- Measured values (change only when told)",
                                         "# ---- Names and limits (do not change)", "# ---- Window texts")]
    check("KO4 the head (version, how to change, rev 48: the backup - no question, nothing runs) and the four block "
          "headers, in order", heads[0] == 1 and None not in heads and heads == sorted(heads) and
          "nothing in this file runs as code" in text and '"settings backup.txt"' in text and "it\n# asks nothing" in
          text and "Reset to defaults" not in text and "Edit settings.txt" not in text, heads)
    check("KO4 fabpl.py's comments kept (line 53, the knob table's head); expressions written as their values; no "
          "left-out name, no path of this Mac (rev 42: the folder's name, ~/Desktop, %(folder)s); the guide between "
          "triple quotes",
          "\nBRIGHTNESS = 60                 # percent, keys and strip\n" in text and
          "\n#                 name        slow  fast  invert     (units per click" in text and
          "\nMAX_PAGE = 47   # band 24's page (47); pages 48-51 are not band pages\n" in text and
          "\nALLOWED_PORTS = (0, 2, 4, 5)\n" in text and "\nKEY_ACTION_NAMES = ('previous band'," in text and
          not any(ko_line(text, n + " = ") for n in KO_LEFT_OUT) and "~/Desktop" not in text and "%(folder)s" not in
          text and "/%s/" % os.path.basename(bench_folder(__file__)) not in text
          and '\nGUIDE_TEXT_APP = """Do this once - Pro Tools keeps it:\n1. ' in text, text[:200])
    bare = p.settings_template(None)
    found2, problems2 = p.parse_settings(bare)
    check("KO4 the template without fabpl.py (no comments): the same values, the block headers, no problem",
          problems2 == [] and len(found2) == 233 and all(found2[n][0] == getattr(p, n) for n in names) and
          "# ---- Settings (change only these) ----" in bare and "# ---- Names and limits (do not change) ----" in bare
          and "# percent" not in bare and "\nBRIGHTNESS = 60\n" in bare, problems2[:2])
    values, probs = p.settings_check(text)
    check("KO4 settings_check(template): no problem, the values = the shipped ones", probs == [] and
          all(values[n] == getattr(p, n) for n in names), probs[:2])

    # KO5 lines settings.txt cannot use: named by line, nothing of them used, the shipped values kept
    def check_text(extra, base=text, tag="ko5"):
        m = ko_module(path, tag)
        try:
            vals, prob = m.settings_check(base + extra)
        except Exception as exc:                 # a broken copy that crashes: a named FAIL, not a bench crash
            return m, {}, ["CRASH %s: %s" % (type(exc).__name__, exc)]
        return m, vals, m.problem_texts(prob)
    n0 = text.count("\n")
    m, vals, prob = check_text("BRIGHTNESS = (\n")
    check("KO5 a line Python cannot read: named, nothing of the file used", len(prob) == 1 and prob[0].startswith(
        "settings.txt line %d: Python cannot read the file here" % (n0 + 1)) and vals == {}, prob)
    bad = "FOO = 1\nVERSION = 'v9'\nBRIGHTNESS = 70\nBRIGHTNESS = int(60)\nimport os\nTICK_S += 1\n"
    m, vals, prob = check_text(bad, text.replace("\nBRIGHTNESS = 60 ", "\nBRIGHTNESS = 600 ").replace(
        "\nSHOW_KNOB_LINES = False", "\nSHOW_KNOB_LINES = 'yes'"))
    b = ko_line(text, "BRIGHTNESS = 60 ")
    check("KO5 every problem named with its line, in order: a kind, a range (settings_problems), unknown, fixed in the "
          "app, twice, not a plain value, import, +=; the shipped values kept",
          prob == ["settings.txt line %d: BRIGHTNESS must be a whole number from 5 to 100" % b,
                   "settings.txt line %d: SHOW_KNOB_LINES must be True or False (shipped: False)" % (b + 1),
                   "settings.txt line %d: FOO is not a FabPL setting (a typo?)" % (n0 + 1),
                   "settings.txt line %d: VERSION is not a FabPL setting - it is fixed in the app" % (n0 + 2),
                   "settings.txt line %d: BRIGHTNESS is here twice (first on line %d)" % (n0 + 3, b),
                   "settings.txt line %d: BRIGHTNESS is here twice (first on line %d)" % (n0 + 4, b),
                   "settings.txt line %d: only NAME = value lines (and # comments) belong in settings.txt" % (n0 + 5),
                   "settings.txt line %d: only NAME = value lines (and # comments) belong in settings.txt" % (n0 + 6)]
          and m.BRIGHTNESS == 60 and m.SHOW_KNOB_LINES is False, prob)
    m, vals, prob = check_text("BRIGHTNESS2 = int(60)\n", text.replace("\nBRIGHTNESS = 60 ", "\nBRIGHTNESS = int(60) "))
    check("KO5 a call is not a plain value (nothing runs)", prob == [
        "settings.txt line %d: BRIGHTNESS = ... is not a plain value (numbers, \"texts\", True / False, None, ( ), [ ], "
        "{ } only)" % b, "settings.txt line %d: BRIGHTNESS2 is not a FabPL setting (a typo?)" % (n0 + 1)], prob)
    kinds = (("BRIGHTNESS = 60 ", "BRIGHTNESS = \"60\" ", "BRIGHTNESS must be a whole number (shipped: 60)"),
             ("BRIGHTNESS = 60 ", "BRIGHTNESS = True ", "BRIGHTNESS must be a whole number (shipped: 60)"),
             ("BRIGHTNESS = 60 ", "BRIGHTNESS = 60.5 ", "BRIGHTNESS must be a whole number (shipped: 60)"),
             ('KNOB_GAIN =      ("Gain",       2,    8,  False)', 'KNOB_GAIN = ("Gain", 2, 8)',
              "KNOB_GAIN must be ( ... ) with 4 items (shipped: ('Gain', 2, 8, False))"),
             ('KNOB_GAIN =      ("Gain",       2,    8,  False)', 'KNOB_GAIN = ("Gain", 2, "8", False)',
              "KNOB_GAIN must be ( ... ) whose item 3 is a whole number (shipped: ('Gain', 2, 8, False))"),
             ('KEY_TITLES = {1: "Band Picker",', 'KEY_TITLES = {1: 5, 9: "Band Picker",',      # rev 44: v0.9.25
              "KEY_TITLES must be { ... } whose 1 is a text in quotes (shipped: {1: 'Band Picker', 2: 'Presets', 3: "
              "'On/Off', 4: 'Solo Ba...)"),                                             # rev 46: v0.9.27 'Solo Band'
             ('KEY_TITLES = {1: "Band Picker",', 'KEY_TITLES = {"1": "Band Picker",',
              "KEY_TITLES must be { ... } with keys like 1 (shipped: {1: 'Band Picker', 2: 'Presets', 3: 'On/Off', 4: "
              "'Solo Ba...)"),
             ("FINE_SPOT_RANGES = (30, 12)", "FINE_SPOT_RANGES = (30.0, 12)",
              "FINE_SPOT_RANGES must be ( ... ) whose item 1 is a whole number (shipped: (30, 12))"),
             ("RANGE_KEY_CYCLE = (12, 30, 3)", "RANGE_KEY_CYCLE = [12, 30, 3]",
              "RANGE_KEY_CYCLE must be ( ... ) (shipped: (12, 30, 3))"))
    for old, new, want_text in kinds:
        m, vals, prob = check_text("", text.replace("\n" + old, "\n" + new, 1))
        check("KO5 a wrong kind: %s" % new.strip(), len(prob) == 1 and prob[0].endswith(": " + want_text) and
              prob[0].startswith("settings.txt line %d: " % ko_line(text, old)), prob)
    m, vals, prob = check_text("", text.replace("\nLINK_START_S = 5.0", "\nLINK_START_S = 99", 1))
    check("KO5 settings_problems' own text without fabpl.py's '(line 290)'", prob == [
        "settings.txt line %d: LINK_START_S must be 1-30 seconds" % ko_line(text, "LINK_START_S = ")], prob)
    good = text.replace("\nBRIGHTNESS = 60 ", "\nBRIGHTNESS = 80 ").replace(
        '\nSWIPE_IN_FROM_RIGHT = "next band"', "\nSWIPE_IN_FROM_RIGHT = None").replace(
        "\nPROGRESS_AFTER_S = 2.0", "\nPROGRESS_AFTER_S = 3").replace('\nKNOB_4 = "shape"', '\nKNOB_4 = "slope"')
    m, vals, prob = check_text("", good)
    check("KO5 good changes used: 80, None for a swipe, a whole number for 2.0, Slope - in place after the check",
          prob == [] and m.BRIGHTNESS == 80 and m.SWIPE_IN_FROM_RIGHT is None and m.PROGRESS_AFTER_S == 3 and
          m.KNOB_4 == "slope", prob)

    # KO6 load_settings (rev 48: v0.9.29 - no question; a bad file = "settings backup.txt"): missing = written; changes
    # used + logged; bad lines / a file that cannot be read = backed up, a fresh file, the shipped values
    def counter():
        calls = []
        return calls, (lambda: calls.append(1) or True)
    m = ko_module(path, "ko6a")
    sp = m.settings_path()
    notes = m.load_settings(first=lambda: True)
    fresh = m.settings_text()
    check("KO6 no settings.txt: written (its folders made) with the shipped values = the template; start; said (rev "
          "47: + the first start's tested-with note; rev 48: 'First start of v0.9.29')",
          os.path.isfile(sp) and open(sp, encoding="utf-8").read() == fresh == text and notes == [
              "Settings: %s written with the shipped values (the window's Expert button opens it)" % sp,
              "First start of %s: the tested-with note shown - %s" % (VERSION, m.TESTED_WITH)] and
          sp.endswith(os.path.join("Support", "Fabulous Plus Link", "settings.txt")), notes)
    sup = m.SUPPORT_DIR
    m = ko_module(path, "ko6b", sup)
    with open(sp, "w", encoding="utf-8") as f:
        f.write(text.replace("\nBRIGHTNESS = 60 ", "\nBRIGHTNESS = 80 ").replace('5: "Fine", 6:', '5: "Tune", 6:', 1)
                .replace("\nAX_RECHECK_S = 3.0", "\n#AX_RECHECK_S = 3.0"))
    calls, first = counter()
    notes = m.load_settings(first=first)
    check("KO6 a changed settings.txt: used (80, key 5 'Tune'), the changes and a missing line said, no note, no backup",
          calls == [] and m.BRIGHTNESS == 80 and m.KEY_TITLES[5] == "Tune" and m.AX_RECHECK_S == 3.0 and
          not os.path.exists(os.path.join(os.path.dirname(sp), "settings backup.txt")) and
          notes == ["Settings: %s read - 2 changed from the shipped values: KEY_TITLES = %s, BRIGHTNESS = 80" % (
              sp, m.short_value(m.KEY_TITLES)),
                    "Settings: not in settings.txt - the shipped values are used: AX_RECHECK_S"], notes)
    check("KO6 the SD+ help follows the file's key titles (HELP_SD + HELP)", "5 Tune (hold)" in m.HELP_SD and
          "5 Tune (hold)" in m.HELP and "5 Fine (hold)" not in m.HELP_SD, m.HELP_SD[-120:])
    badfile = text.replace("\nBRIGHTNESS = 60 ", "\nBRIGHTNESS = 600 ") + "FOO = 1\n"
    m = ko_module(path, "ko6c")
    sp = m.settings_path()
    bk = os.path.join(os.path.dirname(sp), "settings backup.txt")
    os.makedirs(os.path.dirname(sp))
    with open(sp, "w", encoding="utf-8") as f:
        f.write(badfile)
    popened = []
    m.subprocess = SubprocessProxy(lambda a, **kw: popened.append(list(a)))
    calls, first = counter()
    notes = m.load_settings(first=first)
    texts = ["settings.txt line %d: BRIGHTNESS must be a whole number from 5 to 100" % b,
             "settings.txt line %d: FOO is not a FabPL setting (a typo?)" % (n0 + 1)]
    check("KO6 bad lines (rev 48): no question - the file kept as 'settings backup.txt' (unchanged), a fresh "
          "settings.txt, the shipped values, no note, nothing opened, said",
          os.path.isfile(bk) and open(bk, encoding="utf-8").read() == badfile and open(sp, encoding="utf-8").read() ==
          text and m.BRIGHTNESS == 60 and popened == [] and calls == [] and notes == [
              "Settings: %s has 2 problems:" % sp, "  " + texts[0], "  " + texts[1],
              "Settings: kept as \"settings backup.txt\" (the only backup - an older one is replaced); a fresh "
              "settings.txt written; FabPL starts with the shipped values"], notes)
    m = ko_module(path, "ko6d")
    sp = m.settings_path()
    bk = os.path.join(os.path.dirname(sp), "settings backup.txt")
    os.makedirs(os.path.dirname(sp))
    with open(sp, "wb") as f:
        f.write(b"BRIGHTNESS = 60\n\xff\xfe\n")
    calls, first = counter()
    notes = m.load_settings(first=first)
    check("KO6 a file that cannot be read as text (rev 48): said, kept as 'settings backup.txt' byte for byte, a fresh "
          "file, no note", len(notes) == 2 and notes[0].startswith("Settings: %s cannot be read (UnicodeDecodeError: " %
                                                                     sp) and
          notes[1].startswith("Settings: kept as \"settings backup.txt\"") and calls == [] and
          open(bk, "rb").read() == b"BRIGHTNESS = 60\n\xff\xfe\n" and open(sp, encoding="utf-8").read() == text, notes)
    with open(sp, "w") as f:
        f.write("mine\n")
    why = m.write_settings(sp)
    check("KO6 a fresh settings.txt is never written over a file that is there", why is not None and
          why.startswith("FileExistsError") and open(sp).read() == "mine\n", why)
    res = tempfile.mkdtemp(prefix="fabpl_ko_res_")
    with open(os.path.join(res, "fabpl_settings.txt"), "w", encoding="utf-8") as f:
        f.write("# FabPL.app's own copy\n")
    old_env = os.environ.get("RESOURCEPATH")
    try:
        os.environ["RESOURCEPATH"] = res
        shipped_copy = m.settings_text()
        os.environ["RESOURCEPATH"] = tempfile.mkdtemp(prefix="fabpl_ko_res_")
        no_copy = m.settings_text()
    finally:
        if old_env is None:
            os.environ.pop("RESOURCEPATH", None)
        else:
            os.environ["RESOURCEPATH"] = old_env
    check("KO6 a fresh file = FabPL.app's copy (Resources/fabpl_settings.txt); no copy there = made from fabpl.py",
          shipped_copy == "# FabPL.app's own copy\n" and no_copy == text, shipped_copy[:40])

    # KO7 rev 48 (v0.9.29): the settings dialog is gone - no question at start (part KZ checks the rest)
    check("KO7 rev 48: no settings dialog, no Reset to defaults / Edit settings.txt", not hasattr(p, "settings_dialog")
          and not hasattr(p, "SETTINGS_CHOICE_TEXT") and not hasattr(p, "reset_settings"), None)

    # KO8 the window: the standalone's Expert (was Settings, rev 38) + About buttons; Expert = TextEdit; About = credits
    m = ko_module(path, "ko8")
    m.STANDALONE[0] = True
    popened = []
    m.subprocess = SubprocessProxy(lambda a, **kw: popened.append(list(a)))
    gw = GuiWorld(answers=[1000])
    AK, FD = fake_appkit(gw)
    log = ListLog()
    gui = m.MenuBar(AK, FD, lambda: None, threading.Event(), log)
    gui.build()
    frames = [(b.frame.origin.x, b.frame.size.width) for b in gw.buttons]
    check("KO8 the standalone's window: HUI setup guide / Expert / About / Hide / Quit, side by side inside the window",
          [b.title for b in gw.buttons] == ["HUI setup guide", "Expert", "About", "Hide", "Quit"] and
          [b.action for b in gw.buttons] == ["fplGuide:", "fplSettings:", "fplAbout:", "fplHide:", "fplQuit:"] and
          frames[0][0] >= 8 and all(a[0] + a[1] + 2 <= c[0] for a, c in zip(frames, frames[1:])) and
          frames[-1][0] + frames[-1][1] <= m.MenuBar.W - 8 and all(w >= 64 for x, w in frames), frames)
    sp = m.settings_path()
    gw.press(gw.buttons[1])
    check("KO8 Expert: settings.txt written first (it was missing), opened in TextEdit, said in the log",
          os.path.isfile(sp) and popened == [["open", "-e", sp]] and log.lines[-1:] == [
              "(Expert in the window: %s opened in TextEdit - changes apply when FabPL opens again)" % sp],
          (popened, log.lines[-1:]))
    with open(sp, "w") as f:
        f.write("mine\n")

    def boom(a, **kw):
        raise OSError("no open")
    m.subprocess = SubprocessProxy(boom)
    gw.press(gw.buttons[1])
    check("KO8 Expert again: the file kept; TextEdit failing = said, nothing thrown", open(sp).read() == "mine\n" and
          log.lines[-1] == "(Expert in the window: %s could not be opened - OSError: no open)" % sp, log.lines[-1:])
    gw.press(gw.buttons[2])
    al = gw.alerts[-1] if gw.alerts else {}
    body = al.get("body") or ""
    check("KO8 About: version, licence (MIT + Commons Clause, not open source), not affiliated, the places, the parts, "
          "the IJG + FreeType credit lines; wide field, OK", al.get("title") == "About Fabulous Plus Link" and
          al.get("buttons") == ["OK"] and al.get("body_width") == m.GUIDE_WIDTH and
          body.startswith("Fabulous Plus Link (FabPL) %s - " % VERSION) and
          "MIT licence with the Commons Clause" in body and "not open source" in body and
          "Not affiliated with or endorsed by FabFilter, Avid, Elgato, SoundFlow" in body and sp in body and
          "%s (the Expert button)." % sp in body and "Settings button" not in body and           # rev 38
          os.path.expanduser("~/Library/Logs/Fabulous Plus Link") in body and "hidapi (BSD)" in body and
          "Pillow (MIT-CMU)" in body and "\nThis software is based in part on the work of the Independent JPEG Group.\n"
          in body and body.endswith("\nPortions of this software are copyright © 2026 The FreeType Project "
                                    "(www.freetype.org). All rights reserved."), body[-200:])
    check("KO8b About (rev 39, v0.9.20): the copyright line, the Commons Clause AND one added condition, the licence "
          "file inside the app, free in paid work, not for sale",
          "\nCopyright (c) 2026 Frode Løes Hvatum. Source-available under the MIT licence with the Commons Clause and "
          "one added condition (FabPL-LICENSE.txt in Contents/Resources/Licenses inside the app): free to use, also in "
          "paid work; not for sale; not open source. " in body, body[:400])
    gui.close()
    # KO11 the standalone's start texts: the link's log named in full; a missing package = get the app again
    m = ko_module(path, "ko11")
    m.STANDALONE[0] = True
    m.LINK_START_S = 0.2
    why = m.start_link(ScriptConn([("not running", True)]), "/x/FabPL", popen=lambda *a, **kw: None)
    m.rtmidi = None
    lib = m.load_libraries()
    check("KO11 the standalone: the link that does not start names its log in ~/Library; a missing package = the app "
          "is incomplete (no pip line)", why == "The FabPL link did not start within 0.2 s (LINK_START_S, line 290). "
          "Its log ~/Library/Logs/Fabulous Plus Link/fabpl_link_log.txt says why." and lib == "The package "
          "'python-rtmidi' is missing from FabPL.app - this copy of the app is incomplete: get it again." and
          "pip" not in lib, (why, lib))
    # KO12 the version
    check("KO12 %s" % VERSION, p.VERSION == VERSION == "v0.9.31", p.VERSION)       # rev 43: v0.9.24


def e2e_checks_v0917(path):
    """Rev 36: the real main() as the STANDALONE FabPL.app (argv "bundle", in_app_bundle True, the ~/Library places
    in temp folders) with the fake AppKit and the REAL link at its socket; the one-link check (S7b) in Terminal and as
    FabPL.app."""
    exe = "/x/Fabulous Plus Link.app/Contents/MacOS/Fabulous Plus Link"
    base = tempfile.mkdtemp(prefix="ko_")        # short: a socket path may be 104 bytes at most (macOS AF_UNIX)
    sup = os.path.join(base, "Sup")
    logs = os.path.join(base, "Logs")
    os.makedirs(sup)
    world = World()
    world.sim = SimPT(time.perf_counter)
    link = LinkHandle(world, sock=os.path.join(sup, "fabpl_link.sock"))
    world.pt_on = True
    pump_th = threading.Thread(target=pump, args=(world,), daemon=True)
    pump_th.start()
    sp = os.path.join(sup, "settings.txt")

    def run(extra=None):
        started, popened = [], []
        patch = {"in_app_bundle": lambda x=None: True, "SUPPORT_DIR": sup, "LOGS_DIR": logs,
                 "bundle_executable": lambda: exe,
                 "subprocess": SubprocessProxy(lambda a, **kw: (popened if a[0] == "open" else started).append(list(a)))}
        patch.update(extra or {})                # rev 48: no settings dialog to fake any more (v0.9.29)
        gw = GuiWorld(answers=[1000], script=[(1.0, "click Quit")])
        r = with_appkit(gw, lambda: run_main(path, [], world=world, link=link, layout="shipped", bundle=True,
                                             patch=patch))      # rev 40: as shipped (settings.txt = fabpl.py's values)
        r.gw, r.started, r.popened = gw, started, popened
        return r
    # KO10 first start: settings.txt written, the log in LOGS_DIR, the link at SUPPORT_DIR's socket, 5 buttons
    r = run()
    logfile = os.path.join(logs, "fabpl_log.txt")
    check("KO10 standalone, first start: settings.txt written in SUPPORT_DIR, the log in LOGS_DIR (said there), "
          "connected to the link at SUPPORT_DIR's socket, nothing started, quit by the window", r.rc == 0 and
          os.path.isfile(sp) and r.mod.LOG_FILE == os.path.join(logs, "fabpl_log.txt") and os.path.isfile(logfile) and
          "==== SFS Fabulous Plus Link %s started" % VERSION in r.log and
          "Settings: %s written with the shipped values" % sp in r.log and "Connected to the FabPL link" in r.log and
          r.started == [] and r.dialogs == [] and " - FabPL.app (standalone) " not in r.out and
          "FabPL.app (standalone)" in r.out, (r.rc, r.out[:120], r.log[-300:]))
    check("KO10 the standalone's window has Expert + About", [b.title for b in r.gw.buttons] == [
        "HUI setup guide", "Expert", "About", "Hide", "Quit"], [b.title for b in r.gw.buttons])
    tw_title = "Fabulous Plus Link: tested with Elgato Stream Deck 7.6.1"
    tw = [a for a in r.gw.alerts if a["title"] == tw_title]
    check("KY10 rev 47 (v0.9.28): the standalone's FIRST start shows the tested-with note FIRST (before the window's "
          "Quit question), its text + one OK; the log says it was shown", len(tw) == 1 and r.gw.alerts[0] is tw[0] and
          tw[0]["text"] == r.mod.TESTED_WITH and tw[0]["buttons"] == ["OK"] and
          "First start of %s: the tested-with note shown - %s" % (VERSION, r.mod.TESTED_WITH) in r.log,
          ([a["title"] for a in r.gw.alerts], r.log[-300:]))
    # second start: a changed value is used and named in the log
    text = open(sp, encoding="utf-8").read()
    with open(sp, "w", encoding="utf-8") as f:
        f.write(text.replace("\nBRIGHTNESS = 60 ", "\nBRIGHTNESS = 80 "))
    r = run()
    check("KO10 settings.txt BRIGHTNESS = 80: the SD+ set to 80, the change named in the log", r.rc == 0 and
          ("brightness", 80) in world.deck.writes and
          "Settings: %s read - 1 changed from the shipped values: BRIGHTNESS = 80" % sp in r.log, r.log[:400])
    check("KY10 the second start: no tested-with note (settings.txt is there), nothing about it in its log section",
          not [a for a in r.gw.alerts if a["title"] == tw_title] and "==== SFS" in r.log and
          "First start" not in r.log.split("==== SFS")[-1], [a["title"] for a in r.gw.alerts])
    # rev 48 (v0.9.29): a bad line = no question - FabPL starts with the shipped values, the file kept as the backup
    bad = text.replace("\nBRIGHTNESS = 60 ", "\nBRIGHTNESS = 600 ")
    with open(sp, "w", encoding="utf-8") as f:
        f.write(bad)
    del world.deck.writes[:]
    r = run()
    bk = os.path.join(sup, "settings backup.txt")
    check("KZ10 rev 48: a bad line - FabPL starts (rc 0, brightness 60), no question (only the window's Quit), nothing "
          "opened, the file kept as 'settings backup.txt', a fresh file; the log says the problem + the backup",
          r.rc == 0 and ("brightness", 60) in world.deck.writes and r.popened == [] and r.dialogs == [] and
          [a["title"] for a in r.gw.alerts] == ["Quit Fabulous Plus Link?"] and
          open(bk, encoding="utf-8").read() == bad and open(sp, encoding="utf-8").read() == text and
          "settings.txt line %d: BRIGHTNESS must be a whole number from 5 to 100" % ko_line(text, "BRIGHTNESS = 60 ")
          in r.log and "Settings: kept as \"settings backup.txt\"" in r.log, (r.rc, [a["title"] for a in r.gw.alerts],
                                                                          r.log[-300:]))
    # ... and a file of another version: the backup replaces the one before, the tested-with note at this first start
    old = text.replace("written by FabPL " + VERSION, "written by FabPL v0.9.27", 1).replace(
        "\nBRIGHTNESS = 60 ", "\nBRIGHTNESS = 80 ")
    with open(sp, "w", encoding="utf-8") as f:
        f.write(old)
    del world.deck.writes[:]
    r = run()
    check("KZ10 a v0.9.27 settings.txt (BRIGHTNESS 80): FabPL starts with the shipped 60, the tested-with note FIRST, "
          "ONE backup (= the v0.9.27 file, the bad one before replaced), a fresh file; said",
          r.rc == 0 and ("brightness", 60) in world.deck.writes and ("brightness", 80) not in world.deck.writes and
          [a["title"] for a in r.gw.alerts] == [tw_title, "Quit Fabulous Plus Link?"] and
          open(bk, encoding="utf-8").read() == old and open(sp, encoding="utf-8").read() == text and
          sorted(x for x in os.listdir(sup) if x.startswith("settings")) == ["settings backup.txt", "settings.txt"] and
          "Settings: %s was written by FabPL v0.9.27" % sp in r.log and
          "First start of %s: the tested-with note shown" % VERSION in r.log,
          (r.rc, [a["title"] for a in r.gw.alerts], sorted(os.listdir(sup)), r.log[-300:]))
    # the alias build (bundle, not inside the .app): no settings.txt read or written, the source folder's places
    sup2 = os.path.join(base, "never")
    r = run(extra={"in_app_bundle": lambda x=None: False, "SUPPORT_DIR": sup2, "LOGS_DIR": sup2})
    check("KO10 the alias build: no settings.txt (SUPPORT_DIR untouched), its own log place, 3 buttons", r.rc == 0 and
          not os.path.exists(sup2) and r.mod.LOG_FILE != os.path.join(sup2, "fabpl_log.txt") and
          "Settings:" not in r.log and [b.title for b in r.gw.buttons] == ["HUI setup guide", "Hide", "Quit"],
          (r.rc, [b.title for b in r.gw.buttons]))
    check("KY11 rev 47: the alias build (the dev build) never shows the tested-with note (the standalone's first start "
          "only)", not [a for a in r.gw.alerts if a["title"] == tw_title] and "==== SFS" in r.log and
          "First start" not in r.log.split("==== SFS")[-1], [a["title"] for a in r.gw.alerts])
    world.pump_stop.set()
    link.quit()
    # KO9 one link only (S7b): the port there, no link at this app's socket = refused, nothing started or opened
    for name, kw, bundle in (("Terminal, Receive From there", {"sources": (PORT_NAME,)}, False),
                             ("FabPL.app, Send To there", {}, True)):
        d = tempfile.mkdtemp(prefix="fabpl_ko_")
        sock = os.path.join(d, "fabpl_link.sock")
        started = []
        w = World()
        if not kw:
            w.destinations = [PORT_NAME]
        r = run_main(path, ["q"], world=w, layout="v0.5", bundle=bundle, patch={
            "PORTS": "link", "LINK_SOCKET": sock, "bundle_executable": lambda: exe,
            "subprocess": SubprocessProxy(lambda a, **k: started.append(list(a)))}, **kw)
        text = ('The MIDI port "%s" is there, but no FabPL link answers at %s: another FabPL runs from another place'
                % (PORT_NAME, sock))
        check("KO9 one link only (%s): refused - names the port, the socket, the other FabPL, the way out; no link "
              "started, the SD+ not opened" % name, r.rc == 2 and text in r.out and started == [] and
              "open" not in r.world.order and "the dev build or the standalone" in r.out and
              "Quit > \"%s\"" % QUIT_BOTH_TEXT in r.out and (len(r.dialogs) == 1 and text in r.dialogs[0] and
                                                              "NOT STARTED (FabPL.app): " + text in r.log
                                                              if bundle else r.dialogs == []), (r.rc, r.out[-300:]))


def e2e_checks_v0912(path):
    """Rev 31: the real main() as FabPL.app (argv "bundle") with the fake AppKit, and the REAL link v3 (fabpl_link.py)
    started by the app through a fake Popen."""
    exe = "/x/FabPL.app/Contents/MacOS/FabPL"

    def bundle_world():
        world = World()
        world.sim = SimPT(time.perf_counter)
        return world

    # KJ1 no link running: FabPL.app starts it (the real link v3, bundle mode), runs until the window's Quit, and
    # "Quit FabPL and the link" stops the link
    world = bundle_world()
    sock = os.path.join(tempfile.mkdtemp(prefix="fabpl_kj_"), "fabpl_link.sock")
    started = []

    def popen(args, **kw):
        started.append((list(args), kw))
        started.append(LinkHandle(world, sock=sock, bundle=True))
    gw = GuiWorld(answers=[1002], script=[(1.5, "click Quit")])
    t0 = time.time()
    r = with_appkit(gw, lambda: run_main(path, [], world=world, layout="v0.5", bundle=True, patch={
        "PORTS": "link", "LINK_SOCKET": sock, "bundle_executable": lambda: exe, "subprocess": SubprocessProxy(popen)}))
    link = started[1] if len(started) > 1 else None
    al = gw.alerts[0] if gw.alerts else {}
    check("KJ1 FabPL.app, no link: it started the link ONCE ([its program, --link], new session) and connected",
          r.rc == 0 and len(started) == 2 and started[0][0] == [exe, "--link"] and
          started[0][1].get("start_new_session") is True and
          "FabPL.app started the FabPL link (FabPL link %s)" % LINK_VERSION in r.log and "Connected to the FabPL link" in
          r.log,
          (r.rc, started[:1], r.out[-300:], r.log[-300:]))
    check("KJ1 rev 33: the started line names the button: 'until logout, or \"%s\"'" % QUIT_BOTH_TEXT,
          "it keeps running when FabPL quits (until logout, or \"%s\")." % QUIT_BOTH_TEXT in r.log, r.log[:400])
    check("KJ1 no Terminal keys: the app ran until the window's Quit (not quit by an empty input); window line says so",
          time.time() - t0 >= 1.4 and "(input closed - quitting)" not in r.log and
          "(FabPL.app: its Quit is the way out)" in r.log and gw.run_thread == threading.main_thread().name and
          not gw.hung, (round(time.time() - t0, 2), r.log[-300:]))
    check("KJ1 the Quit question had the third button; '%s' told the link to stop; rev 33: no 'FabPL LINK LOST' "
          "after it (the link's going away was asked for)" % QUIT_BOTH_TEXT,
          al.get("buttons") == ["Quit", "Cancel", QUIT_BOTH_TEXT] and
          "(%s in the window - the link was told to stop)" % QUIT_BOTH_TEXT in r.log and r.dialogs == [] and
          "LINK LOST" not in r.log, (al.get("buttons"), r.dialogs, r.log[-400:]))
    ok = link is not None and k_wait(lambda: not link.thread.is_alive(), 3.0)
    check("KJ1 the link stopped on STOP: its main returned 0, socket file gone, said in its log", ok and link.rc == 0 and
          not os.path.exists(sock) and link.said("The app asked the link to stop") and
          link.said("Start the link again (open FabPL.app)"), link.lines[-3:] if link else None)
    # KJ2 a link already running (started in Terminal): FabPL.app uses it - nothing started; plain Quit leaves it
    world = bundle_world()
    link = LinkHandle(world)
    started = []
    gw = GuiWorld(answers=[1000], script=[(1.0, "click Quit")])
    pump_th = threading.Thread(target=pump, args=(world,), daemon=True)
    world.pt_on = True
    pump_th.start()
    r = with_appkit(gw, lambda: run_main(path, [], world=world, link=link, layout="v0.5", bundle=True, patch={
        "bundle_executable": lambda: exe, "subprocess": SubprocessProxy(lambda a, **kw: started.append(a))}))
    al = gw.alerts[0] if gw.alerts else {}
    time.sleep(0.2)
    check("KJ2 a link already runs: nothing started, connected; plain Quit = the app only, the link keeps running",
          r.rc == 0 and started == [] and "FabPL.app started the FabPL link" not in r.log and
          "(Quit in the window)" in r.log and link.thread.is_alive() and os.path.exists(link.sock) and
          al.get("buttons") == ["Quit", "Cancel", QUIT_BOTH_TEXT], (r.rc, started, al.get("buttons")))
    check("KJ2 rev 33: FabPL.app logs the SD+ help only - not the Terminal keys' help", "On the SD+ (v0.5):" in r.log and
          "Type a letter and press Return" not in r.log and "The Terminal SD+" not in r.log, r.log[:600])
    # KJ3 a Terminal start with the window: the third button too (link v3); Cancel, then q
    gw = GuiWorld(answers=[1001], script=[(0.8, "click Quit")])
    r = with_appkit(gw, lambda: run_main(path, [1.5, "q"], world=world, link=link, layout="v0.5"))
    al = gw.alerts[0] if gw.alerts else {}
    check("KJ3 Terminal start, link v3: the Quit question has the third button; Cancel; q ends it; the link runs on",
          r.rc == 0 and al.get("buttons") == ["Quit", "Cancel", QUIT_BOTH_TEXT] and link.thread.is_alive()
          and r.dialogs == [], (r.rc, al.get("buttons")))
    check("KJ3 rev 33: a Terminal start logs the whole help (the Terminal keys + the SD+)", "Type a letter and press "
          "Return" in r.log and "The Terminal SD+" in r.log and "On the SD+ (v0.5):" in r.log, r.log[:600])
    # KJ4 FabPL.app, no SD+: rev 41 (v0.9.22) no dialog - it runs, the icon by the clock and the window red + the text
    gw = GuiWorld(answers=[1000], script=[(1.0, "click Quit")])
    r = with_appkit(gw, lambda: run_main(path, [], world=world, link=link, layout="v0.5", bundle=True, decks=()))
    a = r.mod.LAST_APP[0]
    check("KJ4 FabPL.app, no Stream Deck + (rev 41): no dialog, it runs; the icon by the clock red, the window's head "
          "'No Stream Deck +' (red) + what to do; quit by the window", r.rc == 0 and r.dialogs == [] and a is not None and
          a.gui_view[:3] == ("red", "No Stream Deck +", "Plug in the Stream Deck + - FabPL takes it by itself") and
          gw.titles and gw.titles[-1][0][1] == "systemRedColor", (r.rc, r.dialogs, a and a.gui_view[:3]))
    # KJ5 FabPL.app, the window cannot be made: refused (it could never be quit), dialog, the SD+ blanked and closed
    gw = GuiWorld(fail="NSPanel")
    r = with_appkit(gw, lambda: run_main(path, [], world=world, link=link, layout="v0.5", bundle=True))
    check("KJ5 FabPL.app without its window: rc 2, dialog 'needs its window', the app stopped cleanly", r.rc == 2 and
          len(r.dialogs) == 1 and "FabPL.app needs its window" in r.dialogs[0] and "App stopped" in r.log, (
              r.rc, r.dialogs, r.log[-200:]))
    world.pump_stop.set()
    link.quit()
    # KJ6 FabPL.app, the link never comes up: dialog naming LINK_START_S; Terminal + no link: nothing started, no dialog
    sock = os.path.join(tempfile.mkdtemp(prefix="fabpl_kj_"), "fabpl_link.sock")
    started = []
    r = run_main(path, [], layout="v0.5", bundle=True, patch={
        "PORTS": "link", "LINK_SOCKET": sock, "LINK_START_S": 1.0, "bundle_executable": lambda: exe,
        "subprocess": SubprocessProxy(lambda a, **kw: started.append(a))})
    check("KJ6 FabPL.app, the link never comes up: rc 2; dialog + log NOT STARTED naming LINK_START_S (1 s)",
          r.rc == 2 and len(started) == 1 and len(r.dialogs) == 1 and "did not start within 1 s (LINK_START_S, line 290)"
          in r.dialogs[0] and "NOT STARTED (FabPL.app): The FabPL link did not start" in r.log, (r.rc, r.dialogs))
    started = []
    r = run_main(path, ["q"], layout="v0.5", patch={
        "PORTS": "link", "LINK_SOCKET": sock, "bundle_executable": lambda: exe,
        "subprocess": SubprocessProxy(lambda a, **kw: started.append(a))})
    check("KJ6 Terminal start, no link: nothing started, no dialog, no log - the Terminal text as before", r.rc == 2 and
          started == [] and r.dialogs == [] and r.log == "" and "The FabPL link is not running" in r.out, (
              r.rc, started, r.out[-200:]))
    # KJ7 a refusal before the log: FabPL.app = dialog + NOT STARTED in the log; Terminal = printed only
    r = run_main(path, [], mac=False, bundle=True)
    t = run_main(path, ["q"], mac=False)
    check("KJ7 not a Mac: FabPL.app = dialog + log NOT STARTED; Terminal = printed, no dialog, no log", r.rc == 2 and
          len(r.dialogs) == 1 and "Mac only" in r.dialogs[0] and "NOT STARTED (FabPL.app): This app runs on the Mac only"
          in r.log and t.rc == 2 and t.dialogs == [] and t.log == "" and "Mac only" in t.out, (r.dialogs, t.dialogs))


MUTANTS += [
    # rev 31 (v0.9.12, session 58): FabPL.app (bundle mode) + "Quit FabPL and the link"
    ("v0912 version v0.9.11", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.11"'),                  # rev 35: re-aimed
    ("v0912 bundle flag not read", '    bundle = BUNDLE[0] = "bundle" in [a.lower() for a in argv]',
     "    bundle = BUNDLE[0] = False"),
    ("v0912 bundle keys thread", "        elif bundle:                     # v0.9.12: no Terminal",
     "        elif False:                     # v0.9.12: no Terminal"),
    ("v0912 bundle without window runs", "        if gui is None and bundle:", "        if False:"),
    ("v0912 link not started", "        if why is not None and bundle and conn.absent:", "        if False:"),
    ("v0912 link started in Terminal too", "        if why is not None and bundle and conn.absent:",
     "        if why is not None and conn.absent:"),
    ("v0912 own program not passed", "            why = start_link(conn, bundle_executable())",
     "            why = start_link(conn, None)"),
    ("v0912 no new session", "stderr=subprocess.DEVNULL, start_new_session=True,",
     "stderr=subprocess.DEVNULL, start_new_session=False,"),
    ("v0912 no waiting for the link", "        if clock() >= end:", "        if True:"),
    ("v0912 refusing link waited for", "        if why is None or not conn.absent:", "        if why is None:"),
    ("v0912 start wait not LINK_START_S", "    end = clock() + LINK_START_S", "    end = clock() + 0.5"),
    ("v0912 LINK_START_S unchecked", '        problems.append("LINK_START_S (line 290) must be 1-30 seconds")',
     "        pass"),
    ("v0912 third button missing", "((QUIT_BOTH,) if both", "(() if both"),                    # rev 33: re-aimed
    ("v0912 third button = nothing", '        elif both and answer == self.k("NSAlertThirdButtonReturn", 1002):',
     "        elif False:"),
    ("v0912 STOP not sent", "            sent = conn.stop_link()", "            sent = True"),
    ("v0912 STOP for link v2", "    return m is not None and int(m.group(1)) >= 3",
     "    return m is not None and int(m.group(1)) >= 2"),
    ("v0912 STOP frame kind Q", '        self.stop_sent = self.send_raw(link_frame(b"S"))',             # rev 33: re-aimed
     '        self.stop_sent = self.send_raw(link_frame(b"Q"))'),
    ("v0912 window gets no conn (bundle)", "            gui.conn = conn\n            old_sigterm",
     "            old_sigterm"),
    ("v0912 window gets no conn (Terminal)", "            gui.conn = conn\n            reader = stdin_lines",
     "            reader = stdin_lines"),
    ("v0912 no start dialog", "        start_dialog(text)\n    return 2", "        pass\n    return 2"),
    ("v0912 start refusal not logged", '        log.line("NOT STARTED (FabPL.app): " + text, False)', "        pass"),
    ("v0912 run problem no dialog", "            start_dialog(log.reason or log.last)", "            pass"),
    ("v0912 window reason lost", "            start_dialog(log.reason or log.last)", "            start_dialog(log.last)"),
    ("v0912 last line not kept", "            self.last = text\n", ""),
    ("v0912 bundle guide = Terminal guide",                                                  # rev 37: re-aimed
     "        return as_named(GUIDE_TEXT_APP) if BUNDLE[0] else GUIDE_TEXT_LINK",
     "        return GUIDE_TEXT_LINK if BUNDLE[0] else GUIDE_TEXT_LINK"),
    ("v0912 bundle start note", "        return START_NOTE_APP if BUNDLE[0] else START_NOTE_LINK",
     "        return START_NOTE_LINK if BUNDLE[0] else START_NOTE_LINK"),
    ("v0912 link guide without 100 %", "8. Fine (hold the Fine key, turn knob 2) needs the Pro-Q 4 window at 100 %% size.\n",
     ""),
    ("v0912 link lost text in bundle", 'it starts the link" if BUNDLE[0] else', 'it starts the link" if False else'),
    ("v0912 SIGTERM not handled", "        return signal.signal(signal.SIGTERM, lambda signum, frame: quit_req.set())",
     "        return None"),
    ("v0912 bundle window off the main thread", "            old_sigterm = install_sigterm(quit_req)\n            try:\n"
     "                gui.run()", "            old_sigterm = install_sigterm(quit_req)\n            try:\n"
     "                threading.Thread(target=gui.run).start()"),
]

MUTANTS += [
    # rev 32 (v0.9.13, session 58, after test 66): FabPL.app asks macOS for Accessibility; who is named; no dialog hint
    ("v0913 version v0.9.12", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.12"'),                  # rev 35: re-aimed
    ("v0913 no prompt in FabPL.app",                                                         # rev 35: re-aimed
     "        if BUNDLE[0] and prompt:\n            trusted = bool(AS.AXIsProcessTrustedWithOptions",
     "        if False:\n            trusted = bool(AS.AXIsProcessTrustedWithOptions"),
    ("v0913 prompt in Terminal too",                                                         # rev 35: re-aimed
     "        if BUNDLE[0] and prompt:\n            trusted = bool(AS.AXIsProcessTrustedWithOptions",
     "        if prompt:\n            trusted = bool(AS.AXIsProcessTrustedWithOptions"),
    ("v0913 prompt option False", "{AS.kAXTrustedCheckOptionPrompt: True}", "{AS.kAXTrustedCheckOptionPrompt: False}"),
    ("v0913 AX_TRUST not kept", "    AX_TRUST[0] = trusted\n", ""),
    ("v0913 asked not said", "            asked = not trusted\n", ""),
    ("v0913 check failure = not allowed", "    except Exception:\n        trusted = True\n    AX_TRUST[0] = trusted",
     "    except Exception:\n        trusted = False\n    AX_TRUST[0] = trusted"),
    ("v0913 why names Terminal", "Accessibility%s\" % (ax_who(), (", "Accessibility%s\" % (\"Terminal\", ("),
    ("v0913 who always Terminal", '    return bundle_name() if BUNDLE[0] else "Terminal"', '    return "Terminal"'),  # rev 37
    ("v0913 mode text names Terminal", '"in Standard mode" % ax_who(), t)', '"in Standard mode" % "Terminal", t)'),
    ("v0913 knob step text names Terminal", '"no AX (%s must be allowed under Accessibility)" % ax_who()',
     '"no AX (%s must be allowed under Accessibility)" % "Terminal"'),
    ("v0913 range text names Terminal", "% (i + 1, label, ax_who()), t)", '% (i + 1, label, "Terminal"), t)'),
    ("v0913 no-AX note never shown", "        if BUNDLE[0] and AX_TRUST[0] is False:", "        if False:"),
    ("v0913 no-AX note in Terminal too", "        if BUNDLE[0] and AX_TRUST[0] is False:",
     "        if AX_TRUST[0] is False:"),
    ("v0913 no-AX note not red", " or note == as_named(START_NOTE_NO_AX)   # v0.9.13", "   # v0.9.13"),  # rev 37
    ("v0913 dialog hint back", '("dialog onscreen", "Pro Tools dialog", ""),',
     '("dialog onscreen", "Pro Tools dialog", "Answer the dialog in Pro Tools"),'),
    ("v0913 guide without step 8", "8. The Band Picker, Range, Shape, Fine and Dynamics need macOS' Accessibility",
     "8. The Band Picker needs macOS' Accessibility"),                                         # rev 40: re-aimed
]

MUTANTS += [
    # rev 33 (v0.9.14, session 59, after test 68): the band strip, key 8, QUIT_BOTH, the log text fixes
    ("v0914 version v0.9.13", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.13"'),                  # rev 35: re-aimed
    ("v0914 QUIT_BOTH unchecked",
     '        problems.append("QUIT_BOTH (line 291) must be a button text of 1-60 characters")', "        pass"),
    ("v0914 STRIP_BAND_COLOUR unchecked",
     '        problems.append("STRIP_BAND_COLOUR (line 292) must be True or False")', "        pass"),
    ("v0914 MODE_KEY_FONT unchecked",
     '        problems.append("MODE_KEY_FONT (line 293) must be a whole number from 12 to 26")', "        pass"),
    ("v0914 strip never coloured", "        back = strip_colour(b) if STRIP_BAND_COLOUR else None",    # rev 34
     "        back = None"),
    ("v0914 strip colour ignores the setting", "        back = strip_colour(b) if STRIP_BAND_COLOUR else None",
     "        back = strip_colour(b)"),                                                         # rev 34: re-aimed
    ("v0914 field draws no colour", "        back = look[7] if len(look) > 7 else None", "        back = None"),
    ("v0914 text always white", "            ink = text_on(back)", "            ink = (255, 255, 255)"),
    ("v0914 text_on flipped", "    return (0, 0, 0) if (lum + 0.05) / 0.05 >= 1.05 / (lum + 0.05) else (255, 255, 255)",
     "    return (255, 255, 255) if (lum + 0.05) / 0.05 >= 1.05 / (lum + 0.05) else (0, 0, 0)"),
    ("v0914 busy value not dimmed", "ink if live else blend(ink, back, 0.5), ink", "ink, ink"),
    ("v0914 mode key green again", '"down" if held else "key" if calm or kind != "red" else kind,',   # rev 45
     '"down" if held else "key" if calm else kind,'),
    ("v0914 mode key says Mode", '                keys.append((label,\n                             ("Fab Q4" if self.mode_key_',
     '                keys.append(("Mode",\n                             ("Fab Q4" if self.mode_key_'),   # rev 40: re-aimed
    ("v0914 mode key font ignored", "        size = look[4] if len(look) > 4 and look[4] else 26", "        size = 26"),
    ("v0914 mode key sub = mode", '("Fab Q4" if self.mode_key_fired else "hold: Fab Q4") if held else "",',
     '("Fab Q4" if self.mode_key_fired else "hold: Fab Q4") if held else self.mode,'),
    ("v0914 quit button old wording", "((QUIT_BOTH,) if both else ())", '(("Quit FabPL and the link",) if both else ())'),
    ("v0914 quit text old wording", "% (QUIT_BOTH, PORT_TO_PRO_TOOLS))", '% ("Quit FabPL and the link", PORT_TO_PRO_TOOLS))'),
    ("v0914 quit log line old wording", 'self.log.line("(%s in the window - %s)" % (QUIT_BOTH,',
     'self.log.line("(%s in the window - %s)" % ("Quit FabPL and the link",'),
    ("v0914 started-link line old wording", "% (conn.link_name, QUIT_BOTH))",
     '% (conn.link_name, "Quit FabPL and the link"))'),
    ("v0914 LINK LOST after the app's STOP", "        if self.closing or self.stop_sent:", "        if self.closing:"),
    ("v0914 STOP not remembered",
     '        self.stop_sent = self.send_raw(link_frame(b"S"))\n        return self.stop_sent',
     '        return self.send_raw(link_frame(b"S"))'),
    ("v0914 link advice doubled", '            if "restart Pro Tools" in self.link_lost:', "            if False:"),
    ("v0914 bundle logs the Terminal help", "        say(HELP_SD if bundle else HELP)", "        say(HELP)"),
    ("v0914 Terminal logs the SD+ help only", "        say(HELP_SD if bundle else HELP)", "        say(HELP_SD)"),
    ("v0914 AX windows text Terminal", '"allowed under Accessibility)" % ax_who())',
     '"allowed under Accessibility)" % "Terminal")'),
    ("v0914 front text Terminal", '"Security > Accessibility must allow %s.)" % ax_who(), t)',
     '"Security > Accessibility must allow %s.)" % "Terminal", t)'),
    ("v0914 Input Monitoring text Terminal", '"open FabPL again." % bundle_name() if BUNDLE[0] else',   # rev 37
     '"open FabPL again." % bundle_name() if False else'),
]

MUTANTS += [
    # rev 34 (v0.9.15, session 60, after test 69): bands 1-8 darker on the strip (line 294 STRIP_DIM_1_8)
    ("v0915 version v0.9.14", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.14"'),                  # rev 35: re-aimed
    ("v0915 STRIP_DIM_1_8 unchecked",
     '        problems.append("STRIP_DIM_1_8 (line 294) must be a number from 0 to 0.9")      # v0.9.15', "        pass"),
    ("v0915 STRIP_DIM_1_8 True accepted", "    if isinstance(STRIP_DIM_1_8, bool) or not (", "    if not ("),
    ("v0915 STRIP_DIM_1_8 no upper limit", "0 <= STRIP_DIM_1_8 <= 0.9):", "0 <= STRIP_DIM_1_8):"),
    ("v0915 strip = the picker's full colour", "        back = strip_colour(b) if STRIP_BAND_COLOUR else None",
     "        back = band_colour(b) if STRIP_BAND_COLOUR else None"),
    ("v0915 strip not darker", "    return blend(c, (0, 0, 0), STRIP_DIM_1_8)", "    return c"),
    ("v0915 strip lighter, not darker", "    return blend(c, (0, 0, 0), STRIP_DIM_1_8)",
     "    return blend(c, (255, 255, 255), STRIP_DIM_1_8)"),
    ("v0915 line 294 ignored", "    return blend(c, (0, 0, 0), STRIP_DIM_1_8)", "    return blend(c, (0, 0, 0), 0.25)"),
    ("v0915 all 24 bands darker", "    if c is None or n > 8:", "    if c is None:"),
    ("v0915 only bands 1-7 darker", "    if c is None or n > 8:", "    if c is None or n > 7:"),
    ("v0915 bands 1-9 darker", "    if c is None or n > 8:", "    if c is None or n > 9:"),
    ("v0915 no band = crash", "    if c is None or n > 8:", "    if n > 8:"),
]

MUTANTS += [
    # rev 35 (v0.9.16, session 60, "Do 3"): AX asked again while off (line 295 AX_RECHECK_S); the stale-entry hint
    ("v0916 version v0.9.15", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.15"'),
    ("v0916 AX_RECHECK_S unchecked",
     '        problems.append("AX_RECHECK_S (line 295) must be 0 (never) or a number of seconds from 0.5 to 60")  # v0.9.16',
     "        pass"),
    ("v0916 AX_RECHECK_S True accepted", "    if isinstance(AX_RECHECK_S, bool) or not (", "    if not ("),
    ("v0916 AX_RECHECK_S 0 refused", "AX_RECHECK_S == 0 or 0.5 <= AX_RECHECK_S <= 60", "0.5 <= AX_RECHECK_S <= 60"),
    ("v0916 recheck never called",
     "        self.ax_recheck(t)                       # v0.9.16: Accessibility allowed while FabPL runs = AX starts now",
     "        pass"),
    ("v0916 recheck asks with the question", "                got, gwhy = make_ax(prompt=False)",
     "                got, gwhy = make_ax()"),
    ("v0916 run never sets ax_later", "            app.ax_later = ax_later", "            pass"),
    ("v0916 recheck every tick", "        if t < self.ax_recheck_due or self.fine:", "        if self.fine:"),
    ("v0916 recheck while Fine held", "        if t < self.ax_recheck_due or self.fine:",
     "        if t < self.ax_recheck_due:"),
    ("v0916 recheck with AX there", "        if self.ax is not None or self.ax_later is None or not AX_RECHECK_S:",
     "        if self.ax_later is None or not AX_RECHECK_S:"),
    ("v0916 line 295 = 0 ignored", "        if self.ax is not None or self.ax_later is None or not AX_RECHECK_S:",
     "        if self.ax is not None or self.ax_later is None:"),
    ("v0916 due not advanced", "        self.ax_recheck_due = t + AX_RECHECK_S\n        try:", "        try:"),
    ("v0916 ax_later kept", "        self.ax_later = None\n        self.ax, self.mouse, self.screen = ax, mouse, screen",
     "        self.ax, self.mouse, self.screen = ax, mouse, screen"),
    ("v0916 pointer not taken", "        self.ax, self.mouse, self.screen = ax, mouse, screen", "        self.ax = ax"),
    ("v0916 stepper not made",
     "        self.stepper = stepper if stepper is not None else AxStepper(ax, self.handle, self.clock, threaded=False)",
     "        self.stepper = stepper"),
    ("v0916 failure retried", "            self.ax_later = None\n            self.say(\"AX: asking macOS again failed",
     "            self.say(\"AX: asking macOS again failed"),
    ("v0916 note never two lines", "        two = text == as_named(START_NOTE_NO_AX)", "        two = False"),  # rev 37
    ("v0916 note not updated", "        self.shown = v\n        self.set_note(note)", "        self.shown = v"),
    ("v0916 tick ignores a new note", "        if v == self.shown and note == self.note_text:",
     "        if v == self.shown:"),
    ("v0916 note label not wrapping", '            self.note = ak.NSTextField.wrappingLabelWithString_("")',
     '            self.note = ak.NSTextField.labelWithString_("")'),
    ("v0916 note without the stale hint", '"Remove it there with -, then quit and open FabPL.")',
     '"")'),
    ("v0916 guide without the stale hint", "FabPL notices it within a few seconds. Switched on, but this window's note "
     "stays red (e.g. after FabPL was rebuilt or updated)? Select Fabulous Plus Link there, click -, then quit FabPL, "
     "open it again and allow it again.", "then quit FabPL and open it again."),
    ("v0916 start advice old", "                ax_who(), AX_RECHECK_S) if AX_RECHECK_S else",
     "                ax_who(), AX_RECHECK_S) if False else"),
]

MUTANTS += [
    # rev 36 (v0.9.17, session 62, S7 step 1): the standalone FabPL.app - places, one link, settings.txt, Settings / About
    ("v0917 version v0.9.16", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.16"'),
    ("v0917 standalone never seen", "    STANDALONE[0] = bool(bundle) and in_app_bundle()", "    STANDALONE[0] = False"),
    ("v0917 standalone without bundle", "    STANDALONE[0] = bool(bundle) and in_app_bundle()",
     "    STANDALONE[0] = in_app_bundle()"),
    ("v0917 log stays in the source folder", '        LOG_FILE = os.path.join(LOGS_DIR, "fabpl_log.txt")', "        pass"),
    ("v0917 socket stays in the source folder",
     '        LINK_SOCKET = os.path.join(SUPPORT_DIR, "fabpl_link.sock")      # = fabpl_link.py', "        pass  #"),
    ("v0917 no realpath", '    return ".app/Contents/" in os.path.realpath(path or __file__)',
     '    return ".app/Contents/" in (path or __file__)'),
    ("v0917 main never uses the places", "    standalone = use_places(bundle)      # v0.9.17 (S7a)",
     "    standalone = False      # v0.9.17 (S7a)"),
    ("v0917 settings.txt never read", "        notes = load_settings()", "        notes = []"),   # rev 48: re-aimed
    # rev 48 (v0.9.29): "rc 2 ignored", "notes not logged at a refusal", "TextEdit not opened", "Edit still starts",
    # "reset deletes the old file", "reset same name twice" and the three "dialog" copies dropped - their code is gone
    ("v0917 notes not logged at a start", "        for text in notes:               # v0.9.17: what settings.txt "
     "changed (or that it was written / backed up)\n            log.line(text)\n", ""),
    ("v0917 open without -e", '["open", "-e", path]', '["open", path]'),
    ("v0917 fresh file written over one", '        with open(path, "x", encoding="utf-8") as f:',
     '        with open(path, "w", encoding="utf-8") as f:'),
    ("v0917 bad values kept", "    if problems:\n        g.update(old)", "    if False:\n        g.update(old)"),
    ("v0917 settings_problems not run", "        found_problems = settings_problems()", "        found_problems = []"),
    ("v0917 fabpl.py line refs kept", '        msg = re.sub(r" \\(line \\d+\\)", "", msg)', "        pass"),
    ("v0917 rule problem without its line", "        problems.append((found[named[0]][1] if named else None, msg))",
     "        problems.append((None, msg))"),
    ("v0917 kind not checked", "        why = kind_problem(value, g[name])", "        why = None"),
    ("v0917 whole number for a point refused", '    if got != want and not (want == "float" and got == "int"):',
     "    if got != want:"),
    ("v0917 record length not checked", "        if not same and len(value) != len(shipped):", "        if False:"),
    ("v0917 items not checked", "            why = kind_problem(x, shipped[0] if same else shipped[i])",
     "            why = None"),
    ("v0917 dict values not checked",
     "            why = kind_problem(x, shipped[k] if k in shipped else next(iter(shipped.values())))",
     "            why = None"),
    ("v0917 dict keys not checked", "            if all(kind_problem(k, s) for s in shipped):", "            if False:"),
    ("v0917 a call = crash", "        if not is_literal(node.value):\n            problems.append((line, \"%s = ... is",
     "        if False:\n            problems.append((line, \"%s = ... is"),
    ("v0917 twice accepted", "        if name in found:\n            problems.append", "        if False:\n            "
     "problems.append"),
    ("v0917 fixed names not said", '" - it is fixed in the app" if name in g else', '"" if name in g else'),
    ("v0917 unreadable file = crash", "    except SyntaxError as exc:\n        return {}, [(exc.lineno",
     "    except ZeroDivisionError as exc:\n        return {}, [(exc.lineno"),
    ("v0917 template expression as text",
     '                out.append("%s = %s%s" % (name, literal_text(g[name]), ("   " + comment) if comment else ""))',
     "                out.append(lines[ln - 1])"),
    ("v0917 template keeps left-out lines", "            if node is not None and name in SETTINGS_LEFT_OUT:",
     "            if False:"),
    ("v0917 template without window texts", "        for name in WINDOW_TEXT_NAMES:\n            node = spans.get(name)",
     "        for name in ():\n            node = spans.get(name)"),
    ("v0917 texts never triple-quoted", '    if isinstance(value, str) and "\\n" in value and',
     '    if False and "\\n" in value and'),
    ("v0917 fresh file not from Resources", '    res = os.environ.get("RESOURCEPATH")', "    res = None"),
    ("v0917 help not following the file", "                use_help_texts()                 # the SD+ help follows",
     "                pass                 # the SD+ help follows"),                    # rev 48: re-aimed (v0.9.29)
    ("v0917 missing names not said", "                if missing:\n                    notes.append(\"Settings: not in "
     "settings.txt", "                if False:\n                    notes.append(\"Settings: not in settings.txt"),
    ("v0917 changes not named", '"%s = %s" % (n, short_value(values[n])) for n in changed))) if changed else',
     '"%s = %s" % (n, short_value(values[n])) for n in changed))) if False else'),
    ("v0917 buttons in every build", "        if STANDALONE[0]:                        # v0.9.17 (S7c): the standalone",
     "        if True:                        # v0.9.17 (S7c): the standalone"),
    ("v0917 no Settings button", '("Expert", "fplSettings:", 142, 82),\n', "\n"),       # rev 38: named Expert
    ("v0917 About overlaps Settings", '("About", "fplAbout:", 228, 66)', '("About", "fplAbout:", 200, 66)'),
    ("v0917 Settings writes nothing", "        why = write_settings(path)\n        if why is not None:\n            "
     "return path, \"it could not", "        why = None\n        if why is not None:\n            return path, \"it could not"),
    ("v0917 About without the IJG line", "This software is based in part on the work of the Independent JPEG Group.\n",
     ""),
    ("v0917 About FreeType year", '"freetype": FREETYPE_YEAR', '"freetype": "<year>"'),
    ("v0917 one-link check gone", "            return refuse(other_link_text(), bundle)     # v0.9.17 (S7b)",
     "            pass     # v0.9.17 (S7b)"),
    ("v0917 one-link check: Receive From only",
     "any(PORT_TO_PRO_TOOLS in p for p in sources) or\n                                                "
     "any(PORT_FROM_PRO_TOOLS in p for p in destinations)):",
     "any(PORT_TO_PRO_TOOLS in p for p in sources) or\n                                                False):"),
    ("v0917 link log short name", '    return os.path.join(LOGS_DIR, "fabpl_link_log.txt") if STANDALONE[0] else '
     '"fabpl_link_log.txt"', '    return "fabpl_link_log.txt"'),
    ("v0917 standalone pip text", "    if STANDALONE[0]:                    # v0.9.17: the standalone carries",
     "    if False:                    # v0.9.17: the standalone carries"),
    ("v0917 settings file name", "    return os.path.join(os.path.expanduser(SUPPORT_DIR), SETTINGS_FILE)",
     '    return os.path.join(os.path.expanduser(SUPPORT_DIR), "settings.cfg")'),
    ("v0917 left-out list short", '"QUARTZ_LINE", "LAST_APP",\n                     "BUNDLE")',
     '"QUARTZ_LINE",\n                     "BUNDLE")'),
]


class FakeBundle:
    """rev 37: Foundation.NSBundle.mainBundle() as fabpl.running_bundle_name sees it - an ID and an Info.plist name."""

    def __init__(self, bundle_id, name, fail=False):
        self.bundle_id, self.name, self.fail = bundle_id, name, fail

    def bundleIdentifier(self):
        if self.fail:
            raise RuntimeError("fake NSBundle failure")
        return self.bundle_id

    def objectForInfoDictionaryKey_(self, key):
        return self.name if key == "CFBundleName" else None


def fake_foundation_bundle(bundle):
    m = types.ModuleType("Foundation")
    m.NSBundle = types.SimpleNamespace(mainBundle=lambda: bundle)
    return m


def with_module(name, module, fn):
    """rev 37: fn() with a fake module in sys.modules (wins over the bench's framework block); an error = ("crash", ...)
    so a broken copy is caught by the named check, not by a crash."""
    old = sys.modules.get(name, "absent")
    sys.modules[name] = module
    try:
        return fn()
    except Exception as exc:
        return ("crash", type(exc).__name__)
    finally:
        if old == "absent":
            sys.modules.pop(name, None)
        else:
            sys.modules[name] = old


def unit_checks_v0918(path):
    """Rev 37 (v0.9.18, session 63, S7 step 2): the dev build is "Fabulous Plus Link (dev)" with its own ID
    (fabpl_setup.py -A, the user's decision S7f) - the texts that say what to allow name the running bundle; the
    standalone (= APP_NAME) and Terminal starts are unchanged."""
    p = load(path, "kr", "v0.5")
    dev = "Fabulous Plus Link (dev)"
    # KR1 running_bundle_name: a FabPL bundle's own name only
    cases = [("local.fabpl.FabPL.dev", dev, False), ("local.fabpl.FabPL", "Fabulous Plus Link", False),
             ("org.python.python", "Python", False), (None, dev, False), ("local.fabpl.FabPL.dev", "", False),
             ("local.fabpl.FabPL.dev", None, False), ("local.fabpl.FabPL.dev", "  %s " % dev, False),
             ("local.fabpl.FabPL.dev", dev, True)]
    got = [with_module("Foundation", fake_foundation_bundle(FakeBundle(i, n, f)), p.running_bundle_name)
           for i, n, f in cases]
    check("KR1 running_bundle_name: the dev build's / the standalone's own CFBundleName (trimmed); another bundle "
          "(Python itself), no ID, no name, an NSBundle failure = None", got ==
          [dev, "Fabulous Plus Link", None, None, None, None, dev, None], got)
    try:
        bare = p.running_bundle_name()
    except Exception as exc:
        bare = ("crash", type(exc).__name__)
    check("KR1 no PyObjC (the bench blocks Foundation) = None", bare is None, bare)
    # KR2 the dev build: who to allow, the note (red, two lines), the guide, the window title, Input Monitoring
    p.PORTS = "link"
    p.BUNDLE[0] = True
    p.BUNDLE_NAME[0] = dev
    p.AX_TRUST[0] = None
    calls = []
    made = with_module("ApplicationServices", fake_app_services(False, calls), p.make_ax)
    why = made[1] if isinstance(made, tuple) and len(made) == 2 else made
    gw = GuiWorld()
    AK, FD = fake_appkit(gw)
    gui = p.MenuBar(AK, FD, lambda: None, threading.Event(), ListLog())
    gui.build()
    f = gui.note.frame
    note = (gui.note.text, gui.note.colour, (f.origin.x, f.origin.y, f.size.width, f.size.height) if f is not None
            else None)
    title = gw.panels[0].flags.get("setTitle_")
    gui.close()
    guide = p.guide_text()
    blocked = p.open_failure_text(Exception("open failed"), "not permitted").split("\n")[1]
    who = (p.ax_who(), p.bundle_name())
    check("KR2 dev build: Accessibility asks for Fabulous Plus Link (dev) - ax_who, bundle_name, make_ax's why",
          who == (dev, dev) and why == "%s is not allowed under System Settings > Privacy & Security > Accessibility "
          "(macOS was asked to show its question: switch %s on there - FabPL asks macOS again every 3 s and starts AX by "
          "itself; on already? remove it there with -, then quit FabPL and open it again)" % (dev, dev), (who, why))
    check("KR2 dev build: the window's note by the dev name, still red and on two lines", note == (
        "Turn on Fabulous Plus Link (dev) under Privacy & Security > Accessibility. On already and still red? Remove it "
        "there with -, then quit and open FabPL.", "systemRedColor", (12, 40, 436, 32)), note)
    check("KR2 dev build: the guide names it in steps 2 and 8 (3 times), never '(dev) (dev)'; the rest as shipped",
          guide == p.GUIDE_TEXT_APP.replace("Fabulous Plus Link", dev) and guide.count(dev) == 3 and
          "(dev) (dev)" not in guide and "switch %s on" % dev in guide and "Select %s there" % dev in guide, guide)
    check("KR2 dev build: the window title says it (%s %s)" % (dev, VERSION), title == "%s %s" % (dev, VERSION), title)
    check("KR2 dev build: Input Monitoring names it", blocked == "macOS blocked it. Open System Settings > Privacy & "
          "Security > Input Monitoring, switch Fabulous Plus Link (dev) on, then open FabPL again.", blocked)
    # KR3 the standalone (its name = APP_NAME), no name read, Terminal: the shipped texts; named once only
    same = {}
    for name, bundle in (("Fabulous Plus Link", True), (None, True), (dev, False)):
        p.BUNDLE[0] = bundle
        p.BUNDLE_NAME[0] = name
        same[(name, bundle)] = (p.ax_who(), p.guide_text(), p.start_note(), p.as_named(p.START_NOTE_NO_AX))
    p.BUNDLE_NAME[0] = dev
    once = p.as_named(p.as_named(p.GUIDE_TEXT_APP))
    p.PORTS = "own"
    p.BUNDLE[0] = False
    p.BUNDLE_NAME[0] = None
    p.AX_TRUST[0] = None
    shipped = ("Fabulous Plus Link", p.GUIDE_TEXT_APP, p.START_NOTE_NO_AX, p.START_NOTE_NO_AX)
    check("KR3 the standalone (its own name = APP_NAME) and no name read: the shipped texts",
          same[("Fabulous Plus Link", True)] == shipped and same[(None, True)] == shipped, same)
    check("KR3 Terminal: Terminal and the link guide, whatever name is held", same[(dev, False)][:3] == (
        "Terminal", p.GUIDE_TEXT_LINK, p.START_NOTE_LINK), same[(dev, False)][:3])
    check("KR3 a text named twice stays named once", once == p.GUIDE_TEXT_APP.replace("Fabulous Plus Link", dev) and
          "(dev) (dev)" not in once, once)
    # KR4 main() reads the bundle's name as FabPL.app only (the Mac check refuses at once here)
    read = {}
    old = (p.running_bundle_name, p.on_mac, p.refuse)
    p.running_bundle_name = lambda: dev
    p.on_mac = lambda: False
    p.refuse = lambda text, bundle: 1
    try:
        for argv in (["bundle"], []):
            p.BUNDLE_NAME[0] = "stale"
            try:
                rc = p.main(argv)
            except Exception as exc:
                rc = ("crash", type(exc).__name__)
            read[tuple(argv)] = (rc, p.BUNDLE_NAME[0])
    finally:
        p.running_bundle_name, p.on_mac, p.refuse = old
        p.BUNDLE[0] = False
        p.BUNDLE_NAME[0] = None
    check("KR4 main(): FabPL.app reads its bundle's name; a Terminal start holds none", read == {
        ("bundle",): (1, dev), (): (1, None)}, read)
    # KR5 the version
    check("KR5 %s" % VERSION, p.VERSION == VERSION == "v0.9.31", p.VERSION)       # rev 43: v0.9.24


def unit_checks_v0921(path):
    """Rev 40 (v0.9.21, session 66; the user: "Swiping should only be between existing bands. Disable turning on new
    bands with swiping. The button 8 should read Dynamics/Back not Standard/Dynamics. Button 1 should be Band Picker and
    have the same color as the backgound of the strip. Make Button 2 blank for now.") - part KS, the layout as shipped."""
    p = load(path, "ks", "shipped")
    from PIL import Image, ImageDraw, ImageFont
    pics = p.Pics({"Image": Image, "ImageDraw": ImageDraw, "ImageFont": ImageFont})

    def keys(r):
        return r.app.looks(r.clock.t)[2]

    def sent(r, m):
        """What the app sent Pro Tools since mark m, without its ping answers."""
        return [x for x in r.since(m) if x != PING_REPLY]

    def ink_in(data, box, ink):
        """True when box holds text of colour ink (black: a dark pixel; white: a bright one)."""
        return darkest(data, box) < 80 if ink == (0, 0, 0) else peak(data, box) > 175
    # KS1 the shipped settings
    check("KS1 shipped: key 1 = Band Picker (both modes), key 2 Presets (both; rev 44, v0.9.25 - was blank), key 8 "
          "'Dynamics' / 'Back', no band added by a swipe; the settings pass",
          p.KEY_ACTIONS == {1: "bands", 2: "presets", 3: "on off", 4: "solo", 5: "fine", 6: "range", 8: "mode"} and
          p.KEY_ACTIONS_DYNAMICS == {1: "bands", 2: "presets", 4: "solo", 5: "spectral", 6: "audition",   # rev 46: no 3
                                     7: "dynamics bypass", 8: "mode"} and
          p.KEY_TITLES[2] == p.KEY_TITLES_DYNAMICS[2] == "Presets" and
          p.KEY_TITLES[1] == p.KEY_TITLES_DYNAMICS[1] == "Band Picker" and p.KEY_TITLES[8] == "Dynamics" and
          p.KEY_TITLES_DYNAMICS[8] == "Back" and p.NEW_BAND_PAST_LAST is False and p.settings_problems() == [],
          (p.KEY_ACTIONS, p.KEY_TITLES, p.NEW_BAND_PAST_LAST, p.settings_problems()))
    # KS2 the looks: key 1 in the strip's colour (follows the band; none with a banner / the setting off), key 2 off
    r = rig5(p)
    k = keys(r)
    check("KS2 ready on band 1: key 1 ('Band Picker', '', 'key', None, None, strip colour of band 1), key 2 ('Presets', "
          "'', 'key') (rev 44), key 8 ('Dynamics', '', 'key', None, MODE_KEY_FONT)", k[0] == (
              "Band Picker", "", "key", None, None, p.strip_colour(1)) and
          k[1] == ("Presets", "", "key") and k[7] == ("Dynamics", "", "key", None, p.MODE_KEY_FONT), k[:2] + k[7:])
    f = r.app.looks(r.clock.t)[1]
    check("KS2 key 1's colour = the strip fields' ground (look[7])", all(x[7] == k[0][5] for x in f), [x[7:] for x in f])
    r.swipe(782, 720)
    r.run(1.5)
    k3 = keys(r)
    check("KS2 on band 2 (a swipe): key 1 takes band 2's strip colour", r.sim.page == 3 and
          k3[0][5] == p.strip_colour(2), (r.sim.page, k3[0]))
    p.STRIP_BAND_COLOUR = False
    koff = keys(r)
    p.STRIP_BAND_COLOUR = True
    check("KS2 STRIP_BAND_COLOUR False: key 1 plain (no colour)", koff[0] == ("Band Picker", "", "key", None, None, None),
          koff[0])
    r.app.status = lambda t: ("red", "Restart Pro Tools", "quit Pro Tools, start it again")
    kc = keys(r)
    check("KS2 NOT READY (the strip a dark banner): key 1 plain too", kc[0][5] is None and kc[0][:3] == (
        "Band Picker", "", "key"), kc[0])
    # KS3 the pictures: key 1 on two lines in the strip's colour, the text black / white as it reads best, nothing cut
    look = ("Band Picker", "", "key", None, None, p.strip_colour(1))
    pic = pics.key(look)
    ink = p.text_on(p.strip_colour(1))
    d = ImageDraw.Draw(Image.new("RGB", (p.KEY_PX, p.KEY_PX)))
    check("KS3 key 1's picture: the ground = band 1's strip colour; 'Band' and 'Picker' on two lines in the readable "
          "ink; nothing in the last 8 px", near(pixel(pic, (5, 5)), p.strip_colour(1), 12) and
          near(pixel(pic, (p.KEY_PX - 5, p.KEY_PX - 5)), p.strip_colour(1), 12) and
          ink_in(pic, (12, 20, 76, 44), ink) and ink_in(pic, (12, 50, 90, 76), ink) and
          not ink_in(pic, (p.KEY_PX - 8, 10, p.KEY_PX, 90), ink) and not ink_in(pic, (12, 80, p.KEY_PX, p.KEY_PX), ink)
          and not ink_in(pic, (12, 0, p.KEY_PX, 16), ink) and
          wcag_contrast(ink, p.strip_colour(1)) >= 4.5, (pixel(pic, (5, 5)), ink))
    check("KS3 key_lines: 'Band Picker' at 26 = two lines at 26; a short title one line; a long word smaller; three "
          "words cut nearest the middle", pics.key_lines(d, "Band Picker", 26) == (["Band", "Picker"], 26) and
          pics.key_lines(d, "Solo", 26) == (["Solo"], 26) and pics.key_lines(d, "Audition", 26) == (["Audition"], 26)
          and pics.key_lines(d, "Dynamics", 22) == (["Dynamics"], 22) and
          pics.key_lines(d, "Dynamics", 26)[0] == ["Dynamics"] and pics.key_lines(d, "Dynamics", 26)[1] < 26 and
          pics.key_lines(d, "A Band Picker Key", 26)[0] == ["A Band", "Picker Key"],
          [pics.key_lines(d, x, s) for x, s in (("Band Picker", 26), ("Dynamics", 26), ("A Band Picker Key", 26))])
    for i, band in ((1, 2), (2, 9), (3, 24)):
        c = p.strip_colour(band)
        pc = pics.key(("Band Picker", "", "key", None, None, c))
        check("KS3.%d band %d's colour: the ground, the text readable (black / white)" % (i, band),
              near(pixel(pc, (5, 5)), c, 12) and ink_in(pc, (12, 20, 76, 44), p.text_on(c)), (pixel(pc, (5, 5)), c))
    pd = pics.key(("Band Picker", "", "down", None, None, p.strip_colour(1)))
    check("KS3 a 'down' look (a press) = the press colour, not the strip's; white text", near(pixel(pd, (5, 5)),
          p.COLOURS["down"], 12) and peak(pd, (12, 20, 76, 44)) > 175, pixel(pd, (5, 5)))
    old = pics.key(("Bands", "", "key"))
    check("KS3 a key without a colour as before (COLOURS key, white text)", near(pixel(old, (5, 5)), p.COLOURS["key"], 12)
          and peak(old, (12, 36, 80, 60)) > 175, pixel(old, (5, 5)))
    # KS4 key 1 opens the picker (both modes); key 2 (rev 44: Presets) opens the Presets picker and changes nothing
    r = rig5(p)
    m = r.mark()
    n0 = len(r.axw.steps)
    r.key(2)
    r.run(0.3)
    check("KS4 key 2: the Presets picker (rev 44) - no HUI message, no AX step, the page unchanged",
          r.app.picker is not None and r.app.picker.get("kind") == "presets" and sent(r, m) == [] and
          len(r.axw.steps) == n0 and r.sim.page == 1, (r.app.picker, sent(r, m)[:3]))
    r.do(("touch", "SHORT", {"x": 700, "y": 50}))
    r.run(0.05)
    r.key(1)
    r.run(0.05)
    check("KS4 key 1: the Bands picker opens (keys = bands 1-8 with their colours)", r.app.picker is not None and
          keys(r)[0][:1] == ("Band 1",) and keys(r)[0][3] == p.band_colour(1), keys(r)[:2])
    r = rig5(p)
    r.key(8)
    r.run(0.3)
    r.key(1)
    r.run(0.05)
    check("KS4 Dynamics mode: key 1 opens the picker too", r.app.mode == "dynamics" and r.app.picker is not None,
          (r.app.mode, r.app.picker is not None))
    # KS5 key 8: 'Dynamics' in Standard mode, 'Back' in Dynamics mode; both fit their key
    r = rig5(p)
    ka = keys(r)[7]
    r.key(8)
    r.run(0.3)
    kb = keys(r)[7]
    r.key(8)
    r.run(0.3)
    kc = keys(r)[7]
    check("KS5 key 8: 'Dynamics' (Standard) -> tap -> 'Back' (Dynamics mode) -> tap -> 'Dynamics' (Standard)",
          ka[0] == "Dynamics" and kb[0] == "Back" and kc[0] == "Dynamics" and r.app.mode == "standard" and
          kb[1:3] == ("", "key") and kb[4] == p.MODE_KEY_FONT, (ka, kb, kc, r.app.mode))
    for look in (ka, kb):
        img = pics.key(look)
        check("KS5 '%s' fits key 8 (nothing in the last 8 px)" % look[0],
              peak(img, (p.KEY_PX - 8, 20, p.KEY_PX, 75)) < 80 and peak(img, (12, 36, 50, 60)) > 175,
              peak(img, (p.KEY_PX - 8, 20, p.KEY_PX, 75)))
    r.hold(8, True)
    r.run(1.2)
    kh = keys(r)[7]
    r.hold(8, False)
    r.run(0.3)
    check("KS5 held 1 s: 'Dynamics' + 'Fab Q4', 'down'; the mode unchanged", kh[:3] == ("Dynamics", "Fab Q4", "down") and
          r.app.mode == "standard", (kh, r.app.mode))
    # KS6 swipes stay among the bands in use: never a new band
    r = rig5(p, used=(1, 2, 3, 4, 5), band=5)
    n0 = len(r.axw.steps)
    m = r.mark()
    r.swipe(782, 720)
    r.run(1.5)
    check("KS6 swipe in from the right on band 5 (the last in use): nothing added, no page message, still band 5; the "
          "log says so", len(r.axw.steps) == n0 and not r.sim.band(6)["used"] and r.sim.page == 9 and
          sent(r, m) == [] and "band 5 is the last band in use (in use: 1, 2, 3, 4, 5)" in r.logtext(),
          ([(x[1], x[2]) for x in r.axw.steps[n0:]], r.sim.page, sent(r, m)[:3]))
    r = rig5(p, used=(1, 3, 5))
    r.swipe(782, 720)
    r.run(1.5)
    pa = r.sim.page
    r.swipe(782, 720)
    r.run(1.5)
    pb = r.sim.page
    r.swipe(782, 720)
    r.run(1.5)
    pc = r.sim.page
    r.swipe(20, 300)
    r.run(1.5)
    pd = r.sim.page
    check("KS6 in use 1, 3, 5: right = 3, 5, then stays on 5 (6 not added); left = back to 3 (4 skipped)",
          (pa, pb, pc, pd) == (5, 9, 9, 5) and not r.sim.band(6)["used"] and not r.sim.band(4)["used"],
          (pa, pb, pc, pd))
    r = rig5(p, used=(2, 3), band=2)
    m = r.mark()
    r.swipe(20, 300)
    r.run(1.5)
    check("KS6 swipe in from the left on band 2 (the lowest in use): nothing, band 1 not added", r.sim.page == 3 and
          not r.sim.band(1)["used"] and sent(r, m) == [], (r.sim.page, sent(r, m)[:3]))
    p.NEW_BAND_PAST_LAST = True
    r = rig5(p, used=(1, 2, 3, 4, 5), band=5)
    r.swipe(782, 720)
    r.run(1.5)
    p.NEW_BAND_PAST_LAST = False
    check("KS6 line 41 True again: a swipe past the last band adds one (as v0.9.20)", r.sim.band(6)["used"] and
          r.sim.page == 11, r.sim.page)
    # KS7 the Band Picker still adds a band (only the swipe's adding is off)
    r = rig5(p, used=(1, 2, 3, 4, 5))
    r.key(1)
    r.run(0.05)
    r.key(6)
    r.run(2.5)
    check("KS7 Band Picker + unused band 6 (key 6): added (Used + On) and the knobs there", r.sim.band(6)["used"] and
          r.sim.page == 11 and r.app.picker is None, (r.sim.page, r.app.picker))
    # KS8 AudioSuite mode: key 1 in the AudioSuite band's strip colour
    ra = rig_as(p, order=("as", "ins", "edit"))
    ra.run(0.6)
    sb = ra.app.suite["band"] if ra.app.suite else None
    ka = keys(ra)
    check("KS8 AudioSuite mode: key 1 = 'Band Picker' in the AudioSuite band's strip colour; key 2 'Presets' (rev 44)",
          sb is not None and ka[0] == ("Band Picker", "", "key", None, None, p.strip_colour(sb)) and
          ka[1] == ("Presets", "", "key"), (sb, ka[:2]))
    # KS9 the texts: the guide's step 8, the AX line, the SD+ help
    check("KS9 the FabPL.app guide's step 8 names the Band Picker (not Band 1 / Bands); the SD+ help lists the shipped "
          "keys (1 Band Picker, 2 Presets (rev 44) ... 8 Dynamics)", "\n8. The Band Picker, Range, Shape, Fine and "
          "Dynamics need macOS' Accessibility:" in p.GUIDE_TEXT_APP and "Band 1, Bands" not in p.GUIDE_TEXT_APP and
          "Keys (Standard): 1 Band Picker, 2 Presets, 3 On/Off, 4 Solo Band, 5 Fine (hold), 6 Range, 8 Dynamics." in
          p.HELP_SD, p.HELP_SD[-260:])
    check("KS10 %s" % VERSION, p.VERSION == VERSION == "v0.9.31", p.VERSION)       # rev 43: v0.9.24


class OsProxy:
    """rev 41: the os module with one function replaced (a module's own os.rename fails, the rest is real)."""

    def __init__(self, **over):
        self.over = over

    def __getattr__(self, name):
        return self.over[name] if name in self.over else getattr(os, name)


def unit_checks_v0922(path):
    """Rev 41 (v0.9.22, session 66; the user's list) - part KT: lines 296-298 (KT1); the start's hide timer (KT2); Fine
    on a Notch (KT3); the DeckKeeper - no SD+ / found / unplugged / held / blocked, held keys let go (KT4); the texts
    (KT5); settings.txt updated at a new version, the user's changes kept (KT6-KT8)."""
    p = load(path, "kt", "shipped")
    src = open(path, encoding="utf-8").read().split("\n")
    # KT1 lines 296-298, checked
    check("KT1 lines 296-298 = WINDOW_HIDE_AFTER_S 30 (rev 43: v0.9.24) / SD_RECHECK_S 2.0 / NOTCH 5; the settings pass",
          src[295].startswith("WINDOW_HIDE_AFTER_S = 30 ") and src[296].startswith("SD_RECHECK_S = 2.0 ") and
          src[297].startswith("NOTCH = 5 ") and p.settings_problems() == [], (src[295:298], p.settings_problems()))
    for name, line, bads, goods in (("WINDOW_HIDE_AFTER_S", 296, (-1, 0.5, 601, True, "20", None), (0, 1, 2.5, 600)),
                                    ("SD_RECHECK_S", 297, (0, 0.4, 61, True, "2", None), (0.5, 2, 60.0)),
                                    ("NOTCH", 298, (-1, 10, 0, True, "5", None), (1, 9))):
        keep = getattr(p, name)
        for bad in bads:
            setattr(p, name, bad)
            probs = p.settings_problems()
            setattr(p, name, keep)
            check("KT1 %s = %r refused, line %d named" % (name, bad, line),
                  any("%s (line %d)" % (name, line) in x for x in probs), probs)
        for good in goods:
            setattr(p, name, good)
            probs = p.settings_problems()
            setattr(p, name, keep)
            check("KT1 %s = %r taken" % (name, good), probs == [], probs)

    # KT2 the start's hide timer: counts down on the Hide button, hides at 0; the icon / a window button = no timer
    def window(answers=()):
        gw = GuiWorld(answers=list(answers))
        AK, FD = fake_appkit(gw)
        log = ListLog()
        clock = [100.0]
        gui = p.MenuBar(AK, FD, lambda: None, threading.Event(), log)
        gui.clock = lambda: clock[0]
        gui.build()
        hb = [b for b in gw.buttons if b.action == "fplHide:"][0]
        return gw, gui, clock, hb, log

    def at(gui, clock, t):
        clock[0] = t
        gui.tick()
    p.HIDE_TAKES_TURNS = False               # rev 43: the plain count first (v0.9.22's; v0.9.24's turns: part KV)
    gw, gui, clock, hb, log = window()
    pan = gw.panels[0]
    check("KT2 at the start: shown, the Hide button counts down from '30 s' (rev 43: line 296 = 30)", pan.visible and
          hb.title == "Hide" and hb.shown == "30 s" and gui.hide_at == 130.0, (pan.visible, hb.shown, gui.hide_at))
    at(gui, clock, 105.2)
    s25 = hb.shown
    at(gui, clock, 129.95)
    s1 = hb.shown
    p.HIDE_TAKES_TURNS = True
    check("KT2 turns off: 5.2 s later '25 s' (seconds left, rounded up), at 29.95 s '1 s'; still shown", s25 == "25 s"
          and s1 == "1 s" and pan.visible, (s25, s1))
    at(gui, clock, 130.0)
    check("KT2 at 30 s: hidden as with Hide, the button says Hide again, the log says so", not pan.visible and
          hb.shown == "Hide" and gui.hide_at is None and any("(window hidden by its 30 s start timer" in x
                                                              for x in log.lines), (pan.visible, hb.shown, log.lines))
    n = len(hb.retitles)
    gw.press(gw.items[0].btn)
    at(gui, clock, 300.0)
    check("KT2 shown again from the icon by the clock: no timer (stays up, Hide, not retitled)", pan.visible and
          hb.shown == "Hide" and len(hb.retitles) == n, (pan.visible, hb.retitles[n:]))
    gw, gui, clock, hb, log = window()
    at(gui, clock, 103.0)
    gw.press(gw.items[0].btn)
    gw.press(gw.items[0].btn)
    at(gui, clock, 150.0)
    check("KT2 the icon clicked during the count (hide + show): the timer ends - shown, 'Hide'", gw.panels[0].visible and
          hb.shown == "Hide" and gui.hide_at is None, (gw.panels[0].visible, hb.shown))
    gw, gui, clock, hb, log = window()
    at(gui, clock, 104.0)
    gw.press(hb)
    check("KT2 Hide clicked during the count: hidden at once, 'Hide'", not gw.panels[0].visible and hb.shown == "Hide" and
          gui.hide_at is None, (gw.panels[0].visible, hb.shown))
    gw, gui, clock, hb, log = window(answers=[1000])
    at(gui, clock, 102.0)
    gw.press([b for b in gw.buttons if b.action == "fplGuide:"][0])
    at(gui, clock, 150.0)
    check("KT2 the HUI setup guide opened during the count: the timer ends (the window stays)", gw.panels[0].visible and
          hb.shown == "Hide" and len(gw.alerts) == 1, (gw.panels[0].visible, hb.shown))
    gw, gui, clock, hb, log = window()
    gui.modal = True
    at(gui, clock, 131.0)                    # rev 43: line 296 = 30 (was 121.0 at 20 s)
    held = gw.panels[0].visible
    gui.modal = False
    at(gui, clock, 131.3)
    check("KT2 an alert open at 0: it waits, then hides", held and not gw.panels[0].visible, held)
    p.WINDOW_HIDE_AFTER_S = 0
    gw, gui, clock, hb, log = window()
    at(gui, clock, 500.0)
    p.WINDOW_HIDE_AFTER_S = 30
    check("KT2 line 296 = 0: no timer (never retitled, stays up)", gw.panels[0].visible and hb.retitles == [] and
          gui.hide_at is None, hb.retitles)
    p.STANDALONE[0] = True
    gw, gui, clock, hb, log = window()
    p.STANDALONE[0] = False
    check("KT2 the standalone's row (Expert, About): its Hide button counts too", hb.frame.size.width == 74 and
          hb.shown == "30 s", (hb.frame.size.width, hb.shown))
    gui.close()

    # KT3 Fine on a Notch: aimed as a Bell at 0 dB (its Gain plays no part); a Notch nearby no longer refuses the aim
    def aim_on(r, max_s=1.5):
        r.hold(5, True)
        return r.until(lambda: r.app.aim is not None and r.app.aim.state == "on", max_s)
    r = rig4(p, gui={"shapes": {4: 5}})
    ok = aim_on(r)
    g = r.gui
    spot = (WIN_FRAME[0] + gx(1029.4) - 6, WIN_FRAME[1] + gy(0.0) - 62)
    check("KT3 band 4 = Notch (+8.09 dB in its Gain): Fine aims at the Hz value above the 0 dB line", ok and g.moves and
          math.hypot(g.moves[-1]["at"][0] - spot[0], g.moves[-1]["at"][1] - spot[1]) < 0.01 and
          "not a Bell" not in r.logtext(), (ok, g.moves[-1]["at"] if g.moves else None, spot))
    f0 = g.bands[4]["Frequency"]
    for _ in range(3):
        r.turn(2, 1)
        r.run(0.5)
    g.settle()
    check("KT3 ... knob 2 = scrolls there: Frequency +0.234 %", abs(g.bands[4]["Frequency"] / f0 - 1.00078 ** 3) < 1e-6,
          g.bands[4]["Frequency"] / f0)
    r.hold(5, False)
    r.run(0.5)
    g.bands[4]["Gain"] = 3.0                           # a Notch's Gain moves nothing: the spot memory still holds
    n0 = len(r.logtext())
    ok2 = aim_on(r)
    check("KT3 ... its Gain changed, held again: the remembered spot is used ('it hit last time')", ok2 and
          "it hit last time" in r.logtext()[n0:], r.logtext()[n0:][-400:])
    r.hold(5, False)
    r.run(0.3)
    r = rig4(p, gui={"shapes": {5: 5}, "freqs": {5: 1029.4}, "gains": {5: 8.09}})
    ok = aim_on(r)
    check("KT3 band 5 a Notch at band 4's frequency (its Gain = band 4's +8.09): its dot is on the 0 dB line (57 pt "
          "below band 4's) - band 4 is aimed (v0.9.21 refused: 'not a Bell: its dot height is not known')",
          ok and "its dot height is not known" not in r.logtext() and "too close" not in r.logtext(),
          (ok, r.logtext()[-300:]))
    r.hold(5, False)
    r.run(0.3)
    r = rig4(p, gui={"shapes": {4: 1}})
    r.hold(5, True)
    r.run(0.6)
    check("KT3 a Low Shelf still refused (HUI Fine), named", r.app.aim is None and "band 4 is not a Bell or a Notch "
          "(Shape 1" in r.logtext(), r.logtext()[-300:])
    r.hold(5, False)

    # KT4 the DeckKeeper on fakes: the worker thread's check() with explicit times
    w = World()
    w.decks = []

    class DM:
        def __init__(self, transport=None):
            w.order.append("enumerate")

        def enumerate(self):
            if w.hid_error == "boom":
                raise OSError("no hidapi")
            return list(w.decks)
    libs = {"hid": types.SimpleNamespace(__file__="/fake/hid.so"), "DeviceManager": DM}
    r = rig5(p)
    used = []
    k = p.DeckKeeper(libs, FakeHidC(w), queue.Queue(), r.log, owners=())
    k.app = r.app
    k.drawer = types.SimpleNamespace(use=used.append)
    t = 10.0
    k.find(t)
    log = r.logtext()
    check("KT4 no SD+: red 'No Stream Deck +' (status before all else) + one log line; nothing opened", k.deck is None and
          r.app.sd_missing == ("No Stream Deck +", "Plug in the Stream Deck + - FabPL takes it by itself") and
          r.app.status(r.clock.t)[:2] == ("red", "No Stream Deck +") and log.count("No Stream Deck + found") == 1 and
          "open" not in w.order, (r.app.sd_missing, w.order))
    k.check(11.0)
    a = w.order.count("enumerate")
    k.check(12.0)
    k.check(14.0)
    check("KT4 it looks again every SD_RECHECK_S (not before), the log line not repeated",
          a == 1 and w.order.count("enumerate") == 3 and r.logtext().count("No Stream Deck + found") == 1,
          (a, w.order.count("enumerate")))
    w.decks.append(FakeDeck(w))
    k.check(16.0)
    d = k.deck
    check("KT4 plugged in: opened for this app alone (exclusive, 500 Hz), brightness, callbacks, drawn on it, the red "
          "gone, an event + a log line 'took it by itself'", d is w.deck and "exclusive 1" in w.order and
          "poll %d" % p.POLL_HZ in w.order and ("brightness", p.BRIGHTNESS) in d.writes and d.key_cb is not None and
          used == [d] and r.app.sd_missing is None and r.app.redraw_all and
          any(e["text"] == "Stream Deck + found - FabPL took it" for e in r.app.events) and
          "(FabPL took it by itself - no restart)" in r.logtext(), (w.order, used, r.app.sd_missing))
    r.app.handle((r.clock.t, "key", 4, True))          # Fine held (key 5)
    r.app.handle((r.clock.t, "key", 7, True))          # the Mode key held
    fine_on = r.app.fine
    d.read_thread.running = False                     # unplugged: the library's reader ends
    k.check(16.5)
    check("KT4 its reader stopped: let go (callbacks off, closed), drawn on nothing, red 'Stream Deck + unplugged'; "
          "Fine let go, the held Mode key forgotten (no tap = still Standard)", fine_on and k.deck is None and
          d.closed and d.key_cb is None and used == [d, None] and not r.app.fine and r.app.keys_down == [False] * 8
          and r.app.mode == "standard" and r.app.mode_key_t is None and r.app.sd_missing == (
              "Stream Deck + unplugged", "Plug it in again - FabPL takes it by itself") and
          "The Stream Deck + is gone (its reader stopped" in r.logtext(), (fine_on, r.app.fine, r.app.keys_down,
                                                                            r.app.mode, r.app.sd_missing))
    w.decks = [FakeDeck(w)]
    k.check(16.6)
    early = k.deck
    k.check(18.6)
    d2 = k.deck
    d2.present = False                                # gone from USB, the reader not told
    k.check(19.0)
    held = k.deck
    k.check(20.7)
    check("KT4 back after SD_RECHECK_S; then no longer on USB (connected() False): let go at the next check",
          early is None and d2 is not None and held is d2 and k.deck is None and d2.closed and
          "it is no longer on USB" in r.logtext(), (early, d2, held, k.deck))
    w.decks = [FakeDeck(w)]
    k.check(23.0)
    r.app.picker = {"bands": [], "used": set(), "hz": {}, "first": 0, "cur": 1, "entry": None, "t": 0}
    k.deck.read_thread.running = False
    k.check(23.1)
    check("KT4 the Bands picker open when the SD+ goes: closed", r.app.picker is None, r.app.picker)
    w.decks = [FakeDeck(w)]
    w.open_error, w.hid_error = True, "e00002c5 exclusive access"
    k.check(25.5)
    k.check(27.6)
    k.check(29.7)
    check("KT4 held by another program: red 'Stream Deck + in use' + what to do; tried 3 times, the log text once",
          k.deck is None and r.app.sd_missing == ("Stream Deck + in use", "Another program holds it - quit it, FabPL "
                                                                           "then takes it") and
          r.logtext().count("Another program holds the SD+ for itself") == 1, (r.app.sd_missing, w.order[-6:]))
    k2 = p.DeckKeeper(libs, FakeHidC(w), queue.Queue(), r.log, owners=[("SoundFlow", ["SoundFlow"])])
    k2.find(1.0)
    w.hid_error = "e00002e2 not permitted"
    k3 = p.DeckKeeper(libs, FakeHidC(w), queue.Queue(), r.log)
    k3.find(1.0)
    p.BUNDLE[0] = True
    k4 = p.DeckKeeper(libs, FakeHidC(w), queue.Queue(), r.log)
    k4.find(1.0)
    p.BUNDLE[0] = False
    check("KT4 the window texts: SoundFlow named; macOS blocked = Input Monitoring for Terminal / FabPL.app",
          k2.missing == ("Stream Deck + in use", "SoundFlow holds it - quit it, FabPL then takes it") and
          k3.missing == ("Stream Deck + blocked by macOS", "Input Monitoring: switch Terminal on, then open Terminal "
                                                           "again") and
          k4.missing == ("Stream Deck + blocked by macOS", "Input Monitoring: switch Fabulous Plus Link on, then open "
                                                           "FabPL again"), (k2.missing, k3.missing, k4.missing))
    w.open_error, w.hid_error = False, "boom"
    k5 = p.DeckKeeper(libs, FakeHidC(w), queue.Queue(), r.log)
    k5.find(1.0)
    w.hid_error = ""
    check("KT4 the HID library fails: red 'Stream Deck + not readable', logged, tried again later", k5.missing == (
        "Stream Deck + not readable", "The HID library failed - see the log") and "could not use the HID library (OSError: "
        "no hidapi) - FabPL tries again every 2 s" in r.logtext() and k5.next_look == 3.0, k5.missing)
    k6 = p.DeckKeeper(libs, FakeHidC(w), queue.Queue(), r.log)
    k6.closing = True
    n = w.order.count("enumerate")
    k6.check(50.0)
    check("KT4 quitting (closing): no new look", w.order.count("enumerate") == n and k6.deck is None, k6.deck)
    from PIL import Image, ImageDraw, ImageFont
    dr = p.Drawer(None, p.Pics({"Image": Image, "ImageDraw": ImageDraw, "ImageFont": ImageFont}), r.log)
    try:
        dr.write(("key", 0), ("Solo", "", "key"))
        dr.blank()
        quiet = True
    except Exception as exc:
        quiet = exc
    check("KT4 the drawer with no SD+: draws nothing and blanks nothing, no error", quiet is True and dr.closed, quiet)
    # KT5 the texts: no "start the app again" where FabPL now tries again by itself
    owners = [("SoundFlow", ["SoundFlow"])]
    t_own = p.open_failure_text(OSError("x"), "e00002c5 exclusive access", owners)
    t_busy = p.open_failure_text(OSError("x"), "e00002c5 exclusive access")
    t_other = p.open_failure_text(OSError("x"), "")
    check("KT5 held / other: 'FabPL tries again every 2 s and takes the SD+ when it is free (no restart)' - not 'start "
          "the app again'", all("FabPL tries again every 2 s and takes the SD+ when it is free (no restart)." in x and
                                "start the app again" not in x for x in (t_own, t_busy, t_other)) and
          [p.open_failure_kind(OSError("x"), e, o) for e, o in (("e00002e2 not permitted", owners), ("busy", owners),
                                                                ("e00002c5", ()), ("", ()))] ==
          ["blocked", "owners", "busy", "other"], (t_own[-160:], t_other[-160:]))

    # KT6 written_by (rev 48: v0.9.22's update - settings_with, literal_values, SETTINGS_SHIPPED_BEFORE, the shipped
    # copy - is gone, and KT7 / KT8 with it; part KZ checks the backup that took its place)
    check("KT6 written_by: the head's version (None without)",
          p.written_by("# settings.txt - ..., written by FabPL v0.9.20\n# x\n") == "v0.9.20" and
          p.written_by("A = 1\n") is None and p.written_by("x") is None, p.written_by("x"))
    # KT8b FabPL.app's start dialog still falls back to the log's last line (v0.9.22: a missing SD+ no longer returns 2,
    # so KJ4 no longer reaches it - a stand-in run() that logs a problem and returns 2 does)
    def stop_run(libs, api, log, *a, **kw):
        log.line("the last words of a start that stopped")
        return 2
    r = run_main(path, [], bundle=True, patch={"run": stop_run})
    check("KT8b FabPL.app, run() stops with 2 and no reason: the dialog shows the log's last line", r.rc == 2 and
          r.dialogs == ["the last words of a start that stopped"], (r.rc, r.dialogs))
    check("KT9 %s" % VERSION, p.VERSION == VERSION == "v0.9.31", p.VERSION)


MUTANTS += [
    # rev 37 (v0.9.18, session 63, S7 step 2): the dev build's own name in the texts that say what to allow
    ("v0918 version v0.9.17", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.17"'),
    ("v0918 who = APP_NAME again", '    return bundle_name() if BUNDLE[0] else "Terminal"',
     '    return APP_NAME if BUNDLE[0] else "Terminal"'),
    ("v0918 holder ignored", "    return BUNDLE_NAME[0] or APP_NAME", "    return APP_NAME"),
    ("v0918 name never read", "    BUNDLE_NAME[0] = running_bundle_name() if bundle else None",
     "    BUNDLE_NAME[0] = None"),
    ("v0918 name read in Terminal too", "    BUNDLE_NAME[0] = running_bundle_name() if bundle else None",
     "    BUNDLE_NAME[0] = running_bundle_name()"),
    ("v0918 any bundle's name", '        if not str(b.bundleIdentifier() or "").startswith("local.fabpl."):',
     "        if False:"),
    ("v0918 name not trimmed", '"CFBundleName") or "").strip() or None', '"CFBundleName") or "") or None'),
    ("v0918 NSBundle failure = crash", "    except Exception:\n        return None\n\n\ndef bundle_name():",
     "    except (ImportError, AttributeError):\n        return None\n\n\ndef bundle_name():"),   # KR1's failure case
    ("v0918 guide not named", "        return as_named(GUIDE_TEXT_APP) if BUNDLE[0] else GUIDE_TEXT_LINK",
     "        return GUIDE_TEXT_APP if BUNDLE[0] else GUIDE_TEXT_LINK"),
    ("v0918 note not named", "            return as_named(START_NOTE_NO_AX)           # v0.9.18",
     "            return START_NOTE_NO_AX           # v0.9.18"),
    ("v0918 note red by the shipped text only", " or note == as_named(START_NOTE_NO_AX)   # v0.9.13",
     " or note == START_NOTE_NO_AX   # v0.9.13"),
    ("v0918 note two lines by the shipped text only", "        two = text == as_named(START_NOTE_NO_AX)",
     "        two = text == START_NOTE_NO_AX"),
    ("v0918 title APP_NAME", 'self.panel.setTitle_("%s %s" % (bundle_name(), VERSION))',
     'self.panel.setTitle_("%s %s" % (APP_NAME, VERSION))'),
    ("v0918 Input Monitoring APP_NAME", '"open FabPL again." % bundle_name() if BUNDLE[0] else',
     '"open FabPL again." % APP_NAME if BUNDLE[0] else'),
    ("v0918 named twice", " if name != APP_NAME and name not in text else text", " if name != APP_NAME else text"),
]

MUTANTS += [
    # rev 38 (v0.9.19, session 64, the user after test 72): the standalone's Settings button is named Expert
    ("v0919 version v0.9.18", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.18"'),
    ("v0919 button named Settings again", '("Expert", "fplSettings:", 142, 82)', '("Settings", "fplSettings:", 142, 82)'),
    ("v0919 log says Settings", 'self.log.line("(Expert in the window: %s)" % (',
     'self.log.line("(Settings in the window: %s)" % ('),
    ("v0919 About names the Settings button", "(the Expert button). FabPL's logs", "(the Settings button). FabPL's logs"),
    ("v0919 first-start note says Settings", "(the window's Expert button opens it)", "(the window's Settings opens it)"),
]

MUTANTS += [
    # rev 39 (v0.9.20, session 65, S7 step 4): the About text names the licensor, the added condition and the licence file
    ("v0920 version v0.9.19", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.19"'),
    ("v0920 About without the copyright line", "Copyright (c) 2026 Frode Løes Hvatum. Source-available",
     "Source-available"),
    ("v0920 About without the added condition", "with the Commons Clause and one added condition (FabPL-LICENSE.txt",
     "with the Commons Clause (FabPL-LICENSE.txt"),
    ("v0920 About names the LICENSE file beside the app", "(FabPL-LICENSE.txt in Contents/Resources/Licenses inside the "
     "app)", "(the LICENSE file)"),
    ("v0920 About drops paid work / not for sale", "free to use, also in paid work; not for sale; not open source.",
     "not open source."),
]

MUTANTS += [
    # rev 40 (v0.9.21, session 66, the user): key 1 Band Picker in the strip's colour, key 2 blank, key 8 Dynamics / Back,
    # swipes only between the bands in use
    ("v0921 version v0.9.20", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.20"'),
    ("v0921 key 1 Band 1 again", 'KEY_ACTIONS = {1: "bands", 2: "presets", 3: "on off"',      # rev 44: re-aimed
     'KEY_ACTIONS = {1: "band 1", 2: "bands", 3: "on off"'),
    ("v0921 Dynamics key 2 Band 1", 'KEY_ACTIONS_DYNAMICS = {1: "bands", 2: "presets", 4: "solo"',   # rev 44: was
     'KEY_ACTIONS_DYNAMICS = {1: "bands", 2: "band 1", 4: "solo"'),            # "... not blank"; rev 46: re-aimed
    ("v0921 title Bands", 'KEY_TITLES = {1: "Band Picker",', 'KEY_TITLES = {1: "Bands",'),
    ("v0921 key 8 says Standard", '6: "Range", 8: "Dynamics"}', '6: "Range", 8: "Standard"}'),
    ("v0921 Dynamics key 8 says Mode", '7: "Byp Dyn", 8: "Back"}', '7: "Byp Dyn", 8: "Mode"}'),    # rev 44: re-aimed
    ("v0921 a swipe adds a band again", "NEW_BAND_PAST_LAST = False ", "NEW_BAND_PAST_LAST = True "),
    ("v0921 key 1 never in the strip's colour", "                             back if banner is None else None))",
     "                             None))"),
    ("v0921 key 1 coloured under a banner", "back if banner is None else None))", "back))"),
    ("v0921 bands key drawn as any key", 'if action == "bands":                # v0.9.21', 'if False:  # v0.9.21'),
    ("v0921 the colour not drawn", 'back = look[5] if len(look) > 5 and style != "down" else None', "back = None"),
    ("v0921 the colour on a press", 'back = look[5] if len(look) > 5 and style != "down" else None',
     "back = look[5] if len(look) > 5 else None"),
    ("v0921 white text on any colour", "fill=text_on(back) if back else\n", "fill=(255, 255, 255) if back else\n"),
    ("v0921 never two lines", '        elif not fits(label, size) and " " in label.strip():', "        elif False:"),
    ("v0921 never smaller", "        while size > 12 and not all(fits(x, size) for x in lines):", "        while False:"),
    ("v0921 cut at the first space", "key=lambda k: abs(k - len(text) / 2.0))", "key=lambda k: k)"),
    ("v0921 the lines on top of each other", "top + n * (size + 4)", "top"),
    ("v0921 two lines not raised", " - (len(lines) - 1) * ((size + 4) // 2)", ""),
    ("v0921 guide names Band 1 again", "8. The Band Picker, Range, Shape, Fine and Dynamics need",
     "8. Band 1, Bands, Range, Shape, Fine and Dynamics need"),
    ("v0921 AX line names Band 1 again", 'while FabPL ran: the Band Picker, Range, Shape, "',
     'while FabPL ran: Band 1, Bands, Range, Shape, "'),
]

MUTANTS += [
    # rev 41 (v0.9.22, session 66, the user's list): lines 296-298, the hide timer, Notch Fine, the DeckKeeper (no SD+ =
    # red + a text, taken by itself), settings.txt updated at a new version
    ("v0922 version v0.9.21", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.21"'),
    ("v0922 hide timer 25 s", "WINDOW_HIDE_AFTER_S = 30 ", "WINDOW_HIDE_AFTER_S = 25 "),   # rev 43: re-aimed (30)
    ("v0922 hide timer 0 refused", "WINDOW_HIDE_AFTER_S == 0 or 1 <= WINDOW_HIDE_AFTER_S <= 600",
     "1 <= WINDOW_HIDE_AFTER_S <= 600"),
    ("v0922 SD recheck not checked", 'problems.append("SD_RECHECK_S (line 297) must be',
     'print("SD_RECHECK_S (line 297) must be'),
    ("v0922 NOTCH may be BELL", " or NOTCH == BELL:", ":"),
    ("v0922 no start timer", "        if WINDOW_HIDE_AFTER_S:                  # v0.9.22 (user)",
     "        if False:  # v0.9.22 (user)"),
    ("v0922 timer only when the view changes", "        self.count_down()                        # v0.9.22: the start's",
     "        pass  # the start's"),
    ("v0922 count rounded down", "        n = int(math.ceil(left))", "        n = int(left)"),   # rev 43: re-aimed
    ("v0922 hides behind an alert", "            if self.modal:\n                return\n            self.log.line(",
     "            self.log.line("),
    ("v0922 the icon keeps the timer", "        self.end_count()                      # v0.9.22: opened (or closed)",
     "        pass  # opened (or closed)"),
    ("v0922 Hide keeps the timer", "        self.end_count()                      # v0.9.22: the Hide button",
     "        pass  # the Hide button"),
    ("v0922 the guide keeps the timer", "        self.end_count()                         # v0.9.22: a click in the window",
     "        pass  # a click in the window"),
    ("v0922 Hide button not found", '            if action == "fplHide:":\n                self.hide_button = b',
     '            if False:\n                self.hide_button = b'),
    ("v0922 Hide text not put back", '        self.hide_at = None\n        self.set_hide_text("Hide")',
     "        self.hide_at = None"),
    ("v0922 Notch refused again", "shape not in (BELL, NOTCH):", "shape != BELL:"),
    ("v0922 Notch aimed at its Gain", '            db, why = 0.0, ""', '            why = ""'),
    ("v0922 Notch memory by its Gain", "gain_text = NOTCH_GAIN if notch else self.read(", "gain_text = self.read("),
    ("v0922 Notch memory stored with its Gain", "NOTCH_GAIN if notch else self.snap.get(", "self.snap.get("),
    ("v0922 other Notch unknown again", "            if oshape == NOTCH or (odb is not None and oshape == BELL):",
     "            if odb is not None and oshape == BELL:"),
    ("v0922 other Notch at its Gain", "o = dot_xy(ohz, 0.0 if oshape == NOTCH else odb, rng, shift)",
     "o = dot_xy(ohz, odb, rng, shift)"),
    ("v0922 keeper never asked", "                keeper.check(t)                  # v0.9.22", "                pass  #"),
    ("v0922 status ignores the SD+", "        if self.sd_missing is not None and not self.term_sd:   # v0.9.22 (user)",
     "        if False:   # v0.9.22 (user)"),                                                   # rev 44: re-aimed
    ("v0922 looks every tick", "        self.next_look = t + SD_RECHECK_S\n        original_find",
     "        self.next_look = t\n        original_find"),
    ("v0922 missing said each time", "        if text != self.said:", "        if True:"),
    ("v0922 found keeps the red", "            self.app.sd_missing = None\n            self.app.redraw_all = True",
     "            self.app.redraw_all = True"),
    ("v0922 found not drawn on", "        if self.drawer is not None:\n            self.drawer.use(deck)",
     "        if False:\n            self.drawer.use(deck)"),
    ("v0922 a stopped reader ignored", "        if th is not None and not th.is_alive():\n            self.lose(",
     "        if False:\n            self.lose("),
    ("v0922 connected never asked", '            fn = getattr(self.deck, "connected", None)', "            fn = None"),
    ("v0922 lost keeps keys held", "        if self.app is not None:\n            self.app.sd_gone(t)",
     "        if False:\n            self.app.sd_gone(t)"),
    ("v0922 a held Mode key = a tap", '            if self.key_down_action[i] in ("fine", "audition"):',
     "            if True:"),
    ("v0922 the picker stays", '        self.picker_close(t, "the SD+ is gone")', "        pass"),
    ("v0922 lost deck not closed", "        try:\n            deck.close()\n        except Exception:\n            pass\n"
     "        if self.drawer is not None:\n            self.drawer.use(None)",
     "        if self.drawer is not None:\n            self.drawer.use(None)"),
    ("v0922 quitting still looks", "        if self.closing:\n            return\n        if self.deck is None:",
     "        if self.deck is None:"),
    ("v0922 owners not named in the window", 'if kind == "owners":\n        return "Stream Deck + in use"',
     'if kind == "never":\n        return "Stream Deck + in use"'),
    ("v0922 owner text says start again", 'why = "%s %s the SD+ for itself. Quit it - %s" % (',
     'why = "%s %s the SD+ for itself. Quit it, then start the app again.%.0s" % ('),
    ("v0922 tries-again text gone", '    again = "FabPL tries again every %g s and takes the SD+ when it is free (no '
     'restart)." % SD_RECHECK_S', '    again = "Then start the app again."'),
    ("v0922 drawing on no deck", "            if self.closed or self.deck is None:", "            if self.closed:"),
    ("v0922 blanking no deck", "            if self.deck is None:                         # v0.9.22: no SD+ at quit\n"
     "                return\n", ""),
    # rev 48 (v0.9.29): the 15 copies of v0.9.22's settings update (settings_update, settings_with, the shipped copy)
    # dropped - that code is gone; written_by stays (it now tells another version's file)
    ("v0922 the head's version never read", "    return m.group(1) if m else None", "    return None"),
]


REAL_POPEN = subprocess.Popen


def unit_checks_v0923(path):
    """Rev 42 (v0.9.23 = OWN FOLDER, session 67, S8 prep; the user: "Let Paths follow the files' own folder"): lines
    105 / 107 / 120 / 123 / 124 / 262 hold file names and %(python)s / %(folder)s; folder_places fills them from the
    file's REAL folder (a link to it = the real folder, as the dev build) and the Python that runs; shown_path ("~" for
    the home folder only), command_path (quoted, "~/" outside the quotes); a full path on a line kept; the wrong-'hid'
    text; a socket path too long = said so; no folder of this Mac in fabpl.py; the docstring's MIDI line names no
    device."""
    src = open(path, encoding="utf-8").read()
    lines = src.split("\n")
    p = load(path, "ku")
    on = {105: 'LINK_SOCKET = "fabpl_link.sock" ', 107: 'LINK_RUN_LINE = "%(python)s %(folder)s/fabpl_link.py" ',
          120: 'LOG_FILE = "fabpl_log.txt" ', 123: 'RUN_LINE = "%(python)s %(folder)s/fabpl.py" ',
          124: 'INSTALL_LINE = "%(python)s -m pip install streamdeck hidapi pillow python-rtmidi"',
          262: 'QUARTZ_LINE = "%(python)s -m pip install pyobjc-framework-Quartz"'}
    check("KU1 lines 105 / 107 / 120 / 123 / 124 / 262: file names and %(python)s / %(folder)s, on their lines",
          all(lines[n - 1].startswith(t) for n, t in on.items()), [lines[n - 1][:60] for n in on])
    check("KU1 no folder of this Mac in fabpl.py (its folder's name, ~/Desktop, env/bin/); the docstring: 'no other "
          "MIDI port is opened or listened to'", "/%s/" % os.path.basename(bench_folder(__file__)) not in src
          and "~/Desktop" not in src and "env/bin/" not in src and
          "no other MIDI port is\nopened or listened to." in p.__doc__, [x for x in lines if "no other MIDI port" in x][:2])
    # KU2 at import: this file's folder + this Python
    got = tuple(getattr(p, n) for n in p.PLACE_NAMES)
    check("KU2 folder_places at import: socket + log in this file's folder, the run / install lines with this Python "
          "(~ for the home folder)", got == bench_lines(path) and p.FOLDER == bench_folder(path), (got, bench_lines(path)))
    # KU3 loaded through a link (the dev build's bundle links to the source): the REAL file's folder
    d = tempfile.mkdtemp(prefix="fabpl_ku_")
    via = os.path.join(d, "fabpl.py")
    os.symlink(os.path.realpath(path), via)
    q = load(via, "ku3")
    check("KU3 loaded through a link (as the dev build): the real file's folder, not the link's", q.FOLDER ==
          bench_folder(path) != os.path.realpath(d) and q.LINK_SOCKET == bench_lines(path)[0], (q.FOLDER, d))
    # KU4 another Mac: a folder and a Python with spaces; one in the home folder
    fill = p.folder_places("/Volumes/Work Disk/Fab PL", "/opt/py 3/bin/python3")
    py = "'/opt/py 3/bin/python3'"
    check("KU4 a folder + Python with spaces: the files plain, the command lines quoted for Terminal",
          (p.LINK_SOCKET, p.LOG_FILE, p.LINK_RUN_LINE, p.RUN_LINE, p.INSTALL_LINE, p.QUARTZ_LINE) == (
              "/Volumes/Work Disk/Fab PL/fabpl_link.sock", "/Volumes/Work Disk/Fab PL/fabpl_log.txt",
              py + " '/Volumes/Work Disk/Fab PL'/fabpl_link.py", py + " '/Volumes/Work Disk/Fab PL'/fabpl.py",
              py + " -m pip install streamdeck hidapi pillow python-rtmidi",
              py + " -m pip install pyobjc-framework-Quartz") and fill == {
              "python": py, "folder": "'/Volumes/Work Disk/Fab PL'"}, (p.LINK_SOCKET, p.RUN_LINE, fill))
    home = os.path.expanduser("~").rstrip("/")
    p.folder_places(os.path.join(home, "My Code", "FabPL"), os.path.join(home, "venv", "bin", "python"))
    check("KU4 in the home folder: '~/' shown, kept outside the quotes (the shell still expands it)",
          p.LINK_SOCKET == "~/My Code/FabPL/fabpl_link.sock" and p.LOG_FILE == "~/My Code/FabPL/fabpl_log.txt" and
          p.RUN_LINE == "~/venv/bin/python ~/'My Code/FabPL'/fabpl.py", (p.LINK_SOCKET, p.RUN_LINE))
    p.folder_places()
    # KU5 shown_path / command_path
    got = [p.shown_path(home), p.shown_path(home + "/a b/c"), p.shown_path(home + "x/c"), p.shown_path("/tmp/x"),
           p.command_path(home + "/a b/c"), p.command_path(home + "/abc"), p.command_path("/tmp/a b"),
           p.command_path("/tmp/abc"), p.command_path(home)]
    want = ["~", "~/a b/c", home + "x/c", "/tmp/x", "~/'a b/c'", "~/abc", "'/tmp/a b'", "/tmp/abc", "~"]
    check("KU5 shown_path: the home folder (and only it, not a longer name) as ~; command_path: quoted where needed, "
          "~/ outside", got == want, list(zip(got, want)))
    # KU6 a line that holds a full path keeps it
    q = load(path, "ku6")
    q.PLACE_TEMPLATES["LOG_FILE"] = "/var/tmp/fab log.txt"
    q.PLACE_TEMPLATES["LINK_SOCKET"] = "~/x/fab.sock"
    q.folder_places()
    check("KU6 a full path on line 120 / 105 ('/...', '~/...') is kept, not put in the folder",
          q.LOG_FILE == "/var/tmp/fab log.txt" and q.LINK_SOCKET == "~/x/fab.sock", (q.LOG_FILE, q.LINK_SOCKET))
    # KU7 a wrong 'hid' package: the uninstall line names this Python's pip
    fake = types.ModuleType("hid")
    fake.__file__ = "/x/hid.py"
    p.rtmidi = types.ModuleType("rtmidi")
    why = with_module("hid", fake, p.load_libraries)
    check("KU7 a different 'hid' package: '<this Python> -m pip uninstall -y hid', then the install line",
          isinstance(why, str) and (bench_cmd(sys.executable) + " -m pip uninstall -y hid\n    " + bench_lines(path)[4])
          in why, why)
    # KU8 the link's socket path too long for macOS: said so (not "the link is not running")
    long_path = os.path.join(BENCH_TMP, "x" * 120 + ".sock")
    c = p.LinkConn(long_path)
    why = c.connect()
    c2 = p.LinkConn(os.path.join(d, "none.sock"))
    why2 = c2.connect()
    check("KU8 a socket path too long: 'too long for macOS (N bytes ...)' + move the folder; a missing link still "
          "'not running'", isinstance(why, str) and "The socket file's path is too long for macOS (%d bytes" % len(
              long_path.encode("utf-8")) in why and "Move this folder to a shorter path" in why and "not running" not in
          why and c.absent and isinstance(why2, str) and why2.startswith("The FabPL link is not running"), (why, why2))


MUTANTS += [
    # rev 42 (v0.9.23, session 67, S8 prep): the paths follow the file's own folder
    ("v0923 version v0.9.22", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.22"'),
    ("v0923 no folder_places at import", "\n\nfolder_places()\n", "\n\n"),
    ("v0923 files not in the folder", "            g[name] = shown_path(os.path.join(folder, os.path.expanduser(value)))",
     "            g[name] = value"),
    ("v0923 full path joined", "os.path.join(folder, os.path.expanduser(value))", "os.path.join(folder, value)"),
    ("v0923 templates never filled", '        if "%(" in value:\n            g[name] = value % fill',
     '        if False:\n            g[name] = value % fill'),
    ("v0923 python not quoted", '{"python": command_path(python or sys.executable or "python3")',
     '{"python": (python or sys.executable or "python3")'),
    ("v0923 folder not quoted", '"folder": command_path(folder)}', '"folder": folder}'),
    ("v0923 abspath not realpath", "FOLDER = os.path.dirname(os.path.realpath(__file__))",
     "FOLDER = os.path.dirname(os.path.abspath(__file__))"),
    ("v0923 home not shortened", '        return "~" + path[len(home):]', '        return path'),
    ("v0923 home prefix only", 'path.startswith(home + "/")', 'path.startswith(home)'),
    ("v0923 tilde inside quotes", '        return "~/" + shlex.quote(p[2:])', '        return shlex.quote(p)'),
    ("v0923 hid text fixed pip", 'command_path(sys.executable or "python3"), INSTALL_LINE))', '"pip", INSTALL_LINE))'),
    ("v0923 too long not said", '            if "too long" in str(exc):   # v0.9.23', '            if False:   # v0.9.23'),
    ("v0923 MIDI line names a device", "no other MIDI port is\nopened or listened to.",
     "no other MIDI port (a\nremote sends MIDI)."),
    ("v0923 install line old pip", 'INSTALL_LINE = "%(python)s -m pip install', 'INSTALL_LINE = "~/env/bin/pip install'),
]


def unit_checks_v0924(path):
    """Rev 43 (v0.9.24 = HIDE TAKES TURNS, session 67; the user after test 75: "switches back and forth between the count
    down and the word Hide. Every other seconed. And start at 30 seconds."): line 296 = 30; HIDE_TAKES_TURNS True after
    SETTINGS_SHIPPED_BEFORE (not in settings.txt); the start's Hide button shows the count on the start's own second and
    "Hide" the next, in turn, to the end; an odd or fractional start begins with its count too; False = the count only;
    Hide clicked on a "Hide" second hides at once. (Opened from the icon = no count: KT2.)"""
    src = open(path, encoding="utf-8").read().split("\n")
    p = load(path, "kv", "shipped")
    where = [i for i, x in enumerate(src) if x.startswith("HIDE_TAKES_TURNS = ")]
    before = [i for i, x in enumerate(src) if x.startswith("NOTCH_GAIN = ")]    # rev 48: SETTINGS_SHIPPED_BEFORE gone
    check("KV1 line 296 WINDOW_HIDE_AFTER_S = 30; HIDE_TAKES_TURNS = True once, after NOTCH_GAIN (rev 48), not in "
          "settings.txt; the settings pass", src[295].startswith("WINDOW_HIDE_AFTER_S = 30 ") and
          p.WINDOW_HIDE_AFTER_S == 30 and p.HIDE_TAKES_TURNS is True and len(where) == 1 and before and
          where[0] > before[0] and "HIDE_TAKES_TURNS" not in p.settings_names() and p.settings_problems() == [],
          (src[295][:40], where, before))

    def window(start):
        gw = GuiWorld(answers=[])
        AK, FD = fake_appkit(gw)
        clock = [100.0]
        p.WINDOW_HIDE_AFTER_S = start
        gui = p.MenuBar(AK, FD, lambda: None, threading.Event(), ListLog())
        gui.clock = lambda: clock[0]
        gui.build()
        p.WINDOW_HIDE_AFTER_S = 30
        return gw, gui, clock, [b for b in gw.buttons if b.action == "fplHide:"][0]

    def titles(start, steps):
        gw, gui, clock, hb = window(start)
        p.WINDOW_HIDE_AFTER_S = start
        out = [hb.shown]
        for t in steps:
            clock[0] = 100.0 + t
            gui.tick()
            out.append(hb.shown if gw.panels[0].visible else "(hidden)")
        p.WINDOW_HIDE_AFTER_S = 30
        gui.close()
        return out
    got = titles(30, [k + 0.5 for k in range(30)] + [30.0])
    want = ["30 s"] + [("%d s" % (30 - k)) if k % 2 == 0 else "Hide" for k in range(30)] + ["(hidden)"]
    check("KV2 30 s: '30 s', 'Hide', '28 s', 'Hide' ... '2 s', 'Hide' (a second each), hidden at 30 s", got == want,
          [(a, b) for a, b in zip(got, want) if a != b][:4])
    odd = titles(7, [k + 0.5 for k in range(7)])
    part = titles(2.5, [0.7, 1.7, 2.5])
    check("KV3 an odd start (7 s) and a fractional one (2.5 s) begin with their count: '7 s', 'Hide', '5 s' ...; "
          "'3 s', 'Hide', '1 s'", odd == ["7 s", "7 s", "Hide", "5 s", "Hide", "3 s", "Hide", "1 s"] and
          part == ["3 s", "Hide", "1 s", "(hidden)"], (odd, part))
    p.HIDE_TAKES_TURNS = False
    plain = titles(30, [0.5, 1.5, 2.5, 29.5])
    p.HIDE_TAKES_TURNS = True
    check("KV4 HIDE_TAKES_TURNS False: the count only, as v0.9.22 - v0.9.23", plain == ["30 s", "30 s", "29 s", "28 s",
                                                                                        "1 s"], plain)
    gw, gui, clock, hb = window(30)
    clock[0] = 101.5
    gui.tick()
    shown = hb.shown
    gw.press(hb)
    check("KV5 Hide clicked on a 'Hide' second: hidden at once, the timer ended ('Hide')", shown == "Hide" and
          not gw.panels[0].visible and gui.hide_at is None and hb.shown == "Hide", (shown, gui.hide_at))
    gui.close()


MUTANTS += [
    # rev 43 (v0.9.24, session 67): the Hide button's count and "Hide" take turns; the start's timer = 30 s
    ("v0924 version v0.9.23", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.23"'),
    ("v0924 hide timer 20 s", "WINDOW_HIDE_AFTER_S = 30 ", "WINDOW_HIDE_AFTER_S = 20 "),
    ("v0924 turns off", "HIDE_TAKES_TURNS = True ", "HIDE_TAKES_TURNS = False "),
    ("v0924 turns ignored", "        if HIDE_TAKES_TURNS and (int(math.ceil(WINDOW_HIDE_AFTER_S)) - n) % 2:",
     "        if False:"),
    ("v0924 turns start with Hide", "(int(math.ceil(WINDOW_HIDE_AFTER_S)) - n) % 2:",
     "(int(math.ceil(WINDOW_HIDE_AFTER_S)) - n + 1) % 2:"),
    ("v0924 turns by n alone", "(int(math.ceil(WINDOW_HIDE_AFTER_S)) - n) % 2:", "n % 2:"),
    ("v0924 turns without ceil", "(int(math.ceil(WINDOW_HIDE_AFTER_S)) - n) % 2:", "(int(WINDOW_HIDE_AFTER_S) - n) % 2:"),
    ("v0924 Hide text wrong", '            self.set_hide_text("Hide")\n        else:',
     '            self.set_hide_text("")\n        else:'),
]


# ---- Part PR, rev 44 (v0.9.25, session 69): EQ PRESETS - the Presets picker, a new band set by AX + HUI, its Hz TYPED ---
SHAPE_NAMES = ("Bell", "Low Shelf", "Low Cut", "High Shelf", "High Cut", "Notch", "Band Pass", "Tilt Shelf", "Flat Tilt",
               "All Pass")          # round 35b: "Band n Shape" AX texts 0-9
DOWN_EV, UP_EV = 1, 2               # the fake Quartz's kCGEventLeftMouseDown / Up (gui_modules)
CLICK_STATE = 1                     # ... its kCGMouseEventClickState


class GKey:
    def __init__(self, code, down):
        self.code, self.down = code, bool(down)
        self.flags = None
        self.ch = None


class GuiP(Gui):
    """rev 44: Pro-Q 4 for the presets, behind the REAL Ax / Screen / Mouse. AX steps on Used / Enabled / Shape (0-9 with
    the round-35b texts, stops at the ends) / Frequency (5 units = x1.057); Slope and Q are SimPT's band values (the HUI
    console's knobs 4 / 3 move them 1 unit a step; lag = AX shows a HUI change this long after it): Slope text = units /
    12 dB/oct ('18 dB/oct' at 216), Q = 0.025 x 1600^(units / 720) ('1.000' at 360); invert = AX shows them upside down
    (a HUI step up reads as down). AXFocusedWindow (focus "proq" / "edit"). A cut's dot sits at 20 log10(Q) dB: on the
    0 dB line at Q 1.000 (test 76), lower at Q 0.827 (test 78.4), within 0.05 dB at Q 0.995-1.005. A DOUBLE-click (down / up click state 1, down / up click state 2, the same
    point within 0.5 s, no modifier) on a band's dot or on the Hz row of its box opens its frequency field (the number
    selected): digits replace it, Return sets the Frequency (x typed_factor), Esc cancels (tests 76-78); a double-click on
    empty graph ADDS a band there (Pro-Q 4's own way). field "never" = nothing opens; "miss" = every double-click counts as
    empty graph. A key with a modifier, or with no field open, goes to Pro Tools (stray); refuse = names, or (name, action)
    pairs, whose AX steps fail. frac {(band, "q" / "slope"): f} = the value sits f (-1 < f < 1) off its whole AX unit
    (test 79: Q 3.918 -> HUI to AX 360 read '1.001'): AX shows the whole unit, the text the real value; a HUI unit keeps
    f, an AX step clears it (lands on a whole unit, test 80). glide s = after Return the Frequency reads half-way (the
    geometric middle) for this long, then the typed value (a read-back must not take the first change)."""

    def __init__(self, clock, sim, used=(2, 3, 4, 5), focus="proq", field="ok", typed_factor=1.0, shape_stuck=False,
                 refuse=(), on_return=None, lag=0.15, invert=False, frac=None, glide=0.0, **kw):
        Gui.__init__(self, clock, **kw)
        self.sim = sim
        self.focus = focus
        self.field_mode = field
        self.typed_factor = typed_factor
        self.shape_stuck = shape_stuck
        self.refuse = set(refuse)
        self.on_return = on_return
        self.lag = lag
        self.invert = invert
        self.frac = dict(frac or {})
        self.glide = glide
        self.pending_hz = None         # glide: (when, band, Hz) - the Frequency still on its way there
        for b in range(1, 25):
            self.bands[b]["Used"] = 1 if b in used else 0
        self.steps = []                # (t, "Band n Name", action): every AX step asked for
        self.clicks = []               # mouse-button events: dicts t, type, at, state, flags
        self.keyev = []                # key events: dicts t, code, down, ch, flags
        self.doubles = []              # double-clicks: (window point, what it did)
        self.field = None              # the band whose frequency field is open
        self.field_text = None
        self.stray = []                # keys that reached Pro Tools
        self.added = []                # bands added by a double-click on empty graph
        self.sets = []                 # (band, Hz) set by Return

    def hui(self, b, key):
        """Slope / Q in AX units as AX shows them now (lag: the newest HUI steps not yet)."""
        v = self.sim.band(b)[key]
        k = {"q": 3, "slope": 4}[key]
        now_t = self.clock()
        if self.lag:
            for t, kk, bb, change in reversed(self.sim.knob_applied):
                if now_t - t >= self.lag:
                    break
                if kk == k and bb == b:
                    v -= change
        v = min(719, max(0, v))
        return 719 - v if self.invert else v

    def value_text(self, name, band):
        if band and name == "Shape":
            v = self.bands[band]["Shape"]
            return float(v), SHAPE_NAMES[v]
        if band and name == "Slope":
            v = self.hui(band, "slope")
            f = v + self.frac.get((band, "slope"), 0.0)
            return float(v), ("%.1f" % (f / 12.0)).rstrip("0").rstrip(".") + " dB/oct"
        if band and name == "Q":
            v = self.hui(band, "q")
            return float(v), "%.3f" % (0.025 * 1600.0 ** ((v + self.frac.get((band, "q"), 0.0)) / 720.0))
        return Gui.value_text(self, name, band)

    def dot_db(self, b):
        if self.bands[b]["Shape"] in (2, 4):
            return 20.0 * math.log10(float(self.value_text("Q", b)[1]))
        return Gui.dot_db(self, b)

    def copy(self, el, name, _none):
        if self.pending_hz and self.clock() >= self.pending_hz[0]:
            _, b, hz = self.pending_hz
            self.bands[b]["Frequency"], self.pending_hz = hz, None
        if isinstance(el, tuple) and name == "AXFocusedWindow" and not self.dead:
            return (0, GEl("win", k=0) if self.focus == "proq" else GEl("other"))
        return Gui.copy(self, el, name, _none)

    def perform(self, el, action):
        if self.dead or isinstance(el, tuple) or el.kind != "param":
            return -25202
        name, b = el.kw["name"], el.kw["band"]
        if name == "Display Range":
            return Gui.perform(self, el, action)
        self.steps.append((self.clock.t, "Band %d %s" % (b, name), action))
        if b == 0 or name in self.refuse or (name, action) in self.refuse:
            return -25202
        d = 1 if action == "AXIncrement" else -1
        s = self.bands[b]
        if name in ("Used", "Enabled"):
            s[name] = 1 if d > 0 else 0
        elif name == "Shape":
            if not self.shape_stuck:
                s["Shape"] = max(0, min(9, s["Shape"] + d))
        elif name == "Frequency":
            s["Frequency"] = min(30000.0, max(10.0, s["Frequency"] * 3000.0 ** (5.0 * d / 719.0)))
        elif name in ("Q", "Slope"):
            sb = self.sim.band(b)
            key = name.lower()
            sb[key] = min(719, max(0, sb[key] + 5 * d))
            self.frac.pop((b, key), None)
        else:
            return -25202
        return 0

    def post_click(self, ev):
        self.clicks.append({"t": self.clock(), "type": ev.type, "at": ev.point, "state": getattr(ev, "state", None),
                            "flags": ev.flags})
        c = self.clicks[-4:]
        if (len(c) == 4 and [x["type"] for x in c] == [DOWN_EV, UP_EV, DOWN_EV, UP_EV] and
                [x["state"] for x in c] == [1, 1, 2, 2] and len(set(x["at"] for x in c)) == 1 and
                c[3]["t"] - c[0]["t"] <= 0.5 and all(x["flags"] == 0 for x in c)):
            self.double(c[0]["at"])

    def double(self, at):
        r = self.rel(at)
        if self.field_mode == "never":
            self.doubles.append((r, "nothing"))
            return
        b = None if self.field_mode == "miss" else self.near_dot(r)
        if b is None and self.field_mode != "miss" and self.box_band is not None and \
                self.box_row(self.box_band, r) == "hz":
            b = self.box_band
        if b is not None:
            self.field, self.field_text = b, None
            self.doubles.append((r, "field %d" % b))
            return
        n = next((x for x in range(1, 25) if not self.bands[x]["Used"]), None)
        if n is not None and 112.0 <= r[0] <= 1060.0 and 150.0 <= r[1] <= 770.0:
            s = self.bands[n]
            s["Used"], s["Enabled"], s["Shape"] = 1, 1, 0
            s["Frequency"] = 1000.0 * 10 ** ((r[0] - 648.7) / 316.8)
            s["Gain"] = (self.y0 - r[1]) * self.shown_range() / 213.0
            self.added.append(n)
            self.doubles.append((r, "added band %d" % n))
            return
        self.doubles.append((r, "nothing"))

    def post_key(self, ev):
        self.keyev.append({"t": self.clock(), "code": ev.code, "down": ev.down, "ch": ev.ch, "flags": ev.flags})
        if not ev.down:
            return
        if self.field is None or ev.flags != 0:
            self.stray.append(ev.ch)
            return
        if ev.code == 0x24:
            b, text, self.field = self.field, self.field_text, None
            if text:
                hz = min(30000.0, max(10.0, float(text) * self.typed_factor))
                if self.glide:
                    self.pending_hz = (self.clock() + self.glide, b, hz)
                    hz = math.sqrt(self.bands[b]["Frequency"] * hz)
                self.bands[b]["Frequency"] = hz
                self.sets.append((b, hz))
                if self.on_return:
                    self.on_return(self)
            return
        if ev.code == 0x35:
            self.field = None
            return
        if ev.ch and ev.ch.isdigit():
            self.field_text = (self.field_text or "") + ev.ch


def rigP(p, gui=None, band=4, typing=True, mouse=True, **kw):
    """rev 44: a Rig with the real App, Ax (on GuiP's tree), Mouse (fake Quartz with clicks and keys; its pause moves the
    bench's clock) and Screen; the console ready on band n's page."""
    r = Rig(p, **kw)
    g = GuiP(r.clock, r.sim, **(gui or {}))
    q, AS = gui_modules(g, typing=typing)
    ax = p.Ax(g.api())
    m = p.Mouse(q) if mouse else None
    if m is not None:
        m.pause = lambda s: setattr(r.clock, "t", round(r.clock.t + s, 6))
    r.gui = g
    r.app = p.App(r.sender, r.clock, r.log, front_app=lambda: r.front_name, ax=ax, mouse=m, screen=p.Screen(AS, ax))
    r.ready(2.0)
    if band != 1:
        r.sim.set_page(2 * band - 1)
        r.run(0.3)
    r.ready(2.0)
    r.run(1.4)
    return r


def unit_checks_v0925(path):
    """Rev 44 (v0.9.25 = PRESETS, session 69; the user, session 68: key 2 "Presets", "Low Cut 80" = Low Cut 80 Hz 18 dB/oct
    Q 1.000 on band 1, "High Cut 20k" = High Cut 20000 Hz 18 dB/oct Q 1.000 on band 11, that band in use = the lowest
    unused one; the Hz TYPED - "Why is it possible to scroll with a mouse but not enter values in the app?") - part PR: the
    settings, the picker, the whole run on GuiP (band added + switched on, Shape by AX, Slope / Q by HUI to the exact AX
    value, the dot's place + nudges, ONE double-click on the dot, the digits + Return, the read-back, the pointer back),
    every refusal before anything changes, the mouse / a key / the focus / a window at each stage, a missed double-click,
    a field that never opens, a wrong value, another change, HUI that does not move / moves the wrong way, the strip, the
    Terminal p lines, the Mouse's events, quit / Pro Tools restart during a run, the texts."""
    p = load(path, "pr", "shipped")
    src = open(path, encoding="utf-8").read().split("\n")
    from PIL import Image, ImageDraw, ImageFont
    pics = p.Pics({"Image": Image, "ImageDraw": ImageDraw, "ImageFont": ImageFont})
    fx = lambda hz: WIN_FRAME[0] + gx(hz)

    def pick(r, k, wait=12.0):
        """Key 2, then key k; an app error is kept in r.errors (the real worker logs it and goes on), so a broken copy
        fails a named check."""
        r.errors = getattr(r, "errors", [])
        try:
            r.key(2)
            r.run(0.05)
            r.key(k)
            r.until(lambda: r.app.preset is None, wait)
        except Exception as exc:
            r.errors.append(repr(exc))
        r.run(0.05)

    def state(r, b):
        s, sb = r.gui.bands[b], r.sim.band(b)
        return s["Used"], s["Enabled"], s["Shape"], sb["slope"], sb["q"], round(s["Frequency"], 3)

    def keys(r):
        return r.app.looks(r.clock.t)[2]

    def mover(r, when, dx=40.0):
        """The user moves the mouse once when(g) is true (read at the app's next pointer read)."""
        done = []

        def hook(g):
            if not done and when(g):
                done.append(r.clock.t)
                g.pointer[0] += dx
        r.gui.pointer_hook = hook
        return done

    def hui_steps(r, m):
        out = []
        for x in r.knob_msgs(m):
            out.append((x[1], (x[2] - 0x40) if x[2] > 0x40 else -x[2]))
        return out

    # PR1 the settings: key 2 on lines 36-37 / 58 / 69; the PRESETS block after line 331, not in settings.txt; refusals
    after = [i for i, x in enumerate(src) if x.startswith("HIDE_TAKES_TURNS = ")]
    pr = [i for i, x in enumerate(src) if x.startswith("PRESETS = ")]
    check("PR1 lines 36-37 / 58 / 69 hold key 2 'presets' / 'Presets'; line 330 still HIDE_TAKES_TURNS; PRESETS after it; "
          "the shipped presets; not in settings.txt; the settings pass", src[35].startswith(
              'KEY_ACTIONS = {1: "bands", 2: "presets", ') and src[36].startswith('KEY_TITLES = {1: "Band Picker", 2: '
                                                                                  '"Presets", ') and
          src[57].startswith('KEY_ACTIONS_DYNAMICS = {1: "bands", 2: "presets", ') and
          src[68].startswith('KEY_TITLES_DYNAMICS = {1: "Band Picker", 2: "Presets", ') and after == [329] and pr and
          pr[0] > after[0] and p.PRESETS == (("Low Cut 80", "Low Cut", 80, "18 dB/oct", "1.000", 1),
                                             ("High Cut 20k", "High Cut", 20000, "18 dB/oct", "1.000", 11)) and
          p.PRESET_SHAPES["Low Cut"] == 2 and p.PRESET_SHAPES["High Cut"] == 4 and p.PRESET_SLOPES["18 dB/oct"] == 216
          and p.PRESET_QS["1.000"] == 360 and "PRESETS" not in p.settings_names() and p.settings_problems() == [],
          (src[35][:60], after, pr, p.settings_problems()))
    bad = [("PRESETS", (("Low Cut 80", "Lowcut", 80, "18 dB/oct", "1.000", 1),)),
           ("PRESETS", (("Low Cut 80", "Low Cut", 5, "18 dB/oct", "1.000", 1),)),
           ("PRESETS", (("Low Cut 80", "Low Cut", 80, "18 dB/oct", "1.000", 25),)),
           ("PRESETS", (("Low Cut 80", "Low Cut", 80, "19 dB/oct", "1.000", 1),)),
           ("PRESETS", (("", "Low Cut", 80, "18 dB/oct", "1.000", 1),)),
           ("PRESETS", tuple([("A", "Low Cut", 80, "18 dB/oct", "1.000", 1)] * 12)), ("PRESETS", ()),
           ("PRESET_QS", {"1.000": 720}), ("PRESET_SHAPES", {"Bell": "0"}), ("PRESET_HZ_TOL_PCT", 9),
           ("PRESET_UNITS_MAX", 121), ("PRESET_CLICK_GAP_S", 0.5), ("PRESET_KEYCODES", {"0": 0x1D}),
           ("PRESET_RETURN_KEY", True), ("PRESET_NUDGES_MAX", 1.5)]
    seen = []
    for name, value in bad:
        old = getattr(p, name)
        setattr(p, name, value)
        probs = p.settings_problems()
        setattr(p, name, old)
        seen.append((name, len(probs), any(name.split("_")[0] in x for x in probs)))
    check("PR1 settings_problems names each bad PRESETS / PRESET_* value (15 cases)", all(n >= 1 and named for _, n, named
                                                                                         in seen), seen)

    # PR1b rev 50 (v0.9.31): the ten numpad key numbers (macOS' kVK_ANSI_Keypad0-9; 0x5A is no digit), none from the top row
    check("PR1b PRESET_KEYCODES = the numpad's digits, no top-row key number", p.PRESET_KEYCODES == dict(
        zip("0123456789", (0x52, 0x53, 0x54, 0x55, 0x56, 0x57, 0x58, 0x59, 0x5B, 0x5C))) and
          not set(p.PRESET_KEYCODES.values()) & {0x12, 0x13, 0x14, 0x15, 0x16, 0x17, 0x19, 0x1A, 0x1C, 0x1D},
          p.PRESET_KEYCODES)

    # PR2 key 2 opens the Presets picker: keys 1-2 = the presets (two lines + the band), 3-8 off, field 4 Back
    r = rigP(p)
    m = r.mark()
    n0 = len(r.gui.steps)
    r.key(2)
    r.run(0.05)
    k = keys(r)
    f = r.app.looks(r.clock.t)[1]
    check("PR2 key 2: the Presets picker - key 1 ('Low Cut\\n80', 'band 1', 'key'), key 2 ('High Cut\\n20k', 'band 11', "
          "'key'), keys 3-8 off; fields 1-3 empty, field 4 Back; nothing sent, no AX step", r.app.picker is not None and
          r.app.picker.get("kind") == "presets" and k[0] == ("Low Cut\n80", "band 1", "key") and
          k[1] == ("High Cut\n20k", "band 11", "key") and all(x == ("", "", "off") for x in k[2:]) and
          f[3] == (3, "PRESETS", "Back", "tap = close", "pick", None) and all(x[2] == "" for x in f[:3]) and
          [x for x in r.since(m) if x != PING_REPLY] == [] and len(r.gui.steps) == n0, (k[:3], f))
    r.key(3)
    r.run(0.05)
    r.swipe(782, 700)
    r.run(0.05)
    r.turn(1, 2)
    r.run(0.05)
    log = r.logtext()
    check("PR2 key 3 (empty), a swipe, a knob: the picker stays, the log says why; nothing sent", r.app.picker is not None
          and "PRESETS: key 3 is empty - pick a preset, or Back = strip field 4" in log and
          "PRESETS: all 2 presets are on this page" in log and r.knob_msgs(m) == [], log[-300:])
    r.do(("touch", "SHORT", {"x": 700, "y": 50}))
    r.run(0.05)
    check("PR2 strip field 4 = Back: closed, nothing changed", r.app.picker is None and
          "PRESETS picker closed (Back)" in r.logtext() and len(r.gui.steps) == n0 and r.gui.clicks == [], r.app.picker)
    r5 = rigP(p, gui={"used": (1, 2, 3, 4, 5)})
    r5.key(2)
    r5.run(0.05)
    k5 = keys(r5)
    check("PR2 band 1 in use: key 1 says 'band 6' (the lowest unused), key 2 'band 11'", k5[0][1] == "band 6" and
          k5[1][1] == "band 11", k5[:2])

    # PR3 Low Cut 80 on an unused band 1 (left OFF, 51.3 Hz, Q 400, Slope 100): every step, and nothing else
    r = rigP(p)
    r.gui.bands[1]["Enabled"] = 0
    others = dict((b, dict(r.gui.bands[b])) for b in range(2, 25))
    sim_others = dict((b, dict(r.sim.band(b))) for b in range(2, 25))
    m = r.mark()
    t0 = r.clock.t
    pick(r, 1)
    g = r.gui
    log = r.logtext()
    check("PR3 band 1 = Used, On, Low Cut (2), Slope 216 ('18 dB/oct'), Q 360 ('1.000'), 80 Hz", state(r, 1) == (
        1, 1, 2, 216, 360, 80.0) and g.value_text("Slope", 1)[1] == "18 dB/oct" and g.value_text("Q", 1)[1] == "1.000",
          (state(r, 1), log[-1500:]))
    dot = (fx(51.302), WIN_FRAME[1] + 371.5)
    c = g.clicks
    check("PR3 ONE double-click on band 1's dot (x of 51.3 Hz, the 0 dB line): down / up state 1, down / up state 2, no "
          "modifier, 0.05 s apart; it opened band 1's field", [x["type"] for x in c] == [DOWN_EV, UP_EV, DOWN_EV, UP_EV]
          and [x["state"] for x in c] == [1, 1, 2, 2] and all(abs(x["at"][0] - dot[0]) < 0.6 and
                                                               abs(x["at"][1] - dot[1]) < 0.6 for x in c) and
          all(x["flags"] == 0 for x in c) and all(abs((c[i + 1]["t"] - c[i]["t"]) - 0.05) < 1e-6 for i in range(3)) and
          [w for _, w in g.doubles] == ["field 1"], (c, g.doubles))
    ke = g.keyev
    check("PR3 then the keys 8, 0, Return (key numbers 0x5B, 0x52 = the numpad's, 0x24; down + up; no modifier); none to Pro Tools",
          [(x["code"], x["down"], x["ch"]) for x in ke] == [(0x5B, True, "8"), (0x5B, False, "8"), (0x52, True, "0"),
                                                            (0x52, False, "0"), (0x24, True, "\r"), (0x24, False, "\r")]
          and all(x["flags"] == 0 for x in ke) and g.stray == [] and g.sets == [(1, 80.0)] and g.added == [] and
          g.forbidden == [] and r.app.mouse.clicks == 4 and r.app.mouse.typed == 3, (ke, g.stray, g.forbidden))
    hs = hui_steps(r, m)
    check("PR3 HUI: knob 4 (Slope, cc 4b) +116 and knob 3 (Q, cc 4a) -40 in messages of at most 20 steps; nothing else on "
          "the knobs", set(cc for cc, _ in hs) == {0x4A, 0x4B} and all(1 <= abs(s) <= 20 for _, s in hs) and
          sum(s for cc, s in hs if cc == 0x4B) == 116 and sum(s for cc, s in hs if cc == 0x4A) == -40, hs)
    steps = [(n, a) for _, n, a in g.steps]
    check("PR3 AX steps: band 1's Used + Enabled up, Shape up twice - no Frequency step (the dot was clear)",
          steps == [("Band 1 Used", "AXIncrement"), ("Band 1 Enabled", "AXIncrement"), ("Band 1 Shape", "AXIncrement"),
                    ("Band 1 Shape", "AXIncrement")], steps)
    check("PR3 bands 2-24 untouched (AX and HUI); the console on band 1; the pointer back where it was",
          all(g.bands[b] == others[b] for b in others) and all(r.sim.band(b) == sim_others[b] for b in sim_others) and
          r.app.cur_band() == 1 and tuple(g.pointer) == HOME and r.app.preset is None, (g.pointer, r.app.cur_band()))
    check("PR3 the log: the start (band 1 = Low Cut, 18 dB/oct, Q 1.000, 80 Hz typed), the double-click, DONE; the window "
          "line; counts", "PRESET Low Cut 80 (picker, key 1): band 1 = Low Cut, 18 dB/oct, Q 1.000, then 80 Hz typed" in
          log and "PRESET Low Cut 80: double-click on band 1's dot" in log and "PRESET Low Cut 80 DONE: band 1 = Low Cut, "
          "80 Hz (typed 80: '80 Hz'), 18 dB/oct, Q 1.000" in log and "pointer back where it was (300, 1200)" in log and
          any(e["text"].startswith("Preset Low Cut 80: band 1 Low Cut 80 Hz, 18 dB/oct, Q 1.000") for e in r.app.events)
          and r.app.counts["presets done"] == 1 and r.clock.t - t0 < 8.0, (log[-900:], list(r.app.events)))
    r.run(1.5)
    check("PR3 the watch after the run: no window line for the preset's own changes", not any(
        e["text"].startswith(("band 1 Shape", "band 1 Q", "band 1 Slope", "band 1 Frequency")) for e in r.app.events),
          list(r.app.events))
    r = rigP(p, gui={"used": (1, 2, 3, 4, 5)})
    r.run(1.2)
    r.gui.bands[1]["Used"] = 0
    r.run(1.2)
    pick(r, 1)
    r.run(1.5)
    check("PR31 band 1 was in use earlier (the watch knew its values), then removed: after the preset no window line "
          "for its changes (the watch takes a new baseline)", state(r, 1) == (1, 1, 2, 216, 360, 80.0) and not any(
              e["text"].startswith(("band 1 Shape", "band 1 Q", "band 1 Slope", "band 1 Frequency"))
              for e in r.app.events), list(r.app.events))

    # PR4 band 1 in use = the lowest unused (6); its 1 kHz dot is 4 pt from band 4's: 2 AX steps of its Frequency first
    r = rigP(p, gui={"used": (1, 2, 3, 4, 5)})
    pick(r, 1)
    nud = [x for x in r.gui.steps if x[1] == "Band 6 Frequency"]
    check("PR4 band 1 in use: band 6 = Low Cut 80 Hz 18 dB/oct Q 1.000; 2 AX steps down of its Frequency (too close to "
          "band 4's dot: x 653 vs 649, 641) before the double-click; band 1 untouched", state(r, 6) == (
              1, 1, 2, 216, 360, 80.0) and
          len(nud) == 2 and all(a == "AXDecrement" for _, _, a in nud) and r.gui.bands[1]["Frequency"] == 51.302 and
          "band 6's dot is too close to band 4's dot" in r.logtext() and "(band 1 is in use: the lowest unused band)" in
          r.logtext(), (state(r, 6), nud, r.logtext()[-600:]))
    # PR5 High Cut 20k on band 11 (3 steps up away from band 4), "20000" typed
    r = rigP(p)
    pick(r, 2)
    nud = [x for x in r.gui.steps if x[1] == "Band 11 Frequency"]
    check("PR5 key 2: band 11 = High Cut (4), 18 dB/oct, Q 1.000, 20 kHz - '20000' typed; 3 steps up first",
          state(r, 11) == (1, 1, 4, 216, 360, 20000.0) and "".join(x["ch"] for x in r.gui.keyev if x["down"]) ==
          "20000\r" and len(nud) == 3 and all(a == "AXIncrement" for _, _, a in nud) and r.app.cur_band() == 11 and
          "PRESET High Cut 20k DONE: band 11 = High Cut, 20000 Hz (typed 20000: '20 kHz')" in r.logtext(),
          (state(r, 11), r.logtext()[-700:]))
    # PR6 all 24 in use: nothing added
    r = rigP(p, gui={"used": tuple(range(1, 25))})
    pick(r, 1)
    check("PR6 all 24 bands in use: refused - no AX step, no click; the log, the window and the strip say so",
          r.gui.steps == [] and r.gui.clicks == [] and "PRESET Low Cut 80 (picker, key 1) NOT added - all 24 bands are in "
          "use - nothing added. Nothing in Pro-Q 4 changed." in r.logtext() and r.app.looks(r.clock.t)[0] == (
              "Preset Low Cut 80 not added", "all 24 bands are in use - nothing added", "preset"),
          (r.gui.steps, r.app.looks(r.clock.t)[0]))

    # PR7 every refusal before anything changes
    r = rigP(p)
    base = r.gui.pointer[:]

    def refused(name, text):
        n_steps, n_clicks, n_moves = len(r.gui.steps), len(r.gui.clicks), len(r.gui.moves)
        ok = r.app.preset_start(0, "bench", r.clock.t)
        r.run(0.05)
        check("PR7 refused: %s" % name, ok is False and r.app.preset is None and len(r.gui.steps) == n_steps and
              len(r.gui.clicks) == n_clicks and len(r.gui.moves) == n_moves and r.gui.bands[1]["Used"] == 0 and
              ("NOT added - " + text) in r.logtext() and r.app.preset_note is not None, (ok, r.logtext()[-300:]))
    r.gui.front = False
    refused("Pro Tools not in front", "Pro Tools is not the front app - click the Pro-Q 4 window's title bar")
    r.gui.front = True
    r.gui.focus = "edit"
    refused("the Pro-Q 4 window not focused", "the Pro-Q 4 window is not Pro Tools' focused window - click its title bar")
    r.gui.focus = "proq"
    r.gui.buttons = True
    refused("a mouse button held", "a mouse button is held")
    r.gui.buttons = False
    r.gui.keys = CMD
    refused("a Mac key held", "a Mac key (Command, Shift, Option or Control) is held")
    r.gui.keys = 0
    r.gui.frame = (807.0, 29.0, 1200.0, 800.0)
    refused("Pro-Q 4 not at 100 %", "Pro-Q 4 window 1200 x 800, not 1150 x 793 - set Pro-Q 4 to 100 % size")
    r.gui.frame = WIN_FRAME
    r.app.fine = True
    refused("Fine held", "let go of Fine first")
    r.app.fine = False
    r.app.suite = {"target": None, "band": 1, "entry": ("as", 99), "problem": None, "said": None}
    refused("AudioSuite mode", "AudioSuite window in front - presets work in an insert Pro-Q 4 window only")
    r.app.suite = None
    mo, r.app.mouse = r.app.mouse, None
    refused("no pointer events", "no pointer events (pyobjc Quartz)")
    r.app.mouse = mo
    r.app.pending_new = {"band": 9, "t": r.clock.t, "from": 4, "el": None}
    refused("a band still being added", "still adding band 9")
    r.app.pending_new = None
    r.gui.windows = 2
    r.app.ax_cache = None
    r.app.hui_track_fresh = True             # rev 49: as if the Insert screen had just named TR 1 (the window is found)
    refused("two Pro-Q 4 windows", "2 Pro-Q 4 windows are open - open only ONE")
    r.app.ax_cache = None                    # rev 49 (v0.9.30): that name is used up now - both windows on insert a
    refused("two Pro-Q 4 windows, the Insert screen's name used up", "AX cannot read the Pro-Q 4 window (2 Pro-Q 4 "
            "windows are open - cannot tell which one the console is on (console: track ? insert a; windows: TR 1 a, "
            "TR 2 a))")
    r.gui.windows = 1
    r.app.ax_cache = None
    r.sim.dialog(True)
    r.run(0.2)
    refused("the console not ready (a Pro Tools dialog)", "the console is not ready (Pro Tools dialog)")
    r.sim.dialog(False)
    r.run(0.3)
    rq = rigP(p, typing=False)
    n_steps = len(rq.gui.steps)
    okq = rq.app.preset_start(0, "bench", rq.clock.t)
    check("PR7 refused: Quartz cannot make a click / key event (nothing posted, no AX step)", okq is False and
          len(rq.gui.steps) == n_steps and rq.gui.clicks == [] and "NOT added - Quartz cannot make a click or a key event"
          in rq.logtext(), rq.logtext()[-300:])
    ok1 = r.app.preset_start(0, "bench", r.clock.t)
    ok2 = r.app.preset_start(1, "bench", r.clock.t)
    r.until(lambda: r.app.preset is None, 12.0)
    check("PR7 refused: a second preset while one runs ('preset Low Cut 80 still runs'); the first finishes",
          ok1 is True and ok2 is False and "PRESET High Cut 20k (bench) NOT added - preset Low Cut 80 still runs" in
          r.logtext() and state(r, 1) == (1, 1, 2, 216, 360, 80.0) and r.gui.bands[11]["Used"] == 0 and
          tuple(r.gui.pointer) == tuple(base), (ok1, ok2, state(r, 1)))

    # PR8-PR10 + PR40 the mouse moved: on the way, on the dot (hover), after the double-click, between the keys
    r = rigP(p)
    mover(r, lambda g: len([x for x in g.moves if x["type"] == MOVED_EV]) >= 2)
    pick(r, 1)
    check("PR8 the mouse moved on the pointer's way: stopped at once - no click, no key, the pointer left; Shape / Slope / "
          "Q set, the Hz not typed", r.gui.clicks == [] and r.gui.keyev == [] and state(r, 1)[:5] == (1, 1, 2, 216, 360)
          and r.gui.bands[1]["Frequency"] == 51.302 and tuple(r.gui.pointer) != HOME and "you moved the mouse" in
          r.logtext() and "pointer left where it is - you have the mouse" in r.logtext() and
          "press Esc" not in r.logtext(), (r.gui.clicks, r.logtext()[-500:]))
    r = rigP(p)
    mover(r, lambda g: r.app.preset is not None and r.app.preset.state == "hover")
    pick(r, 1)
    check("PR40 the mouse moved on the dot (the hover wait, the pointer landed): no click, no key", r.gui.clicks == [] and
          r.gui.keyev == [] and "you moved the mouse (the pointer is at" in r.logtext(), r.logtext()[-400:])
    r = rigP(p)
    r.key(2)
    r.run(0.05)
    r.key(1)
    r.until(lambda: len(r.gui.clicks) == 4, 10.0)
    r.run(0.02)
    r.gui.pointer[0] += 40.0
    r.run(0.03)
    st9 = r.app.preset
    r.until(lambda: r.app.preset is None, 3.0)
    check("PR9 the mouse moved after the double-click: stopped at once (not after the field wait), no key; the text says "
          "press Esc in Pro-Q 4", st9 is None and len(r.gui.clicks) == 4 and r.gui.keyev == [] and
          "press Esc in Pro-Q 4 (its Hz field may be open)" in r.logtext() and r.gui.bands[1]["Frequency"] == 51.302,
          (st9 and st9.state, r.logtext()[-500:]))
    r = rigP(p)
    mover(r, lambda g: len(g.keyev) >= 2)
    pick(r, 1)
    check("PR10 the mouse moved between the keys: no more keys (only '8'), no Return; press Esc", [
        x["ch"] for x in r.gui.keyev if x["down"]] == ["8"] and "press Esc in Pro-Q 4" in r.logtext() and
          r.gui.bands[1]["Frequency"] == 51.302, ([x["ch"] for x in r.gui.keyev], r.logtext()[-400:]))
    r = rigP(p)
    hk = []

    def mac_key(g):
        if len(g.keyev) >= 2 and not hk:
            hk.append(1)
            g.keys = CMD
    r.gui.pointer_hook = mac_key
    pick(r, 1)
    check("PR39 a Mac key held between the keys: no more keys; the text says so", [
        x["ch"] for x in r.gui.keyev if x["down"]] == ["8"] and "a Mac key (Command, Shift, Option or Control) is held" in
          r.logtext(), r.logtext()[-400:])
    r = rigP(p)
    hf = []

    def lose_front(g):
        if len(g.keyev) >= 2 and not hf:
            hf.append(1)
            g.front = False
    r.gui.pointer_hook = lose_front
    pick(r, 1)
    check("PR39b Pro Tools no longer in front between the keys: no more keys", [
        x["ch"] for x in r.gui.keyev if x["down"]] == ["8"] and "Pro Tools is not in front any more" in r.logtext(),
          r.logtext()[-400:])

    # PR41 / PR42 the focus lost / a window over the dot after the start
    r = rigP(p)
    r.key(2)
    r.run(0.05)
    r.key(1)
    r.run(0.2)
    r.gui.focus = "edit"
    r.until(lambda: r.app.preset is None, 10.0)
    check("PR41 the Pro-Q 4 window lost the focus during the run: stopped before the pointer moved - no move, no click",
          r.gui.clicks == [] and not [x for x in r.gui.moves if x["type"] == MOVED_EV] and
          "the Pro-Q 4 window is not Pro Tools' focused window" in r.logtext(), r.logtext()[-400:])
    r = rigP(p)
    cov = []

    def cover(g):
        if [x for x in g.moves if x["type"] == MOVED_EV] and not cov:
            cov.append(1)
            d = (fx(51.302), WIN_FRAME[1] + 371.5)
            g.cover = (d[0] - 30, d[1] - 30, d[0] + 30, d[1] + 30)
    r.gui.pointer_hook = cover
    pick(r, 1)
    check("PR42 a window over the dot once the pointer goes there: no click ('another window is over it')",
          r.gui.clicks == [] and "at band 1's dot: another window is over it" in r.logtext(), r.logtext()[-400:])

    # PR11 / PR12 / PR29 / PR30 Pro-Q 4's answers: a miss, no field, a wrong value, another change
    r = rigP(p, gui={"field": "miss"})
    pick(r, 1)
    check("PR11 the double-click missed (Pro-Q 4 added a band): no key; the text names it and the Undo arrow",
          len(r.gui.clicks) == 4 and r.gui.keyev == [] and r.gui.added and "Pro-Q 4 added band %d - the double-click "
          "missed band 1's dot; nothing typed" % r.gui.added[0] in r.logtext(), (r.gui.added, r.logtext()[-500:]))
    r = rigP(p, gui={"field": "never"})
    mover(r, lambda g: len(g.keyev) >= 6)
    pick(r, 1)
    check("PR12 the field never opened: the keys reached Pro Tools; read back = no change - stopped, the text says where "
          "the keys went; the pointer (moved by the user meanwhile) left where it is", r.gui.stray == ["8", "0", "\r"] and
          "band 1's Frequency did not change ('51.302 Hz') - Pro-Q 4's field did not open? The keys may have gone to Pro "
          "Tools (Return = back to the session start)" in r.logtext() and tuple(r.gui.pointer) != HOME and
          "left where it is" in r.logtext(), (r.gui.stray, r.logtext()[-500:]))
    r = rigP(p, gui={"typed_factor": 1.1})
    pick(r, 1)
    check("PR29 Pro-Q 4 reads another value (88 Hz): stopped - 'typed 80, but band 1's Frequency reads '88 Hz''",
          "typed 80, but band 1's Frequency reads '88 Hz'" in r.logtext() and r.app.counts["presets stopped"] == 1,
          r.logtext()[-400:])
    r = rigP(p, gui={"on_return": lambda g: g.bands[2].__setitem__("Gain", 3.0)})
    pick(r, 1)
    check("PR30 something else changed with the typing (band 2's Gain): stopped - Undo in Pro-Q 4",
          "Pro-Q 4 changed something else: Band 2 Gain '+9.31 dB' -> '+3.00 dB' - Edit > Undo in Pro-Q 4" in r.logtext(),
          r.logtext()[-500:])

    # PR13-PR16 the dot's place: nudges not enough, already there, off the graph
    old = p.PRESET_NUDGES_MAX
    p.PRESET_NUDGES_MAX = 1
    r = rigP(p, gui={"used": (1, 2, 3, 4, 5)})
    pick(r, 1)
    p.PRESET_NUDGES_MAX = old
    check("PR14 still too close after PRESET_NUDGES_MAX (1) steps: stopped, the Hz NOT typed, no click; the band kept its "
          "Shape / Slope / Q", r.gui.clicks == [] and state(r, 6)[:5] == (1, 1, 2, 216, 360) and
          "band 6's dot is too close to band 4's dot (x 653 and 641) after 1 AX steps of its Frequency - the Hz was NOT "
          "typed" in r.logtext() and "Done before the stop: band 6 added, Shape 'Low Cut', Slope '18 dB/oct', Q '1.000'"
          in r.logtext(), r.logtext()[-600:])
    r = rigP(p, gui={"freqs": {1: 80.0}})
    pick(r, 1)
    check("PR15 band 1 already at 80 Hz: no click, no key - 'already read'; DONE", r.gui.clicks == [] and
          r.gui.keyev == [] and state(r, 1) == (1, 1, 2, 216, 360, 80.0) and "its Frequency already read '80 Hz' - "
          "nothing typed" in r.logtext() and r.app.counts["presets done"] == 1, r.logtext()[-400:])
    r = rigP(p, gui={"freqs": {1: 25000.0}})
    pick(r, 1)
    nud = [x for x in r.gui.steps if x[1] == "Band 1 Frequency"]
    check("PR16 band 1 at 25 kHz (off the graph): 5 AX steps down onto it, then 80 Hz typed", len(nud) == 5 and
          all(a == "AXDecrement" for _, _, a in nud) and state(r, 1) == (1, 1, 2, 216, 360, 80.0) and
          "band 1's dot is off the graph" in r.logtext(), (len(nud), state(r, 1)))

    # PR17-PR19 + PR33 / PR37 / PR38 the AX and HUI steps
    r = rigP(p, gui={"shape_stuck": True})
    pick(r, 1)
    check("PR17 Shape does not step: stopped - 'Pro Tools did not take an AX step on Band 1 Shape'; no HUI, no click",
          "Pro Tools did not take an AX step on Band 1 Shape ('Bell')" in r.logtext() and r.gui.clicks == [] and
          r.sim.band(1)["slope"] == 100, r.logtext()[-400:])
    r = rigP(p)
    r.sim.band(1)["q"], r.sim.band(1)["slope"] = 0, 719
    m = r.mark()
    pick(r, 1, 16.0)
    hs = hui_steps(r, m)
    check("PR18 from Q 0 and Slope 719: Q +360 (3 rounds of 120), Slope -503 (5 rounds); every message 1-20 steps; exact",
          state(r, 1) == (1, 1, 2, 216, 360, 80.0) and sum(s for cc, s in hs if cc == 0x4A) == 360 and
          sum(s for cc, s in hs if cc == 0x4B) == -503 and all(1 <= abs(s) <= 20 for _, s in hs), (state(r, 1), hs))
    old = p.PRESET_HUI_ROUNDS
    p.PRESET_HUI_ROUNDS = 2
    r = rigP(p)
    r.sim.band(1)["q"] = 0
    pick(r, 1, 16.0)
    p.PRESET_HUI_ROUNDS = old
    check("PR19 PRESET_HUI_ROUNDS 2 and Q needs 3: stopped 'after 2 HUI rounds', no click", r.gui.clicks == [] and
          "Band 1 Q reads '0.292' (AX 240, not 360) after 2 HUI rounds" in r.logtext(), r.logtext()[-400:])
    r = rigP(p, drop_knob=set(range(1, 400)))
    r.sim.band(1)["q"] = 360
    pick(r, 1)
    check("PR33 HUI moves nothing: stopped 'did not move over HUI' after ONE round (no second send), no click; Q (already "
          "'1.000') named as done before the stop", "Band 1 Slope did not move over HUI (AX 100 -> 100" in r.logtext() and
          r.gui.clicks == [] and len([1 for x in r.sim.knob_msgs if x[1] == 4]) == 6 and
          "Done before the stop: band 1 added, Shape 'Low Cut', Q '1.000'; pointer not moved" in r.logtext(),
          r.logtext()[-400:])
    r = rigP(p, gui={"invert": True})
    pick(r, 1)
    check("PR38 HUI moves it the wrong way: stopped 'moved the wrong way' after one round", "Band 1 Slope moved the wrong "
          "way over HUI" in r.logtext() and r.gui.clicks == [] and len([1 for x in r.sim.knob_msgs if x[1] == 4]) <= 6,
          r.logtext()[-400:])
    r = rigP(p, gui={"refuse": ("Used",)})
    pick(r, 1)
    check("PR37 Pro Tools refuses the Used step: 'Pro-Q 4 did not add band 1' - nothing else", r.gui.clicks == [] and
          "Pro-Q 4 did not add band 1 (its Used reads 0)" in r.logtext() and r.sim.band(1)["slope"] == 100,
          r.logtext()[-400:])

    # PR20 / PR21 the SD+ during a run; the strip and key 2
    r = rigP(p)
    m = r.mark()
    r.key(2)
    r.run(0.05)
    r.key(1)
    r.run(0.05)
    lk = r.app.looks(r.clock.t)
    r.turn(1, 3)
    r.key(5)
    r.key(8)
    r.swipe(782, 700)
    r.until(lambda: r.app.preset is None, 12.0)
    log = r.logtext()
    check("PR21 while it runs: the strip's amber banner 'Preset Low Cut 80 - band 1' + 'move the mouse = stop'; key 2 "
          "'...' amber", lk[0] is not None and lk[0][0] == "Preset Low Cut 80 - band 1" and lk[0][2] == "preset" and
          "move the mouse = stop" in lk[0][1] and lk[2][1] == ("Presets", "...", "busy"), lk[0])
    check("PR20 knob, keys, swipe during the run: ignored (one log line), no knob 1 message, no Fine, no mode change; "
          "the preset done", "knob 1 ignored - preset Low Cut 80 is running (to stop it: move the mouse)" in log and
          log.count("is running (to stop it") == 1 and not [x for x in r.knob_msgs(m) if x[1] == 0x48] and
          "FINE on" not in log and r.app.mode == "standard" and state(r, 1) == (1, 1, 2, 216, 360, 80.0), log[-700:])
    r = rigP(p, gui={"field": "never"})
    pick(r, 1)
    b1 = r.app.looks(r.clock.t)[0]
    r.run(p.PRESET_NOTE_S + 0.1)
    b2 = r.app.looks(r.clock.t)[0]
    check("PR21 a stopped preset: the strip says so (amber) for PRESET_NOTE_S, then the band again", b1 is not None and
          b1[0] == "Preset Low Cut 80 stopped" and b1[1].startswith("band 1's Frequency did not change") and
          b1[2] == "preset" and b2 is None, (b1, b2))
    r = rigP(p, gui={"used": tuple(range(1, 25))})
    pick(r, 1)
    b1 = r.app.looks(r.clock.t)[0]
    r.key(3)
    r.run(0.05)
    check("PR21 a key press takes the text away at once", b1 is not None and r.app.looks(r.clock.t)[0] is None, b1)

    # PR22 the Terminal p lines
    sd1, sd2, sd3, sd4 = p.terminal_sd("p1"), p.terminal_sd("p 2"), p.terminal_sd("p3"), p.terminal_sd("P1")
    check("PR22 p1 / p 2 = 5 s to click Pro-Q 4's title bar, key 2 tapped, 0.5 s later key 1 / 2 tapped; p3 = no such "
          "preset", sd1[1] == [(5.0, ("key", 1, True)), (0.15, ("key", 1, False)), (0.5, ("key", 0, True)),
                               (0.15, ("key", 0, False))] and sd2[1][2] == (0.5, ("key", 1, True)) and
          sd4 == sd1 and "TITLE BAR" in sd1[0] and "key 1 (Low Cut 80)" in sd1[0] and
          sd3 == "Terminal SD+: there is no preset 3 on a key (presets 1-2).", (sd1, sd3))
    ka = p.KEY_ACTIONS
    p.KEY_ACTIONS = dict((k_, a) for k_, a in ka.items() if a != "presets")
    sd5 = p.terminal_sd("p1")
    p.KEY_ACTIONS = ka
    check("PR22 no presets key: p1 says so", sd5 == "Terminal SD+: no key is \"presets\" in KEY_ACTIONS (line 36).", sd5)

    # PR23 the Mouse's events on a recording Quartz
    class Rec:
        kCGEventLeftMouseDown, kCGEventLeftMouseUp, kCGMouseButtonLeft, kCGHIDEventTap = 1, 2, 0, 0
        kCGMouseEventClickState = 1
        kCGEventFlagMaskCommand = CMD

        def __init__(self, fail_make=None, fail_post=None):
            self.made = self.posted = 0
            self.out = []
            self.fail_make, self.fail_post = fail_make, fail_post

        def CGEventCreateMouseEvent(self, src, typ, point, button):
            self.made += 1
            return None if self.made == self.fail_make else {"type": typ, "at": point, "button": button}

        def CGEventSetIntegerValueField(self, ev, field, v):
            ev["state"] = v

        def CGEventSetFlags(self, ev, f):
            ev["flags"] = f

        def CGEventCreateKeyboardEvent(self, src, code, down):
            return {"code": code, "down": down}

        def CGEventKeyboardSetUnicodeString(self, ev, n, ch):
            ev["ch"] = ch

        def CGEventPost(self, tap, ev):
            self.posted += 1
            if self.posted == self.fail_post:
                raise RuntimeError("post failed")
            self.out.append(ev)
    qa = Rec()
    ma = p.Mouse(qa)
    gaps = []
    ma.pause = gaps.append
    ma.double_click(10, 20)
    qb = Rec(fail_make=3)
    mb = p.Mouse(qb)
    mb.pause = lambda s: None
    try:
        mb.double_click(10, 20)
        raised_b = False
    except RuntimeError:
        raised_b = True
    qc = Rec(fail_post=1)
    mc = p.Mouse(qc)
    mc.pause = lambda s: None
    try:
        mc.double_click(10, 20)
        raised_c = False
    except RuntimeError:
        raised_c = True
    ma.key(0x1C, "8")
    check("PR23 double_click: 4 events (down / up state 1, down / up state 2, left button, no modifier), 3 gaps of "
          "PRESET_CLICK_GAP_S; a make failure posts nothing; a failing down post still sends its up; key = down + up, "
          "no modifier, the character set", [(e.get("type"), e.get("state"), e.get("flags"), e.get("at"))
                                             for e in qa.out[:4]] == [
              (1, 1, 0, (10.0, 20.0)), (2, 1, 0, (10.0, 20.0)), (1, 2, 0, (10.0, 20.0)), (2, 2, 0, (10.0, 20.0))] and
          gaps == [0.05] * 3 and raised_b and qb.out == [] and raised_c and [e.get("type") for e in qc.out] == [2] and
          qa.out[4:] == [{"code": 0x1C, "down": True, "flags": 0, "ch": "8"},
                         {"code": 0x1C, "down": False, "flags": 0, "ch": "8"}] and ma.clicks == 4 and ma.typed == 1,
          (qa.out, qb.out, qc.out, gaps))

    # PR24 / PR25 quit / a Pro Tools restart during a run
    r = rigP(p)
    r.key(2)
    r.run(0.05)
    r.key(1)
    r.until(lambda: r.app.preset is not None and r.app.preset.state == "hover", 10.0)
    st = r.app.preset.state if r.app.preset else None
    r.app.release_fine(r.clock.t)
    check("PR24 quit while the pointer is on the dot: stopped ('FabPL quits'), no click, the pointer back", st == "hover"
          and r.app.preset is None and r.gui.clicks == [] and tuple(r.gui.pointer) == HOME and
          "PRESET Low Cut 80 STOPPED (typing the Hz, stopped): FabPL quits" in r.logtext(), (st, r.logtext()[-400:]))
    r = rigP(p)
    r.key(2)
    r.run(0.05)
    r.key(1)
    r.run(0.3)
    r.app.hui.reconnects += 1
    r.run(0.05)
    check("PR25 Pro Tools came back during a run: stopped, no click", r.app.preset is None and r.gui.clicks == [] and
          "Pro Tools came back (restarted?)" in r.logtext(), r.logtext()[-400:])

    # PR26 the pictures: the amber banner, the two-line preset keys
    pb = pics.banner(("Preset Low Cut 80 - band 1", "Shape ... - move the mouse = stop", "preset"))
    d = ImageDraw.Draw(Image.new("RGB", (p.KEY_PX, p.KEY_PX)))
    lines, size = pics.key_lines(d, "Low Cut\n80", 26)
    pk = pics.key(("Low Cut\n80", "band 1", "key"))
    check("PR26 the preset banner is amber (COLOURS busy); a preset key: 'Low Cut' / '80' on two lines, nothing cut, the "
          "band below", near(pixel(pb, (5, 5)), p.COLOURS["busy"], 12) and lines == ["Low Cut", "80"] and size <= 26 and
          peak(pk, (12, 14, 100, 40)) > 175 and peak(pk, (12, 44, 60, 70)) > 175 and
          peak(pk, (p.KEY_PX - 6, 10, p.KEY_PX, 76)) < 80, (pixel(pb, (5, 5)), lines, size))

    # PR27 the texts; PR28 Dynamics mode
    check("PR27 HELP names p1 / p2; the SD+ help the presets; the docstrings the double-click + keys",
          "p1 / p2 (v0.9.25)" in p.HELP and "Presets (v0.9.25): pick one = a new band" in p.HELP_SD and
          "v0.9.25 Presets (key 2): ONE double-click on the new band's dot + numpad digit keys + Return" in p.__doc__ and
          "ONE left-button double-click on a band's dot" in p.Mouse.__doc__, p.HELP_SD[-200:])
    r = rigP(p)
    r.key(8)
    r.run(0.3)
    pick(r, 1)
    check("PR28 Dynamics mode: key 2 = the same picker; the preset runs (HUI knobs 3 / 4 = Q / Slope on the console)",
          r.app.mode == "dynamics" and state(r, 1) == (1, 1, 2, 216, 360, 80.0), (r.app.mode, state(r, 1)))

    # PR43 the SD+ on loan: no SD+ = red, every SD+ action refused - a Terminal SD+ line stands in for it
    r = rigP(p)
    r.app.sd_missing = ("No Stream Deck +", "Plug in the Stream Deck + - FabPL takes it by itself")
    r.run(0.05)
    red = r.app.status(r.clock.t)[:2]
    okr = r.app.preset_start(0, "bench", r.clock.t)
    r.do(("cmd", "terminal sd"))
    r.do(("cmd", "terminal sd"))
    r.run(0.05)
    ready = r.app.status(r.clock.t)[0]
    pick(r, 1)
    log = r.logtext()
    check("PR43 no SD+: red and the preset refused; after a Terminal SD+ line ('terminal sd', said once) it no longer "
          "blocks - ready, and p1's keys add Low Cut 80", red == ("red", "No Stream Deck +") and okr is False and
          "NOT added - the console is not ready (No Stream Deck +)" in log and ready == "ready" and
          log.count("TERMINAL SD+: no Stream Deck + is plugged in - from now on that no longer blocks") == 1 and
          state(r, 1) == (1, 1, 2, 216, 360, 80.0), (red, okr, ready, log[-600:]))
    inbox, said, quit_req = queue.Queue(), [], threading.Event()
    lines = iter(["k3", "q"])
    p.terminal_keys(lambda: next(lines), inbox, said.append, quit_req)
    got = []
    while not inbox.empty():
        got.append(inbox.get()[1:])
    check("PR43 terminal_keys: a Terminal SD+ line first puts ('cmd', 'terminal sd'), then its events", got == [
        ("cmd", "terminal sd"), ("key", 2, True), ("key", 2, False)], got)

    # PR44-PR47 test 79 / 80 (Mac): band 1 left at Q 3.918 -> HUI to AX 360 read '1.001' (stopped), and after an AX step
    # out and back '1.005': Q 1.000 sits HALFWAY between two AX units, a HUI unit keeps the fraction. The user (session
    # 69): the nearest Q - within PRESET_NEAR_PCT counts, else ONE HUI unit toward it
    def q_steps(r, name="Band 1 Q"):
        return [(t, a) for t, n, a in r.gui.steps if n == name]

    def q_hui(r):
        return [s for _, k, s in r.sim.knob_msgs if k == 3]

    r = rigP(p, gui={"frac": {(1, "q"): 0.1}})
    r.sim.band(1)["q"] = 493
    start_q = r.gui.value_text("Q", 1)[1]
    pick(r, 1, 16.0)
    log = r.logtext()
    check("PR44 Q 3.9 + a fraction: HUI to AX 360 reads '1.001' (0.1 % off) = set - no extra unit, no AX step on Q; the "
          "double-click, 80 Hz - DONE", 3.8 < float(start_q) < 4.0 and q_steps(r) == [] and sum(q_hui(r)) == -133 and
          state(r, 1) == (1, 1, 2, 216, 360, 80.0) and r.gui.value_text("Q", 1)[1] == "1.001" and
          r.gui.sets == [(1, 80.0)] and len(r.gui.clicks) == 4 and r.app.counts["presets done"] == 1 and
          "one HUI unit" not in log, (start_q, q_steps(r), q_hui(r), state(r, 1), log[-900:]))
    check("PR44 DONE and the window line name the Q Pro-Q 4 shows ('1.001')", "PRESET Low Cut 80 DONE: band 1 = Low Cut, "
          "80 Hz (typed 80: '80 Hz'), 18 dB/oct, Q 1.001 - 2 AX step(s)" in log and
          any(e["text"] == "Preset Low Cut 80: band 1 Low Cut 80 Hz, 18 dB/oct, Q 1.001" for e in r.app.events),
          (log[-600:], [e["text"] for e in r.app.events]))
    r = rigP(p, gui={"frac": {(1, "slope"): 0.96, (1, "q"): 0.8}})
    r.sim.band(1)["q"] = 493
    pick(r, 1, 16.0)
    log = r.logtext()
    r2 = rigP(p, gui={"frac": {(1, "q"): -0.8}})
    r2.sim.band(1)["q"] = 493
    pick(r2, 1, 16.0)
    log2 = r2.logtext()
    check("PR45 Slope '18.1 dB/oct' (0.56 %) = set; Q '1.008' (0.8 %) -> ONE HUI unit down -> AX 359 '0.998' = set, DONE; "
          "Q '0.992' -> one unit UP -> '1.002'; no AX step on Slope / Q", q_hui(r)[-1:] == [-1] and sum(q_hui(r)) == -134 and
          state(r, 1) == (1, 1, 2, 216, 359, 80.0) and "PRESET Low Cut 80: Band 1 Q reads '1.008', 0.80 % off '1.000' "
          "(between two AX units) - one HUI unit down" in log and "18.1 dB/oct, Q 0.998 - 2 AX step(s)" in log and
          r.app.counts["presets done"] == 1 and q_hui(r2)[-1:] == [1] and r2.sim.band(1)["q"] == 361 and
          "Band 1 Q reads '0.992', 0.80 % off '1.000' (between two AX units) - one HUI unit up" in log2 and
          "18 dB/oct, Q 1.002 - 2 AX step(s)" in log2 and q_steps(r) == q_steps(r2) == [] and
          q_steps(r, "Band 1 Slope") == [], (q_hui(r), q_hui(r2), state(r, 1), log[-700:], log2[-500:]))
    old = p.PRESET_NEAR_PCT
    p.PRESET_NEAR_PCT = 0.2
    r = rigP(p, gui={"frac": {(1, "q"): 0.5}})
    r.sim.band(1)["q"] = 493
    pick(r, 1, 16.0)
    p.PRESET_NEAR_PCT = old
    log = r.logtext()
    check("PR46 PRESET_NEAR_PCT 0.2: '1.005' -> one HUI unit down -> '0.995' still off: stopped 'also after one HUI unit "
          "toward it' - ONE extra unit only; no click, no key", sum(q_hui(r)) == -134 and r.sim.band(1)["q"] == 359 and
          "Band 1 Q reads '0.995' at AX 359, not '1.000' - also after one HUI unit toward it" in log and
          r.gui.clicks == [] and r.gui.keyev == [] and r.app.preset is None, (q_hui(r), log[-600:]))
    p.PRESET_NEAR_PCT = 0.5
    r = rigP(p, gui={"frac": {(1, "slope"): 0.96, (1, "q"): 0.1}})
    r.sim.band(1)["q"] = 493
    pick(r, 1, 16.0)
    p.PRESET_NEAR_PCT = old
    log = r.logtext()
    check("PR46 PRESET_NEAR_PCT 0.5: Slope '18.1 dB/oct' -> one HUI unit down -> '18 dB/oct'; then Q on its own (HUI "
          "from AX 493, '1.001' = set) - DONE", "Band 1 Slope reads '18.1 dB/oct', 0.56 % off '18 dB/oct' (between two AX "
          "units) - one HUI unit down" in log and r.sim.band(1)["slope"] == 215 and sum(q_hui(r)) == -133 and
          "18 dB/oct, Q 1.001 - 2 AX step(s)" in log and r.app.counts["presets done"] == 1, (q_hui(r), log[-700:]))
    seen = []
    for name, value, want in (("PRESET_NEAR_PCT", 0, "PRESET_NEAR_PCT must be a number from 0.1 to 5"),
                              ("PRESET_NEAR_PCT", 9, "PRESET_NEAR_PCT must be a number from 0.1 to 5"),
                              ("PRESET_QS", {"one": 360}, "PRESET_QS: each text must start with its number above 0"),
                              ("PRESET_SLOPES", {"dB/oct": 216}, "PRESET_SLOPES: each text must start with its number"),
                              ("PRESET_POLL_S", 0, "PRESET_POLL_S must be a number from 0.01 to 0.3")):
        old = getattr(p, name)
        setattr(p, name, value)
        probs = p.settings_problems()
        setattr(p, name, old)
        seen.append((name, value, any(x.startswith(want) for x in probs)))
    check("PR47 settings_problems: PRESET_NEAR_PCT 0 / 9; a Q / Slope text with no number; PRESET_POLL_S 0",
          all(x[2] for x in seen) and p.settings_problems() == [], seen)

    # PR48-PR49 faster (the user, session 69: "Is this the fastest the script can work?" -> yes to: Slope + Q in ONE
    # round, polled; the read-back as soon as the Hz settled)
    r = rigP(p)
    r.sim.band(1)["q"] = 0
    pick(r, 1, 16.0)
    first = {}
    for t_, k_, _ in r.sim.knob_msgs:
        first.setdefault(k_, t_)
    rounds_t = sorted(set(t_ for t_, k_, _ in r.sim.knob_msgs if k_ == 3))
    check("PR48 Slope (knob 4) and Q (knob 3) go out in the SAME round; Q's 3 rounds follow by polling (< 0.4 s apart, "
          "not PRESET_HUI_WAIT_S); exact", first.get(3) is not None and first.get(3) == first.get(4) and
          len(rounds_t) == 3 and all(b - a < 0.4 for a, b in zip(rounds_t, rounds_t[1:])) and
          state(r, 1) == (1, 1, 2, 216, 360, 80.0), (first, rounds_t, state(r, 1)))
    r = rigP(p, gui={"lag": 0.6})
    pick(r, 1, 16.0)
    check("PR48 a slow Pro Tools (AX shows HUI 0.6 s late): the round waits for the move - no 'did not move', exact",
          state(r, 1) == (1, 1, 2, 216, 360, 80.0) and "did not move" not in r.logtext() and
          r.app.counts["presets done"] == 1, (state(r, 1), r.logtext()[-500:]))

    def ret_and_end(r):
        ret = [x["t"] for x in r.gui.keyev if x["code"] == 0x24 and x["down"]]
        end = [e["t"] for e in r.app.events if e["text"].startswith("Preset Low Cut 80")]
        return (end[0] - ret[0]) if ret and end else None

    r = rigP(p)
    pick(r, 1)
    fast = ret_and_end(r)
    r2 = rigP(p, gui={"glide": 0.07})
    pick(r2, 1)
    glide = ret_and_end(r2)
    r3 = rigP(p, gui={"field": "never"})
    pick(r3, 1)
    never = ret_and_end(r3)
    check("PR49 the read-back comes once the Hz reads the same twice (~0.1 s after Return, not PRESET_READ_WAIT_S); a Hz "
          "still on its way (glide) is not taken half-way; no change = the full PRESET_READ_WAIT_S, then stopped",
          fast is not None and 0.05 <= fast <= 0.3 and glide is not None and glide <= 0.4 and
          r2.app.counts["presets done"] == 1 and round(r2.gui.bands[1]["Frequency"], 3) == 80.0 and
          never is not None and never >= p.PRESET_READ_WAIT_S and
          "band 1's Frequency did not change" in r3.logtext(), (fast, glide, never, r2.logtext()[-400:]))

    # PR50 the rest check (the user, session 69: "You had a way to make the typing of freq faster also?" -> yes): the
    # pointer is watched from the preset's start, so a run with the hand off the mouse goes from "place" straight on to
    # the pointer's way; a move just before = the full PRESET_STILL_S from that move; still moving = stopped
    orig_tick = p.PresetRun.tick
    stages = []

    def tick(self, t):
        before = self.state
        orig_tick(self, t)
        if self.state != before:
            stages.append((t, self.state))
    p.PresetRun.tick = tick
    try:
        r = rigP(p)
        start = tuple(r.gui.pointer)
        pick(r, 1)
        still = [t_ for t_, s in stages if s == "still"]
        moved = [x["t"] for x in r.gui.moves if x["type"] == MOVED_EV]
        check("PR50 the hand off the mouse: the pointer's way starts at once after 'place' (no extra PRESET_STILL_S - the "
              "rest was watched from the start); DONE, 80 Hz, the pointer back", len(still) == 1 and moved and
              0 <= moved[0] - still[0] < 0.05 and still[0] - stages[0][0] >= p.PRESET_STILL_S and
              state(r, 1) == (1, 1, 2, 216, 360, 80.0) and tuple(r.gui.pointer) == start,
              (still, moved[:1], stages[:1], state(r, 1)))
        del stages[:]
        r = rigP(p)
        start = tuple(r.gui.pointer)
        done = mover(r, lambda g: r.app.preset is not None and r.app.preset.state == "place")
        pick(r, 1)
        moved = [x["t"] for x in r.gui.moves if x["type"] == MOVED_EV]
        check("PR50 the mouse moved once just before (at 'place'): the pointer's way waits the full PRESET_STILL_S from "
              "that move, then the Hz is typed; the pointer back where the hand left it", len(done) == 1 and moved and
              p.PRESET_STILL_S - 0.002 <= moved[0] - done[0] <= p.PRESET_STILL_S + 0.05 and
              state(r, 1) == (1, 1, 2, 216, 360, 80.0) and tuple(r.gui.pointer) == (start[0] + 40.0, start[1]),
              (done, moved[:1], state(r, 1), r.gui.pointer))
        r = rigP(p)

        def creep(g):
            if r.app.preset is not None and r.app.preset.state in ("place", "still"):
                g.pointer[0] += 3.0
        r.gui.pointer_hook = creep
        pick(r, 1)
        check("PR50 the mouse still moving (3 points a read from 'place' on): stopped 'the mouse was moving' - no pointer "
              "move, no click, no key; Shape / Slope / Q set", r.gui.clicks == [] and r.gui.keyev == [] and
              not [x for x in r.gui.moves if x["type"] == MOVED_EV] and state(r, 1)[:5] == (1, 1, 2, 216, 360) and
              "the mouse was moving - the pointer was not moved; the Hz was NOT typed" in r.logtext(),
              r.logtext()[-400:])
    finally:
        p.PresetRun.tick = orig_tick


MUTANTS += [
    # rev 44 (v0.9.25, session 69): EQ presets on key 2 - picker, refusals, AX + HUI steps, the double-click + keys
    ("v0925 version v0.9.24", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.24"'),
    ("v0925 no presets key", 'KEY_ACTIONS = {1: "bands", 2: "presets", ', 'KEY_ACTIONS = {1: "bands", '),
    ("v0925 presets key does nothing", 'elif action == "presets":\n            self.presets_open(t)',
     'elif False:\n            self.presets_open(t)'),
    ("v0925 low cut wants band 2", '("Low Cut 80", "Low Cut", 80, "18 dB/oct", "1.000", 1)',
     '("Low Cut 80", "Low Cut", 80, "18 dB/oct", "1.000", 2)'),
    ("v0925 slope 215", 'PRESET_SLOPES = {"12 dB/oct": 144, "18 dB/oct": 216}',
     'PRESET_SLOPES = {"12 dB/oct": 144, "18 dB/oct": 215}'),
    ("v0925 Q 361", 'PRESET_QS = {"1.000": 360}', 'PRESET_QS = {"1.000": 361}'),
    ("v0925 wanted band ignored", "return want if want in free else (free[0] if free else None)",
     "return free[0] if free else None"),
    ("v0925 highest unused", "return want if want in free else (free[0] if free else None)",
     "return want if want in free else (free[-1] if free else None)"),
    ("v0925 all used not refused", '            elif band is None:\n                why = "all %d bands',
     '            elif False:\n                why = "all %d bands'),
    ("v0925 no front check at start", '            if front is not True:\n                why = "Pro Tools is not the front',
     '            if False:\n                why = "Pro Tools is not the front'),
    ("v0925 no focus check at start", "            elif PLUGIN_MATCH.lower() not in focused.lower() or not "
     "focused.lower().startswith(\"plug\"):\n                why", "            elif False:\n                why"),
    ("v0925 no button check at start", '            if button is not False:\n                why = "a mouse button is held',
     '            if False:\n                why = "a mouse button is held'),
    ("v0925 no size check at start", "            elif abs(frame[2] - WINDOW_SIZE[0]) > SIZE_TOL or abs(frame[3] - "
     "WINDOW_SIZE[1]) > SIZE_TOL:\n                why", "            elif False:\n                why"),
    ("v0925 AudioSuite allowed", '        elif self.suite is not None:\n            why = "AudioSuite window',
     '        elif False:\n            why = "AudioSuite window'),
    ("v0925 two windows allowed", '            elif c.get("windows", 1) != 1:\n                why = "%d Pro-Q 4',
     '            elif False:\n                why = "%d Pro-Q 4'),
    ("v0925 type test skipped", "                self.mouse.type_test()", "                pass"),
    ("v0925 shape steps the wrong way", 'stepped = self.ax.step(el, "AXIncrement" if goal > v else "AXDecrement")',
     'stepped = self.ax.step(el, "AXDecrement" if goal > v else "AXIncrement")'),
    ("v0925 shape never checked", "        if text.strip() == self.shape:", "        if True:"),
    ("v0925 slope on knob 3", '(("Slope", 3, PRESET_SLOPES, self.slope)', '(("Slope", 2, PRESET_SLOPES, self.slope)'),
    ("v0925 HUI units the wrong way", "min(PRESET_UNITS_MAX, round(goal - v))))", "min(PRESET_UNITS_MAX, round(v - goal))))"),
    ("v0925 no wrong-way check", "(v == last or abs(goal - v) > abs(goal - last))", "(v == last)"),
    ("v0925 HUI rounds unlimited", '            if k["rounds"] >= PRESET_HUI_ROUNDS:', "            if False:"),
    # session 69, the user: faster - Slope + Q in one round, polled; the read-back once the Hz settled
    ("v0925 round waits the full time", "            if (waiting or not steady) and t - self.sent_t < PRESET_HUI_WAIT_S:",
     "            if t - self.sent_t < PRESET_HUI_WAIT_S:"),
    ("v0925 round ends before the knob moved", "if (waiting or not steady) and t", "if (not steady) and t"),
    ("v0925 round ends at once", "if (waiting or not steady) and t", "if False and t"),
    ("v0925 round never steady", "steady, self.polled = reads == self.polled, reads", "steady, self.polled = False, reads"),
    ("v0925 Slope and Q one at a time", '            k["rounds"] += 1\n        for k in self.knobs:',
     '            k["rounds"] += 1\n            break\n        for k in self.knobs:'),
    ("v0925 read-back waits the full time", "        if not settled and t - self.t_wait < PRESET_READ_WAIT_S:",
     "        if t - self.t_wait < PRESET_READ_WAIT_S:"),
    ("v0925 read-back at the first change", " and hz_text == self.hz_seen", ""),
    ("v0925 read-back gives up at once", "if not settled and t - self.t_wait < PRESET_READ_WAIT_S:",
     "if not settled and False:"),
    ("v0925 knobs missing from a stop", "        parts = self.done_parts + (self.knob_parts() if self.state == \"knobs\" else [])",
     "        parts = self.done_parts"),
    ("v0925 poll setting not checked", '("PRESET_POLL_S", PRESET_POLL_S, 0.01, 0.3)', '("PRESET_POLL_S", 0.05, 0.01, 0.3)'),
    # session 69, the user: the typing faster - the rest check watched from the preset's start
    ("v0925 rest not watched", "            if self.state in self.RESTING:\n                self.rest_watch(t)",
     "            if False:\n                self.rest_watch(t)"),
    ("v0925 rest ignores moves", "        if self.rest is None or dist(here, self.rest[0]) > STILL_PT:",
     "        if self.rest is None:"),
    ("v0925 rest wait from place", 'self.state, self.due = "still", self.rest[1] + PRESET_STILL_S',
     'self.state, self.due = "still", t + PRESET_STILL_S'),
    ("v0925 no rest needed", 'self.state, self.due = "still", self.rest[1] + PRESET_STILL_S',
     'self.state, self.due = "still", self.rest[1]'),
    ("v0925 no rest check before the way", "        if dist(self.home, self.mouse.pointer()) > STILL_PT:",
     "        if False:"),
    ("v0925 travel not awaited", '        if app.on_band(self.band) and app.status(t)[0] == "ready":',
     "        if True:"),
    ("v0925 no clear check", "                if abs(ox - x) < DOT_CLEAR_PT:", "                if False:"),
    ("v0925 no graph check", "        if not GRAPH_X[0] <= x <= GRAPH_X[1]:", "        if False:"),
    ("v0925 nudge the wrong way", '"AXIncrement" if self.hz > hz else "AXDecrement"',
     '"AXDecrement" if self.hz > hz else "AXIncrement"'),
    ("v0925 nudges unlimited", "            if self.nudges >= PRESET_NUDGES_MAX:", "            if False:"),
    ("v0925 dot above the line", "self.dot = (frame[0] + x, frame[1] + DOT_Y_0DB)",
     "self.dot = (frame[0] + x, frame[1] + DOT_Y_0DB - 12)"),
    ("v0925 no check after the double-click", "        moved = self.changes(self.before, self.snapshot())\n        if moved:",
     "        moved = []\n        if moved:"),
    ("v0925 no hands check before a key", "        self.hands_free()\n        code, ch = self.keys.pop(0)",
     "        code, ch = self.keys.pop(0)"),
    ("v0925 no front check before a key", "        self.in_front()\n        self.hands_free()\n        code, ch",
     "        self.hands_free()\n        code, ch"),
    ("v0925 no watch between keys", "    def step_keys(self, t):\n        self.watch_hands()",
     "    def step_keys(self, t):\n        pass"),
    ("v0925 no watch on the field wait", "    def step_field(self, t):\n        self.watch_hands()",
     "    def step_field(self, t):\n        pass"),
    ("v0925 no watch on the dot", "    def step_hover(self, t):\n        self.watch_hands()",
     "    def step_hover(self, t):\n        pass"),
    ("v0925 focus not checked later", "            raise Halt(\"the Pro-Q 4 window is not Pro Tools' focused window ('%s')",
     "            pass\n        if False:\n            raise Halt(\"the Pro-Q 4 window is not Pro Tools' focused window ('%s')"),
    ("v0925 window over the dot ignored", "            return False, \"another window is over it (\\\"%s\\\")\" % title",
     "            return True, \"\""),
    ("v0925 pointer pushed back", '            return "left where it is (%.0f, %.0f) - you have the mouse" % here\n'
     "        button = self.mouse.hands()[0]", "            pass\n        button = self.mouse.hands()[0]"),
    ("v0925 pointer not back", "        where = self.restore()\n        self.ok, self.note = True, note",
     '        where = "kept"\n        self.ok, self.note = True, note'),
    ("v0925 no Esc hint", "        esc = self.clicked and not self.entered", "        esc = False"),
    ("v0925 one click only", "for n in (1, 2) for down in (True, False)]", "for n in (1,) for down in (True, False)]"),
    ("v0925 click state 1", "q.CGEventSetIntegerValueField(ev, q.kCGMouseEventClickState, n)",
     "q.CGEventSetIntegerValueField(ev, q.kCGMouseEventClickState, 1)"),
    ("v0925 no click gaps", "                self.pause(PRESET_CLICK_GAP_S)", "                self.pause(0)"),
    ("v0925 down without its up", "                if i % 2 == 0:                     # a down may have gone out",
     "                if False:                     # a down may have gone out"),
    ("v0925 key with Command", "        q.CGEventSetFlags(ev, 0)   # a plain digit",
     "        q.CGEventSetFlags(ev, q.kCGEventFlagMaskCommand)   # a plain digit"),
    ("v0925 click with Command", "        q.CGEventSetFlags(ev, 0)   # the event carries",
     "        q.CGEventSetFlags(ev, q.kCGEventFlagMaskCommand)   # the event carries"),
    ("v0925 no Return", ' + [(PRESET_RETURN_KEY, "\\r")]', " + []"),
    ("v0925 read-back loose", "abs(hz / float(self.hz) - 1.0) * 100.0 > PRESET_HZ_TOL_PCT:",
     "abs(hz / float(self.hz) - 1.0) * 100.0 > 50:"),
    ("v0925 other changes allowed", "        others = [n for n in moved if n != name]", "        others = []"),
    ("v0925 SD+ acts during a run", '        self.counts["SD+ ignored (preset running)"] += 1', "        return False"),
    ("v0925 keys act during a run", "        if self.preset is not None:              # v0.9.25: no key acts",
     "        if False:              # v0.9.25: no key acts"),
    ("v0925 watch runs during a run", " or \\\n                self.preset is not None:\n            return\n"
     "        self.watch_due = t + WATCH_S", ":\n            return\n        self.watch_due = t + WATCH_S"),
    ("v0925 no new watch baseline", "        self.watch_entry = None\n        self.ax_read_key = None\n"
     "        self.redraw_all = True\n        if run.ok:", "        self.ax_read_key = None\n"
     "        self.redraw_all = True\n        if run.ok:"),
    ("v0925 quit leaves it running", "            self.preset.quit(t)\n            self.preset = None",
     "            self.preset = None"),
    ("v0925 picker keys on one line", 'label = "\\n".join(title.rsplit(" ", 1)) if " " in title else title',
     "label = title"),
    ("v0925 strip banner off", "            banner = self.preset_banner(t)       # v0.9.25",
     "            banner = None  #"),
    ("v0925 preset banner red", 'look[2] in ("fine", "preset")', 'look[2] in ("fine",)'),
    ("v0925 note never ends", "        if note is not None and t < note[2]:", "        if note is not None:"),
    ("v0925 key 2 face plain", 'if action == "presets":              # v0.9.25', "if False:  # v0.9.25"),
    ("v0925 terminal p wrong key", '(TERM_PRESET_GAP_S, ("key", k - 1, True))', '(TERM_PRESET_GAP_S, ("key", k, True))'),
    ("v0925 terminal p no delay", 'return what, [(TERM_FINE_DELAY_S, ("key", keys[0] - 1, True))',
     'return what, [(0.0, ("key", keys[0] - 1, True))'),
    ("v0925 preset settings not checked", "    return problems + preset_problems()", "    return problems"),
    ("v0925 bad preset texts pass", "        ok = ok and all(isinstance(table, dict) and text in table",
     "        ok = ok or all(isinstance(table, dict) and text in table"),
    ("v0925 missing SD+ never lifted", "        if self.sd_missing is not None and not self.term_sd:",
     "        if self.sd_missing is not None:"),
    ("v0925 terminal line no stand-in", '                    inbox.put((now(), "cmd", "terminal sd"))      # v0.9.25',
     "                    pass      # v0.9.25"),
    ("v0925 stand-in ignored", '            elif ev[2] == "terminal sd":\n                self.terminal_sd_on(t)',
     '            elif False:\n                self.terminal_sd_on(t)'),
    # tests 79-80 (Q 3.918: AX 360 read '1.001', after an AX step out and back '1.005'): the nearest Q (the user)
    ("v0925 near not accepted", "            if text.strip() == want or (off is not None and off <= PRESET_NEAR_PCT):",
     "            if text.strip() == want:"),
    ("v0925 near anything", "(off is not None and off <= PRESET_NEAR_PCT)", "(off is not None and off <= 100)"),
    ("v0925 near unit the wrong way", 'units = -1 if number_of(text)[0] > number_of(k["want"])[0] else 1',
     'units = 1 if number_of(text)[0] > number_of(k["want"])[0] else -1'),
    ("v0925 near unit again and again", '                if k["nearing"] or off is None:', "                if off is None:"),
    ("v0925 nearing never noted", '        k["nearing"] = True\n        return units', '        k["nearing"] = False\n'
     "        return units"),
    ("v0925 near unit counted as wrong way", 'if last is not None and not k["nearing"] and (', "if last is not None and ("),
    ("v0925 DONE says the wanted Q", 'self.got.get("Q", self.q), self.ax_steps,', "self.q, self.ax_steps,"),
    ("v0925 window line says the wanted Q", 'run.got.get("Q", run.q)), t)', "run.q), t)"),
    ("v0925 near setting not checked", '("PRESET_NEAR_PCT", PRESET_NEAR_PCT, 0.1, 5)', '("PRESET_NEAR_PCT", 1.0, 0.1, 5)'),
    ("v0925 Q texts without a number pass", 'elif name != "PRESET_SHAPES" and not all(', "elif False and not all("),
]


# ---- Part KW, rev 45 (v0.9.26, session 70): KEY 8 CALM + SD+ WRITE -------------------------------------------------------
WRITE_VIEW = ("Stream Deck + not writable", "Plug it into a port on the Mac itself, or restart the Mac")   # (test 87)


def unit_checks_v0926(path):
    """rev 45 (v0.9.26, session 70): (1) the user after test 74: "Remove that Dynamics flashes orange when I swipe" ->
    key 8 stays dark ('key') while FabPL is busy (a swipe or band key = "Band change"), red only when not calm; (2) tests
    85-86: after a re-plug into the USB hub macOS gives the SD+ a fallback driver - the library opens its handle, then
    its first write fails ("Failed to write out report (-1)"; hid_error(NULL) = "Success") -> kind "write" (no running
    program's doing: SoundFlow is not blamed), the device's own error read (hid_error(handle)), the half-open SD+
    closed, and the advice: a USB port on the Mac itself (test 87: the right driver at once) or a Mac restart."""
    p = load(path, "kw", "shipped")
    from PIL import Image, ImageDraw, ImageFont
    pics = p.Pics({"Image": Image, "ImageDraw": ImageDraw, "ImageFont": ImageFont})

    def watch(r, act):
        seen = []
        act()
        for _ in range(150):
            r.run(0.01)
            kind = r.app.status(r.clock.t)[0]
            seen.append((kind, r.app.looks(r.clock.t)[2][7]))
        return seen

    # KW1 key 8 through a real swipe (Standard) and a real swipe in Dynamics mode: busy seen, key 8 dark all the way
    r = rig5(p)
    s1 = watch(r, lambda: r.swipe(782, 720))
    page1 = r.sim.page
    r.key(8)
    r.run(0.3)
    mode = r.app.mode
    s2 = watch(r, lambda: r.swipe(782, 720))
    page2 = r.sim.page
    for name, seen, title, page, want in (("Standard", s1, "Dynamics", page1, 3), ("Dynamics", s2, "Back", page2, 5)):
        busy = [k8 for kind, k8 in seen if kind == "busy"]
        check("KW1 %s mode: a swipe = 'Band change' (busy seen %d times) and key 8 ('%s') stays dark ('key') all the way "
              "- never amber (the user, session 70); the band changed" % (name, len(busy), title),
              busy and all(k8[0] == title and k8[2] == "key" for kind, k8 in seen) and page == want and
              (name == "Standard" or mode == "dynamics"),
              (page, sorted(set((kind, k8[2]) for kind, k8 in seen))))
    pic = pics.key(busy[0]) if busy else None
    check("KW1 the busy key 8 drawn dark (COLOURS key), not amber (COLOURS busy)", pic is not None and
          near(pixel(pic, (5, 5)), p.COLOURS["key"], 12) and not near(pixel(pic, (5, 5)), p.COLOURS["busy"], 20),
          pic and pixel(pic, (5, 5)))
    # KW2 the other states as before: ready dark, held 'down', NOT READY calm dark, CALM False red; New Band busy dark
    r = rig5(p)
    looks = {}
    for kind, head in (("ready", ""), ("busy", "New Band"), ("busy", "Parameter mode"), ("red", "Restart Pro Tools")):
        r.app.status = lambda t, k=kind, h=head: (k, h, "")
        looks[(kind, head)] = r.app.looks(r.clock.t)[2][7][2]
    p.CALM = False
    red = r.app.looks(r.clock.t)[2][7][2]
    p.CALM = True
    del r.app.status
    r.hold(8, True)
    r.run(0.3)
    held = r.app.looks(r.clock.t)[2][7][2]
    r.hold(8, False)
    r.run(0.2)
    check("KW2 key 8: ready / busy (New Band, Parameter mode) / calm NOT READY = 'key'; CALM False = 'red'; held = "
          "'down'", set(looks.values()) == {"key"} and red == "red" and held == "down", (looks, red, held))
    # KW3 the kinds: an open that worked, then a failed write = "write" - also with SoundFlow running; the codes first
    sf = [("SoundFlow", ["SoundFlow"])]
    w_exc = OSError("Failed to write out report (-1)")
    dev = "IOHIDDeviceSetReport failed: (0xE000404F) (iokit/common) pipe stalled"
    kinds = [p.open_failure_kind(e, err, o) for e, err, o in (
        (w_exc, dev, sf), (w_exc, dev, ()), (w_exc, "Success", sf), (OSError("Failed to write feature report (-1"), "", ()),
        (w_exc, "IOHIDDeviceSetReport failed: (0xE00002C5) exclusive access", sf),
        (w_exc, "IOHIDDeviceSetReport failed: (0xE00002C5) exclusive access", ()),
        (w_exc, "IOHIDDeviceSetReport failed: (0xE00002E2) not permitted", sf),
        (OSError("Could not open HID device."), "", sf), (OSError("Could not open HID device."), "", ()),
        (OSError("Could not open HID device."), "e00002c5 exclusive access", ()))]
    check("KW3 kinds: write (+ SoundFlow) / write / write ('Success') / write (feature report) / busy code + SoundFlow = "
          "owners / busy code = busy / not permitted = blocked / no code + SoundFlow = owners / other / busy",
          kinds == ["write", "write", "write", "write", "owners", "busy", "blocked", "owners", "other", "busy"], kinds)
    # KW4 the log text and the window line for "write": the device's error in the head, the restart advice, no blame
    t_w = p.open_failure_text(w_exc, dev, sf)
    head, why = t_w.split("\n")
    v_w, v_w2 = p.open_failure_view(w_exc, dev, sf), p.open_failure_view(w_exc, dev)
    check("KW4 the text: 'hidapi says: <the device's error>'; macOS refused the first write, no other program's doing; "
          "seen after a re-plug into a USB hub; 'Plug it into a USB port on the Mac itself, or restart the Mac with it "
          "plugged in' (test 87); looks again every 2 s; no SoundFlow, no 'Quit it', no '(no restart)', no 'Unplug the "
          "SD+ and plug it in again'",
          head == "Could not open the Stream Deck + (Failed to write out report (-1)). hidapi says: " + dev and
          "macOS opened the SD+ but refused FabPL's first write to it - no other program's doing." in why and
          "plugged into a USB hub while the Mac ran: macOS then gave it a fallback driver." in why and
          "Plug it into a USB port on the Mac itself, or restart the Mac with it plugged in;" in why and
          "FabPL looks again every 2 s and takes it by itself." in why and "SoundFlow" not in why and "Quit it" not in
          why and "(no restart)" not in why and "Unplug the SD+ and plug it in again" not in why, t_w)
    check("KW4 the window: ('Stream Deck + not writable', 'Plug it into a port on the Mac itself, or restart the Mac') "
          "with or without SoundFlow", v_w == v_w2 == WRITE_VIEW, (v_w, v_w2))
    t_o = p.open_failure_text(OSError("Could not open HID device."), "", ())
    check("KW4 the other kinds' texts unchanged (other = 'Unplug the SD+ and plug it in again')",
          "Unplug the SD+ and plug it in again - FabPL tries again every 2 s" in t_o and p.open_failure_view(
              OSError("x"), "", ()) == ("Stream Deck + not opened", "Unplug it, plug it in again - FabPL takes it by "
                                                                       "itself"), t_o)
    # KW5 DeckKeeper: the write fails -> the device's own error, the handle closed, red 'not writable', SoundFlow not named
    w = World()
    w.decks = [FakeDeck(w)]
    w.open_error, w.hid_error, w.device_error = "write", "Success", dev

    class DM:
        def __init__(self, transport=None):
            w.order.append("enumerate")

        def enumerate(self):
            return list(w.decks)
    libs = {"hid": types.SimpleNamespace(__file__="/fake/hid.so"), "DeviceManager": DM}
    r = rig5(p)
    k = p.DeckKeeper(libs, FakeHidC(w), queue.Queue(), r.log, owners=sf)
    k.app = r.app
    n0 = len(r.logtext())
    k.find(1.0)
    d = w.decks[0]
    log = r.logtext()[n0:]
    order = [x for x in w.order if x in ("open", "close") or x.startswith("device error")]
    check("KW5 a failed first write: the device's own error asked (handle 4242) BEFORE the close, then the half-open SD+ "
          "closed (handle let go); not kept", order == ["open", "device error 4242", "close"] and d.closed and
          d.device.device_handle is None and k.deck is None, (order, d.closed))
    check("KW5 the log: 'hidapi says: IOHIDDeviceSetReport failed: (0xE000404F) ...' + the restart advice; SoundFlow not "
          "blamed although it runs; the window red 'Stream Deck + not writable'",
          "Could not open the Stream Deck + (Failed to write out report (-1)). hidapi says: " + dev in log and
          "Plug it into a USB port on the Mac itself, or restart the Mac" in log and "SoundFlow" not in log and
          r.app.sd_missing == WRITE_VIEW and
          r.app.status(r.clock.t)[:2] == ("red", "Stream Deck + not writable"), (log[-400:], r.app.sd_missing))
    k.check(3.5)
    k.check(5.6)
    check("KW5 it keeps looking every 2 s (each try closed again), the log text once", w.order.count("open") == 3 and
          w.order.count("close") == 3 and r.logtext().count("refused FabPL's first write") == 1, w.order[-9:])
    # KW6 the edge cases of the device's error: 'Success' / it raises / no handle -> hid_error(NULL); no handle = not asked
    got = {}
    for name, dev_err, deck_kind in (("success", "Success", "write"), ("raise", "raise", "write"),
                                     ("no handle", dev, "plain")):
        w = World()
        w.decks = [FakeDeck(w)]
        w.open_error = "write" if deck_kind == "write" else True
        w.hid_error, w.device_error = "e00002c5 exclusive access" if deck_kind == "plain" else "(global)", dev_err
        r = rig5(p)
        k = p.DeckKeeper(libs, FakeHidC(w), queue.Queue(), r.log)
        try:
            k.find(1.0)
        except Exception as exc:              # a crash fails the named check below (not only the whole part)
            got[name] = ("CRASH", repr(exc))
            continue
        got[name] = (r.logtext().split("hidapi says: ")[-1].split("\n")[0],
                     [x for x in w.order if x.startswith("device error")], w.decks[0].closed)
    check("KW6 'Success' from the device = hid_error(NULL) taken; hid_error(handle) raising = hid_error(NULL) taken (no "
          "crash); the open itself failed (no handle) = not asked, hid_error(NULL) as before; the deck closed each time",
          got == {"success": ("(global)", ["device error 4242"], True), "raise": ("(global)", ["device error 4242"], True),
                  "no handle": ("e00002c5 exclusive access", [], True)}, got)
    # KW7 deck.close() raising after the failed open: logged ONCE over several tries, FabPL runs on (red, tries again)
    w = World()
    w.decks = [FakeDeck(w)]
    w.open_error, w.device_error, w.close_error = "write", dev, "close boom"
    r = rig5(p)
    k = p.DeckKeeper(libs, FakeHidC(w), queue.Queue(), r.log)
    k.app = r.app
    crash = None
    try:
        for t in (1.0, 3.1, 5.2):
            k.check(t)
    except Exception as exc:                  # a crash fails the named check below (not only the whole part)
        crash = repr(exc)
    check("KW7 close raising: '(the SD+ was not closed after the failed open: close boom)' once in 3 tries; still red "
          "'not writable', no crash", crash is None and w.order.count("open") == 3 and r.logtext().count(
              "(the SD+ was not closed after the failed open: close boom)") == 1 and
          r.app.sd_missing == WRITE_VIEW, (crash, w.order, r.logtext()[-300:]))
    # KW8 the real main(): SoundFlow running + a write-failing SD+ -> runs on, red 'not writable', the advice once
    w8 = World()
    w8.device_error = dev
    r = run_main(path, [1.3, "q"], apps=("SoundFlow",), open_error="write", hid_error="Success", world=w8,
                 patch={"SD_RECHECK_S": 0.5})
    app = r.mod.LAST_APP[0]
    check("KW8 real main(): SoundFlow runs, the SD+'s first write fails -> FabPL runs on (rc 0), red 'Stream Deck + not "
          "writable', the advice (a port on the Mac itself / a restart) + the device's error in the log once, SoundFlow "
          "not blamed, every try closed", r.rc == 0 and app is not None and app.sd_missing == WRITE_VIEW and
          r.log.count("refused FabPL's first write") == 1 and r.log.count("hidapi says: " + dev) == 1 and
          "SoundFlow holds" not in r.log and "is running and holds the SD+" not in r.log and
          r.world.order.count("open") >= 2 and r.world.order.count("open") <= r.world.order.count("close") and
          "APP ERROR" not in r.log, (r.rc, app and app.sd_missing, r.world.order[:12], r.log[-500:]))


MUTANTS += [
    # rev 45 (v0.9.26, session 70): key 8 dark while busy; the SD+'s failed first write
    ("v0926 version v0.9.25", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.25"'),
    ("v0926 key 8 amber when busy", '"down" if held else "key" if calm or kind != "red" else kind,',
     '"down" if held else "key" if calm or kind == "ready" else kind,'),
    ("v0926 key 8 amber in Dynamics only", '"down" if held else "key" if calm or kind != "red" else kind,',
     '"down" if held else "key" if calm or kind != "red" and self.mode == "standard" else kind,'),
    ("v0926 write kind never", '    if SD_WRITE_FAILED in e and not busy:\n        return "write"\n', ""),
    ("v0926 write kind even with a busy code", "    if SD_WRITE_FAILED in e and not busy:",
     "    if SD_WRITE_FAILED in e:"),
    ("v0926 write kind after the owners", '    if SD_WRITE_FAILED in e and not busy:\n        return "write"\n'
     '    if owners:\n        return "owners"\n', '    if owners:\n        return "owners"\n'
     '    if SD_WRITE_FAILED in e and not busy:\n        return "write"\n'),
    ("v0926 write kind before blocked", '    if IORETURN_NOT_PERMITTED in e or "not permitted" in e:\n'
     '        return "blocked"\n    busy = IORETURN_BUSY in e or "exclusive" in e\n'
     '    if SD_WRITE_FAILED in e and not busy:\n        return "write"\n',
     '    busy = IORETURN_BUSY in e or "exclusive" in e\n    if SD_WRITE_FAILED in e and not busy:\n'
     '        return "write"\n    if IORETURN_NOT_PERMITTED in e or "not permitted" in e:\n        return "blocked"\n'),
    ("v0926 write text cased wrong", 'SD_WRITE_FAILED = "failed to write"', 'SD_WRITE_FAILED = "Failed to write"'),
    ("v0926 write text missing", '    elif kind == "write":                # v0.9.26', '    elif False:                # v0.9.26'),
    ("v0926 write text says replug", '"USB port on the Mac itself, or restart the Mac with it plugged in; FabPL looks '
     'again every %g s and "', '"the same port again - a restart does not help; FabPL looks again every %g s and "'),
    ("v0926 write text with the old (no restart)", '"takes it by itself." % SD_RECHECK_S)',
     '"takes it by itself (no restart)." % SD_RECHECK_S)'),
    ("v0926 write text forgets the hub", '"SD+ was plugged into a USB hub while the Mac ran: macOS then gave it a '
     'fallback driver. Plug it into a "', '"SD+ was plugged in while the Mac ran: macOS then gave it a fallback driver. '
     'Plug it into a "'),
    ("v0926 write view missing", '    if kind == "write":                  # v0.9.26', '    if False:                  '
     '# v0.9.26'),
    ("v0926 write view says replug", 'return "Stream Deck + not writable", "Plug it into a port on the Mac itself, or '
     'restart the Mac"',
     'return "Stream Deck + not writable", "Unplug it, plug it in again - FabPL takes it by itself"'),
    ("v0926 device error not read", "            err = self.device_error(deck) or self.hidc.last_error()",
     "            err = self.hidc.last_error()"),
    ("v0926 device error only", "            err = self.device_error(deck) or self.hidc.last_error()",
     "            err = self.device_error(deck)"),
    ("v0926 device error read after the close",
     "            err = self.device_error(deck) or self.hidc.last_error()   # v0.9.26: the SD+'s own error first\n"
     "            self.close_failed(deck)",
     "            self.close_failed(deck)\n"
     "            err = self.device_error(deck) or self.hidc.last_error()   # v0.9.26: the SD+'s own error first"),
    ("v0926 half-open SD+ not closed", "            self.close_failed(deck)              # v0.9.26",
     "            pass              # v0.9.26"),
    ("v0926 device Success kept", '        return "" if text == "Success" else text', "        return text"),
    ("v0926 device error raising crashes", '        try:\n            text = self.hidc.device_error(handle) or ""\n'
     '        except Exception:\n            return ""\n', '        text = self.hidc.device_error(handle) or ""\n'),
    ("v0926 no handle asked anyway", '        if not handle:\n            return ""\n        try:\n'
     '            text = self.hidc.device_error(handle)', '        try:\n            text = self.hidc.device_error(handle)'),
    ("v0926 handle looked up on the deck", 'handle = getattr(getattr(deck, "device", None), "device_handle", None)',
     'handle = getattr(deck, "device_handle", None)'),
    ("v0926 close failure crashes", "        try:\n            deck.close()\n        except Exception as exc:\n"
     "            if not self.close_said:", "        if True:\n            deck.close()\n            exc = None\n"
     "            if not self.close_said:"),
    ("v0926 close failure logged every time", "            if not self.close_said:\n                self.close_said = True",
     "            if True:\n                self.close_said = True"),
    ("v0926 close failure never logged", '                self.log.line("(the SD+ was not closed after the failed open: '
     '%s)" % exc)', "                pass"),
]


# ---- Part KX, rev 46 (v0.9.27, session 71): SOLO BAND + the Dynamics knobs' BURST --------------------------------------
class BurstAx:
    """rev 46: the app's Ax as the AX THREAD's own path sees it (AxStepper threaded=True, do_burst): number / text / step
    on one parameter (0-719, 5 units a step); each step moves the fake clock on by cost (Pro Tools' pace); refuse_at =
    the step (1-based) Pro Tools refuses."""

    def __init__(self, clock, value=360, cost=0.03, refuse_at=None):
        self.clock, self.value, self.cost, self.refuse_at = clock, value, cost, refuse_at
        self.actions = []
        self.reads = 0

    def number(self, el):
        self.reads += 1
        return float(self.value)

    def text(self, el, attr):
        return "%g %%" % round(self.value * 100.0 / 719, 1)

    def step(self, el, action):
        self.clock.t = round(self.clock.t + self.cost, 6)
        self.actions.append((self.clock.t, action))
        if self.refuse_at is not None and len(self.actions) == self.refuse_at:
            return False
        self.value = max(0, min(719, self.value + (5 if action == "AXIncrement" else -5)))
        return True


def unit_checks_v0927(path):
    """rev 46 (v0.9.27, session 71; the user after the standalone round of session 70, TODO NEW (session 70) 6):
    (a) "Blank Button 3 On/Off when in dynamic mode" -> KEY_ACTIONS_DYNAMICS / KEY_TITLES_DYNAMICS (lines 58 / 69)
    without key 3; (b) "Both modes Rename Button 4 Solo Band and remove Dsbl/Enbl" -> lines 37 / 69 "Solo Band", line 364
    KEY_NO_STATUS = ("on off", "solo") (no Enbl / Dsbl, no AudioSuite on / off under them; key 3 On/Off too = the user
    after test 89: "Re Key 3: Yes"); (c) "In dynamic mode add some
    acceleration to all four pots" -> a Dynamics knob report = clicks x lines 63-66 (slow 1 ... fast 4 by the click
    speed) AX steps, capped at DYN_BURST_MAX (line 365), done back to back in ONE AX job with one read back; a step goes
    only DYN_RUN_ON_S (line 367) after the report that asked for it (the first always); a turn back or a flush (band /
    mode / window change, Fine, a preset) halts a running burst. AudioSuite knobs keep line 68 (one step)."""
    p = load(path, "kx", "shipped")
    from PIL import Image, ImageDraw, ImageFont
    pics = p.Pics({"Image": Image, "ImageDraw": ImageDraw, "ImageFont": ImageFont})

    def keys(r):
        return r.app.looks(r.clock.t)[2]

    def sent(r, m):
        return [x for x in r.since(m) if x != PING_REPLY]

    def dyn():
        r = rig5(p)
        r.key(8)
        r.run(0.5)
        return r

    def stepped(r, name, n0=0):
        """(time, action) of each AX step on "Band 1 <name>" from the n0-th on."""
        return [(t, a) for (tr, n, a), t in zip(r.axw.steps, r.axw.times) if n == "Band 1 " + name][n0:]

    # KX1 the lines and the settings check
    lines = open(path, encoding="utf-8").read().split("\n")
    check("KX1 lines 37 / 58 / 69 in place: key 4 'Solo Band' (both modes), Dynamics without key 3 (Standard keeps "
          "On/Off); line 68 = 1 (AudioSuite); new lines 364 KEY_NO_STATUS ('on off', 'solo'), 365 DYN_BURST_MAX 8, 367 "
          "DYN_RUN_ON_S 0.1; the settings pass",
          lines[36].startswith('KEY_TITLES = {1: "Band Picker", 2: "Presets", 3: "On/Off", 4: "Solo Band", 5: "Fine", '
                               '6: "Range", 8: "Dynamics"}') and
          lines[57].startswith('KEY_ACTIONS_DYNAMICS = {1: "bands", 2: "presets", 4: "solo", 5: "spectral", '
                               '6: "audition",') and lines[67].startswith("AX_WAITING_MAX = 1 ") and
          lines[68].startswith('KEY_TITLES_DYNAMICS = {1: "Band Picker", 2: "Presets", 4: "Solo Band", 5: "Spectral", '
                               '6: "Audition",') and
          lines[363].startswith('KEY_NO_STATUS = ("on off", "solo") ') and lines[364].startswith("DYN_BURST_MAX = 8 ") and
          lines[366].startswith("DYN_RUN_ON_S = 0.1 ") and p.KEY_ACTIONS[3] == "on off" and
          p.KEY_TITLES[3] == "On/Off" and 3 not in p.KEY_ACTIONS_DYNAMICS and 3 not in p.KEY_TITLES_DYNAMICS and
          p.KEY_TITLES_DYNAMICS == {1: "Band Picker", 2: "Presets", 4: "Solo Band", 5: "Spectral", 6: "Audition",
                                    7: "Byp Dyn", 8: "Back"} and p.settings_problems() == [],
          (lines[36], lines[57], lines[68], lines[363:367], p.settings_problems()))
    for name, bad, needle in (("DYN_BURST_MAX", 0, "DYN_BURST_MAX (line 365)"), ("DYN_BURST_MAX", 41, "DYN_BURST_MAX"),
                              ("DYN_BURST_MAX", 2.0, "DYN_BURST_MAX"), ("DYN_BURST_MAX", True, "DYN_BURST_MAX"),
                              ("DYN_RUN_ON_S", -0.1, "DYN_RUN_ON_S (line 367)"), ("DYN_RUN_ON_S", 1.5, "DYN_RUN_ON_S"),
                              ("DYN_RUN_ON_S", "0.1", "DYN_RUN_ON_S"), ("DYN_RUN_ON_S", True, "DYN_RUN_ON_S"),
                              ("KEY_NO_STATUS", ("solo", "loud"), "KEY_NO_STATUS (line 364)"),
                              ("KEY_NO_STATUS", "solo", "KEY_NO_STATUS")):
        old = settings(p, **{name: bad})
        got = p.settings_problems()
        settings(p, **old)
        check("KX1 %s = %r refused, named" % (name, bad), any(needle in x for x in got), got)
    for name, good in (("DYN_BURST_MAX", 1), ("DYN_BURST_MAX", 40), ("DYN_RUN_ON_S", 0), ("DYN_RUN_ON_S", 1),
                       ("KEY_NO_STATUS", ()), ("KEY_NO_STATUS", ("solo",)), ("KEY_NO_STATUS", ("solo", "on off"))):
        old = settings(p, **{name: good})
        got = p.settings_problems()
        settings(p, **old)
        check("KX1 %s = %r taken" % (name, good), got == [], got)

    # KX2 the keys: Standard key 3 On/Off and key 4 'Solo Band' without their state; Dynamics key 3 empty, key 4 the same
    r = rig5(p)
    r.run(1.5)                                # row 1 shows the switch names (SimPT: 1.2 s after a page change)
    k = keys(r)
    shipped_ns, p.KEY_NO_STATUS = p.KEY_NO_STATUS, ()
    k_all = keys(r)
    p.KEY_NO_STATUS = ("solo",)
    k_solo = keys(r)
    p.KEY_NO_STATUS = shipped_ns
    check("KX2 Standard: key 3 ('On/Off', '', 'key'); key 4 ('Solo Band', '', 'key') although row 1 shows both "
          "switches' values (line 364 empty = shown, as v0.9.26; ('solo',) = key 3 shows it, as the build of test 89)",
          k[2] == ("On/Off", "", "key") and k[3] == ("Solo Band", "", "key") and k_all[2][0] == "On/Off" and
          k_all[2][1] in ("Enbl", "Dsbl") and k_all[3][0] == "Solo Band" and k_all[3][1] in ("Enbl", "Dsbl") and
          k_solo[2][1] in ("Enbl", "Dsbl") and k_solo[3][1] == "", (k[2:4], k_all[2:4], k_solo[2:4]))
    r.key(8)
    r.run(0.5)
    k = keys(r)
    check("KX2 Dynamics: key 3 empty ('', '', 'off' - as key 7 in Standard); key 4 ('Solo Band', '', 'key'); keys 1-2 "
          "and 5-8 as before", r.app.mode == "dynamics" and k[2] == ("", "", "off") and
          k[3] == ("Solo Band", "", "key") and [x[0] for x in k[:2] + k[4:]] == ["Band Picker", "Presets", "Spectral",
                                                                                  "Audition", "Byp Dyn", "Back"], k)
    m, n0, solo0 = r.mark(), len(r.axw.steps), r.sim.band(1)["solo"]
    r.key(3)
    r.run(0.5)
    check("KX2 Dynamics key 3 pressed: nothing at all (no message to Pro Tools, no AX step, band 1 unchanged)",
          sent(r, m) == [] and len(r.axw.steps) == n0 and r.sim.band(1)["solo"] == solo0 and r.app.mode == "dynamics",
          (sent(r, m), r.axw.steps[n0:]))
    r.key(4)
    r.run(0.5)
    check("KX2 Dynamics key 4 (Solo Band) solos the band as before (HUI SELECT 3 on its page)",
          r.sim.band(1)["solo"] != solo0 and keys(r)[3] == ("Solo Band", "", "key"), (r.sim.band(1)["solo"], keys(r)[3]))

    # KX3 the picture of 'Solo Band': the whole title, white on the key colour, nothing cut at the edges
    d = ImageDraw.Draw(Image.new("RGB", (p.KEY_PX, p.KEY_PX)))
    words, size = pics.key_lines(d, "Solo Band", 26)
    pic = pics.key(("Solo Band", "", "key"))
    check("KX3 'Solo Band' drawn whole ('Solo' + 'Band', size >= 20), white text on COLOURS key, nothing in the outer "
          "6 px", " ".join(words) == "Solo Band" and size >= 20 and near(pixel(pic, (3, 3)), p.COLOURS["key"], 12) and
          peak(pic, (10, 10, p.KEY_PX - 10, p.KEY_PX - 10)) > 175 and
          peak(pic, (p.KEY_PX - 6, 0, p.KEY_PX, p.KEY_PX)) < 120 and peak(pic, (0, 0, 6, p.KEY_PX)) < 120 and
          peak(pic, (0, p.KEY_PX - 6, p.KEY_PX, p.KEY_PX)) < 120, (words, size))

    # KX4 a medium click (200 ms after the last) = 2 steps in ONE burst, back to back; the first click 1 step
    r = dyn()
    a0, n0, l0 = r.sim.band(1)["Attack"], len(stepped(r, "Attack")), len(r.logtext())
    r.turn(3, 1)
    r.run(0.2)
    t1 = r.clock.t
    r.turn(3, 1)
    r.run(0.4)
    st, log = stepped(r, "Attack", n0), r.logtext()[l0:]
    check("KX4 the first click = 1 step; a click 200 ms later = 2 steps (lines 63-66 by the click speed) back to back "
          "(50 ms apart = the bench's AX pace) in ONE burst - one 'AX STEP ... x2' line; Attack +15 units",
          [a for _, a in st] == ["AXIncrement"] * 3 and st[1][0] >= t1 and
          abs(st[2][0] - st[1][0] - p.AX_STEP_COST_S) < 0.0015 and r.sim.band(1)["Attack"] == a0 + 15 and
          log.count("AX STEP Band 1 Attack up x1: ") == 1 and log.count("AX STEP Band 1 Attack up x2: ") == 1 and
          "KNOB 3 Attack band 1 +1 click (200 ms per click) -> +2 AX steps (waiting +2)" in log and
          r.app.counts["AX bursts"] == 2 and r.app.counts["AX steps"] >= 3, (st, log[-600:]))
    check("KX4 the strip / window: 'band 1 Attack' with the value read back once per burst",
          any(e.get("text", "").startswith("band 1 Attack") for e in r.app.events), list(r.app.events)[-3:])

    # KX5 a fast click (80 ms after the last) = 4 steps asked; DYN_RUN_ON_S 0.1 at the bench's 50 ms pace -> 2 go, 2 late
    for run_on, want_n, want_late in ((0.1, 2, 2), (0.2, 4, 0)):
        old = settings(p, DYN_RUN_ON_S=run_on)
        r = dyn()
        a0, l0 = r.sim.band(1)["Attack"], len(r.logtext())
        r.turn(3, 1)
        r.run(0.08)
        n0, d0 = len(stepped(r, "Attack")), r.app.stepper.dropped
        t1 = r.clock.t
        r.turn(3, 1)
        r.run(0.5)
        settings(p, **old)
        st, log = stepped(r, "Attack", n0), r.logtext()[l0:]
        check("KX5 line 367 = %g: a fast click (80 ms) asks 4 steps; %d done (the last %g s after the click at most), "
              "%d dropped 'too late after the click'" % (run_on, want_n, run_on, want_late),
              len(st) == want_n and all(t <= t1 + run_on + 0.0015 for t, _ in st) and
              r.sim.band(1)["Attack"] == a0 + 5 + 5 * want_n and
              "KNOB 3 Attack band 1 +1 click (80 ms per click) -> +4 AX steps (waiting +4)" in log and
              ("AX STEP Band 1 Attack up x%d: " % want_n) in log and
              (("; %d dropped - too late after the click)" % want_late) in log) == (want_late > 0) and
              r.app.stepper.dropped - d0 == want_late and
              r.app.counts["AX burst steps late (dropped)"] == want_late, (st, log[-500:]))

    # KX6 a fast twist (6 reports x 3 clicks, 50 ms apart): the AX pace, no run-on past line 367
    r = dyn()
    n0, l0, a0 = len(stepped(r, "Attack")), len(r.logtext()), r.sim.band(1)["Attack"]
    for _ in range(6):
        r.turn(3, 3)
        r.run(0.05)
    t_last = r.clock.t - 0.05
    r.run(0.8)
    st, log = stepped(r, "Attack", n0), r.logtext()[l0:]
    check("KX6 a fast twist: >= 6 steps (v0.9.26: 5-7), all up, the last <= DYN_RUN_ON_S after the last report; bursts "
          "of 2 (the bench's pace); the rest 'too late', never 'stopped'; the value = 5 units a step",
          len(st) >= 6 and all(a == "AXIncrement" for _, a in st) and
          max(t for t, _ in st) <= t_last + p.DYN_RUN_ON_S + 0.0015 and log.count("AX STEP Band 1 Attack up x2: ") >= 2
          and "too late after the click" in log and "dropped - stopped" not in log and
          r.sim.band(1)["Attack"] == a0 + 5 * len(st), (len(st), st[-1:], t_last, log[-600:]))

    # KX7 slow clicks (500 ms apart): one step each, nothing dropped
    r = dyn()
    n0, d0 = len(stepped(r, "Release")), r.app.stepper.dropped
    for _ in range(4):
        r.turn(4, -1)
        r.run(0.5)
    st = stepped(r, "Release", n0)
    check("KX7 4 slow clicks = 4 steps down, each its own burst x1, nothing dropped", [a for _, a in st] ==
          ["AXDecrement"] * 4 and r.logtext().count("AX STEP Band 1 Release down x1: ") == 4 and
          r.app.stepper.dropped == d0, (st, r.app.stepper.dropped - d0))

    # KX8 turned back while a burst of 8 runs (line 367 = 1 s: it would run all 8): it stops after its current step
    old = settings(p, DYN_RUN_ON_S=1.0)
    r = dyn()
    n0, l0, a0 = len(stepped(r, "Attack")), len(r.logtext()), r.sim.band(1)["Attack"]
    r.turn(3, 3)
    r.run(0.06)
    r.turn(3, -1)
    r.run(0.6)
    settings(p, **old)
    st, log = stepped(r, "Attack", n0), r.logtext()[l0:]
    check("KX8 turned back during a burst of 8: 2 up (the one running finishes), then 1 down; '6 dropped - stopped'",
          [a for _, a in st] == ["AXIncrement"] * 2 + ["AXDecrement"] and r.sim.band(1)["Attack"] == a0 + 5 and
          "AX STEP Band 1 Attack up x2: " in log and "; 6 dropped - stopped)" in log and
          "AX STEP Band 1 Attack down x1: " in log, (st, log[-500:]))

    # KX9 a mode change (flush) while a burst of 8 runs: halted, nothing after the key; then the stepper is idle
    old = settings(p, DYN_RUN_ON_S=1.0)
    r = dyn()
    n0, l0 = len(stepped(r, "Dynamic Range")), len(r.logtext())
    r.turn(1, 3)
    r.run(0.06)
    t_k = r.clock.t
    r.key(8)
    r.run(0.6)
    settings(p, **old)
    st, log = stepped(r, "Dynamic Range", n0), r.logtext()[l0:]
    check("KX9 key 8 (back to Standard) during a burst of 8: 2 steps, none after the key; '6 dropped - stopped'; then "
          "no burst held", len(st) == 2 and all(t <= t_k for t, _ in st) and r.app.mode == "standard" and
          "; 6 dropped - stopped)" in log and r.app.stepper.burst_job is None, (st, t_k, log[-400:]))

    # KX10 the ends: a burst that moves nothing = 'at the top' (no more steps that way); one that reaches 719 partway
    r = dyn()
    b = r.sim.band(1)
    b["Threshold"] = 700
    r.run(1.2)                                # the app reads 700
    b["Threshold"] = 719                      # (moved behind its back)
    n0, l0 = len(stepped(r, "Threshold")), len(r.logtext())
    r.turn(2, 1)
    r.run(0.4)
    r.turn(2, 1)
    r.run(0.4)
    st, log = stepped(r, "Threshold", n0), r.logtext()[l0:]
    check("KX10 a burst that moved nothing: 'at the top ... no more steps that way'; the next click no AX step",
          len(st) == 1 and "Band 1 Threshold: at the top ('100 %') - that step did not move; no more steps that way" in
          log and "at the top ('100 %') - no step" in log, (st, log[-500:]))
    r = dyn()
    b = r.sim.band(1)
    b["Threshold"] = 710
    r.run(1.2)
    n0 = len(stepped(r, "Threshold"))
    r.turn(2, 3)                              # 8 steps asked: 710 -> 715 -> 719, the 3rd too late
    r.run(0.5)
    n1 = len(stepped(r, "Threshold"))
    r.turn(2, 1)
    r.run(0.4)
    check("KX10 a burst that reaches 719 partway: the value read back once (719), the next click up = no step",
          b["Threshold"] == 719 and n1 - n0 == 2 and len(stepped(r, "Threshold")) == n1,
          (b["Threshold"], n1 - n0, len(stepped(r, "Threshold")) - n1))

    # KX11 the AX thread's own path (threaded=True): do_burst on a fake clock that Pro Tools' steps move on
    def burst(n, cost=0.03, refuse_at=None, halt=False, value=360, wait=0.0):
        clock = FakeClock(100.0)
        ax = BurstAx(clock, value=value, cost=cost, refuse_at=refuse_at)
        posted = []
        st = p.AxStepper(ax, posted.append, clock, threaded=True)
        st.steps(("knob", 2), "el", "Band 1 Attack", n, 8, {"band": 1, "entry": 1, "what": "knob 3"}, burst=True)
        clock.t = round(clock.t + wait, 6)    # (the AX thread busy with another job meanwhile)
        if halt:
            st.flush()                        # (nothing running yet: the waiting job dropped, nothing halted)
            st.steps(("knob", 2), "el", "Band 1 Attack", n, 8, {"band": 1, "entry": 1, "what": "knob 3"}, burst=True)
            taken = st.take()
            taken[1]["halt"] = True
            st.finish(*taken)
        else:
            st.run_one()
        return posted[-1][2] if posted else None, ax, st
    res, ax, st = burst(8)
    check("KX11 8 steps at 30 ms each: 4 go (the 5th would start 0.12 s after the report), 4 dropped; ONE read before "
          "and ONE after; the result n 4 / asked 8 / late 4, before 360 -> after 380; busy and the burst let go",
          res["n"] == 4 and res["asked"] == 8 and res["late"] == 4 and res["before"] == 360 and res["after"] == 380 and
          len(ax.actions) == 4 and ax.reads == 2 and res["ok"] and not res["end"] and not res["halted"] and
          res["burst"] and st.idle() and st.burst_job is None and st.dropped == 4 and st.flush() == 0,
          (res, ax.actions, ax.reads))
    res, ax, st = burst(8, cost=0.01)
    check("KX11 at 10 ms a step: all 8 go, nothing dropped", res["n"] == 8 and res["late"] == 0 and
          res["after"] == 400 and st.dropped == 0, res)
    res, ax, st = burst(4, cost=0.01, wait=0.2)
    check("KX11 taken 0.2 s after its report (the thread was busy): the FIRST step still goes (a click is never lost), "
          "the other 3 dropped", res["n"] == 1 and res["late"] == 3 and len(ax.actions) == 1, res)
    res, ax, st = burst(6, cost=0.01, refuse_at=3)
    check("KX11 Pro Tools refuses the 3rd step: the burst stops there (2 done), ok False, nothing counted late",
          res["n"] == 2 and not res["ok"] and res["late"] == 0 and len(ax.actions) == 3 and res["after"] == 370 and
          not res["end"], res)
    rr = rig5(p)
    with contextlib.redirect_stdout(rr.out):  # (its log line holds "FAILED": kept out of the run's own output)
        rr.app.on_ax(dict(res, key=("knob", 2), info={"band": 1, "entry": rr.app.param_entries, "what": "knob 3"},
                          name="Band 1 Attack"), rr.clock.t)
    check("KX11 ... the log: 'AX STEP on Band 1 Attack FAILED (Pro Tools did not take it; 2 of 6 steps done)'",
          "AX STEP on Band 1 Attack FAILED (Pro Tools did not take it; 2 of 6 steps done)" in rr.logtext(),
          rr.logtext()[-300:])
    res, ax, st = burst(5, halt=True)
    check("KX11 halted before its first step (turned back / flush): no step, all 5 dropped, NOT 'at the end' (its "
          "value did not move because nothing was stepped)", res["n"] == 0 and ax.actions == [] and res["late"] == 5 and
          res["halted"] and not res["end"], res)
    res, ax, st = burst(4, value=715)
    check("KX11 at 715 up: 715 -> 719 (the fake stops at 719), not 'at the end' (it moved)", res["after"] == 719 and
          not res["end"], res)
    res, ax, st = burst(2, value=719)
    check("KX11 at 719 up: nothing moved = 'at the end' (end True)", res["n"] == 2 and res["end"], res)
    clock = FakeClock(100.0)
    st = p.AxStepper(BurstAx(clock), [].append, clock, threaded=True)
    st.steps(("knob", 0), "el", "Band 1 Dynamic Range", 8, 8, {}, burst=True)
    taken = st.take()
    left = st.steps(("knob", 0), "el", "Band 1 Dynamic Range", 3, 8, {}, burst=True)
    same = taken[1].get("halt")
    st.steps(("knob", 0), "el", "Band 1 Dynamic Range", -1, 8, {}, burst=True)
    back = taken[1].get("halt")
    st.steps(("knob", 1), "el", "Band 1 Threshold", -1, 8, {}, burst=True)
    check("KX11 while a burst runs: the same way = a waiting job (not halted); turned back = halted, the new way waits; "
          "another knob's report halts nothing", left == 3 and not same and back is True and
          st.jobs[("knob", 0)]["left"] == -1 and st.jobs[("knob", 1)]["left"] == -1, (left, same, back, dict(st.jobs)))
    st.finish(*taken, {"kind": "steps", "ok": True, "dir": 1, "before": 1, "after": 2})
    check("KX11 once the burst finished: no burst held; flush() drops the 2 waiting jobs and halts nothing",
          st.burst_job is None and st.flush() == 2, st.burst_job)
    st.steps(("knob", 0), "el", "Band 1 Dynamic Range", 8, 8, {}, burst=True)
    taken = st.take()
    n_fl = st.flush()
    check("KX11 flush() during a burst: 1 (the halted burst), its job marked halt", n_fl == 1 and
          taken[1].get("halt") is True, n_fl)

    # KX12 AudioSuite: its knobs keep line 68 (one step, no burst); its Dynamics mode bursts
    r = rig_as(p, order=("ins", "as", "edit"))
    r.axw.order = ["as", "ins", "edit"]
    r.run(2.0)
    f0 = r.sim.band(2, "AS")["freq"]
    r.turn(2, 3)
    r.run(1.0)
    check("KX12 AudioSuite Frequency: 3 quick clicks = 1 AX step (line 68 = 1), no burst", r.app.suite is not None and
          r.sim.band(2, "AS")["freq"] == f0 + 5 and r.app.counts["AX bursts"] == 0 and " x1: " not in r.logtext(),
          (r.sim.band(2, "AS")["freq"] - f0, r.app.counts["AX bursts"]))
    r.key(8)
    r.run(0.6)
    att = r.sim.band(2, "AS").get("Attack", 360)
    r.turn(3, 1)
    r.run(0.3)
    check("KX12 AudioSuite Dynamics mode: knob 3 = Attack by a burst (x1) on the AudioSuite band",
          r.app.mode == "dynamics" and r.app.counts["AX bursts"] == 1 and
          r.sim.band(2, "AS").get("Attack") == att + 5 and "AX STEP Band 2 Attack up x1: " in r.logtext(),
          (r.app.mode, r.app.counts["AX bursts"], r.sim.band(2, "AS").get("Attack")))

    # KX13 settings.txt of v0.9.26 (rev 48: v0.9.29 backs it up - no update any more): the new key titles / keys
    full = open(path, encoding="utf-8").read()
    m = ko_module(path, "kx13a")
    sp = m.settings_path()
    os.makedirs(os.path.dirname(sp), exist_ok=True)
    old26 = p.settings_template(full).replace("written by FabPL " + VERSION, "written by FabPL v0.9.26", 1).replace(
        '4: "Solo Band"', '4: "Solo"').replace('5: "Fine", 6:', '5: "Tune", 6:', 1)
    with open(sp, "w", encoding="utf-8") as f:
        f.write(old26)
    notes = m.load_settings(first=lambda: True)
    new = open(sp, encoding="utf-8").read()
    check("KX13 a v0.9.26 settings.txt (rev 48): kept as 'settings backup.txt', a fresh file - key 4 'Solo Band' (both "
          "modes), the user's key 5 'Tune' NOT carried over (the user: backwards compatibility not important)",
          m.KEY_TITLES == p.KEY_TITLES and m.KEY_TITLES[5] == "Fine" and m.KEY_TITLES_DYNAMICS == p.KEY_TITLES_DYNAMICS
          and m.KEY_ACTIONS_DYNAMICS == p.KEY_ACTIONS_DYNAMICS and p.written_by(new) == VERSION and
          '4: "Solo Band"' in new and open(os.path.join(os.path.dirname(sp), "settings backup.txt"),
                                           encoding="utf-8").read() == old26 and
          notes[0] == "Settings: %s was written by FabPL v0.9.26" % sp, notes)


MUTANTS += [
    # rev 46 (v0.9.27, session 71): Solo Band, key 3 blank in Dynamics mode, the Dynamics knobs' burst
    ("v0927 version v0.9.26", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.26"'),
    ("v0927 Dynamics key 3 On/Off again", 'KEY_ACTIONS_DYNAMICS = {1: "bands", 2: "presets", 4: "solo",',
     'KEY_ACTIONS_DYNAMICS = {1: "bands", 2: "presets", 3: "on off", 4: "solo",'),
    ("v0927 key 4 Solo (Standard)", '3: "On/Off", 4: "Solo Band", 5: "Fine"', '3: "On/Off", 4: "Solo", 5: "Fine"'),
    ("v0927 key 4 Solo (Dynamics)", '2: "Presets", 4: "Solo Band", 5: "Spectral"', '2: "Presets", 4: "Solo", 5: "Spectral"'),
    ("v0927 Solo status shown", 'KEY_NO_STATUS = ("on off", "solo") ', 'KEY_NO_STATUS = ("on off",) '),
    ("v0927 On/Off status shown", 'KEY_NO_STATUS = ("on off", "solo") ', 'KEY_NO_STATUS = ("solo",) '),
    ("v0927 no-status gate off", "                if action in KEY_NO_STATUS:", "                if False:"),
    ("v0927 Dynamics not a burst", 'info, burst=kind == "dyn")', "info, burst=False)"),
    ("v0927 AudioSuite a burst too", 'info, burst=kind == "dyn")', "info, burst=True)"),
    ("v0927 Dynamics cap = line 68", 'cap = DYN_BURST_MAX if kind == "dyn" else AX_WAITING_MAX',
     "cap = AX_WAITING_MAX"),
    ("v0927 burst cap 4", "DYN_BURST_MAX = 8 ", "DYN_BURST_MAX = 4 "),
    ("v0927 run-on 0.2", "DYN_RUN_ON_S = 0.1 ", "DYN_RUN_ON_S = 0.2 "),
    ("v0927 a burst = one step", '                job["n"] = abs(job["left"])', '                job["n"] = 1'),
    ("v0927 no run-on limit", '(b["done"] == 0 or now - job["fed"] <= DYN_RUN_ON_S))', "True)"),
    ("v0927 first step not sure", '(b["done"] == 0 or now - job["fed"] <= DYN_RUN_ON_S))',
     '(now - job["fed"] <= DYN_RUN_ON_S))'),
    ("v0927 fed 50 ms early", "                self.jobs[key].update(burst=True, fed=self.clock())",
     "                self.jobs[key].update(burst=True, fed=self.clock() - 0.05)"),
    ("v0927 halt ignored", ' and not job.get("halt") and', " and"),
    ("v0927 turn back does not halt", '                run["halt"] = True            # v0.9.27: turned back',
     "                pass            # v0.9.27: turned back"),
    ("v0927 same way halts", '(run["left"] > 0) != (steps > 0):\n                run["halt"]',
     '(run["left"] > 0) == (steps > 0):\n                run["halt"]'),
    ("v0927 flush does not halt", '            if halted:\n                self.burst_job["halt"] = True',
     "            if halted:\n                pass"),
    ("v0927 burst kept after finish", "                if self.burst_job is job:\n                    self.burst_job = None",
     "                pass"),
    ("v0927 burst job not kept", "                del self.jobs[key]\n                self.burst_job = job",
     "                del self.jobs[key]"),
    ("v0927 refused step goes on", "        return (b[\"ok\"] and b[\"done\"] < job[\"n\"]", "        return (b[\"done\"] < job[\"n\"]"),
    ("v0927 end without a step", ' "end": b["ok"] and b["done"] > 0 and b["before"]', ' "end": b["ok"] and b["before"]'),
    ("v0927 late not counted", "        with self.lock:\n            self.dropped += late\n", ""),
    ("v0927 steps counted as one", '            self.counts["AX steps"] += res.get("n", 0) if burst else 1',
     '            self.counts["AX steps"] += 1'),
    ("v0927 bursts not counted", '                self.counts["AX bursts"] += 1\n', ""),
    ("v0927 log without x n", '(" x%d" % res.get("n", 0)) if burst else ""', '""'),
    ("v0927 log reasons swapped", '"stopped" if res.get("halted") else', '"stopped" if not res.get("halted") else'),
    ("v0927 failed text without the count", '"; %d of %d steps done" % (res.get("n", 0), res.get("asked", 0)) if burst',
     '"" if burst'),
    ("v0927 bench pump: burst at once", "                self.held = (key, job, sign, t + AX_STEP_COST_S, b)",
     "                self.held = (key, job, sign, t, b)"),
    ("v0927 two reads per step", '        if b["ok"]:\n            b["done"] += 1',
     '        if b["ok"]:\n            b["done"] += 1\n            self.ax.number(b["job"]["el"])'),
    ("v0927 burst size check gone", '        problems.append("DYN_BURST_MAX (line 365) must be a whole number from 1 to 40")',
     "        pass"),
    ("v0927 run-on check gone", '        problems.append("DYN_RUN_ON_S (line 367) must be a number of seconds from 0 to 1")',
     "        pass"),
    ("v0927 no-status check gone",
     '        problems.append("KEY_NO_STATUS (line 364) must be a ( ) of key actions (%s)" % ", ".join(KEY_ACTION_NAMES))',
     "        pass"),
]


# ---- Part KY, rev 47 (v0.9.28, session 72): the TESTED-WITH note at the standalone's first start ------------------------
def unit_checks_v0928(path):
    """rev 47 (v0.9.28, session 72; the user after reading about Elgato's Stream Deck 8.0: "Add a very short disclaimer
    to the first time the app runs that the app only has been tested with the elgato app I have. Maybe the firmware or
    driver is updated on the SD+ with the new app" - the user's Elgato app = 7.6.1): new lines 370-372 (TESTED_WITH_TITLE,
    TESTED_WITH; not in settings.txt); load_settings with NO settings.txt (= the standalone's first start) calls
    tested_with_dialog() once (one OK) and logs it; a file that is there, a Reset to defaults or the alias build never;
    About carries the same text. KY10 / KY11 (the real main()) sit in e2e_checks_v0917."""
    p = load(path, "ky", "shipped")
    lines = open(path, encoding="utf-8").read().split("\n")
    # KY1 the lines: new after line 368, the settings lines in place, not in settings.txt
    check("KY1 new lines 370-372 after the v0.9.27 block (no settings line moved: 37 / 58 / 68 / 364 / 367 in place); "
          "the title names the Elgato app 7.6.1; the text says firmware + 'may then not work as tested'; not in "
          "settings.txt", lines[368].startswith("# ---- v0.9.28 (session 72") and
          lines[369].startswith('TESTED_WITH_TITLE = "tested with Elgato Stream Deck 7.6.1" ') and
          lines[370].startswith("TESTED_WITH = (") and lines[36].startswith("KEY_TITLES = {1: ") and
          lines[57].startswith("KEY_ACTIONS_DYNAMICS = {") and lines[67].startswith("AX_WAITING_MAX = 1 ") and
          lines[363].startswith("KEY_NO_STATUS = ") and lines[366].startswith("DYN_RUN_ON_S = 0.1 ") and
          p.TESTED_WITH == ("FabPL has only been tested with a Stream Deck + updated by the Elgato Stream Deck app "
                            "7.6.1 or older. A newer Elgato app may update the Stream Deck +'s firmware, and FabPL may "
                            "then not work as tested.") and
          "TESTED_WITH" not in p.settings_names() and "TESTED_WITH_TITLE" not in p.settings_names() and
          "TESTED_WITH" not in p.settings_text(), lines[368:372])
    # KY2 the alert (the fake AppKit): the heading, the text, one OK; True
    gw = GuiWorld(answers=[1000])
    got = with_appkit(gw, p.tested_with_dialog)
    al = gw.alerts[0] if gw.alerts else {}
    check("KY2 the note: 'Fabulous Plus Link: tested with Elgato Stream Deck 7.6.1', TESTED_WITH, one OK button, in "
          "front (activated, no Dock icon); True = shown", got is True and len(gw.alerts) == 1 and
          al.get("title") == "Fabulous Plus Link: tested with Elgato Stream Deck 7.6.1" and
          al.get("text") == p.TESTED_WITH and al.get("buttons") == ["OK"] and gw.activated >= 1 and gw.policy == 1,
          (got, al))
    check("KY3 no AppKit (the bench blocks it): False, nothing thrown", p.tested_with_dialog() is False)

    # KY4-KY8 load_settings: the first start only
    def counter():
        calls = []
        return calls, (lambda: calls.append(1) or True)
    m = ko_module(path, "ky4")
    sp = m.settings_path()
    calls, first = counter()
    notes = m.load_settings(first=first)        # rev 48: v0.9.29 - no dialog, no rc
    shown = "First start of %s: the tested-with note shown - %s" % (VERSION, m.TESTED_WITH)
    check("KY4 no settings.txt (the first start): written, the note shown ONCE, the log says so with its text; start",
          os.path.isfile(sp) and calls == [1] and len(notes) == 2 and notes[1] == shown, (calls, notes))
    calls2, first2 = counter()
    notes = m.load_settings(first=first2)
    check("KY5 the next start (settings.txt there): no note, nothing about it in the log", calls2 == [] and
          not [n for n in notes if n.startswith("First start")], (calls2, notes))
    with open(sp, "w", encoding="utf-8") as f:
        f.write(m.settings_text().replace("\nBRIGHTNESS = 60 ", "\nBRIGHTNESS = 600 "))
    calls3, first3 = counter()
    notes = m.load_settings(first=first3)
    check("KY6 a bad line (rev 48: backed up, a fresh settings.txt) is NOT a first start - no note",
          calls3 == [] and not [n for n in notes if n.startswith("First start")] and
          any(n.startswith("Settings: kept as \"settings backup.txt\"") for n in notes), (calls3, notes))
    m = ko_module(path, "ky7")
    notes = m.load_settings(first=lambda: False)
    check("KY7 the note could not be shown (no alert): FabPL still starts, the log says so and carries the text",
          notes[-1] == "First start of %s: the tested-with note could not be shown - %s" % (VERSION, m.TESTED_WITH),
          notes)
    m = ko_module(path, "ky8")
    m.write_settings = lambda p_: "PermissionError: denied"     # settings.txt cannot be written (the folder missing)
    calls4, first4 = counter()
    notes = m.load_settings(first=first4)
    check("KY8 settings.txt cannot be written: still the first start - the note shown, the shipped values, start",
          calls4 == [1] and "could not be written" in notes[0] and notes[1] == shown, (calls4, notes))
    # KY9 About
    m = ko_module(path, "ky9")
    body = m.about_text()
    check("KY9 About: the tested-with note on its own line right after the 'not affiliated' sentence, before 'Your "
          "settings'", ("their names only say what FabPL works with.\n" + m.TESTED_WITH + "\n\nYour settings: ") in body,
          body[:700])


MUTANTS += [
    # rev 47 (v0.9.28, session 72): the tested-with note at the standalone's first start
    ("v0928 version v0.9.27", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.27"'),
    ("v0928 title old app", 'TESTED_WITH_TITLE = "tested with Elgato Stream Deck 7.6.1"',
     'TESTED_WITH_TITLE = "tested with Elgato Stream Deck 7.6"'),
    ("v0928 text without firmware", "update the Stream Deck +'s firmware, and", "update the Stream Deck +, and"),
    ("v0928 never shown", "    shown = (first or tested_with_dialog)()", "    shown = False"),   # rev 48: re-aimed
    ("v0928 fake ignored", "    shown = (first or tested_with_dialog)()", "    shown = tested_with_dialog()"),
    ("v0928 log without the text", '"the tested-with note could not be shown", TESTED_WITH)',
     '"the tested-with note could not be shown", "")'),
    ("v0928 log says shown always", '"the tested-with note shown" if shown else',
     '"the tested-with note shown" if True else'),
    ("v0928 no log line", "        return notes + [first_start_note(first)]",
     "        first_start_note(first)\n        return notes"),
    ("v0928 shown at every start", "            if not problems:\n                use_help_texts()",
     "            if not problems:\n                (first or tested_with_dialog)()\n                use_help_texts()"),
    ("v0928 dialog wrong heading", '        a.setMessageText_("%s: %s" % (APP_NAME, TESTED_WITH_TITLE))',
     '        a.setMessageText_(TESTED_WITH_TITLE)'),
    ("v0928 dialog no text", "        a.setInformativeText_(TESTED_WITH)", "        pass"),
    ("v0928 dialog two buttons", '        a.setInformativeText_(TESTED_WITH)\n        a.addButtonWithTitle_("OK")\n',
     '        a.setInformativeText_(TESTED_WITH)\n        a.addButtonWithTitle_("OK")\n'
     '        a.addButtonWithTitle_("Cancel")\n'),
    ("v0928 dialog not shown", '        a.setInformativeText_(TESTED_WITH)\n        a.addButtonWithTitle_("OK")\n'
     "        nsapp.activateIgnoringOtherApps_(True)\n        a.runModal()\n",
     '        a.setInformativeText_(TESTED_WITH)\n        a.addButtonWithTitle_("OK")\n'
     "        nsapp.activateIgnoringOtherApps_(True)\n"),
    ("v0928 dialog not in front", '        a.setInformativeText_(TESTED_WITH)\n        a.addButtonWithTitle_("OK")\n'
     "        nsapp.activateIgnoringOtherApps_(True)\n",
     '        a.setInformativeText_(TESTED_WITH)\n        a.addButtonWithTitle_("OK")\n'),
    ("v0928 dialog failure = shown", '        a.setInformativeText_(TESTED_WITH)\n        a.addButtonWithTitle_("OK")\n'
     "        nsapp.activateIgnoringOtherApps_(True)\n        a.runModal()\n        return True\n    except Exception:\n"
     "        return False",
     '        a.setInformativeText_(TESTED_WITH)\n        a.addButtonWithTitle_("OK")\n'
     "        nsapp.activateIgnoringOtherApps_(True)\n        a.runModal()\n        return True\n    except Exception:\n"
     "        return True"),
    ("v0928 About without the note", '"logs": os.path.expanduser(LOGS_DIR), "tested": TESTED_WITH}',
     '"logs": os.path.expanduser(LOGS_DIR), "tested": ""}'),
]


# ---- Part KZ, rev 48 (v0.9.29, session 72): SETTINGS BACKUP - no question about settings.txt at start -----------------
def unit_checks_v0929(path):
    """rev 48 (v0.9.29, session 72; the user: "I want the app to take a backup of the old settings file without asking
    and drop the question during the initil start about updating the file. Do a backup, and leave it at that. Only 1
    generation of backups of the file. No questions about the settings file for the user during starting the app. And
    backwards compability to the settings file is also not important."): line 309 SETTINGS_BACKUP (+ its comment line
    310), lines 320-329 a comment where v0.9.22's SETTINGS_SHIPPED / _BEFORE stood (no line moved); the settings head;
    the dialog and the update code gone; a file of another version (or none in its head) / a bad line / a file that
    cannot be read = kept as "settings backup.txt" (ONE copy), a fresh file, the shipped values; the tested-with note at
    another version's file (this version's first start); a backup or a fresh file that fails. KZ10 (the real main())
    sits in e2e_checks_v0917. KZ11-KZ12 = LONG TRACK NAMES (the colleague's log, session 72: Pro Tools shortened
    a name like "DEMO_AB_v01_Testmix_2ch_260102_Stereo Mix" to "DEMO_AB_01_T_2_26" on the HUI display, so FabPL took the window
    for another track's): same_track() + a rig with the console on the short name and the window on the long one."""
    src = open(path, encoding="utf-8").read()
    lines = src.split("\n")
    p = load(path, "kz", "shipped")
    # KZ1 the lines
    check("KZ1 line 309 SETTINGS_BACKUP = 'settings backup.txt' (+ a comment line 310); lines 320-329 the v0.9.29 comment "
          "(no line moved: 33 / 99 / 296 / 301 / 319 / 330 / 364 / 367 / 370 in place); not in settings.txt",
          lines[308].startswith('SETTINGS_BACKUP = "settings backup.txt" ') and lines[309].startswith("#   ") and
          lines[319].startswith("# v0.9.29 (session 72") and all(x.startswith("#") for x in lines[319:329]) and
          lines[32].startswith("SWIPE_IN_FROM_RIGHT = ") and lines[98] == 'VERSION = "%s"' % VERSION and
          lines[295].startswith("WINDOW_HIDE_AFTER_S = 30 ") and lines[300].startswith("EVENT_NAMES = ") and
          lines[318].startswith("NOTCH_GAIN = ") and lines[329].startswith("HIDE_TAKES_TURNS = True ") and
          lines[363].startswith("KEY_NO_STATUS = ") and lines[366].startswith("DYN_RUN_ON_S = 0.1 ") and
          lines[369].startswith("TESTED_WITH_TITLE = ") and p.SETTINGS_BACKUP == "settings backup.txt" and
          "SETTINGS_BACKUP" not in p.settings_names() and p.settings_problems() == [], lines[308:310] + lines[319:320])
    # KZ2 the head of settings.txt: the backup named from SETTINGS_BACKUP, no question
    head = p.settings_template(src).split("\nSWIPE_IN_FROM_RIGHT")[0]
    q = load(path, "kz2", "shipped")
    q.SETTINGS_BACKUP = "my backup.txt"
    check("KZ2 the head: a bad line or another version's file = kept as \"settings backup.txt\" (its name from line "
          "309), a fresh one, the shipped values, it asks nothing; copy changes over by hand; no Reset / Edit / update",
          '# "settings backup.txt" (one copy - an older backup is replaced), writes a fresh one and uses the shipped '
          'values; it\n# asks nothing (the log says it).' in head and "or a file another FabPL version wrote" in head and
          'copy your changes over from "settings backup.txt"' in head and
          '"my backup.txt" (one copy' in q.settings_template(src) and "Reset to defaults" not in head and
          "updates this file by itself" not in head, head[-700:])
    # KZ3 the old code gone
    gone = [n for n in ("settings_dialog", "reset_settings", "old_name", "settings_update", "settings_with",
                        "literal_values", "write_shipped", "SETTINGS_SHIPPED", "SETTINGS_SHIPPED_BEFORE", "SETTINGS_OLD",
                        "SETTINGS_SHOW_MAX", "SETTINGS_CHOICE_TEXT", "SHIPPED_HEAD") if hasattr(p, n)]
    m = ko_module(path, "kz3")
    why = m.write_settings(m.settings_path())
    check("KZ3 the settings dialog, v0.9.17's Reset and v0.9.22's update are gone; a fresh settings.txt is the only file "
          "written (no hidden '.settings shipped.txt')", gone == [] and why is None and
          os.listdir(os.path.dirname(m.settings_path())) == ["settings.txt"],
          (gone, os.listdir(os.path.dirname(m.settings_path()))))

    def counter():
        calls = []
        return calls, (lambda: calls.append(1) or True)

    def put(m, text, binary=False):
        sp = m.settings_path()
        os.makedirs(os.path.dirname(sp), exist_ok=True)
        with open(sp, "wb" if binary else "w", **({} if binary else {"encoding": "utf-8"})) as f:
            f.write(text)
        return sp, os.path.join(os.path.dirname(sp), "settings backup.txt")
    fresh = p.settings_template(src)
    kept = ("Settings: kept as \"settings backup.txt\" (the only backup - an older one is replaced); a fresh settings.txt "
            "written; FabPL starts with the shipped values")
    shown = "First start of %s: the tested-with note shown - %s" % (VERSION, p.TESTED_WITH)
    # KZ4 another version's file
    m = ko_module(path, "kz4")
    old = fresh.replace("written by FabPL " + VERSION, "written by FabPL v0.9.27", 1).replace(
        "\nBRIGHTNESS = 60 ", "\nBRIGHTNESS = 80 ")
    sp, bk = put(m, old)
    calls, first = counter()
    notes = m.load_settings(first=first)
    check("KZ4 a v0.9.27 settings.txt (BRIGHTNESS 80, no problem in it): kept as 'settings backup.txt' as it was, a fresh "
          "settings.txt, the shipped 60 used (nothing carried over), the tested-with note (this version's first start); "
          "said", notes == ["Settings: %s was written by FabPL v0.9.27" % sp, kept, shown] and calls == [1] and
          m.BRIGHTNESS == 60 and open(bk, encoding="utf-8").read() == old and open(sp, encoding="utf-8").read() == fresh,
          (notes, calls, m.BRIGHTNESS))
    calls2, first2 = counter()
    notes2 = m.load_settings(first=first2)
    check("KZ4 the next start (this version's fresh file): read, no backup again, no note", calls2 == [] and
          notes2 == ["Settings: %s read - every value as shipped" % sp] and open(bk, encoding="utf-8").read() == old,
          notes2)
    # KZ5 a file with no version in its head (an older FabPL, or one written by hand)
    m = ko_module(path, "kz5")
    sp, bk = put(m, "BRIGHTNESS = 75\n")
    calls, first = counter()
    notes = m.load_settings(first=first)
    check("KZ5 no head ('an older FabPL'): backed up, a fresh file, the shipped 60, the note", notes == [
        "Settings: %s was written by an older FabPL" % sp, kept, shown] and calls == [1] and m.BRIGHTNESS == 60 and
          open(bk, encoding="utf-8").read() == "BRIGHTNESS = 75\n" and p.written_by(open(sp, encoding="utf-8").read())
          == VERSION, notes)
    # KZ6 ONE backup: an older backup replaced; an older FabPL's own files left as they are
    m = ko_module(path, "kz6")
    sp, bk = put(m, fresh.replace("\nBRIGHTNESS = 60 ", "\nBRIGHTNESS = 600 "))
    d = os.path.dirname(sp)
    for name, body in (("settings backup.txt", "an older backup\n"), ("settings old 2026-12-19 10.00.00.txt", "old\n"),
                       (".settings shipped.txt", "copy\n")):
        with open(os.path.join(d, name), "w", encoding="utf-8") as f:
            f.write(body)
    notes = m.load_settings(first=lambda: True)
    check("KZ6 a bad line with a backup there: the backup replaced (ONE copy = this bad file), a fresh settings.txt; an "
          "older FabPL's 'settings old ...' and '.settings shipped.txt' untouched (FabPL deletes nothing)",
          sorted(os.listdir(d)) == [".settings shipped.txt", "settings backup.txt",
                                    "settings old 2026-12-19 10.00.00.txt", "settings.txt"] and
          "BRIGHTNESS = 600 " in open(bk, encoding="utf-8").read() and open(sp, encoding="utf-8").read() == fresh and
          open(os.path.join(d, "settings old 2026-12-19 10.00.00.txt"), encoding="utf-8").read() == "old\n" and
          open(os.path.join(d, ".settings shipped.txt"), encoding="utf-8").read() == "copy\n" and notes[-1] == kept,
          (sorted(os.listdir(d)), notes[-1:]))
    # KZ7 the backup fails: settings.txt left as it is, the shipped values used, said (the note still at a new version)
    m = ko_module(path, "kz7")
    sp, bk = put(m, old)

    def no_replace(a, b):
        raise OSError("read-only")
    m.os = OsProxy(replace=no_replace)
    calls, first = counter()
    notes = m.load_settings(first=first)
    m.os = os
    check("KZ7 the backup fails (read-only): settings.txt left as it is (never written over without a backup), no "
          "backup, the shipped 60 used, said; the note still shown", notes == [
              "Settings: %s was written by FabPL v0.9.27" % sp, "Settings: it could not be kept as \"settings backup.txt\" "
              "(OSError: read-only) - left as it is; FabPL starts with the shipped values", shown] and calls == [1] and
          open(sp, encoding="utf-8").read() == old and not os.path.exists(bk) and m.BRIGHTNESS == 60, notes)
    # KZ8 backed up, but the fresh file cannot be written
    m = ko_module(path, "kz8")
    sp, bk = put(m, fresh.replace("\nBRIGHTNESS = 60 ", "\nBRIGHTNESS = 600 "))
    m.write_settings = lambda p_: "PermissionError: denied"
    notes = m.load_settings(first=lambda: True)
    check("KZ8 backed up but no fresh file (denied): said, the shipped values used", notes[-1] ==
          "Settings: kept as \"settings backup.txt\" (the only backup - an older one is replaced); a fresh one could not "
          "be written (PermissionError: denied); FabPL starts with the shipped values" and os.path.isfile(bk) and
          not os.path.exists(sp) and m.BRIGHTNESS == 60, notes[-1:])
    # KZ9 backup_settings itself: beside settings.txt, one copy, a fresh file
    m = ko_module(path, "kz9")
    sp, bk = put(m, "first\n")
    r1 = m.backup_settings(sp)
    b1 = open(bk, encoding="utf-8").read()
    with open(sp, "w", encoding="utf-8") as f:
        f.write("second\n")
    r2 = m.backup_settings(sp)
    check("KZ9 backup_settings: (None, None) = backed up + a fresh file; a second backup replaces the first (one copy, "
          "beside settings.txt)", r1 == (None, None) == r2 and b1 == "first\n" and
          open(bk, encoding="utf-8").read() == "second\n" and open(sp, encoding="utf-8").read() == m.settings_text() and
          sorted(os.listdir(os.path.dirname(sp))) == ["settings backup.txt", "settings.txt"], (r1, r2, b1))

    # KZ11 v0.9.29 LONG TRACK NAMES (the colleague's log, session 72): Pro Tools shortens a long name on the HUI display
    long_name, hui_name = "DEMO_AB_v01_Testmix_2ch_260102_Stereo Mix", "DEMO_AB_01_T_2_26"
    pairs = ((long_name, hui_name, True), ("Lead Vox", "LdVx", True), ("16 Trumpet L", "16TL", True),
             ("TR 1", "TR 10", True), ("Dia 1", "dia1", True),                  # cut short / case + spaces: as before
             ("Dia 2 Rev", "VO01", False), ("TR 2", "TR 1", False), ("Fullmix", "DEMO_AB", False),
             ("DEMO_AB_v01_Testmix", "EMO_AB", False),                          # not the first character
             (long_name, "DEMO_AB_10_T", False),                                # the order differs
             ("Demo ab tempo", "DMO", False),                                   # Pro Tools keeps the case
             ("", "x", False), ("x", None, False))
    got = [(a, b, p.same_track(a, b), p.same_track(b, a)) for a, b, want in pairs]
    check("KZ11 same_track (rev 48): a name Pro Tools shortened (characters dropped; order, case and the first character "
          "kept) matches its track, both ways; another track does not; equal / cut-short names as before",
          all(x == y == w[2] for (a, b, x, y), w in zip(got, pairs)),
          [g for g, w in zip(got, pairs) if not g[2] == g[3] == w[2]])
    # KZ12 ... through the app: the console on the shortened name, the only window on the long one = AX works
    q = load(path, "kz12")
    r = Rig(q, ax={"windows": ((long_name, "a"),)}, front=(hui_name, "FabFilter Pro-Q 4", 1))
    for tr in (long_name, hui_name):
        for band in range(1, 25):
            r.sim.band(band, tr)["used"] = band in (1, 3)
    r.ready(2.0)
    r.key(2)
    r.ready(2.0)
    check("KZ12 the console on 'DEMO_AB_01_T_2_26', the only Pro-Q 4 window on the long name: AX reads it (no 'the only "
          "Pro-Q 4 window is on ...', no v0) - the next band skips unused band 2 (1 -> 3)",
          "the only Pro-Q 4 window is on" not in r.logtext() and "as in v0" not in r.logtext() and
          "window of %s, insert a" % long_name in r.logtext() and r.sim.page == 5, (r.sim.page, r.logtext()[-500:]))

    # KZ13 rev 49 (v0.9.30 TRACK SWITCH, the colleague's second log): Synk 1's window (its name from the Insert screen),
    # then Reference Audio's (stereo, "=2") - Pro Tools stays in Parameter mode, no Insert screen, no new name. v0.9.29
    # compared the old name "Synk 1" with the new window = all bands (v0). Now: the new window is read.
    # KZ13b the same with the same header (Dia 2 -> Dia 4, both "FabFilter Pro-Q 4 (Ins 1)": the user's log of 18 Dec)
    for tag, new, plugin in (("KZ13", "Reference Audio", "FabFilter Pro-Q 4=2"), ("KZ13b", "Dia 4", "FabFilter Pro-Q 4")):
        old = "Synk 1" if tag == "KZ13" else "Dia 2"
        q = load(path, tag.lower())
        r = Rig(q, ax={"windows": ((old, "a"),)}, front=(old, "FabFilter Pro-Q 4", 1))
        for tr, used in ((old, (1, 2)), (new, (1, 4))):
            for band in range(1, 25):
                r.sim.band(band, tr)["used"] = band in used
        r.ready(2.0)
        found_old = "window of %s, insert a" % old in r.logtext()
        r.axw.windows = [(new, "a")]
        r.axw.reopen()
        r.sim.switch_in_param(new, plugin, 1)
        r.run(0.5)
        r.ready(2.0)
        r.key(2)
        r.ready(2.0)
        check("%s %s's window (the Insert screen's name), then %s's (%s) with no Insert screen: AX reads the new one "
              "(no 'the only Pro-Q 4 window is on', no v0) - the next band skips its unused 2 and 3 (1 -> 4)" % (
                  tag, old, new, plugin), found_old and "the only Pro-Q 4 window is on" not in r.logtext() and
              "as in v0" not in r.logtext() and "window of %s, insert a" % new in r.logtext() and r.sim.page == 7,
              (found_old, r.sim.page, r.logtext()[-600:]))
        # KZ14 the console's track is now the found window's (the FabPL window's line names it)
        check("%s the console's track = the found window's (%s), no Insert-screen name waiting" % (
            tag.replace("KZ13", "KZ14"), new), r.app.hui_track == new and r.app.hui_track_fresh is False,
            (r.app.hui_track, r.app.hui_track_fresh))
    # KZ15 a NEW Insert screen counts again: the console on TR 2 (Insert screen), the only window still Dia 4's = refused
    r.sim.switch_window("TR 2")
    r.run(0.5)
    r.ready(2.0)
    r.key(2)
    r.ready(2.0)
    check("KZ15 a new Insert screen's name is checked again: the console on TR 2, the only window Dia 4's -> refused (v0)",
          "the only Pro-Q 4 window is on Dia 4 insert a, the console on TR 2 insert a" in r.logtext(),
          r.logtext()[-500:])

    # KZ16 rev 49 (the user after TEST 93: "I want the band picker to refresh as well, like the knob settings do when I
    # switch to another Q4"): the Bands picker open on Synk 1 (bands 1, 2), then Reference Audio's window (bands 1, 4)
    # in Parameter mode = the picker is made again from the new window; a pick goes by the new list
    # KZ16b the same with the same header (Dia 2 -> Dia 4); KZ17 the Presets picker's target bands follow too
    for tag, new, plugin, kind in (("KZ16", "Reference Audio", "FabFilter Pro-Q 4=2", "bands"),
                                   ("KZ16b", "Dia 4", "FabFilter Pro-Q 4", "bands"),
                                   ("KZ17", "Reference Audio", "FabFilter Pro-Q 4=2", "presets")):
        old = "Dia 2" if tag == "KZ16b" else "Synk 1"
        q = load(path, tag.lower())
        r = Rig(q, ax={"windows": ((old, "a"),)}, front=(old, "FabFilter Pro-Q 4", 1))
        for tr, used in ((old, (1, 2)), (new, (1, 4))):
            for band in range(1, 25):
                r.sim.band(band, tr)["used"] = band in used
        r.ready(2.0)
        with contextlib.redirect_stdout(r.out):
            (r.app.presets_open if kind == "presets" else r.app.picker_open)(r.clock.t)
        r.run(2.0)
        before = dict(r.app.picker or {})
        quiet = "picker again" not in r.logtext()
        r.axw.windows = [(new, "a")]
        r.axw.reopen()
        r.sim.switch_in_param(new, plugin, 1)
        r.run(2.0)
        p2 = r.app.picker or {}
        again = r.logtext().count("picker again (another Pro-Q 4 window: %s, insert a)" % new)
        if kind == "presets":
            check("KZ17 the Presets picker open on Synk 1 (Low Cut 80 -> band 3), then Reference Audio's window: made "
                  "again once - Low Cut 80 -> band 2 (its lowest unused band now), still the Presets picker",
                  quiet and before.get("to", [None])[0] == 3 and p2.get("kind") == "presets" and
                  p2.get("to", [None])[0] == 2 and again == 1, (quiet, before.get("to"), p2.get("to"), again,
                                                                r.logtext()[-600:]))
            continue
        check("%s the Bands picker open on %s (in use 1, 2; not made again while the window stays), then %s's window "
              "(%s) in Parameter mode: made again once from it - in use 1, 4" % (tag, old, new, plugin),
              quiet and before.get("used") == {1, 2} and p2.get("used") == {1, 4} and again == 1,
              (quiet, before.get("used"), p2.get("used"), again, r.logtext()[-600:]))
        with contextlib.redirect_stdout(r.out):
            r.app.picker_slot(3, "key 4", r.clock.t)
        r.ready(2.0)
        check("%s key 4 = band 4 (in use on %s): the knobs go there (page 7), nothing added" % (
            tag.replace("KZ16", "KZ16c"), new), r.sim.page == 7 and r.app.picker is None and
              "NEW BAND" not in r.logtext(), (r.sim.page, r.logtext()[-400:]))


MUTANTS += [
    # rev 48 (v0.9.29, session 72): settings.txt backed up (one copy), no question at start
    ("v0929 version v0.9.28", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.28"'),
    ("v0929 backup name dated", 'SETTINGS_BACKUP = "settings backup.txt"', 'SETTINGS_BACKUP = "settings backup 1.txt"'),
    ("v0929 head without the backup", '    out = [SETTINGS_HEAD % {"version": VERSION, "backup": SETTINGS_BACKUP}]',
     '    out = [SETTINGS_HEAD % {"version": VERSION, "backup": "settings old.txt"}]'),
    ("v0929 head says it asks", "values; it\n# asks nothing (the log says it).", "values; it\n# asks you first."),
    ("v0929 never backed up", "        os.replace(path, backup)", "        pass"),
    ("v0929 backup deletes", "        os.replace(path, backup)", "        os.remove(path)"),
    ("v0929 more than one backup",
     "    backup = os.path.join(os.path.dirname(path), SETTINGS_BACKUP)",
     "    backup = os.path.join(os.path.dirname(path), SETTINGS_BACKUP)\n"
     "    backup = backup if not os.path.exists(backup) else backup + \" 2.txt\""),
    ("v0929 no fresh file after the backup", "    return None, write_settings(path)", "    return None, None"),
    ("v0929 a failed backup written over",
     '        return "%s: %s" % (type(exc).__name__, exc), None',
     '        os.remove(path)\n        return "%s: %s" % (type(exc).__name__, exc), write_settings(path)'),
    ("v0929 another version used", "        if was != VERSION:                       # v0.9.29",
     "        if False:                       # v0.9.29"),
    ("v0929 another version's values kept", "            new_version = True\n",
     "            new_version = True\n            settings_check(text)\n"),
    ("v0929 no note at a new version", "    if new_version:\n        notes.append(first_start_note(first))",
     "    if False:\n        notes.append(first_start_note(first))"),
    ("v0929 note at a bad line too", "    if new_version:\n        notes.append(first_start_note(first))",
     "    if True:\n        notes.append(first_start_note(first))"),
    ("v0929 old version not named", '"FabPL " + was if was else "an older FabPL"', '"an older FabPL"'),
    ("v0929 backup not said", '        notes.append("Settings: kept as \\"%s\\" (the only backup',
     '        (lambda *a: None)("Settings: kept as \\"%s\\" (the only backup'),
    ("v0929 failed backup said as done", "    if failed:\n        notes.append(", "    if False:\n        notes.append("),
    ("v0929 fresh failure not said", '"a fresh settings.txt written" if why is None else',
     '"a fresh settings.txt written" if True else'),
    ("v0929 unreadable file not said",
     '        notes.append("Settings: %s cannot be read (%s: %s)" % (path, type(exc).__name__, exc))', "        pass"),
    ("v0929 bad lines not said", '            notes += ["  " + x for x in texts]', "            pass"),
    ("v0929 main stops on settings", "        notes = load_settings()          # v0.9.29",
     "        notes = load_settings()\n        if len(notes) > 1:\n            return 2          # v0.9.29"),
    # long track names (the colleague's log)
    ("v0929 shortened names not matched", "    return short[0] == full[0] and in_order(short, full)", "    return False"),
    ("v0929 first character ignored", "    return short[0] == full[0] and in_order(short, full)",
     "    return in_order(short, full)"),
    ("v0929 order ignored", "    return all(c in rest for c in short)", "    return all(c in full for c in short)"),
    ("v0929 case ignored", "    short, full = (a, b) if len(a) < len(b) else (b, a)",
     "    short, full = (la, lb) if len(a) < len(b) else (lb, la)"),
    ("v0929 shorter picked wrong", "    short, full = (a, b) if len(a) < len(b) else (b, a)",
     "    short, full = (b, a) if len(a) < len(b) else (a, b)"),
]

MUTANTS += [
    # rev 49 (v0.9.30, session 72): TRACK SWITCH - the Insert screen's name counts for the first window found after it
    ("v0930 version v0.9.29", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.29"'),
    ("v0930 old name always compared", "c = self.ax.find(self.hui_track if self.hui_track_fresh else None, ins)",
     "c = self.ax.find(self.hui_track, ins)"),
    ("v0930 Insert-screen name never used", "self.hui_track, self.hui_track_fresh = m.group(1), True",
     "self.hui_track, self.hui_track_fresh = m.group(1), False"),
    ("v0930 name not used up", '            self.hui_track = c["track"]\n        self.hui_track_fresh = False',
     '            self.hui_track = c["track"]'),
    ("v0930 found track not taken", '        if c["track"]:\n            self.hui_track = c["track"]',
     '        if c["track"]:\n            pass'),
    # the pickers follow another Pro-Q 4 window (the user after TEST 93)
    ("v0930 picker never follows", "        self.picker_follow(t)                    # v0.9.30", "        pass  # v0.9.30"),
    ("v0930 picker made again for the same window",
     '        if c is None or c is old or (old is not None and (c["track"], c["letter"]) == (old["track"], old["letter"])):',
     "        if c is None:"),
    ("v0930 picker made again without the new bands",
     "        vals = self.ax_bands(t)\n        if p.get(\"kind\") == \"presets\":",
     "        vals = None\n        if p.get(\"kind\") == \"presets\":"),
    ("v0930 presets picker made as the bands picker", "            self.presets_make(vals, t, again)",
     "            self.picker_make(vals, t, again)"),
]

MUTANTS += [
    # rev 50 (v0.9.31, session 73): NUMPAD DIGITS - a preset's Hz typed on the numpad's keys
    ("v0931 version v0.9.30", 'VERSION = "v0.9.31"', 'VERSION = "v0.9.30"'),
    ("v0931 0 from the top row", '{"0": 0x52,', '{"0": 0x1D,'),
    ("v0931 8 from the top row", '"8": 0x5B,', '"8": 0x1C,'),
    ("v0931 8 = 0x5A (no digit)", '"8": 0x5B,', '"8": 0x5A,'),
]


def no_open_popen(args, *a, **kw):
    """rev 36 (session 62: a check once opened a real TextEdit window per run): the macOS 'open' program is never
    started from the bench - a check that reaches it unfaked gets an OSError instead (and fails by name)."""
    if isinstance(args, (list, tuple)) and args and os.path.basename(str(args[0])) == "open":
        raise OSError("bench: the real 'open' is blocked (it would open a window on the Mac)")
    return REAL_POPEN(args, *a, **kw)


def block_open():
    """rev 36: put the guard in place of subprocess.Popen (the app's module uses the same subprocess module)."""
    subprocess.Popen = no_open_popen


def run_all(path):
    block_mac_frameworks()
    block_open()
    try:
        check("B0 macOS frameworks blocked (no real menu bar icon, AX or Quartz from the bench)",
              blocked_imports() == list(MAC_FRAMEWORKS), blocked_imports())
        probe_dir = tempfile.mkdtemp(prefix="fabq4_b_")
        check("B1 temp folders land in tmp/ beside the bench (never /var/folders)",
              tempfile.gettempdir() == BENCH_TMP and os.path.dirname(probe_dir) == BENCH_TMP
              and os.environ.get("TMPDIR") == BENCH_TMP + os.sep, (tempfile.gettempdir(), probe_dir))
        blocked = False
        if subprocess.Popen is no_open_popen:          # (only then tried: a missing guard must never reach 'open')
            try:
                no_open_popen(["open", "-e", os.path.join(probe_dir, "x.txt")])
            except OSError:
                blocked = True
        check("B2 rev 36: the real 'open' is blocked (no TextEdit window from the bench)", blocked)
        if not blocked:
            raise Stop("B2")
        unit_checks_v07(path)
        unit_checks(path)
        unit_checks_v01(path)
        unit_checks_v04(path)
        unit_checks_v09(path)                 # rev 19: right after part U v0.4 (its broken copies fail fast)
        unit_checks_v092(path)                # rev 21: the wake pair
        unit_checks_v093(path)                # rev 22: the read Display Range
        unit_checks_v094(path)                # rev 23: the Range key + the Fine banner
        unit_checks_v095(path)                # rev 24: the quick stop (line 68 = 1)
        unit_checks_v096(path)                # rev 25: deep cuts (lines 258-260)
        unit_checks_v097(path)                # rev 26: key 1 adds band 1, the calm look, the picker's colours
        unit_checks_v098(path)                # rev 27: Pro Tools' own states calm; PICK_TEXT
        unit_checks_v099(path)                # rev 28: every NOT READY state calm (CALM); the port name; fabpl* names
        unit_checks_v0910(path)               # rev 29: the HUI setup guides + quit texts (SoundFlow may run beside)
        unit_checks_v0911(path)               # rev 30: the wide guide (lines 288-289) + the Quit question in link mode
        unit_checks_v0912(path)               # rev 31: FabPL.app - start the link, the third Quit button, dialogs
        unit_checks_v0913(path)               # rev 32: FabPL.app asks macOS for Accessibility; no dialog hint
        unit_checks_v0914(path)               # rev 33: the band strip, key 8, QUIT_BOTH, the log text fixes
        unit_checks_v0915(path)               # rev 34: bands 1-8 darker on the strip (line 294)
        unit_checks_v0916(path)               # rev 35: AX asked again while off (line 295); the stale-entry hint
        e2e_checks_v0916(path)                # rev 35: ... in a real run (real threads)
        unit_checks_v0917(path)               # rev 36: the standalone FabPL.app - places, settings.txt, Settings / About
        e2e_checks_v0917(path)                # rev 36: ... the real main() as the standalone; one link only
        unit_checks_v0918(path)               # rev 37: the dev build's own name in the Accessibility texts
        unit_checks_v0921(path)               # rev 40: Band Picker key 1 (strip colour), key 2 blank, key 8, swipes
        unit_checks_v0922(path)               # rev 41: hide timer, Notch Fine, DeckKeeper, settings.txt update
        unit_checks_v0923(path)               # rev 42: the paths follow the file's own folder
        unit_checks_v0924(path)               # rev 43: the Hide button's count and "Hide" take turns; 30 s
        unit_checks_v0925(path)               # rev 44: EQ presets on key 2 - the picker, the run, the typing
        unit_checks_v0926(path)               # rev 45: key 8 dark while busy; the SD+'s failed first write
        unit_checks_v0927(path)               # rev 46: Solo Band, key 3 blank in Dynamics, the Dynamics burst
        unit_checks_v0928(path)               # rev 47: the tested-with note at the standalone's first start
        unit_checks_v0929(path)               # rev 48: settings.txt backed up (one copy), no question at start
        unit_checks_v05(path)
        unit_checks_v051(path)
        e2e_checks(path)
        e2e_checks_v05(path)
        unit_checks_v06(path)
        unit_checks_v062(path)
        gui_unit_checks(path)
        stdin_checks(path)
        e2e_checks_v06(path)
        unit_checks_v08(path)
        e2e_checks_v08(path)
        unit_checks_v081(path)
        e2e_checks_v081(path)
        checks_v082(path)
        e2e_checks_v0912(path)                # rev 31: FabPL.app end to end with the real link v3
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
        run_all(path)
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
        only = [f.split("=", 1)[1] for f in flags if f.startswith("--only=")]     # rev 21: --only=v092 = those alone
        chosen = [m for m in MUTANTS if not only or any(m[0].startswith(o) for o in only)]
        src = open(path, encoding="utf-8").read()
        tmp = tempfile.mkdtemp(prefix="fabq4_m_")
        jobs = [("control (shipped file)", path)]
        for i, (name, old, new) in enumerate(chosen):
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
                    first = ([l.strip() for l in out.splitlines() if "FAIL" in l][:1] or    # rev 42: the named check
                             [l.strip() for l in out.splitlines() if "Error" in l][:1])      # first, then a crash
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
        print("broken copies caught: %d of %d (%.0f s in all)" % (caught, len(chosen), time.time() - t0))
    return rc


if __name__ == "__main__":
    sys.exit(main())
