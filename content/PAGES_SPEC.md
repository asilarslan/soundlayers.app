# Content for soundlayers.app (content/home_<lang>.py → HOME dict, content/pages_<lang>.py → PAGES list)

Site for the Android app **SoundLayers: AI Audio Editor** (Google Play id com.asilarslan.soundlayers).
Angle: on-device AI audio editor — remove background noise from voice, one layer per speaker, separate overlapping voices,
split songs into vocals and instrumental, sound detection, video sound cleanup; use-case recipes; practical audio guides;
a free in-browser vocal remover (center-channel cancellation) and audio trimmer.

## App facts you may use (Google Play listing + real screens only)
Listing:
- "cleans and separates the sound in your recordings and videos with AI that runs entirely on your device. Nothing is
  uploaded, there is no account, and every tool works offline."
- CLEAN YOUR VOICE: Voice Cleanup removes traffic, wind, rain, hum and room noise from speech with a full-band 48 kHz AI
  model. Two real layers, Enhanced Speech and Background Residual; decide how much of the scene to keep. Presets Clean Voice,
  Podcast Voice, Outdoor Recording and Voice Focus, each with a documented signal chain.
- SPEAKER LAYERS: meetings, interviews and podcasts: one layer per person for the parts where they speak, plus a background
  layer. Mute, solo or rebalance each speaker. Speaker count detected automatically or set by you.
  Separate overlapping voices: when people talk at the same time, an on-device model pulls the voices apart (two voices at
  one moment, or two to three people who talk throughout).
- SEPARATE MUSIC: split songs into Vocals and Instrumental on your phone; karaoke-style track with Vocal Remover, or push
  the band forward with Instrumental Focus.
- SEE WHAT'S INSIDE: on-device sound detection marks speech, music, vehicles, animals, nature and everyday sounds on the
  timeline. Tap a marker to jump there.
- EDIT: mute, solo and adjust every layer while it plays; instant before/after comparison, undo and redo; 5-band EQ,
  high-pass and low-pass filters, noise gate, compressor, limiter and fades.
- AUDIO AND VIDEO: import from files and gallery, or record audio and video in the app. Export M4A or lossless WAV.
  Export videos with your edited sound; the picture is kept untouched, without re-encoding. Every export is checked
  after it is written.
- PRIVATE: recordings stay on device; does not collect data; no internet connection needed for editing.
- FREE vs PRO: free = basic recording, import, sound detection, DSP noise reduction, manual EQ and M4A export; free users
  can try every AI preset on the first 30 seconds of a recording. Pro = full-length AI voice cleanup, speaker layers and
  music separation, video export, WAV export, dynamics and fades. Weekly (3-day free trial for eligible new subscribers)
  or yearly. Do NOT state prices.
- Open-source models included (from the terms): DPDFNet, GTCRN, Spleeter, YAMNet (you may name them once where useful,
  e.g. GTCRN for fast speech enhancement, Spleeter 2-stem for music, YAMNet for sound detection).
Screens (exact UI words):
- Project screen: title and duration (e.g. "Street Interview 0:11 · Audio"), Export button, waveform with Before / After
  toggle and timeline markers; "Sound Layers" section; each layer card has an icon, name, subtitle, waveform, S (solo),
  speaker (mute) button and a gain slider in dB (e.g. +2.0 dB, -14.0 dB).
- Layers: "Enhanced Speech — Voice cleaned by the on-device model", "Background Residual — Everything the voice model
  removed", "Speaker 1 / Speaker 2 / Speaker 3 — The parts where this person speaks", "Vocals — Separated singing and
  voice", "Instrumental — Everything except the vocals". Labels like "GTCRN 16 kHz", "Speaker Layers · GTCRN 16 kHz",
  "Spleeter 2-stem (Balanced)". "Fast mode: speech band up to 8 kHz."
- Empty state: "No separate layers yet — Run Voice Cleanup or Music Separation below to create real, controllable layers."
- "Detected Sounds" with chips like "Speech 0:00–0:06 85%"; note "Detected sounds are timeline markers. Only the layers
  above can be muted or adjusted."
- "Presets" cards: Clean Voice, Reduce Noise, Basic Denoise …
- Preset sheet "Voice Focus — Voice up front, scene in the back": Runs GTCRN 16 kHz (fast); Creates Enhanced Speech +
  Background Residual layers; Audio 0:11; Estimated time about 0:02; Device Basic · 3 GB RAM; Fast mode toggle.
  ("Measured for your phone, explained clearly")
- Export sheet: "Export Ready" with a check mark ("Verified exports. No uploads. Works offline.")
Rules: no ratings, download counts, user numbers, prices; no general speed promises (the estimated-time example is a
screen example only); no claim that any sound can always be fully removed ("results vary with the recording");
no iOS claims (site is Android/Google Play only); only process audio you have the right to use; for recordings of other
people (meetings, interviews), mention getting consent where it fits. No brand/product names of other apps.

## home_<lang>.py (only for de/es/fr)
Copy the exact structure and keys of content/home_en.py (read it). Translate/adapt naturally for native speakers
(not word-for-word), keep facts identical. Rules:
- name/locale/badge/badge_alt/lang_label: de Deutsch de_DE de "Jetzt bei Google Play" "Sprache"; es Español es_ES es
  "Disponible en Google Play" "Idioma"; fr Français fr_FR fr "Disponible sur Google Play" "Langue".
- hubs (EXACT): DE k1 /de/funktionen/ k2 /de/anwendungen/ k3 /de/ratgeber/ t1 /de/gesang-entfernen/ t2 /de/audio-schneiden/
                ES k1 /es/funciones/ k2 /es/usos/ k3 /es/guias/ t1 /es/quitar-voz/ t2 /es/cortar-audio/
                FR k1 /fr/fonctions/ k2 /fr/usages/ k3 /fr/guides/ t1 /fr/supprimer-voix/ t2 /fr/couper-audio/
- gallery: same tuples and page keys; keep in-app names (Voice Cleanup, Speaker Layers, Vocals & Instrumental,
  Detected Sounds, Voice Focus, Export Ready) in English since the app UI is English.
- UI words from the app (Voice Cleanup, Enhanced Speech, Background Residual, Speaker Layers, Vocals, Instrumental,
  Vocal Remover, Instrumental Focus, Detected Sounds, Presets, Clean Voice, Podcast Voice, Outdoor Recording, Voice Focus,
  Before/After, Export …) stay in English, optionally with a short local explanation.
- compat ends with " · App auf Englisch" / " · app en inglés" / " · appli en anglais".
- t1/t2: translate all strings (keep the keys of modes EXACT: karaoke, center), body HTML and faq.
- Titles 50-65 chars, desc 140-160 chars, natural local search phrases (DE "Hintergrundgeräusche entfernen",
  "Gesang entfernen", "Audio schneiden"; ES "quitar ruido de fondo", "quitar la voz de una canción", "cortar audio";
  FR "supprimer le bruit de fond", "enlever la voix d'une chanson", "couper un audio").

## pages_<lang>.py
PAGES = [dict(...), ...] with entries:
dict(key="voice-cleanup", kind="k1", lang="en", path="/tools/voice-cleanup/",
     title="<=65 chars, no site name", desc="140-160 chars", h1="...", intro="2 sentences, plain text",
     img="voice-cleanup",   # one of: voice-cleanup speakers music detection presets export waveform (pick what fits)
     body="""HTML 450-650 words: <h2>, <h3>, <p>, <ul>/<ol>/<li>, <b>; optional <ol class="checks"> (<li><b>Title</b> text</li>)
             and <div class="table-scroll"><table>…</table></div>. Practical and specific: what the problem/tool is,
             how it works in plain words, which recordings suit it, step-by-step in the app with real UI words
             (import or record → preset → layers → mix → export), recording tips, export format advice.
             Mention the app 1-2 times, never pushy. No links in body.""",
     faq=[("Q?", "A"), ("Q?", "A"), ("Q?", "A")],
     related=["key", "key", "key"])     # 3 keys from the list below, not the page itself

Keys (all 20, this order):
k1 tools (8): voice-cleanup, speaker-layers, overlapping-voices, music-separation, sound-detection, video-sound-cleanup,
              audio-effects, offline-audio-editor
k2 use cases (7): podcast-audio, interview-recording, meeting-recording, wind-noise, vlog-video-sound,
                  lecture-recording, karaoke-track
k3 guides (5): how-to-remove-background-noise, m4a-vs-wav, record-better-audio-on-phone,
               ai-voice-cleanup-vs-noise-reduction, on-device-audio-privacy

Paths: EN /tools/<slug>/ /uses/<slug>/ /guides/<slug>/ with slug = key.
       DE/ES/FR: under the language hubs above; slug lowercase ASCII with hyphens using a local search phrase
       (e.g. DE /de/funktionen/stimme-verbessern/, /de/anwendungen/windgeraeusche-entfernen/,
       ES /es/usos/ruido-de-viento/, FR /fr/usages/bruit-de-vent/). Every path unique, ends with "/".
Python: use triple-quoted strings for body; keep valid Python (watch quotes inside strings).

Verify: python3 -c "import sys;sys.path.insert(0,'.');from content.home_XX import HOME;from content.pages_XX import PAGES;print(len(PAGES))"
then python3 build.py (must run without errors).
