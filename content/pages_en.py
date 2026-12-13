# English content pages for soundlayers.app (see PAGES_SPEC.md).
# Angle: on-device AI audio editor for Android. Only app facts from the Google Play listing and real screens.
# No ratings, prices, user numbers, speed promises or iOS claims.

PAGES = [
dict(key="voice-cleanup", kind="k1", lang="en", path="/tools/voice-cleanup/",
     title="Voice Cleanup: Remove Background Noise from Speech on Android",
     desc="Remove traffic, wind, hum and room noise from voice recordings with an on-device AI model. How Voice Cleanup works, which presets to pick and how to mix it.",
     h1="Voice Cleanup: remove background noise from speech",
     intro="Voice Cleanup separates a spoken voice from the noise around it and gives you both as layers you can mix. Here is how it works, which recordings it suits and how to get a natural result.",
     img="voice-cleanup",
     body="""<h2>What Voice Cleanup does</h2>
<p>Most noise reduction works like a filter: it guesses which frequencies are noise and turns them down, and the voice gets thinner along with the noise. Voice Cleanup in SoundLayers takes a different route. An AI model trained on speech predicts what the voice alone would sound like and writes it to one layer, <b>Enhanced Speech</b>. Everything the model took out lands on a second layer, <b>Background Residual</b>. Because both layers are real audio, you decide how much of the scene stays in the final mix instead of accepting a single all-or-nothing result.</p>
<p>The model works full-band at 48 kHz, so the air and sibilance above 8 kHz that make a voice sound present are kept rather than cut off. It handles the noises that ruin most phone recordings: traffic, wind, rain, mains hum and the boxy reflections of an untreated room. Results vary with the recording. Noise that is much louder than the voice, or that shares its character, such as another person talking, will leave traces.</p>
<h2>Which recordings it suits</h2>
<ul>
<li><b>Voice memos and interviews</b> recorded in cafes, cars or on the street.</li>
<li><b>Podcast and voice-over takes</b> from a room with a fridge, fan or computer hum.</li>
<li><b>Outdoor clips</b> with wind buffeting and distant traffic.</li>
<li><b>Video sound</b> from a phone, where the camera mic picked up everything around you.</li>
</ul>
<p>It is built for speech. For a song, use music separation instead; Voice Cleanup will treat the instruments as noise.</p>
<h2>Picking a preset</h2>
<div class="table-scroll"><table>
<tr><th>Preset</th><th>Use it for</th></tr>
<tr><td>Clean Voice</td><td>General speech with steady background noise</td></tr>
<tr><td>Podcast Voice</td><td>Close, broadcast-style voice that sits forward in the mix</td></tr>
<tr><td>Outdoor Recording</td><td>Wind, traffic and changing street noise</td></tr>
<tr><td>Voice Focus</td><td>Voice up front with the scene kept quietly behind it</td></tr>
</table></div>
<p>Each preset shows its signal chain before it runs, along with the model, the layers it creates and an estimated time measured for your phone. Voice Focus, for example, runs GTCRN at 16 kHz and offers a Fast mode toggle; in that mode the speech band reaches up to 8 kHz, which is fine for voice notes but less airy than the full-band model.</p>
<h2>Step by step</h2>
<ol>
<li>Import audio or video from your files or gallery, or record directly in the app.</li>
<li>Open <b>Presets</b> and choose the one that matches your scene.</li>
<li>When it finishes, the <b>Sound Layers</b> section shows Enhanced Speech and Background Residual.</li>
<li>Press play and move the gain slider on Background Residual down, for example to -14.0 dB, until the noise stops distracting but the place still feels real.</li>
<li>Use the <b>Before / After</b> toggle to check you have not overdone it, then tap <b>Export</b>.</li>
</ol>
<h3>Mixing tips</h3>
<ul>
<li>Fully muting the residual can make speech sound pasted onto silence. A little room tone usually sounds more natural.</li>
<li>If the voice still feels muddy, a high-pass filter around 80 to 100 Hz removes rumble the model kept.</li>
<li>Listen on headphones and on the phone speaker; artifacts hide on one and show on the other.</li>
</ul>
<h2>Export</h2>
<p>Export M4A for sharing and messaging, or lossless WAV if the file goes into another editor. For videos, the edited sound is placed back into the video and the picture is kept without re-encoding. Free users can try every AI preset on the first 30 seconds of a recording; full-length cleanup is part of Pro.</p>""",
     faq=[("Can Voice Cleanup remove all background noise?", "It removes a lot of steady and everyday noise, but results vary with the recording. Noise much louder than the voice, or other voices, can leave traces. Because the removed sound is kept on the Background Residual layer, you can always choose how much to keep."),
          ("Does Voice Cleanup upload my recording?", "No. The model runs on your phone, nothing is uploaded and no account is needed. It also works offline."),
          ("What is the difference between Enhanced Speech and Background Residual?", "Enhanced Speech is the voice as cleaned by the on-device model. Background Residual is everything the model removed. Mixing the two lets you keep some atmosphere instead of total silence.")],
     related=["ai-voice-cleanup-vs-noise-reduction", "how-to-remove-background-noise", "wind-noise"]),
dict(key="speaker-layers", kind="k1", lang="en", path="/tools/speaker-layers/",
     title="Speaker Layers: Split a Recording into One Track per Speaker",
     desc="Give every person in a meeting, interview or podcast their own layer, plus a background layer. Mute, solo or rebalance each speaker right on your Android phone.",
     h1="Speaker Layers: one layer per speaker",
     intro="Speaker Layers splits a conversation into one layer for each person, plus a layer for the background. That turns a single phone recording into something you can actually balance.",
     img="speakers",
     body="""<h2>The problem with one-mic conversations</h2>
<p>When two or three people share one phone on a table, the person closest to the mic is loud and the one across the room is faint. A single volume knob cannot fix that: turn it up for the quiet person and the loud one clips, turn it down and the quiet one disappears. What you need is a separate fader for each voice, which is exactly what a multitrack studio session gives you and a phone recording does not.</p>
<h2>How Speaker Layers works</h2>
<p>Speaker Layers first works out who is speaking when, a step usually called speaker diarization. It then builds one layer per person, named <b>Speaker 1</b>, <b>Speaker 2</b> and so on, each containing <b>the parts where this person speaks</b>. Whatever is left, such as room noise, clatter or music, goes to a background layer. The number of speakers is detected automatically, or you can set it yourself when you know there were exactly three people at the table; setting it helps when two voices sound similar.</p>
<p>The layers appear in the <b>Sound Layers</b> section of the project with a label such as "Speaker Layers · GTCRN 16 kHz", so you can see which model processed the speech.</p>
<h2>Good recordings for it</h2>
<ul>
<li><b>Interviews</b> where the interviewer is close to the phone and the guest is further away.</li>
<li><b>Meetings</b> recorded on a phone in the middle of the table.</li>
<li><b>Two- or three-person podcasts</b> captured on a single recorder.</li>
<li><b>Panel talks and Q and A sessions</b> where audience questions are quiet.</li>
</ul>
<p>It works best when people mostly take turns. If they talk over each other a lot, look at the separate overlapping voices option, which is designed for that case.</p>
<h2>Step by step in the app</h2>
<ol>
<li>Import the recording or video, or record the conversation in the app. Let everyone know they are being recorded and get their consent.</li>
<li>Run Speaker Layers from the presets. Leave the speaker count on automatic, or set it if you know it.</li>
<li>Press play and solo each layer with the <b>S</b> button to check that each speaker landed on the right layer.</li>
<li>Use the gain sliders to level the voices: bring the distant person up by a few dB, for example +4.0 dB, and the close one down a little.</li>
<li>Lower or mute the background layer if the room noise is distracting.</li>
<li>Compare with <b>Before / After</b> and tap <b>Export</b>.</li>
</ol>
<h3>Levelling tips</h3>
<ul>
<li>Match voices by ear on speech, not on laughs or coughs, which are louder than normal talk.</li>
<li>After balancing, a gentle compressor and a limiter on the output keep peaks from jumping out.</li>
<li>If one layer briefly contains another voice, it is usually a short overlap; small leftovers are normal and results vary with the recording.</li>
</ul>
<h2>Recording so the split works better</h2>
<p>Put the phone at roughly equal distance from everyone, ideally 50 cm to 1 m, on a soft surface rather than a hollow table that transmits taps. Avoid background music, since a second constant sound source makes the job harder. Keep the gain moderate so the loudest laugh does not clip; a clipped peak cannot be repaired by any layer split.</p>
<p>SoundLayers runs the whole process on the phone, so confidential meeting audio never leaves the device. Speaker layers are part of Pro, and free users can try the preset on the first 30 seconds. Export M4A for a shareable file or WAV to keep editing elsewhere.</p>""",
     faq=[("How many speakers can Speaker Layers handle?", "The speaker count is detected automatically, or you can set it yourself. It is designed for meetings, interviews and podcasts with a handful of people who mostly take turns."),
          ("What happens to background noise?", "Everything that is not one of the speakers goes to a background layer. You can lower it, mute it or keep a little for atmosphere."),
          ("Do I need consent to split a recording of other people?", "You should only record and process conversations where the people involved agree to it. Laws on recording vary by place, so ask first.")],
     related=["meeting-recording", "interview-recording", "overlapping-voices"]),
dict(key="overlapping-voices", kind="k1", lang="en", path="/tools/overlapping-voices/",
     title="Separate Overlapping Voices When People Talk at the Same Time",
     desc="When two people talk at once, an on-device model can pull the voices apart into separate layers. How voice separation works, its limits and how to use it well.",
     h1="Separate overlapping voices",
     intro="Crosstalk is the hardest part of any conversation recording. This tool uses an on-device model to pull two or three simultaneous voices apart so each can be heard and adjusted.",
     img="speakers",
     body="""<h2>Why overlap is hard</h2>
<p>Turn-taking is easy to split: at any moment only one person speaks, so assigning each stretch of audio to a speaker is enough. When two people talk at the same time, both voices are mixed into the same samples. Cutting the timeline into pieces no longer helps, because the piece you would give to Speaker 1 also contains Speaker 2. Traditional editors have no answer to this beyond lowering the whole section.</p>
<h2>What the separation model does</h2>
<p>Voice separation models are trained on many mixtures of people talking over each other. They learn the patterns that make one voice distinct from another, such as pitch, timbre and the rhythm of syllables, and rebuild each voice as its own signal. In SoundLayers this runs on the phone and covers two situations: two voices at one moment, such as an interruption or a laugh over someone's sentence, and two to three people who talk throughout a recording, such as a lively debate.</p>
<p>The output is a set of speaker layers you can mute, solo and rebalance like any other layer. Results vary with the recording. Voices that sound very alike, people speaking directly into each other's ear, or heavy room echo make separation harder, and you may hear faint traces of one voice in the other's layer.</p>
<h2>When to use it</h2>
<ul>
<li><b>Debates and casual podcasts</b> where guests jump in before the other finishes.</li>
<li><b>Interviews with an eager interviewer</b> who says "right" and "yes" over the answers.</li>
<li><b>Family recordings and voice notes</b> where several people talk at once.</li>
<li><b>Meeting clips</b> where you need to hear what one person actually said during crosstalk.</li>
</ul>
<h2>Step by step</h2>
<ol>
<li>Import the audio or video, or record in the app. Make sure everyone has agreed to be recorded.</li>
<li>Run Speaker Layers. If the conversation has lots of crosstalk, choose the overlapping voices option and set how many people talk.</li>
<li>Solo each <b>Speaker</b> layer with <b>S</b> during the busiest overlap and listen to how cleanly it separated.</li>
<li>To focus on one person, lower the other speaker layers by 10 to 15 dB rather than muting them; it keeps the conversation natural.</li>
<li>Check with <b>Before / After</b>, then <b>Export</b>.</li>
</ol>
<h3>Tips for better separation</h3>
<ul>
<li>Clean the noise first or keep the scene quiet. Noise plus overlap is harder than overlap alone.</li>
<li>Record at a sensible level. Clipping when two people laugh together destroys detail the model needs.</li>
<li>Reduce reverb by recording in a furnished room; echo smears voices together.</li>
<li>Set the speaker count when you know it. A correct count gives the model a clear target.</li>
</ul>
<h2>Prevent overlap where you can</h2>
<p>The best fix is still a recording with less crosstalk. Agree on a simple rule before a podcast or interview, such as nodding instead of saying "mm-hm", and leave a beat before answering. Use the separation tool for the overlaps that will always happen. SoundLayers keeps the whole process on your phone, so private conversations are not uploaded anywhere. Export WAV if you plan to edit further, or M4A for a compact file.</p>""",
     faq=[("How many overlapping voices can be separated?", "The on-device model handles two voices at one moment, or two to three people who talk throughout a recording."),
          ("Will the separated voices be perfectly clean?", "Not always. Results vary with the recording. Similar-sounding voices, strong echo and loud noise can leave faint traces of one voice in another layer."),
          ("Is this the same as Speaker Layers?", "It builds on it. Speaker Layers assigns stretches of audio to each person; overlap separation goes further and pulls apart voices that are talking at the very same moment.")],
     related=["speaker-layers", "podcast-audio", "interview-recording"]),
dict(key="music-separation", kind="k1", lang="en", path="/tools/music-separation/",
     title="Split a Song into Vocals and Instrumental on Your Android Phone",
     desc="Separate any song into Vocals and Instrumental layers on your phone. Make a karaoke track with Vocal Remover or push the band forward with Instrumental Focus.",
     h1="Music separation: vocals and instrumental",
     intro="Music separation splits a mixed song into a Vocals layer and an Instrumental layer, right on your phone. Use it for karaoke, practice tracks, remix ideas or just hearing what is buried in a mix.",
     img="music",
     body="""<h2>How stem separation works</h2>
<p>A finished song is one stereo file: voice, drums, bass and guitars all summed together. Older vocal removers relied on a trick: vocals are usually mixed to the center, so subtracting the left channel from the right cancels them. It works on some songs and fails on many, because it also removes centered bass and kick drum and leaves stereo reverb on the voice behind.</p>
<p>AI stem separation learns what singing sounds like versus instruments, and estimates each part directly. SoundLayers uses a two-stem model, shown in the app as "Spleeter 2-stem (Balanced)", which produces two layers: <b>Vocals</b>, the separated singing and voice, and <b>Instrumental</b>, everything except the vocals. Because it does not depend on panning, it also works on mono recordings and songs with off-center vocals.</p>
<h2>Two ways to use it</h2>
<div class="table-scroll"><table>
<tr><th>Preset</th><th>Result</th><th>Good for</th></tr>
<tr><td>Vocal Remover</td><td>Karaoke-style track with the voice taken out</td><td>Singing along, practice, covers</td></tr>
<tr><td>Instrumental Focus</td><td>The band pushed forward, voice kept lower</td><td>Learning parts, transcribing, background music</td></tr>
</table></div>
<p>Since both stems remain as layers, you can always go in between: keep the vocal at -10 dB as a guide track while you learn the melody, then mute it once you know the song.</p>
<h2>Step by step</h2>
<ol>
<li>Import a song from your files, or a video from your gallery.</li>
<li>Pick <b>Vocal Remover</b> or <b>Instrumental Focus</b> from the presets.</li>
<li>When separation finishes, the Sound Layers section shows Vocals and Instrumental.</li>
<li>Press play, solo each layer with <b>S</b>, and set the gain sliders to taste.</li>
<li>Optionally use the 5-band EQ to soften harsh cymbals or lift the bass.</li>
<li>Tap <b>Export</b> and save as M4A or WAV.</li>
</ol>
<h2>What to expect</h2>
<ul>
<li>Dry, modern pop mixes separate most cleanly.</li>
<li>Heavy reverb, choirs and doubled backing vocals can leave a faint ghost of the voice in the instrumental.</li>
<li>Instruments that sit in the vocal range, like a lead synth or saxophone, may partly end up on the Vocals layer.</li>
<li>Low-bitrate files from old downloads have compression artifacts that become more audible once a part is removed. Start from the best-quality source you have.</li>
</ul>
<p>Results vary with the recording, so treat the first pass as a starting point and adjust the layers by ear.</p>
<h2>Export and format advice</h2>
<p>If you plan to remix or sing over the track in another app, export WAV so you do not add a second round of lossy compression. For a practice track on your phone, M4A is smaller and perfectly adequate. Separation runs entirely on the device, so your music library is never uploaded. In SoundLayers, full-length music separation is a Pro feature, while free users can try it on the first 30 seconds. Only process music you have the right to use, and keep karaoke versions for personal use unless you have permission.</p>""",
     faq=[("Can I remove vocals from any song?", "You can process any song you have the right to use. Clean, modern mixes give the best result; heavy reverb or layered backing vocals can leave faint traces. Results vary with the recording."),
          ("What is the difference between Vocal Remover and Instrumental Focus?", "Vocal Remover takes the voice out for a karaoke-style track. Instrumental Focus keeps the voice but pushes the band forward. Both give you Vocals and Instrumental layers you can adjust."),
          ("Does music separation need an internet connection?", "No. The separation model runs on your phone, so it works offline and nothing is uploaded.")],
     related=["karaoke-track", "m4a-vs-wav", "audio-effects"]),
dict(key="sound-detection", kind="k1", lang="en", path="/tools/sound-detection/",
     title="Sound Detection: Find Speech, Music and Noises on the Timeline",
     desc="On-device sound detection marks speech, music, vehicles, animals, nature and everyday sounds on the timeline. Jump straight to the part of a recording you need.",
     h1="Sound detection: see what is inside a recording",
     intro="Sound detection scans a recording and places markers for speech, music, vehicles, animals, nature and everyday sounds. It is the quickest way to find a moment in a long file.",
     img="detection",
     body="""<h2>What sound detection is for</h2>
<p>Scrubbing through a 40-minute recording to find where the dog barked or when the music started is slow work. A waveform shows loudness, not content. Sound detection adds the missing information: it listens to the recording and labels what kind of sound is present at each point, then puts those labels on the timeline.</p>
<h2>How it works</h2>
<p>SoundLayers uses YAMNet, an open audio classification model trained to recognise hundreds of everyday sound classes. The app groups the results into practical categories: speech, music, vehicles, animals, nature and everyday sounds. In the project screen, the <b>Detected Sounds</b> section lists chips such as "Speech 0:00–0:06 85%", showing the category, the time range and how confident the model is. Tap a marker and playback jumps there.</p>
<p>Detection runs on the device, and it is part of the free version.</p>
<h2>Markers are not layers</h2>
<p>This is the most common misunderstanding, so the app states it plainly: <b>"Detected sounds are timeline markers. Only the layers above can be muted or adjusted."</b> Detection tells you that a car passes at 2:14; it does not cut the car out. To actually change the sound, use a tool that creates layers, such as Voice Cleanup for noise behind speech or music separation for a song. Detection is the map, the layer tools are the hands.</p>
<h2>Practical uses</h2>
<ul>
<li><b>Find the talking</b> in a long field recording or a voice memo that started too early.</li>
<li><b>Locate disturbances</b> such as sirens, barking or a door slam before you decide whether a section needs cleanup.</li>
<li><b>Check a video</b> for music in the background before posting it.</li>
<li><b>Nature and wildlife recording</b>: spot where birds or animals appear in hours of ambience.</li>
<li><b>Choose the right tool</b>: if detection shows wind and traffic under speech, the Outdoor Recording preset is a sensible first try.</li>
</ul>
<h2>Step by step</h2>
<ol>
<li>Import audio or a video, or record in the app.</li>
<li>Let sound detection run; markers appear on the waveform and in Detected Sounds.</li>
<li>Read the chips: category, time range and confidence percentage.</li>
<li>Tap a chip to jump to that moment and listen.</li>
<li>If something needs fixing, run a preset to create layers, then mix and export.</li>
</ol>
<h3>Reading confidence values</h3>
<p>A high percentage means the model is confident the sound matches the category. Lower values often mean the sound is quiet, short or mixed with something else, for example speech under loud music. Treat low-confidence markers as hints worth a listen, not as facts. Very short events can be missed, and unusual sounds may be grouped into the nearest everyday category.</p>
<h2>Tips</h2>
<ul>
<li>Detection works on what the mic captured. Distant sounds recorded at low level are harder to classify.</li>
<li>Use it before trimming: you will see where the useful speech actually starts and ends.</li>
<li>For long lectures and meetings, scan the speech markers to find gaps, breaks and the Q and A section quickly.</li>
</ul>
<p>Because SoundLayers analyses the file offline, you can scan private recordings without sending them anywhere.</p>""",
     faq=[("Can sound detection remove the sounds it finds?", "No. Detected sounds are timeline markers. To change the audio, use a tool that creates layers, such as Voice Cleanup or music separation, then mute or lower those layers."),
          ("What do the percentages on the chips mean?", "They show how confident the model is that the sound matches the category during that time range. Lower values are worth checking by ear."),
          ("Is sound detection free?", "Yes. Sound detection is included in the free version and runs entirely on your device.")],
     related=["voice-cleanup", "lecture-recording", "offline-audio-editor"]),
dict(key="video-sound-cleanup", kind="k1", lang="en", path="/tools/video-sound-cleanup/",
     title="Clean Up Video Sound on Android Without Re-encoding the Picture",
     desc="Remove noise from the audio of a phone video and export it with the edited sound. The picture is kept untouched, without re-encoding. Steps and practical tips.",
     h1="Video sound cleanup",
     intro="Great footage with bad sound is one of the most common phone video problems. Here is how to clean up a video's audio and export it with the picture left exactly as it was.",
     img="export",
     body="""<h2>Why phone video sound is usually the weak point</h2>
<p>Phone cameras have improved enormously; their microphones much less so. The built-in mic sits on the body, often an arm's length or more from the person talking, and records everything in the room at the same level. Wind, traffic, air conditioning and echo end up loud relative to the voice. Viewers forgive soft focus far more easily than they forgive sound they have to strain to hear.</p>
<h2>How video cleanup works here</h2>
<p>You import a video from your gallery, or record one in the app. The audio track is processed with the same tools as any audio project: Voice Cleanup splits it into Enhanced Speech and Background Residual, Speaker Layers gives each person a layer, and music separation works on clips with a song. When you export, SoundLayers writes the edited sound back into the video. <b>The picture is kept untouched, without re-encoding</b>, so there is no extra generation of video compression, no softening of detail and no colour shift. Every export is checked after it is written.</p>
<h2>Step by step</h2>
<ol>
<li>Import the video from your gallery or files.</li>
<li>Watch the Detected Sounds markers to see where speech, music or traffic occur.</li>
<li>Pick a preset: Outdoor Recording for street and wind, Clean Voice for indoor noise, Voice Focus to keep the scene quietly behind the voice.</li>
<li>Press play and adjust the Background Residual gain. For vlogs, around -10 to -15 dB often keeps the sense of place without masking speech.</li>
<li>Add a high-pass filter if there is handling rumble, and a limiter so loud moments do not distort on phone speakers.</li>
<li>Check <b>Before / After</b>, tap <b>Export</b> and wait for <b>Export Ready</b>.</li>
</ol>
<h2>Which clips benefit most</h2>
<ul>
<li><b>Talking-head clips and vlogs</b> filmed outside or in noisy rooms.</li>
<li><b>Interviews and street vox pops</b> where the subject is a step away from the phone.</li>
<li><b>Event and family videos</b> where you want to hear the speech over the crowd.</li>
<li><b>Tutorials and product demos</b> recorded with fans or appliances running.</li>
</ul>
<p>Results vary with the recording. A voice that is buried under loud music or another person shouting may not come out fully clean, and very distant speech has less detail to recover.</p>
<h2>Keep audio and video in sync</h2>
<p>Because the picture is passed through and only the sound is replaced, timing stays aligned with the original. Avoid trimming the audio separately in another tool before re-importing, as that is the usual way lip sync drifts.</p>
<h2>Shoot it better next time</h2>
<ul>
<li>Get the phone closer. Halving the distance to the speaker makes the voice noticeably louder compared with the room.</li>
<li>Turn your back to the wind so your body shields the mic, or use a small foam or fur cover on an external mic.</li>
<li>Pick the quieter spot: a side street instead of the main road, a furnished room instead of a bare hallway.</li>
<li>Record ten seconds of silence at the start; it makes the noise easy to judge later.</li>
</ul>
<h2>Export</h2>
<p>Video export with edited sound is part of Pro. Free users can try any AI preset on the first 30 seconds and export M4A audio. Because SoundLayers processes everything on the phone, your footage is never uploaded, which matters for client work and private family videos.</p>""",
     faq=[("Does exporting the video reduce picture quality?", "No. The edited sound is placed into the video and the picture is kept untouched, without re-encoding."),
          ("Can I clean the sound of a video I did not record in the app?", "Yes. Import any video from your gallery or files that you have the right to edit, process its sound and export it again."),
          ("Will the audio stay in sync?", "Yes. Only the sound is replaced and the picture is passed through, so the timing stays aligned with the original video.")],
     related=["vlog-video-sound", "wind-noise", "voice-cleanup"]),
dict(key="audio-effects", kind="k1", lang="en", path="/tools/audio-effects/",
     title="EQ, Noise Gate, Compressor and Limiter for Voice on Android",
     desc="Use a 5-band EQ, high-pass and low-pass filters, noise gate, compressor, limiter and fades on each recording. Practical settings for voice, music and video.",
     h1="Audio effects: EQ, gate, compressor, limiter",
     intro="AI separation gets you clean layers; classic audio effects make them sound finished. This page explains each processor in the editor and gives starting settings for spoken voice.",
     img="waveform",
     body="""<h2>The toolbox</h2>
<p>Alongside the AI tools, SoundLayers has the processors found in any studio channel strip: a <b>5-band EQ</b>, <b>high-pass</b> and <b>low-pass filters</b>, a <b>noise gate</b>, a <b>compressor</b>, a <b>limiter</b> and <b>fades</b>. They work while the recording plays, so you hear each change instantly, and undo and redo let you experiment freely. Manual EQ is free; dynamics and fades are part of Pro.</p>
<h2>A sensible order</h2>
<ol class="checks">
<li><b>Clean first</b> Run Voice Cleanup or a separation preset so you are processing the voice, not the noise.</li>
<li><b>Filter</b> Remove what never belongs: rumble below the voice, hiss above it.</li>
<li><b>EQ</b> Shape the tone.</li>
<li><b>Gate</b> Quiet the gaps between phrases if needed.</li>
<li><b>Compress</b> Even out loud and soft words.</li>
<li><b>Limit</b> Catch the last peaks so nothing clips.</li>
<li><b>Fade</b> Smooth the start and end.</li>
</ol>
<h2>Filters</h2>
<p>A high-pass filter at 80 to 100 Hz removes traffic rumble, handling noise and desk thumps without touching the voice; deep male voices can take 70 to 80 Hz. A low-pass filter around 12 to 14 kHz tames hiss on old or cheap recordings, but leave it off on clean files or the voice loses air.</p>
<h2>5-band EQ for voice</h2>
<div class="table-scroll"><table>
<tr><th>Area</th><th>What it does</th><th>Typical move</th></tr>
<tr><td>100 to 250 Hz</td><td>Warmth, but also boominess</td><td>Small cut if the phone was close and the voice booms</td></tr>
<tr><td>250 to 500 Hz</td><td>Boxy, small-room sound</td><td>Cut 2 to 4 dB in untreated rooms</td></tr>
<tr><td>1 to 3 kHz</td><td>Nasal or honky tone</td><td>Narrow cut only if it sounds harsh</td></tr>
<tr><td>3 to 6 kHz</td><td>Clarity and intelligibility</td><td>Gentle boost of 1 to 3 dB</td></tr>
<tr><td>8 kHz and up</td><td>Air, and sibilance</td><td>Small lift on dull voices, cut if "s" sounds sting</td></tr>
</table></div>
<p>Cut more than you boost. Large boosts raise noise along with the voice.</p>
<h2>Noise gate</h2>
<p>A gate mutes the signal when it falls below a threshold, so the hum between sentences disappears. Set the threshold just above the noise in the pauses and use a release long enough, around 100 to 200 ms, that word endings are not chopped off. On a cleaned voice a gate is often unnecessary, and an aggressive one makes speech sound choppy.</p>
<h2>Compressor</h2>
<p>A compressor turns down the loudest parts so soft and loud words sit closer together. For speech, start with a ratio of about 3:1, an attack of 10 to 20 ms, a release of 100 to 200 ms, and lower the threshold until you see 3 to 6 dB of gain reduction on louder phrases. More than that starts to sound squashed and lifts the background with it.</p>
<h2>Limiter</h2>
<p>The limiter is a safety net at the end of the chain. Set the ceiling around -1 dB so peaks never hit 0 dBFS, especially before lossy export to M4A, where encoding can push peaks slightly higher.</p>
<h2>Fades</h2>
<p>A short fade-in and fade-out, from a few hundred milliseconds to a couple of seconds, removes clicks at the edges and makes clips feel finished. Use longer fades on music and ambience.</p>
<p>Compare your chain with <b>Before / After</b> often; ears get used to processing quickly, and the comparison keeps you honest.</p>""",
     faq=[("Which effects are free?", "Manual EQ and DSP noise reduction are free. Dynamics, meaning the noise gate, compressor and limiter, plus fades are part of Pro."),
          ("Should I use a noise gate after AI voice cleanup?", "Usually not much. The cleanup already lowers the noise between phrases, and a strong gate can make speech sound choppy. Try it gently or leave it off."),
          ("What limiter ceiling should I use?", "Around -1 dB is a safe starting point, especially before M4A export, so peaks never reach full scale.")],
     related=["podcast-audio", "voice-cleanup", "record-better-audio-on-phone"]),
dict(key="offline-audio-editor", kind="k1", lang="en", path="/tools/offline-audio-editor/",
     title="Offline Audio Editor for Android: AI That Runs on Your Device",
     desc="Edit and clean audio without an internet connection. Every tool runs on your phone, nothing is uploaded and no account is needed. What works offline and why.",
     h1="An offline audio editor with on-device AI",
     intro="Many AI audio tools upload your file to a server and wait. This page explains what it means when every tool runs on the phone instead, and how to work fully offline.",
     img="presets",
     body="""<h2>Why offline matters for audio</h2>
<p>Audio files are personal. A voice memo, a client interview, a family video or a board meeting can contain names, health details or business plans. Cloud editors require you to send that file to someone else's server, usually with an account attached. They also stop working on a plane, in a basement studio or on a shaky connection, and big WAV files take a while to upload on mobile data.</p>
<p>SoundLayers takes the opposite approach: it <b>cleans and separates the sound in your recordings and videos with AI that runs entirely on your device</b>. Nothing is uploaded, there is no account, and every tool works offline.</p>
<h2>What runs on the phone</h2>
<ul>
<li><b>Voice Cleanup</b> with a full-band 48 kHz model, plus a faster GTCRN 16 kHz option.</li>
<li><b>Speaker Layers</b> and separation of overlapping voices.</li>
<li><b>Music separation</b> into Vocals and Instrumental with a Spleeter two-stem model.</li>
<li><b>Sound detection</b> with YAMNet.</li>
<li><b>Editing</b>: layer mixing, EQ, filters, gate, compressor, limiter, fades, undo and redo.</li>
<li><b>Export</b> to M4A, WAV or video, with each export checked after it is written.</li>
</ul>
<p>The models are open-source and bundled with the app, so there is nothing to download before a job and no server queue.</p>
<h2>How the app adapts to your phone</h2>
<p>On-device AI depends on the hardware in your hand. Before a preset runs, its sheet shows what it will do and how long it should take on your phone, with a line like "Device Basic · 3 GB RAM" and an estimated time, under the heading "Measured for your phone, explained clearly". On phones with less memory, or when you just want a quick pass, the <b>Fast mode</b> toggle uses a lighter model; the screen notes "Fast mode: speech band up to 8 kHz", which is plenty for voice notes and meetings.</p>
<h2>A fully offline workflow</h2>
<ol>
<li>Switch on airplane mode if you want to be certain nothing connects.</li>
<li>Record audio or video in the app, or import from files or your gallery.</li>
<li>Run a preset such as Clean Voice, Podcast Voice, Outdoor Recording or Voice Focus.</li>
<li>Mix the resulting layers with mute, solo and gain while it plays.</li>
<li>Tap <b>Export</b>. The sheet confirms <b>Export Ready</b>: verified exports, no uploads, works offline.</li>
</ol>
<h2>Practical tips for on-device processing</h2>
<ul>
<li>Close heavy apps before processing a long recording so the model has memory to work with.</li>
<li>Keep enough free storage for WAV exports: one minute of 48 kHz 16-bit stereo WAV is roughly 11 MB.</li>
<li>Plug in for long jobs; sustained AI processing uses battery like gaming does.</li>
<li>Process long recordings in sections if your phone is older, then export each one.</li>
</ul>
<h2>Privacy in plain words</h2>
<p>Recordings stay on your device and the app does not collect data. No internet connection is needed for editing. That does not replace your own responsibility: if you record other people, ask for their consent, and only process audio you have the right to use.</p>
<p>Basic recording, import, sound detection, DSP noise reduction, manual EQ and M4A export are free, and every AI preset can be tried on the first 30 seconds. Full-length AI tools, video and WAV export, dynamics and fades come with Pro.</p>""",
     faq=[("Do I need internet to use the AI tools?", "No. All models run on your phone and every tool works offline. No internet connection is needed for editing."),
          ("Does the app need an account?", "No. There is no account and nothing is uploaded."),
          ("What is Fast mode?", "Fast mode uses a lighter model for quicker processing. The speech band reaches up to 8 kHz, which suits voice notes and meetings well.")],
     related=["on-device-audio-privacy", "sound-detection", "meeting-recording"]),
dict(key="podcast-audio", kind="k2", lang="en", path="/uses/podcast-audio/",
     title="Podcast Audio on a Phone: Clean, Level and Export Your Episode",
     desc="Make a phone-recorded podcast sound clean and even: mic distance, gain, Podcast Voice cleanup, speaker levelling, compression and export settings that work.",
     h1="Podcast audio from a phone recording",
     intro="You can make a respectable podcast with a phone, as long as you record carefully and finish the audio properly. This is a practical recipe from recording to export.",
     img="speakers",
     body="""<h2>Start with the recording</h2>
<p>No processing beats a good source. Three things matter most:</p>
<ol class="checks">
<li><b>Distance</b> Keep the mic 10 to 20 cm from your mouth for a solo show. The closer you are, the louder your voice compared with the room.</li>
<li><b>Room</b> Record in a furnished room: sofas, curtains, a bed and bookshelves absorb echo. Avoid kitchens and bare offices.</li>
<li><b>Level</b> Aim for speech peaks around -12 to -6 dBFS. Leave headroom for laughs; clipped audio cannot be repaired.</li>
</ol>
<p>Speak slightly across the phone rather than straight into it to avoid popping "p" and "b" sounds. Turn off fridges, fans and notifications, and record 10 seconds of silence at the start.</p>
<h2>Solo episodes</h2>
<ol>
<li>Record in the app or import your file.</li>
<li>Run the <b>Podcast Voice</b> preset. You get Enhanced Speech and Background Residual layers.</li>
<li>Lower Background Residual until the room disappears; for a studio-style show, muting it is fine.</li>
<li>Add a high-pass filter at about 80 Hz, a small EQ cut around 300 Hz if the voice sounds boxy, and a gentle lift around 4 kHz for clarity.</li>
<li>Compress lightly, around 3:1 with 3 to 6 dB of gain reduction, and put a limiter at about -1 dB at the end.</li>
</ol>
<h2>Episodes with a co-host or guest</h2>
<p>With one phone on the table, the nearer person is always louder. <b>Speaker Layers</b> solves that by putting each voice on its own layer, <b>Speaker 1</b>, <b>Speaker 2</b> and so on, plus a background layer. Solo each one to check it, then use the gain sliders to level them: if your guest sits further away, a few dB up on their layer often does it. Where you talk over each other, the overlapping voices option pulls simultaneous speech apart into the speaker layers. Get your guest's consent before recording.</p>
<p>If you have separate recordings of each person, run Podcast Voice on each file so they share the same tone.</p>
<h2>Loudness and consistency</h2>
<p>Listeners switch between episodes and shows, so consistent loudness matters. Spoken-word podcasts commonly target around -16 LUFS integrated for stereo and -19 LUFS for mono. Compression plus a limiter gets you close; level episodes against each other by ear on the same headphones so the next one does not jump out.</p>
<h2>Quick quality checklist</h2>
<ul>
<li>Compare <b>Before / After</b> to make sure the voice has not turned watery or thin.</li>
<li>Listen on earbuds and on a phone speaker.</li>
<li>Check the loudest laugh and the quietest aside.</li>
<li>Trim long silences and add short fades at the start and end.</li>
</ul>
<h2>Export settings</h2>
<p>Keep a lossless master: export WAV at 48 kHz from SoundLayers if you will add music or edit further. For upload, AAC in an M4A container is efficient; around 128 kbps stereo or 64 to 96 kbps mono is transparent for speech. Never re-encode a lossy file into another lossy file more than necessary, because artifacts accumulate. Everything is processed on your phone, which is handy when an episode contains unreleased material.</p>""",
     faq=[("Which preset should I use for a podcast?", "Start with Podcast Voice for a close, forward voice. If there are several people on one recording, run Speaker Layers so you can level each person separately."),
          ("How loud should a podcast be?", "Many spoken-word shows aim for roughly -16 LUFS integrated in stereo, with peaks kept below about -1 dB by a limiter."),
          ("Should I export M4A or WAV for a podcast?", "Keep a WAV master for editing and archiving, and use M4A for a compact file to share or upload.")],
     related=["speaker-layers", "audio-effects", "m4a-vs-wav"]),
dict(key="interview-recording", kind="k2", lang="en", path="/uses/interview-recording/",
     title="Record and Clean Up an Interview on Your Phone",
     desc="Record interviews on a phone and fix them afterwards: placement, levels, consent, Speaker Layers to balance both voices, noise cleanup and export options.",
     h1="Interview recording on a phone",
     intro="Interviews are often recorded in the field, in cafes, offices and on the street, with a phone as the only recorder. Here is how to capture them well and fix the usual problems afterwards.",
     img="presets",
     body="""<h2>Before you press record</h2>
<ul>
<li><b>Ask for consent</b> on the recording itself: "Is it OK if I record this?" A recorded yes is clear for everyone.</li>
<li><b>Choose the quietest place you can</b>. A back corner beats the table by the espresso machine. Ask for background music to be turned down.</li>
<li><b>Silence the phone</b> with airplane mode or Do Not Disturb, so calls and vibrations do not interrupt or thump the mic.</li>
<li><b>Do a 10-second test</b> and listen back on headphones before the real conversation.</li>
</ul>
<h2>Where to put the phone</h2>
<p>The interviewee's voice is what matters most, so place the phone closer to them, about 30 to 50 cm away, with the mic end pointing towards their mouth. Put it on a folded napkin or a soft case rather than straight on the table, which carries knocks and cup clatter into the mic. If you hold it, keep your fingers still; handling noise is low-frequency and travels straight into the recording.</p>
<p>For walking or street interviews, hold the phone between you at chest height and stand with your backs to the wind.</p>
<h2>Fixing the recording</h2>
<h3>Uneven levels between interviewer and guest</h3>
<p>Run <b>Speaker Layers</b>. Each person gets their own layer with the parts where they speak, plus a background layer. Solo each with <b>S</b> to confirm the split, then raise the quieter voice on its gain slider. Many interviewers turn their own layer down a few dB so the guest carries the piece.</p>
<h3>Background noise</h3>
<p>For a single speaker or a pre-recorded answer, <b>Voice Cleanup</b> with the Clean Voice preset separates the voice into Enhanced Speech and puts noise on Background Residual. On the street, try Outdoor Recording. Keep a little residual, for example around -15 dB, if the location is part of the story; mute it for a studio sound.</p>
<h3>Interruptions and crosstalk</h3>
<p>If you and the guest talked over each other, the overlapping voices option can pull simultaneous speech apart. Results vary with the recording; similar voices and loud rooms make it harder.</p>
<h2>Step by step</h2>
<ol>
<li>Import the recording or the video into SoundLayers, or record it in the app.</li>
<li>Check <b>Detected Sounds</b> to see where speech starts and where disturbances happen.</li>
<li>Run Speaker Layers, or Voice Cleanup for a single voice.</li>
<li>Balance the layers while it plays, add a high-pass filter around 80 Hz and a light compressor.</li>
<li>Compare <b>Before / After</b> and tap <b>Export</b>.</li>
</ol>
<h2>Exporting for transcription and publishing</h2>
<p>Transcription works best on clean, level speech, so do the balancing first. A WAV keeps full quality for an editor or archive; an M4A is compact enough to email or attach to notes. If the interview was filmed, export the video with the edited sound; the picture is kept without re-encoding.</p>
<h2>Confidentiality</h2>
<p>Source interviews are often sensitive. Since all processing happens on the phone, with nothing uploaded and no account, the recording stays with you. Keep the original file untouched as a record, and export the edited version separately.</p>""",
     faq=[("How far should the phone be from the person I interview?", "About 30 to 50 cm, closer to the interviewee than to you, with the mic end pointing towards them and the phone on a soft surface."),
          ("Can I make my voice quieter than the guest's?", "Yes. Speaker Layers puts each person on their own layer, so you can lower your own layer and raise the guest's."),
          ("Do I need permission to record an interview?", "Yes, ask for consent and ideally record the person agreeing. Recording laws differ between countries and regions.")],
     related=["speaker-layers", "overlapping-voices", "record-better-audio-on-phone"]),
dict(key="meeting-recording", kind="k2", lang="en", path="/uses/meeting-recording/",
     title="Meeting Recording: Make Every Speaker Audible on a Phone",
     desc="Record a meeting on a phone so everyone can be heard, then split it into one layer per speaker, level quiet voices and reduce room noise, offline and private.",
     h1="Meeting recordings everyone can hear",
     intro="A phone in the middle of a meeting table hears the nearest person clearly and everyone else faintly. Here is how to record a meeting well and balance the voices afterwards.",
     img="speakers",
     body="""<h2>Why meeting recordings sound bad</h2>
<p>Meeting rooms are hard on audio: glass walls and hard tables reflect sound, ventilation hums constantly, and people sit at very different distances from the recorder. Sound level drops quickly with distance, roughly 6 dB each time the distance doubles, so someone two metres away can be far quieter than someone at half a metre. Add laptop fans, keyboard typing and the occasional cup set down next to the phone, and the result is tiring to listen to.</p>
<h2>Record smarter</h2>
<ol class="checks">
<li><b>Get consent</b> Tell everyone the meeting is being recorded and why, before you start.</li>
<li><b>Centre the phone</b> Place it where the distances to all participants are as equal as possible.</li>
<li><b>Decouple it</b> Put it on a notebook or a folded cloth so table knocks and typing do not transfer.</li>
<li><b>Mind the fans</b> Keep it away from laptops, projectors and air vents.</li>
<li><b>Ask quiet speakers to lean in</b> or sit nearer for important points.</li>
</ol>
<h2>Balance the voices with Speaker Layers</h2>
<p>SoundLayers can split the recording into one layer per person, labelled Speaker 1, Speaker 2, Speaker 3 and so on, each containing the parts where that person speaks, plus a background layer for the room. The speaker count is detected automatically, but if you know six people spoke, setting the count helps the split.</p>
<ol>
<li>Import the recording or record the meeting in the app.</li>
<li>Run <b>Speaker Layers</b> from the presets.</li>
<li>Play the file and solo each layer with <b>S</b> to learn who is who.</li>
<li>Raise the quiet voices and lower the loud ones with the gain sliders until they sit at a similar level.</li>
<li>Lower the background layer to reduce hum and typing.</li>
<li>Add a compressor and a limiter on top for steady loudness, then <b>Export</b>.</li>
</ol>
<p>When people talk over each other, the overlapping voices option can separate two voices at one moment, or two to three people who talk throughout. Results vary with the recording, especially in very echoey rooms.</p>
<h2>Find the important parts</h2>
<p>For a long meeting, use the <b>Detected Sounds</b> markers to see where speech actually happens, skip breaks and jump to sections quickly. Tap a marker to go straight there. Remember that markers are for navigation; only layers can be muted or adjusted.</p>
<h2>Hybrid and video meetings</h2>
<p>If remote participants played through a laptop speaker, their voices were recorded as room sound with extra echo. Speaker Layers can still give them their own layer, but expect them to sound more distant. Where you can, record the call audio directly instead, and use the phone only for the people in the room.</p>
<h2>Sharing and privacy</h2>
<p>Meetings often contain confidential plans, numbers and names. SoundLayers processes everything on the phone; nothing is uploaded, there is no account and editing works offline. Export M4A for a small file to share with participants, or WAV if someone will edit or transcribe it in another tool. Keep recordings only as long as you need them, and follow your organisation's rules on storing meeting audio.</p>""",
     faq=[("Can I raise one person's voice in a meeting recording?", "Yes. Speaker Layers gives each participant a layer with the parts where they speak. Raise that layer's gain slider to make the person louder."),
          ("What if I do not know how many people spoke?", "Leave the speaker count on automatic detection. If you do know the number, setting it yourself helps when voices sound similar."),
          ("Is it safe to process confidential meetings?", "Processing happens entirely on your phone. Nothing is uploaded and no account is needed. Still, get everyone's consent and follow your organisation's data rules.")],
     related=["speaker-layers", "lecture-recording", "on-device-audio-privacy"]),
dict(key="wind-noise", kind="k2", lang="en", path="/uses/wind-noise/",
     title="Remove Wind Noise from Voice Recordings and Videos",
     desc="Why wind sounds so bad on phone mics, how to prevent it while recording, and how to reduce wind noise afterwards with the Outdoor Recording preset and filters.",
     h1="Removing wind noise from recordings",
     intro="Wind is the classic outdoor recording problem: low rumbling bursts that drown out speech. Here is why it happens, how to prevent it and how to reduce it afterwards.",
     img="voice-cleanup",
     body="""<h2>What wind noise actually is</h2>
<p>Wind noise is mostly not the sound of wind. It is air turbulence hitting the microphone opening directly, which the mic records as loud, low-frequency bursts, often strongest below 300 Hz but reaching into the voice range in gusts. Phone mics are tiny and exposed, so even a light breeze can cause it. Because the bursts are irregular and very loud, they can also push the recording into clipping, which is the worst case: clipped audio is distorted at the source and no tool can restore it fully.</p>
<h2>Prevent it while recording</h2>
<ul>
<li><b>Block the wind with your body</b>: turn so the wind hits your back and the phone is in your shadow.</li>
<li><b>Use shelter</b>: a wall, a parked car, a doorway or a tree trunk cuts gusts dramatically.</li>
<li><b>Cover the mic</b>: a foam windscreen helps a little; a furry cover, often called a dead cat, helps a lot on an external mic.</li>
<li><b>Check which mic is in use</b>: phones have several. Keep the bottom and top mic openings clear of your fingers but out of the direct airflow.</li>
<li><b>Get closer to the speaker</b>: a louder voice means the wind is relatively quieter.</li>
</ul>
<h2>Reduce it afterwards</h2>
<p>AI voice cleanup is well suited to wind because the model knows what speech looks like and treats the rumbling bursts as non-speech. In SoundLayers:</p>
<ol>
<li>Import the recording or video, or record it in the app.</li>
<li>Choose the <b>Outdoor Recording</b> preset, made for wind, traffic and changing street noise.</li>
<li>When it finishes you get <b>Enhanced Speech</b> and <b>Background Residual</b>. The wind is mostly in the residual.</li>
<li>Lower the Background Residual slider while it plays. Keep a little for natural outdoor ambience, or mute it.</li>
<li>Add a <b>high-pass filter</b> at 100 to 150 Hz on the result to catch remaining low rumble; voices rarely need anything below that outdoors.</li>
<li>A gentle <b>limiter</b> keeps any surviving gust peak from jumping out.</li>
<li>Compare <b>Before / After</b>, then <b>Export</b>.</li>
</ol>
<h2>Realistic expectations</h2>
<p>Light and moderate wind usually reduces very well. Strong gusts that overload the mic leave distortion in the voice itself, and the cleaned speech can sound slightly processed during those moments. Results vary with the recording. If a section is badly damaged, it may be better to cut it or re-record the line than to over-process the whole clip.</p>
<h2>Why not just use a filter?</h2>
<p>A high-pass filter alone removes the deepest rumble, which helps, but gusts also contain energy in the same range as the voice. Cutting more makes the speaker sound thin and telephone-like. AI cleanup separates voice from wind across the spectrum, and the filter then tidies the very bottom. Used together they work better than either alone.</p>
<h2>Export</h2>
<p>For video, export with the edited sound; the picture is kept untouched, without re-encoding. For audio, save M4A to share or WAV if you plan more editing. Everything runs on the phone, so you can fix a clip right where you recorded it, even with no signal.</p>""",
     faq=[("Can wind noise be removed completely?", "Light and moderate wind often reduces very well, but results vary with the recording. Strong gusts that overload the mic leave distortion that cannot be fully undone."),
          ("Which preset is best for wind?", "Outdoor Recording is designed for wind, traffic and changing street noise. Follow it with a high-pass filter around 100 to 150 Hz if low rumble remains."),
          ("How do I avoid wind noise when filming with my phone?", "Turn your back to the wind, use shelter, keep the phone closer to the speaker and use a windscreen on an external mic if you have one.")],
     related=["vlog-video-sound", "voice-cleanup", "how-to-remove-background-noise"]),
dict(key="vlog-video-sound", kind="k2", lang="en", path="/uses/vlog-video-sound/",
     title="Better Vlog Sound: Clean Up Voice in Phone Videos",
     desc="Make your phone vlogs sound clear: mic placement, levels, cleaning street noise with Voice Focus, keeping some ambience and exporting video without re-encoding.",
     h1="Better sound for phone vlogs",
     intro="Viewers will put up with shaky footage, but not with sound they cannot understand. Here is how to record clearer vlog audio and clean it up without touching your picture.",
     img="export",
     body="""<h2>What makes vlog audio hard</h2>
<p>Vlogging means recording on the move: arm's-length selfies, busy streets, wind, cafes, echoey rooms. The phone mic picks up everything around it at the same level, so your voice competes with the world. Unlike a studio podcast, you usually want some of that world in the mix; the point is to hear where you are, just not at the expense of what you say.</p>
<h2>Record smarter</h2>
<ol class="checks">
<li><b>Shorten the distance</b> Hold the phone closer or use a shorter grip. Doubling the distance drops your voice by about 6 dB relative to steady background.</li>
<li><b>Keep the mic clear</b> Know where the mic openings are and keep fingers and cases off them.</li>
<li><b>Face away from noise</b> Put traffic or crowds behind the phone, not behind you.</li>
<li><b>Shield from wind</b> Turn your back to it, or use a small external mic with a fur cover.</li>
<li><b>Watch the level</b> Shouting over noise causes clipping and sounds strained. Speak normally and get closer instead.</li>
</ol>
<h2>Clean it up</h2>
<p>SoundLayers works on the video's sound and keeps the picture as it is.</p>
<ol>
<li>Import the clip from your gallery, or record video in the app.</li>
<li>For most vlogs, run <b>Voice Focus</b>: voice up front, scene in the back. It creates Enhanced Speech and Background Residual layers. For heavy wind and traffic, try <b>Outdoor Recording</b>.</li>
<li>Play the clip and set Background Residual to taste. Around -10 to -15 dB keeps the atmosphere of a market or beach while your voice stays clear.</li>
<li>If you talk over music in the background, lower the residual further or mute it; the model separates speech from everything else.</li>
<li>Add a high-pass filter around 80 to 100 Hz for handling rumble, and a limiter at about -1 dB so loud moments do not distort on phone speakers.</li>
<li>Check <b>Before / After</b>, tap <b>Export</b> and wait for <b>Export Ready</b>.</li>
</ol>
<p>The edited sound is written back into the video and the picture is kept untouched, without re-encoding, so you lose no image quality before uploading.</p>
<h2>Using Fast mode for quick clips</h2>
<p>The Voice Focus sheet shows the model it uses, GTCRN 16 kHz, the layers it creates, and an estimated time measured for your phone. The <b>Fast mode</b> toggle trades the top of the frequency range for speed: the speech band reaches up to 8 kHz. For short social clips viewed on phones that is usually fine; for longer content, compare both and keep the airier version if you can hear the difference.</p>
<h2>Mixing music</h2>
<p>If you add background music later in a video editor, keep it 15 to 20 dB below your voice while you talk and bring it up in pauses. A clean voice layer makes this much easier, because you are not fighting the original street noise as well.</p>
<h2>What to expect</h2>
<p>Steady noise such as traffic hum or air conditioning usually reduces well. Loud music, shouting nearby or someone talking right next to you is harder, and results vary with the recording. Recording a second take a few steps further from the noise is often the fastest fix.</p>
<p>Free users can try every AI preset on the first 30 seconds of a clip; video export with the edited sound is part of Pro. Processing happens on the phone, so footage of friends, family and locations stays private until you choose to post it.</p>""",
     faq=[("Which preset suits vlogs best?", "Voice Focus keeps your voice up front with the scene quietly behind it. For strong wind and traffic, Outdoor Recording is the better start."),
          ("Will cleaning the sound reduce my video quality?", "No. The edited sound is placed back into the video and the picture is kept untouched, without re-encoding."),
          ("Should I remove all background sound from a vlog?", "Usually not. Keeping Background Residual at a low level preserves the sense of place, while the voice stays clear.")],
     related=["video-sound-cleanup", "wind-noise", "record-better-audio-on-phone"]),
dict(key="lecture-recording", kind="k2", lang="en", path="/uses/lecture-recording/",
     title="Lecture Recording: Hear the Speaker Clearly from the Back Row",
     desc="Record lectures and talks on your phone and make the speaker clear: where to sit, levels, reducing hall noise, finding the questions and exporting for study.",
     h1="Lecture recordings you can actually study from",
     intro="Recording a lecture from a seat in the hall usually captures more coughing and rustling than teaching. Here is how to record better and clean up the speaker's voice afterwards.",
     img="detection",
     body="""<h2>The challenge</h2>
<p>In a lecture hall the speaker is far away, the room is reverberant and the people around you are close. Your phone hears the student next to you turning pages almost as loudly as the lecturer. If the lecturer uses a PA system, you are also recording loudspeakers in a large room, which adds echo and a slightly hollow tone.</p>
<h2>Where to sit and how to set up</h2>
<ul>
<li><b>Sit near the front and centre</b>, or close to a PA loudspeaker if one is used. Every halving of the distance gains roughly 6 dB of voice over the room.</li>
<li><b>Put the phone on a soft surface</b> such as a pencil case or jacket, not on a hollow desk that transmits every tap and pen click.</li>
<li><b>Point the mic end towards the speaker</b> and keep it clear of your laptop fan.</li>
<li><b>Ask for permission</b>. Many institutions and lecturers have rules about recording; check them and ask if unsure.</li>
<li><b>Mind battery and storage</b>: a long session in WAV fills space quickly. Close other apps and start charged.</li>
</ul>
<h2>Cleaning up the recording</h2>
<ol>
<li>Import the file, or record in SoundLayers directly.</li>
<li>Run <b>Voice Focus</b> or <b>Clean Voice</b>. Both create an <b>Enhanced Speech</b> layer with the lecturer's voice and a <b>Background Residual</b> layer with room noise, rustling and murmurs.</li>
<li>Lower or mute Background Residual while you listen. The voice usually becomes much easier to follow.</li>
<li>Add a high-pass filter at about 100 Hz to remove ventilation rumble and desk thumps.</li>
<li>A compressor with a moderate ratio, around 3:1, evens out the lecturer turning away from the mic or walking around.</li>
<li>Use <b>Before / After</b> to check the voice still sounds natural, then <b>Export</b>.</li>
</ol>
<p>Room echo is part of the speech signal itself, so cleanup reduces it less dramatically than steady noise. Results vary with the recording; a recording from the back row of a large hall will always sound more distant than one from the front.</p>
<h2>Seminars and discussions</h2>
<p>In a smaller seminar where several people speak, try <b>Speaker Layers</b>. The lecturer and each contributor get their own layer, so you can raise quiet questions from the other side of the room. The speaker count is detected automatically, or you can set it.</p>
<h2>Navigate long recordings</h2>
<p>A 90-minute lecture is hard to scrub through. The <b>Detected Sounds</b> markers show where speech is, where a video clip with music was played and where the break happened. Tap a marker to jump there. This makes it quick to find the Q and A at the end or the section you want to revisit before an exam. Markers help navigation only; adjusting audio is done with layers.</p>
<h2>Study-friendly export</h2>
<p>For listening on the bus or at double speed, a compact M4A is ideal. If you plan to transcribe the lecture or cut it into topic clips in another editor, export WAV to avoid an extra round of compression. Speech intelligibility depends mostly on the band up to about 8 kHz, so Fast mode, which keeps the speech band up to 8 kHz, is a reasonable choice for long recordings on an older phone.</p>
<p>Because SoundLayers runs offline, you can clean a recording right after class without Wi-Fi, and nothing is uploaded. Free users can try presets on the first 30 seconds; full-length AI cleanup is part of Pro.</p>""",
     faq=[("Can the app remove echo from a lecture hall recording?", "It reduces noise and some of the room sound, but echo is mixed into the voice itself, so it improves less than steady noise does. Sitting closer to the speaker helps most."),
          ("Is Fast mode good enough for lectures?", "Usually yes. It keeps the speech band up to 8 kHz, which carries most of what makes speech intelligible, and it suits long recordings."),
          ("Am I allowed to record a lecture?", "It depends on your institution and the lecturer. Check the rules and ask for permission when in doubt.")],
     related=["sound-detection", "meeting-recording", "voice-cleanup"]),
dict(key="karaoke-track", kind="k2", lang="en", path="/uses/karaoke-track/",
     title="Make a Karaoke Track from Any Song on Your Android Phone",
     desc="Turn a song into a karaoke or backing track by separating vocals and instrumental on your phone. Use Vocal Remover, keep a guide vocal and export for singing.",
     h1="Make a karaoke track from a song",
     intro="A karaoke version is just the song without the lead voice. With on-device music separation you can make one from a track you own, and even keep a quiet guide vocal while you learn.",
     img="music",
     body="""<h2>Two ways to remove vocals</h2>
<p><b>Center-channel cancellation</b> is the classic trick: in most stereo mixes the lead vocal is panned dead centre, so subtracting one channel from the other cancels it. It is fast and works in a browser, but it also removes everything else in the centre, typically bass and kick drum, leaves the vocal's stereo reverb behind and does nothing for mono files.</p>
<p><b>AI stem separation</b> recognises singing by its sound instead of its position. The model estimates a Vocals stem and an Instrumental stem, so bass and drums stay in the backing track. This is what SoundLayers uses on the phone, with a two-stem model shown as "Spleeter 2-stem (Balanced)".</p>
<h2>Step by step</h2>
<ol>
<li>Import the song from your files. A video with music from your gallery works too.</li>
<li>Choose the <b>Vocal Remover</b> preset.</li>
<li>When it finishes, the Sound Layers section shows <b>Vocals</b> (separated singing and voice) and <b>Instrumental</b> (everything except the vocals).</li>
<li>Mute the Vocals layer for a pure karaoke track.</li>
<li>Or keep it as a guide vocal: set it to around -12 to -18 dB so you can hear the melody without it covering you.</li>
<li>Tap <b>Export</b> and choose M4A or WAV.</li>
</ol>
<h2>Practice tricks</h2>
<ul>
<li><b>Learning a song</b>: start with the guide vocal at -10 dB, lower it each week, then mute it.</li>
<li><b>Singing in a lower or higher range</b>: the backing track stays at the original key, so pick songs that suit your voice or transpose in another tool.</li>
<li><b>Recording a cover</b>: sing over the instrumental with headphones on so the backing does not bleed into your vocal mic.</li>
<li><b>Instrumentalists</b>: the <b>Instrumental Focus</b> preset pushes the band forward while keeping the voice low, which helps when you are learning a guitar or piano part.</li>
</ul>
<h2>What to expect from separation</h2>
<p>Clean studio recordings separate best. Some things can leave a faint "ghost" of the voice in the instrumental:</p>
<ul>
<li>Heavy reverb and delay on the vocal.</li>
<li>Stacked backing vocals and choirs, which may stay partly in the instrumental.</li>
<li>Lead instruments in the vocal range, like saxophone or synth leads, which may partly move to the Vocals layer.</li>
<li>Low-bitrate source files, whose compression artifacts become audible once the voice is gone.</li>
</ul>
<p>Results vary with the recording. In a full karaoke mix with your own voice on top, faint traces are usually masked. A gentle EQ cut around 2 to 4 kHz on the instrumental can soften leftover vocal presence if needed.</p>
<h2>Export tips</h2>
<p>For singing along on your phone, M4A is compact and fine. If you will record a cover in another app or mix it further, export WAV so you avoid adding another round of lossy compression on top of the original file. Always use the best source you have; separation cannot add detail that a heavily compressed file has lost.</p>
<h2>Rights and fair use</h2>
<p>Only process songs you have the right to use. A karaoke version for practising at home is one thing; publishing a backing track or a cover usually needs permission or a licence. SoundLayers runs the separation entirely on your device, so your music files are not uploaded. Full-length music separation is part of Pro; free users can try it on the first 30 seconds.</p>""",
     faq=[("Can I keep a quiet guide vocal in my karaoke track?", "Yes. Instead of muting the Vocals layer, lower its gain slider to around -12 to -18 dB so you can still hear the melody."),
          ("Why do I still hear a faint voice in the instrumental?", "Heavy reverb, stacked backing vocals or a low-quality source can leave traces. Results vary with the recording; a gentle EQ cut can soften what remains."),
          ("Is AI separation better than center-channel vocal removal?", "Usually. Center cancellation also removes bass and drums panned to the centre and fails on mono, while AI separation recognises the voice itself and keeps the band intact.")],
     related=["music-separation", "m4a-vs-wav", "audio-effects"]),
dict(key="how-to-remove-background-noise", kind="k3", lang="en", path="/guides/how-to-remove-background-noise/",
     title="How to Remove Background Noise from Audio: A Practical Guide",
     desc="A practical guide to removing background noise from voice recordings: identify the noise, choose the right method, avoid artifacts and export a natural mix.",
     h1="How to remove background noise from audio",
     intro="Background noise comes in different kinds, and each responds to a different fix. This guide walks through identifying the noise, choosing a method and keeping the voice natural.",
     img="voice-cleanup",
     body="""<h2>Step 1: identify the noise</h2>
<p>Listen to a few seconds where nobody speaks. The type of noise decides the best tool.</p>
<div class="table-scroll"><table>
<tr><th>Noise type</th><th>Examples</th><th>Best approach</th></tr>
<tr><td>Steady broadband</td><td>Fan, air conditioning, hiss</td><td>AI voice cleanup or classic noise reduction</td></tr>
<tr><td>Tonal</td><td>Mains hum at 50 or 60 Hz and its harmonics</td><td>AI cleanup, plus high-pass filter for the lowest part</td></tr>
<tr><td>Low rumble</td><td>Traffic, handling, desk thumps</td><td>High-pass filter around 80 to 120 Hz</td></tr>
<tr><td>Changing</td><td>Street noise, wind, rain, dishes</td><td>AI voice cleanup</td></tr>
<tr><td>Other voices or music</td><td>Cafe chatter, background song</td><td>Speaker separation or music separation; hardest case</td></tr>
<tr><td>Room echo</td><td>Bare rooms, halls</td><td>Better recording; cleanup helps only partly</td></tr>
</table></div>
<h2>Step 2: choose the method</h2>
<h3>Filters</h3>
<p>Filters remove whole frequency ranges. They are perfect for rumble below the voice and hiss above it, and useless for noise that overlaps the voice range.</p>
<h3>Classic noise reduction</h3>
<p>Spectral noise reduction learns a noise profile from a quiet section and subtracts it everywhere. It works well on steady noise but struggles with noise that changes, and pushed too far it creates "musical noise", a watery, chirping artifact.</p>
<h3>AI voice cleanup</h3>
<p>A trained model estimates the clean voice directly and handles changing noise much better. In SoundLayers, Voice Cleanup outputs two layers, <b>Enhanced Speech</b> and <b>Background Residual</b>, so you can blend instead of choosing all or nothing.</p>
<h2>Step 3: process</h2>
<ol>
<li>Import the recording or video, or record in the app.</li>
<li>Use the <b>Detected Sounds</b> markers to see what kinds of sound the recording contains.</li>
<li>Pick a preset: <b>Clean Voice</b> for general indoor noise, <b>Outdoor Recording</b> for wind and traffic, <b>Podcast Voice</b> for a close studio feel, <b>Voice Focus</b> to keep the scene behind the voice.</li>
<li>Play the result and lower Background Residual until the noise stops being distracting.</li>
<li>Add a high-pass filter if rumble remains.</li>
</ol>
<h2>Step 4: avoid over-processing</h2>
<p>The most common mistake is removing too much. Signs you went too far: the voice sounds thin, metallic or underwater, word endings vanish, or breaths disappear entirely. Remedies:</p>
<ul>
<li>Bring back a little residual, perhaps 12 to 18 dB below the voice. Some room tone sounds natural.</li>
<li>Compare <b>Before / After</b> at the same loudness, so "louder" is not mistaken for "better".</li>
<li>Check on headphones and on a phone speaker.</li>
</ul>
<h2>Step 5: finish and export</h2>
<p>After cleanup, light compression and a limiter at about -1 dB give a steady, listenable level. Export WAV if the file goes into another editor, M4A for sharing.</p>
<h2>What cannot be fixed</h2>
<p>Be realistic: results vary with the recording. Clipping, very distant speech, noise louder than the voice and heavy echo all limit what any tool can do. The cheapest noise reduction is still a better recording: get the mic closer, pick a quieter room and switch off the fan.</p>""",
     faq=[("What is the best way to remove background noise from a voice recording?", "Identify the noise first. Filters handle rumble and hiss, while AI voice cleanup handles changing noise like traffic and wind. Blending a little background back in keeps the result natural."),
          ("Why does my cleaned audio sound robotic or underwater?", "That is a sign of over-processing. Bring back some of the removed background, reduce the amount of noise reduction, and compare at equal loudness."),
          ("Can background music be removed from speech?", "It is one of the hardest cases. Voice cleanup separates speech from everything else, but loud music under speech can leave traces. Results vary with the recording.")],
     related=["voice-cleanup", "ai-voice-cleanup-vs-noise-reduction", "record-better-audio-on-phone"]),
dict(key="m4a-vs-wav", kind="k3", lang="en", path="/guides/m4a-vs-wav/",
     title="M4A vs WAV: Which Audio Format Should You Export?",
     desc="M4A or WAV? How lossy AAC and lossless PCM differ, file sizes, sample rate and bit depth, and which format to pick for sharing, editing, podcasts and archives.",
     h1="M4A vs WAV: which format to export",
     intro="When you export audio, the format decides file size, quality and what you can do with the file later. Here is what M4A and WAV really are and when to use each.",
     img="export",
     body="""<h2>The short answer</h2>
<p>Use <b>WAV</b> when the file is a master or will be edited further. Use <b>M4A</b> when the file is finished and needs to be shared, uploaded or stored compactly.</p>
<h2>What WAV is</h2>
<p>WAV is a container that almost always holds uncompressed PCM audio: every sample is stored exactly. Its size depends on three numbers:</p>
<ul>
<li><b>Sample rate</b>: samples per second. 44.1 kHz is the CD standard; 48 kHz is the standard for video and most phone recordings.</li>
<li><b>Bit depth</b>: precision per sample. 16-bit gives about 96 dB of dynamic range, plenty for finished audio; 24-bit adds headroom for recording and editing.</li>
<li><b>Channels</b>: mono or stereo.</li>
</ul>
<p>48 kHz, 16-bit stereo works out to about 1.5 Mbit/s, or roughly 11 MB per minute. A one-hour interview in stereo WAV is around 650 MB.</p>
<h2>What M4A is</h2>
<p>M4A is an MPEG-4 audio container, usually holding AAC, a lossy codec. AAC uses a psychoacoustic model to discard detail your ears are unlikely to notice, reducing size dramatically. At 128 kbps stereo, a minute is about 1 MB, more than ten times smaller than WAV. For speech, AAC around 96 to 128 kbps is generally transparent to most listeners.</p>
<h2>Side by side</h2>
<div class="table-scroll"><table>
<tr><th></th><th>WAV</th><th>M4A (AAC)</th></tr>
<tr><td>Compression</td><td>None, lossless</td><td>Lossy</td></tr>
<tr><td>Size per minute (stereo)</td><td>About 10 to 11 MB</td><td>About 1 MB at 128 kbps</td></tr>
<tr><td>Re-editing</td><td>No quality loss</td><td>Each re-encode loses a little</td></tr>
<tr><td>Best for</td><td>Masters, editing, archiving</td><td>Sharing, messaging, uploads, listening</td></tr>
<tr><td>Compatibility</td><td>Universal in editors</td><td>Universal on phones and players</td></tr>
</table></div>
<h2>Why generation loss matters</h2>
<p>Each time you decode a lossy file, edit it and encode it again, the codec discards a bit more. One round is usually inaudible; several rounds create swirly highs and smeared transients. So the rule is simple: stay lossless while you are still working, and encode to a lossy format once, at the end.</p>
<h2>Which to pick in common situations</h2>
<ul>
<li><b>Sending a cleaned voice memo</b>: M4A.</li>
<li><b>Podcast episode you will finish in another editor</b>: WAV, then encode the final upload once.</li>
<li><b>Karaoke track for your phone</b>: M4A. For recording a cover elsewhere: WAV.</li>
<li><b>Interview for transcription</b>: either works; M4A is easier to email.</li>
<li><b>Archiving important recordings</b>: WAV.</li>
</ul>
<h2>Exporting from SoundLayers</h2>
<p>The Export button offers M4A, which is free, and lossless WAV, which is part of Pro. Every export is checked after it is written, and the sheet confirms <b>Export Ready</b>. For video projects there is a third route: the video is exported with your edited sound while the picture is kept untouched, without re-encoding, so you avoid a second round of video compression too.</p>
<h2>A note on peaks</h2>
<p>Lossy encoding can push peaks slightly above their original level. If your audio is limited right up to 0 dBFS, the M4A may clip on playback. Keep the limiter ceiling around -1 dB before exporting M4A.</p>""",
     faq=[("Is WAV better quality than M4A?", "WAV is lossless, so it keeps every sample. A good-bitrate M4A usually sounds the same to most listeners, but WAV is better for editing because it does not lose quality when processed again."),
          ("How big is a WAV file?", "At 48 kHz, 16-bit stereo, about 11 MB per minute. An M4A at 128 kbps is about 1 MB per minute."),
          ("Should I convert an M4A to WAV to improve it?", "No. Converting a lossy file to WAV does not restore lost detail. It only prevents further losses during later editing.")],
     related=["podcast-audio", "karaoke-track", "record-better-audio-on-phone"]),
dict(key="record-better-audio-on-phone", kind="k3", lang="en", path="/guides/record-better-audio-on-phone/",
     title="How to Record Better Audio on Your Android Phone",
     desc="Practical tips to record better audio on an Android phone: mic position and distance, levels, rooms, wind, handling noise, external mics and the right settings.",
     h1="How to record better audio on your phone",
     intro="Most bad phone audio is caused before any editing starts. These habits cost nothing and make a bigger difference than any plugin or preset.",
     img="waveform",
     body="""<h2>1. Know where your microphones are</h2>
<p>Phones have two or more mics, usually a small hole at the bottom edge and one at the top or near the camera. Which one is used depends on the app and mode: voice recording typically uses the bottom mic, video often uses the top or several at once. Find the holes on your model and keep fingers, cases and screen protectors away from them.</p>
<h2>2. Distance is everything</h2>
<p>Sound level falls by about 6 dB each time the distance doubles, while room noise stays the same. Moving from 1 m to 25 cm makes the voice roughly 12 dB louder relative to the background, which is more than most noise reduction can achieve cleanly.</p>
<ul>
<li><b>Voice-over and podcast</b>: 10 to 20 cm, slightly off to the side to avoid plosives.</li>
<li><b>Interview</b>: 30 to 50 cm from the person speaking, closer to them than to you.</li>
<li><b>Meeting</b>: centre of the table, equal distances to everyone.</li>
</ul>
<h2>3. Set a healthy level</h2>
<p>Aim for normal speech peaking around -12 dBFS, with loud laughs staying below -3 dBFS. Too quiet, and you raise the phone's own noise when you boost it later; too loud, and peaks clip. Clipping flattens the top of the waveform into distortion that cannot be undone. If your recording app shows a meter, watch it during a test sentence. Speak at the volume you will use, not more quietly because you are testing.</p>
<h2>4. Choose the room</h2>
<p>Hard, empty rooms add echo that makes speech sound distant and is hard to remove later. Soft furnishings absorb it. A bedroom with a bed, curtains and a wardrobe full of clothes is often the best studio in a home. Avoid kitchens, bathrooms, stairwells and glass-walled offices. Switch off fans, fridges and air conditioning for the take if possible.</p>
<h2>5. Stop handling noise</h2>
<p>Every touch of the phone body goes straight into the mic as a thump. Place the phone on a soft surface, use a small tripod or stand, and put it down before you start talking. On a desk, a folded towel under the phone stops keyboard and pen noise travelling through the wood.</p>
<h2>6. Deal with wind outdoors</h2>
<p>Turn your back to the wind so your body shelters the phone, look for a wall or doorway, and keep the phone closer to the speaker. An external mic with a furry windscreen is the real fix for windy shoots.</p>
<h2>7. Consider an external mic</h2>
<p>A clip-on lavalier on the speaker's chest, about a hand's width below the chin, keeps the distance constant even when they move. It is the single best upgrade for interviews and vlogs. Check that your phone accepts the connector you buy, USB-C or a wireless receiver.</p>
<h2>8. Record room tone</h2>
<p>Before the first sentence, record ten seconds of silence. It shows you exactly what the background sounds like and gives an editor material to fill gaps naturally.</p>
<h2>9. Settings that matter</h2>
<ul>
<li>Record at 48 kHz where you have the choice; it matches video and leaves room for full-band processing.</li>
<li>Turn on airplane mode or Do Not Disturb to avoid interference and notification sounds.</li>
<li>Check free storage and battery before long recordings.</li>
</ul>
<h2>10. Then fix the rest</h2>
<p>Even good recordings pick up a bus going past. SoundLayers lets you record audio and video in the app, then run Voice Cleanup to split the voice from the background into separate layers you can balance. With a well-made recording, the AI has far less to guess, and the result sounds more natural. Results always vary with the recording, which is exactly why these habits pay off.</p>""",
     faq=[("How close should I hold my phone when recording my voice?", "For voice-overs and podcasts, about 10 to 20 cm from your mouth, slightly to the side. For interviews, 30 to 50 cm from the person speaking."),
          ("What recording level should I aim for?", "Normal speech peaking around -12 dBFS, with the loudest moments staying below about -3 dBFS so nothing clips."),
          ("Is an external microphone worth it?", "For interviews, vlogs and windy locations, yes. A lavalier keeps the mic close to the speaker, which improves the voice-to-noise ratio more than any processing.")],
     related=["how-to-remove-background-noise", "wind-noise", "interview-recording"]),
dict(key="ai-voice-cleanup-vs-noise-reduction", kind="k3", lang="en", path="/guides/ai-voice-cleanup-vs-noise-reduction/",
     title="AI Voice Cleanup vs Classic Noise Reduction: The Difference",
     desc="How classic spectral noise reduction and AI voice enhancement differ, why AI handles changing noise better, the artifacts of each and when to use which method.",
     h1="AI voice cleanup vs classic noise reduction",
     intro="Both promise cleaner speech, but they work in very different ways. Understanding the difference helps you pick the right tool and recognise when a result has gone too far.",
     img="presets",
     body="""<h2>Classic noise reduction</h2>
<p>Traditional DSP noise reduction is usually spectral subtraction or a close relative. It splits the audio into many narrow frequency bands, short slice by short slice. During a pause it measures how loud the noise is in each band, the noise profile. Then, everywhere in the file, it turns down bands that are not much louder than that profile.</p>
<p>This works well when the noise is <b>steady</b>: hiss, a fan, a fridge, constant air conditioning. It is fast, predictable and light on processing. It has limits:</p>
<ul>
<li><b>Changing noise</b> like traffic, wind, rain or dishes does not match a fixed profile, so some passes through and some voice gets removed.</li>
<li><b>Musical noise</b>: when pushed hard, random leftover bits of noise form a watery, twinkling artifact.</li>
<li><b>Thin voice</b>: wherever voice and noise share a band, the voice is reduced too.</li>
</ul>
<h2>AI voice cleanup</h2>
<p>AI speech enhancement models are neural networks trained on huge numbers of examples of clean speech mixed with noise. Instead of asking "which bands are noisy?", they ask "what would the voice alone sound like?" and estimate it directly, moment by moment. Because they have learned what speech is, they can follow noise that changes and keep voice detail even where noise overlaps it.</p>
<p>They have their own failure modes. Pushed too far, or on very noisy input, speech can sound slightly synthetic, consonants can soften, and quiet words can be mistaken for noise. Other voices are a special case: to a speech model, a person in the background is also speech.</p>
<h2>Side by side</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Classic DSP</th><th>AI cleanup</th></tr>
<tr><td>Steady noise</td><td>Good</td><td>Very good</td></tr>
<tr><td>Changing noise</td><td>Weak</td><td>Good</td></tr>
<tr><td>Typical artifact</td><td>Musical noise, thinness</td><td>Synthetic or softened speech when pushed</td></tr>
<tr><td>Processing cost</td><td>Very low</td><td>Higher, depends on the model and phone</td></tr>
<tr><td>Best for</td><td>Hiss, hum, quick fixes</td><td>Street, wind, rooms, mixed noise</td></tr>
</table></div>
<h2>Model size and bandwidth</h2>
<p>Not all AI models are equal. A full-band model at 48 kHz keeps the whole audible range, including the air above 8 kHz. Lighter models work at 16 kHz, which limits audio to 8 kHz but runs faster. In SoundLayers you can see this on the preset sheet: Voice Cleanup uses a full-band 48 kHz model, while Voice Focus runs GTCRN 16 kHz with a Fast mode toggle and the note "Fast mode: speech band up to 8 kHz". For voice notes and meetings the lighter option is perfectly intelligible; for podcasts and voice-overs, the full band sounds more natural.</p>
<h2>Why layers change the trade-off</h2>
<p>Most tools give you one output and a strength knob. SoundLayers keeps what the model removed as a separate <b>Background Residual</b> layer next to <b>Enhanced Speech</b>. If the voice starts to sound processed, you blend some residual back in rather than re-running at lower strength. The free version also includes DSP noise reduction, so you can compare both approaches on the same recording.</p>
<h2>Which to use</h2>
<ul>
<li><b>Light, steady hiss</b>: DSP noise reduction, or a gentle low-pass filter, is often enough.</li>
<li><b>Street, wind, cafe or household noise</b>: AI cleanup.</li>
<li><b>Hum plus rumble</b>: AI cleanup, then a high-pass filter.</li>
<li><b>Other people talking</b>: speaker separation rather than noise reduction.</li>
</ul>
<p>Whatever you choose, compare Before and After at equal loudness and stop when the noise stops distracting, not when it is gone. Results vary with the recording.</p>""",
     faq=[("Is AI noise removal always better than traditional noise reduction?", "Not always. For steady hiss, classic DSP reduction works well and is lighter. AI cleanup shines on changing noise like traffic, wind and household sounds."),
          ("What is musical noise?", "A watery, twinkling artifact left behind when spectral noise reduction is pushed too hard. Using less reduction, or AI cleanup, avoids it."),
          ("Why does a 16 kHz model sound less bright?", "A 16 kHz model can only reproduce frequencies up to 8 kHz. Speech stays intelligible, but the airy top end of the voice is missing compared with a full-band 48 kHz model.")],
     related=["voice-cleanup", "how-to-remove-background-noise", "audio-effects"]),
dict(key="on-device-audio-privacy", kind="k3", lang="en", path="/guides/on-device-audio-privacy/",
     title="On-Device Audio Processing: Why Privacy Matters for Recordings",
     desc="What happens to recordings in cloud audio tools versus on-device AI, what audio can reveal, and privacy habits for interviews, meetings and voice notes.",
     h1="On-device audio processing and privacy",
     intro="A voice recording can reveal far more than its words. This guide explains the difference between cloud and on-device processing and gives simple habits to keep recordings private.",
     img="detection",
     body="""<h2>What a recording can reveal</h2>
<p>Audio is rich personal data. Beyond what is said, a recording can contain:</p>
<ul>
<li><b>Voices</b>, which are biometric and can identify people.</li>
<li><b>Names, numbers and plans</b> mentioned in passing in meetings and interviews.</li>
<li><b>Health and emotional cues</b> in tone, breathing and pace.</li>
<li><b>Location clues</b> such as announcements, church bells, traffic or a specific workplace's sounds.</li>
<li><b>Other people</b> who never agreed to be recorded at all.</li>
</ul>
<h2>Cloud processing: what changes</h2>
<p>When you use an online tool, the file is uploaded to a server, processed, and the result sent back. That brings questions you have to answer by reading the provider's terms: Is the file stored, and for how long? Is it used to train models? Who can access it? In which country is it held? Is an account linking it to you? For a song you want to turn into karaoke, this may not matter much. For a source interview, a therapy session note or a board meeting, it matters a lot. It may also conflict with your employer's or client's data rules.</p>
<h2>On-device processing: what changes</h2>
<p>With on-device AI, the model is part of the app and runs on your phone's processor. The audio never needs to leave the device. That removes the upload, the server storage and the account from the picture entirely. It also means the tools keep working without a connection, on a train, abroad or in a building with no signal.</p>
<p>SoundLayers is built this way: it cleans and separates sound with AI that runs entirely on your device. Nothing is uploaded, there is no account, and every tool works offline. Recordings stay on the device, the app does not collect data, and editing needs no internet connection. The models it uses, such as GTCRN for speech enhancement, Spleeter for music and YAMNet for sound detection, are open-source and run locally.</p>
<h2>How to verify for yourself</h2>
<ol>
<li>Read the privacy section of the app's store listing and its privacy policy.</li>
<li>Put the phone in airplane mode and run a full job: import, process, export. If it completes, nothing was sent for processing.</li>
<li>Check the app's permissions in Android settings and grant only what the task needs, such as the microphone for recording.</li>
</ol>
<h2>Good privacy habits for recordings</h2>
<ul>
<li><b>Get consent</b> before recording meetings, interviews and calls. Laws differ by place; some require everyone's agreement.</li>
<li><b>Record only what you need</b>, and stop the recording when the relevant part is over.</li>
<li><b>Keep the original separate</b> from edited exports, and delete both when you no longer need them.</li>
<li><b>Be careful when sharing</b>: an exported file sent through a messenger or cloud drive leaves the device at that point. Share it deliberately.</li>
<li><b>Lock your phone</b> and use device encryption, which modern Android phones enable by default.</li>
<li><b>Mind background voices</b>: if bystanders are audible in something you publish, lower them or cut the section.</li>
</ul>
<h2>Privacy and quality are not a trade-off</h2>
<p>On-device models used to be much weaker than server models. Modern speech and music models are efficient enough to run on a phone, with options like a lighter fast mode for older devices. The phone does the work, the file stays with you, and you decide if and when it goes anywhere.</p>""",
     faq=[("Does on-device processing mean my audio is never uploaded?", "For the processing itself, yes: the model runs on your phone. Once you share an exported file through a messenger or cloud service, it leaves the device at that point."),
          ("How can I check that an app works offline?", "Turn on airplane mode and run a complete job, from import to export. If it finishes, the processing happened on the device."),
          ("Do I need consent to record other people?", "In many places, yes. Laws differ, so the safest habit is to tell people you are recording and get their agreement first.")],
     related=["offline-audio-editor", "meeting-recording", "interview-recording"]),
]
