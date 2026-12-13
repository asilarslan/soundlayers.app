# English UI strings for soundlayers.app (SoundLayers: AI Audio Editor, Android, com.asilarslan.soundlayers).
# Only claims from the Google Play listing or the real app screens; no invented ratings, quotes, user numbers or prices.

HOME = dict(
    name="English", locale="en_US", badge="en", badge_alt="Get it on Google Play", lang_label="Language",
    hubs=dict(k1="/tools/", k2="/uses/", k3="/guides/", t1="/vocal-remover/", t2="/audio-trimmer/"),
    title="SoundLayers: AI Audio Editor to Clean Voice & Separate Sound",
    desc=("Remove background noise from voice, split speakers into layers and separate vocals from music on Android. "
          "On-device AI: nothing is uploaded, no account, works offline."),
    manifest_desc="On-device AI audio editor for Android, plus a free online vocal remover and audio trimmer.",
    nav=dict(k1="Tools", k2="Use cases", k3="Guides", t1="Free vocal remover", get="Get the app"),
    emoji="🎧",
    eyebrow="On-device AI audio editor for Android",
    h1="Clean any voice. Separate every sound.",
    sub=("SoundLayers removes traffic, wind and room noise from speech, gives every speaker a layer and splits songs "
         "into vocals and instrumental. The AI runs on your phone: nothing is uploaded and every tool works offline."),
    compat="Free on Google Play · optional Pro subscription · Android phones",
    qr="Scan with your phone camera to get the app",
    gallery_h2="Real layers, not just a filter",
    gallery_lead="Every tool creates layers you can mute, solo and rebalance while the recording plays.",
    gallery=[("voice-cleanup", "Voice Cleanup", "voice-cleanup"), ("speakers", "Speaker Layers", "speaker-layers"),
             ("music", "Vocals & Instrumental", "music-separation"), ("detection", "Detected Sounds", "sound-detection"),
             ("presets", "Voice Focus", "voice-cleanup"), ("export", "Export Ready", "video-sound-cleanup")],
    k1_h2="Tools", k1_lead="What each tool does, which recordings it suits and how to get the best result.",
    k2_h2="Use cases", k2_lead="Podcasts, interviews, meetings, windy outdoor clips, videos, lectures and karaoke.",
    k3_h2="Guides",
    tools_h2="Free audio tools",
    t1_h2="Free online vocal remover", t1_p="Make a quick karaoke version of a stereo song, right in your browser.", t1_btn="Remove vocals",
    t2_h2="Free audio trimmer", t2_p="Cut, fade and normalize an audio file and download a WAV. Nothing is uploaded.", t2_btn="Trim audio",
    how_h2="How it works",
    steps=[("Import or record", "Open audio or video from your files or gallery, or record audio and video in the app."),
           ("Pick a preset", "Clean Voice, Podcast Voice, Outdoor Recording, Voice Focus, Speaker Layers or music separation."),
           ("Get real layers", "Enhanced Speech and Background Residual, one layer per speaker, or Vocals and Instrumental."),
           ("Mix while it plays", "Mute, solo and adjust each layer, compare Before and After, add EQ, gate or compressor."),
           ("Export", "Save M4A or lossless WAV, or a video with your edited sound. Every export is checked.")],
    features_h2="What you get",
    features=[("Voice Cleanup", "Removes traffic, wind, rain, hum and room noise with a full-band 48 kHz AI model."),
              ("Speaker Layers", "One layer per person in meetings, interviews and podcasts, plus a background layer."),
              ("Overlapping voices", "When people talk at the same time, an on-device model pulls the voices apart."),
              ("Music separation", "Vocals and Instrumental on your phone, for karaoke tracks or Instrumental Focus."),
              ("Sound detection", "Speech, music, vehicles, animals, nature and everyday sounds marked on the timeline."),
              ("Pro editing", "5-band EQ, high-pass and low-pass filters, noise gate, compressor, limiter and fades.")],
    shots_h2="Inside the app",
    shots_alt=["Voice Cleanup with Enhanced Speech and Background Residual layers and a Before/After toggle",
               "Speaker Layers for a team meeting with one layer per speaker",
               "Music separation into Vocals and Instrumental layers",
               "Detected Sounds markers such as Speech on the timeline, and presets",
               "Voice Focus preset details: model, layers created, estimated time and device",
               "Export Ready confirmation after a verified export"],
    privacy_h2="Private by design",
    privacy_p="Your recordings stay on your device. SoundLayers does not collect data and needs no internet connection for editing.",
    privacy_points=["AI runs entirely on your phone", "Nothing is uploaded, no account",
                    "Every tool works offline", "No ads, no analytics, no tracking"],
    faq_h2="FAQ",
    faq=[("Can SoundLayers remove background noise from a voice recording?", "Yes. Voice Cleanup removes traffic, wind, rain, hum and room noise from speech. You get two real layers, Enhanced Speech and Background Residual, so you decide how much of the scene to keep."),
         ("Can it separate the people in a meeting or interview?", "Yes. Speaker Layers gives one layer per person for the parts where they speak, plus a background layer. The speaker count is detected automatically or set by you, and overlapping voices can be pulled apart."),
         ("Can I remove vocals from a song?", "Yes. Music separation splits a song into Vocals and Instrumental on your phone. Use Vocal Remover for a karaoke-style track or Instrumental Focus to push the band forward."),
         ("Does it work with videos?", "Yes. Import a video or record one in the app, edit the sound, and export the video with your edited sound. The picture is kept untouched, without re-encoding."),
         ("Is my audio uploaded?", "No. All processing runs on your device. There is no account, and editing needs no internet connection."),
         ("What is free and what is Pro?", "Recording, import, sound detection, DSP noise reduction, manual EQ and M4A export are free, and you can try every AI preset on the first 30 seconds of a recording. Pro unlocks full-length AI voice cleanup, speaker layers, music separation, video export, WAV export, dynamics and fades."),
         ("Is there an iPhone version?", "This site covers the Android app on Google Play. The free vocal remover and audio trimmer on this site work in any browser.")],
    cta_h2="Ready to hear the difference?",
    cta_p="Clean voices, speaker layers and music separation, all on your phone.",
    footer_app="App", footer_k1="Tools", footer_more="Use cases & guides", footer_legal="Legal",
    privacy="Privacy Policy", terms="Terms of Use", support="Support", copyright="SoundLayers",
    sticky="Get SoundLayers",
    home="Home", related="Keep reading", updated="Updated",
    inline_cta="Want to do this on your phone? SoundLayers does it with on-device AI, and nothing is uploaded.",
    back="Back to home",
    example="Screen from the SoundLayers app",
    hub=dict(
        k1=("SoundLayers Tools: Voice Cleanup, Speaker Layers, Vocal Remover", "Every tool in SoundLayers explained: AI voice cleanup, speaker layers, overlapping voices, music separation, sound detection, video sound and effects.",
            "Tools", "What each tool does and when to use it."),
        k2=("Clean Up Audio for Podcasts, Interviews, Meetings & Video", "How to clean and separate audio for podcasts, interviews, meeting recordings, windy outdoor clips, vlogs, lectures and karaoke tracks.",
            "Use cases", "Recipes for the recordings you actually make."),
        k3=("Audio Guides: Remove Noise, M4A vs WAV, Better Phone Recording", "Guides to better sound: removing background noise, M4A vs WAV, recording better audio on your phone, AI cleanup vs noise reduction and privacy.",
            "Guides", "Practical help for cleaner recordings."),
    ),
    t1=dict(
        title="Free Online Vocal Remover: Karaoke Track in Your Browser",
        desc="Free online vocal remover: make a karaoke version of a stereo song in your browser with center-channel cancellation. No upload, no sign-up, download as WAV.",
        h1="Free online vocal remover",
        intro="Choose a stereo song, and the tool cancels what sits in the center of the mix, which is usually the lead vocal. Everything runs in your browser, so your file is never uploaded.",
        pick="Choose a song",
        mode="Mode", modes={"karaoke": "Remove vocals (karaoke)", "center": "Keep center only (vocal preview)"},
        bass="Keep bass below (Hz)",
        empty="Your waveform appears here",
        play="Play", compare="Play original", download="Download WAV",
        working="Processing…", ready="Ready. Press Play to listen.",
        mono="This file is mono, so the left and right channels are identical and center cancellation would remove everything. Use a stereo file.",
        error="This file could not be decoded by your browser. Try MP3, M4A, WAV or OGG.",
        note="This vocal remover runs in your browser and your file is not uploaded. It works best on studio stereo mixes with a centered lead vocal.",
        upsell="Want real AI separation into Vocals and Instrumental? SoundLayers does it on your phone, with no upload.",
        body="""<h2>How this vocal remover works</h2>
<p>This tool uses a classic trick called center-channel cancellation. In most studio mixes the lead vocal is placed exactly in the middle, which means it is identical in the left and right channels. Instruments such as guitars, keyboards and backing vocals are often spread to the sides. If you subtract the right channel from the left, everything that is identical in both channels cancels out, and the centered vocal largely disappears.</p>
<p>The catch is that bass and kick drum are usually centered too, so they would vanish along with the voice. That is what the Keep bass slider is for: frequencies below the value you choose are kept from the original mix, so the groove survives. The Keep center only mode does the opposite and lets you hear roughly what was removed.</p>
<h2>When it works and when it doesn't</h2>
<div class="table-scroll"><table>
<tr><th>Recording</th><th>Result</th></tr>
<tr><td>Studio pop or rock mix with a centered vocal</td><td>Usually a good karaoke track</td></tr>
<tr><td>Vocals with heavy stereo reverb or doubled vocals</td><td>The dry voice goes, a ghostly echo remains</td></tr>
<tr><td>Live recordings and old mono-like mixes</td><td>Weak or uneven removal</td></tr>
<tr><td>Mono files</td><td>Does not work, everything cancels</td></tr>
</table></div>
<h2>Center cancellation vs AI separation</h2>
<p>Center cancellation only looks at where a sound sits in the stereo field, so it also removes any instrument that shares the center and leaves vocals that are spread wide. AI music separation works differently: a trained model recognizes what a voice sounds like and splits the song into a Vocals layer and an Instrumental layer, independent of panning. In SoundLayers this runs on your phone, and you can then mute, solo or rebalance both layers before export.</p>
<h2>Tips</h2>
<ul>
<li><b>Use the best source you have.</b> A WAV or high-bitrate file cancels more cleanly than a low-bitrate stream.</li>
<li><b>Start with Keep bass around 120 Hz</b> and raise it if the low end feels thin.</li>
<li><b>Only use music you have the right to use</b>, for example for private practice.</li>
</ul>""",
        faq=[("Is this vocal remover free?", "Yes. There is no sign-up and no limit. Download the result as a WAV file."),
             ("Is my song uploaded?", "No. The audio is decoded and processed with the Web Audio API inside your browser and never leaves your device."),
             ("Why can I still hear some vocals?", "Reverb, doubled vocals and backing vocals are often spread across the stereo field, so they don't cancel. AI separation handles those much better."),
             ("Does it work on videos?", "If your browser can decode the audio track of the file, yes. The download contains the processed audio only.")],
    ),
    t2=dict(
        title="Free Online Audio Trimmer: Cut, Fade & Normalize to WAV",
        desc="Free online audio trimmer: cut an audio file, add fade in and fade out, normalize the volume and download a WAV. Runs in your browser, nothing is uploaded.",
        h1="Free audio trimmer",
        intro="Choose an audio file, set the start and end, add fades and normalize the level. Everything happens in your browser, so your recording is never uploaded.",
        pick="Choose an audio file",
        empty="Your waveform appears here",
        start="Start", end="End", fade_in="Fade in", fade_out="Fade out", normalize="Normalize", off="Off",
        play="Play selection", download="Download WAV",
        working="Decoding…", selection="Selection",
        error="This file could not be decoded by your browser. Try MP3, M4A, WAV or OGG.",
        note="This trimmer runs in your browser and your file is not uploaded. The download is an uncompressed WAV file.",
        upsell="Need to remove noise, split speakers or export a video with clean sound? SoundLayers does it on your phone.",
        body="""<h2>How to trim an audio file</h2>
<ol class="checks">
<li><b>Choose a file</b> MP3, M4A, WAV, OGG and the audio of many video files work, as long as your browser can decode them.</li>
<li><b>Set start and end</b> Move the sliders; the highlighted part of the waveform is what you keep. Use Play selection to check the cut.</li>
<li><b>Add fades</b> A short fade in and fade out of half a second to one second removes clicks at the cut points and makes the clip start and end smoothly.</li>
<li><b>Normalize</b> Normalizing raises or lowers the whole clip so that its loudest peak lands at -1 or -3 dBFS. It does not change the balance inside the clip.</li>
<li><b>Download WAV</b> The result is an uncompressed WAV file that any editor or app can open.</li>
</ol>
<h2>Why WAV?</h2>
<p>WAV stores audio without compression, so trimming never adds another round of quality loss. The files are larger than MP3 or M4A: about 10 MB per minute for CD-quality stereo. If you need a smaller file for sharing, convert the finished WAV once at the very end.</p>
<div class="table-scroll"><table>
<tr><th>Format</th><th>Compression</th><th>Best for</th></tr>
<tr><td>WAV</td><td>None (lossless)</td><td>Editing, archiving, handing to another editor</td></tr>
<tr><td>M4A (AAC)</td><td>Lossy, efficient</td><td>Sharing, voice notes, podcasts</td></tr>
<tr><td>MP3</td><td>Lossy</td><td>Wide compatibility</td></tr>
</table></div>
<h2>Trimming vs cleaning</h2>
<p>A trimmer cuts time; it doesn't change what is inside the recording. If the problem is wind, traffic or a humming fridge under a voice, you need noise removal. SoundLayers separates the voice from the background with on-device AI and gives you both as layers, then lets you export M4A, WAV or a video with the edited sound.</p>""",
        faq=[("Is this audio trimmer free?", "Yes. There is no sign-up and no watermark. Download the result as a WAV file."),
             ("Is my file uploaded?", "No. It is decoded and processed in your browser and never leaves your device."),
             ("Can I export MP3?", "This tool exports WAV only, to avoid another round of compression. Any converter can turn the WAV into MP3 or M4A afterwards."),
             ("Is there a length limit?", "Only your device's memory. Very long recordings take more memory to decode in the browser.")],
    ),
    disclaimer="Results vary with the recording; no tool can guarantee that a sound is fully removed or isolated. Only process audio you have the right to use.",
    not_found=("Page not found", "This page doesn't exist. Try the free vocal remover or browse the guides."),
)
