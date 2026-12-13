# German content pages for soundlayers.app (see PAGES_SPEC.md). App UI is English; in-app names stay in English.
# Only facts from the spec; results vary with the recording.

PAGES = [
dict(key="voice-cleanup", kind="k1", lang="de", path="/de/funktionen/stimme-verbessern/",
     title="Stimme verbessern: Hintergrundgeräusche aus Sprache entfernen",
     desc="Stimme verbessern mit KI auf dem Handy: Verkehr, Wind, Regen, Brummen und Raumgeräusche aus Sprache entfernen und den Rest als eigene Spur behalten.",
     h1="Stimme verbessern mit Voice Cleanup",
     intro="Voice Cleanup trennt Sprache von allem, was nicht dazugehört: Verkehr, Wind, Regen, Brummen und Raumgeräusche. Statt eines starren Filters bekommst du zwei echte Spuren und entscheidest selbst, wie viel Umgebung hörbar bleibt.",
     img="voice-cleanup",
     body="""<h2>Was Voice Cleanup macht</h2>
<p>Die meisten Sprachaufnahmen entstehen nicht im Studio, sondern in der Küche, im Auto, auf dem Gehweg oder im Besprechungsraum. Das Mikrofon im Handy nimmt dabei alles auf: das Brummen des Kühlschranks, vorbeifahrende Autos, Wind am Gehäuse, den Hall kahler Wände. Voice Cleanup nutzt ein Vollband-KI-Modell mit 48 kHz, das gelernt hat, wie menschliche Sprache klingt. Es zieht die Stimme heraus und legt alles andere auf eine zweite Spur.</p>
<p>Das Ergebnis sind zwei Spuren: <b>Enhanced Speech</b> („Voice cleaned by the on-device model“) und <b>Background Residual</b> („Everything the voice model removed“). Weil der Hintergrund nicht einfach gelöscht wird, kannst du ihn leise beimischen. Ein Interview auf dem Markt klingt dann immer noch nach Markt, nur steht die Stimme klar im Vordergrund.</p>
<h2>Die Presets im Überblick</h2>
<div class="table-scroll"><table>
<tr><th>Preset</th><th>Geeignet für</th></tr>
<tr><td>Clean Voice</td><td>Sprachnotizen, Erklärvideos, allgemeine Sprachaufnahmen</td></tr>
<tr><td>Podcast Voice</td><td>Moderation und Gespräche, die nah und gleichmäßig klingen sollen</td></tr>
<tr><td>Outdoor Recording</td><td>Aufnahmen draußen mit Wind, Verkehr oder Regen</td></tr>
<tr><td>Voice Focus</td><td>Stimme vorne, Szene hinten, etwa bei Reportagen und Vlogs</td></tr>
</table></div>
<p>Jedes Preset hat eine dokumentierte Signalkette. Im Preset-Blatt siehst du vor dem Start, welches Modell läuft (zum Beispiel „GTCRN 16 kHz“), welche Spuren entstehen und wie lange die Verarbeitung auf deinem Gerät voraussichtlich dauert. Mit dem Fast mode arbeitet das Modell im Sprachband bis 8 kHz, was für reine Sprache oft völlig reicht.</p>
<h2>Schritt für Schritt in der App</h2>
<ol>
<li>Importiere eine Audio- oder Videodatei aus deinen Dateien oder der Galerie, oder nimm direkt in der App auf.</li>
<li>Wähle unter „Presets“ eines der Voice-Cleanup-Presets und prüfe im Blatt Modell und geschätzte Dauer.</li>
<li>Nach der Verarbeitung erscheinen unter „Sound Layers“ die Spuren Enhanced Speech und Background Residual.</li>
<li>Spiel die Aufnahme ab und stell den Background Residual zum Beispiel auf -14 dB, statt ihn ganz stummzuschalten. Mit dem Before/After-Umschalter vergleichst du sofort mit dem Original.</li>
<li>Exportiere als M4A zum Teilen oder als verlustfreies WAV zur Weiterbearbeitung.</li>
</ol>
<h2>Welche Aufnahmen sich eignen</h2>
<p>Am besten funktioniert Voice Cleanup, wenn die Stimme deutlich lauter ist als der Hintergrund. Gleichmäßige Geräusche wie Lüfter, Brummen oder Straßenrauschen lassen sich meist sehr gut abtrennen. Schwieriger wird es, wenn der Störer selbst Sprache ist, etwa Gespräche am Nebentisch, oder wenn die Stimme durch starken Wind übersteuert wurde. Die Ergebnisse hängen immer von der Aufnahme ab, und nicht jedes Geräusch lässt sich vollständig entfernen.</p>
<h2>Tipps für das beste Ergebnis</h2>
<ul>
<li><b>Nicht zu aggressiv mischen:</b> Ein Hauch Hintergrund klingt natürlicher als absolute Stille zwischen den Sätzen.</li>
<li><b>Danach nachformen:</b> Ein Hochpassfilter um 80 Hz und ein leichter Kompressor machen die bereinigte Stimme gleichmäßiger.</li>
<li><b>Erst testen:</b> In der kostenlosen Version kannst du jedes KI-Preset an den ersten 30 Sekunden einer Aufnahme ausprobieren.</li>
</ul>
<p>SoundLayers verarbeitet alles auf deinem Handy. Deine Aufnahme wird nicht hochgeladen, und auch ohne Internetverbindung funktioniert jedes Werkzeug.</p>
<h2>Häufige Fragen aus der Praxis</h2>
<p>Klingt die bereinigte Stimme etwas dünn, hilft oft schon, den Background Residual um ein paar dB anzuheben, statt nachträglich mit dem EQ zu arbeiten. Und wenn du eine Aufnahme mehrfach bearbeiten willst, exportiere den Zwischenstand als WAV, damit keine zusätzliche Kompression ins Spiel kommt.</p>""",
     faq=[("Wie kann ich meine Stimme in einer Aufnahme verbessern?", "Mit Voice Cleanup trennst du die Stimme vom Hintergrund. Du erhältst die Spuren Enhanced Speech und Background Residual und mischst den Hintergrund so leise, wie du möchtest."),
          ("Wird der Hintergrund komplett gelöscht?", "Nein, er landet auf der Spur Background Residual. Du kannst ihn stummschalten oder leise beimischen. Wie sauber die Trennung ist, hängt von der Aufnahme ab."),
          ("Ist Voice Cleanup kostenlos?", "Jedes KI-Preset lässt sich kostenlos an den ersten 30 Sekunden testen. KI-Voice-Cleanup in voller Länge gehört zu Pro.")],
     related=["ai-voice-cleanup-vs-noise-reduction", "how-to-remove-background-noise", "podcast-audio"]),

dict(key="speaker-layers", kind="k1", lang="de", path="/de/funktionen/sprecher-trennen/",
     title="Sprecher trennen: Eine Tonspur pro Person in Gespräch & Meeting",
     desc="Sprecher in Aufnahmen trennen: Meetings, Interviews und Podcasts bekommen eine Spur pro Person plus Hintergrund. Lautstärke jedes Sprechers einzeln regeln.",
     h1="Sprecher trennen mit Speaker Layers",
     intro="Speaker Layers legt für jede Person in einer Aufnahme eine eigene Spur an, dazu eine Hintergrundspur. So regelst du leise und laute Sprecher einzeln, statt mit einem einzigen Lautstärkeregler zu kämpfen.",
     img="speakers",
     body="""<h2>Das Problem: Alle Stimmen auf einer Spur</h2>
<p>Wer ein Gespräch mit einem einzigen Handy aufnimmt, kennt das: Die Person direkt neben dem Mikrofon ist viel zu laut, die am anderen Ende des Tisches kaum zu verstehen. In einer normalen Aufnahme stecken alle Stimmen in derselben Spur. Drehst du lauter, wird auch der laute Sprecher noch lauter, und das Rauschen gleich mit.</p>
<h2>So funktioniert Speaker Layers</h2>
<p>Speaker Layers analysiert die Aufnahme und erkennt, wer wann spricht. Für jede Person entsteht eine eigene Spur, etwa <b>Speaker 1</b>, <b>Speaker 2</b> und <b>Speaker 3</b>, jeweils mit dem Untertitel „The parts where this person speaks“. Dazu kommt eine Hintergrundspur. Die Anzahl der Sprecher erkennt die App automatisch, du kannst sie aber auch selbst festlegen, wenn du genau weißt, wie viele Personen beteiligt waren.</p>
<p>Jede Spurkarte hat eine Wellenform, einen S-Knopf für Solo, einen Lautsprecher-Knopf zum Stummschalten und einen Gain-Regler in dB. So hebst du den leisen Gast um +4 dB an und senkst den lauten Moderator um -2 dB, während die Aufnahme läuft.</p>
<h2>Wofür sich das eignet</h2>
<ul>
<li><b>Meetings:</b> Beiträge einzelner Teilnehmer gezielt anheben oder einen Teilnehmer für eine Zusammenfassung solo anhören.</li>
<li><b>Interviews:</b> Fragen und Antworten ausgleichen, wenn nur ein Mikrofon zwischen euch lag.</li>
<li><b>Podcasts:</b> Mehrere Hosts auf ein gleichmäßiges Niveau bringen, auch wenn nur eine Aufnahme existiert.</li>
</ul>
<h2>Schritt für Schritt</h2>
<ol>
<li>Importiere die Aufnahme oder nimm sie in der App auf.</li>
<li>Starte unter „Presets“ Speaker Layers. Im Preset-Blatt steht zum Beispiel „Speaker Layers · GTCRN 16 kHz“ samt geschätzter Dauer für dein Gerät.</li>
<li>Lass die Sprecherzahl automatisch erkennen oder gib sie vor.</li>
<li>Hör jeden Sprecher per Solo kurz an und gleiche die Pegel mit den Gain-Reglern an.</li>
<li>Senke bei Bedarf die Hintergrundspur ab und vergleiche mit Before/After.</li>
<li>Exportiere als M4A, WAV oder als Video mit dem bearbeiteten Ton.</li>
</ol>
<h2>Wenn Stimmen sich überlappen</h2>
<p>Speaker Layers ordnet die Stellen zu, an denen eine Person spricht. Reden zwei Menschen gleichzeitig, kommt ein zusätzliches Modell auf dem Gerät ins Spiel, das überlappende Stimmen auseinanderzieht: entweder zwei Stimmen in einem Moment oder zwei bis drei Personen, die die ganze Zeit sprechen. Wie gut das gelingt, hängt davon ab, wie unterschiedlich die Stimmen klingen und wie stark der Hintergrund ist.</p>
<h2>Tipps für die Aufnahme</h2>
<p>Leg das Handy möglichst in die Mitte zwischen alle Sprecher und auf eine weiche Unterlage, damit Tischgeräusche nicht übertragen werden. Bitte die Teilnehmer, sich nicht ständig ins Wort zu fallen. Und ganz wichtig: Hol dir vor der Aufnahme das Einverständnis aller Beteiligten.</p>
<p>SoundLayers erledigt die Sprechertrennung komplett auf deinem Handy, ohne Upload und ohne Konto.</p>
<h2>Sprecherzahl richtig wählen</h2>
<p>Die automatische Erkennung ist ein guter Start. Wenn du aber weißt, dass genau zwei Personen gesprochen haben, gib diese Zahl vor. Das verhindert, dass eine Stimme, die mal laut und mal leise klingt, auf zwei Spuren verteilt wird. Umgekehrt gilt: Wenn ein kurzer Zwischenruf einer dritten Person fehlt, erhöhe die Sprecherzahl um eins und lass die Analyse erneut laufen. Hör danach besonders die Übergänge zwischen zwei Sprechern per Solo an, denn dort zeigt sich am schnellsten, ob die Zuordnung stimmt.</p>""",
     faq=[("Wie viele Sprecher erkennt Speaker Layers?", "Die Anzahl wird automatisch erkannt, du kannst sie aber auch selbst festlegen. In der App siehst du dann eine Spur pro Person plus eine Hintergrundspur."),
          ("Kann ich einen Sprecher stummschalten?", "Ja. Jede Sprecherspur hat einen Knopf zum Stummschalten, einen Solo-Knopf und einen Gain-Regler in dB."),
          ("Werden meine Meeting-Aufnahmen hochgeladen?", "Nein. Die Analyse läuft auf deinem Gerät, und zum Bearbeiten brauchst du keine Internetverbindung.")],
     related=["overlapping-voices", "meeting-recording", "interview-recording"]),

dict(key="overlapping-voices", kind="k1", lang="de", path="/de/funktionen/ueberlappende-stimmen-trennen/",
     title="Überlappende Stimmen trennen: Wenn alle gleichzeitig reden",
     desc="Überlappende Stimmen trennen: Ein KI-Modell auf dem Handy zieht Stimmen auseinander, wenn zwei oder drei Personen gleichzeitig sprechen. So nutzt du es richtig.",
     h1="Überlappende Stimmen trennen",
     intro="Wenn zwei Menschen gleichzeitig reden, verschmelzen ihre Stimmen in der Aufnahme zu einem schwer verständlichen Durcheinander. Ein Modell auf deinem Handy kann diese Stimmen auseinanderziehen und auf getrennte Spuren legen.",
     img="speakers",
     body="""<h2>Warum Überlappungen so schwierig sind</h2>
<p>Klassische Rauschunterdrückung unterscheidet zwischen Stimme und Nicht-Stimme. Bei gleichzeitigem Sprechen hilft das nicht weiter, denn beide Signale sind Sprache, im gleichen Frequenzbereich und oft ähnlich laut. Auch eine einfache Sprechererkennung stößt an Grenzen: Sie kann einen Abschnitt nur einer Person zuordnen, nicht zwei gleichzeitig.</p>
<p>Genau hier setzt die Trennung überlappender Stimmen an. Ein auf Sprachtrennung trainiertes Modell erkennt die Merkmale einzelner Stimmen, etwa Tonhöhe, Klangfarbe und Sprechrhythmus, und zieht sie in getrennte Signale auseinander.</p>
<h2>Zwei typische Situationen</h2>
<div class="table-scroll"><table>
<tr><th>Situation</th><th>Beispiel</th></tr>
<tr><td>Zwei Stimmen in einem Moment</td><td>Jemand fällt ins Wort, zwei Personen antworten gleichzeitig, kurzes Lachen über einen Satz</td></tr>
<tr><td>Zwei bis drei Personen sprechen durchgehend</td><td>Lebhafte Diskussion, Gespräch am Küchentisch, Podcast ohne klare Redepausen</td></tr>
</table></div>
<p>SoundLayers deckt beide Fälle ab. Das Modell läuft vollständig auf dem Gerät, deine Aufnahme verlässt also das Handy nicht.</p>
<h2>So gehst du vor</h2>
<ol>
<li>Importiere die Aufnahme oder nimm sie in der App auf.</li>
<li>Starte Speaker Layers und lege fest, wie viele Personen sprechen, oder lass die Anzahl automatisch erkennen.</li>
<li>Nutze die Trennung überlappender Stimmen für die Passagen, in denen gleichzeitig gesprochen wird.</li>
<li>Hör jede Speaker-Spur per Solo an. An den kritischen Stellen merkst du schnell, ob die Trennung sauber ist.</li>
<li>Gleiche die Lautstärken mit den Gain-Reglern an und schalte bei Bedarf eine Stimme stumm.</li>
<li>Vergleiche mit Before/After und exportiere als M4A oder WAV.</li>
</ol>
<h2>Was du realistisch erwarten kannst</h2>
<p>Die Trennung funktioniert am besten, wenn die Stimmen deutlich verschieden klingen, zum Beispiel eine tiefe und eine hohe Stimme, und wenn wenig Hintergrundlärm dazukommt. Ähnliche Stimmen, starker Hall oder laute Musik im Hintergrund machen es schwerer. Leichte Artefakte, etwa ein Rest der anderen Stimme, können bleiben. Die Ergebnisse variieren mit der Aufnahme, eine perfekte Trennung kann kein Werkzeug garantieren.</p>
<h2>Kombinieren mit Voice Cleanup</h2>
<p>Ist die Aufnahme zusätzlich verrauscht, lohnt sich eine Reihenfolge: Erst den Hintergrund mit Voice Cleanup reduzieren, dann die Stimmen trennen. Weniger Störgeräusch bedeutet für das Trennmodell weniger Verwechslungsgefahr.</p>
<h2>Tipps, um Überlappungen zu vermeiden</h2>
<ul>
<li><b>Klare Gesprächsregeln:</b> Kurze Pausen zwischen den Beiträgen machen jede spätere Bearbeitung leichter.</li>
<li><b>Mikrofonabstand:</b> Alle Personen etwa gleich weit vom Handy, damit keine Stimme die andere überdeckt.</li>
<li><b>Ruhiger Raum:</b> Teppich, Vorhänge und Polstermöbel reduzieren Hall, der Stimmen verschmiert.</li>
<li><b>Einverständnis:</b> Sag allen Beteiligten vor dem Start, dass aufgenommen wird.</li>
</ul>
<h2>Ergebnis prüfen wie ein Profi</h2>
<p>Hör die getrennten Spuren nicht nur am Stück, sondern gezielt an den Stellen, an denen gleichzeitig gesprochen wurde. Schalte dafür eine Speaker-Spur auf Solo und spring per Wellenform an die kritische Passage. Klingt eine Stimme dort abgehackt oder dumpf, senke die andere Spur nicht komplett ab, sondern nur um einige dB. Ein leiser Rest der zweiten Stimme fällt im fertigen Mix kaum auf, eine plötzlich verschwundene Silbe dagegen schon. Mit Undo und Redo kannst du verschiedene Einstellungen gefahrlos vergleichen, und der Before/After-Umschalter zeigt dir jederzeit, wie das Original klang.</p>""",
     faq=[("Kann man zwei gleichzeitig sprechende Stimmen trennen?", "Ja, ein Modell auf dem Gerät zieht überlappende Stimmen auseinander: zwei Stimmen in einem Moment oder zwei bis drei Personen, die durchgehend sprechen. Das Ergebnis hängt von der Aufnahme ab."),
          ("Wie viele Personen kann die Trennung auseinanderhalten?", "Bei durchgehendem gleichzeitigem Sprechen sind zwei bis drei Personen vorgesehen. Für Gespräche mit klaren Redewechseln nutzt du Speaker Layers."),
          ("Bleiben Reste der anderen Stimme?", "Das kann passieren, besonders bei ähnlichen Stimmen oder viel Hall. Mit den Gain-Reglern kannst du solche Reste oft unauffällig machen.")],
     related=["speaker-layers", "interview-recording", "voice-cleanup"]),

dict(key="music-separation", kind="k1", lang="de", path="/de/funktionen/gesang-und-musik-trennen/",
     title="Gesang und Musik trennen: Vocals und Instrumental auf dem Handy",
     desc="Gesang und Musik trennen auf dem Handy: Songs in Vocals und Instrumental aufteilen, Karaoke-Tracks mit Vocal Remover erstellen oder die Band nach vorn holen.",
     h1="Gesang und Musik trennen",
     intro="Die Musiktrennung teilt einen Song in zwei Spuren: Vocals und Instrumental. Daraus machst du einen Karaoke-Track, eine A-cappella-Übungsspur oder einen Mix, in dem die Band im Vordergrund steht.",
     img="music",
     body="""<h2>Wie KI-Musiktrennung funktioniert</h2>
<p>Ein fertiger Song ist eine Mischung: Gesang, Gitarren, Schlagzeug und Bass liegen alle in derselben Stereodatei. Ältere Verfahren versuchen, die Stimme über ihre Position im Stereobild zu entfernen, und scheitern, sobald Gesang breit gemischt oder ein Instrument ebenfalls mittig ist. Ein KI-Modell geht anders vor: Es hat gelernt, wie Gesang klingt, und trennt ihn unabhängig vom Panning vom Rest.</p>
<p>SoundLayers nutzt dafür das Open-Source-Modell Spleeter im 2-Stem-Modus, in der App als „Spleeter 2-stem (Balanced)“ angezeigt. Es entstehen zwei Spuren: <b>Vocals</b> („Separated singing and voice“) und <b>Instrumental</b> („Everything except the vocals“). Die Trennung läuft auf deinem Handy, der Song wird nicht hochgeladen.</p>
<h2>Vocal Remover oder Instrumental Focus</h2>
<div class="table-scroll"><table>
<tr><th>Modus</th><th>Was passiert</th><th>Typischer Einsatz</th></tr>
<tr><td>Vocal Remover</td><td>Gesang wird weitgehend ausgeblendet</td><td>Karaoke, Mitsingen, eigene Gesangsaufnahme über das Playback</td></tr>
<tr><td>Instrumental Focus</td><td>Band rückt nach vorn, Gesang tritt zurück</td><td>Instrument heraushören, Begleitung üben</td></tr>
</table></div>
<p>Weil du echte Spuren bekommst, bist du nicht an diese zwei Varianten gebunden. Du kannst die Vocals auf -10 dB absenken, statt sie ganz zu entfernen, als Orientierungsstimme beim Üben. Oder du schaltest Instrumental stumm und hörst nur die Stimme, um den Text herauszuhören.</p>
<h2>Schritt für Schritt</h2>
<ol>
<li>Importiere den Song aus deinen Dateien oder hole die Tonspur aus einem Video in der Galerie.</li>
<li>Starte unter „Presets“ die Musiktrennung, zum Beispiel Vocal Remover.</li>
<li>Unter „Sound Layers“ erscheinen Vocals und Instrumental. Mit S hörst du jede Spur solo.</li>
<li>Passe die Gain-Regler an und vergleiche mit Before/After.</li>
<li>Exportiere als M4A zum Abspielen oder als WAV, wenn du die Spur in einem anderen Programm weiterbearbeiten willst.</li>
</ol>
<h2>Was das Ergebnis beeinflusst</h2>
<ul>
<li><b>Qualität der Quelle:</b> Eine WAV- oder hochwertige Datei liefert sauberere Spuren als ein stark komprimierter Mitschnitt.</li>
<li><b>Hall und Effekte:</b> Starker Hall auf der Stimme kann als leiser Schatten in der Instrumentalspur bleiben.</li>
<li><b>Chöre und Backgroundgesang:</b> Werden meist der Vocals-Spur zugeordnet, auch wenn du sie lieber im Playback hättest.</li>
<li><b>Instrumente mit Gesangscharakter:</b> Ein singendes Saxofon oder eine Leadgitarre kann teilweise bei den Vocals landen.</li>
</ul>
<p>Die Ergebnisse variieren je nach Song. Eine vollständig saubere Trennung ist nicht bei jeder Aufnahme möglich.</p>
<h2>Rechte beachten</h2>
<p>Trenne nur Musik, die du nutzen darfst, etwa für privates Üben oder eigene Produktionen. Wer ein Instrumental veröffentlichen möchte, braucht in der Regel die Erlaubnis der Rechteinhaber.</p>
<h2>Ideen für die getrennten Spuren</h2>
<p>Mit der Instrumental-Spur kannst du zu einem Song singen oder rappen und deine eigene Stimme in einem anderen Programm darüberlegen. Die Vocals-Spur eignet sich zum Heraushören von Texten, Harmonien oder Atemstellen, wenn du einen Song einstudierst. Musiker nutzen Instrumental Focus, um eine Begleitung genauer zu hören. Willst du die Spuren später weiterbearbeiten, exportiere sie als WAV, damit beim nächsten Speichern keine zusätzliche Kompression entsteht. Für das reine Anhören unterwegs reicht M4A völlig. Und wenn dir eine Spur zu hart klingt, gleicht ein sanfter EQ oder ein Tiefpass Kanten oft schon gut aus.</p>""",
     faq=[("Wie trenne ich Gesang und Musik auf dem Handy?", "Importiere den Song in SoundLayers und starte die Musiktrennung. Du erhältst die Spuren Vocals und Instrumental, die du einzeln regeln und exportieren kannst."),
          ("Welches Modell wird verwendet?", "Die App nutzt das Open-Source-Modell Spleeter im 2-Stem-Modus, das direkt auf dem Gerät läuft."),
          ("Ist die Musiktrennung kostenlos?", "Du kannst jedes KI-Preset kostenlos an den ersten 30 Sekunden testen. Musiktrennung in voller Länge gehört zu Pro.")],
     related=["karaoke-track", "m4a-vs-wav", "audio-effects"]),

dict(key="sound-detection", kind="k1", lang="de", path="/de/funktionen/geraeusche-erkennen/",
     title="Geräusche erkennen: Sprache, Musik & Lärm auf der Zeitleiste",
     desc="Geräusche in Aufnahmen erkennen: Sprache, Musik, Fahrzeuge, Tiere, Natur und Alltagsgeräusche werden auf dem Handy als Marker auf der Zeitleiste angezeigt.",
     h1="Geräusche in Aufnahmen erkennen",
     intro="Die Geräuscherkennung zeigt dir, was in einer Aufnahme steckt, bevor du sie bearbeitest. Sprache, Musik, Fahrzeuge, Tiere, Natur und Alltagsgeräusche erscheinen als Marker auf der Zeitleiste.",
     img="detection",
     body="""<h2>Wozu Geräuscherkennung gut ist</h2>
<p>Bei einer langen Aufnahme weißt du oft nicht mehr genau, wo das Hupen war, wann der Hund gebellt hat oder an welcher Stelle Musik im Hintergrund lief. Statt alles von vorn bis hinten anzuhören, lässt du die App die Aufnahme analysieren. Das Ergebnis ist eine Art Inhaltsverzeichnis für den Ton: Du siehst auf einen Blick, wo gesprochen wird und wo Störgeräusche auftreten.</p>
<p>SoundLayers nutzt dafür das Open-Source-Modell YAMNet, das auf eine große Zahl von Alltagsgeräuschen trainiert wurde. Die Analyse läuft auf deinem Gerät, die Aufnahme wird nicht hochgeladen.</p>
<h2>So sieht das in der App aus</h2>
<p>Im Bereich <b>Detected Sounds</b> erscheinen Chips wie „Speech 0:00–0:06 85%“. Das bedeutet: Zwischen Sekunde 0 und 6 wurde Sprache erkannt, mit einer Sicherheit von 85 Prozent. Die gleichen Marker siehst du auf der Wellenform. Tippst du auf einen Marker, springt die Wiedergabe genau an diese Stelle.</p>
<p>Wichtig zu wissen: Erkannte Geräusche sind Marker auf der Zeitleiste. In der App steht dazu der Hinweis „Detected sounds are timeline markers. Only the layers above can be muted or adjusted.“ Die Erkennung selbst entfernt also nichts. Zum Bearbeiten brauchst du echte Spuren, die zum Beispiel Voice Cleanup oder die Musiktrennung erzeugen.</p>
<h2>Erkannte Kategorien</h2>
<ul>
<li><b>Sprache:</b> wo jemand redet, auch leise im Hintergrund</li>
<li><b>Musik:</b> Radio, Hintergrundmusik, Gesang</li>
<li><b>Fahrzeuge:</b> Autos, Motorräder, Züge, Hupen</li>
<li><b>Tiere:</b> Hunde, Vögel, Katzen</li>
<li><b>Natur:</b> Wind, Regen, Wasser</li>
<li><b>Alltagsgeräusche:</b> Türen, Geschirr, Schritte, Tastaturen</li>
</ul>
<h2>Praktische Anwendungen</h2>
<ol class="checks">
<li><b>Vor dem Bereinigen</b> Prüfe, welche Störer vorkommen. Viel Wind spricht für das Preset Outdoor Recording, viel Fremdsprache eher für Speaker Layers.</li>
<li><b>Schnelles Navigieren</b> Spring direkt zu den Sprechstellen in einer langen Aufnahme, statt zu spulen.</li>
<li><b>Musik im Hintergrund finden</b> Hintergrundmusik in einem Video kann Probleme beim Veröffentlichen machen. Die Marker zeigen dir, wo sie vorkommt.</li>
<li><b>Ergebnis kontrollieren</b> Hör nach dem Bereinigen gezielt die Stellen an, an denen vorher Fahrzeuge oder Tiere markiert waren.</li>
</ol>
<h2>Schritt für Schritt</h2>
<ol>
<li>Importiere eine Audio- oder Videodatei oder nimm direkt in der App auf.</li>
<li>Lass die Geräuscherkennung laufen und sieh dir die Detected Sounds an.</li>
<li>Tippe auf einen Marker, um die Stelle anzuhören.</li>
<li>Wähle anhand der Ergebnisse ein passendes Preset und bearbeite die entstandenen Spuren.</li>
</ol>
<p>Die Prozentwerte sind Schätzungen des Modells. Bei leisen oder sich überlagernden Geräuschen kann die Erkennung danebenliegen oder etwas übersehen. Die Geräuscherkennung gehört zum kostenlosen Funktionsumfang von SoundLayers.</p>
<h2>Die Marker richtig lesen</h2>
<p>Ein hoher Prozentwert bedeutet, dass das Modell sich bei der Einordnung sicher ist, nicht dass das Geräusch besonders laut ist. Ein leiser Hund im Hintergrund kann daher mit hoher Sicherheit erkannt werden, ein lautes, aber ungewöhnliches Geräusch dagegen mit niedriger. Überlappen sich mehrere Geräusche, etwa Sprache und Verkehr, können für denselben Zeitraum mehrere Marker erscheinen. Nutze die Marker deshalb als Wegweiser und hör an den markierten Stellen kurz selbst hinein, bevor du über die weitere Bearbeitung entscheidest. Gerade bei langen Aufnahmen sparst du so viel Zeit beim Suchen.</p>""",
     faq=[("Kann die App Geräusche in einer Aufnahme automatisch erkennen?", "Ja. Sprache, Musik, Fahrzeuge, Tiere, Natur und Alltagsgeräusche werden als Marker auf der Zeitleiste angezeigt. Ein Tipp auf den Marker springt an die Stelle."),
          ("Entfernt die Geräuscherkennung auch Geräusche?", "Nein. Erkannte Geräusche sind nur Marker. Stummschalten oder anpassen kannst du nur Spuren, etwa aus Voice Cleanup oder der Musiktrennung."),
          ("Ist die Geräuscherkennung kostenlos?", "Ja, die Geräuscherkennung ist Teil der kostenlosen Version.")],
     related=["voice-cleanup", "how-to-remove-background-noise", "vlog-video-sound"]),

dict(key="video-sound-cleanup", kind="k1", lang="de", path="/de/funktionen/video-ton-verbessern/",
     title="Video-Ton verbessern: Rauschen aus Videos entfernen am Handy",
     desc="Video-Ton verbessern auf dem Handy: Rauschen und Störgeräusche aus Videos entfernen und das Video mit neuem Ton exportieren, ohne das Bild neu zu kodieren.",
     h1="Video-Ton verbessern",
     intro="Ein gutes Bild mit schlechtem Ton wirkt unprofessionell, umgekehrt verzeiht man viel. Mit SoundLayers bereinigst du die Tonspur eines Videos und exportierst es mit dem neuen Ton, während das Bild unverändert bleibt.",
     img="export",
     body="""<h2>Warum Video-Ton so oft enttäuscht</h2>
<p>Handykameras liefern heute beeindruckende Bilder, doch das Mikrofon ist ein winziges Bauteil im Gehäuse. Es nimmt Wind, Verkehr, Hall und das Klappern des Handys gleich mit auf. Viele Zuschauer brechen ein Video eher wegen schlechten Tons ab als wegen eines leicht unscharfen Bildes. Die gute Nachricht: Den Ton kannst du nachträglich deutlich verbessern.</p>
<h2>Was beim Export passiert</h2>
<p>Viele Videobearbeitungen kodieren beim Speichern das komplette Video neu. Das kostet Zeit und kann die Bildqualität verschlechtern. SoundLayers ersetzt beim Video-Export nur die Tonspur. Das Bild wird unverändert übernommen, ohne Neukodierung. Nach dem Schreiben prüft die App jeden Export, und am Ende siehst du „Export Ready“ mit einem Häkchen.</p>
<h2>Schritt für Schritt</h2>
<ol>
<li>Importiere das Video aus deiner Galerie oder nimm es direkt in der App auf. Im Projekt steht dann zum Beispiel „Street Interview 0:11“ mit Dauer und Typ.</li>
<li>Sieh dir unter Detected Sounds an, welche Störgeräusche vorkommen.</li>
<li>Wähle ein Preset: Outdoor Recording für Wind und Verkehr, Voice Focus für Stimme vorn und Szene hinten, Clean Voice für Innenaufnahmen.</li>
<li>Mische Enhanced Speech und Background Residual. Für Vlogs wirkt ein leiser Hintergrund meist natürlicher als völlige Stille.</li>
<li>Nutze bei Bedarf EQ, Kompressor und Limiter, damit die Stimme auch auf Handylautsprechern gut verständlich ist.</li>
<li>Tippe auf Export und wähle den Video-Export mit bearbeitetem Ton.</li>
</ol>
<h2>Typische Szenarien</h2>
<div class="table-scroll"><table>
<tr><th>Video</th><th>Problem</th><th>Ansatz</th></tr>
<tr><td>Straßeninterview</td><td>Verkehr, Passanten</td><td>Voice Focus, Background Residual leise beimischen</td></tr>
<tr><td>Vlog am Strand</td><td>Wind, Brandung</td><td>Outdoor Recording, danach Hochpassfilter</td></tr>
<tr><td>Tutorial in der Wohnung</td><td>Hall, Kühlschrankbrummen</td><td>Clean Voice, leichter Kompressor</td></tr>
<tr><td>Gespräch mit mehreren Personen</td><td>Unterschiedliche Lautstärken</td><td>Speaker Layers, Pegel angleichen</td></tr>
</table></div>
<h2>Grenzen</h2>
<p>Ist die Stimme im Original kaum hörbar oder durch Wind übersteuert, kann auch die beste Bereinigung nur begrenzt helfen. Laute Musik direkt neben dem Sprecher oder mehrere Gespräche gleichzeitig machen die Trennung ebenfalls schwerer. Die Ergebnisse hängen von der Aufnahme ab, ein vollständiges Entfernen jedes Geräuschs ist nicht garantiert.</p>
<h2>Tipps für den nächsten Dreh</h2>
<ul>
<li><b>Näher ran:</b> Halbe Distanz zum Sprecher bringt mehr als jede Nachbearbeitung.</li>
<li><b>Windschutz:</b> Mit dem Körper den Wind abschirmen oder ein kleines Ansteckmikrofon nutzen.</li>
<li><b>Ein paar Sekunden Stille:</b> Lass am Anfang kurz laufen, bevor jemand spricht. So hörst du später leichter, was Hintergrund ist.</li>
</ul>
<p>Der Video-Export ist Teil von SoundLayers Pro.</p>
<h2>Lautstärke für Handylautsprecher</h2>
<p>Viele Videos werden auf dem Handy ohne Kopfhörer angeschaut. Kleine Lautsprecher geben kaum Bässe wieder, dafür fallen schwankende Pegel sofort auf. Ein Kompressor mit moderater Einstellung sorgt dafür, dass leise Sätze nicht untergehen und laute Ausrufe nicht scheppern. Ein leichter Boost im Bereich von 2 bis 4 kHz verbessert die Verständlichkeit auf kleinen Lautsprechern, ein Hochpass entfernt Rumpeln, das ohnehin niemand hört. Prüfe das Ergebnis vor dem Export einmal über den Lautsprecher und einmal mit Kopfhörern. Klingt es auf beiden gut, bist du auf der sicheren Seite.</p>
<p>Tipp: Bearbeite bei langen Videos zuerst einen kurzen, typischen Ausschnitt, bis dir der Klang gefällt, und übertrage die Einstellungen dann auf das ganze Video.</p>""",
     faq=[("Wie verbessere ich den Ton eines Handyvideos?", "Importiere das Video in SoundLayers, bereinige die Tonspur mit einem Preset wie Outdoor Recording oder Voice Focus und exportiere das Video mit dem bearbeiteten Ton."),
          ("Verliert das Bild beim Export an Qualität?", "Nein. Das Bild wird unverändert übernommen und nicht neu kodiert. Nur die Tonspur wird ersetzt."),
          ("Ist der Video-Export kostenlos?", "Der Video-Export gehört zu Pro. Kostenlos sind unter anderem Import, Geräuscherkennung, DSP-Rauschunterdrückung und M4A-Export.")],
     related=["vlog-video-sound", "wind-noise", "voice-cleanup"]),

dict(key="audio-effects", kind="k1", lang="de", path="/de/funktionen/audio-effekte-equalizer/",
     title="Audio-Effekte am Handy: Equalizer, Kompressor, Noise Gate",
     desc="Audio-Effekte auf dem Handy richtig einsetzen: 5-Band-Equalizer, Hoch- und Tiefpass, Noise Gate, Kompressor, Limiter und Fades verständlich erklärt, mit Werten.",
     h1="Audio-Effekte: EQ, Kompressor, Gate und mehr",
     intro="Nach der Bereinigung kommt der Feinschliff. Mit Equalizer, Filtern, Noise Gate, Kompressor, Limiter und Fades machst du aus einer sauberen Stimme eine, die angenehm und gleichmäßig klingt.",
     img="waveform",
     body="""<h2>Die Werkzeuge im Überblick</h2>
<p>SoundLayers bietet einen 5-Band-Equalizer, Hoch- und Tiefpassfilter, ein Noise Gate, einen Kompressor, einen Limiter und Fades. Alle Effekte lassen sich während der Wiedergabe anpassen, und mit Before/After hörst du sofort, was sich verändert hat. Undo und Redo machen Experimente risikolos.</p>
<h2>Equalizer: Klangfarbe formen</h2>
<p>Ein Equalizer hebt oder senkt bestimmte Frequenzbereiche. Für Sprache haben sich ein paar Faustregeln bewährt:</p>
<div class="table-scroll"><table>
<tr><th>Bereich</th><th>Wirkung</th><th>Typischer Eingriff</th></tr>
<tr><td>unter 100 Hz</td><td>Rumpeln, Trittschall, Brummen</td><td>Absenken oder per Hochpass entfernen</td></tr>
<tr><td>200–400 Hz</td><td>Wärme, aber auch Dröhnen</td><td>Leicht absenken, wenn es dumpf klingt</td></tr>
<tr><td>2–5 kHz</td><td>Verständlichkeit, Präsenz</td><td>Leicht anheben für mehr Klarheit</td></tr>
<tr><td>6–8 kHz</td><td>Zischlaute</td><td>Absenken, wenn S-Laute scharf klingen</td></tr>
<tr><td>über 10 kHz</td><td>Luft, Glanz</td><td>Vorsichtig anheben</td></tr>
</table></div>
<p>Arbeite lieber mit kleinen Schritten von 2 bis 3 dB. Starke Anhebungen klingen schnell künstlich.</p>
<h2>Hochpass und Tiefpass</h2>
<p>Ein Hochpassfilter lässt nur Frequenzen oberhalb einer Grenze durch. Bei Sprache ist ein Wert um 80 Hz ein guter Start, bei tiefen Männerstimmen eher 60 Hz. Ein Tiefpass schneidet hohe Frequenzen ab und hilft gegen feines Zischen, sollte aber nicht zu tief angesetzt werden, sonst klingt die Stimme dumpf.</p>
<h2>Noise Gate</h2>
<p>Ein Noise Gate schaltet leise Passagen stumm, also die Pausen zwischen den Sätzen. Der Schwellwert sollte knapp über dem Grundrauschen liegen. Zu hoch eingestellt, schneidet das Gate leise Wortenden ab. Nach einer KI-Bereinigung ist oft gar kein Gate mehr nötig.</p>
<h2>Kompressor und Limiter</h2>
<p>Der Kompressor verringert den Abstand zwischen lauten und leisen Stellen. Für Sprache passen ein Verhältnis von 2:1 bis 4:1 und eine Pegelreduktion von 3 bis 6 dB an den lautesten Stellen. Der Limiter ist die letzte Sicherung: Er verhindert, dass Spitzen über einen Grenzwert gehen, etwa -1 dBFS, und verhindert so Verzerrungen beim Export.</p>
<h2>Fades</h2>
<p>Ein Fade-in und Fade-out von einer halben bis einer Sekunde lässt Aufnahmen weich beginnen und enden und verhindert Klicks am Schnitt.</p>
<h2>Eine bewährte Reihenfolge</h2>
<ol>
<li>Zuerst Störgeräusche entfernen, etwa mit Voice Cleanup.</li>
<li>Hochpassfilter setzen.</li>
<li>Mit dem EQ Dröhnen absenken und Präsenz leicht anheben.</li>
<li>Kompressor für gleichmäßige Lautstärke.</li>
<li>Limiter als Abschluss, dann Fades.</li>
<li>Mit Before/After vergleichen und exportieren.</li>
</ol>
<p>Manueller EQ ist in SoundLayers kostenlos. Dynamik-Effekte wie Kompressor und Limiter sowie Fades gehören zu Pro.</p>
<h2>Typische Fehler beim Mischen</h2>
<ul>
<li><b>Alles anheben:</b> Wer überall Frequenzen anhebt, macht die Aufnahme nur lauter, nicht besser. Absenken klingt meist natürlicher.</li>
<li><b>Zu viel Kompression:</b> Bei starker Kompression pumpt der Hintergrund in den Pausen hoch und die Stimme wirkt gepresst.</li>
<li><b>Limiter als Lautmacher:</b> Der Limiter soll Spitzen abfangen, nicht dauerhaft arbeiten. Greift er ständig ein, ist der Pegel davor zu hoch.</li>
<li><b>Ohne Vergleich arbeiten:</b> Wechsle regelmäßig mit Before/After zum Original, damit dein Gehör sich nicht an einen falschen Klang gewöhnt.</li>
</ul>
<p>Ein letzter Tipp: Stelle Effekte bei normaler Abhörlautstärke ein, nicht bei voll aufgedrehtem Kopfhörer. Lautere Wiedergabe klingt fast immer besser und verleitet dazu, Höhen und Bässe zu stark anzuheben. Vergleiche am Ende auch einmal über den Handylautsprecher, damit die Stimme überall verständlich bleibt.</p>""",
     faq=[("Welche EQ-Einstellung ist gut für Sprache?", "Ein Hochpass um 80 Hz, eine leichte Absenkung bei 200 bis 400 Hz gegen Dröhnen und eine kleine Anhebung bei 2 bis 5 kHz für Verständlichkeit sind ein guter Start."),
          ("Brauche ich ein Noise Gate nach der KI-Bereinigung?", "Oft nicht. Wenn in den Pausen noch leises Rauschen bleibt, setze den Schwellwert knapp über dieses Rauschen, damit keine Wortenden abgeschnitten werden."),
          ("Welche Effekte sind kostenlos?", "Der manuelle EQ ist kostenlos. Dynamik wie Kompressor und Limiter sowie Fades gehören zu Pro.")],
     related=["podcast-audio", "voice-cleanup", "m4a-vs-wav"]),

dict(key="offline-audio-editor", kind="k1", lang="de", path="/de/funktionen/audio-editor-offline/",
     title="Audio-Editor offline: KI-Bearbeitung ohne Internet auf Android",
     desc="Audio-Editor, der offline funktioniert: KI-Rauschentfernung, Sprechertrennung und Musiktrennung ohne Internet, ohne Upload und ohne Konto direkt auf Android.",
     h1="Audio bearbeiten ohne Internet",
     intro="Viele KI-Audio-Werkzeuge schicken deine Aufnahmen auf fremde Server. SoundLayers arbeitet anders: Alle Modelle laufen auf deinem Handy, jedes Werkzeug funktioniert offline, und du brauchst kein Konto.",
     img="presets",
     body="""<h2>Warum offline einen Unterschied macht</h2>
<p>Online-Dienste zur Audiobearbeitung sind bequem, haben aber Nachteile: Du musst die Datei hochladen, warten, bis sie verarbeitet ist, und sie wieder herunterladen. Bei großen Dateien und schwachem Netz dauert das. Vor allem aber verlässt deine Aufnahme dein Gerät. Bei privaten Gesprächen, Interviews mit vertraulichen Inhalten oder internen Meetings ist das oft keine gute Idee.</p>
<p>Ein Offline-Editor löst beides. Die Verarbeitung passiert dort, wo die Datei ohnehin liegt: auf deinem Handy. Das funktioniert im Flugzeug, im Funkloch auf dem Land oder im Keller-Proberaum genauso wie zu Hause im WLAN.</p>
<h2>Was offline alles geht</h2>
<ul>
<li><b>Voice Cleanup:</b> Verkehr, Wind, Regen, Brummen und Raumgeräusche aus Sprache entfernen.</li>
<li><b>Speaker Layers:</b> eine Spur pro Person, plus Hintergrund.</li>
<li><b>Überlappende Stimmen:</b> gleichzeitiges Sprechen auseinanderziehen.</li>
<li><b>Musiktrennung:</b> Vocals und Instrumental.</li>
<li><b>Geräuscherkennung:</b> Marker für Sprache, Musik, Fahrzeuge, Tiere und mehr.</li>
<li><b>Effekte:</b> 5-Band-EQ, Filter, Noise Gate, Kompressor, Limiter, Fades.</li>
<li><b>Export:</b> M4A, verlustfreies WAV oder Video mit bearbeitetem Ton.</li>
</ul>
<h2>Welche Modelle auf dem Gerät laufen</h2>
<p>In der App stecken mehrere Open-Source-Modelle: GTCRN für schnelle Sprachverbesserung, DPDFNet für die Rauschentfernung, Spleeter im 2-Stem-Modus für die Musiktrennung und YAMNet für die Geräuscherkennung. Sie wurden so ausgewählt, dass sie auf einem Smartphone laufen.</p>
<h2>Transparenz bei der Leistung</h2>
<p>Wie schnell die Verarbeitung ist, hängt von deinem Handy und der Länge der Aufnahme ab. Deshalb zeigt dir das Preset-Blatt vor dem Start, welches Modell läuft, welche Spuren entstehen und wie lange es voraussichtlich dauert, gemessen für dein Gerät. Auf einem Basisgerät mit 3 GB RAM steht dort zum Beispiel die Geräteklasse „Basic“. Mit dem Fast mode nutzt das Modell das Sprachband bis 8 kHz, was bei reiner Sprache Rechenzeit spart.</p>
<h2>So arbeitest du offline</h2>
<ol>
<li>Installiere SoundLayers über Google Play, solange du online bist.</li>
<li>Importiere Audio oder Video aus Dateien oder Galerie, oder nimm direkt in der App auf.</li>
<li>Wähle ein Preset und prüfe Modell und geschätzte Dauer.</li>
<li>Mische die Spuren, nutze Effekte und vergleiche mit Before/After.</li>
<li>Exportiere. Jeder Export wird nach dem Schreiben geprüft und mit „Export Ready“ bestätigt.</li>
</ol>
<h2>Kostenlos und Pro</h2>
<p>Kostenlos sind Aufnahme, Import, Geräuscherkennung, DSP-Rauschunterdrückung, manueller EQ und M4A-Export. Jedes KI-Preset kannst du an den ersten 30 Sekunden einer Aufnahme ausprobieren. Pro schaltet die KI-Werkzeuge in voller Länge, Video- und WAV-Export sowie Dynamik und Fades frei, wahlweise wöchentlich oder jährlich.</p>
<h2>Für wen sich ein Offline-Editor besonders lohnt</h2>
<p>Journalisten, die Interviews mit vertraulichen Quellen führen, Studierende mit Forschungsinterviews, Teams mit internen Besprechungen und alle, die viel unterwegs aufnehmen, profitieren am meisten. Wer im Ausland ohne günstiges Datenvolumen arbeitet, spart sich zudem große Uploads. Auch wenn du nur gelegentlich eine Sprachnotiz bereinigst, ist es angenehm zu wissen, dass die Aufnahme dein Handy nie verlässt. Denk bei Aufnahmen anderer Personen trotzdem daran, vorher ihr Einverständnis einzuholen, denn Datenschutz beginnt schon bei der Aufnahme.</p>
<p>Tipp: Lade Aufnahmen, die du unterwegs bearbeiten willst, schon vorher auf das Handy, etwa vom Computer oder aus der Galerie. Dann brauchst du später wirklich gar keine Verbindung mehr.</p>""",
     faq=[("Funktioniert SoundLayers ohne Internet?", "Ja. Alle KI-Modelle laufen auf dem Gerät, und jedes Werkzeug funktioniert offline. Internet brauchst du nur, um die App zu installieren."),
          ("Werden meine Aufnahmen auf einen Server geladen?", "Nein. Nichts wird hochgeladen, es gibt kein Konto, und die App sammelt keine Daten."),
          ("Wie lange dauert die Verarbeitung?", "Das hängt von Gerät und Länge der Aufnahme ab. Das Preset-Blatt zeigt dir vor dem Start eine geschätzte Dauer für dein Handy.")],
     related=["on-device-audio-privacy", "voice-cleanup", "music-separation"]),

dict(key="podcast-audio", kind="k2", lang="de", path="/de/anwendungen/podcast-ton-verbessern/",
     title="Podcast-Ton verbessern: Sauber klingen ohne Studio",
     desc="Podcast-Ton verbessern ohne Studio: Raumhall und Störgeräusche entfernen, Hosts angleichen, Stimme mit EQ und Kompressor formen und richtig exportieren.",
     h1="Podcast-Ton verbessern",
     intro="Für einen gut klingenden Podcast brauchst du kein Studio, aber einen klaren Ablauf. Hier erfährst du, wie du Störgeräusche entfernst, mehrere Stimmen angleichst und die Folge sauber exportierst.",
     img="voice-cleanup",
     body="""<h2>Was einen guten Podcast-Klang ausmacht</h2>
<p>Zuhörer hören Podcasts oft mit Kopfhörern, im Auto oder beim Sport. Dort fallen zwei Dinge sofort auf: Störgeräusche und schwankende Lautstärke. Eine Stimme, die mal flüstert und mal laut wird, nervt im Auto genauso wie ein brummender Laptop-Lüfter im Kopfhörer. Ziel ist also eine nahe, klare Stimme mit gleichmäßigem Pegel und möglichst wenig Raumklang.</p>
<h2>Schritt 1: Gut aufnehmen</h2>
<ul>
<li><b>Raum wählen:</b> Ein Zimmer mit Teppich, Vorhängen und Möbeln klingt deutlich besser als Küche oder Bad. Selbst ein Kleiderschrank mit offener Tür kann helfen.</li>
<li><b>Abstand:</b> Etwa eine Handbreit bis 20 cm vom Mikrofon, immer gleich. Wer sich zurücklehnt, klingt sofort entfernter.</li>
<li><b>Störer ausschalten:</b> Lüfter, Kühlschrank, Benachrichtigungen. Das Handy in den Flugmodus.</li>
<li><b>Probe hören:</b> 30 Sekunden aufnehmen und mit Kopfhörern prüfen, bevor die eigentliche Folge beginnt.</li>
</ul>
<h2>Schritt 2: Störgeräusche entfernen</h2>
<p>Importiere die Aufnahme in SoundLayers oder nimm direkt in der App auf. Das Preset <b>Podcast Voice</b> ist auf nahe, gleichmäßige Sprache ausgelegt. Es erzeugt die Spuren Enhanced Speech und Background Residual. Für einen trockenen Studioklang schaltest du den Background Residual stumm, für einen lockeren Gesprächscharakter lässt du ihn leise mitlaufen, etwa bei -18 dB.</p>
<h2>Schritt 3: Mehrere Hosts angleichen</h2>
<p>Habt ihr zu zweit oder zu dritt an einem Handy aufgenommen, ist meist eine Stimme lauter. Mit <b>Speaker Layers</b> bekommt jede Person eine eigene Spur. Hör jeden Sprecher per Solo an und gleiche die Pegel mit den Gain-Reglern aus. Wenn ihr euch oft ins Wort fallt, hilft die Trennung überlappender Stimmen.</p>
<h2>Schritt 4: Klang formen</h2>
<ol class="checks">
<li><b>Hochpass bei 80 Hz</b> entfernt Rumpeln und Trittschall.</li>
<li><b>EQ</b> 200–400 Hz leicht absenken, wenn es dröhnt, 2–5 kHz leicht anheben für Präsenz.</li>
<li><b>Kompressor</b> mit 3:1 und einigen dB Reduktion macht die Lautstärke gleichmäßiger.</li>
<li><b>Limiter</b> bei etwa -1 dBFS verhindert Übersteuerungen.</li>
<li><b>Fades</b> am Anfang und Ende für einen sauberen Einstieg und Ausklang.</li>
</ol>
<h2>Schritt 5: Exportieren</h2>
<p>Für die Weiterbearbeitung in einem Schnittprogramm, etwa um Intro und Musik hinzuzufügen, exportierst du als verlustfreies WAV. Ist die Folge fertig und soll direkt geteilt werden, reicht M4A: Die Datei ist klein und klingt bei Sprache sehr gut. Nimmst du den Podcast auch als Video auf, kannst du das Video mit bearbeitetem Ton exportieren, ohne dass das Bild neu kodiert wird.</p>
<h2>Gäste und Einverständnis</h2>
<p>Informiere Gäste vor der Aufnahme, dass das Gespräch aufgezeichnet und veröffentlicht wird, und hol dir ihr Einverständnis. Weil SoundLayers alles auf dem Gerät verarbeitet, verlassen eure Rohaufnahmen das Handy nicht, bis du sie selbst teilst.</p>
<p>Die Ergebnisse hängen von der Aufnahme ab. Starker Hall lässt sich reduzieren, aber eine gute Aufnahme ist immer die beste Grundlage.</p>
<h2>Gleiche Lautstärke über alle Folgen</h2>
<p>Hörer merken schnell, wenn eine Folge leiser ist als die vorherige. Arbeite deshalb mit einer festen Kette: gleiche Presets, ähnliche Kompressor-Einstellungen und derselbe Limiter-Wert für jede Folge. Notiere dir deine Einstellungen, damit du sie beim nächsten Mal schnell wiederfindest.</p>""",
     faq=[("Wie bekomme ich einen professionellen Podcast-Klang ohne Studio?", "Nimm in einem gedämpften Raum mit konstantem Mikrofonabstand auf, entferne Störgeräusche mit einem Preset wie Podcast Voice und forme die Stimme mit Hochpass, EQ, Kompressor und Limiter."),
          ("Kann ich zwei Hosts auf einer Aufnahme angleichen?", "Ja. Speaker Layers legt für jede Person eine eigene Spur an, deren Lautstärke du einzeln regelst."),
          ("Welches Format für den Podcast-Export?", "WAV, wenn du in einem anderen Programm weiterschneidest, M4A für die fertige Folge zum Teilen.")],
     related=["audio-effects", "speaker-layers", "m4a-vs-wav"]),

dict(key="interview-recording", kind="k2", lang="de", path="/de/anwendungen/interview-aufnehmen/",
     title="Interview aufnehmen mit dem Handy: Tipps & Nachbearbeitung",
     desc="Interview mit dem Handy aufnehmen und nachbearbeiten: Handy richtig platzieren, Lärm entfernen, Frage und Antwort angleichen und Einverständnis klären.",
     h1="Interviews mit dem Handy aufnehmen",
     intro="Ob für Studium, Journalismus oder Podcast: Ein Interview mit dem Handy aufzunehmen ist einfach, gut verständlich wird es aber erst mit der richtigen Vorbereitung und ein wenig Nachbearbeitung.",
     img="speakers",
     body="""<h2>Vor dem Interview</h2>
<ol class="checks">
<li><b>Einverständnis einholen</b> Sag deinem Gegenüber klar, dass aufgenommen wird und wofür die Aufnahme verwendet wird. Am besten wiederholst du die Frage zu Beginn der Aufnahme, dann ist die Zustimmung gleich mit dokumentiert.</li>
<li><b>Ort wählen</b> Ein ruhiger Raum mit Polstermöbeln ist ideal. Cafés wirken gemütlich, aber Kaffeemaschine, Geschirr und Musik machen die Bearbeitung schwer.</li>
<li><b>Speicher und Akku prüfen</b> Genug freier Speicher, voller Akku, Flugmodus an, damit keine Anrufe die Aufnahme unterbrechen.</li>
<li><b>Testaufnahme</b> Zehn Sekunden aufnehmen und mit Kopfhörern anhören.</li>
</ol>
<h2>Das Handy richtig platzieren</h2>
<p>Das wichtigste Prinzip: Das Mikrofon gehört näher an die Person, deren Worte zählen, also meist an den Interviewpartner. Leg das Handy auf eine weiche Unterlage, etwa einen Schal oder ein Notizbuch, damit Tischklopfen und Vibrationen nicht übertragen werden. Halte das Handy nicht in der Hand, sonst hört man jedes Umgreifen. Achte darauf, dass das Mikrofon nicht abgedeckt ist und zum Sprecher zeigt.</p>
<p>Bei Straßeninterviews hilft es, mit dem Rücken zum Wind und zur Straße zu stehen, damit dein Körper den Lärm abschirmt.</p>
<h2>Nachbearbeitung in der App</h2>
<ol>
<li>Importiere die Aufnahme in SoundLayers oder nimm direkt in der App auf, auch als Video.</li>
<li>Sieh dir unter Detected Sounds an, ob Fahrzeuge, Musik oder andere Stimmen vorkommen.</li>
<li>Starte <b>Voice Focus</b> („Voice up front, scene in the back“) für Straßeninterviews oder <b>Clean Voice</b> für Innenaufnahmen.</li>
<li>Mit <b>Speaker Layers</b> bekommen Interviewer und Gast getrennte Spuren. Hebe den Gast an, wenn er leiser war, und senke deine eigenen Fragen etwas ab.</li>
<li>Sprecht ihr manchmal gleichzeitig, zieht die Trennung überlappender Stimmen die beiden auseinander.</li>
<li>Vergleiche mit Before/After und exportiere als WAV für den Schnitt oder als M4A zum Archivieren und Teilen.</li>
</ol>
<h2>Für Transkription und Zitate</h2>
<p>Eine bereinigte Aufnahme ist auch für das Abtippen hilfreich, egal ob du selbst transkribierst oder ein Programm nutzt. Weniger Hintergrundlärm bedeutet weniger Rätselraten bei Namen und Fachbegriffen. Die Marker der Geräuscherkennung helfen dir, schnell zu Sprechstellen zu springen.</p>
<h2>Vertraulichkeit</h2>
<p>Interviews enthalten oft persönliche oder sensible Informationen. SoundLayers verarbeitet alles auf deinem Gerät, nichts wird hochgeladen, und es gibt kein Konto. Damit bleibt die Aufnahme unter deiner Kontrolle, was bei Gesprächen mit Quellen oder bei Forschungsinterviews ein wichtiger Punkt sein kann.</p>
<h2>Realistische Erwartungen</h2>
<p>Laute Musik direkt neben euch, mehrere Gespräche am Nebentisch oder ein sehr weit entferntes Mikrofon bleiben schwierig. Die Bereinigung kann viel retten, aber die Ergebnisse hängen immer von der Aufnahme ab.</p>
<h2>Interviews per Video</h2>
<p>Filmst du das Interview, gelten dieselben Regeln für den Ton. Nach der Bearbeitung exportierst du das Video mit dem neuen Ton, das Bild bleibt unverändert. Ein kleines Ansteckmikrofon am Gast bringt bei Videointerviews den größten Qualitätssprung, besonders draußen und in lauten Räumen. Achte auch darauf, dass Kleidung nicht am Mikrofon reibt.</p>
<p>Ein letzter praktischer Hinweis: Nimm lieber zu lange als zu kurz auf. Lass die Aufnahme nach der letzten Frage noch kurz weiterlaufen, denn oft kommen die besten Aussagen, wenn sich das Gegenüber schon entspannt. Kürzen kannst du später immer, eine verpasste Antwort lässt sich nicht nachholen.</p>""",
     faq=[("Wo lege ich das Handy bei einem Interview hin?", "Näher an die Person, deren Antworten wichtig sind, auf eine weiche Unterlage und mit freiem Mikrofon. Nicht in der Hand halten."),
          ("Kann ich Interviewer und Gast getrennt regeln?", "Ja. Speaker Layers legt eine Spur pro Person an, deren Lautstärke du unabhängig einstellst."),
          ("Muss ich um Erlaubnis fragen, bevor ich aufnehme?", "Ja, hol dir vor der Aufnahme das Einverständnis deines Gesprächspartners und sag, wofür die Aufnahme verwendet wird.")],
     related=["speaker-layers", "overlapping-voices", "record-better-audio-on-phone"]),

dict(key="meeting-recording", kind="k2", lang="de", path="/de/anwendungen/meeting-aufnahme/",
     title="Meeting-Aufnahme verbessern: Jede Stimme gut verständlich",
     desc="Meeting-Aufnahme verbessern: leise Teilnehmer anheben, Klimaanlage und Raumhall entfernen und eine Spur pro Sprecher erstellen, direkt und privat auf dem Handy.",
     h1="Meeting-Aufnahmen verständlich machen",
     intro="Bei einer Besprechung mit einem Handy in der Tischmitte sitzt immer jemand zu weit weg. Mit sauberer Bereinigung und einer Spur pro Sprecher wird auch der leise Kollege am Tischende verständlich.",
     img="speakers",
     body="""<h2>Typische Probleme in Meeting-Aufnahmen</h2>
<ul>
<li><b>Unterschiedliche Abstände:</b> Wer neben dem Handy sitzt, dominiert, wer am Tischende sitzt, geht unter.</li>
<li><b>Raumhall:</b> Glaswände, kahle Tische und hohe Decken lassen Stimmen verwaschen klingen.</li>
<li><b>Dauergeräusche:</b> Klimaanlage, Beamer-Lüfter, Laptop-Tastaturen.</li>
<li><b>Durcheinanderreden:</b> In lebhaften Diskussionen sprechen oft zwei Personen gleichzeitig.</li>
</ul>
<h2>Vor dem Meeting</h2>
<p>Kündige die Aufnahme an und hol dir das Einverständnis aller Teilnehmer. Das ist nicht nur eine Frage der Höflichkeit, sondern in vielen Fällen auch rechtlich nötig. Leg das Handy in die Mitte des Tisches auf eine weiche Unterlage, weg von Laptops und dem Beamer. Ist der Tisch sehr lang, rück die Runde lieber etwas zusammen.</p>
<h2>Nach dem Meeting: Schritt für Schritt</h2>
<ol>
<li>Importiere die Aufnahme in SoundLayers oder nimm das Meeting direkt in der App auf.</li>
<li>Starte <b>Speaker Layers</b>. Die App erkennt die Anzahl der Sprecher automatisch, oder du gibst vor, wie viele Personen teilgenommen haben.</li>
<li>Du erhältst Spuren wie Speaker 1, Speaker 2 und Speaker 3 („The parts where this person speaks“) plus eine Hintergrundspur.</li>
<li>Hebe leise Teilnehmer mit dem Gain-Regler an, senke laute ab und reduziere die Hintergrundspur mit Klimaanlage und Tastaturklappern.</li>
<li>Willst du nur die Beiträge einer Person nachhören, nutze Solo auf ihrer Spur.</li>
<li>Exportiere als M4A für Archiv und Weitergabe oder als WAV, wenn die Aufnahme weiterverarbeitet wird.</li>
</ol>
<h2>Wenn alle durcheinanderreden</h2>
<p>Für Passagen, in denen zwei Personen gleichzeitig sprechen, zieht ein Modell auf dem Gerät die Stimmen auseinander. Es ist für zwei Stimmen in einem Moment oder zwei bis drei Personen gedacht, die durchgehend sprechen. In großen Runden, in denen viele gleichzeitig reden, stößt jede Trennung an Grenzen.</p>
<h2>Datenschutz bei internen Besprechungen</h2>
<p>Meetings enthalten oft vertrauliche Informationen: Zahlen, Personalthemen, Pläne. Viele Online-Dienste laden Aufnahmen zur Verarbeitung auf ihre Server. SoundLayers verarbeitet alles auf dem Handy, nichts wird hochgeladen, es gibt kein Konto, und zum Bearbeiten braucht die App keine Internetverbindung. Prüfe trotzdem, welche Regeln in deinem Unternehmen für Aufnahmen gelten.</p>
<h2>Tipps für bessere Meeting-Aufnahmen</h2>
<div class="table-scroll"><table>
<tr><th>Maßnahme</th><th>Wirkung</th></tr>
<tr><td>Handy in die Tischmitte auf eine weiche Unterlage</td><td>Gleichmäßigere Abstände, weniger Tischgeräusche</td></tr>
<tr><td>Laptops zuklappen, die nicht gebraucht werden</td><td>Weniger Lüfter- und Tastaturgeräusche</td></tr>
<tr><td>Raum mit Teppich oder Vorhängen wählen</td><td>Weniger Hall</td></tr>
<tr><td>Redeliste oder Moderation</td><td>Weniger Überlappungen, klarere Sprecherspuren</td></tr>
</table></div>
<p>Wie gut einzelne Stimmen herausgearbeitet werden können, hängt von Raum, Abstand und Hintergrund ab. Die Ergebnisse variieren mit der Aufnahme.</p>
<h2>Protokoll und Nachbereitung</h2>
<p>Eine gut verständliche Aufnahme erleichtert das Schreiben von Protokollen enorm. Nutze die Sprecherspuren, um Beiträge einzelnen Personen zuzuordnen, und die Marker auf der Zeitleiste, um schnell zu wichtigen Stellen zu springen. Bewahre die Aufnahme nur so lange auf, wie sie gebraucht wird, und lösche sie danach.</p>
<p>Bei Hybrid-Meetings mit zugeschalteten Teilnehmern kommt deren Stimme aus einem Lautsprecher im Raum. Stell das Handy dann nicht direkt neben den Lautsprecher, sonst übertönen die Online-Teilnehmer alle anderen. Ein Platz zwischen Lautsprecher und Tischrunde sorgt für ein ausgeglicheneres Verhältnis, das du später mit den Sprecherspuren feinjustierst.</p>""",
     faq=[("Wie mache ich einen leisen Teilnehmer in der Meeting-Aufnahme lauter?", "Mit Speaker Layers bekommt jede Person eine eigene Spur. Den leisen Teilnehmer hebst du mit dem Gain-Regler an, ohne die anderen lauter zu machen."),
          ("Werden vertrauliche Meetings hochgeladen?", "Nein. SoundLayers verarbeitet alles auf dem Gerät, ohne Upload und ohne Konto."),
          ("Muss ich die Teilnehmer über die Aufnahme informieren?", "Ja, kündige die Aufnahme an und hol dir das Einverständnis aller Beteiligten.")],
     related=["speaker-layers", "overlapping-voices", "on-device-audio-privacy"]),

dict(key="wind-noise", kind="k2", lang="de", path="/de/anwendungen/windgeraeusche-entfernen/",
     title="Windgeräusche entfernen: Wind aus Audio und Video filtern",
     desc="Windgeräusche aus Audio und Video entfernen: warum Wind so schwer zu filtern ist, wie KI hilft, welche Einstellungen passen und wie du Wind beim Filmen meidest.",
     h1="Windgeräusche entfernen",
     intro="Wind ist der Klassiker unter den Störgeräuschen bei Außenaufnahmen. Das tiefe Rumpeln und Knattern lässt sich mit KI oft stark reduzieren, und mit ein paar Tricks beim Aufnehmen entsteht es gar nicht erst.",
     img="voice-cleanup",
     body="""<h2>Warum Wind so schwierig ist</h2>
<p>Wind ist kein normales Geräusch, das von weit her kommt. Er entsteht direkt am Mikrofon: Luft trifft auf die winzige Öffnung im Handy und erzeugt Druckschwankungen. Das Ergebnis ist ein tiefes Rumpeln, oft mit unregelmäßigen Stößen und Knattern. Weil Wind so unregelmäßig ist, scheitern klassische Rauschfilter, die ein gleichmäßiges Grundrauschen erwarten.</p>
<p>Bei starken Böen kommt ein zweites Problem dazu: Das Mikrofon übersteuert. Dann ist auch die Stimme an diesen Stellen verzerrt, und diese Information lässt sich nachträglich nicht vollständig zurückholen.</p>
<h2>Wie KI-Bereinigung bei Wind hilft</h2>
<p>Ein KI-Modell für Sprache sucht nicht nach dem Geräusch, sondern nach der Stimme. Alles, was nicht nach Sprache klingt, landet in einer anderen Spur. Das funktioniert auch bei unregelmäßigem Wind oft deutlich besser als ein klassischer Filter. In SoundLayers entfernt Voice Cleanup Wind zusammen mit Verkehr, Regen und Brummen und legt ihn auf die Spur Background Residual.</p>
<h2>Schritt für Schritt</h2>
<ol>
<li>Importiere die Audio- oder Videodatei oder nimm direkt in der App auf.</li>
<li>Wähle das Preset <b>Outdoor Recording</b>, das für Aufnahmen draußen gedacht ist.</li>
<li>Unter „Sound Layers“ erscheinen Enhanced Speech und Background Residual.</li>
<li>Senke den Background Residual ab. Für Naturaufnahmen kann ein leiser Rest, etwa bei -15 dB, die Atmosphäre erhalten.</li>
<li>Setze zusätzlich einen Hochpassfilter bei 80 bis 120 Hz. Er entfernt tiefes Restrumpeln, das in Sprache ohnehin nichts verloren hat.</li>
<li>Vergleiche mit Before/After und exportiere, bei Videos direkt als Video mit bearbeitetem Ton.</li>
</ol>
<h2>Was du erwarten kannst</h2>
<div class="table-scroll"><table>
<tr><th>Situation</th><th>Typisches Ergebnis</th></tr>
<tr><td>Leichter, gleichmäßiger Wind</td><td>Meist sehr gut reduzierbar</td></tr>
<tr><td>Böen, Stimme gut hörbar</td><td>Deutliche Verbesserung, eventuell leise Reste</td></tr>
<tr><td>Starker Sturm, Stimme übersteuert</td><td>Nur begrenzt rettbar</td></tr>
</table></div>
<p>Die Ergebnisse hängen von der Aufnahme ab. Wind lässt sich nicht in jedem Fall vollständig entfernen.</p>
<h2>Wind beim Aufnehmen vermeiden</h2>
<ul>
<li><b>Mit dem Körper abschirmen:</b> Stell dich mit dem Rücken zum Wind, das Handy im Windschatten.</li>
<li><b>Windschutz:</b> Ein kleines Ansteckmikrofon mit Fell-Windschutz bringt bei Wind am meisten.</li>
<li><b>Notlösung:</b> Ein dünnes Tuch oder eine Socke über dem Mikrofon dämpft Wind spürbar, ohne die Stimme stark zu verfärben.</li>
<li><b>Geschützten Ort suchen:</b> Hinter einer Mauer, einem Baum oder in einem Hauseingang ist es oft deutlich ruhiger.</li>
<li><b>Mikrofon finden:</b> Viele Handys haben mehrere Mikrofone. Finde heraus, wo das genutzte sitzt, und halte es nicht direkt in den Wind.</li>
</ul>
<h2>Bei Videos</h2>
<p>Gerade bei Urlaubs- und Outdoor-Videos ist Wind das häufigste Problem. SoundLayers ersetzt beim Video-Export nur die Tonspur, das Bild bleibt unverändert und wird nicht neu kodiert. So bekommst du ein Video mit ruhigerem Ton, ohne dass die Bildqualität leidet.</p>
<h2>Wind in Naturaufnahmen</h2>
<p>Nicht jede Außenaufnahme braucht absolute Ruhe. Bei Naturvideos gehört ein leises Rauschen von Blättern oder Wellen zur Stimmung. Mit den getrennten Spuren kannst du genau das steuern: Die Stimme bleibt klar, das Rumpeln am Mikrofon verschwindet weitgehend, und ein Rest Atmosphäre bleibt erhalten.</p>
<p>Tipp: Hör nach dem Bereinigen besonders auf Stellen mit starken Böen. Dort kann eine kurze Absenkung per Fade natürlicher wirken als ein harter Übergang.</p>""",
     faq=[("Kann man Windgeräusche nachträglich entfernen?", "Oft ja. Voice Cleanup trennt die Stimme vom Wind und legt den Wind auf die Spur Background Residual. Ist die Stimme durch Böen übersteuert, lässt sich das aber nur begrenzt retten."),
          ("Welches Preset passt bei Wind?", "Outdoor Recording ist für Aufnahmen draußen gedacht. Ein zusätzlicher Hochpassfilter bei 80 bis 120 Hz entfernt Restrumpeln."),
          ("Wie verhindere ich Wind beim Filmen mit dem Handy?", "Schirm das Mikrofon mit dem Körper ab, such einen windgeschützten Platz oder nutze ein Ansteckmikrofon mit Fell-Windschutz.")],
     related=["vlog-video-sound", "video-sound-cleanup", "record-better-audio-on-phone"]),

dict(key="vlog-video-sound", kind="k2", lang="de", path="/de/anwendungen/vlog-ton/",
     title="Vlog-Ton verbessern: Besserer Sound für Handyvideos",
     desc="Vlog-Ton verbessern: Stimme klar nach vorn holen, Verkehr und Wind reduzieren, Lautstärke angleichen und das Video ohne Neukodierung mit neuem Ton exportieren.",
     h1="Besserer Ton für Vlogs und Handyvideos",
     intro="Beim Vlog sind Stimme und Umgebung gleich wichtig: Man soll dich verstehen, aber auch spüren, wo du bist. Mit getrennten Spuren für Stimme und Hintergrund bekommst du genau diese Balance.",
     img="presets",
     body="""<h2>Die Herausforderung beim Vlog</h2>
<p>Ein Vlog entsteht unterwegs: in der Fußgängerzone, am Bahnhof, im Café, am Strand. Das Handy ist mal nah am Gesicht, mal am ausgestreckten Arm, mal auf einem Stativ in zwei Metern Entfernung. Die Folge sind schwankende Lautstärke und wechselnde Störgeräusche. Ein reiner Rauschfilter würde zudem die Atmosphäre zerstören, die einen Vlog lebendig macht.</p>
<h2>Stimme vorn, Szene hinten</h2>
<p>Genau dafür gibt es in SoundLayers das Preset <b>Voice Focus</b> („Voice up front, scene in the back“). Es erzeugt zwei Spuren: Enhanced Speech mit deiner Stimme und Background Residual mit allem anderen. Du entscheidest dann selbst, wie viel Stadt, Meer oder Café-Geräusch hörbar bleibt. Im Preset-Blatt siehst du vor dem Start das verwendete Modell, etwa „GTCRN 16 kHz“, die erzeugten Spuren und die geschätzte Dauer für dein Gerät.</p>
<h2>Schritt für Schritt</h2>
<ol>
<li>Importiere den Clip aus der Galerie oder film direkt in der App.</li>
<li>Sieh dir unter Detected Sounds an, was im Clip steckt: Sprache, Fahrzeuge, Musik, Natur.</li>
<li>Starte Voice Focus, bei starkem Wind eher Outdoor Recording.</li>
<li>Stell die Stimme auf 0 dB oder leicht darüber und den Background Residual auf -10 bis -18 dB, je nachdem, wie viel Atmosphäre du willst.</li>
<li>Gleiche schwankende Lautstärke mit dem Kompressor aus und setze einen Limiter, damit laute Ausrufe nicht verzerren.</li>
<li>Exportiere das Video mit dem bearbeiteten Ton. Das Bild bleibt unverändert und wird nicht neu kodiert.</li>
</ol>
<h2>Musik im Hintergrund</h2>
<p>Läuft im Café oder Laden Musik, kann das beim Veröffentlichen Probleme machen. Die Geräuscherkennung markiert dir, wo Musik vorkommt. Voice Cleanup ordnet Musik meist dem Hintergrund zu, sodass du sie absenken kannst. Ob sie dabei vollständig verschwindet, hängt von Lautstärke und Art der Musik ab.</p>
<h2>Tipps für den Dreh</h2>
<ul>
<li><b>Abstand halten:</b> Am ausgestreckten Arm ist die Stimme meist noch klar, auf dem Stativ in zwei Metern nicht mehr.</li>
<li><b>Mikrofon nicht verdecken:</b> Achte darauf, wo dein Handy-Mikrofon sitzt, und halte die Finger davon weg.</li>
<li><b>Gegen den Lärm drehen:</b> Steh so, dass die Lärmquelle hinter dem Handy liegt, nicht hinter dir.</li>
<li><b>Ansteckmikrofon:</b> Für regelmäßige Vlogs lohnt sich ein kleines Lavalier-Mikrofon.</li>
<li><b>Fremde Personen:</b> Wenn du Gespräche mit anderen filmst, frag vorher, ob sie einverstanden sind.</li>
</ul>
<h2>Exportieren für Social Media</h2>
<p>Plattformen komprimieren den Ton beim Hochladen ohnehin. Wichtig ist daher vor allem ein sauberer, gleichmäßiger Pegel ohne Übersteuerung. Ein Limiter bei etwa -1 dBFS sorgt dafür, dass die Plattform-Kompression keine Verzerrungen erzeugt. Nach dem Export prüft SoundLayers die Datei und zeigt „Export Ready“.</p>
<p>Die Ergebnisse variieren mit der Aufnahme. Eine gut aufgenommene Stimme lässt sich immer besser freistellen als eine weit entfernte.</p>
<h2>Einheitlicher Klang über mehrere Clips</h2>
<p>Ein Vlog besteht oft aus vielen kurzen Clips an verschiedenen Orten. Damit der Ton beim Schnitt nicht springt, bearbeite alle Clips mit ähnlichen Einstellungen und achte auf einen vergleichbaren Pegel. Exportiere Zwischenstände als WAV, wenn du sie in einem anderen Programm weiterschneidest.</p>""",
     faq=[("Wie bekomme ich besseren Ton in meinem Vlog?", "Nutze Voice Focus, um deine Stimme nach vorn zu holen und die Umgebung leise im Hintergrund zu behalten. Danach Kompressor und Limiter für gleichmäßige Lautstärke."),
          ("Bleibt die Bildqualität beim Export gleich?", "Ja. Beim Video-Export wird nur die Tonspur ersetzt, das Bild wird nicht neu kodiert."),
          ("Kann ich Hintergrundmusik aus dem Vlog entfernen?", "Oft lässt sie sich mit Voice Cleanup deutlich absenken. Ob sie vollständig verschwindet, hängt von der Aufnahme ab.")],
     related=["video-sound-cleanup", "wind-noise", "sound-detection"]),

dict(key="lecture-recording", kind="k2", lang="de", path="/de/anwendungen/vorlesung-aufnehmen/",
     title="Vorlesung aufnehmen mit dem Handy: Klarer Ton fürs Lernen",
     desc="Vorlesung mit dem Handy aufnehmen und verständlich machen: Platz im Hörsaal wählen, Hall und Lüftung reduzieren, leise Stellen anheben, Lernstellen finden.",
     h1="Vorlesungen aufnehmen und verständlich machen",
     intro="Eine Vorlesungsaufnahme ist beim Lernen Gold wert, wenn man den Dozenten auch versteht. Im großen Hörsaal mit Hall, Lüftung und Husten ist das oft schwierig, lässt sich aber deutlich verbessern.",
     img="detection",
     body="""<h2>Die typischen Probleme im Hörsaal</h2>
<ul>
<li><b>Abstand:</b> Selbst aus der dritten Reihe ist der Dozent mehrere Meter entfernt.</li>
<li><b>Hall:</b> Große Räume mit harten Wänden lassen Sprache nachklingen und verschwimmen.</li>
<li><b>Dauergeräusche:</b> Lüftung, Beamer, Klimaanlage.</li>
<li><b>Störungen in der Nähe:</b> Tastaturen, Rascheln, Gespräche der Sitznachbarn.</li>
<li><b>Wechselnde Lautstärke:</b> Der Dozent läuft herum oder dreht sich zur Tafel.</li>
</ul>
<h2>Vor der Aufnahme</h2>
<p>Frag den Dozenten, ob du aufnehmen darfst. Viele erlauben es für den privaten Lerngebrauch, manche nicht, und an manchen Hochschulen gibt es feste Regeln. Wenn möglich, setz dich weit nach vorn und mittig. Falls in der Nähe des Pults eine Lautsprecheranlage steht, ist ein Platz vor dem Lautsprecher oft besser als direkt vor dem Dozenten. Leg das Handy flach auf den Tisch, auf deinen Pullover oder ein Mäppchen, damit Tippen und Schreiben nicht durch den Tisch übertragen werden.</p>
<h2>Nachbearbeitung Schritt für Schritt</h2>
<ol>
<li>Importiere die Aufnahme in SoundLayers oder nimm direkt in der App auf.</li>
<li>Starte das Preset <b>Clean Voice</b>. Es trennt die Stimme in die Spur Enhanced Speech und legt Lüftung, Rascheln und Raumgeräusche auf Background Residual.</li>
<li>Schalte Background Residual stumm oder senke es stark ab. Beim Lernen zählt nur die Stimme.</li>
<li>Hebe die Stimme bei Bedarf mit dem Gain-Regler an und nutze einen Kompressor, damit leise Passagen, etwa wenn der Dozent zur Tafel spricht, besser hörbar werden.</li>
<li>Ein leichter EQ-Boost bei 2 bis 4 kHz verbessert oft die Verständlichkeit.</li>
<li>Exportiere als M4A. Für eine lange Vorlesung ist das Format platzsparend und für Sprache völlig ausreichend.</li>
</ol>
<h2>Wichtige Stellen schnell finden</h2>
<p>Eine 90-minütige Vorlesung hört man selten am Stück noch einmal. Die Geräuscherkennung markiert Sprache auf der Zeitleiste, sodass du Pausen und Unterbrechungen schnell erkennst und mit einem Tipp auf einen Marker an die Stelle springst. Meldet sich ein Kommilitone mit einer Frage, kann Speaker Layers die Beiträge verschiedener Personen auf getrennte Spuren legen.</p>
<h2>Was realistisch ist</h2>
<p>Hall lässt sich reduzieren, aber eine aus der letzten Reihe aufgenommene Stimme in einem halligen Saal wird nie wie ein Studio klingen. Je näher du sitzt, desto besser das Ergebnis. Die Ergebnisse hängen immer von der Aufnahme ab.</p>
<h2>Kostenlos testen</h2>
<p>In der kostenlosen Version von SoundLayers kannst du aufnehmen, importieren, die Geräuscherkennung, DSP-Rauschunterdrückung und den manuellen EQ nutzen und als M4A exportieren. Jedes KI-Preset lässt sich an den ersten 30 Sekunden ausprobieren, um zu hören, ob es für deinen Hörsaal passt. Für komplette Vorlesungen mit KI-Bereinigung brauchst du Pro.</p>
<p>Da die Verarbeitung auf dem Handy passiert, funktioniert das auch ohne WLAN, etwa in der Bahn auf dem Heimweg.</p>
<h2>Ordnung im Archiv</h2>
<p>Benenne Aufnahmen gleich nach der Vorlesung mit Datum und Thema, sonst suchst du vor der Prüfung lange. Speichere bereinigte Versionen getrennt von den Rohaufnahmen und lösche Rohdateien, die du nicht mehr brauchst. Das spart Speicher auf dem Handy.</p>
<p>Tipp: Nimm die ersten Minuten einer neuen Vorlesungsreihe testweise auf und prüfe sie zu Hause. So findest du heraus, welcher Sitzplatz im Hörsaal den besten Ton liefert.</p>""",
     faq=[("Wie nehme ich eine Vorlesung mit dem Handy gut auf?", "Setz dich möglichst weit vorn und mittig, leg das Handy auf eine weiche Unterlage und frag vorher, ob die Aufnahme erlaubt ist."),
          ("Kann ich Hall und Lüftung aus der Aufnahme entfernen?", "Clean Voice trennt die Stimme von Lüftung und Raumgeräuschen. Hall lässt sich reduzieren, wie stark hängt vom Raum und Abstand ab."),
          ("Welches Format für lange Vorlesungen?", "M4A ist platzsparend und für Sprache gut geeignet. WAV lohnt sich nur, wenn du die Aufnahme weiterbearbeiten willst.")],
     related=["voice-cleanup", "sound-detection", "m4a-vs-wav"]),

dict(key="karaoke-track", kind="k2", lang="de", path="/de/anwendungen/karaoke-version-erstellen/",
     title="Karaoke-Version erstellen: Gesang aus Lied entfernen am Handy",
     desc="Karaoke-Version eines Songs erstellen: Gesang mit KI auf dem Handy entfernen, Leitstimme leise behalten oder Instrumental betonen und als M4A oder WAV sichern.",
     h1="Eigene Karaoke-Version erstellen",
     intro="Du willst zu deinem Lieblingssong singen, findest aber keine Karaoke-Version? Mit KI-Musiktrennung entfernst du den Gesang direkt auf dem Handy und behältst die Begleitung.",
     img="music",
     body="""<h2>Zwei Wege zum Karaoke-Track</h2>
<p>Es gibt grundsätzlich zwei Methoden, Gesang aus einem Song zu entfernen. Die klassische Mittenkanal-Auslöschung nutzt aus, dass die Leadstimme meist genau in der Mitte des Stereobilds liegt. Zieht man einen Kanal vom anderen ab, verschwindet sie, aber auch Bass, Bassdrum und alles andere in der Mitte. Breit gemischter Gesang und Hall bleiben stehen.</p>
<p>Die zweite Methode ist KI-Musiktrennung. Ein trainiertes Modell erkennt Gesang am Klang und trennt ihn unabhängig von seiner Position im Stereobild. SoundLayers nutzt dafür Spleeter im 2-Stem-Modus und erzeugt die Spuren <b>Vocals</b> und <b>Instrumental</b>, direkt auf deinem Handy.</p>
<h2>Schritt für Schritt</h2>
<ol>
<li>Importiere den Song aus deinen Dateien. Auch die Tonspur eines Videos aus der Galerie funktioniert.</li>
<li>Wähle die Musiktrennung mit <b>Vocal Remover</b>.</li>
<li>Unter „Sound Layers“ erscheinen Vocals („Separated singing and voice“) und Instrumental („Everything except the vocals“).</li>
<li>Schalte Vocals stumm für eine reine Karaoke-Version.</li>
<li>Exportiere als M4A zum Abspielen oder als WAV, wenn du später deinen eigenen Gesang darüber aufnehmen und mischen willst.</li>
</ol>
<h2>Mehr als nur Karaoke</h2>
<div class="table-scroll"><table>
<tr><th>Ziel</th><th>Einstellung</th></tr>
<tr><td>Reiner Karaoke-Track</td><td>Vocals stumm</td></tr>
<tr><td>Mitsingen mit Orientierung</td><td>Vocals auf etwa -12 dB</td></tr>
<tr><td>Gesang üben und Melodie lernen</td><td>Instrumental leiser, Vocals solo anhören</td></tr>
<tr><td>Instrument heraushören</td><td>Instrumental Focus, Band nach vorn</td></tr>
</table></div>
<p>Weil es echte Spuren sind, kannst du alles während der Wiedergabe anpassen und mit Before/After mit dem Original vergleichen.</p>
<h2>Welche Songs gut funktionieren</h2>
<ul>
<li><b>Gut:</b> Pop-, Rock- und Schlagerproduktionen mit klarer Leadstimme und hochwertiger Quelldatei.</li>
<li><b>Schwieriger:</b> Songs mit viel Hall auf der Stimme, Chören oder Stimmeffekten. Reste können als leiser Schatten bleiben.</li>
<li><b>Grenzfälle:</b> Live-Mitschnitte, sehr alte Aufnahmen und stark komprimierte Dateien.</li>
<li><b>Instrumente mit Gesangscharakter:</b> Ein Saxofon-Solo kann teilweise bei den Vocals landen.</li>
</ul>
<p>Die Ergebnisse variieren je nach Song. Ein komplett gesangsfreies Ergebnis ist nicht bei jeder Aufnahme möglich.</p>
<h2>Tipps für bessere Ergebnisse</h2>
<ol class="checks">
<li><b>Gute Quelle</b> Nimm die hochwertigste Datei, die du hast. Artefakte aus starker Kompression erschweren die Trennung.</li>
<li><b>Leichter EQ</b> Bleiben Gesangsreste im Bereich 2 bis 4 kHz hörbar, kann eine kleine Absenkung dort helfen.</li>
<li><b>Fades setzen</b> Ein kurzes Ein- und Ausblenden sorgt für einen sauberen Anfang und ein sauberes Ende.</li>
</ol>
<h2>Nur für erlaubte Zwecke</h2>
<p>Erstelle Karaoke-Versionen nur von Musik, die du nutzen darfst, etwa für den privaten Spieleabend oder zum Üben. Für Veröffentlichungen brauchst du die Erlaubnis der Rechteinhaber. Für eine schnelle Variante ohne App gibt es auf dieser Website außerdem einen kostenlosen Gesangsentferner im Browser, der mit Mittenkanal-Auslöschung arbeitet.</p>
<h2>Eigenen Gesang aufnehmen</h2>
<p>Willst du zu deinem Karaoke-Track singen und aufnehmen, exportiere das Instrumental als WAV und spiel es über Kopfhörer ab, während du singst. So landet das Playback nicht zusätzlich in deiner Gesangsaufnahme, und du kannst beides später sauber mischen.</p>
<p>Für Partys lohnt es sich, mehrere Songs vorab zu trennen und als M4A zu speichern, damit am Abend nichts mehr verarbeitet werden muss. Prüfe jeden Track einmal kurz mit Kopfhörern, denn Gesangsreste fallen über große Lautsprecher stärker auf.</p>""",
     faq=[("Wie erstelle ich eine Karaoke-Version eines Songs?", "Importiere den Song, starte die Musiktrennung mit Vocal Remover und schalte die Spur Vocals stumm. Danach als M4A oder WAV exportieren."),
          ("Warum höre ich noch leise Gesangsreste?", "Hall, Chöre und Stimmeffekte lassen sich nicht immer sauber trennen. Wie gut es klappt, hängt vom Song und der Qualität der Datei ab."),
          ("Kann ich die Leitstimme leise behalten?", "Ja. Statt Vocals stummzuschalten, senkst du die Spur zum Beispiel auf -12 dB ab und hast eine Orientierungsstimme zum Mitsingen.")],
     related=["music-separation", "audio-effects", "m4a-vs-wav"]),

dict(key="how-to-remove-background-noise", kind="k3", lang="de", path="/de/ratgeber/hintergrundgeraeusche-entfernen/",
     title="Hintergrundgeräusche entfernen: So klappt es bei Sprache",
     desc="Hintergrundgeräusche aus Aufnahmen entfernen: welche Störgeräusche sich gut filtern lassen, wo die Grenzen liegen und wie du Schritt für Schritt vorgehst.",
     h1="Hintergrundgeräusche entfernen: der Ratgeber",
     intro="Verkehr, Brummen, Lüfter, Wind oder Stimmengewirr: Hintergrundgeräusche gibt es in fast jeder Aufnahme. Dieser Ratgeber zeigt, welche Geräusche sich gut entfernen lassen, welche schwierig sind und wie du am besten vorgehst.",
     img="waveform",
     body="""<h2>Nicht jedes Geräusch ist gleich</h2>
<p>Wie gut sich ein Hintergrundgeräusch entfernen lässt, hängt vor allem von zwei Fragen ab: Ist das Geräusch gleichmäßig oder unregelmäßig? Und wie stark ähnelt es der Stimme, die erhalten bleiben soll?</p>
<div class="table-scroll"><table>
<tr><th>Geräusch</th><th>Eigenschaft</th><th>Schwierigkeit</th></tr>
<tr><td>Lüfter, Klimaanlage, Rauschen</td><td>Gleichmäßig, breitbandig</td><td>Meist gut entfernbar</td></tr>
<tr><td>Netzbrummen (50 Hz)</td><td>Gleichmäßig, tonal</td><td>Meist gut entfernbar</td></tr>
<tr><td>Straßenverkehr, Regen</td><td>Wechselnd, aber anders als Sprache</td><td>Oft gut reduzierbar</td></tr>
<tr><td>Wind</td><td>Unregelmäßig, tieffrequent</td><td>Mittel, bei Übersteuerung schwer</td></tr>
<tr><td>Raumhall</td><td>Mit der Stimme verbunden</td><td>Reduzierbar, selten ganz weg</td></tr>
<tr><td>Musik, andere Stimmen</td><td>Ähnlich wie das Nutzsignal</td><td>Am schwierigsten</td></tr>
</table></div>
<h2>Die zwei Ansätze</h2>
<h3>Klassische Rauschunterdrückung</h3>
<p>Klassische Verfahren, oft DSP-Rauschunterdrückung genannt, schätzen das Grundrauschen in den Sprechpausen und ziehen es dann aus der ganzen Aufnahme ab. Bei gleichmäßigem Rauschen funktioniert das gut. Bei wechselnden Geräuschen wie Verkehr greift es dagegen schlecht, und zu stark eingestellt entstehen blubbernde, metallische Artefakte.</p>
<h3>KI-Sprachverbesserung</h3>
<p>Ein KI-Modell hat an vielen Beispielen gelernt, wie Sprache klingt. Es behält, was nach Stimme klingt, und trennt den Rest ab, auch wenn sich der Hintergrund ständig ändert. Das ist bei realen Aufnahmen meist deutlich robuster.</p>
<h2>Schritt für Schritt</h2>
<ol>
<li><b>Analysieren:</b> Hör die Aufnahme mit Kopfhörern an oder lass eine Geräuscherkennung laufen, um die Störer zu identifizieren.</li>
<li><b>Bereinigen:</b> Wähle ein passendes Verfahren. In SoundLayers ist das Voice Cleanup mit Presets wie Clean Voice, Outdoor Recording oder Voice Focus.</li>
<li><b>Dosieren:</b> Statt den Hintergrund komplett zu löschen, lieber leise beimischen. In der App liegt er auf der Spur Background Residual, die du per Gain-Regler einstellst.</li>
<li><b>Nachformen:</b> Hochpassfilter bei etwa 80 Hz gegen Rumpeln, leichter EQ und Kompressor für eine gleichmäßige Stimme.</li>
<li><b>Vergleichen:</b> Immer wieder zwischen Vorher und Nachher wechseln. Klingt die Stimme dumpf oder verwaschen, war die Bearbeitung zu stark.</li>
<li><b>Exportieren:</b> WAV zum Weiterbearbeiten, M4A zum Teilen.</li>
</ol>
<h2>Typische Fehler</h2>
<ul>
<li><b>Zu viel des Guten:</b> Absolute Stille zwischen den Sätzen klingt unnatürlich. Ein Hauch Raum wirkt echter.</li>
<li><b>Mehrfach filtern:</b> Mehrere Rauschfilter hintereinander verstärken Artefakte.</li>
<li><b>Lautstärke vor dem Bereinigen anheben:</b> Erst bereinigen, dann lauter machen, sonst wird das Rauschen mit angehoben.</li>
<li><b>Nur mit Handylautsprecher prüfen:</b> Artefakte hört man erst mit Kopfhörern.</li>
</ul>
<h2>Die Grenzen</h2>
<p>Kein Werkzeug kann garantieren, dass ein Geräusch vollständig verschwindet. Wenn eine Stimme kaum hörbar ist, verzerrt aufgenommen wurde oder gleichzeitig mit lauter Musik läuft, fehlt die Information, die man zurückholen müsste. Die beste Rauschentfernung ist deshalb immer noch eine gute Aufnahme: nah am Mund, im ruhigen Raum, mit abgeschalteten Störquellen.</p>
<p>Mit SoundLayers läuft der gesamte Ablauf auf dem Handy, ohne Upload, und du kannst jedes KI-Preset kostenlos an den ersten 30 Sekunden einer Aufnahme testen.</p>
<h2>Kurzcheck vor dem Export</h2>
<p>Hör die bereinigte Aufnahme einmal komplett mit Kopfhörern durch, achte besonders auf Satzenden und leise Silben und vergleiche laute Störstellen mit dem Original. Klingt alles natürlich, exportiere. Klingt die Stimme gepresst oder künstlich, nimm die Bearbeitung etwas zurück.</p>
<p>Tipp: Speichere die unbearbeitete Originalaufnahme immer separat. So kannst du später mit anderen Einstellungen neu beginnen, falls dir das Ergebnis nicht mehr gefällt.</p>""",
     faq=[("Wie entferne ich Hintergrundgeräusche aus einer Sprachaufnahme?", "Mit einer KI-Sprachverbesserung wie Voice Cleanup trennst du die Stimme vom Hintergrund. Danach mischst du den Hintergrund leise bei und formst die Stimme mit Hochpass, EQ und Kompressor."),
          ("Welche Geräusche lassen sich am schwersten entfernen?", "Musik und andere Stimmen, weil sie der gewünschten Stimme ähneln. Auch durch Wind übersteuerte Aufnahmen sind nur begrenzt zu retten."),
          ("Kann man jedes Geräusch vollständig entfernen?", "Nein. Die Ergebnisse hängen von der Aufnahme ab, und kein Werkzeug kann garantieren, dass ein Geräusch komplett verschwindet.")],
     related=["ai-voice-cleanup-vs-noise-reduction", "voice-cleanup", "wind-noise"]),

dict(key="m4a-vs-wav", kind="k3", lang="de", path="/de/ratgeber/m4a-oder-wav/",
     title="M4A oder WAV? Das richtige Audioformat für jeden Zweck",
     desc="M4A oder WAV: Unterschiede bei Qualität, Dateigröße und Kompatibilität verständlich erklärt, mit Tabelle und klarer Empfehlung, wann du welches Format nutzt.",
     h1="M4A oder WAV: Welches Format wann?",
     intro="Beim Exportieren stellt sich immer dieselbe Frage: M4A oder WAV? Die Antwort hängt davon ab, was du mit der Datei vorhast. Hier sind die Unterschiede und eine klare Empfehlung.",
     img="export",
     body="""<h2>Die Grundidee</h2>
<p><b>WAV</b> speichert Audio unkomprimiert. Jede Abtastung wird so abgelegt, wie sie ist. Das Ergebnis ist verlustfrei, aber groß: Stereo in CD-Qualität (44,1 kHz, 16 Bit) braucht etwa 10 MB pro Minute, bei 48 kHz etwas mehr.</p>
<p><b>M4A</b> ist ein Container, der meist AAC-kodiertes Audio enthält. AAC ist verlustbehaftet: Es lässt Details weg, die das Gehör kaum wahrnimmt, und erreicht so einen Bruchteil der Dateigröße. Bei Sprache und mittlerer bis hoher Bitrate ist der Unterschied zum Original für die meisten Menschen nicht hörbar.</p>
<h2>Der Vergleich</h2>
<div class="table-scroll"><table>
<tr><th></th><th>WAV</th><th>M4A (AAC)</th></tr>
<tr><td>Kompression</td><td>Keine, verlustfrei</td><td>Verlustbehaftet, effizient</td></tr>
<tr><td>Dateigröße</td><td>Groß, etwa 10 MB pro Minute Stereo</td><td>Klein, ein Bruchteil davon</td></tr>
<tr><td>Weiterbearbeitung</td><td>Ideal, kein Qualitätsverlust</td><td>Jede neue Kodierung kostet Qualität</td></tr>
<tr><td>Teilen und Messenger</td><td>Umständlich wegen der Größe</td><td>Ideal</td></tr>
<tr><td>Kompatibilität</td><td>Praktisch überall</td><td>Sehr breit auf Handys und Computern</td></tr>
</table></div>
<h2>Das Problem der Generationsverluste</h2>
<p>Der wichtigste Grund für WAV ist nicht der hörbare Unterschied bei einer einzelnen Datei, sondern das, was bei mehrfacher Bearbeitung passiert. Jedes Mal, wenn eine verlustbehaftete Datei geöffnet, bearbeitet und wieder verlustbehaftet gespeichert wird, gehen weitere Details verloren. Nach mehreren Runden hört man Artefakte: verwaschene Höhen, zischelnde S-Laute, blubberndes Rauschen. WAV vermeidet das komplett.</p>
<h2>Die Faustregel</h2>
<ol class="checks">
<li><b>Zwischenschritte in WAV</b> Alles, was noch weiterbearbeitet wird, etwa in einem Schnittprogramm, mit Musik oder in einer anderen App, sollte als WAV gespeichert werden.</li>
<li><b>Endprodukt in M4A</b> Die fertige Datei zum Teilen, Anhören oder Archivieren von Sprachaufnahmen darf M4A sein.</li>
<li><b>Nur einmal komprimieren</b> Wandle erst ganz am Ende in ein verlustbehaftetes Format um, nicht zwischendurch.</li>
</ol>
<h2>Typische Fälle</h2>
<ul>
<li><b>Podcast-Rohaufnahme für den Schnitt:</b> WAV.</li>
<li><b>Fertige Podcast-Folge oder Sprachnotiz:</b> M4A.</li>
<li><b>Vorlesungsaufnahme zum Lernen:</b> M4A, spart viel Speicher.</li>
<li><b>Instrumental aus einer Musiktrennung, über das du selbst singst:</b> WAV.</li>
<li><b>Archiv wichtiger Interviews:</b> WAV, wenn genug Speicher da ist, sonst M4A mit hoher Bitrate.</li>
</ul>
<h2>Und was ist mit Videos?</h2>
<p>Bei Videos wählst du kein separates Audioformat, sondern exportierst das Video mit dem bearbeiteten Ton. In SoundLayers wird dabei nur die Tonspur ersetzt, das Bild wird nicht neu kodiert und behält seine Qualität.</p>
<h2>Export in der App</h2>
<p>SoundLayers exportiert M4A und verlustfreies WAV. M4A ist in der kostenlosen Version enthalten, WAV und Video-Export gehören zu Pro. Jede exportierte Datei wird nach dem Schreiben geprüft, bevor „Export Ready“ erscheint.</p>
<h2>Abtastrate und Bittiefe</h2>
<p>Bei WAV begegnen dir oft Angaben wie 44,1 oder 48 kHz und 16 oder 24 Bit. Für Sprache und die meisten Projekte reichen 48 kHz bei 16 Bit völlig aus. Höhere Werte vergrößern die Datei, bringen beim Anhören aber kaum hörbare Vorteile. Wichtiger ist, die Abtastrate innerhalb eines Projekts nicht ständig zu wechseln, weil jede Umrechnung ein zusätzlicher Bearbeitungsschritt ist. Videos nutzen üblicherweise 48 kHz, deshalb ist dieser Wert für alles, was mit Video zu tun hat, eine gute Wahl. Und bei M4A gilt: Für Sprache genügt eine mittlere Bitrate, für Musik lohnt sich eine höhere.</p>""",
     faq=[("Ist WAV besser als M4A?", "WAV ist verlustfrei und ideal zum Weiterbearbeiten. Für das fertige Ergebnis zum Teilen ist M4A meist die bessere Wahl, weil die Datei viel kleiner ist und Sprache trotzdem gut klingt."),
          ("Wie groß ist eine WAV-Datei pro Minute?", "Stereo in CD-Qualität braucht etwa 10 MB pro Minute. M4A benötigt nur einen Bruchteil davon."),
          ("Verliere ich Qualität, wenn ich M4A mehrfach bearbeite?", "Ja, jede erneute verlustbehaftete Speicherung kostet Details. Deshalb Zwischenschritte als WAV speichern und erst am Ende komprimieren.")],
     related=["podcast-audio", "record-better-audio-on-phone", "video-sound-cleanup"]),

dict(key="record-better-audio-on-phone", kind="k3", lang="de", path="/de/ratgeber/besser-aufnehmen-mit-dem-handy/",
     title="Besser aufnehmen mit dem Handy: 10 Tipps für klaren Ton",
     desc="Bessere Tonaufnahmen mit dem Handy: Abstand, Raum, Mikrofonposition, Wind und Pegel. Praktische Tipps, mit denen deine Sprachaufnahmen sofort klarer klingen.",
     h1="Bessere Tonaufnahmen mit dem Handy",
     intro="Die beste Nachbearbeitung ist eine gute Aufnahme. Mit ein paar einfachen Regeln klingen Sprachaufnahmen mit dem Handy deutlich klarer, ganz ohne teures Zubehör.",
     img="waveform",
     body="""<h2>Das wichtigste Prinzip: Abstand</h2>
<p>Nichts beeinflusst die Klangqualität so stark wie der Abstand zwischen Mund und Mikrofon. Halbierst du den Abstand, wird die Stimme im Verhältnis zum Raum und zu den Hintergrundgeräuschen deutlich lauter. Aus 20 cm klingt eine Stimme nah und präsent, aus zwei Metern hallig und dünn. Jede spätere Bearbeitung arbeitet mit dem, was aufgenommen wurde: Je mehr Stimme und je weniger Hintergrund, desto besser das Ergebnis.</p>
<h2>10 Tipps für bessere Aufnahmen</h2>
<ol class="checks">
<li><b>Nah ran</b> Für Sprachnotizen und Moderation etwa 15 bis 30 cm. Nicht direkt vor den Mund, sonst ploppen P- und B-Laute.</li>
<li><b>Mikrofon finden</b> Viele Handys haben mehrere Mikrofone, oft unten neben dem Ladeanschluss und oben. Finde heraus, welches genutzt wird, und richte es zur Stimme aus.</li>
<li><b>Nicht verdecken</b> Finger, Hülle oder Hosentasche dämpfen das Mikrofon und machen die Stimme dumpf.</li>
<li><b>Weicher Raum</b> Teppich, Vorhänge, Sofa und Bücherregale schlucken Hall. Küche, Bad und leere Räume klingen hallig.</li>
<li><b>Störquellen abschalten</b> Kühlschrank, Lüfter, Waschmaschine, Fernseher. Fenster zu, wenn draußen Verkehr ist.</li>
<li><b>Flugmodus</b> Verhindert Anrufe und Benachrichtigungstöne mitten in der Aufnahme.</li>
<li><b>Ruhig halten</b> Handy auf eine weiche Unterlage legen oder auf ein Stativ stellen. Jedes Umgreifen ist hörbar.</li>
<li><b>Wind abschirmen</b> Draußen mit dem Rücken zum Wind stehen oder einen Windschutz verwenden.</li>
<li><b>Pegel prüfen</b> Sprich so laut, wie du später sprechen wirst, und hör eine Probe an. Übersteuerte Stellen lassen sich nicht reparieren.</li>
<li><b>Stille am Anfang</b> Lass zwei bis drei Sekunden laufen, bevor du sprichst. Das hilft beim späteren Schneiden und Bereinigen.</li>
</ol>
<h2>Zubehör, das sich lohnt</h2>
<div class="table-scroll"><table>
<tr><th>Zubehör</th><th>Nutzen</th></tr>
<tr><td>Ansteckmikrofon (Lavalier)</td><td>Konstanter, kurzer Abstand zum Mund, ideal für Interviews und Vlogs</td></tr>
<tr><td>Fell-Windschutz</td><td>Dämpft Wind bei Außenaufnahmen stark</td></tr>
<tr><td>Kleines Stativ</td><td>Ruhige Position, keine Griffgeräusche</td></tr>
<tr><td>Kopfhörer</td><td>Probeaufnahmen ehrlich beurteilen</td></tr>
</table></div>
<p>Nichts davon ist Pflicht. Schon die Tipps oben bringen den größten Teil der Verbesserung.</p>
<h2>Situationen im Überblick</h2>
<ul>
<li><b>Sprachnotiz:</b> Handy wie beim Telefonieren, aber etwas seitlich vom Mund.</li>
<li><b>Gespräch am Tisch:</b> Handy in die Mitte auf eine weiche Unterlage, alle etwa gleich weit entfernt.</li>
<li><b>Interview draußen:</b> Handy näher an den Gast, Rücken zum Wind und zur Straße.</li>
<li><b>Vlog:</b> Am ausgestreckten Arm ist der Ton noch gut, auf dem Stativ in großer Entfernung nicht mehr.</li>
</ul>
<h2>Und danach?</h2>
<p>Auch die beste Aufnahme enthält etwas Raum und Hintergrund. Hier kommt die Nachbearbeitung ins Spiel. In SoundLayers kannst du direkt in der App aufnehmen, Audio oder Video, und anschließend mit Voice Cleanup die Stimme vom Hintergrund trennen, beide Spuren mischen und als M4A, WAV oder Video exportieren. Eine gut aufgenommene Stimme lässt sich dabei immer sauberer freistellen als eine weit entfernte.</p>
<p>Denk bei Aufnahmen anderer Menschen daran, vorher ihr Einverständnis einzuholen.</p>
<h2>Häufige Fehler</h2>
<p>Der Klassiker ist die Aufnahme aus der Hosentasche oder mit dem Handy auf dem Tisch neben dem Laptop. Ebenso häufig: die Aufnahme in der halligen Küche, weil dort gerade Platz ist. Wer diese Fehler vermeidet, braucht später deutlich weniger Nachbearbeitung.</p>""",
     faq=[("Wie nehme ich mit dem Handy besseren Ton auf?", "Geh nah ans Mikrofon, nimm in einem weichen, ruhigen Raum auf, verdecke das Mikrofon nicht und prüf vorher eine kurze Probe mit Kopfhörern."),
          ("Wie weit sollte das Handy beim Sprechen entfernt sein?", "Für Sprachaufnahmen sind etwa 15 bis 30 cm ein guter Wert. Nicht direkt vor den Mund halten, sonst ploppen P- und B-Laute."),
          ("Brauche ich ein externes Mikrofon?", "Nicht unbedingt. Ein Ansteckmikrofon hilft vor allem bei Interviews, Vlogs und draußen, aber Abstand und Raum bringen schon viel.")],
     related=["how-to-remove-background-noise", "wind-noise", "interview-recording"]),

dict(key="ai-voice-cleanup-vs-noise-reduction", kind="k3", lang="de", path="/de/ratgeber/ki-vs-rauschunterdrueckung/",
     title="KI-Stimmbereinigung vs. Rauschunterdrückung: Der Unterschied",
     desc="KI-Stimmbereinigung oder klassische Rauschunterdrückung? Wie beide Verfahren arbeiten, wo Stärken und Grenzen liegen und wann du welches Werkzeug nutzt.",
     h1="KI-Stimmbereinigung vs. klassische Rauschunterdrückung",
     intro="Beide versprechen saubere Sprache, arbeiten aber grundverschieden. Wer die Unterschiede kennt, wählt für jede Aufnahme das passende Werkzeug und vermeidet typische Artefakte.",
     img="presets",
     body="""<h2>Klassische Rauschunterdrückung (DSP)</h2>
<p>Die klassische Rauschunterdrückung arbeitet mit Signalverarbeitung, kurz DSP. Das Grundprinzip: Das Verfahren ermittelt, wie das Rauschen klingt, meist in den Sprechpausen, und zieht dieses Profil dann von der gesamten Aufnahme ab. Technisch geschieht das im Frequenzbereich, jeder Frequenzanteil wird je nach Rauschanteil abgesenkt.</p>
<p>Das funktioniert sehr gut bei gleichmäßigen Geräuschen wie Lüfterrauschen, Bandrauschen oder dem Grundrauschen eines Mikrofons. Bei wechselnden Geräuschen hat es Probleme: Ein vorbeifahrendes Auto passt nicht zum gemessenen Profil. Und wird die Unterdrückung zu stark eingestellt, entstehen typische Artefakte: blubbernde, metallische Klänge, oft als „Musical Noise“ bezeichnet.</p>
<h2>KI-Stimmbereinigung</h2>
<p>Ein KI-Modell für Sprachverbesserung wurde mit sehr vielen Beispielen von sauberer und gestörter Sprache trainiert. Es lernt nicht, wie ein bestimmtes Rauschen klingt, sondern wie Sprache klingt. Für jeden Moment der Aufnahme entscheidet es, was zur Stimme gehört und was nicht. Dadurch kommt es auch mit Geräuschen zurecht, die sich ständig ändern: Verkehr, Wind, Regen, klappernde Teller.</p>
<p>SoundLayers nutzt dafür ein Vollband-Modell mit 48 kHz sowie das schnelle Modell GTCRN, das im Fast mode im Sprachband bis 8 kHz arbeitet. Die KI läuft vollständig auf dem Handy.</p>
<h2>Der direkte Vergleich</h2>
<div class="table-scroll"><table>
<tr><th></th><th>DSP-Rauschunterdrückung</th><th>KI-Stimmbereinigung</th></tr>
<tr><td>Gleichmäßiges Rauschen</td><td>Gut</td><td>Gut</td></tr>
<tr><td>Wechselnde Geräusche</td><td>Schwach</td><td>Meist deutlich besser</td></tr>
<tr><td>Wind, Verkehr, Regen</td><td>Begrenzt</td><td>Oft gut</td></tr>
<tr><td>Typische Artefakte</td><td>Blubbern, metallischer Klang</td><td>Gelegentlich leicht künstliche Stimme</td></tr>
<tr><td>Musik als Ziel</td><td>Geeignet, wenn nur Rauschen weg soll</td><td>Sprachmodelle sind für Sprache gedacht</td></tr>
<tr><td>Rechenaufwand</td><td>Gering</td><td>Höher</td></tr>
</table></div>
<h2>Wann welches Werkzeug?</h2>
<ul>
<li><b>DSP reicht:</b> Leises, gleichmäßiges Grundrauschen in einer sonst guten Aufnahme, oder wenn Musik und Instrumente erhalten bleiben sollen.</li>
<li><b>KI ist besser:</b> Sprache in realen Umgebungen mit Verkehr, Wind, Stimmengewirr oder Raumgeräuschen.</li>
<li><b>Kombination:</b> Erst KI-Bereinigung, danach EQ und, falls nötig, ein sanftes Noise Gate für die Pausen.</li>
</ul>
<h2>Spuren statt Entweder-oder</h2>
<p>Viele Werkzeuge liefern nur das bereinigte Ergebnis. SoundLayers legt stattdessen zwei Spuren an: Enhanced Speech mit der Stimme und Background Residual mit allem, was das Modell entfernt hat. So kannst du den Hintergrund wieder leise beimischen, wenn die Bereinigung zu steril klingt, und mit Before/After direkt vergleichen. Das ist besonders hilfreich, wenn die KI an einer Stelle etwas zu viel entfernt hat.</p>
<h2>Was beide nicht können</h2>
<p>Weder DSP noch KI können Information zurückholen, die in der Aufnahme fehlt. Eine übersteuerte, sehr leise oder von lauter Musik überdeckte Stimme bleibt schwierig. Die Ergebnisse hängen von der Aufnahme ab, und kein Verfahren entfernt jedes Geräusch vollständig.</p>
<p>In der kostenlosen Version gibt es DSP-Rauschunterdrückung, und jedes KI-Preset lässt sich an den ersten 30 Sekunden testen.</p>
<h2>Praxisbeispiel</h2>
<p>Eine Sprachnotiz mit leisem Laptop-Lüfter im Hintergrund lässt sich meist schon mit DSP-Rauschunterdrückung gut retten. Ein Straßeninterview mit vorbeifahrenden Autos, Schritten und Wind dagegen profitiert deutlich von der KI-Bereinigung, weil sich der Hintergrund ständig ändert.</p>
<p>Ein guter Test ist deshalb immer der direkte Vergleich: Bearbeite denselben Ausschnitt einmal mit DSP und einmal mit KI und hör beide Versionen mit Kopfhörern an. Achte nicht nur darauf, wie leise der Hintergrund wird, sondern auch darauf, wie natürlich die Stimme bleibt.</p>""",
     faq=[("Was ist der Unterschied zwischen KI-Bereinigung und Rauschunterdrückung?", "Klassische Rauschunterdrückung zieht ein gemessenes Rauschprofil ab und eignet sich für gleichmäßiges Rauschen. KI-Bereinigung erkennt, wie Sprache klingt, und kommt dadurch auch mit wechselnden Geräuschen wie Verkehr oder Wind zurecht."),
          ("Warum klingt meine Aufnahme nach der Rauschunterdrückung blubbernd?", "Das sind typische Artefakte einer zu stark eingestellten DSP-Rauschunterdrückung. Weniger Reduktion oder eine KI-Bereinigung hilft meist."),
          ("Eignet sich KI-Stimmbereinigung auch für Musik?", "Sprachmodelle sind für Sprache gedacht. Für Musik nutzt du besser die Musiktrennung in Vocals und Instrumental.")],
     related=["how-to-remove-background-noise", "voice-cleanup", "audio-effects"]),

dict(key="on-device-audio-privacy", kind="k3", lang="de", path="/de/ratgeber/audio-datenschutz-offline/",
     title="Audio bearbeiten ohne Upload: Datenschutz bei KI-Tools",
     desc="Audio datenschutzfreundlich bearbeiten: warum Uploads bei KI-Tools ein Risiko sind, was Verarbeitung auf dem Gerät bedeutet und worauf du achten solltest.",
     h1="Datenschutz bei der Audiobearbeitung",
     intro="Sprachaufnahmen sind persönlicher, als man denkt: Stimme, Gesprächsinhalte, Namen und Hintergrundgeräusche verraten viel. Hier erfährst du, worauf du bei KI-Audio-Werkzeugen achten solltest und warum Verarbeitung auf dem Gerät einen Unterschied macht.",
     img="presets",
     body="""<h2>Was in einer Aufnahme steckt</h2>
<p>Eine Audiodatei enthält mehr als nur Worte. Die Stimme selbst ist ein persönliches Merkmal. Dazu kommen Gesprächsinhalte, Namen, vielleicht Gesundheits- oder Geschäftsdetails. Und im Hintergrund hört man oft, wo jemand ist: im Büro, im Krankenhaus, zu Hause mit Kindern. Wer eine solche Datei an einen Online-Dienst schickt, gibt all das aus der Hand.</p>
<h2>Was beim Upload passiert</h2>
<p>Viele KI-Audio-Dienste arbeiten in der Cloud. Die Datei wird auf einen Server geladen, dort verarbeitet und zurückgeschickt. Je nach Anbieter wird sie danach gelöscht, eine Zeit lang gespeichert oder sogar zum Training von Modellen genutzt. Oft steht das im Kleingedruckten. Selbst wenn alles korrekt abläuft, liegt die Aufnahme zeitweise auf fremder Infrastruktur, häufig mit einem Konto verknüpft.</p>
<h2>Verarbeitung auf dem Gerät</h2>
<p>Bei der Verarbeitung auf dem Gerät läuft das KI-Modell direkt auf deinem Handy. Die Aufnahme verlässt das Gerät nicht. Das hat mehrere Vorteile:</p>
<ul>
<li><b>Kein Upload:</b> Niemand außer dir hat Zugriff auf die Rohaufnahme.</li>
<li><b>Kein Konto:</b> Es gibt keine Verknüpfung zwischen deinen Aufnahmen und deiner Identität bei einem Anbieter.</li>
<li><b>Offline nutzbar:</b> Auch ohne Netz funktioniert alles, im Zug, im Ausland, im Funkloch.</li>
<li><b>Keine Wartezeit für Upload und Download:</b> Gerade bei großen Videodateien spürbar.</li>
</ul>
<h2>Wie SoundLayers damit umgeht</h2>
<p>SoundLayers verarbeitet alle Aufnahmen auf dem Gerät. Nichts wird hochgeladen, es gibt kein Konto, und jedes Werkzeug funktioniert offline. Die App sammelt laut Store-Eintrag keine Daten, und zum Bearbeiten braucht sie keine Internetverbindung. Die eingesetzten Modelle, darunter GTCRN, DPDFNet, Spleeter und YAMNet, sind Open-Source-Modelle, die lokal laufen.</p>
<h2>Checkliste für sensible Aufnahmen</h2>
<ol class="checks">
<li><b>Einverständnis</b> Nimm andere Personen nur mit ihrem Einverständnis auf, egal ob Meeting, Interview oder Gespräch.</li>
<li><b>Zweck klären</b> Sag, wofür die Aufnahme verwendet wird, und halte dich daran.</li>
<li><b>Werkzeug prüfen</b> Lies nach, ob ein Dienst Dateien hochlädt, wie lange er sie speichert und ob er sie für Training nutzt.</li>
<li><b>Speicherort</b> Achte darauf, wo die exportierte Datei landet, etwa in einem automatisch synchronisierten Cloud-Ordner.</li>
<li><b>Teilen bewusst</b> Verschicke nur die bearbeitete Endfassung und nur an die Personen, die sie brauchen.</li>
<li><b>Aufräumen</b> Lösche Rohaufnahmen, die du nicht mehr brauchst.</li>
</ol>
<h2>Besonders sensible Bereiche</h2>
<div class="table-scroll"><table>
<tr><th>Bereich</th><th>Warum Vorsicht</th></tr>
<tr><td>Interne Meetings</td><td>Geschäftszahlen, Personalthemen, Pläne</td></tr>
<tr><td>Journalistische Interviews</td><td>Quellenschutz</td></tr>
<tr><td>Forschungsinterviews</td><td>Persönliche Daten von Teilnehmenden</td></tr>
<tr><td>Private Gespräche</td><td>Familie, Gesundheit, Beziehungen</td></tr>
</table></div>
<p>In Unternehmen, Redaktionen und Hochschulen gelten oft eigene Regeln für den Umgang mit Aufnahmen. Prüfe diese, bevor du ein Werkzeug einsetzt. Auch mit einem Offline-Werkzeug bleibt die Verantwortung für Einverständnis und sichere Aufbewahrung bei dir.</p>
<h2>Auch beim Teilen mitdenken</h2>
<p>Der sicherste Editor nützt wenig, wenn die fertige Datei danach unbedacht in einer großen Gruppe landet. Überlege vor dem Versand, wer die Aufnahme wirklich braucht, und schneide Passagen heraus, die für den Empfänger nicht relevant sind. Bei Videos gilt dasselbe für Bild und Ton: Hintergrundgespräche, Namen auf Bildschirmen oder Adressen können mehr verraten als beabsichtigt.</p>
<p>Tipp: Prüfe in den Einstellungen deines Handys, ob der Ordner mit exportierten Dateien automatisch in eine Cloud gesichert wird, und passe das bei sensiblen Aufnahmen an.</p>""",
     faq=[("Werden meine Aufnahmen bei SoundLayers hochgeladen?", "Nein. Alle Aufnahmen werden auf dem Gerät verarbeitet, es gibt kein Konto, und jedes Werkzeug funktioniert offline."),
          ("Warum ist Verarbeitung auf dem Gerät sicherer als ein Online-Dienst?", "Die Aufnahme verlässt dein Handy nicht. Es gibt keinen Upload, keine Speicherung auf fremden Servern und keine Verknüpfung mit einem Konto."),
          ("Muss ich Personen fragen, bevor ich sie aufnehme?", "Ja. Hol dir vor der Aufnahme das Einverständnis aller Beteiligten und sag, wofür die Aufnahme verwendet wird.")],
     related=["offline-audio-editor", "meeting-recording", "interview-recording"]),
]
