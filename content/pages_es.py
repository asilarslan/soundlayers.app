# Páginas de contenido en español para soundlayers.app (ver PAGES_SPEC.md).
# Solo datos reales de la app (ficha de Google Play y pantallas); sin precios, valoraciones, cifras ni promesas de velocidad.
# Los nombres de la interfaz de la app (Voice Cleanup, Enhanced Speech, Speaker Layers…) se mantienen en inglés.

PAGES = [
dict(key="voice-cleanup", kind="k1", lang="es", path="/es/funciones/limpiar-voz/",
     title="Limpiar voz con IA: quitar ruido de fondo en Android",
     desc="Cómo limpiar la voz con IA en Android: quita tráfico, viento, lluvia, zumbido y ruido de sala, y decide cuánto ambiente conservar con dos capas reales.",
     h1="Limpiar la voz con IA",
     intro="Voice Cleanup separa la voz de todo lo que suena detrás: tráfico, viento, lluvia, zumbido o el eco de la sala. En lugar de aplicar un filtro a ciegas, te da dos capas para que decidas tú cuánto fondo dejar.",
     img="voice-cleanup",
     body="""<h2>Qué hace Voice Cleanup</h2>
<p><b>Voice Cleanup</b> es la función de SoundLayers para quitar el ruido de fondo de la voz. Un modelo de IA de banda completa a 48 kHz analiza la grabación, reconoce qué parte es habla y la separa del resto. El resultado no es un único archivo filtrado, sino dos capas reales:</p>
<ul>
<li><b>Enhanced Speech:</b> la voz limpiada por el modelo en el dispositivo.</li>
<li><b>Background Residual:</b> todo lo que el modelo ha quitado, es decir, el ambiente.</li>
</ul>
<p>Como ambas capas siguen ahí, puedes bajar el fondo a -14 dB para que quede un ligero ambiente natural, o silenciarlo del todo si solo quieres la voz. Esa decisión es la que más se nota en el resultado final: una voz sin nada de ambiente puede sonar artificial en un vídeo de exterior.</p>
<h2>Qué ruidos quita mejor</h2>
<p>El modelo está pensado para voz hablada. Funciona bien con ruidos que no se parecen a una voz: tráfico, viento, lluvia, el zumbido de un aparato, el ventilador del portátil o la reverberación de una habitación vacía. Lo más difícil son otras voces de fondo, música con letra o ruidos que tapan por completo la palabra. Los resultados dependen de la grabación: si el ruido es mucho más fuerte que la voz, quedará algún rastro o la voz perderá naturalidad.</p>
<h2>Presets para cada situación</h2>
<div class="table-scroll"><table>
<tr><th>Preset</th><th>Cuándo usarlo</th></tr>
<tr><td>Clean Voice</td><td>Notas de voz, mensajes, grabaciones habladas en general</td></tr>
<tr><td>Podcast Voice</td><td>Voz cercana y uniforme para pódcast o locución</td></tr>
<tr><td>Outdoor Recording</td><td>Calle, parque, viento y tráfico</td></tr>
<tr><td>Voice Focus</td><td>Voz delante y el ambiente en segundo plano</td></tr>
</table></div>
<p>Cada preset tiene una cadena de señal documentada, así que puedes ver qué hace antes de aplicarlo. La hoja del preset muestra el modelo (por ejemplo GTCRN 16 kHz en modo rápido), las capas que creará, la duración del audio y un tiempo estimado medido para tu móvil. El modo rápido, <b>Fast mode</b>, trabaja con la banda de voz hasta 8 kHz.</p>
<h2>Paso a paso</h2>
<ol>
<li>Importa el audio o el vídeo desde tus archivos o la galería, o grábalo directamente en la app.</li>
<li>En <b>Presets</b>, elige Clean Voice, Podcast Voice, Outdoor Recording o Voice Focus y revisa la hoja del preset.</li>
<li>Cuando termine, en <b>Sound Layers</b> aparecerán Enhanced Speech y Background Residual.</li>
<li>Reproduce y ajusta la ganancia de cada capa. Usa <b>S</b> para escuchar una capa en solo y el botón de altavoz para silenciarla.</li>
<li>Compara con el selector <b>Before / After</b> y deshaz cualquier paso si no te convence.</li>
<li>Pulsa <b>Export</b> y guarda en M4A, en WAV sin pérdida o como vídeo con el sonido editado.</li>
</ol>
<h2>Consejos para un resultado natural</h2>
<ul>
<li><b>No silencies siempre el fondo.</b> Dejar Background Residual entre -12 y -20 dB suele sonar más creíble.</li>
<li><b>Graba cerca de la boca.</b> Cuanta más diferencia de nivel haya entre voz y ruido, mejor separa la IA.</li>
<li><b>Remata con la EQ.</b> Un filtro paso alto suave quita retumbe de graves que no aporta nada a la voz.</li>
<li><b>Exporta en WAV</b> si vas a seguir editando en otro programa, y en M4A si solo vas a compartir.</li>
</ul>
<p>Si usas la versión gratuita, puedes probar todos los presets de IA en los primeros 30 segundos de la grabación; la limpieza con IA a duración completa forma parte de Pro.</p>""",
     faq=[("¿Voice Cleanup quita todo el ruido de fondo?", "Quita gran parte del tráfico, viento, lluvia, zumbido y ruido de sala, pero los resultados dependen de la grabación. Si el ruido es mucho más fuerte que la voz, puede quedar algún rastro."),
          ("¿Puedo dejar un poco de ambiente?", "Sí. El ruido quitado queda en la capa Background Residual, así que puedes bajarla en dB en lugar de silenciarla y conservar un ambiente natural."),
          ("¿Funciona sin conexión a internet?", "Sí. El modelo funciona por completo en tu móvil, no se sube nada y no necesitas cuenta.")],
     related=["ai-voice-cleanup-vs-noise-reduction", "how-to-remove-background-noise", "wind-noise"]),

dict(key="speaker-layers", kind="k1", lang="es", path="/es/funciones/separar-hablantes/",
     title="Separar hablantes en una grabación: una capa por persona",
     desc="Separa a las personas de una reunión, entrevista o pódcast en capas: una por cada hablante y otra de fondo. Silencia, escucha en solo o equilibra cada voz.",
     h1="Separar hablantes en capas",
     intro="Speaker Layers detecta quién habla en cada momento y crea una capa por persona, más una capa de fondo. Así puedes subir a quien se oye bajo, bajar a quien grita o quedarte solo con una voz.",
     img="speakers",
     body="""<h2>Qué es Speaker Layers</h2>
<p>En una reunión o una entrevista grabada con un solo móvil, cada persona suena a un volumen distinto: quien está cerca del micro se oye fuerte y quien está al otro lado de la mesa, flojo. <b>Speaker Layers</b> resuelve esto separando la grabación por personas. Cada capa contiene los fragmentos en los que habla esa persona, y una capa adicional recoge el fondo.</p>
<p>En la pantalla del proyecto verás capas como <b>Speaker 1</b>, <b>Speaker 2</b> y <b>Speaker 3</b>, con el subtítulo "The parts where this person speaks". La etiqueta del proceso, por ejemplo "Speaker Layers · GTCRN 16 kHz", indica que la voz también se limpia con un modelo de mejora de habla.</p>
<h2>Para qué grabaciones sirve</h2>
<ul>
<li><b>Reuniones de equipo</b> grabadas con el móvil sobre la mesa.</li>
<li><b>Entrevistas</b> en las que el entrevistador está más cerca del micrófono que el invitado.</li>
<li><b>Pódcasts</b> con dos o tres voces grabadas en un mismo dispositivo.</li>
<li><b>Clases y charlas</b> con preguntas del público.</li>
</ul>
<p>Funciona mejor cuando las voces son claramente distintas y cada persona habla en su turno. Si varias personas hablan a la vez, existe una función específica para separar voces superpuestas.</p>
<h2>Cómo se cuentan los hablantes</h2>
<p>La app detecta automáticamente cuántas personas hablan. Si sabes que son exactamente dos o tres, puedes indicarlo tú: fijar el número ayuda cuando dos voces se parecen mucho o cuando alguien interviene muy poco.</p>
<h2>Paso a paso</h2>
<ol>
<li>Importa la grabación o el vídeo, o graba directamente en la app.</li>
<li>Elige el preset <b>Speaker Layers</b> y deja la detección automática o fija el número de personas.</li>
<li>En <b>Sound Layers</b> aparecerán una capa por hablante y la capa de fondo.</li>
<li>Reproduce y ajusta la ganancia de cada voz en dB hasta que todas suenen parecidas. Usa <b>S</b> para escuchar una sola persona.</li>
<li>Baja o silencia la capa de fondo si hay ruido de sala o de aire acondicionado.</li>
<li>Compara con <b>Before / After</b> y pulsa <b>Export</b> para guardar en M4A o WAV, o el vídeo con el sonido editado.</li>
</ol>
<h2>Trucos de mezcla</h2>
<ul>
<li><b>Iguala primero, comprime después.</b> Ajusta las ganancias por persona y luego aplica un compresor suave a la mezcla para que nada destaque.</li>
<li><b>Escucha cada capa en solo</b> al principio y al final de la grabación: es donde más se notan errores de asignación.</li>
<li><b>Silenciar a alguien no es borrar.</b> Si quitas una persona, revisa que sus fragmentos no contengan palabras de otra.</li>
</ul>
<h2>Consentimiento</h2>
<p>Antes de grabar a otras personas, avísales y pide su permiso, sobre todo si vas a publicar o compartir el audio. Con SoundLayers todo el procesamiento se hace en tu móvil, así que la grabación no sale de tu dispositivo. Speaker Layers forma parte de Pro; en la versión gratuita puedes probarla en los primeros 30 segundos.</p>""",
     faq=[("¿Cuántas personas puede separar?", "La app detecta el número de hablantes automáticamente o puedes indicarlo tú. Cada persona obtiene su capa con los fragmentos en los que habla, más una capa de fondo."),
          ("¿Qué pasa si dos personas hablan a la vez?", "Para esos momentos existe la separación de voces superpuestas, que intenta separar dos voces que coinciden. Los resultados dependen de la grabación."),
          ("¿Puedo exportar una sola voz?", "Sí. Silencia las demás capas o escucha en solo la que quieres y exporta. El archivo contendrá la mezcla tal como la oyes.")],
     related=["meeting-recording", "interview-recording", "overlapping-voices"]),

dict(key="overlapping-voices", kind="k1", lang="es", path="/es/funciones/separar-voces-superpuestas/",
     title="Separar voces superpuestas cuando hablan a la vez",
     desc="Cuando dos o tres personas hablan al mismo tiempo, un modelo en el móvil separa las voces. Qué grabaciones funcionan, cómo usarlo y qué esperar del resultado.",
     h1="Separar voces superpuestas",
     intro="En una conversación real la gente se interrumpe, se ríe y contesta a la vez. Esta función separa esos momentos en los que varias voces coinciden, algo que un simple filtro de ruido no puede hacer.",
     img="speakers",
     body="""<h2>El problema de las voces que se pisan</h2>
<p>La separación por hablantes clásica asigna cada fragmento de tiempo a una persona. Funciona bien cuando cada uno habla en su turno, pero falla cuando dos personas hablan a la vez: ese fragmento acaba en una sola capa, con las dos voces mezcladas. Para un reductor de ruido el caso es aún peor, porque una voz de fondo es, precisamente, voz, y no se puede tratar como ruido.</p>
<p>SoundLayers incluye un modelo en el dispositivo que separa voces superpuestas. Cubre dos situaciones:</p>
<ul>
<li><b>Dos voces en un momento concreto:</b> una interrupción, una risa o un "sí, sí" por encima de quien habla.</li>
<li><b>Dos o tres personas que hablan durante toda la grabación</b>, con muchos solapamientos.</li>
</ul>
<h2>Qué grabaciones funcionan mejor</h2>
<div class="table-scroll"><table>
<tr><th>Situación</th><th>Qué esperar</th></tr>
<tr><td>Dos voces distintas (por ejemplo, grave y aguda) a volumen parecido</td><td>Buena separación en la mayoría de solapamientos</td></tr>
<tr><td>Entrevista con interrupciones breves</td><td>Las interrupciones pasan a su propia capa</td></tr>
<tr><td>Tres personas hablando a la vez en una sala con eco</td><td>Separación parcial; puede quedar algo de la otra voz</td></tr>
<tr><td>Muchas personas, ruido de bar o música alta</td><td>Fuera de lo que el modelo puede resolver con fiabilidad</td></tr>
</table></div>
<p>Como en cualquier separación con IA, el resultado depende de la grabación. Lo normal es que en los solapamientos quede un leve rastro de la otra voz o que la voz separada suene algo menos natural que en los fragmentos limpios.</p>
<h2>Cómo usarlo</h2>
<ol>
<li>Importa la grabación o el vídeo, o graba en la app.</li>
<li>Ejecuta <b>Speaker Layers</b>; si hay muchos solapamientos, indica el número de personas en lugar de dejarlo en automático.</li>
<li>Activa la separación de voces superpuestas para que el modelo separe los momentos en los que coinciden las voces.</li>
<li>Revisa cada capa <b>Speaker</b> en solo, sobre todo en las risas y las interrupciones.</li>
<li>Equilibra las ganancias, baja el fondo y compara con <b>Before / After</b>.</li>
<li>Exporta en M4A o WAV, o el vídeo con el sonido editado.</li>
</ol>
<h2>Cómo grabar para que se separe mejor</h2>
<ul>
<li><b>Coloca el móvil a la misma distancia</b> de todas las personas: los niveles parecidos ayudan al modelo.</li>
<li><b>Evita salas vacías con eco.</b> La reverberación mezcla las voces en el tiempo y dificulta la separación.</li>
<li><b>Apaga la música de fondo.</b> Una canción con letra añade otra voz que competirá con las reales.</li>
<li><b>Graba en el mejor formato posible</b> y exporta en WAV si vas a seguir editando.</li>
</ul>
<h2>Cuándo usar Speaker Layers sin más</h2>
<p>Si en tu grabación las personas casi nunca se interrumpen, la separación por hablantes normal suele bastar y el resultado es más limpio. Reserva la separación de voces superpuestas para conversaciones animadas, debates o entrevistas con muchas interrupciones, y compara siempre ambas versiones con Before / After antes de exportar.</p>
<p>Separar voces de personas reales implica responsabilidad: usa esta función solo con grabaciones que tengas derecho a editar y con el consentimiento de quienes aparecen en ellas.</p>""",
     faq=[("¿Cuántas voces superpuestas puede separar?", "Está pensada para dos voces que coinciden en un momento, o para dos o tres personas que hablan durante toda la grabación."),
          ("¿Quedará algo de la otra voz?", "Puede quedar un leve rastro, sobre todo con eco o voces muy parecidas. Los resultados dependen de la grabación."),
          ("¿Se envía el audio a un servidor?", "No. El modelo funciona en tu móvil, sin conexión a internet y sin cuenta.")],
     related=["speaker-layers", "podcast-audio", "meeting-recording"]),

dict(key="music-separation", kind="k1", lang="es", path="/es/funciones/separar-voz-y-musica/",
     title="Separar voz y música de una canción en tu móvil Android",
     desc="Separa una canción en voz e instrumental en tu Android con IA: pista karaoke con Vocal Remover o la banda más presente con Instrumental Focus, sin subidas.",
     h1="Separar la voz y la música de una canción",
     intro="La separación de música divide una canción en dos capas reales, Vocals e Instrumental. Con ellas puedes hacer una pista de karaoke, escuchar solo la voz o dar más presencia a la banda.",
     img="music",
     body="""<h2>Cómo funciona la separación de música</h2>
<p>Una canción terminada es una sola onda en la que voz e instrumentos están mezclados. Para separarlos, SoundLayers usa un modelo de IA entrenado para reconocer cómo suena una voz cantada frente a guitarras, teclados o batería. En concreto, usa Spleeter en su variante de 2 pistas: el resultado son dos capas.</p>
<ul>
<li><b>Vocals:</b> el canto y la voz separados.</li>
<li><b>Instrumental:</b> todo excepto la voz.</li>
</ul>
<p>En la pantalla del proyecto lo verás con una etiqueta como "Spleeter 2-stem (Balanced)". A diferencia de la cancelación del canal central, la IA no depende de que la voz esté en el centro del estéreo, así que también funciona con voces abiertas, coros o grabaciones con mucha reverberación, aunque no siempre de forma perfecta.</p>
<h2>Vocal Remover e Instrumental Focus</h2>
<div class="table-scroll"><table>
<tr><th>Opción</th><th>Qué hace</th><th>Para qué</th></tr>
<tr><td>Vocal Remover</td><td>Silencia la capa Vocals</td><td>Pista tipo karaoke, ensayar a cantar</td></tr>
<tr><td>Instrumental Focus</td><td>Baja la voz y da protagonismo a la banda</td><td>Sacar acordes, practicar con tu instrumento</td></tr>
<tr><td>Vocals en solo</td><td>Escuchas solo la voz</td><td>Aprender la letra o la melodía</td></tr>
</table></div>
<h2>Paso a paso</h2>
<ol>
<li>Importa la canción desde tus archivos, o un vídeo desde la galería.</li>
<li>Elige la separación de música o directamente Vocal Remover o Instrumental Focus.</li>
<li>En <b>Sound Layers</b> aparecerán Vocals e Instrumental con su forma de onda.</li>
<li>Reproduce y ajusta: silencia Vocals para el karaoke, o déjala a -10 dB si quieres una voz guía suave.</li>
<li>Añade si quieres EQ, compresor o un fundido al final.</li>
<li>Exporta en M4A para escuchar o compartir, o en WAV sin pérdida para seguir trabajando.</li>
</ol>
<h2>Qué esperar del resultado</h2>
<p>La separación con IA es muy superior a los trucos de fase, pero tiene límites. Es habitual oír pequeños artefactos: un leve "eco" de la voz en el instrumental durante las notas largas, platos algo apagados o sílabas sueltas que se cuelan en la capa equivocada. Los resultados dependen de la mezcla: un pop de estudio bien producido suele separarse mejor que una grabación en directo o una canción muy distorsionada.</p>
<h2>Consejos</h2>
<ul>
<li><b>Parte de la mejor calidad.</b> Un archivo con mucha compresión ya trae artefactos que la separación amplifica.</li>
<li><b>No busques la perfección en solo.</b> En la mezcla final los pequeños restos suelen pasar desapercibidos.</li>
<li><b>Usa un filtro paso bajo suave</b> en la capa Instrumental si los restos de voz se notan en los agudos.</li>
<li><b>Respeta los derechos.</b> Usa solo música que tengas derecho a usar, por ejemplo para practicar en privado.</li>
</ul>
<p>La separación de música a duración completa forma parte de Pro; en la versión gratuita puedes probarla en los primeros 30 segundos. Si solo necesitas un karaoke rápido de una canción estéreo, en este sitio también hay un quitavoces gratis que funciona en el navegador.</p>""",
     faq=[("¿Puedo quitar la voz de cualquier canción?", "Puedes separar casi cualquier canción, pero la calidad depende de la mezcla. Pueden quedar restos leves de voz en el instrumental o al revés."),
          ("¿En qué se diferencia del quitavoces del navegador?", "El quitavoces del navegador cancela lo que está en el centro del estéreo. La app usa un modelo de IA que reconoce la voz y crea dos capas reales, Vocals e Instrumental."),
          ("¿Se sube la canción a algún sitio?", "No. La separación se hace en tu móvil y funciona sin conexión.")],
     related=["karaoke-track", "m4a-vs-wav", "audio-effects"]),

dict(key="sound-detection", kind="k1", lang="es", path="/es/funciones/detectar-sonidos/",
     title="Detectar sonidos en un audio: voz, música, tráfico y más",
     desc="Detecta voz, música, vehículos, animales, naturaleza y sonidos cotidianos en tu grabación y míralos en la línea de tiempo. Toca un marcador para saltar ahí.",
     h1="Detectar sonidos en una grabación",
     intro="La detección de sonidos analiza tu grabación y marca en la línea de tiempo dónde hay voz, música, vehículos, animales u otros sonidos. Es la forma más rápida de saber qué hay dentro de un audio largo antes de editarlo.",
     img="detection",
     body="""<h2>Qué hace la detección de sonidos</h2>
<p>Cuando tienes una grabación de veinte minutos, encontrar el momento en el que pasa un camión o empieza a sonar música es tedioso. La detección de sonidos de SoundLayers escucha el audio por ti con un clasificador en el dispositivo, basado en el modelo abierto YAMNet, y coloca marcadores en la línea de tiempo con estas categorías:</p>
<ul>
<li><b>Voz</b> (speech)</li>
<li><b>Música</b></li>
<li><b>Vehículos</b></li>
<li><b>Animales</b></li>
<li><b>Naturaleza</b>, como lluvia o viento</li>
<li><b>Sonidos cotidianos</b>, como puertas, pasos o platos</li>
</ul>
<p>En la sección <b>Detected Sounds</b> verás chips como "Speech 0:00–0:06 85%": el tipo de sonido, el tramo en el que aparece y la confianza del modelo. Toca un marcador y la reproducción salta a ese punto.</p>
<h2>Marcadores, no capas</h2>
<p>Es importante entender la diferencia: los sonidos detectados son marcadores en la línea de tiempo. La propia app lo indica: "Detected sounds are timeline markers. Only the layers above can be muted or adjusted." Es decir, ver que hay un perro ladrando en el minuto 3 no lo elimina. Para actuar sobre el sonido necesitas crear capas reales con Voice Cleanup, Speaker Layers o la separación de música.</p>
<h2>Para qué sirve en la práctica</h2>
<div class="table-scroll"><table>
<tr><th>Situación</th><th>Cómo te ayuda</th></tr>
<tr><td>Entrevista en la calle</td><td>Localizas los pasos de coches y motos para revisar esos tramos</td></tr>
<tr><td>Grabación de una clase</td><td>Ves dónde hay voz y dónde silencios o pausas largas</td></tr>
<tr><td>Vídeo de viaje</td><td>Encuentras dónde se cuela música de un bar antes de publicar</td></tr>
<tr><td>Grabación de naturaleza</td><td>Saltas directamente a los momentos con animales</td></tr>
</table></div>
<h2>Paso a paso</h2>
<ol>
<li>Importa un audio o un vídeo, o graba en la app.</li>
<li>Abre el proyecto: la detección marca los sonidos en la línea de tiempo y los lista en <b>Detected Sounds</b>.</li>
<li>Toca un chip para saltar a ese momento y escucharlo.</li>
<li>Decide qué hacer: si es ruido bajo la voz, ejecuta un preset como Outdoor Recording o Clean Voice; si es música en una canción, usa la separación de música.</li>
<li>Ajusta las capas resultantes, compara con <b>Before / After</b> y exporta.</li>
</ol>
<h2>Cómo leer los porcentajes</h2>
<p>El porcentaje es la confianza del modelo, no el volumen del sonido. Un 85% de voz significa que el clasificador está bastante seguro de que hay habla en ese tramo. Valores bajos aparecen cuando varios sonidos se mezclan o cuando el sonido es débil. No tomes los marcadores como un registro exacto: son una guía para encontrar rápidamente lo que buscas, y pueden fallar con sonidos poco habituales.</p>
<h2>Disponible en la versión gratuita</h2>
<p>La detección de sonidos forma parte de las funciones gratuitas de SoundLayers, junto con la grabación, la importación, la reducción de ruido DSP, la EQ manual y la exportación en M4A. Como todo en la app, se ejecuta en tu móvil y funciona sin conexión.</p>""",
     faq=[("¿La detección de sonidos elimina los ruidos?", "No. Los sonidos detectados son marcadores en la línea de tiempo. Para silenciar o ajustar algo necesitas las capas que crean Voice Cleanup, Speaker Layers o la separación de música."),
          ("¿Qué significa el porcentaje de cada marcador?", "Es la confianza del modelo en que ese sonido está presente en ese tramo, no su volumen."),
          ("¿Es gratis?", "Sí. La detección de sonidos está incluida en la versión gratuita y funciona sin conexión.")],
     related=["voice-cleanup", "lecture-recording", "vlog-video-sound"]),

dict(key="video-sound-cleanup", kind="k1", lang="es", path="/es/funciones/quitar-ruido-de-video/",
     title="Quitar ruido de un vídeo en Android sin perder calidad de imagen",
     desc="Quita el ruido de fondo del audio de un vídeo en Android y expórtalo con el sonido editado. La imagen se conserva intacta, sin recodificar. Todo en tu móvil.",
     h1="Quitar el ruido de un vídeo",
     intro="Muchos vídeos grabados con el móvil se ven bien pero suenan mal: viento, tráfico o eco tapan la voz. SoundLayers limpia el sonido del vídeo y lo exporta de nuevo sin tocar la imagen.",
     img="export",
     body="""<h2>Por qué el sonido es lo primero que falla en un vídeo</h2>
<p>La cámara del móvil ha mejorado muchísimo, pero el micrófono sigue siendo pequeño y está lejos de quien habla. En exteriores capta viento y tráfico; en interiores, el eco de la habitación. El resultado es un vídeo con buena imagen que cuesta escuchar. Volver a grabar no siempre es posible, así que la solución es limpiar el audio después.</p>
<h2>Cómo funciona con vídeo</h2>
<p>SoundLayers trata el vídeo igual que un audio: extrae el sonido, te deja aplicar todas las herramientas y al exportar vuelve a unir el sonido editado con la imagen original. Lo importante es que <b>la imagen se conserva intacta, sin recodificar</b>. No pierdes nitidez ni calidad de color por limpiar el audio. Además, cada exportación se comprueba después de escribirse, y verás la confirmación <b>Export Ready</b>.</p>
<h2>Qué puedes hacer con el sonido del vídeo</h2>
<ul>
<li><b>Quitar ruido de fondo</b> con Voice Cleanup y los presets Clean Voice, Outdoor Recording o Voice Focus.</li>
<li><b>Equilibrar a varias personas</b> con Speaker Layers si en el vídeo hablan dos o tres.</li>
<li><b>Bajar la música de fondo</b> separando voces y música cuando el vídeo es de un concierto o tiene una canción.</li>
<li><b>Pulir el resultado</b> con EQ de 5 bandas, compresor, limitador y fundidos.</li>
</ul>
<h2>Paso a paso</h2>
<ol>
<li>Importa el vídeo desde la galería o grábalo directamente en la app.</li>
<li>Revisa <b>Detected Sounds</b> para ver dónde hay tráfico, música u otros ruidos.</li>
<li>Elige un preset: Outdoor Recording para la calle, Clean Voice para interiores o Voice Focus si quieres la voz delante y el ambiente detrás.</li>
<li>En <b>Sound Layers</b>, ajusta Enhanced Speech y Background Residual. Para vídeo suele quedar mejor dejar algo de ambiente, por ejemplo -15 dB.</li>
<li>Compara con <b>Before / After</b> mientras ves la imagen.</li>
<li>Pulsa <b>Export</b> y elige exportar el vídeo con el sonido editado.</li>
</ol>
<h2>Consejos para vídeos que suenan naturales</h2>
<ul>
<li><b>El ambiente cuenta la historia.</b> Si se ve una calle concurrida y no se oye nada, el vídeo parece doblado. Deja un poco de fondo.</li>
<li><b>Cuidado con los cortes.</b> Si el ruido cambia mucho entre planos, iguala el nivel del fondo para que no salte.</li>
<li><b>Añade un fundido</b> al principio y al final para evitar clics.</li>
<li><b>Revisa en auriculares y en el altavoz del móvil</b>: es donde la mayoría verá tu vídeo.</li>
</ul>
<h2>Audio aparte o vídeo completo</h2>
<p>No siempre necesitas exportar el vídeo. Si vas a montar en otra aplicación, puedes exportar solo el audio limpio en WAV sin pérdida y sustituir la pista allí. Si el clip ya está terminado, exportar el vídeo con el sonido editado es lo más cómodo, porque mantiene la imagen tal cual.</p>
<h2>Qué esperar</h2>
<p>La limpieza funciona muy bien cuando la voz se entiende en el original aunque haya ruido. Si el viento satura el micrófono o la voz está casi tapada, la IA mejorará el resultado pero no puede recuperar lo que no se grabó. Los resultados dependen de la grabación. La exportación de vídeo forma parte de Pro.</p>""",
     faq=[("¿Se pierde calidad de imagen al exportar?", "No. La imagen se conserva intacta, sin recodificar. Solo se sustituye el sonido por tu versión editada."),
          ("¿Puedo grabar el vídeo dentro de la app?", "Sí. Puedes grabar audio y vídeo en la app o importarlos desde tus archivos y la galería."),
          ("¿La exportación de vídeo es gratis?", "La exportación de vídeo forma parte de Pro. Con la versión gratuita puedes probar los presets de IA en los primeros 30 segundos y exportar audio en M4A.")],
     related=["vlog-video-sound", "wind-noise", "voice-cleanup"]),

dict(key="audio-effects", kind="k1", lang="es", path="/es/funciones/ecualizador-y-compresor/",
     title="Ecualizador, compresor y puerta de ruido para voz en Android",
     desc="EQ de 5 bandas, filtros paso alto y paso bajo, puerta de ruido, compresor, limitador y fundidos en Android: qué hace cada efecto y cómo ajustarlo para la voz.",
     h1="Ecualizador, compresor y efectos de audio",
     intro="Después de limpiar la voz, los efectos clásicos dan el acabado: ecualizar, controlar el volumen y evitar picos. Aquí tienes qué hace cada uno y valores de partida razonables para voz.",
     img="waveform",
     body="""<h2>Los efectos disponibles</h2>
<p>Además de la limpieza con IA, SoundLayers incluye las herramientas de procesado de toda la vida. Las ajustas mientras suena la grabación y puedes comparar con <b>Before / After</b>, deshacer y rehacer en cualquier momento.</p>
<div class="table-scroll"><table>
<tr><th>Efecto</th><th>Qué hace</th><th>Punto de partida para voz</th></tr>
<tr><td>Filtro paso alto</td><td>Quita graves por debajo de una frecuencia</td><td>80-100 Hz para quitar retumbe y golpes</td></tr>
<tr><td>Filtro paso bajo</td><td>Quita agudos por encima de una frecuencia</td><td>Solo si hay siseo; prueba entre 10 y 12 kHz</td></tr>
<tr><td>EQ de 5 bandas</td><td>Sube o baja zonas del espectro</td><td>Bajar algo en 200-400 Hz si suena "a caja"</td></tr>
<tr><td>Puerta de ruido</td><td>Silencia el audio cuando baja de un umbral</td><td>Umbral justo por encima del ruido en las pausas</td></tr>
<tr><td>Compresor</td><td>Reduce la diferencia entre partes fuertes y suaves</td><td>Ratio 2:1 a 4:1, 3-6 dB de reducción</td></tr>
<tr><td>Limitador</td><td>Impide que los picos superen un techo</td><td>Techo en torno a -1 dBFS</td></tr>
<tr><td>Fundidos</td><td>Entrada y salida progresivas</td><td>0,5 a 1 segundo</td></tr>
</table></div>
<h2>El orden importa</h2>
<p>Una cadena habitual para voz es: limpieza con IA, paso alto, EQ, puerta, compresor y, al final, limitador. Primero quitas lo que sobra, luego das forma al tono y por último controlas el volumen. Si comprimes antes de quitar los graves, el compresor reaccionará a golpes y retumbes que ni siquiera quieres oír.</p>
<h2>Consejos por efecto</h2>
<h3>Ecualizador</h3>
<p>Es mejor recortar que realzar. Si una voz suena apagada, prueba primero a bajar la zona de 200-400 Hz antes de subir los agudos. Una ligera subida en torno a 3-5 kHz mejora la inteligibilidad, pero en exceso hace la voz chillona.</p>
<h3>Puerta de ruido</h3>
<p>Útil para silenciar el ruido en las pausas, pero con cuidado: un umbral demasiado alto corta el inicio y el final de las palabras. Después de Voice Cleanup normalmente hace falta poca puerta, o ninguna.</p>
<h3>Compresor y limitador</h3>
<p>El compresor hace que una voz suene más uniforme y cercana, ideal para pódcast. El limitador es la red de seguridad final que evita que un grito o una risa distorsionen en la exportación.</p>
<h2>Cómo aplicarlos en la app</h2>
<ol>
<li>Importa o graba tu audio y, si hace falta, ejecuta primero un preset de limpieza.</li>
<li>Abre los efectos y empieza por el filtro paso alto.</li>
<li>Ajusta la EQ escuchando con auriculares.</li>
<li>Añade compresor y limitador, y escucha las partes más fuertes.</li>
<li>Pon fundidos al principio y al final, compara con Before / After y exporta.</li>
</ol>
<h2>Qué es gratis</h2>
<p>La EQ manual y la reducción de ruido DSP están incluidas en la versión gratuita. La dinámica (puerta, compresor y limitador) y los fundidos forman parte de Pro, junto con la exportación en WAV. Los presets como Podcast Voice ya incluyen una cadena de señal documentada, que es un buen punto de partida antes de afinar a mano.</p>""",
     faq=[("¿En qué orden pongo los efectos?", "Una cadena habitual para voz es limpieza, paso alto, EQ, puerta de ruido, compresor y limitador al final."),
          ("¿La puerta de ruido sustituye a la limpieza con IA?", "No. La puerta solo silencia las pausas; durante la voz el ruido sigue ahí. Voice Cleanup separa la voz del ruido también mientras se habla."),
          ("¿Qué efectos son gratis?", "La EQ manual y la reducción de ruido DSP son gratis. La dinámica y los fundidos forman parte de Pro.")],
     related=["podcast-audio", "ai-voice-cleanup-vs-noise-reduction", "voice-cleanup"]),

dict(key="offline-audio-editor", kind="k1", lang="es", path="/es/funciones/editor-de-audio-sin-conexion/",
     title="Editor de audio sin conexión para Android con IA en el móvil",
     desc="Un editor de audio para Android que funciona sin internet: limpia voces y separa personas y música con IA en el propio móvil. Sin subidas y sin cuenta.",
     h1="Editor de audio sin conexión",
     intro="Muchos editores con IA envían tu audio a un servidor. SoundLayers hace todo el procesamiento en tu móvil, así que puedes editar en un avión, en el metro o en cualquier sitio sin cobertura.",
     img="presets",
     body="""<h2>Qué significa editar sin conexión</h2>
<p>En SoundLayers, todas las herramientas funcionan sin conexión. Los modelos de IA vienen incluidos en la app y se ejecutan en el procesador de tu móvil. No hay que crear una cuenta, no se sube nada y no necesitas internet para editar. Esto tiene tres ventajas prácticas:</p>
<ul>
<li><b>Privacidad:</b> tus grabaciones no salen del dispositivo.</li>
<li><b>Disponibilidad:</b> puedes editar en el tren, en el campo o en un país sin datos.</li>
<li><b>Sin esperas de subida:</b> un vídeo largo no tiene que viajar a ningún servidor y volver.</li>
</ul>
<h2>Qué puedes hacer sin internet</h2>
<div class="table-scroll"><table>
<tr><th>Herramienta</th><th>Modelo o técnica</th></tr>
<tr><td>Voice Cleanup</td><td>Modelos de mejora de voz en el dispositivo, como GTCRN o DPDFNet</td></tr>
<tr><td>Speaker Layers y voces superpuestas</td><td>Separación de hablantes en el móvil</td></tr>
<tr><td>Separación de música</td><td>Spleeter de 2 pistas: Vocals e Instrumental</td></tr>
<tr><td>Detección de sonidos</td><td>Clasificador YAMNet</td></tr>
<tr><td>EQ, filtros, dinámica, fundidos</td><td>Procesado de señal clásico</td></tr>
</table></div>
<h2>Tu móvil hace el trabajo</h2>
<p>Como el cálculo se hace en tu dispositivo, la duración del proceso depende de tu móvil y de la longitud de la grabación. Por eso, antes de aplicar un preset, la hoja muestra la duración del audio, un tiempo estimado medido para tu teléfono y el tipo de dispositivo detectado, por ejemplo "Device Basic · 3 GB RAM". En móviles más modestos, <b>Fast mode</b> usa un modelo más ligero que trabaja con la banda de voz hasta 8 kHz.</p>
<h2>Un flujo de trabajo completo</h2>
<ol>
<li><b>Graba o importa:</b> graba audio y vídeo en la app, o abre archivos desde tus carpetas o la galería.</li>
<li><b>Analiza:</b> revisa los marcadores de <b>Detected Sounds</b>.</li>
<li><b>Separa:</b> elige un preset para crear capas reales.</li>
<li><b>Mezcla:</b> silencia, escucha en solo y ajusta cada capa en dB mientras suena.</li>
<li><b>Pule:</b> EQ, filtros, puerta, compresor, limitador y fundidos.</li>
<li><b>Exporta:</b> M4A, WAV sin pérdida o vídeo con el sonido editado. La exportación se verifica y verás <b>Export Ready</b>.</li>
</ol>
<h2>Consejos para trabajar sin conexión</h2>
<ul>
<li><b>Deja espacio libre.</b> Los WAV y los vídeos ocupan bastante; asegúrate de tener almacenamiento antes de exportar.</li>
<li><b>Carga la batería</b> si vas a procesar grabaciones largas: la IA usa el procesador a fondo.</li>
<li><b>Prueba con un fragmento corto</b> para elegir el preset antes de procesar una hora entera.</li>
<li><b>Haz copia de tus originales.</b> Al no haber nube, tus archivos solo están en el móvil.</li>
</ul>
<h2>Para quién tiene sentido</h2>
<p>Un editor sin conexión es especialmente útil para periodistas que trabajan con fuentes, equipos que graban reuniones internas, estudiantes que editan en el transporte o viajeros sin datos móviles. En todos los casos, la grabación se queda en el teléfono desde que se graba hasta que se exporta.</p>
<h2>Gratis y Pro</h2>
<p>La versión gratuita incluye grabación, importación, detección de sonidos, reducción de ruido DSP, EQ manual y exportación en M4A, y permite probar todos los presets de IA en los primeros 30 segundos. Pro desbloquea la IA a duración completa, la exportación de vídeo y WAV, la dinámica y los fundidos, con suscripción semanal o anual.</p>""",
     faq=[("¿De verdad funciona sin internet?", "Sí. Todas las herramientas funcionan sin conexión porque los modelos se ejecutan en tu móvil. No necesitas cuenta."),
          ("¿Cuánto tarda en procesar?", "Depende de tu móvil y de la duración del audio. La hoja de cada preset muestra un tiempo estimado medido para tu teléfono."),
          ("¿Hay versión para iPhone?", "Este sitio trata de la app para Android en Google Play.")],
     related=["on-device-audio-privacy", "voice-cleanup", "sound-detection"]),

dict(key="podcast-audio", kind="k2", lang="es", path="/es/usos/audio-para-podcast/",
     title="Mejorar el audio de un pódcast grabado con el móvil",
     desc="Cómo mejorar el audio de un pódcast grabado con el móvil: quitar ruido de sala, igualar las voces de cada invitado, comprimir y exportar en el formato adecuado.",
     h1="Mejorar el audio de tu pódcast",
     intro="Un pódcast se escucha durante mucho tiempo y con auriculares, así que el ruido y las diferencias de volumen cansan enseguida. Esta receta te lleva de una grabación hecha con el móvil a una voz limpia y uniforme.",
     img="presets",
     body="""<h2>Lo que más se nota en un pódcast</h2>
<p>Los oyentes perdonan una voz algo apagada, pero no un ruido constante de fondo, una sala con eco o un invitado que suena el doble de bajo que el presentador. Por eso conviene atacar tres problemas, en este orden: ruido y eco, diferencias de volumen entre personas y dinámica general.</p>
<h2>Antes de grabar</h2>
<ul>
<li><b>Elige una habitación con cosas:</b> sofá, cortinas, estanterías. Absorben el eco mucho mejor que una sala vacía.</li>
<li><b>Acerca el micro:</b> a un palmo de la boca, la voz domina y el ruido queda muy por debajo.</li>
<li><b>Si sois dos con un solo móvil</b>, colócalo en el centro y a la misma distancia de ambos.</li>
<li><b>Graba 10 segundos de silencio</b> al principio: te servirán para comprobar cuánto ruido hay.</li>
</ul>
<h2>Receta paso a paso</h2>
<ol>
<li><b>Importa o graba</b> el episodio en la app.</li>
<li><b>Una sola voz:</b> aplica el preset <b>Podcast Voice</b>, pensado para una voz cercana y uniforme. Obtendrás las capas Enhanced Speech y Background Residual.</li>
<li><b>Dos o tres voces:</b> usa <b>Speaker Layers</b>. Cada persona tendrá su capa y podrás igualar los niveles en dB. Si os pisáis a menudo, activa la separación de voces superpuestas.</li>
<li><b>Baja el fondo:</b> en pódcast suele quedar bien silenciar Background Residual o dejarlo muy bajo, por debajo de -20 dB.</li>
<li><b>Ajusta el tono:</b> filtro paso alto en torno a 80 Hz y, si la voz suena "a caja", un recorte suave en 200-400 Hz.</li>
<li><b>Controla la dinámica:</b> compresor suave (2:1 a 3:1) y limitador con techo en -1 dBFS.</li>
<li><b>Fundidos:</b> medio segundo al principio y al final.</li>
<li><b>Compara</b> con Before / After y exporta.</li>
</ol>
<h2>Qué formato exportar</h2>
<div class="table-scroll"><table>
<tr><th>Destino</th><th>Formato recomendado</th></tr>
<tr><td>Vas a montar el episodio en otro editor</td><td>WAV sin pérdida</td></tr>
<tr><td>Subes directamente a tu plataforma de pódcast</td><td>M4A</td></tr>
<tr><td>Vídeo-pódcast</td><td>Vídeo con el sonido editado, imagen sin recodificar</td></tr>
</table></div>
<h2>Errores habituales</h2>
<ul>
<li><b>Limpiar de más.</b> Si la voz empieza a sonar metálica, sube un poco el Background Residual: un resto de sala es preferible a una voz artificial.</li>
<li><b>Comprimir de más.</b> Más de 6-8 dB de reducción hace que las respiraciones y los ruidos de boca se disparen.</li>
<li><b>No escuchar en solo.</b> Revisa cada capa de hablante unos segundos para detectar fragmentos mal asignados.</li>
<li><b>Olvidar el permiso.</b> Pide siempre consentimiento a tus invitados antes de grabar y publicar.</li>
</ul>
<h2>Un nivel coherente entre episodios</h2>
<p>Si publicas con regularidad, intenta que todos los episodios suenen parecidos. Usa siempre el mismo preset como punto de partida, apunta los ajustes de ganancia y compresión que te funcionan y aplica el mismo techo en el limitador. Así el oyente no tendrá que tocar el volumen al pasar de un episodio a otro.</p>
<h2>Por qué hacerlo en el móvil</h2>
<p>Con SoundLayers todo se procesa en el dispositivo, sin subir los episodios a ningún servidor, algo útil si grabas entrevistas con información delicada o antes de su publicación. Los resultados dependen de la grabación, pero una buena toma más esta receta suele dar un sonido muy profesional.</p>""",
     faq=[("¿Qué preset uso para un pódcast?", "Para una sola voz, Podcast Voice. Para dos o tres personas grabadas con el mismo móvil, Speaker Layers para igualar los niveles de cada una."),
          ("¿Exporto mi pódcast en M4A o en WAV?", "WAV si vas a seguir editando en otro programa; M4A si lo subes directamente, porque ocupa mucho menos."),
          ("¿Puedo quitar el eco de la habitación?", "Voice Cleanup reduce el ruido de sala y la reverberación en buena medida, pero los resultados dependen de la grabación. Grabar en una habitación con muebles ayuda mucho.")],
     related=["speaker-layers", "audio-effects", "m4a-vs-wav"]),

dict(key="interview-recording", kind="k2", lang="es", path="/es/usos/grabar-entrevistas/",
     title="Grabar entrevistas con el móvil y limpiar el audio después",
     desc="Cómo grabar entrevistas con el móvil y limpiar el audio: colocar el teléfono, quitar ruido de fondo, igualar entrevistador e invitado y exportar audio o vídeo.",
     h1="Grabar y limpiar entrevistas",
     intro="En una entrevista lo que importa es cada palabra del invitado. Esta guía explica cómo grabarla con el móvil y cómo arreglar después el ruido y las diferencias de volumen entre las dos voces.",
     img="speakers",
     body="""<h2>El problema típico de una entrevista</h2>
<p>Quien sostiene el móvil suele estar más cerca del micrófono que el invitado. El resultado: las preguntas se oyen fuertes y las respuestas, que son lo importante, quedan bajas y mezcladas con el ruido del lugar. En la calle se suman el tráfico y el viento; en una cafetería, las conversaciones de otras mesas.</p>
<h2>Cómo colocar el móvil</h2>
<ul>
<li><b>Apunta el micrófono hacia el invitado.</b> En la mayoría de móviles el principal está en el borde inferior.</li>
<li><b>Acércate:</b> entre 20 y 40 cm de la boca del invitado marca una diferencia enorme.</li>
<li><b>En exteriores, protégete del viento:</b> colócate de espaldas a él y usa el cuerpo como pantalla.</li>
<li><b>Busca un rincón tranquilo</b> lejos de máquinas de café, música o ventiladores.</li>
<li><b>Haz una prueba de 10 segundos</b> y escúchala con auriculares antes de empezar.</li>
</ul>
<h2>Limpiar la entrevista paso a paso</h2>
<ol>
<li>Importa la grabación, o grábala directamente en la app como audio o vídeo.</li>
<li>Mira <b>Detected Sounds</b>: los marcadores de vehículos o música te dicen qué tramos revisar.</li>
<li>Ejecuta <b>Speaker Layers</b> e indica que sois dos personas. Obtendrás <b>Speaker 1</b>, <b>Speaker 2</b> y una capa de fondo.</li>
<li>Sube la capa del invitado y baja la tuya hasta que suenen parecidas. A menudo basta con +3 a +6 dB para el invitado.</li>
<li>Baja la capa de fondo para reducir el ruido del lugar.</li>
<li>Si el ruido es muy fuerte, prueba también <b>Outdoor Recording</b> o <b>Voice Focus</b> sobre la grabación.</li>
<li>Añade un compresor suave para igualar las respuestas largas y compara con <b>Before / After</b>.</li>
<li>Exporta en WAV para transcribir o montar, en M4A para compartir, o como vídeo si grabaste con cámara.</li>
</ol>
<h2>Entrevista en la calle o en interior</h2>
<div class="table-scroll"><table>
<tr><th>Lugar</th><th>Problema principal</th><th>Qué usar</th></tr>
<tr><td>Calle</td><td>Tráfico, viento</td><td>Outdoor Recording y algo de ambiente para que suene natural</td></tr>
<tr><td>Cafetería</td><td>Voces de fondo, platos</td><td>Speaker Layers y fondo bajo; las voces de fondo son lo más difícil</td></tr>
<tr><td>Oficina o casa</td><td>Eco, aire acondicionado</td><td>Clean Voice o Voice Focus y filtro paso alto</td></tr>
</table></div>
<h2>Interrupciones y respuestas a la vez</h2>
<p>En una conversación natural, el entrevistador dice "ajá" o se ríe mientras el invitado habla. Esos solapamientos pueden acabar en la capa equivocada. La separación de voces superpuestas de SoundLayers intenta separar esos momentos, aunque los resultados dependen de la grabación.</p>
<h2>Si la entrevista es para transcribir</h2>
<p>Cuando el objetivo es transcribir, prioriza la inteligibilidad sobre el realismo: silencia la capa de fondo, sube las dos voces a un nivel parecido y exporta en WAV. Las herramientas de transcripción cometen menos errores con una voz clara y sin ruido que con una grabación natural pero sucia.</p>
<h2>Consentimiento y privacidad</h2>
<p>Informa siempre a la persona entrevistada de que la estás grabando y para qué vas a usar el audio. Como el procesamiento se hace en el móvil y no se sube nada, las entrevistas con fuentes o información sensible no pasan por servidores externos durante la edición.</p>""",
     faq=[("¿Cómo igualo el volumen del entrevistador y del invitado?", "Con Speaker Layers cada persona tiene su capa. Sube la del invitado y baja la tuya en dB hasta que suenen parecidas."),
          ("¿Puedo quitar las voces de otras mesas en una cafetería?", "Se pueden reducir bajando la capa de fondo, pero las voces de fondo son el ruido más difícil de separar. Los resultados dependen de la grabación."),
          ("¿Necesito permiso para grabar una entrevista?", "Debes informar a la persona y obtener su consentimiento, sobre todo si vas a publicar el audio.")],
     related=["speaker-layers", "record-better-audio-on-phone", "overlapping-voices"]),

dict(key="meeting-recording", kind="k2", lang="es", path="/es/usos/grabacion-de-reuniones/",
     title="Mejorar la grabación de una reunión: voces claras y niveladas",
     desc="Cómo mejorar la grabación de una reunión hecha con el móvil: una capa por persona, igualar voces lejanas, quitar el ruido de sala y exportar para transcribir.",
     h1="Mejorar la grabación de una reunión",
     intro="En una reunión grabada con un móvil sobre la mesa, unas voces se oyen bien y otras apenas se entienden. Separar a cada persona en su capa permite igualarlas y obtener una grabación fácil de escuchar o transcribir.",
     img="speakers",
     body="""<h2>Por qué las reuniones suenan tan irregulares</h2>
<p>El móvil sobre la mesa está cerca de una o dos personas y lejos del resto. Además, las salas de reuniones suelen ser estancias con paredes lisas y mucho eco, con el zumbido del aire acondicionado o el proyector de fondo. Al escuchar la grabación tienes que subir el volumen para entender a quien está al fondo y bajarlo cuando habla quien está al lado del teléfono.</p>
<h2>La solución: una capa por persona</h2>
<p><b>Speaker Layers</b> detecta cuántas personas hablan y crea una capa para cada una con los fragmentos en los que interviene, más una capa de fondo. En la pantalla del proyecto verás cada capa con su forma de onda, el botón <b>S</b> para escucharla en solo, el botón de altavoz para silenciarla y un control de ganancia en dB.</p>
<h2>Paso a paso</h2>
<ol>
<li>Importa el audio de la reunión, o el vídeo si la grabaste con cámara.</li>
<li>Elige <b>Speaker Layers</b>. Deja que detecte el número de personas o indícalo tú si lo sabes.</li>
<li>Escucha unos segundos de cada capa en solo para identificar quién es quién.</li>
<li>Sube las voces lejanas (por ejemplo +6 dB) y baja las cercanas (por ejemplo -3 dB).</li>
<li>Baja o silencia la capa de fondo para quitar el aire acondicionado y el ruido de sala.</li>
<li>Aplica un compresor suave y un limitador para que no haya saltos de volumen.</li>
<li>Exporta en M4A para compartir con el equipo o en WAV si vas a pasar el audio por una herramienta de transcripción.</li>
</ol>
<h2>Consejos para la próxima reunión</h2>
<ol class="checks">
<li><b>Móvil en el centro</b> de la mesa, no junto a quien organiza.</li>
<li><b>Sobre una superficie blanda</b> como un cuaderno o una funda: evita que los golpes en la mesa se transmitan al micrófono.</li>
<li><b>Modo avión o no molestar</b> para que las notificaciones no interrumpan la grabación.</li>
<li><b>Una persona habla cada vez:</b> mejora la separación y también la reunión.</li>
<li><b>Apaga ventiladores</b> y cierra la puerta si hay ruido en el pasillo.</li>
</ol>
<h2>Para el acta o la transcripción</h2>
<p>Si la grabación va a servir para redactar el acta, no necesitas ambiente: silencia el fondo y deja todas las voces a un nivel parecido. Las capas por persona también ayudan a revisar rápidamente qué dijo cada uno, porque puedes escuchar en solo solo las intervenciones de una persona.</p>
<h2>Cuando la gente habla a la vez</h2>
<p>Las discusiones animadas tienen solapamientos. La separación de voces superpuestas se ocupa de esos momentos con dos voces coincidiendo, o de dos o tres personas que hablan durante toda la grabación. Con más personas a la vez, el resultado será parcial: los resultados dependen de la grabación.</p>
<h2>Privacidad y consentimiento</h2>
<p>Avisa a todos los asistentes de que la reunión se va a grabar y para qué. Las reuniones suelen contener información interna, así que es una ventaja que SoundLayers procese todo en el móvil: no hay subida a la nube, no hay cuenta y la app no recopila datos. La grabación se queda donde tú la guardes.</p>""",
     faq=[("¿Cómo hago que se oiga a quien estaba lejos del móvil?", "Con Speaker Layers esa persona tendrá su propia capa; súbele la ganancia en dB y baja las voces cercanas."),
          ("¿Se sube la reunión a algún servidor?", "No. Todo el procesamiento se hace en tu móvil y no necesitas conexión a internet ni cuenta."),
          ("¿Qué formato exporto para transcribir?", "WAV conserva toda la calidad, lo que suele ayudar a las herramientas de transcripción. M4A ocupa menos para compartir.")],
     related=["speaker-layers", "overlapping-voices", "on-device-audio-privacy"]),

dict(key="wind-noise", kind="k2", lang="es", path="/es/usos/ruido-de-viento/",
     title="Quitar el ruido de viento de una grabación o vídeo",
     desc="Cómo quitar el ruido de viento de un audio o vídeo grabado con el móvil: qué se puede arreglar, qué preset usar, cómo ajustar las capas y cómo evitarlo.",
     h1="Quitar el ruido de viento",
     intro="El viento es el enemigo número uno de las grabaciones con el móvil en exteriores. Aquí verás qué parte del ruido se puede quitar después, cómo hacerlo y cómo evitarlo la próxima vez.",
     img="voice-cleanup",
     body="""<h2>Por qué el viento suena tan mal</h2>
<p>El ruido de viento no es un sonido que viaje por el aire como una voz: es el propio aire golpeando la membrana del micrófono. Produce ráfagas de graves muy fuertes, irregulares y que cambian a cada segundo. En los casos leves es un rumor; en los fuertes, el micrófono se satura y se oyen golpes y distorsión.</p>
<p>Esta diferencia importa a la hora de limpiar. Un rumor de viento por debajo de la voz se puede reducir mucho. Una saturación fuerte, en cambio, destruye parte de la señal: ninguna herramienta puede recuperar lo que el micrófono no llegó a captar. Los resultados dependen de la grabación.</p>
<h2>Qué preset usar</h2>
<p>En SoundLayers, el preset <b>Outdoor Recording</b> está pensado para la calle, el viento y el tráfico. Usa Voice Cleanup para separar la voz del ambiente y crea dos capas: <b>Enhanced Speech</b> con la voz y <b>Background Residual</b> con el viento y el resto del entorno.</p>
<h2>Paso a paso</h2>
<ol>
<li>Importa el audio o el vídeo, o grábalo en la app.</li>
<li>Aplica <b>Outdoor Recording</b>.</li>
<li>Escucha <b>Background Residual</b> en solo: deberías oír sobre todo el viento.</li>
<li>Baja esa capa. Para un vídeo de exterior, dejarla entre -15 y -20 dB conserva algo de ambiente natural; para un audio de voz puedes silenciarla.</li>
<li>Añade un <b>filtro paso alto</b> entre 100 y 150 Hz: elimina el retumbe de graves que suele quedar tras el viento.</li>
<li>Si hay golpes sueltos muy fuertes, el <b>limitador</b> evita que distorsionen en la exportación.</li>
<li>Compara con <b>Before / After</b> y exporta audio o el vídeo con el sonido editado.</li>
</ol>
<h2>Leve, moderado o fuerte</h2>
<div class="table-scroll"><table>
<tr><th>Nivel de viento</th><th>Qué esperar</th></tr>
<tr><td>Rumor suave bajo la voz</td><td>Normalmente se reduce hasta casi no notarse</td></tr>
<tr><td>Ráfagas que tapan alguna palabra</td><td>Gran mejora; en las ráfagas la voz puede sonar menos natural</td></tr>
<tr><td>Micrófono saturado, golpes constantes</td><td>Mejora parcial; parte de la voz se perdió al grabar</td></tr>
</table></div>
<h2>Cómo evitar el viento al grabar</h2>
<ul>
<li><b>Ponte de espaldas al viento</b> y usa tu cuerpo como pantalla para el móvil.</li>
<li><b>Busca refugio:</b> una pared, un portal o un coche aparcado cortan mucho el viento.</li>
<li><b>Cubre el micrófono con algo poroso</b>, como un trozo de espuma o un calcetín fino; nunca lo tapes con algo hermético.</li>
<li><b>Acerca el móvil a la boca:</b> cuanto más fuerte llegue la voz, menos peso tiene el viento.</li>
<li><b>Usa un micrófono externo con antiviento</b> de pelo si grabas a menudo en exteriores.</li>
</ul>
<h2>Un apunte sobre el realismo</h2>
<p>En un vídeo grabado en la playa o en la montaña, un poco de viento forma parte de la escena. El objetivo no es silencio absoluto, sino que la voz se entienda sin esfuerzo. Por eso es útil que el ambiente quede en una capa aparte que puedes dosificar.</p>""",
     faq=[("¿Se puede quitar del todo el ruido de viento?", "Un viento suave suele reducirse mucho, pero si el micrófono se saturó parte de la voz se perdió al grabar. Los resultados dependen de la grabación."),
          ("¿Qué preset uso para el viento?", "Outdoor Recording, pensado para calle, viento y tráfico. Después, un filtro paso alto ayuda a quitar los graves que queden."),
          ("¿Funciona también en vídeos?", "Sí. Importa el vídeo, limpia el sonido y expórtalo con el sonido editado; la imagen no se recodifica.")],
     related=["video-sound-cleanup", "record-better-audio-on-phone", "vlog-video-sound"]),

dict(key="vlog-video-sound", kind="k2", lang="es", path="/es/usos/sonido-de-vlog/",
     title="Mejorar el sonido de un vlog grabado con el móvil Android",
     desc="Cómo mejorar el sonido de tus vlogs grabados con el móvil: quitar tráfico y viento, mantener un ambiente natural, bajar la música y exportar el vídeo final.",
     h1="Mejorar el sonido de tus vlogs",
     intro="En un vlog la imagen engancha, pero el sonido decide si la gente se queda. Esta receta te ayuda a limpiar la voz sin que el vídeo pierda la sensación de estar allí.",
     img="export",
     body="""<h2>El sonido de un vlog tiene que contar dónde estás</h2>
<p>Un vlog no es un pódcast: si grabas en un mercado, el espectador espera oír algo de mercado. El objetivo es que tu voz se entienda sin esfuerzo y que el ambiente acompañe sin tapar. Por eso es mejor separar voz y fondo en capas y dosificar el ambiente que pasar un filtro que lo elimine todo.</p>
<h2>Problemas típicos y cómo tratarlos</h2>
<div class="table-scroll"><table>
<tr><th>Problema</th><th>Solución en la app</th></tr>
<tr><td>Tráfico y gente en la calle</td><td>Outdoor Recording o Voice Focus, con el fondo a -12/-18 dB</td></tr>
<tr><td>Viento en el micrófono</td><td>Outdoor Recording y filtro paso alto</td></tr>
<tr><td>Eco en una habitación de hotel</td><td>Clean Voice y un ligero recorte de graves medios</td></tr>
<tr><td>Música alta en un local</td><td>Voice Cleanup baja la música bajo la voz; los resultados dependen de la grabación</td></tr>
<tr><td>Dos personas hablando a cámara</td><td>Speaker Layers para igualarlas</td></tr>
</table></div>
<h2>Paso a paso</h2>
<ol>
<li><b>Importa el clip</b> desde la galería o graba el vídeo directamente en la app.</li>
<li><b>Echa un vistazo a Detected Sounds</b> para ver dónde hay música, vehículos u otros sonidos.</li>
<li><b>Elige el preset.</b> <b>Voice Focus</b> ("Voice up front, scene in the back") es especialmente útil en vlogs: deja tu voz delante y el entorno detrás.</li>
<li><b>Ajusta las capas</b> Enhanced Speech y Background Residual mientras miras la imagen.</li>
<li><b>Pule</b> con un paso alto suave y un compresor para que tu voz se mantenga estable entre planos.</li>
<li><b>Añade fundidos</b> al principio y al final del clip.</li>
<li><b>Exporta el vídeo con el sonido editado.</b> La imagen se conserva intacta, sin recodificar.</li>
</ol>
<h2>Trucos de vlogger</h2>
<ul>
<li><b>Mismo nivel de fondo en todos los clips.</b> Si en un plano el ambiente está a -10 dB y en el siguiente a -25 dB, el salto se nota al montar.</li>
<li><b>Graba un poco de ambiente</b> sin hablar en cada lugar: te servirá de colchón al montar.</li>
<li><b>Habla hacia el micrófono</b>, no solo hacia el objetivo. En muchos móviles el micro principal está abajo.</li>
<li><b>Revisa con el altavoz del móvil</b>: gran parte de tu audiencia verá el vídeo así, sin auriculares.</li>
<li><b>Ojo con la música ajena.</b> Si en el lugar suena una canción, puede dar problemas de derechos al publicar; mejor grabar lejos o bajar mucho el fondo.</li>
</ul>
<h2>Si montas en otra app</h2>
<p>Si editas tu vlog en otra aplicación de vídeo, tienes dos opciones: exportar el vídeo ya con el sonido limpio, o exportar solo el audio en WAV sin pérdida y sustituir la pista en tu editor. La primera es más cómoda; la segunda da más control si vas a añadir música y rótulos.</p>
<h2>Lo que conviene saber</h2>
<p>SoundLayers procesa los vídeos en el móvil, sin subirlos a ningún servidor y sin conexión. La exportación de vídeo forma parte de Pro; en la versión gratuita puedes probar todos los presets de IA en los primeros 30 segundos para comprobar si tu clip mejora. Como siempre, los resultados dependen de cómo se grabó: un buen punto de partida da un resultado mucho mejor.</p>""",
     faq=[("¿Qué preset es mejor para vlogs?", "Voice Focus suele ser el más útil porque deja la voz delante y el ambiente detrás. En exteriores con viento, Outdoor Recording."),
          ("¿Se pierde calidad de imagen?", "No. Al exportar el vídeo con el sonido editado, la imagen se conserva intacta, sin recodificar."),
          ("¿Puedo quitar la música que sonaba en el lugar?", "Se puede reducir bajo la voz, pero la música con letra es difícil de separar del todo. Los resultados dependen de la grabación.")],
     related=["video-sound-cleanup", "wind-noise", "record-better-audio-on-phone"]),

dict(key="lecture-recording", kind="k2", lang="es", path="/es/usos/grabar-clases/",
     title="Grabar clases con el móvil y mejorar el audio para estudiar",
     desc="Cómo grabar clases con el móvil y mejorar el audio: dónde colocarlo, cómo quitar el eco y el ruido del aula, subir la voz del profesor y exportar para repasar.",
     h1="Grabar clases y mejorar el audio",
     intro="Una clase grabada desde el pupitre suele sonar lejana, con eco y con toses y ruido de sillas. Con unos ajustes sencillos puedes convertirla en un audio claro para repasar.",
     img="detection",
     body="""<h2>Por qué las clases grabadas suenan mal</h2>
<p>El profesor está lejos, el aula es grande y con superficies duras, y entre medias hay decenas de personas moviéndose. El micrófono del móvil capta tanto el eco de la sala como el ruido cercano: papeles, teclados y conversaciones de los compañeros de al lado. La voz que te interesa llega débil y difuminada.</p>
<h2>Primero: permiso</h2>
<p>Antes de grabar una clase, pregunta al profesor o consulta las normas del centro. Muchos lo permiten para uso personal, pero no siempre, y las grabaciones de compañeros también merecen respeto. Usa las grabaciones solo para estudiar.</p>
<h2>Cómo grabar mejor</h2>
<ul>
<li><b>Siéntate cerca</b> del profesor o del altavoz del aula si hay megafonía.</li>
<li><b>Pon el móvil sobre algo blando</b> para que los golpes en la mesa no se graben como golpes.</li>
<li><b>Apunta el micrófono hacia el profesor</b>, no hacia ti.</li>
<li><b>Activa no molestar</b> para que las notificaciones no corten la grabación.</li>
<li><b>Comprueba el espacio libre:</b> una clase de dos horas en buena calidad ocupa bastante.</li>
</ul>
<h2>Mejorar la grabación paso a paso</h2>
<ol>
<li>Importa la grabación o grábala directamente en la app.</li>
<li>Revisa <b>Detected Sounds</b>: verás dónde hay voz y dónde pausas, música de un vídeo proyectado u otros sonidos. Toca un marcador para saltar a ese punto.</li>
<li>Aplica <b>Clean Voice</b> o <b>Voice Focus</b> para separar la voz del profesor del ruido del aula.</li>
<li>Silencia o baja mucho <b>Background Residual</b>: en una clase no necesitas ambiente.</li>
<li>Si hay preguntas del público que quieres conservar, prueba <b>Speaker Layers</b> y sube la capa de quien pregunta.</li>
<li>Añade un compresor para que la voz se mantenga a un nivel estable aunque el profesor se mueva por el aula.</li>
<li>Exporta en M4A: ocupa poco y es ideal para escuchar en el móvil.</li>
</ol>
<h2>Qué esperar</h2>
<div class="table-scroll"><table>
<tr><th>Situación</th><th>Resultado habitual</th></tr>
<tr><td>Aula pequeña, móvil cerca</td><td>Voz muy clara tras la limpieza</td></tr>
<tr><td>Aula grande con megafonía</td><td>Buena mejora; puede quedar algo de eco</td></tr>
<tr><td>Fondo del aula, mucha gente hablando</td><td>Mejora parcial; las voces cercanas son difíciles de separar</td></tr>
</table></div>
<p>Los resultados dependen de la grabación. El eco de una sala grande se reduce, pero cuanto más lejos estés, más se mezcla la voz con la reverberación.</p>
<h2>Clases en línea y vídeos</h2>
<p>Si la clase es un vídeo o una sesión en línea que puedes grabar con permiso, el proceso es el mismo: importa el vídeo, limpia la voz y exporta solo el audio en M4A para escucharlo como un pódcast, o el vídeo con el sonido mejorado si necesitas ver las diapositivas.</p>
<h2>Consejos para repasar</h2>
<ul>
<li><b>Usa los marcadores</b> de Detected Sounds para saltar las pausas largas.</li>
<li><b>Recorta</b> el principio y el final, donde suele haber ruido de entrada y salida.</li>
<li><b>Guarda el original</b> por si quieres volver a procesarlo con otro preset.</li>
</ul>
<p>Como SoundLayers trabaja sin conexión, puedes limpiar la grabación en el autobús de vuelta a casa sin gastar datos y sin subir la clase a ningún sitio.</p>""",
     faq=[("¿Puedo grabar una clase con el móvil?", "Técnicamente sí, pero pide permiso al profesor o consulta las normas del centro, y usa la grabación solo para estudiar."),
          ("¿Se puede quitar el eco del aula?", "Voice Cleanup reduce el eco y el ruido de sala, pero en aulas grandes puede quedar algo. Sentarte cerca es lo que más ayuda."),
          ("¿En qué formato exporto una clase?", "M4A es ideal para escuchar en el móvil porque ocupa poco. Usa WAV solo si vas a seguir editando.")],
     related=["sound-detection", "record-better-audio-on-phone", "voice-cleanup"]),

dict(key="karaoke-track", kind="k2", lang="es", path="/es/usos/hacer-pista-karaoke/",
     title="Hacer una pista de karaoke de cualquier canción en el móvil",
     desc="Cómo hacer una pista de karaoke quitando la voz de una canción en tu Android con IA: separar Vocals e Instrumental, dejar una voz guía y exportar el resultado.",
     h1="Hacer una pista de karaoke",
     intro="Para cantar, ensayar o practicar con tu instrumento, nada como una versión sin voz de tu canción favorita. Con la separación por IA puedes crearla en el móvil y decidir cuánta voz guía dejar.",
     img="music",
     body="""<h2>Dos formas de quitar la voz</h2>
<p>Hay dos técnicas muy distintas para hacer un karaoke a partir de una canción terminada:</p>
<ul>
<li><b>Cancelación del canal central:</b> resta un canal estéreo del otro para eliminar lo que está en el centro, donde suele estar la voz. Es rápida y funciona en el navegador, pero también quita el bajo y el bombo, y deja la reverberación de la voz.</li>
<li><b>Separación con IA:</b> un modelo reconoce cómo suena una voz y divide la canción en dos pistas, voz e instrumental, sin depender de la posición en el estéreo.</li>
</ul>
<p>SoundLayers usa la segunda: separa la canción en las capas <b>Vocals</b> e <b>Instrumental</b> con un modelo Spleeter de 2 pistas que funciona en tu móvil.</p>
<h2>Paso a paso</h2>
<ol>
<li>Importa la canción desde tus archivos, o un vídeo musical desde la galería.</li>
<li>Elige <b>Vocal Remover</b> para crear la pista tipo karaoke.</li>
<li>En <b>Sound Layers</b> verás Vocals ("Separated singing and voice") e Instrumental ("Everything except the vocals").</li>
<li>Para un karaoke puro, silencia Vocals. Si prefieres una voz guía, bájala a -12 o -18 dB.</li>
<li>Comprueba los estribillos y las notas largas, donde más se notan los restos.</li>
<li>Añade un fundido de salida si cortas la canción antes del final.</li>
<li>Exporta en M4A para cantar desde el móvil o en WAV si vas a usar la pista en otro programa.</li>
</ol>
<h2>Usos de una pista sin voz</h2>
<div class="table-scroll"><table>
<tr><th>Uso</th><th>Ajuste recomendado</th></tr>
<tr><td>Karaoke en casa</td><td>Vocals silenciada</td></tr>
<tr><td>Aprender a cantar una canción</td><td>Vocals baja como voz guía</td></tr>
<tr><td>Practicar guitarra o piano</td><td>Instrumental Focus para oír mejor la banda</td></tr>
<tr><td>Aprender la letra</td><td>Vocals en solo</td></tr>
</table></div>
<h2>Qué canciones funcionan mejor</h2>
<p>Las producciones de estudio con una voz principal clara suelen dar las mejores pistas. Las grabaciones en directo, las canciones con muchos coros o con la voz muy procesada y los archivos de baja calidad son más difíciles. Es normal oír algún resto de voz en el instrumental, sobre todo con mucha reverberación, o que los platos suenen algo apagados. Los resultados dependen de la mezcla.</p>
<h2>Consejos</h2>
<ul>
<li><b>Usa la mejor versión del archivo</b> que tengas; la compresión fuerte crea artefactos que la separación hace más audibles.</li>
<li><b>Si quedan restos en los agudos</b>, un filtro paso bajo suave en el instrumental los disimula.</li>
<li><b>Sube un poco el instrumental</b> si al quitar la voz la pista queda baja; el limitador evitará distorsión.</li>
<li><b>Respeta los derechos de autor:</b> usa las pistas para practicar en privado y no publiques música que no tienes derecho a usar.</li>
</ul>
<h2>¿Y sin instalar nada?</h2>
<p>Si solo quieres probar rápido con una canción estéreo, este sitio tiene un quitavoces gratis que funciona en el navegador con cancelación del canal central. Para una separación real en capas, con todo el procesamiento en el móvil y sin subir la canción, está la app. La separación de música a duración completa forma parte de Pro.</p>""",
     faq=[("¿Cómo quito la voz de una canción en el móvil?", "Importa la canción en la app, elige Vocal Remover y silencia la capa Vocals. Después exporta en M4A o WAV."),
          ("¿Por qué se oye algo de voz en el karaoke?", "La reverberación, los coros y las notas largas pueden dejar restos. Los resultados dependen de la mezcla original."),
          ("¿Puedo dejar la voz muy baja como guía?", "Sí. En lugar de silenciar Vocals, baja su ganancia a -12 o -18 dB.")],
     related=["music-separation", "m4a-vs-wav", "audio-effects"]),

dict(key="how-to-remove-background-noise", kind="k3", lang="es", path="/es/guias/quitar-ruido-de-fondo/",
     title="Cómo quitar el ruido de fondo de un audio: guía práctica",
     desc="Guía para quitar el ruido de fondo de un audio o vídeo: identificar el tipo de ruido, elegir la técnica adecuada y evitar que la voz suene artificial.",
     h1="Cómo quitar el ruido de fondo de un audio",
     intro="No todos los ruidos son iguales, y la técnica correcta depende de lo que suena detrás de la voz. Esta guía te ayuda a identificar el ruido, elegir la herramienta y evitar los errores típicos.",
     img="waveform",
     body="""<h2>Paso 1: identifica el tipo de ruido</h2>
<p>Antes de tocar nada, escucha la grabación con auriculares y pregúntate qué suena detrás de la voz. Cada tipo de ruido se trata de forma distinta:</p>
<div class="table-scroll"><table>
<tr><th>Tipo de ruido</th><th>Ejemplos</th><th>Dificultad</th></tr>
<tr><td>Constante</td><td>Ventilador, aire acondicionado, nevera, siseo</td><td>Baja</td></tr>
<tr><td>Zumbido</td><td>Zumbido eléctrico de 50 Hz y sus armónicos</td><td>Baja a media</td></tr>
<tr><td>Variable</td><td>Tráfico, lluvia, viento, gente paseando</td><td>Media</td></tr>
<tr><td>Reverberación</td><td>Eco de una habitación vacía</td><td>Media a alta</td></tr>
<tr><td>Voces y música</td><td>Conversaciones de fondo, música con letra</td><td>Alta</td></tr>
</table></div>
<h2>Paso 2: elige la técnica</h2>
<h3>Filtros</h3>
<p>Un filtro paso alto en torno a 80-120 Hz elimina retumbes, golpes y parte del viento sin afectar apenas a la voz. Es el primer paso casi siempre.</p>
<h3>Reducción de ruido clásica</h3>
<p>Los reductores tradicionales (DSP) estiman el ruido constante y lo restan. Funcionan bien con un ventilador o un siseo uniforme, pero con ruidos que cambian dejan artefactos: un sonido "acuoso" o metálico.</p>
<h3>Limpieza de voz con IA</h3>
<p>Un modelo entrenado reconoce la voz humana y la separa de todo lo demás, también de ruidos variables como el tráfico o la lluvia. Es la opción más eficaz para voz hablada, aunque las voces de fondo siguen siendo lo más difícil.</p>
<h3>Puerta de ruido</h3>
<p>Silencia el audio cuando baja de un umbral. Limpia las pausas, pero no hace nada mientras alguien habla. Úsala como complemento, no como solución principal.</p>
<h2>Paso 3: aplícalo sin pasarte</h2>
<p>El error más común es limpiar de más. Una voz sin nada de fondo, sobre todo en exteriores, suena artificial, y una reducción agresiva deja la voz metálica o entrecortada. Lo ideal es poder controlar cuánto ambiente queda. En SoundLayers, Voice Cleanup crea dos capas, <b>Enhanced Speech</b> y <b>Background Residual</b>, y tú decides con la ganancia cuánto fondo se mantiene.</p>
<h2>Un flujo de trabajo recomendado</h2>
<ol>
<li>Escucha e identifica el ruido; revisa marcadores como Detected Sounds si tu editor los ofrece.</li>
<li>Aplica la limpieza de voz con un preset acorde: Clean Voice, Outdoor Recording, Podcast Voice o Voice Focus.</li>
<li>Ajusta el nivel del fondo en lugar de eliminarlo por completo.</li>
<li>Añade paso alto y, si hace falta, una EQ suave.</li>
<li>Compara con el original (Before / After) a volumen parecido: lo más limpio no siempre es lo mejor.</li>
<li>Exporta en WAV si vas a seguir editando, en M4A si es la versión final para compartir.</li>
</ol>
<h2>Lo que ninguna herramienta puede hacer</h2>
<p>Si el ruido era mucho más fuerte que la voz, o si el micrófono se saturó, parte de la información se perdió al grabar. La limpieza mejorará la inteligibilidad, pero no puede inventar lo que no está. Los resultados dependen de la grabación, y la mejor reducción de ruido sigue siendo grabar cerca de la boca y en un lugar tranquilo.</p>""",
     faq=[("¿Cuál es la mejor forma de quitar el ruido de fondo de una voz?", "Para voz hablada, la limpieza con IA suele ser la más eficaz, complementada con un filtro paso alto. Con ruido constante, también funciona una reducción de ruido clásica."),
          ("¿Por qué mi voz suena metálica después de quitar el ruido?", "Suele ser señal de una reducción demasiado agresiva. Deja algo más de fondo o usa una herramienta que separe la voz en lugar de restar ruido."),
          ("¿Se puede quitar cualquier ruido?", "No siempre. Las voces de fondo y la música con letra son lo más difícil, y si el micrófono se saturó parte de la voz se perdió.")],
     related=["ai-voice-cleanup-vs-noise-reduction", "voice-cleanup", "record-better-audio-on-phone"]),

dict(key="m4a-vs-wav", kind="k3", lang="es", path="/es/guias/m4a-o-wav/",
     title="M4A o WAV: qué formato de audio elegir y cuándo",
     desc="M4A o WAV: diferencias de calidad y tamaño, cuándo usar cada formato para editar, compartir, pódcast o archivo, y por qué no conviene comprimir varias veces.",
     h1="M4A o WAV: qué formato elegir",
     intro="Al exportar un audio te toca elegir formato, y la decisión afecta a la calidad y al tamaño del archivo. La regla es sencilla: WAV mientras editas, M4A cuando compartes.",
     img="export",
     body="""<h2>Qué es cada formato</h2>
<p><b>WAV</b> guarda el audio sin compresión: cada muestra se almacena tal cual. No hay pérdida de calidad, pero los archivos son grandes, unos 10 MB por minuto en estéreo con calidad de CD (44,1 kHz, 16 bits) y algo más a 48 kHz.</p>
<p><b>M4A</b> es un contenedor que normalmente lleva audio AAC, un códec con pérdida muy eficiente. Elimina información que el oído percibe poco, y a cambio el archivo ocupa una fracción de lo que ocupa un WAV. Con una tasa de bits razonable, la diferencia en voz es difícil de oír.</p>
<h2>Comparativa rápida</h2>
<div class="table-scroll"><table>
<tr><th></th><th>WAV</th><th>M4A (AAC)</th></tr>
<tr><td>Compresión</td><td>Ninguna, sin pérdida</td><td>Con pérdida, eficiente</td></tr>
<tr><td>Tamaño</td><td>Grande</td><td>Pequeño</td></tr>
<tr><td>Ideal para</td><td>Editar, archivar, pasar a otro programa</td><td>Compartir, escuchar, publicar</td></tr>
<tr><td>Recomprimir</td><td>No pierde calidad</td><td>Cada nueva compresión añade pérdida</td></tr>
<tr><td>Compatibilidad</td><td>Universal en editores</td><td>Muy amplia en móviles y plataformas</td></tr>
</table></div>
<h2>La regla de oro: no comprimas dos veces</h2>
<p>Cada vez que un audio se codifica con un formato con pérdida, se pierde algo de información. Si abres un M4A, lo editas y lo vuelves a guardar como M4A, esa pérdida se acumula. Con una o dos rondas apenas se nota, pero tras varias aparecen artefactos: agudos borrosos, un sonido "acuoso". Por eso:</p>
<ol>
<li>Trabaja y guarda versiones intermedias en <b>WAV</b>.</li>
<li>Convierte a <b>M4A</b> una sola vez, al final, para compartir.</li>
</ol>
<h2>Qué elegir en cada caso</h2>
<ul>
<li><b>Vas a seguir editando en otro programa:</b> WAV.</li>
<li><b>Vas a transcribir una entrevista o reunión:</b> WAV si el espacio no es problema; M4A también funciona bien para voz.</li>
<li><b>Nota de voz o audio para enviar:</b> M4A.</li>
<li><b>Episodio de pódcast final:</b> M4A, o el formato que pida tu plataforma.</li>
<li><b>Pista de karaoke para cantar en el móvil:</b> M4A.</li>
<li><b>Archivo de grabaciones importantes:</b> WAV.</li>
<li><b>Vídeo:</b> el audio va dentro del vídeo; lo importante es no recodificar la imagen.</li>
</ul>
<h2>Exportar desde SoundLayers</h2>
<p>En SoundLayers, el botón <b>Export</b> ofrece M4A o WAV sin pérdida, además de vídeo con el sonido editado, en el que la imagen se conserva sin recodificar. Cada exportación se comprueba después de escribirse y aparece la confirmación <b>Export Ready</b>. La exportación en M4A está incluida en la versión gratuita; WAV y vídeo forman parte de Pro.</p>
<h2>¿Y la frecuencia de muestreo?</h2>
<p>Además del formato, el audio tiene una frecuencia de muestreo, normalmente 44,1 o 48 kHz. Para voz y vídeo, 48 kHz es el estándar habitual. Lo importante es no cambiarla sin necesidad entre pasos: cada conversión es otra oportunidad de introducir pequeños defectos. Mantén la misma frecuencia desde la grabación hasta la exportación final.</p>
<h2>Un apunte sobre la calidad de origen</h2>
<p>Exportar en WAV no mejora una grabación que ya era de baja calidad: si el original es un M4A muy comprimido, el WAV simplemente conservará esos defectos sin añadir más. Lo que sí garantiza es que tu edición no empeore las cosas antes de la versión final.</p>""",
     faq=[("¿Suena mejor un WAV que un M4A?", "Un WAV no tiene pérdida, pero con una tasa de bits razonable la diferencia en voz es difícil de oír. La ventaja del WAV está sobre todo en la edición."),
          ("¿Cuánto ocupa un minuto de WAV?", "Unos 10 MB por minuto en estéreo con calidad de CD; algo más a 48 kHz."),
          ("¿Puedo convertir un M4A a WAV para mejorar la calidad?", "No mejora la calidad, pero evita nuevas pérdidas si vas a seguir editando.")],
     related=["podcast-audio", "music-separation", "offline-audio-editor"]),

dict(key="record-better-audio-on-phone", kind="k3", lang="es", path="/es/guias/grabar-mejor-audio-con-el-movil/",
     title="Cómo grabar mejor audio con el móvil: consejos prácticos",
     desc="Cómo grabar mejor audio con el móvil: distancia al micrófono, dónde grabar, cómo evitar el viento y el eco, ajustes útiles y qué revisar antes de pulsar grabar.",
     h1="Cómo grabar mejor audio con el móvil",
     intro="La mejor limpieza de audio es la que no hace falta. Con unos pocos hábitos, el micrófono de tu móvil puede dar grabaciones mucho más limpias, y lo que quede será mucho más fácil de arreglar después.",
     img="waveform",
     body="""<h2>1. La distancia lo es todo</h2>
<p>La regla más importante: acerca el micrófono a la boca. Cada vez que duplicas la distancia, la voz llega con bastante menos nivel, mientras que el ruido de la sala sigue igual. A un palmo, la voz domina; a dos metros, compite con todo lo demás. Si solo puedes cambiar una cosa, cambia esta.</p>
<h2>2. Encuentra el micrófono</h2>
<p>La mayoría de móviles tienen varios micrófonos, y el principal suele estar en el borde inferior, junto al conector. Al grabar voz, apunta ese borde hacia quien habla y no lo tapes con los dedos ni con la funda.</p>
<h2>3. Elige bien el lugar</h2>
<ul>
<li><b>Habitaciones con muebles</b> antes que salas vacías: sofás, cortinas, alfombras y estanterías reducen el eco.</li>
<li><b>Un armario lleno de ropa</b> es un estudio de locución improvisado sorprendentemente bueno.</li>
<li><b>Lejos de ruidos constantes:</b> nevera, aire acondicionado, ventiladores, ventanas a la calle.</li>
<li><b>En exteriores</b>, busca refugio del viento detrás de una pared o en un portal.</li>
</ul>
<h2>4. Contra el viento</h2>
<p>Colócate de espaldas al viento y protege el micrófono con el cuerpo. Un trozo de espuma o tela porosa sobre el micro ayuda; nunca lo tapes con algo hermético. Si grabas mucho en exteriores, un micrófono externo con antiviento de pelo es la mejor inversión.</p>
<h2>5. Antes de pulsar grabar</h2>
<ol class="checks">
<li><b>Modo no molestar</b> para evitar notificaciones e interrupciones.</li>
<li><b>Espacio libre suficiente</b>, sobre todo si grabas vídeo.</li>
<li><b>Batería cargada</b> para grabaciones largas.</li>
<li><b>Prueba de 10 segundos</b> escuchada con auriculares.</li>
<li><b>Graba unos segundos de silencio</b> al principio: muestran cuánto ruido hay.</li>
<li><b>Móvil apoyado y quieto:</b> el roce de las manos se graba muy fuerte.</li>
</ol>
<h2>6. Nivel: ni muy bajo ni saturado</h2>
<p>Si hablas pegado al micro y gritas, la señal se satura y se distorsiona, y eso no tiene arreglo. Si estás muy lejos, el nivel queda bajo y al subirlo sube también el ruido. Lo ideal es una voz con fuerza pero sin picos que lleguen al máximo.</p>
<h2>7. Situaciones concretas</h2>
<div class="table-scroll"><table>
<tr><th>Situación</th><th>Consejo clave</th></tr>
<tr><td>Entrevista</td><td>Micrófono hacia el invitado, a 20-40 cm</td></tr>
<tr><td>Reunión</td><td>Móvil en el centro, sobre un cuaderno</td></tr>
<tr><td>Vlog</td><td>Habla hacia el micro, no solo hacia el objetivo</td></tr>
<tr><td>Clase</td><td>Siéntate cerca y pide permiso</td></tr>
<tr><td>Nota de voz</td><td>A un palmo de la boca, en una habitación tranquila</td></tr>
</table></div>
<h2>8. Y después, limpia con criterio</h2>
<p>Aunque grabes bien, casi siempre queda algo de ruido. Una app como SoundLayers puede separar la voz del fondo en capas y dejarte decidir cuánto ambiente conservar, todo en el móvil y sin conexión. Pero recuerda que la limpieza funciona mucho mejor sobre una buena toma: los resultados dependen de la grabación, y ninguna herramienta recupera una voz saturada o perdida bajo el ruido.</p>
<p>Si grabas a otras personas, avísales y pide su consentimiento antes de empezar.</p>""",
     faq=[("¿A qué distancia del móvil debo hablar?", "Para voz, a un palmo de la boca suele ser ideal. Más cerca puedes saturar; más lejos, el ruido gana peso."),
          ("¿Dónde está el micrófono del móvil?", "En la mayoría de móviles el principal está en el borde inferior. Apúntalo hacia quien habla y no lo tapes."),
          ("¿Cómo evito el eco al grabar en casa?", "Graba en una habitación con muebles, cortinas o alfombras. Un armario con ropa funciona muy bien para voz.")],
     related=["wind-noise", "how-to-remove-background-noise", "interview-recording"]),

dict(key="ai-voice-cleanup-vs-noise-reduction", kind="k3", lang="es", path="/es/guias/limpieza-ia-vs-reduccion-de-ruido/",
     title="Limpieza de voz con IA o reducción de ruido: diferencias",
     desc="Limpieza de voz con IA frente a reducción de ruido clásica: cómo funciona cada una, qué ruidos resuelve mejor, sus artefactos típicos y cuándo usar cada una.",
     h1="Limpieza de voz con IA frente a reducción de ruido",
     intro="Las dos prometen quitar el ruido, pero funcionan de forma muy distinta. Entender la diferencia te ayuda a elegir la herramienta adecuada para cada grabación.",
     img="voice-cleanup",
     body="""<h2>Reducción de ruido clásica (DSP)</h2>
<p>La reducción de ruido tradicional se basa en procesado de señal. El método más habitual analiza el espectro del audio, estima cómo es el ruido de fondo (idealmente en un tramo donde nadie habla) y lo resta de toda la grabación, frecuencia a frecuencia.</p>
<p>Funciona bien cuando el ruido es <b>constante y predecible</b>: un ventilador, el siseo de un micrófono, el zumbido de un aparato. Sus límites aparecen cuando el ruido cambia: tráfico, lluvia, viento o gente hablando. Como no sabe qué es una voz, si se ajusta fuerte deja artefactos característicos, el llamado sonido "acuoso" o de "ruido musical", y la voz puede sonar hueca.</p>
<h2>Limpieza de voz con IA</h2>
<p>La limpieza con IA usa una red neuronal entrenada con muchísimos ejemplos de voz y de ruido. En lugar de restar un ruido estimado, el modelo ha aprendido cómo suena una voz humana y la separa de todo lo demás, momento a momento. Por eso puede tratar también ruidos variables que cambian cada segundo.</p>
<p>Sus límites son otros: las voces de fondo y la música con letra se parecen a lo que el modelo tiene que conservar, y con ruido muy fuerte la voz separada puede perder naturalidad.</p>
<h2>Comparativa</h2>
<div class="table-scroll"><table>
<tr><th>Ruido</th><th>Reducción clásica</th><th>Limpieza con IA</th></tr>
<tr><td>Ventilador, siseo constante</td><td>Bien</td><td>Bien</td></tr>
<tr><td>Zumbido eléctrico</td><td>Bien con filtros específicos</td><td>Bien</td></tr>
<tr><td>Tráfico, lluvia</td><td>Limitada, deja artefactos</td><td>Muy adecuada</td></tr>
<tr><td>Viento</td><td>Limitada</td><td>Buena si no hay saturación</td></tr>
<tr><td>Eco de sala</td><td>Poco eficaz</td><td>Reduce en buena medida</td></tr>
<tr><td>Voces de fondo</td><td>No</td><td>Difícil, resultado variable</td></tr>
<tr><td>Música e instrumentos</td><td>No aplica</td><td>Requiere separación de música</td></tr>
</table></div>
<h2>Separar frente a filtrar</h2>
<p>Hay una diferencia práctica más: muchas herramientas, sean clásicas o con IA, solo entregan el resultado filtrado. Si te pasaste, toca volver a empezar. Un enfoque por capas guarda también lo que se quitó. En SoundLayers, Voice Cleanup crea <b>Enhanced Speech</b> con la voz limpia y <b>Background Residual</b> con todo lo que el modelo eliminó, y tú decides cuánto fondo mezclar. El modelo es de banda completa a 48 kHz, y para móviles más modestos existe un modo rápido basado en GTCRN que trabaja con la banda de voz hasta 8 kHz.</p>
<h2>¿Cuál usar?</h2>
<ul>
<li><b>Ruido constante y suave:</b> cualquiera de las dos; la clásica es ligera y suficiente.</li>
<li><b>Ruido variable en exteriores:</b> limpieza con IA.</li>
<li><b>Voz para pódcast o vídeo:</b> IA, con un poco de fondo para que suene natural.</li>
<li><b>Grabación de música:</b> ninguna de las dos; necesitas separación de música.</li>
</ul>
<p>Ambas se complementan con un filtro paso alto y, si hace falta, una puerta de ruido suave. En la app, la reducción de ruido DSP está en la versión gratuita y los presets de IA se pueden probar en los primeros 30 segundos. Sea cual sea la técnica, los resultados dependen de la grabación.</p>""",
     faq=[("¿Es siempre mejor la limpieza con IA?", "Para voz con ruido variable suele ser más eficaz. Con un ruido constante y suave, una reducción clásica puede bastar."),
          ("¿Por qué la reducción de ruido deja un sonido acuoso?", "Al restar un ruido estimado que en realidad cambia, quedan restos que suenan como burbujas o ruido musical, sobre todo con ajustes fuertes."),
          ("¿Puede la IA quitar las voces de fondo?", "Es lo más difícil, porque se parecen a la voz que quiere conservar. Puede reducirlas, pero los resultados son variables.")],
     related=["how-to-remove-background-noise", "voice-cleanup", "audio-effects"]),

dict(key="on-device-audio-privacy", kind="k3", lang="es", path="/es/guias/privacidad-del-audio/",
     title="Privacidad del audio: editar grabaciones sin subirlas",
     desc="Por qué importa la privacidad al editar audio: qué pasa al subir grabaciones a la nube y cómo editar con IA en el propio móvil, sin cuenta ni conexión.",
     h1="Privacidad al editar audio",
     intro="Una grabación puede contener voces, nombres, conversaciones privadas y datos de terceros. Antes de pasarla por un editor con IA, conviene saber dónde se procesa.",
     img="presets",
     body="""<h2>Lo que contiene una grabación</h2>
<p>Una nota de voz o una reunión grabada no es solo sonido. Puede incluir tu voz y la de otras personas, nombres, cifras de una empresa, datos de salud en una consulta, conversaciones familiares o información de una fuente periodística. Además, la voz en sí es un dato personal: identifica a quien habla.</p>
<h2>Procesar en la nube</h2>
<p>Muchas herramientas de audio con IA funcionan así: subes el archivo, un servidor lo procesa y te devuelve el resultado. Puede ser cómodo, pero implica preguntas que conviene hacerse:</p>
<ul>
<li>¿Dónde se almacena el archivo y durante cuánto tiempo?</li>
<li>¿Se usa para entrenar modelos?</li>
<li>¿Quién puede acceder a él?</li>
<li>¿Necesito una cuenta que asocie las grabaciones a mi identidad?</li>
</ul>
<p>Las respuestas dependen de cada servicio y de su política de privacidad. Lo importante es que, en cuanto el archivo sale de tu dispositivo, dependes de terceros.</p>
<h2>Procesar en el dispositivo</h2>
<p>La alternativa es que la IA se ejecute en tu propio móvil. Los modelos vienen dentro de la app y el cálculo lo hace el procesador del teléfono. La grabación no viaja a ningún sitio. Así funciona SoundLayers: limpia y separa el sonido con IA que se ejecuta por completo en el dispositivo. No se sube nada, no hay cuenta, la app no recopila datos y todas las herramientas funcionan sin conexión.</p>
<div class="table-scroll"><table>
<tr><th></th><th>En la nube</th><th>En el dispositivo</th></tr>
<tr><td>El archivo sale del móvil</td><td>Sí</td><td>No</td></tr>
<tr><td>Necesita internet</td><td>Sí</td><td>No</td></tr>
<tr><td>Suele requerir cuenta</td><td>A menudo</td><td>No</td></tr>
<tr><td>Potencia de cálculo</td><td>La del servidor</td><td>La de tu móvil</td></tr>
</table></div>
<h2>El precio de procesar en local</h2>
<p>Procesar en el móvil también tiene contrapartidas. El tiempo depende de la potencia de tu teléfono y de la duración de la grabación, y la IA usa bastante batería. Por eso las apps que trabajan en local suelen ofrecer modos más ligeros; en SoundLayers, la hoja de cada preset muestra un tiempo estimado medido para tu móvil y existe un modo rápido para dispositivos más modestos.</p>
<h2>Buenas prácticas de privacidad</h2>
<ol class="checks">
<li><b>Pide consentimiento</b> antes de grabar a otras personas, y explica para qué usarás la grabación.</li>
<li><b>Edita en local</b> las grabaciones sensibles: reuniones internas, entrevistas con fuentes, consultas.</li>
<li><b>Comparte solo lo necesario:</b> recorta y exporta únicamente el fragmento que vas a usar.</li>
<li><b>Revisa las capas antes de publicar:</b> un fondo puede contener conversaciones ajenas que no quieres difundir.</li>
<li><b>Guarda copias con cuidado:</b> sin nube, tus archivos están en tu móvil; haz copias seguras de lo importante.</li>
<li><b>Borra lo que ya no necesites.</b></li>
</ol>
<h2>Privacidad no es permiso</h2>
<p>Editar en local protege tus grabaciones, pero no cambia las reglas: procesa solo audio que tengas derecho a usar y respeta a las personas que aparecen en él, sobre todo si vas a publicarlo.</p>""",
     faq=[("¿SoundLayers sube mis grabaciones?", "No. Todo el procesamiento se hace en tu móvil, no hay cuenta y la app no recopila datos."),
          ("¿Necesito internet para editar?", "No. Todas las herramientas funcionan sin conexión."),
          ("¿Editar en local significa que puedo grabar a cualquiera?", "No. La privacidad técnica no sustituye al consentimiento: pide permiso a las personas que grabas y usa solo audio que tengas derecho a usar.")],
     related=["offline-audio-editor", "meeting-recording", "interview-recording"]),
]
