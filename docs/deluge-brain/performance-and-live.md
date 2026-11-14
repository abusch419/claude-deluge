# Performance and live use

Plain English: live, the Deluge is a clip launcher (song view), a live FX pad (performance view), and a looper. Everything quantizes to the bar/loop, so launches land on time even if pressed early. The arranger can capture a performance.

Alex's use: he plays live drums; the Deluge plays backing. Priorities: never stop the music by accident, launch whole sections with one action, keep transitions on the bar, add FX moves he can trigger hands-free, and keep levels safe (run `guard.py`, `CLAUDE.md` lessons).

## Launching clips and sections (official + community)
- Row view: left column pads launch/mute (arms for the next loop); Shift + pad = instant [doc: reference/shortcuts.mdx]. Section pads (right column) launch every clip of that colour; set repeats per section (section pad + turn SELECT), and share/non-exclusive modes [doc: reference/shortcuts.mdx].
- Grid view green mode: tap clips to arm; Shift + section pad = launch the row now [cf §4.1.5].
- Solo: HORIZONTAL + launch pad (armed) or Shift + launch pad (instant); un-solo via mute pad [doc: reference/shortcuts.mdx].
- c1.2 countdown: bars/beats to the next launch on screen and a white playhead over the last bar (setting PLAY) [cl c1.2].
- Sections: 24 since c1.3 (was 12) [cl c1.3]. **Launch Exclusively** (c1.3, left of "launch non-exclusively" in the repeats setting): that section ignores all other launch activity [cl c1.3; cf §4.2.10].
- Catch notes (c1.0, on by default): instant switches play in-progress notes late; turn off (CATC) for drums to avoid flams [cf §4.1.4].
- Clip modes (hold clip + SELECT > Clip Settings > Clip Mode, c1.2 menu): **Infinite**, **Fill** (c1.0: starts so it ends at the next loop start, then mutes: a drum-fill-style turnaround), **Once** (c1.1: plays one loop then stops; soloing works for one loop) [cf §4.1.3].
For Alex: a Fill clip of a bass turnaround, launched any time in the last bar, lands its end on the downbeat while he plays his own fill [inferred from cf §4.1.3].

## Song macros (c1.2)
Song menu > Configure Macros: 8 slots on the left sidebar; select a slot, tap a clip repeatedly to cycle Clip macro (launch/mute that clip) / Output macro (cycle clips of a track) / Section macro. Play them from any clip view: hold SONG + tap the left sidebar; in keyboard view as a sidebar control; Shift = immediate; AFFECT ENTIRE + macro jumps to edit [cf §4.1.9; video: JxBpF0DBMiE].
For Alex: macros let him (or an agent watching) switch backing sections while staying in a clip view [inferred].

## Performance view (c1.1; entry moved to KEYBOARD in c1.2)
Reach: KEYBOARD from song or arranger view [doc: performance_view.mdx].
- 16 columns = one song-level FX each, 8 pads = 8 values. Short tap (< hold time, default 100 ms) latches; long press is momentary, snaps back on release. HORIZONTAL + BACK clears all held values.
- Default columns: 1-2 LPF cutoff/res, 3-4 HPF cutoff/res, 5-6 bass/treble EQ, 7 reverb amount, 8-9 delay amount/rate, 10-13 mod FX rate/depth/feedback/offset, 14 decimation, 15 bitcrush, 16 stutter rate + trigger. Unassigned extras: LPF/HPF morph, bass/treble frequency (c1.1.1).
- Edit values: Shift + KEYBOARD (value mode); press again for param mode (hold a param shortcut pad + tap columns to assign). SAVE + KEYBOARD saves layout to `SETTINGS/PerformanceView.XML`; LOAD + KEYBOARD reloads. Undo/redo supported. BACK exits edit mode (c1.2).
- Master transpose and VU meter work here too [cf §4.1.7-4.1.8].
Videos [video: YykJfzpjMIM, pmDlRK_uzLE; gxnK2XJthYo title].
For Alex: performance view is the "dub mixer": momentary delay-amount and HPF pads for throws while he drums. Saving a layout writes SETTINGS/ on the card: needs his yes [rule].

## Tempo live
- Turn TEMPO; press-turn for the other step size (fine tempo knob option, default fine) [cf §3.4]. Tap tempo (c1.3 option: 4 taps to engage, TAPT) [cl c1.3]. Swing: Shift + turn TEMPO; swing interval: hold TAP TEMPO + turn TEMPO (c1.2) [cf §3.4].
- Nudge clock: HORIZONTAL + turn TEMPO [doc: reference/shortcuts.mdx].
- External clock in follows a master; Alex's Mac tempo work: `tempo.py` (status.md: "lock tempo once a part starts") [inferred link].

## Live looping (see kits-and-samples.md for buttons)
- Audio clip modes (c1.3): Player / Sampler / Looper. Sampler for "hear it while recording, then hear the take"; Looper for pedal-style layering [cl c1.3; video: 7n1SutbgmCc].
- Grid loop pads (c1.2, setting LOOP) or learned LOOP/LAYERING LOOP commands on a footswitch [doc: looping_in_grid_view.mdx; video: 2Q_xrdaLnWQ].
- Threshold recording (c1.3) starts a loop on the first sound [cl c1.3].
- Live looping performances and breakdowns [video: y9dxRvYyF48, 73e2O0QBbSU (RSKT), 0o8omWxdk_E, siogBb_KIbw title].

## Recording a performance into the arranger
Hold RECORD + press SONG (while stopped) in song view: playback starts and every launch, mute and knob move is recorded into the arranger; knob moves create unique white clips [video: aBeeDwukpTs, nkRGmWao0wE; Guidebook 4.1 p.167: during recording you cannot switch to clip/arranger view or delete clips; held-pad knob moves create cloned clips]. **Gotcha: it clears the arrangement from the scroll position onward first** (one undo step) [src: gui/views/session_view.cpp:258-271]. Tempo changes are recorded too (c1.2) [cl].
For Alex: record a jam's backing moves into the arranger, then export stems (SAVE + RECORD) to mix against his recorded drums [inferred].

## Startup and safety
- Startup song (c1.1): Settings > Defaults > Startup Song = new / template / last opened / last saved; canary file disables it after a crash at startup [cl c1.1]. Remote load/save in r-builds deliberately don't update "last opened/saved" (`docs/firmware-notes.md` r3).
- LOAD NEXT SONG learnable command queues the next song in the folder while playing (c1.3) [cf §3.3].
- Silence fast: loading another song (stopped) is the reliable way to stop ringing samples or runaway delay (`docs/status.md`, `CLAUDE.md` 2026-11-11 lessons).
- Battery level in Settings (c1.3); check before a set [video: 7n1SutbgmCc].
- Settings > Voice usage (c1.3) to find CPU-hungry voices before a show [src: gui/ui/menus.cpp:1051].
- Never change firmware right before a show.

## Recipes for Alex (drums live, Deluge backing) [inferred unless cited]
1. **Section switching by foot**: Song menu > MIDI Learn, hold each section pad, hit a spare trigger/footswitch note. One hit = next section on the bar.
2. **Hands-free FILL**: learn the FILL command to a footswitch; program FILL notes (bass pickups, extra percussion) that only play while held.
3. **Turnaround**: make a Fill-mode clip for the last bar; launch it any time in the bar before.
4. **Dub throws**: performance view momentary delay-amount pads; or an agent sends MIDI Follow delay/reverb CCs on snare hits (Alex's `dub.py` / `snare_throw.py` do this today with measured values).
5. **Keep the backing alive**: note probability 60-90% and arp randomizer with LOCK on percussion layers.
6. **Follow him**: drive the Deluge from the Mac's tempo follower via MIDI clock, lock tempo after the groove settles (`docs/status.md`).
7. **Loop his groove**: threshold recording + Sampler-mode audio clip on his drum mic feed, then play over the loop.
