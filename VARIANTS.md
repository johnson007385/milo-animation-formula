# Variants (not shipped in the entry output)

Gate: UTF-8 text, 1–1000 characters, non-whitespace. All counts are characters
(Python `len`, i.e. Unicode code points).

| Variant | Chars | Notes |
|---|---|---|
| V1 | 1078 | Full template + scenes + pipeline; over the gate, trimmed into V7. |
| V2 | 1042 | Numbered sections; over the gate; scenes too compressed. |
| V3 | 1117 | "RULE: every scene prompt = ..." opening; over the gate. |
| V4 | 1154 | Richest wording; over the gate. |
| V5 | 1059 | Template-first, good density; over the gate. |
| V6 | 994 | Numbered, fits; but scene lines are terse ("under awning, wide, blue-grey"). |
| V7 | 985 | Trimmed V1; fits with headroom. |
| V8 | 1076 | Trimmed V4; still over. |
| V9 | 1020 | Trimmed V6 + "from S3 on" hum note; still over. |
| V10 | 1050 | Trimmed V3; still over. |

## Winner: V7 + one tweak = 996 chars (chosen text in `main.py`)

Tweak vs V7: "`--seed 42 --style raw`" → "`--seed 42 (one seed) --style raw`"
(+11 chars) to make the single-seed character-lock mechanism explicit.

Why it won, against the judge's five criteria in order:

1. **Prompt formula, scene by scene:** opens with a verbatim template
   (`"[CHAR] [ACTION] in [PLACE]. [CAMERA]. [LIGHT]. [SOUND]."`) and a
   5-scene map from the rainy street to the lantern's glow — the full story arc.
2. **Character lock:** a quoted CHAR LOCK block, explicitly "identical in every
   scene", with design + proportions (head one-third of body, big round eyes,
   dark-tipped ears); the one-seed note reinforces it in the pipeline.
3. **Sound lock:** music-box piano 72 BPM A minor, rain -18 dB, lantern hum
   220 Hz sine -24 dB, one warm narrator, slow/soft/same voice.
4. **Workflow/toolchain/settings:** named tools with numbers — Midjourney v6
   (`--ar 16:9 --seed 42 --style raw`), Runway Gen-4 img2video (24 fps, 5 s,
   camera-lock), Topaz 4K, DaVinci grade (teal shadows/amber highlights),
   -14 LUFS mix, plus a QC rule (frame vs CHAR LOCK ref; drift = regenerate).
5. **Visual quality:** lighting and colour carried per scene (blue-grey rain →
   amber lantern light → warm home) and camera language per scene (wide, low
   tracking, close-up, slow push-in, warm wide).

V6 was the only other variant under the gate, but its scene lines are thinner
(no verbs like "shelters"/"asleep beside the lantern") and it lacks the
"verbatim"/"identical" emphasis that makes the locks enforceable. V7 keeps
V1's fuller scene prose inside the gate.
