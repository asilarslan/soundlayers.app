# Textos de interfaz en español para soundlayers.app (SoundLayers: AI Audio Editor, Android, com.asilarslan.soundlayers).
# Solo datos de la ficha de Google Play o de las pantallas reales; sin valoraciones, citas, cifras de usuarios ni precios.
# Los nombres de la interfaz de la app se mantienen en inglés, como en la app.

HOME = dict(
    name="Español", locale="es_ES", badge="es", badge_alt="Disponible en Google Play", lang_label="Idioma",
    hubs=dict(k1="/es/funciones/", k2="/es/usos/", k3="/es/guias/", t1="/es/quitar-voz/", t2="/es/cortar-audio/"),
    title="SoundLayers: quitar ruido de fondo y separar voces con IA",
    desc=("Quita el ruido de fondo de la voz, separa a cada persona en su propia capa y la voz de la música en Android. "
          "IA en tu móvil: sin subidas ni cuenta."),
    manifest_desc="Editor de audio con IA en el dispositivo para Android, con quitavoces y cortador de audio gratis en línea.",
    nav=dict(k1="Funciones", k2="Usos", k3="Guías", t1="Quitar voz gratis", get="Descargar la app"),
    emoji="🎧",
    eyebrow="Editor de audio con IA en tu Android",
    h1="Limpia cualquier voz. Separa cada sonido.",
    sub=("SoundLayers quita el tráfico, el viento y el ruido de la sala de la voz, da a cada persona su propia capa y "
         "separa las canciones en voz e instrumental. La IA funciona en tu móvil: no se sube nada y todas las "
         "herramientas funcionan sin conexión."),
    compat="Gratis en Google Play · suscripción Pro opcional · móviles Android · app en inglés",
    qr="Escanea con la cámara del móvil para descargar la app",
    gallery_h2="Capas reales, no un simple filtro",
    gallery_lead="Cada herramienta crea capas que puedes silenciar, escuchar en solo y equilibrar mientras suena la grabación.",
    gallery=[("voice-cleanup", "Voice Cleanup", "voice-cleanup"), ("speakers", "Speaker Layers", "speaker-layers"),
             ("music", "Vocals & Instrumental", "music-separation"), ("detection", "Detected Sounds", "sound-detection"),
             ("presets", "Voice Focus", "voice-cleanup"), ("export", "Export Ready", "video-sound-cleanup")],
    k1_h2="Funciones", k1_lead="Qué hace cada herramienta, para qué grabaciones sirve y cómo sacarle el máximo partido.",
    k2_h2="Usos", k2_lead="Pódcasts, entrevistas, reuniones, clips con viento, vídeos, clases y pistas de karaoke.",
    k3_h2="Guías",
    tools_h2="Herramientas de audio gratis",
    t1_h2="Quitar la voz de una canción gratis", t1_p="Crea al momento una versión karaoke de una canción estéreo en tu navegador.", t1_btn="Quitar voz",
    t2_h2="Cortar audio gratis", t2_p="Corta, añade fundidos y normaliza un audio y descárgalo en WAV. No se sube nada.", t2_btn="Cortar audio",
    how_h2="Cómo funciona",
    steps=[("Importa o graba", "Abre audio o vídeo desde tus archivos o la galería, o graba audio y vídeo en la app."),
           ("Elige un preset", "Clean Voice, Podcast Voice, Outdoor Recording, Voice Focus, Speaker Layers o separación de música."),
           ("Obtén capas reales", "Enhanced Speech y Background Residual, una capa por persona, o Vocals e Instrumental."),
           ("Mezcla mientras suena", "Silencia, escucha en solo y ajusta cada capa, compara Before y After, añade EQ, puerta o compresor."),
           ("Exporta", "Guarda en M4A o WAV sin pérdida, o un vídeo con el sonido editado. Cada exportación se comprueba.")],
    features_h2="Lo que incluye",
    features=[("Voice Cleanup", "Quita tráfico, viento, lluvia, zumbido y ruido de sala con un modelo de IA de banda completa a 48 kHz."),
              ("Speaker Layers", "Una capa por persona en reuniones, entrevistas y pódcasts, más una capa de fondo."),
              ("Voces superpuestas", "Cuando varias personas hablan a la vez, un modelo en el dispositivo separa las voces."),
              ("Separación de música", "Vocals e Instrumental en tu móvil, para pistas de karaoke o Instrumental Focus."),
              ("Detección de sonidos", "Voz, música, vehículos, animales, naturaleza y sonidos cotidianos marcados en la línea de tiempo."),
              ("Edición Pro", "EQ de 5 bandas, filtros paso alto y paso bajo, puerta de ruido, compresor, limitador y fundidos.")],
    shots_h2="Así es la app",
    shots_alt=["Voice Cleanup con las capas Enhanced Speech y Background Residual y el selector Before/After",
               "Speaker Layers de una reunión de equipo con una capa por persona",
               "Separación de música en las capas Vocals e Instrumental",
               "Marcadores de Detected Sounds como Speech en la línea de tiempo, y presets",
               "Detalles del preset Voice Focus: modelo, capas creadas, tiempo estimado y dispositivo",
               "Confirmación Export Ready tras una exportación verificada"],
    privacy_h2="Privacidad desde el diseño",
    privacy_p="Tus grabaciones se quedan en tu dispositivo. SoundLayers no recopila datos y no necesita conexión a internet para editar.",
    privacy_points=["La IA funciona por completo en tu móvil", "No se sube nada, sin cuenta",
                    "Todas las herramientas funcionan sin conexión", "Sin anuncios, sin analíticas, sin rastreo"],
    faq_h2="Preguntas frecuentes",
    faq=[("¿Puede SoundLayers quitar el ruido de fondo de una grabación de voz?", "Sí. Voice Cleanup quita tráfico, viento, lluvia, zumbido y ruido de sala de la voz. Obtienes dos capas reales, Enhanced Speech y Background Residual, para decidir cuánto ambiente quieres conservar."),
         ("¿Puede separar a las personas de una reunión o entrevista?", "Sí. Speaker Layers crea una capa por persona con los fragmentos en los que habla, más una capa de fondo. El número de personas se detecta automáticamente o lo indicas tú, y las voces superpuestas se pueden separar."),
         ("¿Puedo quitar la voz de una canción?", "Sí. La separación de música divide una canción en Vocals e Instrumental en tu móvil. Usa Vocal Remover para una pista tipo karaoke o Instrumental Focus para dar protagonismo a la banda."),
         ("¿Funciona con vídeos?", "Sí. Importa un vídeo o grábalo en la app, edita el sonido y exporta el vídeo con el sonido editado. La imagen se conserva intacta, sin recodificar."),
         ("¿Se sube mi audio a algún servidor?", "No. Todo el procesamiento se hace en tu dispositivo. No hay cuenta y para editar no necesitas conexión a internet."),
         ("¿Qué es gratis y qué incluye Pro?", "La grabación, la importación, la detección de sonidos, la reducción de ruido DSP, la EQ manual y la exportación en M4A son gratis, y puedes probar todos los presets de IA en los primeros 30 segundos de una grabación. Pro desbloquea la limpieza de voz con IA a duración completa, Speaker Layers, la separación de música, la exportación de vídeo y WAV, la dinámica y los fundidos."),
         ("¿Hay versión para iPhone?", "Este sitio trata de la app para Android en Google Play. El quitavoces y el cortador de audio gratis de este sitio funcionan en cualquier navegador.")],
    cta_h2="¿Listo para notar la diferencia?",
    cta_p="Voces limpias, una capa por persona y separación de música, todo en tu móvil.",
    footer_app="App", footer_k1="Funciones", footer_more="Usos y guías", footer_legal="Legal",
    privacy="Política de privacidad", terms="Condiciones de uso", support="Soporte", copyright="SoundLayers",
    sticky="Descargar SoundLayers",
    home="Inicio", related="Sigue leyendo", updated="Actualizado",
    inline_cta="¿Quieres hacerlo en tu móvil? SoundLayers lo hace con IA en el dispositivo y no se sube nada.",
    back="Volver al inicio",
    example="Pantalla de la app SoundLayers",
    hub=dict(
        k1=("Funciones de SoundLayers: limpiar voz, separar voces y música", "Todas las funciones de SoundLayers explicadas: limpieza de voz con IA, una capa por persona, voces superpuestas, separar música, detección de sonidos y efectos.",
            "Funciones", "Qué hace cada herramienta y cuándo usarla."),
        k2=("Mejorar el audio de pódcasts, entrevistas, reuniones y vídeos", "Cómo limpiar y separar el audio de pódcasts, entrevistas, grabaciones de reuniones, clips con viento, vlogs, clases y pistas de karaoke en tu móvil.",
            "Usos", "Recetas para las grabaciones que haces de verdad."),
        k3=("Guías de audio: quitar ruido, M4A o WAV y grabar mejor con móvil", "Guías para sonar mejor: quitar el ruido de fondo, M4A o WAV, grabar mejor audio con el móvil, limpieza con IA frente a reducción de ruido y privacidad.",
            "Guías", "Ayuda práctica para grabaciones más limpias."),
    ),
    t1=dict(
        title="Quitar la voz de una canción gratis: karaoke en el navegador",
        desc="Quita la voz de una canción gratis: crea una versión karaoke de un tema estéreo en tu navegador con cancelación del canal central. Sin subidas, descarga en WAV.",
        h1="Quitar la voz de una canción gratis",
        intro="Elige una canción estéreo y la herramienta cancela lo que está en el centro de la mezcla, que normalmente es la voz principal. Todo se procesa en tu navegador, así que tu archivo nunca se sube.",
        pick="Elige una canción",
        mode="Modo", modes={"karaoke": "Quitar voz (karaoke)", "center": "Solo el centro (escuchar la voz)"},
        bass="Conservar graves por debajo de (Hz)",
        empty="Aquí aparecerá la forma de onda",
        play="Reproducir", compare="Reproducir original", download="Descargar WAV",
        working="Procesando…", ready="Listo. Pulsa Reproducir para escuchar.",
        mono="Este archivo es mono: los canales izquierdo y derecho son idénticos y la cancelación del centro lo eliminaría todo. Usa un archivo estéreo.",
        error="Tu navegador no ha podido decodificar este archivo. Prueba con MP3, M4A, WAV u OGG.",
        note="Este quitavoces funciona en tu navegador y tu archivo no se sube. Funciona mejor con mezclas estéreo de estudio con la voz principal centrada.",
        upsell="¿Quieres una separación real con IA en Vocals e Instrumental? SoundLayers lo hace en tu móvil, sin subir nada.",
        body="""<h2>Cómo funciona este quitavoces</h2>
<p>Esta herramienta usa un truco clásico llamado cancelación del canal central. En la mayoría de las mezclas de estudio, la voz principal está colocada justo en el centro, es decir, suena idéntica en el canal izquierdo y en el derecho. Instrumentos como guitarras, teclados y coros suelen repartirse hacia los lados. Si restas el canal derecho al izquierdo, todo lo que es idéntico en ambos se anula, y la voz centrada desaparece en gran parte.</p>
<p>El problema es que el bajo y el bombo también suelen estar en el centro, así que desaparecerían junto con la voz. Para eso sirve el control de conservar graves: las frecuencias por debajo del valor que elijas se toman de la mezcla original, de modo que el ritmo se mantiene. El modo Solo el centro hace lo contrario y te deja oír, más o menos, lo que se ha quitado.</p>
<h2>Cuándo funciona y cuándo no</h2>
<div class="table-scroll"><table>
<tr><th>Grabación</th><th>Resultado</th></tr>
<tr><td>Mezcla de estudio de pop o rock con la voz centrada</td><td>Normalmente una buena pista de karaoke</td></tr>
<tr><td>Voces con mucha reverberación estéreo o voces dobladas</td><td>La voz seca desaparece, queda un eco fantasma</td></tr>
<tr><td>Grabaciones en directo y mezclas antiguas casi mono</td><td>Eliminación débil o irregular</td></tr>
<tr><td>Archivos mono</td><td>No funciona, se anula todo</td></tr>
</table></div>
<h2>Cancelación del centro frente a separación con IA</h2>
<p>La cancelación del centro solo tiene en cuenta dónde está un sonido en el campo estéreo, así que también quita cualquier instrumento que comparta el centro y deja las voces que están abiertas hacia los lados. La separación de música con IA funciona de otra manera: un modelo entrenado reconoce cómo suena una voz y divide la canción en una capa Vocals y una capa Instrumental, sin depender de la panorámica. En SoundLayers esto se hace en tu móvil, y después puedes silenciar, escuchar en solo o equilibrar ambas capas antes de exportar.</p>
<h2>Consejos</h2>
<ul>
<li><b>Usa la mejor fuente que tengas.</b> Un WAV o un archivo de alta tasa de bits se cancela mejor que un streaming de baja calidad.</li>
<li><b>Empieza conservando los graves en torno a 120 Hz</b> y sube el valor si los graves suenan pobres.</li>
<li><b>Usa solo música que tengas derecho a usar</b>, por ejemplo para ensayar en privado.</li>
</ul>""",
        faq=[("¿Este quitavoces es gratis?", "Sí. No hace falta registrarse y no hay límite. Descarga el resultado en un archivo WAV."),
             ("¿Se sube mi canción?", "No. El audio se decodifica y se procesa con la Web Audio API dentro de tu navegador y nunca sale de tu dispositivo."),
             ("¿Por qué todavía se oye algo de voz?", "La reverberación, las voces dobladas y los coros suelen repartirse por el campo estéreo, así que no se cancelan. La separación con IA los gestiona mucho mejor."),
             ("¿Funciona con vídeos?", "Si tu navegador puede decodificar la pista de audio del archivo, sí. La descarga contiene solo el audio procesado.")],
    ),
    t2=dict(
        title="Cortar audio online gratis: recorta, añade fundidos y normaliza",
        desc="Corta audio online gratis: recorta un archivo de audio, añade fundido de entrada y de salida, normaliza el volumen y descarga un WAV. Todo en tu navegador.",
        h1="Cortar audio gratis",
        intro="Elige un archivo de audio, marca el inicio y el final, añade fundidos y normaliza el nivel. Todo ocurre en tu navegador, así que tu grabación nunca se sube.",
        pick="Elige un archivo de audio",
        empty="Aquí aparecerá la forma de onda",
        start="Inicio", end="Final", fade_in="Fundido de entrada", fade_out="Fundido de salida", normalize="Normalizar", off="No",
        play="Reproducir selección", download="Descargar WAV",
        working="Decodificando…", selection="Selección",
        error="Tu navegador no ha podido decodificar este archivo. Prueba con MP3, M4A, WAV u OGG.",
        note="Este cortador funciona en tu navegador y tu archivo no se sube. La descarga es un archivo WAV sin comprimir.",
        upsell="¿Necesitas quitar ruido, separar a las personas o exportar un vídeo con sonido limpio? SoundLayers lo hace en tu móvil.",
        body="""<h2>Cómo cortar un archivo de audio</h2>
<ol class="checks">
<li><b>Elige un archivo</b> Funcionan MP3, M4A, WAV, OGG y el audio de muchos archivos de vídeo, siempre que tu navegador pueda decodificarlos.</li>
<li><b>Marca inicio y final</b> Mueve los controles; la parte resaltada de la forma de onda es la que conservas. Usa Reproducir selección para comprobar el corte.</li>
<li><b>Añade fundidos</b> Un fundido de entrada y de salida de medio segundo a un segundo elimina los clics en los puntos de corte y hace que el clip empiece y termine con suavidad.</li>
<li><b>Normaliza</b> Normalizar sube o baja todo el clip para que su pico más alto quede en -1 o -3 dBFS. No cambia el equilibrio dentro del clip.</li>
<li><b>Descarga el WAV</b> El resultado es un archivo WAV sin comprimir que cualquier editor o app puede abrir.</li>
</ol>
<h2>¿Por qué WAV?</h2>
<p>WAV guarda el audio sin compresión, así que cortar nunca añade otra pérdida de calidad. Los archivos ocupan más que un MP3 o un M4A: unos 10 MB por minuto en estéreo con calidad de CD. Si necesitas un archivo más pequeño para compartirlo, convierte el WAV terminado una sola vez, al final del todo.</p>
<div class="table-scroll"><table>
<tr><th>Formato</th><th>Compresión</th><th>Ideal para</th></tr>
<tr><td>WAV</td><td>Ninguna (sin pérdida)</td><td>Editar, archivar, pasar a otro editor</td></tr>
<tr><td>M4A (AAC)</td><td>Con pérdida, eficiente</td><td>Compartir, notas de voz, pódcasts</td></tr>
<tr><td>MP3</td><td>Con pérdida</td><td>Máxima compatibilidad</td></tr>
</table></div>
<h2>Cortar no es limpiar</h2>
<p>Un cortador recorta el tiempo; no cambia lo que hay dentro de la grabación. Si el problema es el viento, el tráfico o el zumbido de una nevera bajo la voz, necesitas quitar el ruido. SoundLayers separa la voz del fondo con IA en el dispositivo y te da ambos como capas, y luego te deja exportar en M4A, WAV o un vídeo con el sonido editado.</p>""",
        faq=[("¿Este cortador de audio es gratis?", "Sí. No hace falta registrarse y no hay marca de agua. Descarga el resultado en un archivo WAV."),
             ("¿Se sube mi archivo?", "No. Se decodifica y se procesa en tu navegador y nunca sale de tu dispositivo."),
             ("¿Puedo exportar en MP3?", "Esta herramienta solo exporta en WAV, para evitar otra ronda de compresión. Cualquier conversor puede pasar después el WAV a MP3 o M4A."),
             ("¿Hay un límite de duración?", "Solo la memoria de tu dispositivo. Las grabaciones muy largas necesitan más memoria para decodificarse en el navegador.")],
    ),
    disclaimer="Los resultados dependen de la grabación; ninguna herramienta puede garantizar que un sonido se elimine o se aísle por completo. Procesa solo audio que tengas derecho a usar.",
    not_found=("Página no encontrada", "Esta página no existe. Prueba el quitavoces gratis o echa un vistazo a las guías."),
)
