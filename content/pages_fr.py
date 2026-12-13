# Pages de contenu françaises de soundlayers.app (voir PAGES_SPEC.md).
# Public visé : France, Belgique, Suisse, Québec. L’app est en anglais : libellés d’interface en anglais.
# Règles : uniquement des faits de la fiche Google Play et des vrais écrans ; pas de prix, de notes ni de chiffres inventés ;
# jamais de promesse qu’un son peut toujours être entièrement supprimé.

PAGES = [
dict(key="voice-cleanup", kind="k1", lang="fr", path="/fr/fonctions/nettoyer-la-voix/",
     title="Nettoyer une voix : supprimer le bruit de fond avec l’IA",
     desc="Retirez circulation, vent, pluie, ronflement et bruit de pièce d’une voix avec Voice Cleanup : deux pistes réelles, quatre presets, traitement sur Android.",
     h1="Nettoyer une voix avec l’IA, directement sur votre téléphone",
     intro="Une voix enregistrée au téléphone traîne souvent avec elle la rue, le vent ou le ronronnement d’un frigo. Voice Cleanup sépare la parole du reste et vous laisse choisir quelle part de l’ambiance garder.",
     img="voice-cleanup",
     body="""<h2>Ce que fait Voice Cleanup</h2>
<p>Voice Cleanup est l’outil de nettoyage vocal de SoundLayers. Il s’attaque aux bruits qui gâchent le plus souvent un enregistrement de parole : la circulation, le vent, la pluie, le ronflement électrique (le fameux 50 Hz d’une alimentation ou d’un néon) et le bruit de la pièce, comme une ventilation ou une réverbération légère. Le traitement repose sur un modèle IA pleine bande à 48 kHz qui tourne sur votre téléphone : rien n’est envoyé, et l’outil fonctionne hors ligne.</p>
<p>La différence avec un simple filtre, c’est que le résultat n’est pas une piste unique « débruitée ». Vous obtenez deux vraies pistes :</p>
<ul>
<li><b>Enhanced Speech</b> : la voix nettoyée par le modèle.</li>
<li><b>Background Residual</b> : tout ce que le modèle a retiré.</li>
</ul>
<p>Comme les deux restent disponibles, vous pouvez remettre un peu d’ambiance si la voix seule sonne trop « en studio », ou couper complètement le fond pour un mémo très sec.</p>
<h2>Les quatre presets</h2>
<p>Chaque preset suit une chaîne de traitement documentée, pour que vous sachiez ce qui est appliqué :</p>
<div class="table-scroll"><table>
<tr><th>Preset</th><th>Pour quoi</th></tr>
<tr><td>Clean Voice</td><td>Mémos, messages, enregistrements vocaux du quotidien</td></tr>
<tr><td>Podcast Voice</td><td>Une voix pleine et régulière pour un épisode</td></tr>
<tr><td>Outdoor Recording</td><td>Rue, terrasse, parc, vent et circulation</td></tr>
<tr><td>Voice Focus</td><td>Voix au premier plan, ambiance gardée en retrait</td></tr>
</table></div>
<p>Avant de lancer un preset, la fiche affiche le modèle utilisé, les pistes qui seront créées, la durée de l’audio et une estimation du temps de traitement mesurée pour votre téléphone. Un mode rapide (Fast mode) limite la bande de la parole à 8 kHz, ce qui suffit souvent pour une voix parlée.</p>
<h2>Nettoyer une voix pas à pas</h2>
<ol>
<li>Importez un audio ou une vidéo depuis vos fichiers ou votre galerie, ou enregistrez directement dans l’app.</li>
<li>Dans <b>Presets</b>, choisissez Clean Voice, Podcast Voice, Outdoor Recording ou Voice Focus.</li>
<li>Une fois le traitement terminé, la section <b>Sound Layers</b> affiche Enhanced Speech et Background Residual.</li>
<li>Lancez la lecture et réglez le curseur de gain de chaque piste en dB. Par exemple, baissez Background Residual vers -14 dB pour garder un soupçon d’ambiance.</li>
<li>Basculez entre <b>Before</b> et <b>After</b> pour comparer avec l’original.</li>
<li>Touchez <b>Export</b> et enregistrez en M4A, en WAV, ou la vidéo avec le son retravaillé.</li>
</ol>
<h2>Quels enregistrements s’y prêtent</h2>
<p>Le nettoyage donne les meilleurs résultats quand la voix reste plus forte que le bruit : un appel vocal enregistré dans la rue, un témoignage filmé près d’une route, un mémo au bureau avec la climatisation. Quand le bruit couvre la voix, quand la parole est saturée ou très lointaine, le modèle a moins de matière pour travailler : les résultats varient avec l’enregistrement, et une partie du bruit peut rester audible ou la voix peut sonner légèrement métallique. Dans ce cas, gardez un peu de Background Residual plutôt que de le couper à fond : une voix naturelle avec un fond discret passe mieux qu’une voix sur-traitée.</p>
<h2>Conseils pour un meilleur résultat</h2>
<ul>
<li><b>Rapprochez le micro de la bouche</b> : 20 à 30 cm changent tout pour le rapport voix/bruit.</li>
<li><b>Évitez la saturation</b> : un niveau trop fort ne se répare pas, un niveau un peu faible si.</li>
<li><b>Exportez en WAV</b> si le fichier doit encore passer dans un logiciel de montage, en M4A pour le partager.</li>
</ul>
<p>En version gratuite, vous pouvez essayer chaque preset IA sur les 30 premières secondes d’un enregistrement ; Pro débloque le nettoyage sur toute la durée.</p>""",
     faq=[("Voice Cleanup supprime-t-il tout le bruit ?", "Il retire une grande partie de la circulation, du vent, de la pluie, du ronflement et du bruit de pièce, mais les résultats varient avec l’enregistrement. Si la voix est couverte par le bruit, il peut en rester une partie."),
          ("Pourquoi deux pistes plutôt qu’un fichier nettoyé ?", "Parce que vous gardez le contrôle : Enhanced Speech contient la voix, Background Residual le reste. Vous dosez l’ambiance au lieu de subir un réglage fixe."),
          ("Faut-il une connexion Internet ?", "Non. Le modèle tourne sur votre téléphone, rien n’est envoyé et aucun compte n’est nécessaire.")],
     related=["how-to-remove-background-noise", "wind-noise", "ai-voice-cleanup-vs-noise-reduction"]),

dict(key="speaker-layers", kind="k1", lang="fr", path="/fr/fonctions/separer-les-intervenants/",
     title="Séparer les intervenants d’un enregistrement en pistes",
     desc="Speaker Layers crée une piste par personne dans une réunion, une interview ou un podcast, plus une piste de fond. Coupez, isolez ou rééquilibrez chaque voix.",
     h1="Une piste par intervenant avec Speaker Layers",
     intro="Dans une interview ou une réunion, une personne parle trop fort et l’autre se perd au fond de la pièce. Speaker Layers donne une piste à chacun pour que vous puissiez équilibrer les voix après coup.",
     img="speakers",
     body="""<h2>Le problème des enregistrements à plusieurs</h2>
<p>Quand un seul téléphone enregistre plusieurs personnes, les niveaux sont rarement équilibrés. Celui qui est près du micro domine, celle qui est en bout de table paraît lointaine, et la personne qui pose les questions est parfois plus forte que l’invité. Monter le volume global ne règle rien : tout monte ensemble, y compris le bruit et la voix déjà trop forte.</p>
<h2>Ce que fait Speaker Layers</h2>
<p>Speaker Layers analyse l’enregistrement et crée une piste par personne, pour les passages où elle parle, plus une piste d’arrière-plan pour le reste. Dans la section Sound Layers, vous voyez par exemple :</p>
<ul>
<li><b>Speaker 1</b>, <b>Speaker 2</b>, <b>Speaker 3</b> : « The parts where this person speaks ».</li>
<li>Une piste de fond avec l’ambiance et les bruits entre les prises de parole.</li>
</ul>
<p>Le nombre d’intervenants est détecté automatiquement, mais vous pouvez aussi le fixer vous-même si vous savez combien de personnes étaient présentes. C’est utile quand deux voix se ressemblent ou quand une personne ne dit que quelques mots. Le traitement est indiqué par un libellé comme « Speaker Layers · GTCRN 16 kHz » et tout se passe sur votre téléphone.</p>
<h2>À quoi ça sert concrètement</h2>
<div class="table-scroll"><table>
<tr><th>Situation</th><th>Réglage typique</th></tr>
<tr><td>Interview avec un invité trop faible</td><td>Monter la piste de l’invité de +3 à +6 dB</td></tr>
<tr><td>Réunion où une personne parle très fort</td><td>Baisser sa piste de quelques dB</td></tr>
<tr><td>Podcast à deux voix</td><td>Équilibrer, puis réduire la piste de fond</td></tr>
<tr><td>Retrouver ce qu’a dit une personne</td><td>Écouter sa piste en solo avec S</td></tr>
</table></div>
<h2>Séparer les intervenants pas à pas</h2>
<ol>
<li>Importez l’enregistrement depuis vos fichiers ou votre galerie, ou enregistrez la conversation dans l’app.</li>
<li>Choisissez <b>Speaker Layers</b> dans les presets. Laissez la détection automatique ou indiquez le nombre de personnes.</li>
<li>Une fois les pistes créées, lancez la lecture. Chaque carte affiche une forme d’onde : vous voyez d’un coup d’œil qui parle quand.</li>
<li>Utilisez <b>S</b> pour écouter une personne seule, le bouton haut-parleur pour la couper, et le curseur de gain pour l’équilibrer.</li>
<li>Réduisez la piste de fond si l’ambiance gêne, puis comparez avec <b>Before</b> / <b>After</b>.</li>
<li>Exportez en M4A, en WAV ou en vidéo avec le son retravaillé.</li>
</ol>
<h2>Les limites à connaître</h2>
<p>La séparation suit les passages où chaque personne parle. Si deux personnes parlent en même temps, la fonction de séparation des voix qui se chevauchent prend le relais, mais un modèle ne fait jamais un découpage parfait : un rire, une interjection très courte ou deux voix très proches peuvent atterrir sur la mauvaise piste. Les résultats varient avec l’enregistrement, la distance au micro et la réverbération de la pièce.</p>
<h2>Enregistrer pour mieux séparer</h2>
<ul>
<li><b>Placez le téléphone à égale distance</b> des intervenants, posé sur une surface stable.</li>
<li><b>Évitez de parler en même temps</b> autant que possible : laissez l’autre finir.</li>
<li><b>Choisissez une pièce calme</b>, avec des rideaux ou des meubles qui limitent l’écho.</li>
<li><b>Prévenez les participants</b> que vous enregistrez et obtenez leur accord.</li>
</ul>
<p>Speaker Layers fait partie de l’abonnement Pro de SoundLayers ; la version gratuite permet d’essayer les presets IA sur les 30 premières secondes.</p>""",
     faq=[("Combien d’intervenants peut-on séparer ?", "Le nombre est détecté automatiquement ou réglé par vous. L’écran montre par exemple Speaker 1, Speaker 2 et Speaker 3, plus une piste de fond."),
          ("Et si deux personnes parlent en même temps ?", "La séparation des voix qui se chevauchent peut écarter deux voix au même moment, ou deux à trois personnes qui parlent tout du long. Le résultat dépend de l’enregistrement."),
          ("Les voix sont-elles envoyées pour être analysées ?", "Non. L’analyse se fait sur votre téléphone, sans compte et sans connexion.")],
     related=["meeting-recording", "interview-recording", "overlapping-voices"]),

dict(key="overlapping-voices", kind="k1", lang="fr", path="/fr/fonctions/separer-voix-superposees/",
     title="Séparer des voix qui parlent en même temps dans un audio",
     desc="Quand deux ou trois personnes parlent en même temps, un modèle sur l’appareil sépare les voix superposées. Fonctionnement, limites et méthode dans l’app.",
     h1="Séparer des voix qui se chevauchent",
     intro="Les conversations naturelles sont pleines de phrases qui se croisent. SoundLayers peut écarter ces voix superposées pour que chacune redevienne compréhensible.",
     img="speakers",
     body="""<h2>Pourquoi les voix superposées posent problème</h2>
<p>Une discussion animée, un débat, une interview où l’invité répond avant la fin de la question : dès que deux personnes parlent en même temps, l’enregistrement devient difficile à écouter et encore plus difficile à retranscrire. Les deux voix occupent les mêmes fréquences, entre 100 Hz et 8 kHz environ pour l’essentiel de l’intelligibilité. Un égaliseur ne peut donc pas les séparer : couper une bande de fréquences retire un morceau des deux voix à la fois.</p>
<h2>Ce que fait le modèle</h2>
<p>SoundLayers utilise un modèle sur l’appareil entraîné à reconnaître les caractéristiques de chaque voix (timbre, hauteur, rythme) et à les répartir sur des pistes différentes. Il couvre deux situations :</p>
<ul>
<li><b>Deux voix au même moment</b> : un passage court où deux personnes se coupent la parole.</li>
<li><b>Deux à trois personnes qui parlent tout du long</b> : une conversation où les prises de parole se croisent sans cesse.</li>
</ul>
<p>Le résultat arrive dans la section Sound Layers sous forme de pistes Speaker 1, Speaker 2 et éventuellement Speaker 3, que vous pouvez écouter en solo, couper ou rééquilibrer pendant la lecture. Tout le calcul reste sur votre téléphone.</p>
<h2>Dans quels cas c’est utile</h2>
<div class="table-scroll"><table>
<tr><th>Enregistrement</th><th>Ce que vous gagnez</th></tr>
<tr><td>Interview où l’invité coupe la parole</td><td>Une réponse audible sans la question par-dessus</td></tr>
<tr><td>Réunion animée</td><td>Retrouver ce qu’a dit chaque personne</td></tr>
<tr><td>Podcast en conversation libre</td><td>Équilibrer deux voix qui se croisent</td></tr>
<tr><td>Témoignage avec un proche qui intervient</td><td>Mettre la voix principale en avant</td></tr>
</table></div>
<h2>Méthode dans l’app</h2>
<ol>
<li>Importez l’audio ou la vidéo, ou enregistrez la conversation dans l’app.</li>
<li>Lancez <b>Speaker Layers</b>. Si vous savez combien de personnes parlent, indiquez-le : cela aide le modèle.</li>
<li>Repérez les passages superposés sur les formes d’onde des cartes Speaker : ce sont les zones où plusieurs pistes sont actives en même temps.</li>
<li>Touchez <b>S</b> sur une piste pour l’écouter seule et vérifier la séparation.</li>
<li>Baissez la voix qui gêne de quelques dB plutôt que de la couper complètement : la transition reste naturelle.</li>
<li>Comparez avec <b>Before</b> / <b>After</b>, puis exportez.</li>
</ol>
<h2>Ce qu’il faut attendre</h2>
<p>Séparer des voix superposées est l’une des tâches les plus difficiles en audio. Le modèle obtient de bons résultats quand les voix sont distinctes (une voix grave et une voix aiguë, par exemple) et proches du micro. Quand deux voix se ressemblent beaucoup, quand la pièce résonne ou quand une personne parle très loin, il peut rester des traces d’une voix dans la piste de l’autre, ou de légers artefacts. Les résultats varient avec l’enregistrement : écoutez toujours chaque piste en solo avant d’exporter.</p>
<h2>Réduire les chevauchements à la source</h2>
<ul>
<li><b>Fixez une règle simple</b> au début d’une interview : on laisse l’autre finir sa phrase.</li>
<li><b>Placez le téléphone au centre</b>, à égale distance des personnes.</li>
<li><b>Évitez les pièces vides</b> et carrelées, où l’écho mélange encore plus les voix.</li>
<li><b>Demandez l’accord</b> de chaque personne enregistrée.</li>
</ul>
<p>La séparation des voix fait partie des fonctions Pro de SoundLayers.</p>""",
     faq=[("Combien de voix superposées peut-on séparer ?", "Deux voix au même moment, ou deux à trois personnes qui parlent tout au long de l’enregistrement."),
          ("La séparation est-elle parfaite ?", "Non, aucun modèle ne l’est. Des traces d’une voix peuvent rester dans l’autre piste, surtout si les voix se ressemblent ou si la pièce résonne."),
          ("Puis-je l’utiliser sur une vidéo ?", "Oui. Importez la vidéo, séparez les voix, puis exportez la vidéo avec le son retravaillé ; l’image n’est pas réencodée.")],
     related=["speaker-layers", "interview-recording", "podcast-audio"]),

dict(key="music-separation", kind="k1", lang="fr", path="/fr/fonctions/separer-voix-et-musique/",
     title="Séparer la voix et la musique d’une chanson sur Android",
     desc="Divisez une chanson en pistes Vocals et Instrumental sur votre téléphone, pour un karaoké avec Vocal Remover ou pour mettre les instruments en avant.",
     h1="Séparer voix et instrumental d’une chanson",
     intro="Isoler la voix d’un morceau ou ne garder que la musique demandait autrefois un studio. SoundLayers le fait sur votre téléphone et vous rend deux pistes que vous mixez librement.",
     img="music",
     body="""<h2>Ce que fait la séparation musicale</h2>
<p>La séparation musicale divise une chanson en deux pistes :</p>
<ul>
<li><b>Vocals</b> : « Separated singing and voice », la voix principale et les voix chantées.</li>
<li><b>Instrumental</b> : « Everything except the vocals », tout le reste.</li>
</ul>
<p>Elle s’appuie sur Spleeter en version 2 pistes (le libellé « Spleeter 2-stem (Balanced) » s’affiche dans l’app), un modèle open source entraîné à reconnaître la voix dans un mixage. Contrairement à l’annulation du canal central, qui ne regarde que la position du son dans l’image stéréo, le modèle identifie ce qui ressemble à une voix, où qu’elle soit placée. Il fonctionne donc aussi sur des voix décalées sur un côté ou sur des fichiers mono.</p>
<h2>Deux façons de l’utiliser</h2>
<div class="table-scroll"><table>
<tr><th>Mode</th><th>Résultat</th><th>Usage</th></tr>
<tr><td>Vocal Remover</td><td>Voix retirée, musique gardée</td><td>Piste karaoké, entraînement au chant</td></tr>
<tr><td>Instrumental Focus</td><td>Instruments mis en avant, voix en retrait</td><td>Travailler un morceau à l’instrument</td></tr>
<tr><td>Vocals en solo</td><td>Voix seule</td><td>Étudier une mélodie, travailler la justesse</td></tr>
</table></div>
<h2>Séparer une chanson pas à pas</h2>
<ol>
<li>Importez le morceau depuis vos fichiers. Une vidéo de la galerie fonctionne aussi.</li>
<li>Choisissez la séparation musicale, avec Vocal Remover ou Instrumental Focus.</li>
<li>Les pistes Vocals et Instrumental apparaissent dans Sound Layers.</li>
<li>Pendant la lecture, réglez le gain : Vocals coupé pour un karaoké pur, ou à -10 dB pour garder une voix guide.</li>
<li>Ajoutez si besoin l’égaliseur 5 bandes ou des fondus pour soigner le début et la fin.</li>
<li>Exportez en M4A pour l’écouter partout, ou en WAV pour un montage ultérieur.</li>
</ol>
<h2>Ce qui influence le résultat</h2>
<p>La qualité de la source compte beaucoup. Un fichier WAV ou à haut débit se sépare plus proprement qu’un MP3 très compressé, dont les artefacts gênent le modèle. Les voix très réverbérées laissent souvent une traîne d’écho dans la piste Instrumental ; les chœurs empilés et les voix traitées par des effets peuvent être partagés entre les deux pistes. Les instruments qui occupent les mêmes fréquences que la voix, comme un saxophone ou une guitare solo, peuvent passer en partie dans Vocals. Les résultats varient donc d’un morceau à l’autre, et une voix ne disparaît pas toujours complètement.</p>
<h2>Conseils pratiques</h2>
<ul>
<li><b>Gardez une voix guide</b> à faible volume pour vos premières répétitions de karaoké.</li>
<li><b>Utilisez l’EQ</b> pour atténuer une traîne de voix restante dans les médiums, autour de 1 à 3 kHz.</li>
<li><b>Exportez en WAV</b> si vous comptez retravailler la piste dans un autre logiciel.</li>
<li><b>N’utilisez que de la musique que vous avez le droit d’utiliser</b>, par exemple pour un usage privé.</li>
</ul>
<h2>Sur le téléphone, sans envoi</h2>
<p>Dans SoundLayers, la séparation se fait entièrement sur l’appareil : le morceau n’est envoyé nulle part et aucune connexion n’est nécessaire. Vous pouvez donc préparer une piste karaoké dans le train ou en répétition, là où le réseau manque. La séparation musicale est incluse dans Pro ; la version gratuite permet de l’essayer sur les 30 premières secondes d’un morceau.</p>""",
     faq=[("Quelle différence avec un outil d’annulation du centre ?", "L’annulation du centre retire tout ce qui est au milieu de l’image stéréo, basse comprise, et ne fonctionne pas en mono. Le modèle de séparation reconnaît la voix elle-même et crée deux pistes distinctes."),
          ("La voix disparaît-elle complètement ?", "Pas toujours. La réverbération, les chœurs et certains instruments proches de la voix peuvent laisser des traces. Les résultats varient selon le morceau."),
          ("Puis-je séparer la musique d’une vidéo ?", "Oui, importez la vidéo depuis la galerie. Vous pouvez exporter l’audio ou la vidéo avec le son retravaillé.")],
     related=["karaoke-track", "audio-effects", "m4a-vs-wav"]),
dict(key="sound-detection", kind="k1", lang="fr", path="/fr/fonctions/detection-des-sons/",
     title="Détection des sons : repérer parole, musique et bruits",
     desc="La détection des sons sur l’appareil repère parole, musique, véhicules, animaux, nature et sons du quotidien sur la timeline. Touchez un repère pour y aller.",
     h1="Repérer chaque son d’un enregistrement",
     intro="Dans un long enregistrement, retrouver le passage où une voiture klaxonne ou où la musique démarre prend du temps. La détection des sons place des repères sur la timeline pour vous y emmener directement.",
     img="detection",
     body="""<h2>Ce que fait la détection des sons</h2>
<p>La fonction Detected Sounds analyse votre enregistrement et marque sur la timeline les grandes familles de sons qu’elle reconnaît : parole, musique, véhicules, animaux, nature et sons du quotidien. Chaque repère apparaît sous forme de puce avec le type de son, l’intervalle et un indice de confiance, par exemple « Speech 0:00–0:06 85% ». Touchez une puce et la lecture saute à cet endroit.</p>
<p>L’analyse s’appuie sur YAMNet, un modèle open source de classification audio, exécuté sur votre téléphone. Rien n’est envoyé, et la fonction fait partie de la version gratuite.</p>
<h2>Repères, pas pistes</h2>
<p>Un point important, que l’app rappelle elle-même : « Detected sounds are timeline markers. Only the layers above can be muted or adjusted. » Autrement dit, la détection vous dit <b>où</b> se trouve un son, elle ne l’extrait pas. Pour agir sur ce son, il faut créer de vraies pistes avec Voice Cleanup, Speaker Layers ou la séparation musicale, puis les régler dans Sound Layers.</p>
<p>Tant qu’aucune piste n’existe, l’écran l’indique clairement : « No separate layers yet — Run Voice Cleanup or Music Separation below to create real, controllable layers. »</p>
<h2>À quoi ça sert</h2>
<div class="table-scroll"><table>
<tr><th>Besoin</th><th>Comment la détection aide</th></tr>
<tr><td>Trouver les passages bruyants d’une interview</td><td>Repérer les marqueurs de véhicules ou de sons du quotidien</td></tr>
<tr><td>Vérifier qu’un vlog n’a pas de musique gênante</td><td>Chercher les repères de musique</td></tr>
<tr><td>Naviguer dans un long cours enregistré</td><td>Sauter d’un passage de parole à l’autre</td></tr>
<tr><td>Choisir le bon preset</td><td>Voir si le fond est surtout du vent, de la circulation ou des voix</td></tr>
</table></div>
<h2>Utiliser la détection pas à pas</h2>
<ol>
<li>Importez un audio ou une vidéo, ou enregistrez directement dans l’app.</li>
<li>Ouvrez le projet : les repères de Detected Sounds s’affichent sur la forme d’onde et sous forme de puces.</li>
<li>Touchez une puce pour écouter le passage concerné.</li>
<li>Selon ce que vous entendez, choisissez un preset adapté : Outdoor Recording pour la circulation et le vent, Speaker Layers pour plusieurs voix, la séparation musicale pour une chanson.</li>
<li>Réglez les pistes créées, comparez avec Before / After et exportez.</li>
</ol>
<h2>Bien lire les pourcentages</h2>
<p>Le pourcentage indique à quel point le modèle est sûr de sa classification sur ce segment. Un « Speech 85% » sur une voix claire est fiable ; un repère à faible pourcentage signale souvent un son ambigu, comme un bruit de vaisselle classé en son du quotidien ou une voix lointaine mélangée à la musique. Les sons très courts ou très faibles peuvent ne pas être repérés du tout. Servez-vous des repères comme d’une carte pour naviguer, et fiez-vous toujours à votre écoute.</p>
<h2>Conseils</h2>
<ul>
<li><b>Lancez la détection avant tout traitement</b> pour avoir une vue d’ensemble de l’enregistrement.</li>
<li><b>Sur un long fichier</b>, utilisez les repères de parole pour retrouver vite les moments importants.</li>
<li><b>Combinez avec les pistes</b> : la détection montre où agir, Voice Cleanup ou Speaker Layers permettent d’agir.</li>
</ul>
<p>Avec SoundLayers, la détection des sons fonctionne hors ligne et reste disponible dans la version gratuite, avec l’enregistrement, l’import, la réduction de bruit DSP, l’EQ manuel et l’export M4A.</p>""",
     faq=[("Puis-je supprimer un son détecté directement ?", "Non. Les sons détectés sont des repères sur la timeline. Pour couper ou baisser un son, créez des pistes avec Voice Cleanup, Speaker Layers ou la séparation musicale."),
          ("Quels types de sons sont reconnus ?", "La parole, la musique, les véhicules, les animaux, la nature et les sons du quotidien."),
          ("La détection est-elle gratuite ?", "Oui, la détection des sons fait partie de la version gratuite et fonctionne sans connexion.")],
     related=["voice-cleanup", "lecture-recording", "how-to-remove-background-noise"]),

dict(key="video-sound-cleanup", kind="k1", lang="fr", path="/fr/fonctions/nettoyer-le-son-d-une-video/",
     title="Nettoyer le son d’une vidéo sur Android, sans réencoder",
     desc="Retirez le bruit de fond du son d’une vidéo sur votre téléphone, puis exportez la vidéo avec le nouveau son. L’image reste intacte, sans réencodage.",
     h1="Nettoyer le son d’une vidéo sans toucher à l’image",
     intro="Une belle vidéo avec un son plein de vent ou de circulation perd tout son intérêt. SoundLayers retravaille l’audio d’une vidéo et la réexporte en laissant l’image telle quelle.",
     img="export",
     body="""<h2>Le son, point faible des vidéos au téléphone</h2>
<p>Les téléphones filment une image excellente, mais le micro intégré capte tout ce qui l’entoure : le vent, la rue, la foule, la climatisation, l’écho d’une pièce vide. Sur une vidéo de témoignage, un tutoriel ou un souvenir de voyage, c’est souvent le son qui fait décrocher le spectateur, bien plus qu’une image un peu moins nette.</p>
<h2>Comment SoundLayers traite une vidéo</h2>
<p>Vous importez une vidéo depuis la galerie, ou vous la filmez directement dans l’app. Toutes les fonctions audio s’appliquent ensuite à sa bande son : Voice Cleanup pour séparer la voix du bruit, Speaker Layers pour équilibrer plusieurs personnes, la séparation musicale pour retirer ou garder une musique, les effets pour finaliser.</p>
<p>À l’export, la vidéo est réécrite avec le son retravaillé, mais l’image est conservée telle quelle, sans réencodage. Vous ne perdez donc aucune qualité visuelle, et l’export reste léger pour le téléphone. Chaque export est vérifié après son écriture ; l’écran « Export Ready » le confirme avec la mention « Verified exports. No uploads. Works offline. »</p>
<h2>Nettoyer le son d’une vidéo pas à pas</h2>
<ol>
<li>Importez la vidéo depuis la galerie ou filmez-la dans l’app.</li>
<li>Regardez les repères de Detected Sounds pour identifier le type de bruit.</li>
<li>Choisissez un preset : Outdoor Recording pour l’extérieur, Clean Voice pour un intérieur bruyant, Voice Focus pour garder un peu d’ambiance.</li>
<li>Dans Sound Layers, réglez Enhanced Speech et Background Residual pendant la lecture.</li>
<li>Comparez avec Before / After sur toute la durée, surtout dans les passages les plus bruyants.</li>
<li>Touchez Export et choisissez l’export vidéo.</li>
</ol>
<h2>Garder un peu d’ambiance, ou pas</h2>
<div class="table-scroll"><table>
<tr><th>Type de vidéo</th><th>Réglage conseillé de Background Residual</th></tr>
<tr><td>Interview face caméra, tutoriel</td><td>Très bas ou coupé</td></tr>
<tr><td>Vlog de voyage</td><td>Autour de -12 à -18 dB, pour garder le lieu</td></tr>
<tr><td>Souvenir de fête ou de concert</td><td>Peu réduit, l’ambiance fait partie du souvenir</td></tr>
</table></div>
<p>Une voix totalement isolée sur une image de rue animée peut sembler artificielle. Laisser un fond discret rend souvent la vidéo plus crédible.</p>
<h2>Limites</h2>
<p>Si le vent sature le micro ou si la voix est très lointaine, une partie du bruit peut rester et la voix peut perdre un peu de naturel. Les résultats varient avec l’enregistrement. La synchronisation, elle, n’est pas un souci : l’image n’étant pas modifiée, le son retravaillé reste aligné. Pensez aussi à vérifier les passages où la personne se tourne ou s’éloigne de la caméra : c’est là que la voix est la plus faible et que le nettoyage travaille le plus.</p>
<h2>Conseils de tournage</h2>
<ul>
<li><b>Rapprochez-vous de la personne qui parle</b> plutôt que de zoomer.</li>
<li><b>Abritez le téléphone du vent</b> avec votre corps ou un mur.</li>
<li><b>Ne couvrez pas le micro</b> avec vos doigts en tenant le téléphone.</li>
<li><b>Demandez l’accord</b> des personnes filmées.</li>
</ul>
<p>L’export vidéo fait partie de Pro ; en version gratuite, vous pouvez essayer les presets IA sur les 30 premières secondes.</p>""",
     faq=[("L’image perd-elle en qualité à l’export ?", "Non. Seul le son est remplacé ; l’image est conservée sans réencodage."),
          ("Puis-je exporter uniquement l’audio d’une vidéo ?", "Oui. Vous pouvez exporter le son retravaillé en M4A ou en WAV, ou la vidéo complète avec le nouveau son."),
          ("Le son reste-t-il synchronisé avec l’image ?", "Oui. L’image n’est pas modifiée, le son retravaillé garde la même durée et reste aligné.")],
     related=["vlog-video-sound", "wind-noise", "voice-cleanup"]),

dict(key="audio-effects", kind="k1", lang="fr", path="/fr/fonctions/egaliseur-et-effets-audio/",
     title="Égaliseur, compresseur et noise gate : finaliser un audio",
     desc="EQ 5 bandes, filtres passe-haut et passe-bas, noise gate, compresseur, limiteur et fondus : à quoi sert chaque effet et dans quel ordre les utiliser.",
     h1="Égaliseur et effets audio pour finaliser un enregistrement",
     intro="Une fois la voix nettoyée et les pistes équilibrées, quelques effets bien dosés font la différence entre un son correct et un son agréable. Voici à quoi sert chacun et comment le régler.",
     img="presets",
     body="""<h2>Les outils disponibles</h2>
<p>SoundLayers propose une boîte à outils classique de traitement audio, utilisable pendant la lecture :</p>
<ul>
<li><b>Égaliseur 5 bandes</b> pour corriger le timbre.</li>
<li><b>Filtre passe-haut</b> pour couper les graves inutiles.</li>
<li><b>Filtre passe-bas</b> pour adoucir les aigus agressifs ou le souffle.</li>
<li><b>Noise gate</b> pour fermer le son entre les phrases.</li>
<li><b>Compresseur</b> pour régulariser le volume.</li>
<li><b>Limiteur</b> pour empêcher les pics de saturer.</li>
<li><b>Fondus</b> en entrée et en sortie.</li>
</ul>
<h2>Dans quel ordre les utiliser</h2>
<ol class="checks">
<li><b>Filtre passe-haut</b> Pour une voix, une coupure entre 80 et 100 Hz retire les vibrations de la table, les manipulations du téléphone et le grondement de la circulation sans affaiblir la voix.</li>
<li><b>Égaliseur</b> Une voix étouffée gagne en clarté avec une légère hausse vers 3 à 5 kHz ; une voix « boîte » s’améliore en creusant un peu vers 300 à 500 Hz. Préférez les petites corrections, de 2 à 4 dB.</li>
<li><b>Noise gate</b> Il coupe le son quand le niveau passe sous un seuil. Utile pour supprimer un souffle léger entre les phrases, mais un seuil trop haut hache les fins de mots.</li>
<li><b>Compresseur</b> Il réduit l’écart entre les passages forts et faibles. Pour la parole, un réglage modéré rend l’écoute plus confortable, notamment dans les transports ou avec des écouteurs.</li>
<li><b>Limiteur</b> En dernier, il plafonne les pics, par exemple à -1 dBFS, pour éviter toute saturation à l’export.</li>
<li><b>Fondus</b> Un fondu d’une demi-seconde évite les clics au début et à la fin.</li>
</ol>
<h2>Réduction de bruit DSP et effets</h2>
<p>La version gratuite inclut une réduction de bruit DSP classique et l’égaliseur manuel. Pro ajoute le nettoyage vocal IA sur toute la durée ainsi que la dynamique (noise gate, compresseur, limiteur) et les fondus. Les effets ne remplacent pas le nettoyage IA : un égaliseur ne sait pas distinguer une voix d’un bruit qui occupe les mêmes fréquences. Ils complètent le travail une fois la voix séparée.</p>
<h2>Exemples de réglages</h2>
<div class="table-scroll"><table>
<tr><th>Problème</th><th>Effet à essayer</th></tr>
<tr><td>Grondement grave, manipulation</td><td>Passe-haut vers 80–100 Hz</td></tr>
<tr><td>Voix terne</td><td>EQ : légère hausse vers 4 kHz</td></tr>
<tr><td>Sifflantes agressives</td><td>EQ : légère baisse vers 6–8 kHz, ou passe-bas doux</td></tr>
<tr><td>Volume irrégulier</td><td>Compresseur modéré</td></tr>
<tr><td>Pics qui saturent</td><td>Limiteur à -1 dBFS</td></tr>
</table></div>
<h2>Méthode dans l’app</h2>
<ol>
<li>Commencez par un preset ou par Voice Cleanup pour obtenir des pistes propres.</li>
<li>Réglez le gain de chaque piste dans Sound Layers.</li>
<li>Ajoutez les effets dans l’ordre ci-dessus, en écoutant pendant la lecture.</li>
<li>Vérifiez régulièrement avec Before / After : si l’original vous paraît plus naturel, vous en faites trop.</li>
<li>Annulez ou rétablissez un réglage à tout moment avec undo et redo, puis exportez.</li>
</ol>
<h2>L’erreur classique</h2>
<p>Empiler les effets à fond donne un son fatigant : voix trop brillante, respirations écrasées, souffle qui « pompe ». Réglez chaque effet jusqu’à entendre la différence, puis revenez légèrement en arrière. Les presets de SoundLayers suivent d’ailleurs des chaînes de traitement documentées, un bon point de départ avant de personnaliser.</p>""",
     faq=[("Quel effet utiliser en premier ?", "Le filtre passe-haut, puis l’égaliseur, le noise gate, le compresseur et enfin le limiteur. Les fondus se placent à la toute fin."),
          ("L’égaliseur peut-il supprimer un bruit de fond ?", "Seulement s’il occupe d’autres fréquences que la voix, comme un grondement grave. Pour un bruit mélangé à la voix, le nettoyage IA est plus adapté."),
          ("Les effets sont-ils gratuits ?", "L’EQ manuel et la réduction de bruit DSP sont gratuits. La dynamique (gate, compresseur, limiteur) et les fondus font partie de Pro.")],
     related=["podcast-audio", "ai-voice-cleanup-vs-noise-reduction", "voice-cleanup"]),

dict(key="offline-audio-editor", kind="k1", lang="fr", path="/fr/fonctions/editeur-audio-hors-ligne/",
     title="Éditeur audio hors ligne pour Android, sans compte ni envoi",
     desc="Un éditeur audio IA qui fonctionne hors ligne sur Android : nettoyage de voix, pistes par intervenant et séparation musicale, sans envoi ni compte.",
     h1="Un éditeur audio IA qui fonctionne hors ligne",
     intro="Beaucoup d’outils audio IA envoient vos fichiers sur un serveur. Avec SoundLayers, les modèles tournent sur votre téléphone : vous éditez en avion, sur le terrain ou simplement sans rien partager.",
     img="waveform",
     body="""<h2>Pourquoi un éditeur hors ligne</h2>
<p>Les traitements audio par IA sont souvent proposés en ligne : on téléverse un fichier, on attend, on télécharge le résultat. Cela pose trois problèmes concrets. Il faut une connexion correcte, ce qui manque justement sur un tournage en extérieur ou en déplacement. Il faut confier ses enregistrements à un service tiers, ce qui est délicat pour une réunion, une interview ou un message personnel. Et il faut souvent créer un compte.</p>
<p>Un éditeur hors ligne règle les trois d’un coup : tout le calcul se fait sur l’appareil.</p>
<h2>Ce qui fonctionne sans connexion</h2>
<p>Dans SoundLayers, tous les outils fonctionnent hors ligne :</p>
<ul>
<li><b>Voice Cleanup</b> avec les presets Clean Voice, Podcast Voice, Outdoor Recording et Voice Focus.</li>
<li><b>Speaker Layers</b> et la séparation des voix qui se chevauchent.</li>
<li><b>La séparation musicale</b> en Vocals et Instrumental.</li>
<li><b>La détection des sons</b> sur la timeline.</li>
<li><b>Les effets</b> : EQ 5 bandes, filtres, noise gate, compresseur, limiteur, fondus.</li>
<li><b>L’enregistrement, l’import et l’export</b> en M4A, WAV ou vidéo.</li>
</ul>
<p>Les modèles inclus sont open source : DPDFNet, GTCRN, Spleeter et YAMNet. Ils sont embarqués dans l’app, ce qui explique qu’aucun envoi ne soit nécessaire.</p>
<h2>Adapté à votre téléphone</h2>
<p>Le traitement IA sur l’appareil dépend de la puissance du téléphone. Avant de lancer un preset, la fiche indique le modèle, les pistes créées, la durée de l’audio, une estimation du temps de traitement et le profil de l’appareil, par exemple « Device Basic · 3 GB RAM ». L’app résume cela par « Measured for your phone, explained clearly ». Sur un téléphone modeste, le mode rapide (Fast mode, bande de parole jusqu’à 8 kHz) est une bonne option pour la voix parlée.</p>
<h2>Une journée type sans réseau</h2>
<ol>
<li>Vous enregistrez une interview ou filmez une séquence directement dans l’app.</li>
<li>Vous lancez Voice Cleanup ou Speaker Layers sur place, sans attendre d’avoir du réseau.</li>
<li>Vous réglez les pistes pendant la lecture et comparez avec Before / After.</li>
<li>Vous exportez en M4A pour réécouter, ou en WAV pour le montage final.</li>
<li>L’écran Export Ready confirme que le fichier a été vérifié.</li>
</ol>
<h2>Vie privée</h2>
<p>Vos enregistrements restent sur votre appareil. L’app ne collecte pas de données, ne demande pas de compte et n’a pas besoin d’Internet pour l’édition. Pour les enregistrements de réunions ou d’interviews, c’est une garantie appréciable, mais cela ne remplace pas l’accord des personnes enregistrées : demandez-le toujours.</p>
<h2>Gratuit et Pro</h2>
<div class="table-scroll"><table>
<tr><th>Version</th><th>Inclus</th></tr>
<tr><td>Gratuite</td><td>Enregistrement, import, détection des sons, réduction de bruit DSP, EQ manuel, export M4A, essai des presets IA sur 30 secondes</td></tr>
<tr><td>Pro</td><td>Nettoyage IA sur toute la durée, Speaker Layers, séparation musicale, export vidéo et WAV, dynamique et fondus</td></tr>
</table></div>
<p>Pro est proposé en abonnement hebdomadaire, avec un essai gratuit de 3 jours pour les nouveaux abonnés éligibles, ou annuel.</p>""",
     faq=[("Tous les outils fonctionnent-ils vraiment sans Internet ?", "Oui. Les modèles IA sont embarqués dans l’app et tournent sur le téléphone ; l’édition ne nécessite aucune connexion."),
          ("Faut-il créer un compte ?", "Non. Il n’y a pas de compte, et vos enregistrements restent sur votre appareil."),
          ("Mon téléphone est-il assez puissant ?", "La fiche de chaque preset affiche une estimation mesurée pour votre téléphone. Sur un appareil modeste, le mode rapide est conseillé pour la voix.")],
     related=["on-device-audio-privacy", "voice-cleanup", "record-better-audio-on-phone"]),
dict(key="podcast-audio", kind="k2", lang="fr", path="/fr/usages/son-podcast/",
     title="Améliorer le son d’un podcast enregistré au téléphone",
     desc="Voix nette, niveaux équilibrés entre animateurs, bruit de pièce réduit : la méthode pour un son de podcast propre avec un simple téléphone Android.",
     h1="Un son de podcast propre avec un téléphone",
     intro="Les auditeurs pardonnent une image absente, pas un son pénible. Voici comment obtenir une voix de podcast claire et régulière, même sans studio ni micro dédié.",
     img="presets",
     body="""<h2>Ce qui fait un bon son de podcast</h2>
<p>Un podcast s’écoute souvent au casque, dans les transports, pendant de longues minutes. Trois choses comptent plus que tout le reste : une voix intelligible sans effort, un volume régulier d’un bout à l’autre, et un fond discret qui ne fatigue pas. Le matériel aide, mais une bonne méthode avec un téléphone donne déjà un résultat très écoutable.</p>
<h2>Bien enregistrer, d’abord</h2>
<ol class="checks">
<li><b>Choisissez la bonne pièce</b> Une chambre avec un lit, des rideaux et une armoire résonne bien moins qu’une cuisine ou un salon vide. La réverbération est le défaut le plus difficile à corriger après coup.</li>
<li><b>Rapprochez le micro</b> Gardez le téléphone à 15 à 30 cm de la bouche, légèrement de côté pour éviter les plosives (les « p » et « b » qui claquent).</li>
<li><b>Coupez les sources de bruit</b> Ventilateur, frigo, notifications : mettez le téléphone en mode avion pendant l’enregistrement.</li>
<li><b>Faites un test de 30 secondes</b> Réécoutez au casque avant de lancer l’épisode complet.</li>
</ol>
<h2>Nettoyer et équilibrer dans l’app</h2>
<ol>
<li>Importez l’enregistrement ou enregistrez directement dans SoundLayers.</li>
<li>Pour une voix seule, choisissez le preset <b>Podcast Voice</b>, pensé pour une voix pleine et régulière. Pour plusieurs personnes, lancez <b>Speaker Layers</b>.</li>
<li>Avec Podcast Voice, réglez <b>Enhanced Speech</b> et baissez <b>Background Residual</b> jusqu’à ce que le bruit de la pièce ne s’entende plus entre les phrases.</li>
<li>Avec Speaker Layers, équilibrez Speaker 1 et Speaker 2 : la voix la plus faible gagne quelques dB, la plus forte en perd.</li>
<li>Ajoutez un passe-haut vers 80 Hz, un compresseur modéré pour lisser les écarts de volume, puis un limiteur à -1 dBFS.</li>
<li>Comparez avec <b>Before</b> / <b>After</b>, puis exportez.</li>
</ol>
<h2>Quel format exporter</h2>
<div class="table-scroll"><table>
<tr><th>Étape</th><th>Format conseillé</th></tr>
<tr><td>Montage dans un autre logiciel</td><td>WAV, sans perte</td></tr>
<tr><td>Écoute de contrôle, envoi à un coanimateur</td><td>M4A</td></tr>
<tr><td>Version vidéo du podcast</td><td>Export vidéo avec le son retravaillé</td></tr>
</table></div>
<p>Si l’épisode doit encore être monté, exportez en WAV pour éviter une double compression : la plateforme de diffusion compressera de toute façon le fichier final.</p>
<h2>Les erreurs fréquentes</h2>
<ul>
<li><b>Nettoyer trop fort</b> : une voix privée de tout fond peut sonner métallique. Gardez un soupçon de Background Residual si besoin.</li>
<li><b>Compresser à l’excès</b> : les respirations deviennent aussi fortes que les mots.</li>
<li><b>Oublier les invités</b> : un invité enregistré à distance doit lui aussi soigner sa pièce et son micro.</li>
<li><b>Ne pas prévenir</b> : informez vos invités que la conversation est enregistrée et publiée, et obtenez leur accord.</li>
</ul>
<h2>Ce qu’on peut attendre</h2>
<p>Un nettoyage IA améliore nettement un enregistrement fait dans une pièce bruyante, mais les résultats varient avec l’enregistrement : une forte réverbération ou une voix saturée ne redeviennent jamais parfaites. Mieux vaut quelques minutes de préparation avant d’enregistrer que des heures de correction après. Gardez aussi les mêmes réglages d’un épisode à l’autre : vos auditeurs retrouveront le même son à chaque fois.</p>""",
     faq=[("Quel preset choisir pour un podcast ?", "Podcast Voice pour une voix seule. Pour deux ou trois personnes sur le même enregistrement, Speaker Layers permet d’équilibrer chaque voix."),
          ("Faut-il exporter en WAV ou en M4A ?", "En WAV si l’épisode passe encore par un logiciel de montage, en M4A pour une écoute de contrôle ou un partage rapide."),
          ("Peut-on corriger une forte réverbération ?", "Le nettoyage réduit le bruit de la pièce, mais une réverbération importante ne disparaît pas toujours. Enregistrer dans une pièce meublée reste la meilleure solution.")],
     related=["speaker-layers", "audio-effects", "m4a-vs-wav"]),

dict(key="interview-recording", kind="k2", lang="fr", path="/fr/usages/enregistrer-une-interview/",
     title="Enregistrer une interview au téléphone et nettoyer le son",
     desc="Placement du téléphone, accord de l’invité, bruit de fond et niveaux déséquilibrés : comment enregistrer une interview au téléphone et la rendre audible.",
     h1="Enregistrer une interview au téléphone, puis l’améliorer",
     intro="Une interview se joue souvent dans un café, un bureau ou dans la rue, rarement dans un studio. Voici comment l’enregistrer au mieux, puis corriger le bruit et les écarts de volume entre les voix.",
     img="speakers",
     body="""<h2>Les deux défauts typiques</h2>
<p>Une interview enregistrée au téléphone souffre presque toujours des mêmes problèmes. D’abord, le déséquilibre : la personne qui tient le téléphone est plus proche et sonne plus fort que l’invité. Ensuite, le bruit de fond : la machine à café, la rue, les conversations voisines. Les deux se corrigent en partie après coup, mais les meilleures interviews se préparent avant d’appuyer sur enregistrer.</p>
<h2>Avant l’interview</h2>
<ol class="checks">
<li><b>Obtenez l’accord</b> Dites clairement à la personne que vous enregistrez et à quoi servira l’enregistrement. Idéalement, faites-lui confirmer son accord au début de l’enregistrement.</li>
<li><b>Choisissez le lieu</b> Un coin calme, loin de la machine à café et des enceintes. Dehors, tournez le dos au vent et à la route.</li>
<li><b>Placez le téléphone</b> Plus près de l’invité que de vous : c’est sa voix qui compte. Posez-le sur un support stable, pas sur une table qu’on touche sans cesse.</li>
<li><b>Mode avion</b> Une notification ou un appel peut couper ou parasiter l’enregistrement.</li>
</ol>
<h2>Pendant l’interview</h2>
<ul>
<li><b>Laissez finir les phrases</b> avant de relancer : les voix superposées sont plus difficiles à traiter.</li>
<li><b>Évitez les « hum » d’approbation</b> pendant que l’invité parle ; un hochement de tête suffit.</li>
<li><b>Notez les moments clés</b> à la volée pour les retrouver plus vite.</li>
</ul>
<h2>Après : nettoyer et équilibrer</h2>
<ol>
<li>Importez l’enregistrement, ou utilisez celui fait directement dans SoundLayers.</li>
<li>Lancez <b>Speaker Layers</b> : vous obtenez une piste pour vous, une pour l’invité, et une piste de fond.</li>
<li>Montez la piste de l’invité si elle est trop faible, baissez la vôtre si besoin. Écoutez chaque voix en solo avec <b>S</b> pour vérifier.</li>
<li>Si les voix se coupent souvent, la séparation des voix qui se chevauchent aide à récupérer les deux.</li>
<li>Réduisez la piste de fond pour atténuer le café ou la rue.</li>
<li>Pour une interview avec une seule voix utile, <b>Voice Focus</b> ou <b>Clean Voice</b> peuvent suffire.</li>
<li>Exportez en WAV pour le montage, en M4A pour la retranscription ou l’archivage.</li>
</ol>
<h2>Quel traitement selon le cas</h2>
<div class="table-scroll"><table>
<tr><th>Situation</th><th>Outil</th></tr>
<tr><td>Invité trop faible</td><td>Speaker Layers, gain de sa piste</td></tr>
<tr><td>Café ou bureau bruyant</td><td>Clean Voice ou Voice Focus</td></tr>
<tr><td>Interview dans la rue</td><td>Outdoor Recording</td></tr>
<tr><td>Interview filmée</td><td>Mêmes outils, puis export vidéo</td></tr>
</table></div>
<h2>Retranscrire plus facilement</h2>
<p>Un son nettoyé se retranscrit beaucoup plus vite, que ce soit à l’oreille ou avec un outil de transcription. Les repères de parole de Detected Sounds aident aussi à naviguer dans un long entretien. Si vous citez l’invité par écrit, réécoutez toujours le passage original pour vérifier chaque mot.</p>
<h2>Limites et éthique</h2>
<p>Le nettoyage améliore l’intelligibilité, mais les résultats varient avec l’enregistrement : une voix lointaine dans une salle bruyante restera imparfaite. Et quoi qu’il arrive, n’utilisez que des enregistrements pour lesquels vous avez l’accord des personnes concernées. Le traitement se fait sur votre téléphone, sans envoi, ce qui protège aussi la confidentialité de vos sources.</p>""",
     faq=[("Comment équilibrer ma voix et celle de l’invité ?", "Speaker Layers crée une piste par personne. Montez ou baissez chacune avec son curseur de gain pendant la lecture."),
          ("Puis-je enregistrer quelqu’un sans le prévenir ?", "Ne le faites pas : informez toujours la personne et obtenez son accord avant d’enregistrer une interview."),
          ("L’interview est-elle envoyée sur un serveur ?", "Non. Tout le traitement se fait sur votre téléphone, sans compte et sans connexion.")],
     related=["speaker-layers", "overlapping-voices", "record-better-audio-on-phone"]),

dict(key="meeting-recording", kind="k2", lang="fr", path="/fr/usages/enregistrement-de-reunion/",
     title="Améliorer l’enregistrement d’une réunion : chaque voix audible",
     desc="Voix lointaines, participants qui se coupent, climatisation : comment rendre audible l’enregistrement d’une réunion avec une piste par participant.",
     h1="Rendre audible l’enregistrement d’une réunion",
     intro="Un téléphone posé au milieu de la table capte bien la personne la plus proche, beaucoup moins celle du bout. Voici comment enregistrer une réunion et rendre chaque participant audible ensuite.",
     img="speakers",
     body="""<h2>Pourquoi les réunions sonnent mal</h2>
<p>Une salle de réunion cumule les difficultés : plusieurs voix à des distances différentes, des gens qui se coupent la parole, une climatisation ou un vidéoprojecteur qui souffle, et souvent des murs nus qui renvoient l’écho. Résultat, l’enregistrement est pénible à réécouter et difficile à résumer ou à retranscrire.</p>
<h2>Préparer l’enregistrement</h2>
<ol class="checks">
<li><b>Prévenez les participants</b> Annoncez au début que la réunion est enregistrée, pourquoi et qui y aura accès, et obtenez l’accord de chacun. Selon votre pays et votre organisation, des règles précises peuvent s’appliquer.</li>
<li><b>Placez le téléphone au centre</b> À égale distance des participants, à plat sur une surface stable, micro vers le haut.</li>
<li><b>Limitez les bruits de table</b> Évitez de poser le téléphone à côté des ordinateurs, des tasses ou des stylos qu’on manipule.</li>
<li><b>Coupez les notifications</b> Le mode avion évite interruptions et parasites.</li>
</ol>
<h2>Une piste par participant</h2>
<p>Après la réunion, ouvrez l’enregistrement dans SoundLayers et lancez <b>Speaker Layers</b>. L’app crée une piste par personne pour les passages où elle parle (Speaker 1, Speaker 2, Speaker 3…) et une piste d’arrière-plan. Le nombre de participants est détecté automatiquement, ou vous le fixez vous-même si vous savez combien de personnes ont pris la parole.</p>
<ol>
<li>Écoutez chaque piste en solo avec <b>S</b> pour identifier qui est qui.</li>
<li>Montez les voix lointaines de quelques dB, baissez celles qui saturent.</li>
<li>Réduisez la piste de fond pour atténuer la climatisation et les bruits de salle.</li>
<li>Pour les échanges animés, la séparation des voix qui se chevauchent aide à distinguer deux à trois personnes qui parlent en même temps.</li>
<li>Ajoutez un compresseur modéré pour homogénéiser les niveaux.</li>
<li>Exportez en M4A pour l’archivage ou le partage, en WAV si un autre traitement suit.</li>
</ol>
<h2>Cas fréquents</h2>
<div class="table-scroll"><table>
<tr><th>Problème</th><th>Solution</th></tr>
<tr><td>Participant en bout de table inaudible</td><td>Monter sa piste Speaker</td></tr>
<tr><td>Ventilation constante</td><td>Baisser la piste de fond, passe-haut vers 100 Hz</td></tr>
<tr><td>Réunion hybride avec un haut-parleur</td><td>Placer le téléphone près du haut-parleur, puis équilibrer les pistes</td></tr>
<tr><td>Retrouver une décision</td><td>Repères de parole de Detected Sounds</td></tr>
</table></div>
<h2>Confidentialité</h2>
<p>Une réunion contient souvent des informations sensibles. Ici, tout le traitement se fait sur le téléphone : rien n’est envoyé, aucun compte n’est nécessaire et l’app ne collecte pas de données. Cela ne dispense pas de respecter les règles de votre organisation sur la conservation et le partage des enregistrements.</p>
<h2>Ce qu’on peut attendre</h2>
<p>La séparation par intervenant améliore nettement le confort d’écoute, mais elle n’est pas infaillible. Une interjection très courte, deux voix proches ou une salle très réverbérante peuvent brouiller l’attribution. Les résultats varient avec l’enregistrement. Un téléphone bien placé dans une salle calme reste le meilleur point de départ. Pour une réunion régulière, prenez l’habitude de toujours poser le téléphone au même endroit et de faire un court test au début : vous saurez vite quelle position donne les voix les plus équilibrées dans votre salle.</p>""",
     faq=[("Combien de participants l’app peut-elle séparer ?", "Le nombre est détecté automatiquement ou fixé par vous ; chaque personne reçoit sa piste, plus une piste de fond."),
          ("Dois-je prévenir les participants ?", "Oui. Annoncez l’enregistrement et obtenez l’accord de chacun, en respectant les règles de votre organisation."),
          ("La réunion est-elle envoyée dans le cloud ?", "Non. Le traitement se fait entièrement sur votre téléphone, sans envoi ni compte.")],
     related=["speaker-layers", "overlapping-voices", "on-device-audio-privacy"]),

dict(key="wind-noise", kind="k2", lang="fr", path="/fr/usages/bruit-de-vent/",
     title="Supprimer le bruit de vent d’un enregistrement ou d’une vidéo",
     desc="Le vent qui gronde dans le micro gâche une vidéo ou un enregistrement en extérieur. Comment le réduire avec l’IA, et comment l’éviter dès la prise de son.",
     h1="Réduire le bruit de vent d’un enregistrement",
     intro="Sur une plage, en montagne ou au bord d’une route, le vent transforme le micro du téléphone en grondement. Voici ce qui se corrige, ce qui ne se corrige pas, et comment l’éviter.",
     img="voice-cleanup",
     body="""<h2>D’où vient le bruit de vent</h2>
<p>Le bruit de vent n’est pas vraiment un son de l’environnement : c’est l’air qui frappe directement la membrane du micro et crée des turbulences. Il produit un grondement grave, irrégulier, avec des à-coups. Comme le micro d’un téléphone est minuscule et sans protection, une simple brise suffit. Dans les cas extrêmes, le vent sature le micro : le signal est écrêté et une partie de la voix est perdue pour de bon.</p>
<h2>Ce qui se corrige</h2>
<div class="table-scroll"><table>
<tr><th>Type de vent</th><th>Résultat attendu</th></tr>
<tr><td>Souffle léger, voix bien présente</td><td>En général très bien réduit</td></tr>
<tr><td>Rafales ponctuelles</td><td>Nettement atténuées, quelques traces possibles</td></tr>
<tr><td>Grondement constant et fort</td><td>Amélioré, mais la voix peut perdre en naturel</td></tr>
<tr><td>Vent qui sature le micro</td><td>Partiellement récupérable seulement</td></tr>
</table></div>
<p>Les résultats varient avec l’enregistrement : plus la voix domine le vent, meilleur est le résultat.</p>
<h2>Réduire le vent dans l’app</h2>
<ol>
<li>Importez l’audio ou la vidéo depuis vos fichiers ou votre galerie.</li>
<li>Choisissez le preset <b>Outdoor Recording</b>, conçu pour le vent et la circulation. Voice Cleanup s’appuie sur un modèle IA pleine bande 48 kHz qui sépare la voix du vent.</li>
<li>Dans Sound Layers, écoutez <b>Background Residual</b> en solo : vous y entendez le vent retiré, ce qui permet de vérifier que la voix n’y est pas passée.</li>
<li>Baissez Background Residual. Pour une vidéo de voyage, gardez-le vers -15 dB pour conserver l’atmosphère du lieu ; pour une voix seule, coupez-le.</li>
<li>Ajoutez si besoin un filtre passe-haut entre 100 et 150 Hz pour retirer le grondement grave restant.</li>
<li>Comparez avec Before / After, en particulier sur les rafales, puis exportez l’audio ou la vidéo.</li>
</ol>
<h2>Éviter le vent dès la prise de son</h2>
<ol class="checks">
<li><b>Utilisez votre corps comme écran</b> Placez-vous dos au vent, téléphone devant vous.</li>
<li><b>Cherchez un abri</b> Un mur, une voiture, un arbre ou un coin de bâtiment coupent une grande partie du vent.</li>
<li><b>Protégez le micro</b> Une bonnette en mousse ou en fourrure pour téléphone ou micro-cravate change tout. À défaut, un tissu fin posé sur le micro aide un peu.</li>
<li><b>Rapprochez la voix</b> Plus la voix est proche du micro, plus elle domine le vent.</li>
<li><b>Repérez le micro</b> Sur beaucoup de téléphones, il y en a plusieurs ; évitez d’orienter celui du bas face au vent.</li>
</ol>
<h2>Vent et circulation ensemble</h2>
<p>Au bord d’une route, vent et circulation se mélangent. Outdoor Recording traite les deux dans le même passage. Les repères de Detected Sounds peuvent vous aider à identifier les passages de véhicules les plus forts, pour vérifier le résultat à ces endroits précis.</p>
<p>SoundLayers fait tout ce traitement sur le téléphone, hors ligne : pratique pour vérifier une prise directement sur le terrain et la refaire si le vent l’a rendue inutilisable. Mieux vaut refaire une prise de dix secondes sur place que découvrir le problème une fois rentré.</p>""",
     faq=[("Peut-on supprimer complètement le bruit de vent ?", "Pas toujours. Un souffle léger se réduit très bien, mais un vent qui sature le micro a détruit une partie du signal, et une trace peut rester."),
          ("Quel preset choisir contre le vent ?", "Outdoor Recording, conçu pour les enregistrements en extérieur avec du vent et de la circulation."),
          ("Un filtre passe-haut suffit-il ?", "Il retire le grondement très grave, mais le vent touche aussi les fréquences de la voix. Le nettoyage IA, complété par un passe-haut, donne de meilleurs résultats.")],
     related=["voice-cleanup", "vlog-video-sound", "record-better-audio-on-phone"]),
dict(key="vlog-video-sound", kind="k2", lang="fr", path="/fr/usages/son-vlog-video/",
     title="Améliorer le son d’un vlog filmé au téléphone, sans studio",
     desc="Rue, vent, foule ou pièce qui résonne : comment obtenir un son de vlog clair au téléphone, garder un peu d’ambiance et exporter la vidéo sans perte d’image.",
     h1="Un son de vlog clair, même filmé au téléphone",
     intro="Dans un vlog, on regarde l’image mais on reste pour la voix. Voici comment filmer avec un meilleur son, puis nettoyer l’audio sans perdre l’atmosphère du lieu.",
     img="export",
     body="""<h2>Le défi du vlog</h2>
<p>Un vlog se tourne en mouvement : dans la rue, au marché, en randonnée, dans une chambre d’hôtel. Le téléphone est tenu à bout de bras ou sur une perche, donc loin de la bouche, et le micro capte autant le décor que la voix. L’objectif n’est pas d’effacer le lieu, mais de rendre la voix confortable à suivre tout en gardant l’ambiance qui fait le charme de la vidéo.</p>
<h2>Filmer avec un meilleur son</h2>
<ol class="checks">
<li><b>Rapprochez la caméra</b> Bras moins tendu, perche plus courte : chaque centimètre gagné améliore le rapport voix/bruit.</li>
<li><b>Parlez face au téléphone</b> Le micro principal est généralement en bas ou à l’arrière ; évitez de le masquer avec la main.</li>
<li><b>Fuyez le vent</b> Placez-vous à l’abri pour les passages face caméra et gardez les plans venteux pour les images sans parole.</li>
<li><b>Attention aux musiques ambiantes</b> Une musique de magasin ou de café est difficile à retirer et peut poser des questions de droits.</li>
<li><b>Respectez les passants</b> Évitez de filmer de près des personnes qui n’ont pas donné leur accord.</li>
</ol>
<h2>Nettoyer le son du vlog</h2>
<ol>
<li>Importez la vidéo depuis la galerie, ou filmez directement dans l’app.</li>
<li>Regardez les repères de <b>Detected Sounds</b> : véhicules, musique, parole. Ils montrent ce qui encombre la bande son.</li>
<li>Choisissez <b>Voice Focus</b>, qui met la voix devant et garde la scène en retrait, ou <b>Outdoor Recording</b> pour la rue et le vent.</li>
<li>Réglez <b>Enhanced Speech</b> et <b>Background Residual</b> pendant la lecture, jusqu’à ce que la voix soit claire sans que le lieu disparaisse.</li>
<li>Si une musique de fond gêne, la séparation musicale peut aider à la baisser, avec des résultats variables selon le mélange.</li>
<li>Exportez la vidéo avec le son retravaillé : l’image reste intacte, sans réencodage.</li>
</ol>
<h2>Doser l’ambiance</h2>
<div class="table-scroll"><table>
<tr><th>Séquence</th><th>Background Residual</th></tr>
<tr><td>Face caméra, explication</td><td>Bas, autour de -18 dB ou moins</td></tr>
<tr><td>Balade en ville en parlant</td><td>Modéré, autour de -10 à -14 dB</td></tr>
<tr><td>Plan d’ambiance sans parole</td><td>Inchangé</td></tr>
</table></div>
<p>Gardez une cohérence entre les séquences : une voix très sèche suivie d’un plan plein d’ambiance donne un effet de coupure brutale. Des fondus courts aident à lisser les transitions.</p>
<h2>Finitions</h2>
<ul>
<li><b>Passe-haut</b> vers 100 Hz pour retirer les grondements de manipulation et de vent résiduel.</li>
<li><b>Compresseur léger</b> pour que la voix garde le même niveau quand vous vous éloignez ou vous rapprochez.</li>
<li><b>Limiteur</b> pour éviter qu’un éclat de rire ou un klaxon ne sature.</li>
</ul>
<h2>Ce qu’on peut attendre</h2>
<p>Un vlog filmé dans une rue animée ne sonnera jamais comme un enregistrement en studio, et ce n’est pas le but. Le nettoyage rend la voix plus lisible, mais les résultats varient avec l’enregistrement, surtout quand la voix est lointaine ou quand le vent sature le micro. SoundLayers traite tout sur le téléphone, ce qui permet de vérifier une séquence sur place et de la refaire si nécessaire.</p>""",
     faq=[("Comment garder l’ambiance tout en rendant la voix claire ?", "Baissez Background Residual sans le couper : la voix reste devant et le lieu s’entend encore en arrière-plan. Voice Focus est conçu pour ce dosage."),
          ("La qualité de l’image change-t-elle à l’export ?", "Non. Seul le son est remplacé ; l’image est conservée sans réencodage."),
          ("Peut-on retirer une musique de café ?", "La séparation musicale peut aider à la baisser, mais une musique mélangée à des voix et du bruit ne disparaît pas toujours complètement.")],
     related=["video-sound-cleanup", "wind-noise", "sound-detection"]),

dict(key="lecture-recording", kind="k2", lang="fr", path="/fr/usages/enregistrer-un-cours/",
     title="Enregistrer un cours ou une conférence et rendre la voix claire",
     desc="Amphi qui résonne, voix lointaine, bruits de salle : comment enregistrer un cours ou une conférence au téléphone et rendre la voix du professeur plus claire.",
     h1="Enregistrer un cours et rendre la voix plus claire",
     intro="Réécouter un cours aide à réviser, à condition d’entendre le professeur. Voici comment bien placer le téléphone, puis nettoyer un enregistrement d’amphi ou de salle de classe.",
     img="detection",
     body="""<h2>Pourquoi les cours enregistrés sont difficiles à écouter</h2>
<p>Dans un amphithéâtre ou une salle de conférence, l’intervenant est loin, la salle résonne, et autour de vous ça tousse, ça tape au clavier et ça froisse des feuilles. Le téléphone capte tout cela avec la même intensité que la voix, voire plus. Résultat : une réécoute fatigante, où il faut monter le volume et se concentrer pour suivre.</p>
<h2>Avant tout, l’autorisation</h2>
<p>Demandez à l’enseignant ou à l’intervenant si vous pouvez enregistrer, et respectez le règlement de votre établissement ou de l’événement. Utilisez l’enregistrement pour vos révisions personnelles et ne le diffusez pas sans accord.</p>
<h2>Bien placer le téléphone</h2>
<ol class="checks">
<li><b>Asseyez-vous devant</b> Les premiers rangs, près de l’intervenant ou face à une enceinte de sonorisation, donnent une voix bien plus nette.</li>
<li><b>Posez le téléphone à plat</b> Micro vers l’intervenant, loin de votre clavier et de vos feuilles.</li>
<li><b>Mode avion</b> Pour éviter les interruptions et économiser la batterie sur un long enregistrement.</li>
<li><b>Vérifiez l’espace libre</b> Un cours de deux heures prend de la place ; en M4A, le fichier reste raisonnable.</li>
</ol>
<h2>Nettoyer l’enregistrement</h2>
<ol>
<li>Importez l’enregistrement, ou enregistrez directement dans SoundLayers.</li>
<li>Choisissez <b>Clean Voice</b> ou <b>Voice Focus</b> : la voix de l’intervenant passe sur <b>Enhanced Speech</b>, la salle sur <b>Background Residual</b>.</li>
<li>Baissez Background Residual pour atténuer toux, claviers et ventilation.</li>
<li>Si la voix reste lointaine, montez Enhanced Speech de quelques dB et ajoutez un compresseur modéré pour lisser les écarts.</li>
<li>Un passe-haut vers 100 Hz retire le grondement de la ventilation et des pas.</li>
<li>Comparez avec Before / After, puis exportez en M4A pour l’écoute.</li>
</ol>
<h2>Naviguer dans un long cours</h2>
<p>Les repères de <b>Detected Sounds</b> marquent la parole, la musique et les autres sons sur la timeline. Sur un cours, ils permettent de repérer rapidement une pause, la reprise après l’interruption ou une séquence vidéo diffusée en classe. Touchez un repère pour sauter directement au passage. Pendant le cours, vous pouvez aussi noter l’heure des moments importants sur papier : il suffit ensuite de comparer avec la durée affichée dans le projet pour retrouver la bonne explication avant un examen.</p>
<h2>Un fichier par séance</h2>
<p>Plutôt qu’un seul enregistrement de toute une journée, enregistrez un fichier par cours et notez à quelle matière et à quelle date il correspond. Le traitement est plus rapide à vérifier, l’export plus léger, et vous retrouvez facilement la bonne séance au moment des révisions.</p>
<h2>Questions du public</h2>
<div class="table-scroll"><table>
<tr><th>Situation</th><th>Approche</th></tr>
<tr><td>Questions posées loin du téléphone</td><td>Speaker Layers, puis monter la piste concernée</td></tr>
<tr><td>Débat avec plusieurs intervenants</td><td>Speaker Layers avec le nombre de personnes fixé</td></tr>
<tr><td>Conférence sonorisée</td><td>Clean Voice suffit souvent</td></tr>
</table></div>
<h2>Ce qu’on peut attendre</h2>
<p>Le nettoyage rend une voix d’amphi nettement plus agréable, mais une forte réverbération ou une voix très lointaine ne deviennent pas celles d’un micro-cravate. Les résultats varient avec l’enregistrement et surtout avec votre place dans la salle. Pour les cours en version gratuite, l’essai des presets IA porte sur les 30 premières secondes ; la réduction de bruit DSP et l’EQ manuel restent disponibles sur toute la durée.</p>""",
     faq=[("Ai-je le droit d’enregistrer un cours ?", "Demandez l’accord de l’enseignant et respectez le règlement de l’établissement. Gardez l’enregistrement pour un usage personnel."),
          ("Quel format choisir pour un cours long ?", "Le M4A, plus léger, convient très bien à l’écoute. Réservez le WAV aux enregistrements que vous retravaillerez."),
          ("Comment retrouver un passage précis ?", "Utilisez les repères de Detected Sounds sur la timeline et touchez-en un pour y sauter.")],
     related=["sound-detection", "voice-cleanup", "m4a-vs-wav"]),

dict(key="karaoke-track", kind="k2", lang="fr", path="/fr/usages/creer-un-karaoke/",
     title="Créer une piste karaoké en enlevant la voix d’une chanson",
     desc="Enlevez la voix d’une chanson pour chanter dessus : séparation IA en Vocals et Instrumental, voix guide, réglages et export d’une piste karaoké sur Android.",
     h1="Créer une piste karaoké à partir d’une chanson",
     intro="Chanter sur l’original sans la voix du chanteur, c’est le principe du karaoké. Voici comment fabriquer votre propre piste instrumentale sur votre téléphone, avec ou sans voix guide.",
     img="music",
     body="""<h2>Deux méthodes pour enlever la voix</h2>
<p>Il existe deux grandes façons de retirer la voix d’une chanson. L’annulation du canal central soustrait le canal droit du canal gauche : tout ce qui est placé au milieu du mixage disparaît, la voix principale mais aussi souvent la basse et la grosse caisse. La séparation par IA, elle, reconnaît la voix et la place sur une piste à part, quel que soit son placement stéréo.</p>
<div class="table-scroll"><table>
<tr><th>Méthode</th><th>Avantages</th><th>Limites</th></tr>
<tr><td>Annulation du centre</td><td>Rapide, fonctionne dans un navigateur</td><td>Retire aussi ce qui est centré, inutilisable en mono</td></tr>
<tr><td>Séparation IA</td><td>Deux pistes réglables, marche en mono</td><td>Traces de réverbération ou de chœurs possibles</td></tr>
</table></div>
<h2>Créer la piste dans l’app</h2>
<ol>
<li>Importez la chanson depuis vos fichiers.</li>
<li>Choisissez la séparation musicale avec <b>Vocal Remover</b>. L’app crée les pistes <b>Vocals</b> et <b>Instrumental</b> avec Spleeter 2-stem.</li>
<li>Lancez la lecture et coupez la piste Vocals avec le bouton haut-parleur pour un karaoké pur.</li>
<li>Pour vous entraîner, gardez plutôt une voix guide : laissez Vocals autour de -12 à -18 dB, juste assez pour suivre la mélodie.</li>
<li>Ajoutez un fondu d’entrée et de sortie pour un début et une fin propres.</li>
<li>Exportez en M4A pour l’écouter sur une enceinte, ou en WAV pour la garder en qualité maximale.</li>
</ol>
<h2>Choisir le bon morceau</h2>
<ul>
<li><b>Source de qualité</b> : un fichier à haut débit ou en WAV se sépare plus proprement qu’un MP3 très compressé.</li>
<li><b>Voix peu réverbérée</b> : une voix sèche et en avant laisse moins de traces dans l’instrumental.</li>
<li><b>Peu de chœurs empilés</b> : les harmonies peuvent se répartir entre les deux pistes.</li>
<li><b>Instruments distincts de la voix</b> : un saxophone ou une guitare solo dans la même tessiture peuvent être en partie confondus avec la voix.</li>
</ul>
<h2>Améliorer le résultat</h2>
<p>S’il reste une traîne de voix dans l’instrumental, essayez une légère baisse de l’égaliseur dans les médiums, autour de 1 à 3 kHz, sans exagérer pour ne pas creuser les instruments. Si l’instrumental vous paraît trop sage pour chanter dessus, <b>Instrumental Focus</b> met les instruments en avant. Comparez toujours avec Before / After pour juger.</p>
<h2>S’entraîner au chant</h2>
<ol class="checks">
<li><b>Écoutez Vocals en solo</b> avec S pour apprendre la mélodie et les respirations du chanteur.</li>
<li><b>Chantez avec la voix guide</b> à faible volume.</li>
<li><b>Passez au karaoké pur</b> une fois le morceau maîtrisé.</li>
</ol>
<h2>Droits et attentes</h2>
<p>N’utilisez que de la musique que vous avez le droit d’utiliser, par exemple pour un usage privé ; diffuser une piste dérivée d’une chanson protégée nécessite des autorisations. Côté résultat, la voix ne disparaît pas toujours complètement : il peut rester un écho ou quelques syllabes selon le mixage. Avec SoundLayers, tout se fait sur le téléphone, hors ligne, et la séparation musicale fait partie de Pro, avec un essai gratuit sur les 30 premières secondes.</p>""",
     faq=[("La voix est-elle entièrement supprimée ?", "Souvent en grande partie, mais pas toujours complètement : réverbération, chœurs et instruments proches de la voix peuvent laisser des traces."),
          ("Puis-je garder un peu de voix pour m’entraîner ?", "Oui. Laissez la piste Vocals à faible volume, par exemple vers -15 dB, comme voix guide."),
          ("Ça fonctionne avec un fichier mono ?", "Oui, la séparation IA reconnaît la voix elle-même et ne dépend pas de l’image stéréo, contrairement à l’annulation du centre.")],
     related=["music-separation", "audio-effects", "m4a-vs-wav"]),
dict(key="how-to-remove-background-noise", kind="k3", lang="fr", path="/fr/guides/supprimer-le-bruit-de-fond/",
     title="Comment supprimer le bruit de fond d’un enregistrement audio",
     desc="Identifier le bruit, choisir entre filtre, réduction de bruit et IA, doser le résultat : le guide pratique pour supprimer le bruit de fond d’un audio.",
     h1="Comment supprimer le bruit de fond d’un audio",
     intro="Circulation, ventilation, vent, brouhaha : chaque bruit de fond se traite un peu différemment. Ce guide vous aide à identifier le vôtre et à choisir la bonne méthode, sans abîmer la voix.",
     img="waveform",
     body="""<h2>1. Identifier le type de bruit</h2>
<p>Avant de corriger, il faut savoir ce que l’on corrige. Les bruits de fond se rangent en quelques familles, et chacune a sa solution :</p>
<div class="table-scroll"><table>
<tr><th>Bruit</th><th>Caractéristique</th><th>Traitement efficace</th></tr>
<tr><td>Ronflement électrique</td><td>Son grave continu, 50 Hz et harmoniques en Europe</td><td>Nettoyage IA, EQ ciblé</td></tr>
<tr><td>Souffle, ventilation</td><td>Bruit constant, large bande</td><td>Réduction de bruit classique ou IA</td></tr>
<tr><td>Grondement, vibrations</td><td>Très grave</td><td>Filtre passe-haut</td></tr>
<tr><td>Circulation, vent, pluie</td><td>Variable, irrégulier</td><td>Nettoyage IA</td></tr>
<tr><td>Voix et brouhaha en fond</td><td>Ressemble à la voix principale</td><td>IA, avec des résultats variables</td></tr>
</table></div>
<p>Pour identifier le bruit, écoutez un passage sans parole au casque. Un outil de détection des sons peut aussi vous aider : il marque sur la timeline les passages de parole, de musique, de véhicules ou de nature.</p>
<h2>2. Choisir la bonne méthode</h2>
<h3>Le filtre passe-haut</h3>
<p>C’est le plus simple : il coupe tout ce qui est sous une fréquence donnée. Entre 80 et 120 Hz pour une voix, il supprime vibrations, manipulations et grondements sans toucher à l’essentiel de la parole. Il ne fait rien contre un bruit qui occupe les mêmes fréquences que la voix.</p>
<h3>La réduction de bruit classique</h3>
<p>Elle estime le profil d’un bruit constant et le soustrait. Très efficace sur un souffle régulier, elle peine sur les bruits qui changent (une voiture qui passe, une rafale) et produit, si on la pousse trop, un son « sous l’eau » avec des gargouillis métalliques.</p>
<h3>Le nettoyage par IA</h3>
<p>Un modèle entraîné reconnaît la voix et la sépare de tout le reste, y compris des bruits irréguliers. C’est la méthode la plus polyvalente pour la parole. Les meilleurs outils ne rendent pas seulement une voix nettoyée, mais aussi le bruit retiré sur une piste séparée, pour pouvoir doser.</p>
<h2>3. Appliquer, étape par étape</h2>
<ol>
<li><b>Travaillez sur une copie</b> ou dans un outil qui permet d’annuler et de comparer avec l’original.</li>
<li><b>Coupez les graves inutiles</b> avec un passe-haut.</li>
<li><b>Lancez le nettoyage</b> adapté au bruit identifié.</li>
<li><b>Dosez</b> : ne cherchez pas le silence absolu entre les phrases, cherchez une voix naturelle.</li>
<li><b>Comparez</b> régulièrement avec l’original, au casque et sur le haut-parleur du téléphone.</li>
<li><b>Exportez</b> en WAV si le fichier sera encore monté, en M4A pour le partager.</li>
</ol>
<h2>4. Ne pas en faire trop</h2>
<p>Le piège classique est le sur-traitement. Une voix totalement isolée sur fond de silence sonne artificielle, et les artefacts d’un nettoyage poussé à fond gênent plus que le bruit d’origine. Les résultats varient avec l’enregistrement : si la voix est couverte par le bruit, aucun traitement ne la rendra parfaite. Garder un léger fond donne presque toujours un rendu plus crédible.</p>
<h2>Sur un téléphone Android</h2>
<p>Dans SoundLayers, Voice Cleanup applique ce principe : la voix part sur Enhanced Speech, le bruit sur Background Residual, et vous réglez chaque piste pendant la lecture. Les presets Clean Voice, Podcast Voice, Outdoor Recording et Voice Focus couvrent les cas les plus courants, et tout se fait sur l’appareil.</p>
<h2>5. Prévenir plutôt que guérir</h2>
<ul>
<li>Rapprochez le micro de la source.</li>
<li>Éteignez ce qui peut l’être : ventilateur, climatisation, télévision.</li>
<li>Choisissez une pièce meublée plutôt qu’une pièce vide.</li>
</ul>""",
     faq=[("Peut-on supprimer complètement un bruit de fond ?", "Pas toujours. Un bruit constant et modéré se retire très bien, mais un bruit fort qui couvre la voix laisse souvent des traces. Les résultats varient avec l’enregistrement."),
          ("Quelle différence entre réduction de bruit et nettoyage IA ?", "La réduction classique soustrait un profil de bruit constant ; l’IA reconnaît la voix et la sépare de tout le reste, y compris des bruits irréguliers."),
          ("Pourquoi ma voix sonne métallique après nettoyage ?", "C’est un signe de sur-traitement. Réduisez l’intensité ou remettez un peu de bruit de fond.")],
     related=["voice-cleanup", "ai-voice-cleanup-vs-noise-reduction", "record-better-audio-on-phone"]),

dict(key="m4a-vs-wav", kind="k3", lang="fr", path="/fr/guides/m4a-ou-wav/",
     title="M4A ou WAV : quel format audio choisir pour exporter ?",
     desc="M4A ou WAV ? Compression, qualité, taille des fichiers et compatibilité : quel format audio choisir pour le montage, le partage, l’archivage ou un podcast.",
     h1="M4A ou WAV : quel format choisir ?",
     intro="Au moment d’exporter, la question revient toujours : M4A ou WAV ? La réponse dépend de ce que vous allez faire du fichier ensuite. Voici les différences, sans jargon inutile.",
     img="export",
     body="""<h2>Les deux formats en bref</h2>
<p><b>Le WAV</b> stocke l’audio sans compression. Chaque échantillon est conservé tel quel : c’est un format sans perte, lourd mais parfaitement fidèle. En qualité CD stéréo (44,1 kHz, 16 bits), il pèse environ 10 Mo par minute.</p>
<p><b>Le M4A</b> est un conteneur qui contient le plus souvent de l’audio AAC, un format compressé avec perte. L’encodeur retire les détails que l’oreille perçoit le moins, ce qui réduit fortement la taille du fichier. À débit raisonnable, la différence est inaudible pour la plupart des écoutes, surtout sur de la parole.</p>
<div class="table-scroll"><table>
<tr><th>Critère</th><th>WAV</th><th>M4A (AAC)</th></tr>
<tr><td>Compression</td><td>Aucune, sans perte</td><td>Avec perte, efficace</td></tr>
<tr><td>Taille</td><td>Grande</td><td>Bien plus petite</td></tr>
<tr><td>Qualité</td><td>Identique à la source</td><td>Très bonne à débit correct</td></tr>
<tr><td>Montage</td><td>Idéal</td><td>Possible, mais chaque réencodage dégrade</td></tr>
<tr><td>Partage, messagerie</td><td>Peu pratique</td><td>Idéal</td></tr>
</table></div>
<h2>La règle d’or : compresser une seule fois</h2>
<p>Chaque fois qu’un fichier compressé avec perte est décodé, modifié puis réencodé, il perd un peu de qualité. Une fois, ce n’est pas grave. Trois ou quatre fois, les artefacts s’accumulent : aigus qui scintillent, souffle granuleux, voix moins nette. D’où un principe simple : <b>travaillez en WAV tant que le fichier doit encore être modifié, et ne compressez qu’à la toute fin.</b></p>
<h2>Quel format pour quel usage</h2>
<ol class="checks">
<li><b>Montage dans un autre logiciel</b> WAV. Le fichier repassera par un traitement, autant ne pas ajouter de perte.</li>
<li><b>Podcast avant mise en ligne</b> WAV pour le montage, puis la plateforme compresse elle-même à la diffusion.</li>
<li><b>Envoi à un proche, messagerie</b> M4A. Léger, lisible partout.</li>
<li><b>Écoute de contrôle</b> M4A suffit largement.</li>
<li><b>Archivage d’un enregistrement important</b> WAV, pour garder une copie intacte.</li>
<li><b>Cours ou réunion longue</b> M4A, pour ne pas saturer la mémoire du téléphone.</li>
</ol>
<h2>Et le MP3 ?</h2>
<p>Le MP3 est lui aussi un format compressé avec perte, plus ancien que l’AAC. À débit égal, l’AAC est généralement un peu plus efficace. Le MP3 garde l’avantage d’une compatibilité universelle, mais pour un usage courant sur téléphone, le M4A est tout aussi bien lu.</p>
<h2>Exporter depuis le téléphone</h2>
<p>Dans SoundLayers, l’export propose le M4A dans la version gratuite et le WAV sans perte avec Pro, ainsi que l’export vidéo avec le son retravaillé. Chaque export est vérifié après son écriture, et l’écran Export Ready le confirme. Si vous hésitez, exportez en WAV pour garder un original de qualité, puis en M4A pour le partage.</p>
<h2>Idées reçues</h2>
<ul>
<li><b>« Convertir un M4A en WAV améliore la qualité »</b> : non. Le WAV conserve ce qu’il reçoit, il ne restaure pas ce que la compression a retiré.</li>
<li><b>« Le WAV sonne toujours mieux »</b> : à l’écoute directe, un M4A bien encodé est souvent indiscernable. Le WAV fait la différence lors des traitements successifs.</li>
<li><b>« Un fichier plus gros est toujours meilleur »</b> : un mauvais enregistrement reste mauvais en WAV.</li>
</ul>""",
     faq=[("Le M4A est-il de moins bonne qualité que le WAV ?", "Techniquement oui, car il est compressé avec perte, mais à débit correct la différence est rarement audible, surtout sur de la parole."),
          ("Convertir un M4A en WAV améliore-t-il le son ?", "Non. La conversion conserve ce qui reste du M4A, elle ne récupère pas les détails perdus à la compression."),
          ("Quel format pour un podcast ?", "WAV pour le montage, puis un format compressé pour la diffusion, que la plateforme crée souvent elle-même.")],
     related=["podcast-audio", "video-sound-cleanup", "offline-audio-editor"]),
dict(key="record-better-audio-on-phone", kind="k3", lang="fr", path="/fr/guides/mieux-enregistrer-avec-son-telephone/",
     title="Mieux enregistrer avec son téléphone : 10 conseils concrets",
     desc="Distance du micro, choix de la pièce, niveau, vent, mode avion : des conseils simples pour mieux enregistrer la voix avec un téléphone Android.",
     h1="Mieux enregistrer le son avec son téléphone",
     intro="Le meilleur nettoyage audio reste celui dont on n’a pas besoin. Avec quelques gestes simples, un téléphone enregistre une voix étonnamment propre.",
     img="waveform",
     body="""<h2>Pourquoi la prise de son compte plus que tout</h2>
<p>Les outils de nettoyage ont fait d’énormes progrès, mais ils travaillent avec ce qu’on leur donne. Une voix proche et propre se sublime facilement ; une voix lointaine, saturée ou noyée dans l’écho ne redeviendra jamais parfaite. Les résultats d’un nettoyage varient toujours avec l’enregistrement : autant partir d’une bonne base.</p>
<h2>Les 10 conseils</h2>
<ol class="checks">
<li><b>Rapprochez le micro</b> C’est le conseil le plus important. À 20 cm de la bouche, la voix domine largement le bruit ambiant ; à 2 mètres, c’est l’inverse. Doubler la distance fait baisser nettement le niveau de la voix par rapport à la pièce.</li>
<li><b>Repérez le micro de votre téléphone</b> Il est souvent en bas, parfois près de l’appareil photo. Orientez-le vers la source et ne le couvrez pas avec la main ou une coque.</li>
<li><b>Choisissez une pièce meublée</b> Les tissus, les livres et les rideaux absorbent l’écho. Une salle de bain carrelée ou une pièce vide résonnent fortement, et la réverbération est très difficile à retirer.</li>
<li><b>Coupez les bruits évitables</b> Ventilateur, climatisation, frigo à proximité, télévision, fenêtre sur rue : quelques secondes de préparation épargnent beaucoup de corrections.</li>
<li><b>Passez en mode avion</b> Les appels et notifications interrompent ou parasitent l’enregistrement.</li>
<li><b>Évitez la saturation</b> Un son trop fort est écrêté et ne se répare pas. Mieux vaut un niveau un peu faible, qui se remonte sans dommage.</li>
<li><b>Protégez-vous du vent</b> Dos au vent, à l’abri d’un mur, ou avec une bonnette sur le micro.</li>
<li><b>Stabilisez le téléphone</b> Les manipulations produisent des bruits sourds. Posez-le sur un support, une pile de livres ou un trépied, sur une surface qu’on ne touche pas.</li>
<li><b>Gardez quelques secondes de silence</b> au début et à la fin : elles laissent de la marge pour les fondus et la coupe.</li>
<li><b>Faites un test</b> Enregistrez 20 secondes, réécoutez au casque, ajustez, puis lancez l’enregistrement réel.</li>
</ol>
<h2>Selon la situation</h2>
<div class="table-scroll"><table>
<tr><th>Situation</th><th>Position conseillée</th></tr>
<tr><td>Mémo ou voix off</td><td>Téléphone à 15–25 cm, légèrement de côté</td></tr>
<tr><td>Interview à deux</td><td>Posé entre les deux, plus près de l’invité</td></tr>
<tr><td>Réunion</td><td>Au centre de la table, à plat</td></tr>
<tr><td>Vidéo face caméra</td><td>Bras peu tendu, à l’abri du vent</td></tr>
<tr><td>Cours ou conférence</td><td>Premiers rangs, face à l’intervenant</td></tr>
</table></div>
<h2>Les réglages qui comptent</h2>
<p>Si votre application d’enregistrement le permet, choisissez la qualité la plus élevée pour les enregistrements importants : vous pourrez toujours compresser à l’export, jamais récupérer ce qui n’a pas été capté. Désactivez les effets automatiques agressifs si le son devient « pompant ». Et pensez à l’espace libre avant un long enregistrement.</p>
<h2>Après l’enregistrement</h2>
<p>Même bien enregistrée, une prise gagne à être finalisée : un passe-haut vers 80 Hz, un léger nettoyage du fond, un compresseur modéré. Dans SoundLayers, vous pouvez enregistrer directement l’audio ou la vidéo dans l’app, puis appliquer un preset comme Clean Voice et comparer avec Before / After, le tout sur le téléphone.</p>
<h2>Enregistrer les autres</h2>
<p>Dès que vous enregistrez d’autres personnes, que ce soit une interview, une réunion ou une conversation, prévenez-les et obtenez leur accord. C’est une question de respect, et souvent une obligation légale.</p>""",
     faq=[("Quelle distance entre la bouche et le téléphone ?", "Environ 15 à 30 cm pour une voix seule. Plus près, attention aux plosives ; plus loin, la pièce et le bruit prennent le dessus."),
          ("Faut-il un micro externe ?", "Ce n’est pas indispensable. Un téléphone bien placé dans une pièce calme donne déjà un bon résultat ; un micro externe aide surtout en extérieur ou à distance."),
          ("Peut-on corriger une saturation après coup ?", "Très difficilement. Le signal écrêté est perdu ; mieux vaut enregistrer un peu moins fort.")],
     related=["how-to-remove-background-noise", "wind-noise", "interview-recording"]),

dict(key="ai-voice-cleanup-vs-noise-reduction", kind="k3", lang="fr", path="/fr/guides/ia-ou-reduction-de-bruit/",
     title="Nettoyage vocal par IA ou réduction de bruit classique ?",
     desc="Réduction de bruit classique ou nettoyage vocal par IA : comment fonctionne chaque méthode, ce qu’elle corrige, ses limites et quand choisir l’une ou l’autre.",
     h1="Nettoyage vocal par IA ou réduction de bruit classique",
     intro="Les deux promettent de retirer le bruit de fond, mais elles ne fonctionnent pas du tout de la même façon. Comprendre la différence aide à choisir la bonne et à éviter les mauvaises surprises.",
     img="voice-cleanup",
     body="""<h2>La réduction de bruit classique (DSP)</h2>
<p>La réduction de bruit traditionnelle repose sur le traitement du signal, ou DSP. Le principe le plus courant est la soustraction spectrale : l’algorithme estime le spectre du bruit, idéalement sur un passage où personne ne parle, puis le retire de tout l’enregistrement, bande de fréquences par bande de fréquences. Un noise gate complète souvent le tout en fermant le son quand le niveau descend sous un seuil.</p>
<p><b>Ce qu’elle fait bien :</b> les bruits constants et réguliers, comme le souffle d’un préampli, une ventilation stable ou un léger bourdonnement. Elle est légère, rapide et prévisible.</p>
<p><b>Ses limites :</b> elle suppose que le bruit ne change pas. Une voiture qui passe, une rafale de vent, un chien qui aboie ou un brouhaha de voix lui échappent largement. Poussée trop fort, elle crée des artefacts typiques : son « sous l’eau », gargouillis métalliques, voix creusée.</p>
<h2>Le nettoyage vocal par IA</h2>
<p>Un modèle d’IA de rehaussement de la parole a été entraîné sur de très nombreux exemples de voix propres mêlées à des bruits variés. Il ne cherche pas à modéliser le bruit : il a appris à reconnaître ce qu’est une voix et à la séparer de tout le reste, image sonore après image sonore.</p>
<p><b>Ce qu’il fait bien :</b> les bruits irréguliers et changeants, comme la circulation, le vent, la pluie, le brouhaha d’un café ou les bruits de pièce, en plus des bruits constants.</p>
<p><b>Ses limites :</b> quand le bruit couvre la voix, le modèle doit deviner, et la voix peut sonner légèrement artificielle. Il demande plus de calcul qu’un DSP. Et un bruit qui ressemble à une voix, comme une conversation voisine, reste difficile à écarter.</p>
<h2>Comparaison</h2>
<div class="table-scroll"><table>
<tr><th>Critère</th><th>Réduction DSP</th><th>Nettoyage IA</th></tr>
<tr><td>Bruit constant</td><td>Très bon</td><td>Très bon</td></tr>
<tr><td>Bruit irrégulier</td><td>Faible</td><td>Bon</td></tr>
<tr><td>Calcul nécessaire</td><td>Léger</td><td>Plus important</td></tr>
<tr><td>Artefacts si poussé</td><td>Son « sous l’eau »</td><td>Voix un peu artificielle</td></tr>
<tr><td>Musique</td><td>Utilisable avec prudence</td><td>Conçu pour la parole</td></tr>
</table></div>
<h2>Quand utiliser quoi</h2>
<ul>
<li><b>Souffle léger sur un mémo enregistré au calme</b> : une réduction DSP suffit souvent.</li>
<li><b>Voix en extérieur, vent, circulation</b> : le nettoyage IA est nettement plus adapté.</li>
<li><b>Musique</b> : évitez le nettoyage vocal, qui traite les instruments comme du bruit ; préférez une séparation musicale.</li>
<li><b>Résultat exigeant</b> : combinez un passe-haut, le nettoyage IA, puis un léger égaliseur.</li>
</ul>
<h2>Les deux dans une même app</h2>
<p>SoundLayers propose les deux approches. La version gratuite inclut une réduction de bruit DSP et l’égaliseur manuel. Voice Cleanup utilise des modèles IA sur l’appareil : un modèle pleine bande 48 kHz et GTCRN, un modèle léger de rehaussement de la parole utilisé en mode rapide à 16 kHz. Le résultat IA arrive sous forme de deux pistes, Enhanced Speech et Background Residual, ce qui permet de doser au lieu de choisir entre « tout » et « rien ».</p>
<h2>Dans tous les cas</h2>
<p>Aucune méthode ne garantit qu’un bruit sera entièrement supprimé : les résultats varient avec l’enregistrement. Comparez toujours avec l’original et préférez un léger fond naturel à une voix sur-traitée.</p>""",
     faq=[("L’IA est-elle toujours meilleure que la réduction classique ?", "Pas toujours. Sur un souffle constant, une réduction DSP bien réglée donne un résultat comparable avec moins de calcul. L’IA prend l’avantage sur les bruits irréguliers."),
          ("Peut-on utiliser le nettoyage vocal sur de la musique ?", "Ce n’est pas son rôle : il traite les instruments comme du bruit. Pour la musique, utilisez une séparation en voix et instrumental."),
          ("Pourquoi deux pistes plutôt qu’un résultat unique ?", "Avoir la voix et le bruit retiré séparément permet de remettre un peu d’ambiance et d’éviter l’effet de sur-traitement.")],
     related=["voice-cleanup", "how-to-remove-background-noise", "audio-effects"]),

dict(key="on-device-audio-privacy", kind="k3", lang="fr", path="/fr/guides/confidentialite-audio-sur-l-appareil/",
     title="Traitement audio sur l’appareil : pourquoi c’est plus privé",
     desc="Traitement audio en ligne ou sur l’appareil : où vont vos enregistrements, quels risques, et pourquoi une IA locale protège mieux réunions et interviews.",
     h1="Traitement audio sur l’appareil et confidentialité",
     intro="Une réunion, une interview, un message vocal : nos enregistrements contiennent souvent des informations personnelles. Où ils sont traités compte autant que la qualité du résultat.",
     img="presets",
     body="""<h2>Ce que contient un enregistrement</h2>
<p>Un fichier audio en dit souvent plus qu’on ne le pense. Il contient des voix, qui permettent d’identifier les personnes, des propos parfois confidentiels, comme les chiffres d’une réunion, les confidences d’un témoin ou un échange médical, et des indices sur le lieu, à travers les bruits de fond. Le confier à un service tiers n’est donc pas anodin, ni pour vous, ni pour les personnes enregistrées.</p>
<h2>Traitement en ligne : ce qui se passe</h2>
<p>Avec un outil audio en ligne, le fichier est envoyé sur un serveur, traité, puis renvoyé. Selon le service, il peut être stocké plus ou moins longtemps, analysé, ou soumis à des conditions d’utilisation que l’on lit rarement. Il faut souvent un compte, donc un lien entre vos fichiers et votre identité. Et il faut une connexion correcte, ce qui n’est pas garanti sur le terrain.</p>
<h2>Traitement sur l’appareil : la différence</h2>
<p>Quand les modèles d’IA tournent directement sur le téléphone, l’enregistrement ne quitte jamais l’appareil. Il n’y a rien à envoyer, rien à stocker ailleurs, pas de compte à créer.</p>
<div class="table-scroll"><table>
<tr><th>Critère</th><th>En ligne</th><th>Sur l’appareil</th></tr>
<tr><td>Le fichier quitte le téléphone</td><td>Oui</td><td>Non</td></tr>
<tr><td>Compte nécessaire</td><td>Souvent</td><td>Non</td></tr>
<tr><td>Connexion nécessaire</td><td>Oui</td><td>Non</td></tr>
<tr><td>Dépend de la puissance du téléphone</td><td>Non</td><td>Oui</td></tr>
</table></div>
<p>La contrepartie est réelle : le traitement dépend de la puissance de votre téléphone. Un appareil modeste mettra plus de temps, d’où l’intérêt des outils qui indiquent une estimation avant de lancer un traitement.</p>
<h2>Comment SoundLayers l’applique</h2>
<p>SoundLayers nettoie et sépare le son avec une IA qui tourne entièrement sur l’appareil. Rien n’est envoyé, il n’y a pas de compte, et tous les outils fonctionnent hors ligne. L’app ne collecte pas de données. Les modèles inclus sont open source (DPDFNet, GTCRN, Spleeter, YAMNet), et avant chaque preset une fiche indique le modèle utilisé, les pistes créées et une estimation mesurée pour votre téléphone.</p>
<h2>Les bons réflexes, quel que soit l’outil</h2>
<ol class="checks">
<li><b>Demandez l’accord</b> de toute personne que vous enregistrez, pour une réunion comme pour une interview.</li>
<li><b>Lisez la politique de confidentialité</b> d’un outil en ligne avant d’y envoyer un enregistrement sensible.</li>
<li><b>Limitez la diffusion</b> des fichiers exportés : un enregistrement partagé dans une messagerie peut circuler bien au-delà.</li>
<li><b>Faites le ménage</b> : supprimez les enregistrements dont vous n’avez plus besoin.</li>
<li><b>Protégez votre téléphone</b> avec un verrouillage, puisque c’est lui qui conserve vos fichiers.</li>
<li><b>Respectez les règles</b> de votre organisation ou de votre établissement sur l’enregistrement et la conservation.</li>
</ol>
<h2>Pour qui c’est important</h2>
<ul>
<li><b>Journalistes</b> qui protègent leurs sources.</li>
<li><b>Équipes</b> qui enregistrent des réunions internes.</li>
<li><b>Chercheurs et étudiants</b> qui mènent des entretiens.</li>
<li><b>Tout le monde</b>, pour un message vocal personnel ou un souvenir de famille.</li>
</ul>
<p>Un traitement local ne dispense pas de responsabilité : il réduit simplement le nombre d’endroits où vos enregistrements peuvent se retrouver.</p>""",
     faq=[("Mes enregistrements sont-ils envoyés quelque part ?", "Avec un traitement sur l’appareil, non : le fichier reste sur le téléphone. C’est le cas de tous les outils de SoundLayers."),
          ("Le traitement local est-il moins performant ?", "Il dépend de la puissance du téléphone, qui influence surtout la durée du traitement. Une estimation est affichée avant chaque preset."),
          ("Ai-je quand même besoin de l’accord des personnes enregistrées ?", "Oui. Le lieu du traitement ne change rien à l’obligation de prévenir et d’obtenir l’accord des personnes.")],
     related=["offline-audio-editor", "meeting-recording", "interview-recording"]),
]
