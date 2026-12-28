"""Páginas por tema (solo español e inglés). Las arma build.py.

Reglas para tocar estos textos:
- Cada página dice algo propio: si un párrafo sirve igual en dos páginas, sobra en una.
- Nada de precios, plazos, certificados ni cifras que el estudio no haya confirmado.
- Las reseñas van copiadas tal cual están en Google, sin corregirlas ni traducirlas.
- Un enlace a otra página se escribe [texto](page:clave), con la clave de PAGES.

Bloques: ("text", título, [párrafos o listas]), ("gallery", título, bajada, [fotos]),
("steps", título, [pasos]), ("facts", título), ("reviews", título[, "viaje"]), ("faq", título, [(pregunta, respuesta)]).
"""

PAGE_LANGS = ["es", "en"]

PAGES = {
    "fineline": {
        "hero": "estrellas-columna.webp",
        "es": {
            "slug": "fine-line",
            "nav": "Fine line",
            "card": "Trazos finos para frases, símbolos, flores y diseños de pura línea.",
            "title": "Tatuajes fine line en Buenos Aires | EDS Tattoo Studio",
            "desc": "Tatuajes fine line en Microcentro, Buenos Aires: frases, flores, símbolos y diseños grandes de línea fina. Mirá trabajos del estudio y contanos tu idea.",
            "kicker": "Línea fina",
            "h1": "Tatuajes fine line en Buenos Aires",
            "lead": "Líneas finas y precisas para frases, símbolos, flores y dibujos con mucho detalle. Es una de nuestras dos especialidades.",
            "blocks": [
                ("gallery", "Trabajos de línea", "De un corazón hecho de un solo trazo a una pieza grande en la espalda.",
                 ["alas-espada.webp", "sello-sol.webp", "mariposa-estrellas.webp", "dragon-linea.webp", "corazon-linea.webp", "sol-omoplato.webp"]),
                ("text", "Qué es el fine line", [
                    "Es un tatuaje de trazos delgados, con poca sombra o ninguna. El dibujo se sostiene con la línea, y su calidad se nota de cerca, en la continuidad y la precisión de cada trazo. En la foto de arriba, el círculo te muestra uno ampliado."]),
                ("text", "Qué diseños le quedan bien", [
                    ["Frases, nombres y fechas, en letra manuscrita o de imprenta.",
                     "Flores, ramas, mariposas y animales.",
                     "Símbolos y objetos chicos, como una estampilla o un sol.",
                     "Composiciones largas que siguen la columna, el brazo o las costillas."]]),
                ("text", "El tamaño importa", [
                    "En un diseño muy chico los detalles quedan casi pegados, y una frase larga necesita más lugar que una palabra. Por eso el formulario te pide la medida. Si todavía no la sabés, marcá esa opción y la vemos juntos por WhatsApp.",
                    "Si lo que buscás es un retrato o una figura con volumen, mirá la página de [realismo black and gray](page:blackgrey)."]),
                ("faq", "Preguntas sobre fine line", [
                    ("¿Puedo llevar un dibujo o una foto de referencia?", "Sí. Contanos la idea en el formulario y mandá la imagen por WhatsApp en la misma conversación."),
                    ("¿Se puede sumar color?", "Sí. El dragón de esta página es de línea negra con nubes en rojo."),
                    ("¿De qué depende el precio?", "Del tamaño, del detalle y de la zona del cuerpo. Con tu idea y la medida te respondemos por WhatsApp.")]),
            ],
        },
        "en": {
            "slug": "fine-line-tattoo",
            "nav": "Fine line",
            "card": "Thin, precise lines for script, symbols, flowers and pure linework.",
            "title": "Fine line tattoos in Buenos Aires | EDS Tattoo Studio",
            "desc": "Fine line tattoos in downtown Buenos Aires: script, flowers, symbols and larger linework pieces. See work done at the studio and tell us your idea.",
            "kicker": "Fine line",
            "h1": "Fine line tattoos in Buenos Aires",
            "lead": "Thin, precise lines for script, symbols, flowers and detailed drawings. It's one of the two styles we specialize in.",
            "blocks": [
                ("gallery", "Linework from the studio", "From a heart drawn in a single stroke to a large piece on the back.",
                 ["alas-espada.webp", "sello-sol.webp", "mariposa-estrellas.webp", "dragon-linea.webp", "corazon-linea.webp", "sol-omoplato.webp"]),
                ("text", "What fine line means", [
                    "A fine line tattoo is built from thin strokes with little or no shading. The line carries the whole design, and you can see its quality up close, in how steady and precise each stroke is. The circle in the photo above magnifies one for you."]),
                ("text", "Designs that suit it", [
                    ["Words, names and dates, in handwriting or type.",
                     "Flowers, branches, butterflies and animals.",
                     "Small symbols and objects, like a postage stamp or a sun.",
                     "Long compositions that follow the spine, the arm or the ribs."]]),
                ("text", "Size matters", [
                    "In a very small design the details sit almost on top of each other, and a long sentence needs more room than a single word. That's why the form asks for the size. If you don't know it yet, choose that option and we'll work it out with you on WhatsApp.",
                    "If you're after a portrait or a figure with depth, see our [black and grey realism](page:blackgrey) page."]),
                ("faq", "Questions about fine line", [
                    ("Can I bring a drawing or a reference photo?", "Yes. Describe the idea in the form and send the image on WhatsApp in the same chat."),
                    ("Can you add color?", "Yes. The dragon on this page is black linework with red clouds."),
                    ("What does the price depend on?", "The size, the amount of detail and the area of the body. Send us your idea and the size and we'll reply on WhatsApp.")]),
            ],
        },
    },
    "blackgrey": {
        "hero": "retrato-realismo.webp",
        "es": {
            "slug": "realismo-black-and-gray",
            "nav": "Realismo black and gray",
            "card": "Retratos, máscaras y escenas en negro y gris, con volumen.",
            "title": "Realismo black and gray en Buenos Aires | EDS Tattoo Studio",
            "desc": "Tatuajes de realismo black and gray en Microcentro, Buenos Aires: retratos, figuras y escenas en negro y gris. Qué foto llevar y cuánto espacio necesita.",
            "kicker": "Negro y gris",
            "h1": "Realismo black and gray en Buenos Aires",
            "lead": "Retratos, figuras y escenas en negro y gris, con la luz y el volumen de una foto.",
            "blocks": [
                ("gallery", "Trabajos en negro y gris", "Un ídolo del fútbol, una máscara japonesa, una caída de Ícaro: temas distintos, la misma forma de construir la luz.",
                 ["samurai-realismo.webp", "maradona-realismo.webp", "icaro-espalda.webp", "vitruvio-espalda.webp", "jinete-antebrazo.webp", "mariposa-monarca.webp"]),
                ("text", "Cómo se logra el gris", [
                    "Se trabaja con tinta negra en distintas diluciones: más cargada en las sombras, muy suave en los medios tonos. Las partes claras quedan casi sin tinta y ahí la luz la pone tu piel. Con esa diferencia se arma el volumen de una cara, una tela o una armadura sin usar colores."]),
                ("text", "Qué foto sirve para un retrato", [
                    "Una buena referencia nos ayuda a conservar la expresión y los detalles cuando adaptamos el retrato a tu piel. Buscá una foto así:",
                    ["La cara nítida y grande, no recortada de una foto grupal.",
                     "Luz desde un costado, que marque sombras.",
                     "El archivo original y no una captura de pantalla, que pierde detalle.",
                     "Si tenés varias, mandalas todas: una puede tener mejor expresión y otra mejor luz."]]),
                ("text", "Dónde conviene hacerlo", [
                    "El realismo necesita superficie. En una cara de pocos centímetros, los ojos y la boca quedan en milímetros. El antebrazo, el brazo, la pierna y la espalda dan lugar para que cada parte se lea.",
                    "Para algo chico y liviano suele ir mejor el [fine line](page:fineline)."]),
                ("faq", "Preguntas sobre realismo", [
                    ("¿Pueden unir varias imágenes en un diseño?", "Sí. La espalda de esta página junta las manos, un ojo, la figura de Ícaro y dos frases en una sola composición."),
                    ("¿Se termina en una sesión?", "Depende del tamaño y del detalle. Te lo decimos cuando vemos tu idea y la medida."),
                    ("¿También hacen tatuajes a color?", "Sí, y hay ejemplos en la página de [el estudio](page:estudio).")]),
            ],
        },
        "en": {
            "slug": "black-and-grey-tattoo",
            "nav": "Black and grey realism",
            "card": "Portraits, masks and scenes in black and grey, with real depth.",
            "title": "Black and grey realism tattoos in Buenos Aires | EDS Tattoo Studio",
            "desc": "Black and grey realism tattoos in downtown Buenos Aires: portraits, figures and scenes. Which photo to bring and how much space the piece needs.",
            "kicker": "Black and grey",
            "h1": "Black and grey realism tattoos in Buenos Aires",
            "lead": "Portraits, figures and scenes in black and grey, with the light and depth of a photograph.",
            "blocks": [
                ("gallery", "Black and grey work", "A football legend, a Japanese mask, the fall of Icarus. The subjects change, the way the light is built doesn't.",
                 ["samurai-realismo.webp", "maradona-realismo.webp", "icaro-espalda.webp", "vitruvio-espalda.webp", "jinete-antebrazo.webp", "mariposa-monarca.webp"]),
                ("text", "Where the grey comes from", [
                    "The artist works with black ink at different dilutions, dense in the shadows and very soft in the midtones. The brightest areas get almost no ink, and your skin provides the light. That contrast is what gives a face, a piece of cloth or a suit of armor its volume without any color."]),
                ("text", "The right photo for a portrait", [
                    "A clear reference helps us keep the expression and the details as we adapt the portrait to your skin. Look for a photo like this:",
                    ["A sharp, large face, not one cropped from a group shot.",
                     "Light from one side, so there are real shadows.",
                     "The original file. A screenshot loses detail.",
                     "If you have several, send them all. One may have the better expression and another the better light."]]),
                ("text", "Where to place it", [
                    "Realism needs surface. On a face only a few centimeters tall, the eyes and mouth end up millimeters wide. The forearm, upper arm, leg and back leave enough room for every part to read.",
                    "For something small and light, [fine line](page:fineline) is usually the better fit."]),
                ("faq", "Questions about realism", [
                    ("Can you combine several images into one design?", "Yes. The back piece on this page brings together a pair of hands, an eye, the figure of Icarus and two phrases."),
                    ("Can it be done in one session?", "It depends on the size and the detail. We'll tell you once we've seen your idea and the size."),
                    ("Do you do color too?", "Yes, there are color pieces on [the studio](page:estudio) page.")]),
            ],
        },
    },
    "viaje": {
        "hero": "sol-mano.webp",
        "es": {
            "slug": "tatuarse-de-viaje",
            "nav": "Tatuarte de viaje",
            "card": "Si estás de visita: cómo coordinar el turno con tus fechas.",
            "title": "Tatuarte de viaje en Buenos Aires | EDS Tattoo Studio",
            "desc": "¿Estás de visita en Buenos Aires y querés tatuarte? Estudio privado en Microcentro, abierto todos los días. Atendemos en español, inglés y portugués.",
            "kicker": "Tatuarte de viaje",
            "h1": "¿De visita en Buenos Aires? Coordiná tu tatuaje",
            "lead": "Escribinos antes de viajar o cuando ya estés acá. Con tu idea y tus fechas coordinamos el turno por WhatsApp, según disponibilidad.",
            "blocks": [
                ("steps", "Cómo coordinarlo con tu viaje", [
                    "Mandanos la idea y la medida, desde cualquier país",
                    "Decinos qué días vas a estar en la ciudad",
                    "Acordamos día y hora por WhatsApp"]),
                ("text", "Elegí bien el día", [
                    "Mientras cicatriza, un tatuaje no debería ir a la pileta, al mar ni al sol directo. Si después de Buenos Aires seguís a la playa, a las cataratas o tenés un vuelo largo, contanos el recorrido y lo tenemos en cuenta para el turno.",
                    "Las indicaciones de cuidado te las damos en el estudio, para que las lleves con vos."]),
                ("text", "Cerca de lo que vas a recorrer", [
                    "Estamos en San Martín 569, en el Microcentro. La peatonal Florida es la calle de al lado, y las Galerías Pacífico, el Obelisco y la Plaza de Mayo quedan cerca para ir caminando.",
                    "Abrimos todos los días de 10:00 a 20:30, también sábados y domingos. Si venís en un feriado, confirmá el horario por WhatsApp."]),
                ("gallery", "Un recuerdo que se queda", "El Sol de Mayo, un jinete, unas golondrinas. También puede ser una idea tuya que no tenga nada que ver con el viaje.",
                 ["sello-sol.webp", "golondrinas-brazo.webp", "maradona-realismo.webp", "jinete-antebrazo.webp", "sol-omoplato.webp", "mariposa-estrellas.webp"]),
                ("reviews", "Lo que escribió alguien que vino de visita", "viaje"),
                ("faq", "Preguntas de quienes viajan", [
                    ("¿En qué idiomas atienden?", "En español, inglés y portugués."),
                    ("¿Puedo pasar sin turno?", "Es un estudio privado y trabajamos con turno. Escribinos por WhatsApp antes de venir."),
                    ("¿Puedo escribir con un número de otro país?", "Sí. En el formulario poné tu WhatsApp con el código de país, por ejemplo +1, +55 o +44."),
                    ("¿Qué estilos hacen?", "Nos especializamos en [fine line](page:fineline) y [realismo black and gray](page:blackgrey).")]),
            ],
        },
        "en": {
            "slug": "tattoo-while-traveling",
            "nav": "Visiting Buenos Aires",
            "card": "Here on a trip? Plan your tattoo around your travel dates.",
            "title": "Get a tattoo while visiting Buenos Aires | EDS Tattoo Studio",
            "desc": "Visiting Buenos Aires and want a tattoo? Private, English-speaking studio in the city center, open every day. Send us your idea and your travel dates.",
            "kicker": "Visiting Buenos Aires",
            "h1": "Get a tattoo while visiting Buenos Aires",
            "lead": "Message us before your trip or once you're here. We speak English, and we'll schedule your appointment on WhatsApp around your dates, subject to availability.",
            "blocks": [
                ("steps", "Fitting it into your trip", [
                    "Send us your idea and the size, from any country",
                    "Tell us which days you'll be in the city",
                    "We agree on a day and time on WhatsApp"]),
                ("text", "Pick the right day", [
                    "While it heals, a tattoo should stay out of pools, the sea and direct sun. If you're heading to the beach, to Iguazú or onto a long flight after Buenos Aires, tell us your route and we'll keep it in mind when we schedule your appointment.",
                    "We'll give you the aftercare instructions at the studio, so you can take them with you."]),
                ("text", "Close to where you'll be anyway", [
                    "We're at San Martín 569, in the downtown area locals call Microcentro. Florida Street, the pedestrian shopping street, is the next street over, and Galerías Pacífico, the Obelisco and Plaza de Mayo are all within walking distance.",
                    "We're open every day from 10 am to 8:30 pm, weekends included. If you're coming on a public holiday, check the hours with us on WhatsApp."]),
                ("gallery", "A souvenir you keep", "The sun from the Argentine flag, a horse rider, a pair of swallows. Or an idea of yours that has nothing to do with the trip.",
                 ["sello-sol.webp", "golondrinas-brazo.webp", "maradona-realismo.webp", "jinete-antebrazo.webp", "sol-omoplato.webp", "mariposa-estrellas.webp"]),
                ("reviews", "What a visitor wrote on Google", "viaje"),
                ("faq", "Questions from travelers", [
                    ("Do you speak English?", "Yes. We also speak Spanish and Portuguese."),
                    ("Can I walk in?", "We're a private studio and work by appointment. Message us on WhatsApp before you come."),
                    ("Can I contact you from an international WhatsApp number?", "Yes. In the form, enter your WhatsApp number with its country code, for example +1, +44 or +61."),
                    ("Which styles do you do?", "We specialize in [fine line](page:fineline) and [black and grey realism](page:blackgrey).")]),
            ],
        },
    },
    "estudio": {
        "hero": "sello-proceso.webp",
        "es": {
            "slug": "estudio",
            "nav": "El estudio",
            "card": "Dónde estamos, horario, idiomas, y otros estilos que hacemos.",
            "title": "EDS Tattoo Studio en Microcentro | Ubicación y turnos",
            "desc": "EDS Tattoo Studio es un estudio privado de tatuajes en San Martín 569, Microcentro, Buenos Aires. Abierto todos los días de 10:00 a 20:30, con turno.",
            "kicker": "Estudio privado · Microcentro",
            "h1": "El estudio, en San Martín 569",
            "lead": "Es un estudio privado y trabajamos con turno, así que cuando llegás ya hablamos de tu idea. Nos especializamos en fine line y realismo, y también hacemos color y coberturas.",
            "blocks": [
                ("facts", "Datos del estudio"),
                ("gallery", "Más allá del negro y gris", "Color, letras y detalles en manos y dedos: otra parte de lo que se hace en el estudio.",
                 ["pensador-color.webp", "ramo-color.webp", "mariposa-violeta.webp", "ornamentos-dedos.webp", "nombre-rosa.webp", "nombres-cruz.webp"]),
                ("text", "Si querés tapar un tatuaje", [
                    "Mandanos por WhatsApp una foto del tatuaje actual, de frente y con buena luz, y contanos qué te gustaría en su lugar. Una cobertura depende mucho de lo que ya hay en la piel, y con la foto podemos decirte qué es posible."]),
                ("text", "Nuestras dos especialidades", [
                    "En [fine line](page:fineline) vas a ver el trazo de cerca y qué diseños le quedan bien. En [realismo black and gray](page:blackgrey) te contamos qué foto llevar para un retrato. Y si venís de otra ciudad u otro país, mirá [cómo tatuarte de viaje](page:viaje)."]),
                ("reviews", "Lo que escriben en Google"),
            ],
        },
        "en": {
            "slug": "studio",
            "nav": "The studio",
            "card": "Where we are, hours, languages, and the other styles we do.",
            "title": "EDS Tattoo Studio, Microcentro | Location & appointments",
            "desc": "EDS Tattoo Studio is a private tattoo studio at San Martín 569, downtown Buenos Aires. Open every day from 10 am to 8:30 pm, by appointment.",
            "kicker": "Private studio · Microcentro",
            "h1": "The studio, at San Martín 569",
            "lead": "We're a private studio and work by appointment, so by the time you arrive we've already talked through your idea. We specialize in fine line and realism, and we also do color and cover-ups.",
            "blocks": [
                ("facts", "Studio details"),
                ("gallery", "Beyond black and grey", "Color, lettering and small pieces on hands and fingers are part of what we do too.",
                 ["pensador-color.webp", "ramo-color.webp", "mariposa-violeta.webp", "ornamentos-dedos.webp", "nombre-rosa.webp", "nombres-cruz.webp"]),
                ("text", "Covering up an old tattoo", [
                    "Send us a photo of the tattoo on WhatsApp, taken straight on and in good light, and tell us what you'd like in its place. A cover-up depends heavily on what's already on your skin, and the photo lets us tell you what's possible."]),
                ("text", "The two styles we specialize in", [
                    "Our [fine line](page:fineline) page shows the line up close and the designs that suit it. The [black and grey realism](page:blackgrey) page explains which photo to bring for a portrait. Coming from abroad? Here's [how to plan a tattoo around your trip](page:viaje)."]),
                ("reviews", "What people write on Google"),
            ],
        },
    },
}

# Reseñas públicas de la ficha de Google, copiadas tal cual el 28/12/2026 (lang = idioma en que se escribieron).
REVIEWS_QUOTED = {
    "es": [{"text": "Super profecíonal, me encantó el tatuaje que me realizó, quedó como yo quería", "who": "Kamila Acosta Gutierrez", "lang": "es"},
           {"text": "Encantada con el resultado, fui con una idea y salí super satisfecha.", "who": "Deborah Arguinzoni", "lang": "es"}],
    "en": [{"text": "Was my first tattoo, and very sentimental one too. Really professional and friendly service, gave his honest opinion when I asked for it and made me feel really comfortable. Final product is EXACTLY what I wanted!", "who": "Luca Cioffi", "lang": "en"}],
}

# reseñas de gente que vino de visita, para la página de viaje ("[…]" marca que la original sigue)
REVIEWS_VIAJE = {
    "es": [{"text": "Encontramos a Eduardo por Google ya que queríamos a alguien cerca de donde nos estábamos quedando en Buenos Aires, nos guiamos por las reseñas y las fotos y la verdad que hicimos muy bien. Tuvo flexibilidad horaria, un ambiente lindo y tranquilo. Nos hicimos un tatuaje doble con mi amiga y ambas salimos muy contentas con el resultado. Súper recomendado! […]", "who": "Jennifer Pizarro", "lang": "es"}],
    "en": [{"text": "Eduardo is a great artist. Listens to what you want and recreates beautiful images. Has great English too which was very handy for us English speakers! He spends a lot of time perfecting his tattoos. Great experience.", "who": "April Dowdall", "lang": "en"}],
}

UI = {
    "es": {"home": "Inicio", "more.h2": "Conocé más", "more.sub": "Trabajos por estilo y lo que conviene saber antes de venir.",
           "facts": ["Dirección", "Horario", "WhatsApp", "Idiomas", "Instagram", "Facebook"], "facts.langs": "Español, inglés y portugués",
           "facts.by": "Con turno.", "reviews.src": "reseña en Google", "crumbs": "Ruta", "pages": "Páginas"},
    "en": {"home": "Home", "more.h2": "More about our work", "more.sub": "Pieces by style, and what's useful to know before you come.",
           "facts": ["Address", "Hours", "WhatsApp", "Languages", "Instagram", "Facebook"], "facts.langs": "English, Spanish and Portuguese",
           "facts.by": "By appointment.", "reviews.src": "review on Google", "crumbs": "Breadcrumb", "pages": "Pages"},
}
