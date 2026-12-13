# German UI strings for soundlayers.app (SoundLayers: AI Audio Editor, Android, com.asilarslan.soundlayers).
# Only claims from the Google Play listing or the real app screens; no invented ratings, quotes, user numbers or prices.
# App UI is English: in-app names (Voice Cleanup, Enhanced Speech, Speaker Layers ...) stay in English.

HOME = dict(
    name="Deutsch", locale="de_DE", badge="de", badge_alt="Jetzt bei Google Play", lang_label="Sprache",
    hubs=dict(k1="/de/funktionen/", k2="/de/anwendungen/", k3="/de/ratgeber/", t1="/de/gesang-entfernen/", t2="/de/audio-schneiden/"),
    title="SoundLayers: Hintergrundgeräusche entfernen & Stimme verbessern",
    desc=("Hintergrundgeräusche aus Sprache entfernen, Sprecher auf eigene Spuren legen und Gesang von Musik trennen – "
          "mit KI direkt auf deinem Android-Handy, ohne Upload."),
    manifest_desc="KI-Audio-Editor für Android, der auf dem Gerät arbeitet, plus kostenloser Online-Gesangsentferner und Audio-Schneider.",
    nav=dict(k1="Funktionen", k2="Anwendungen", k3="Ratgeber", t1="Gesang entfernen (gratis)", get="App holen"),
    emoji="🎧",
    eyebrow="KI-Audio-Editor für Android, direkt auf dem Gerät",
    h1="Jede Stimme sauber. Jedes Geräusch getrennt.",
    sub=("SoundLayers entfernt Verkehr, Wind und Raumhall aus Sprache, gibt jedem Sprecher eine eigene Spur und trennt Songs "
         "in Gesang und Instrumental. Die KI läuft auf deinem Handy: Nichts wird hochgeladen, jedes Werkzeug funktioniert offline."),
    compat="Kostenlos bei Google Play · optionales Pro-Abo · Android-Smartphones · App auf Englisch",
    qr="Mit der Handykamera scannen und die App holen",
    gallery_h2="Echte Spuren statt nur ein Filter",
    gallery_lead="Jedes Werkzeug erzeugt Spuren, die du während der Wiedergabe stummschalten, solo hören und neu mischen kannst.",
    gallery=[("voice-cleanup", "Voice Cleanup", "voice-cleanup"), ("speakers", "Speaker Layers", "speaker-layers"),
             ("music", "Vocals & Instrumental", "music-separation"), ("detection", "Detected Sounds", "sound-detection"),
             ("presets", "Voice Focus", "voice-cleanup"), ("export", "Export Ready", "video-sound-cleanup")],
    k1_h2="Funktionen", k1_lead="Was jedes Werkzeug macht, zu welchen Aufnahmen es passt und wie du das beste Ergebnis bekommst.",
    k2_h2="Anwendungen", k2_lead="Podcasts, Interviews, Meetings, windige Außenaufnahmen, Videos, Vorlesungen und Karaoke.",
    k3_h2="Ratgeber",
    tools_h2="Kostenlose Audio-Werkzeuge",
    t1_h2="Gesang entfernen – kostenlos online", t1_p="Mach in deinem Browser schnell eine Karaoke-Version eines Stereo-Songs.", t1_btn="Gesang entfernen",
    t2_h2="Audio schneiden – kostenlos online", t2_p="Audiodatei schneiden, ein- und ausblenden, normalisieren und als WAV laden. Nichts wird hochgeladen.", t2_btn="Audio schneiden",
    how_h2="So funktioniert's",
    steps=[("Importieren oder aufnehmen", "Öffne Audio oder Video aus deinen Dateien oder der Galerie, oder nimm Audio und Video direkt in der App auf."),
           ("Preset wählen", "Clean Voice, Podcast Voice, Outdoor Recording, Voice Focus, Speaker Layers oder Musiktrennung."),
           ("Echte Spuren erhalten", "Enhanced Speech und Background Residual, eine Spur pro Sprecher oder Vocals und Instrumental."),
           ("Beim Abspielen mischen", "Jede Spur stummschalten, solo hören und anpassen, Before und After vergleichen, EQ, Gate oder Kompressor hinzufügen."),
           ("Exportieren", "Als M4A oder verlustfreies WAV speichern, oder als Video mit bearbeitetem Ton. Jeder Export wird geprüft.")],
    features_h2="Das bekommst du",
    features=[("Voice Cleanup", "Entfernt Verkehr, Wind, Regen, Brummen und Raumgeräusche mit einem Vollband-KI-Modell bei 48 kHz."),
              ("Speaker Layers", "Eine Spur pro Person in Meetings, Interviews und Podcasts, plus eine Hintergrundspur."),
              ("Überlappende Stimmen", "Wenn Menschen gleichzeitig sprechen, trennt ein Modell auf dem Gerät die Stimmen voneinander."),
              ("Musiktrennung", "Vocals und Instrumental auf dem Handy, für Karaoke-Tracks oder Instrumental Focus."),
              ("Geräuscherkennung", "Sprache, Musik, Fahrzeuge, Tiere, Natur und Alltagsgeräusche als Marker auf der Zeitleiste."),
              ("Pro-Bearbeitung", "5-Band-EQ, Hoch- und Tiefpassfilter, Noise Gate, Kompressor, Limiter und Fades.")],
    shots_h2="Einblick in die App",
    shots_alt=["Voice Cleanup mit den Spuren Enhanced Speech und Background Residual und Before/After-Umschalter",
               "Speaker Layers für ein Team-Meeting mit einer Spur pro Sprecher",
               "Musiktrennung in die Spuren Vocals und Instrumental",
               "Detected Sounds-Marker wie Speech auf der Zeitleiste und Presets",
               "Details zum Preset Voice Focus: Modell, erzeugte Spuren, geschätzte Dauer und Gerät",
               "Export Ready-Bestätigung nach einem geprüften Export"],
    privacy_h2="Datenschutz von Anfang an",
    privacy_p="Deine Aufnahmen bleiben auf deinem Gerät. SoundLayers sammelt keine Daten und braucht zum Bearbeiten keine Internetverbindung.",
    privacy_points=["Die KI läuft komplett auf deinem Handy", "Kein Upload, kein Konto",
                    "Jedes Werkzeug funktioniert offline", "Keine Werbung, keine Analyse, kein Tracking"],
    faq_h2="Häufige Fragen",
    faq=[("Kann SoundLayers Hintergrundgeräusche aus einer Sprachaufnahme entfernen?", "Ja. Voice Cleanup entfernt Verkehr, Wind, Regen, Brummen und Raumgeräusche aus Sprache. Du bekommst zwei echte Spuren, Enhanced Speech und Background Residual, und entscheidest selbst, wie viel von der Umgebung hörbar bleibt."),
         ("Kann die App die Personen in einem Meeting oder Interview trennen?", "Ja. Speaker Layers legt für jede Person eine eigene Spur mit den Stellen an, an denen sie spricht, plus eine Hintergrundspur. Die Anzahl der Sprecher wird automatisch erkannt oder von dir festgelegt, und überlappende Stimmen lassen sich auseinanderziehen."),
         ("Kann ich Gesang aus einem Song entfernen?", "Ja. Die Musiktrennung teilt einen Song auf deinem Handy in Vocals und Instrumental. Mit Vocal Remover bekommst du einen Karaoke-Track, mit Instrumental Focus rückst du die Band nach vorn."),
         ("Funktioniert das auch mit Videos?", "Ja. Importiere ein Video oder nimm eines in der App auf, bearbeite den Ton und exportiere das Video mit dem bearbeiteten Ton. Das Bild bleibt unverändert und wird nicht neu kodiert."),
         ("Wird mein Audio hochgeladen?", "Nein. Die gesamte Verarbeitung läuft auf deinem Gerät. Es gibt kein Konto, und zum Bearbeiten brauchst du keine Internetverbindung."),
         ("Was ist kostenlos und was ist Pro?", "Aufnahme, Import, Geräuscherkennung, DSP-Rauschunterdrückung, manueller EQ und M4A-Export sind kostenlos, und jedes KI-Preset kannst du an den ersten 30 Sekunden einer Aufnahme testen. Pro schaltet KI-Voice-Cleanup in voller Länge, Speaker Layers, Musiktrennung, Video-Export, WAV-Export, Dynamik und Fades frei."),
         ("Gibt es eine iPhone-Version?", "Diese Website behandelt die Android-App bei Google Play. Der kostenlose Gesangsentferner und der Audio-Schneider auf dieser Website funktionieren in jedem Browser.")],
    cta_h2="Bereit, den Unterschied zu hören?",
    cta_p="Saubere Stimmen, Sprecherspuren und Musiktrennung, alles auf deinem Handy.",
    footer_app="App", footer_k1="Funktionen", footer_more="Anwendungen & Ratgeber", footer_legal="Rechtliches",
    privacy="Datenschutzerklärung", terms="Nutzungsbedingungen", support="Support", copyright="SoundLayers",
    sticky="SoundLayers holen",
    home="Startseite", related="Weiterlesen", updated="Aktualisiert",
    inline_cta="Willst du das auf dem Handy machen? SoundLayers erledigt es mit KI auf dem Gerät, und nichts wird hochgeladen.",
    back="Zurück zur Startseite",
    example="Screenshot aus der SoundLayers-App",
    hub=dict(
        k1=("SoundLayers Funktionen: Stimme verbessern, Sprecher, Gesang", "Alle Werkzeuge von SoundLayers erklärt: KI-Stimmbereinigung, Sprecherspuren, überlappende Stimmen, Musiktrennung, Geräuscherkennung und Videoton.",
            "Funktionen", "Was jedes Werkzeug macht und wann du es einsetzt."),
        k2=("Audio bereinigen für Podcast, Interview, Meeting und Video", "So bereinigst und trennst du Audio für Podcasts, Interviews, Meeting-Aufnahmen, windige Außenaufnahmen, Vlogs, Vorlesungen und Karaoke-Tracks.",
            "Anwendungen", "Rezepte für die Aufnahmen, die du wirklich machst."),
        k3=("Audio-Ratgeber: Rauschen entfernen, M4A vs. WAV, Handy-Aufnahme", "Ratgeber für besseren Klang: Hintergrundgeräusche entfernen, M4A vs. WAV, bessere Aufnahmen mit dem Handy, KI vs. Rauschunterdrückung, Datenschutz.",
            "Ratgeber", "Praktische Hilfe für sauberere Aufnahmen."),
    ),
    t1=dict(
        title="Gesang entfernen online: Karaoke-Version kostenlos im Browser",
        desc="Gesang aus einem Song entfernen, kostenlos online: Karaoke-Version eines Stereo-Songs per Mittenkanal-Auslöschung. Ohne Upload, ohne Anmeldung, als WAV laden.",
        h1="Gesang entfernen – kostenlos online",
        intro="Wähle einen Stereo-Song, und das Tool löscht aus, was in der Mitte des Mixes liegt – meist die Leadstimme. Alles läuft in deinem Browser, deine Datei wird nie hochgeladen.",
        pick="Song auswählen",
        mode="Modus", modes={"karaoke": "Gesang entfernen (Karaoke)", "center": "Nur Mitte behalten (Gesangsvorschau)"},
        bass="Bass behalten unter (Hz)",
        empty="Hier erscheint deine Wellenform",
        play="Abspielen", compare="Original abspielen", download="WAV herunterladen",
        working="Wird verarbeitet…", ready="Fertig. Tippe auf Abspielen zum Anhören.",
        mono="Diese Datei ist mono: Linker und rechter Kanal sind identisch, die Mittenauslöschung würde also alles entfernen. Nimm eine Stereo-Datei.",
        error="Dein Browser konnte diese Datei nicht dekodieren. Probier MP3, M4A, WAV oder OGG.",
        note="Dieser Gesangsentferner läuft in deinem Browser, deine Datei wird nicht hochgeladen. Am besten klappt es mit Studio-Stereomixen, bei denen die Leadstimme mittig liegt.",
        upsell="Willst du echte KI-Trennung in Vocals und Instrumental? SoundLayers macht das auf deinem Handy, ohne Upload.",
        body="""<h2>So funktioniert dieser Gesangsentferner</h2>
<p>Das Tool nutzt einen klassischen Trick, die Mittenkanal-Auslöschung. In den meisten Studiomixen liegt die Leadstimme genau in der Mitte, sie ist also im linken und rechten Kanal identisch. Instrumente wie Gitarren, Keyboards und Backgroundgesang sind dagegen oft zur Seite verteilt. Zieht man den rechten Kanal vom linken ab, löscht sich alles aus, was in beiden Kanälen gleich ist – und die mittige Stimme verschwindet weitgehend.</p>
<p>Der Haken: Bass und Bassdrum liegen meist ebenfalls in der Mitte und würden mit der Stimme verschwinden. Dafür gibt es den Regler „Bass behalten“: Frequenzen unterhalb des gewählten Werts werden aus dem Originalmix übernommen, damit der Groove erhalten bleibt. Der Modus „Nur Mitte behalten“ macht das Gegenteil und lässt dich ungefähr hören, was entfernt wurde.</p>
<h2>Wann es funktioniert und wann nicht</h2>
<div class="table-scroll"><table>
<tr><th>Aufnahme</th><th>Ergebnis</th></tr>
<tr><td>Pop- oder Rock-Studiomix mit mittiger Stimme</td><td>Meist ein brauchbarer Karaoke-Track</td></tr>
<tr><td>Gesang mit viel Stereohall oder gedoppelten Stimmen</td><td>Die trockene Stimme verschwindet, ein geisterhaftes Echo bleibt</td></tr>
<tr><td>Live-Aufnahmen und alte, fast monoartige Mixe</td><td>Schwache oder ungleichmäßige Entfernung</td></tr>
<tr><td>Mono-Dateien</td><td>Funktioniert nicht, alles löscht sich aus</td></tr>
</table></div>
<h2>Mittenauslöschung vs. KI-Trennung</h2>
<p>Die Mittenauslöschung achtet nur darauf, wo ein Klang im Stereobild liegt. Sie entfernt also auch jedes Instrument in der Mitte und lässt breit verteilten Gesang stehen. KI-Musiktrennung arbeitet anders: Ein trainiertes Modell erkennt, wie eine Stimme klingt, und teilt den Song unabhängig vom Panning in eine Vocals- und eine Instrumental-Spur. In SoundLayers läuft das auf deinem Handy, und du kannst beide Spuren vor dem Export stummschalten, solo hören oder neu gewichten.</p>
<h2>Tipps</h2>
<ul>
<li><b>Nimm die beste Quelle, die du hast.</b> Eine WAV- oder hochbitratige Datei löscht sauberer aus als ein Stream mit niedriger Bitrate.</li>
<li><b>Starte mit „Bass behalten“ bei etwa 120 Hz</b> und erhöhe den Wert, wenn der Tiefbass dünn klingt.</li>
<li><b>Nutze nur Musik, für die du die Rechte hast</b>, zum Beispiel zum privaten Üben.</li>
</ul>""",
        faq=[("Ist dieser Gesangsentferner kostenlos?", "Ja. Ohne Anmeldung und ohne Limit. Das Ergebnis lädst du als WAV-Datei herunter."),
             ("Wird mein Song hochgeladen?", "Nein. Das Audio wird mit der Web Audio API in deinem Browser dekodiert und verarbeitet und verlässt dein Gerät nie."),
             ("Warum höre ich noch Reste vom Gesang?", "Hall, gedoppelte Stimmen und Backgroundgesang sind oft über das Stereobild verteilt und löschen sich deshalb nicht aus. KI-Trennung kommt damit deutlich besser zurecht."),
             ("Funktioniert das mit Videos?", "Wenn dein Browser die Tonspur der Datei dekodieren kann, ja. Der Download enthält nur das bearbeitete Audio.")],
    ),
    t2=dict(
        title="Audio schneiden online: kürzen, ausblenden und normalisieren",
        desc="Audio schneiden, kostenlos online: Audiodatei kürzen, ein- und ausblenden, Lautstärke normalisieren und als WAV laden. Läuft im Browser, ohne Upload.",
        h1="Audio schneiden – kostenlos online",
        intro="Wähle eine Audiodatei, setze Anfang und Ende, füge Fades hinzu und normalisiere den Pegel. Alles passiert in deinem Browser, deine Aufnahme wird nie hochgeladen.",
        pick="Audiodatei auswählen",
        empty="Hier erscheint deine Wellenform",
        start="Anfang", end="Ende", fade_in="Einblenden", fade_out="Ausblenden", normalize="Normalisieren", off="Aus",
        play="Auswahl abspielen", download="WAV herunterladen",
        working="Wird dekodiert…", selection="Auswahl",
        error="Dein Browser konnte diese Datei nicht dekodieren. Probier MP3, M4A, WAV oder OGG.",
        note="Dieser Audio-Schneider läuft in deinem Browser, deine Datei wird nicht hochgeladen. Der Download ist eine unkomprimierte WAV-Datei.",
        upsell="Willst du Rauschen entfernen, Sprecher trennen oder ein Video mit sauberem Ton exportieren? SoundLayers macht das auf deinem Handy.",
        body="""<h2>So schneidest du eine Audiodatei</h2>
<ol class="checks">
<li><b>Datei wählen</b> MP3, M4A, WAV, OGG und die Tonspur vieler Videodateien funktionieren, solange dein Browser sie dekodieren kann.</li>
<li><b>Anfang und Ende setzen</b> Verschiebe die Regler; der markierte Teil der Wellenform bleibt erhalten. Mit „Auswahl abspielen“ prüfst du den Schnitt.</li>
<li><b>Fades hinzufügen</b> Ein kurzes Ein- und Ausblenden von einer halben bis einer Sekunde verhindert Klicks an den Schnittstellen und lässt den Clip weich beginnen und enden.</li>
<li><b>Normalisieren</b> Beim Normalisieren wird der ganze Clip so angehoben oder abgesenkt, dass die lauteste Spitze bei -1 oder -3 dBFS liegt. Das Verhältnis innerhalb des Clips bleibt gleich.</li>
<li><b>WAV herunterladen</b> Das Ergebnis ist eine unkomprimierte WAV-Datei, die jeder Editor und jede App öffnen kann.</li>
</ol>
<h2>Warum WAV?</h2>
<p>WAV speichert Audio ohne Kompression, Schneiden verursacht also keinen weiteren Qualitätsverlust. Die Dateien sind größer als MP3 oder M4A: etwa 10 MB pro Minute bei Stereo in CD-Qualität. Brauchst du eine kleinere Datei zum Teilen, wandle die fertige WAV erst ganz am Ende einmal um.</p>
<div class="table-scroll"><table>
<tr><th>Format</th><th>Kompression</th><th>Ideal für</th></tr>
<tr><td>WAV</td><td>Keine (verlustfrei)</td><td>Bearbeiten, Archivieren, Weitergabe an einen anderen Editor</td></tr>
<tr><td>M4A (AAC)</td><td>Verlustbehaftet, effizient</td><td>Teilen, Sprachnotizen, Podcasts</td></tr>
<tr><td>MP3</td><td>Verlustbehaftet</td><td>Breite Kompatibilität</td></tr>
</table></div>
<h2>Schneiden vs. Bereinigen</h2>
<p>Ein Audio-Schneider kürzt die Zeit, er verändert aber nicht, was in der Aufnahme steckt. Liegt unter einer Stimme Wind, Verkehr oder ein brummender Kühlschrank, brauchst du Geräuschentfernung. SoundLayers trennt die Stimme mit KI auf dem Gerät vom Hintergrund, gibt dir beides als Spuren und exportiert anschließend M4A, WAV oder ein Video mit dem bearbeiteten Ton.</p>""",
        faq=[("Ist dieser Audio-Schneider kostenlos?", "Ja. Ohne Anmeldung und ohne Wasserzeichen. Das Ergebnis lädst du als WAV-Datei herunter."),
             ("Wird meine Datei hochgeladen?", "Nein. Sie wird in deinem Browser dekodiert und verarbeitet und verlässt dein Gerät nie."),
             ("Kann ich MP3 exportieren?", "Dieses Tool exportiert nur WAV, um eine weitere Kompressionsrunde zu vermeiden. Jeder Konverter kann die WAV danach in MP3 oder M4A umwandeln."),
             ("Gibt es eine Längenbegrenzung?", "Nur den Speicher deines Geräts. Sehr lange Aufnahmen brauchen beim Dekodieren im Browser mehr Arbeitsspeicher.")],
    ),
    disclaimer="Die Ergebnisse hängen von der Aufnahme ab; kein Werkzeug kann garantieren, dass ein Geräusch vollständig entfernt oder isoliert wird. Bearbeite nur Audio, für das du die Rechte hast.",
    not_found=("Seite nicht gefunden", "Diese Seite gibt es nicht. Probier den kostenlosen Gesangsentferner oder stöbere in den Ratgebern."),
)
