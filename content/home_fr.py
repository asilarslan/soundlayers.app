# Textes d’interface français de soundlayers.app (SoundLayers: AI Audio Editor, Android, com.asilarslan.soundlayers).
# Uniquement des faits de la fiche Google Play ou des vrais écrans de l’app ; pas de notes, d’avis, de chiffres ni de prix inventés.
# L’app est en anglais : les libellés d’interface restent en anglais.

HOME = dict(
    name="Français", locale="fr_FR", badge="fr", badge_alt="Disponible sur Google Play", lang_label="Langue",
    hubs=dict(k1="/fr/fonctions/", k2="/fr/usages/", k3="/fr/guides/", t1="/fr/supprimer-voix/", t2="/fr/couper-audio/"),
    title="SoundLayers : supprimer le bruit de fond et séparer les sons",
    desc=("Supprimez le bruit de fond d’une voix, isolez chaque intervenant et séparez voix et musique sur Android. "
          "IA sur l’appareil : aucun envoi, hors ligne."),
    manifest_desc="Éditeur audio IA sur l’appareil pour Android, plus un outil gratuit en ligne pour supprimer la voix et couper un audio.",
    nav=dict(k1="Fonctions", k2="Usages", k3="Guides", t1="Supprimer la voix (gratuit)", get="Obtenir l’app"),
    emoji="🎧",
    eyebrow="Éditeur audio IA sur l’appareil pour Android",
    h1="Une voix nette. Chaque son à sa place.",
    sub=("SoundLayers retire la circulation, le vent et la réverbération de la pièce d’un enregistrement vocal, donne une piste "
         "à chaque intervenant et sépare une chanson en voix et instrumental. L’IA tourne sur votre téléphone : rien n’est "
         "envoyé et tous les outils fonctionnent hors ligne."),
    compat="Gratuit sur Google Play · abonnement Pro facultatif · téléphones Android · appli en anglais",
    qr="Scannez avec l’appareil photo de votre téléphone pour obtenir l’app",
    gallery_h2="De vraies pistes, pas un simple filtre",
    gallery_lead="Chaque outil crée des pistes que vous pouvez couper, écouter en solo et rééquilibrer pendant la lecture.",
    gallery=[("voice-cleanup", "Voice Cleanup", "voice-cleanup"), ("speakers", "Speaker Layers", "speaker-layers"),
             ("music", "Vocals & Instrumental", "music-separation"), ("detection", "Detected Sounds", "sound-detection"),
             ("presets", "Voice Focus", "voice-cleanup"), ("export", "Export Ready", "video-sound-cleanup")],
    k1_h2="Fonctions", k1_lead="Ce que fait chaque outil, pour quels enregistrements et comment obtenir le meilleur résultat.",
    k2_h2="Usages", k2_lead="Podcasts, interviews, réunions, vidéos en extérieur avec du vent, vlogs, cours et karaoké.",
    k3_h2="Guides",
    tools_h2="Outils audio gratuits",
    t1_h2="Supprimer la voix d’une chanson en ligne", t1_p="Créez rapidement une version karaoké d’une chanson stéréo, directement dans votre navigateur.", t1_btn="Supprimer la voix",
    t2_h2="Couper un audio gratuitement", t2_p="Coupez, ajoutez des fondus, normalisez un fichier audio et téléchargez un WAV. Rien n’est envoyé.", t2_btn="Couper l’audio",
    how_h2="Comment ça marche",
    steps=[("Importer ou enregistrer", "Ouvrez un audio ou une vidéo depuis vos fichiers ou votre galerie, ou enregistrez audio et vidéo dans l’app."),
           ("Choisir un preset", "Clean Voice, Podcast Voice, Outdoor Recording, Voice Focus, Speaker Layers ou la séparation musicale."),
           ("Obtenir de vraies pistes", "Enhanced Speech et Background Residual, une piste par intervenant, ou Vocals et Instrumental."),
           ("Mixer pendant la lecture", "Coupez, écoutez en solo et réglez chaque piste, comparez Before et After, ajoutez EQ, gate ou compresseur."),
           ("Exporter", "Enregistrez en M4A ou en WAV sans perte, ou une vidéo avec le son retravaillé. Chaque export est vérifié.")],
    features_h2="Ce que vous obtenez",
    features=[("Voice Cleanup", "Retire la circulation, le vent, la pluie, le ronflement électrique et le bruit de la pièce avec un modèle IA pleine bande 48 kHz."),
              ("Speaker Layers", "Une piste par personne dans les réunions, interviews et podcasts, plus une piste d’arrière-plan."),
              ("Voix qui se chevauchent", "Quand plusieurs personnes parlent en même temps, un modèle sur l’appareil sépare les voix."),
              ("Séparation musicale", "Vocals et Instrumental sur votre téléphone, pour un karaoké ou avec Instrumental Focus."),
              ("Détection des sons", "Parole, musique, véhicules, animaux, nature et sons du quotidien repérés sur la timeline."),
              ("Édition Pro", "EQ 5 bandes, filtres passe-haut et passe-bas, noise gate, compresseur, limiteur et fondus.")],
    shots_h2="Dans l’app",
    shots_alt=["Voice Cleanup avec les pistes Enhanced Speech et Background Residual et le bouton Before/After",
               "Speaker Layers pour une réunion d’équipe, avec une piste par intervenant",
               "Séparation musicale en pistes Vocals et Instrumental",
               "Marqueurs Detected Sounds comme Speech sur la timeline, et presets",
               "Détails du preset Voice Focus : modèle, pistes créées, durée estimée et appareil",
               "Confirmation Export Ready après un export vérifié"],
    privacy_h2="La confidentialité par conception",
    privacy_p="Vos enregistrements restent sur votre appareil. SoundLayers ne collecte aucune donnée et n’a pas besoin de connexion Internet pour l’édition.",
    privacy_points=["L’IA tourne entièrement sur votre téléphone", "Aucun envoi, aucun compte",
                    "Tous les outils fonctionnent hors ligne", "Pas de publicité, pas d’analytics, pas de pistage"],
    faq_h2="Questions fréquentes",
    faq=[("SoundLayers peut-il supprimer le bruit de fond d’un enregistrement vocal ?", "Oui. Voice Cleanup retire la circulation, le vent, la pluie, le ronflement électrique et le bruit de la pièce de la parole. Vous obtenez deux vraies pistes, Enhanced Speech et Background Residual, et vous décidez quelle part de l’ambiance garder."),
         ("Peut-il séparer les personnes d’une réunion ou d’une interview ?", "Oui. Speaker Layers crée une piste par personne pour les passages où elle parle, plus une piste d’arrière-plan. Le nombre d’intervenants est détecté automatiquement ou réglé par vous, et les voix qui se chevauchent peuvent être séparées."),
         ("Puis-je enlever la voix d’une chanson ?", "Oui. La séparation musicale divise une chanson en Vocals et Instrumental sur votre téléphone. Utilisez Vocal Remover pour une piste façon karaoké ou Instrumental Focus pour mettre les instruments en avant."),
         ("Est-ce que ça fonctionne avec les vidéos ?", "Oui. Importez une vidéo ou filmez-la dans l’app, retravaillez le son et exportez la vidéo avec le nouveau son. L’image reste intacte, sans réencodage."),
         ("Mon audio est-il envoyé quelque part ?", "Non. Tout le traitement se fait sur votre appareil. Il n’y a pas de compte, et l’édition ne nécessite aucune connexion Internet."),
         ("Qu’est-ce qui est gratuit et qu’apporte Pro ?", "L’enregistrement, l’import, la détection des sons, la réduction de bruit DSP, l’EQ manuel et l’export M4A sont gratuits, et vous pouvez essayer chaque preset IA sur les 30 premières secondes d’un enregistrement. Pro débloque le nettoyage vocal IA sur toute la durée, Speaker Layers, la séparation musicale, l’export vidéo, l’export WAV, la dynamique et les fondus."),
         ("Existe-t-il une version iPhone ?", "Ce site présente l’app Android disponible sur Google Play. L’outil gratuit pour supprimer la voix et l’outil pour couper un audio de ce site fonctionnent dans n’importe quel navigateur.")],
    cta_h2="Prêt à entendre la différence ?",
    cta_p="Voix nettoyées, une piste par intervenant et séparation musicale, le tout sur votre téléphone.",
    footer_app="App", footer_k1="Fonctions", footer_more="Usages et guides", footer_legal="Mentions légales",
    privacy="Politique de confidentialité", terms="Conditions d’utilisation", support="Assistance", copyright="SoundLayers",
    sticky="Obtenir SoundLayers",
    home="Accueil", related="À lire aussi", updated="Mis à jour",
    inline_cta="Envie de le faire sur votre téléphone ? SoundLayers s’en charge avec une IA sur l’appareil, sans rien envoyer.",
    back="Retour à l’accueil",
    example="Écran de l’app SoundLayers",
    hub=dict(
        k1=("Fonctions SoundLayers : Voice Cleanup, Speaker Layers, voix", "Tous les outils de SoundLayers expliqués : nettoyage vocal IA, une piste par intervenant, voix superposées, séparation musicale, détection et son vidéo.",
            "Fonctions", "Ce que fait chaque outil et quand l’utiliser."),
        k2=("Nettoyer l’audio d’un podcast, d’une interview ou d’une vidéo", "Comment nettoyer et séparer l’audio de podcasts, d’interviews, de réunions enregistrées, de vidéos avec du vent, de vlogs, de cours et de karaokés.",
            "Usages", "Des méthodes pour les enregistrements que vous faites vraiment."),
        k3=("Guides audio : bruit de fond, M4A ou WAV, enregistrer au mobile", "Guides pour un meilleur son : supprimer le bruit de fond, M4A ou WAV, mieux enregistrer au téléphone, IA ou réduction de bruit, et confidentialité.",
            "Guides", "Des conseils concrets pour des enregistrements plus propres."),
    ),
    t1=dict(
        title="Enlever la voix d’une chanson en ligne gratuitement (karaoké)",
        desc="Enlevez la voix d’une chanson stéréo gratuitement dans votre navigateur grâce à l’annulation du canal central. Sans envoi ni inscription, export en WAV.",
        h1="Supprimer la voix d’une chanson en ligne, gratuitement",
        intro="Choisissez une chanson stéréo : l’outil annule ce qui se trouve au centre du mixage, en général la voix principale. Tout se passe dans votre navigateur, votre fichier n’est jamais envoyé.",
        pick="Choisir une chanson",
        mode="Mode", modes={"karaoke": "Supprimer la voix (karaoké)", "center": "Garder le centre seul (aperçu de la voix)"},
        bass="Garder les basses sous (Hz)",
        empty="La forme d’onde s’affiche ici",
        play="Lecture", compare="Écouter l’original", download="Télécharger le WAV",
        working="Traitement…", ready="C’est prêt. Appuyez sur Lecture pour écouter.",
        mono="Ce fichier est en mono : les canaux gauche et droit sont identiques, et l’annulation du centre supprimerait tout. Utilisez un fichier stéréo.",
        error="Votre navigateur n’a pas pu décoder ce fichier. Essayez MP3, M4A, WAV ou OGG.",
        note="Cet outil fonctionne dans votre navigateur et votre fichier n’est pas envoyé. Il donne les meilleurs résultats sur des mixages studio stéréo avec une voix principale centrée.",
        upsell="Envie d’une vraie séparation IA en Vocals et Instrumental ? SoundLayers le fait sur votre téléphone, sans envoi.",
        body="""<h2>Comment fonctionne cet outil</h2>
<p>L’outil utilise une technique classique : l’annulation du canal central. Dans la plupart des mixages studio, la voix principale est placée exactement au milieu, c’est-à-dire qu’elle est identique dans les canaux gauche et droit. Les guitares, claviers et chœurs sont souvent répartis sur les côtés. Si l’on soustrait le canal droit du canal gauche, tout ce qui est identique des deux côtés s’annule, et la voix centrée disparaît en grande partie.</p>
<p>Le revers, c’est que la basse et la grosse caisse sont généralement centrées elles aussi : elles disparaîtraient avec la voix. C’est le rôle du réglage Garder les basses : les fréquences sous la valeur choisie sont conservées depuis le mixage d’origine, et le groove reste. Le mode Garder le centre seul fait l’inverse et vous laisse entendre à peu près ce qui a été retiré.</p>
<h2>Quand ça marche, et quand ça ne marche pas</h2>
<div class="table-scroll"><table>
<tr><th>Enregistrement</th><th>Résultat</th></tr>
<tr><td>Mixage studio pop ou rock avec une voix centrée</td><td>En général, une bonne piste karaoké</td></tr>
<tr><td>Voix avec beaucoup de réverbération stéréo ou doublée</td><td>La voix sèche part, un écho fantôme reste</td></tr>
<tr><td>Enregistrements live et vieux mixages quasi mono</td><td>Suppression faible ou irrégulière</td></tr>
<tr><td>Fichiers mono</td><td>Ne fonctionne pas, tout s’annule</td></tr>
</table></div>
<h2>Annulation du centre ou séparation par IA</h2>
<p>L’annulation du centre ne regarde que la position d’un son dans l’image stéréo : elle retire aussi les instruments placés au centre et laisse les voix étalées sur les côtés. La séparation musicale par IA fonctionne autrement : un modèle entraîné reconnaît ce à quoi ressemble une voix et divise la chanson en une piste Vocals et une piste Instrumental, quel que soit le panoramique. Dans SoundLayers, cela se fait sur votre téléphone, et vous pouvez ensuite couper, écouter en solo ou rééquilibrer les deux pistes avant l’export.</p>
<h2>Conseils</h2>
<ul>
<li><b>Partez de la meilleure source possible.</b> Un WAV ou un fichier à haut débit s’annule plus proprement qu’un flux compressé à bas débit.</li>
<li><b>Commencez avec Garder les basses vers 120 Hz</b>, puis montez si le bas du spectre semble trop maigre.</li>
<li><b>N’utilisez que de la musique que vous avez le droit d’utiliser</b>, par exemple pour vous entraîner à chanter chez vous.</li>
</ul>""",
        faq=[("Cet outil pour supprimer la voix est-il gratuit ?", "Oui. Sans inscription et sans limite. Téléchargez le résultat au format WAV."),
             ("Ma chanson est-elle envoyée sur un serveur ?", "Non. L’audio est décodé et traité avec la Web Audio API dans votre navigateur et ne quitte jamais votre appareil."),
             ("Pourquoi j’entends encore un peu la voix ?", "La réverbération, les voix doublées et les chœurs sont souvent étalés dans l’image stéréo, ils ne s’annulent donc pas. La séparation par IA les gère beaucoup mieux."),
             ("Est-ce que ça marche avec une vidéo ?", "Si votre navigateur sait décoder la piste audio du fichier, oui. Le téléchargement contient uniquement l’audio traité.")],
    ),
    t2=dict(
        title="Couper un audio en ligne gratuitement : fondus et normalisation",
        desc="Coupez un fichier audio en ligne, ajoutez un fondu en entrée et en sortie, normalisez le volume et téléchargez un WAV. Tout se passe dans le navigateur.",
        h1="Couper un audio gratuitement",
        intro="Choisissez un fichier audio, réglez le début et la fin, ajoutez des fondus et normalisez le niveau. Tout se passe dans votre navigateur, votre enregistrement n’est jamais envoyé.",
        pick="Choisir un fichier audio",
        empty="La forme d’onde s’affiche ici",
        start="Début", end="Fin", fade_in="Fondu d’entrée", fade_out="Fondu de sortie", normalize="Normaliser", off="Désactivé",
        play="Écouter la sélection", download="Télécharger le WAV",
        working="Décodage…", selection="Sélection",
        error="Votre navigateur n’a pas pu décoder ce fichier. Essayez MP3, M4A, WAV ou OGG.",
        note="Cet outil fonctionne dans votre navigateur et votre fichier n’est pas envoyé. Le téléchargement est un fichier WAV non compressé.",
        upsell="Besoin de retirer un bruit, de séparer des intervenants ou d’exporter une vidéo avec un son propre ? SoundLayers le fait sur votre téléphone.",
        body="""<h2>Comment couper un fichier audio</h2>
<ol class="checks">
<li><b>Choisissez un fichier</b> MP3, M4A, WAV, OGG et l’audio de nombreuses vidéos fonctionnent, tant que votre navigateur sait les décoder.</li>
<li><b>Réglez le début et la fin</b> Déplacez les curseurs ; la partie surlignée de la forme d’onde est celle que vous gardez. Vérifiez la coupe avec Écouter la sélection.</li>
<li><b>Ajoutez des fondus</b> Un court fondu d’entrée et de sortie, d’une demi-seconde à une seconde, évite les clics aux points de coupe et adoucit le début et la fin.</li>
<li><b>Normalisez</b> La normalisation monte ou baisse l’ensemble du clip pour que son pic le plus fort atteigne -1 ou -3 dBFS. L’équilibre interne du clip ne change pas.</li>
<li><b>Téléchargez le WAV</b> Le résultat est un fichier WAV non compressé que n’importe quel éditeur ou app peut ouvrir.</li>
</ol>
<h2>Pourquoi le WAV ?</h2>
<p>Le WAV stocke l’audio sans compression : couper un fichier n’ajoute donc aucune perte de qualité supplémentaire. Les fichiers sont plus lourds qu’un MP3 ou un M4A, environ 10 Mo par minute en stéréo qualité CD. Si vous avez besoin d’un fichier plus léger pour le partager, convertissez le WAV terminé une seule fois, tout à la fin.</p>
<div class="table-scroll"><table>
<tr><th>Format</th><th>Compression</th><th>Idéal pour</th></tr>
<tr><td>WAV</td><td>Aucune (sans perte)</td><td>Montage, archivage, transfert vers un autre logiciel</td></tr>
<tr><td>M4A (AAC)</td><td>Avec perte, efficace</td><td>Partage, mémos vocaux, podcasts</td></tr>
<tr><td>MP3</td><td>Avec perte</td><td>Compatibilité maximale</td></tr>
</table></div>
<h2>Couper ou nettoyer</h2>
<p>Un outil de coupe agit sur la durée ; il ne change pas le contenu de l’enregistrement. Si le problème vient du vent, de la circulation ou d’un frigo qui ronronne sous une voix, il faut une suppression du bruit. SoundLayers sépare la voix de l’arrière-plan avec une IA sur l’appareil, vous donne les deux sous forme de pistes, puis vous laisse exporter en M4A, en WAV ou une vidéo avec le son retravaillé.</p>""",
        faq=[("Cet outil pour couper un audio est-il gratuit ?", "Oui. Sans inscription et sans filigrane. Téléchargez le résultat au format WAV."),
             ("Mon fichier est-il envoyé ?", "Non. Il est décodé et traité dans votre navigateur et ne quitte jamais votre appareil."),
             ("Puis-je exporter en MP3 ?", "Cet outil exporte uniquement en WAV, pour éviter une compression de plus. N’importe quel convertisseur peut ensuite transformer le WAV en MP3 ou M4A."),
             ("Y a-t-il une limite de durée ?", "Seulement la mémoire de votre appareil. Les enregistrements très longs demandent plus de mémoire pour être décodés dans le navigateur.")],
    ),
    disclaimer="Les résultats varient selon l’enregistrement ; aucun outil ne peut garantir qu’un son sera entièrement supprimé ou isolé. Ne traitez que des enregistrements que vous avez le droit d’utiliser.",
    not_found=("Page introuvable", "Cette page n’existe pas. Essayez l’outil gratuit pour supprimer la voix ou parcourez les guides."),
)
