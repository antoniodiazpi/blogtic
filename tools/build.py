"""Genera el sitio estático de la Bitácora de BlogTIC (Cloudflare Pages).

Uso: python3 tools/build.py   (desde la raíz del repositorio)
Escribe index.html, páginas de sección, blog, glosario, 404, sitemap.xml y styles.css.
"""
import html
import json
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://blogtic.pages.dev"
B = "https://blogtic.es"
TODAY = "2026-12-13"

PERSON_ID = "https://antoniodiaz.pro/#person"
TRAIL_ID = "https://trailseo.com/#organization"
BLOGTIC_ID = "https://blogtic.es/#organization"
SITE_ID = SITE + "/#website"

e = html.escape

NAV = [
    ("Guías", "/#guias"),
    ("Blog", "/blog/"),
    ("Visibilidad en IA", "/visibilidad-ia/"),
    ("Publicidad", "/publicidad/"),
    ("Red editorial", "/red-editorial/"),
    ("Sobre mí", "/sobre-mi/"),
]

# ---------------------------------------------------------------- entidades
BASE_GRAPH = [
    {"@type": ["Organization", "ProfessionalService"], "@id": TRAIL_ID, "name": "TrailSEO",
     "url": "https://trailseo.com/", "description": "Consultora SEO y de visibilidad en buscadores con IA (GEO). Editora de BlogTIC.",
     "subOrganization": {"@id": BLOGTIC_ID}},
    {"@type": "NewsMediaOrganization", "@id": BLOGTIC_ID, "name": "BlogTIC", "alternateName": ["blogtic.es", "Blog TIC"],
     "url": "https://blogtic.es/", "slogan": "Tecnología útil para pymes, contada con datos.",
     "description": "Medio digital sobre tecnología para pymes y autónomos. Proyecto editorial de TrailSEO.",
     "disambiguatingDescription": "Medio digital sobre tecnología para pymes editado por TrailSEO; no confundir con BlocTIC de la Universitat de Barcelona.",
     "inLanguage": "es-ES", "parentOrganization": {"@id": TRAIL_ID},
     "knowsAbout": ["Software de gestión para pymes", "Software de facturación", "Verifactu", "CRM",
                    {"@type": "Thing", "name": "Inteligencia artificial", "sameAs": "https://es.wikipedia.org/wiki/Inteligencia_artificial"},
                    "Automatización robótica de procesos", "LoRaWAN", "Ciberseguridad",
                    {"@type": "Thing", "name": "WordPress", "sameAs": "https://es.wikipedia.org/wiki/WordPress"}],
     "sameAs": ["https://github.com/antoniodiazpi/blogtic", SITE + "/"]},
    {"@type": "Person", "@id": PERSON_ID, "name": "Antonio Díaz", "url": "https://antoniodiaz.pro/",
     "jobTitle": "Editor de BlogTIC · Consultor SEO y GEO",
     "worksFor": {"@id": TRAIL_ID}, "affiliation": {"@id": BLOGTIC_ID},
     "knowsAbout": ["SEO", "Generative Engine Optimization", "Visibilidad en buscadores con IA", "Publicidad digital", "Medios digitales"],
     "sameAs": ["https://antoniodiaz.pro/", "https://github.com/antoniodiazpi"]},
    {"@type": "WebSite", "@id": SITE_ID, "url": SITE + "/", "name": "Bitácora de BlogTIC", "inLanguage": "es-ES",
     "publisher": {"@id": BLOGTIC_ID}, "author": {"@id": PERSON_ID}, "about": {"@id": BLOGTIC_ID}},
]

# ---------------------------------------------------------------- guías (mapa)
GUIDES = [
    ("facturacion", "🧾", "Facturación y Verifactu", "Elegir programa de facturación sin sorpresas y llegar a tiempo a Verifactu.", [
        ("Software de facturación gratis", "/software-empresas/software-facturacion-gratis/", "Los programas gratuitos para facturar y la letra pequeña de cada plan."),
        ("Mejores programas Verifactu", "/software-empresas/mejores-programas-verifactu/", "Software adaptado a Verifactu y qué mirar antes de contratarlo."),
        ("Verifactu 2027: guía para autónomos y pymes", "/software-empresas/verifactu-2027-guia-autonomos-pymes/", "Calendario, requisitos y pasos para cumplir."),
        ("Programas de facturación para autónomos", "/software-empresas/mejores-programas-facturacion-autonomos/", "Opciones pensadas para quien factura solo."),
        ("Holded vs FacturaDirecta", "/software-empresas/holded-vs-facturadirecta/", "Comparativa cara a cara de dos referentes.")]),
    ("gestion", "🏢", "Gestión y CRM para pymes", "Las piezas de software con las que funciona una pequeña empresa.", [
        ("Programas de gestión para pymes", "/software-empresas/programas-gestion-pymes/", "Cómo elegir el software de gestión de tu empresa."),
        ("CRM gratis para pequeñas empresas", "/software-empresas/crm-gratis-pequenas-empresas/", "Opciones gratuitas para ordenar clientes y ventas."),
        ("El stack mínimo de una pyme", "/software-empresas/software-necesita-pyme-stack-minimo/", "Las herramientas imprescindibles para empezar."),
        ("Checklist de hosting web para empresas", "/wordpress-web/hosting-web-empresa-checklist/", "Qué revisar antes de alojar la web de tu negocio.")]),
    ("ia", "🤖", "Inteligencia artificial aplicada", "IA que se puede usar el lunes por la mañana.", [
        ("Modelos de Claude: Haiku, Sonnet, Opus y Fable", "/inteligencia-artificial/modelos-claude-haiku-sonnet-opus-fable/", "Qué modelo usar en cada caso."),
        ("Claude vs ChatGPT", "/inteligencia-artificial/claude-vs-chatgpt-como-comparar-modelos-ia/", "Cómo comparar modelos de IA con criterio."),
        ("Respuestas claras de un modelo de lenguaje", "/inteligencia-artificial/como-pedir-a-un-modelo-de-lenguaje-respuestas-claras-tecnicas/", "Cómo pedirle a un LLM respuestas técnicas útiles."),
        ("Zapier con Claude", "/inteligencia-artificial/usar-zapier-con-claude-automatizar-flujos-trabajo/", "Automatizar flujos de trabajo sin programar.")]),
    ("automatizacion", "⚙️", "Automatización y RPA", "Quitarse de encima las tareas repetitivas.", [
        ("Herramientas de automatización de procesos (RPA)", "/automatizacion/herramientas-para-automatizacion-de-procesos-rpa/", "Cómo una pyme puede automatizar su trabajo administrativo."),
        ("Automatización con ChatGPT y Zapier", "/inteligencia-artificial/automatizacion-chatgpt-integracion-zapier/", "Integraciones prácticas paso a paso."),
        ("IA y automatización para pymes", "/ia-y-automatizacion-para-pymes/", "El hub de BlogTIC sobre automatización.")]),
    ("seguridad", "🛡️", "Ciberseguridad y WordPress", "Seguimiento semanal de amenazas y del CMS de la mayoría de pymes.", [
        ("Ciberseguridad para pymes", "/ciberseguridad-para-pymes/", "Lo esencial para proteger una pequeña empresa."),
        ("VPN para pymes", "/ciberseguridad/vpn-para-pymes-que-es-y-para-que-sirve/", "Qué es y para qué sirve una VPN en la empresa."),
        ("Phishing con códigos de dispositivo", "/seguridad/eviltokens-phishing-codigos-dispositivo/", "Cómo funciona EvilTokens."),
        ("WordPress para empresas", "/wordpress-para-empresas/", "Guías de WordPress pensadas para negocios.")]),
    ("tecnologias", "📡", "Tecnologías, IoT y datos", "Tecnología explicada desde cero.", [
        ("¿Qué es LoRaWAN?", "/tecnologias/que-es-lorawan/", "La red de largo alcance y bajo consumo para sensores IoT."),
        ("Peritaje informático", "/servicios/peritaje-informatico-un-rol-clave-en-la-recuperacion-de-datos/", "Su papel en la recuperación de datos."),
        ("Formación TIC", "/formacion/", "Cursos y recursos para aprender tecnología.")]),
]

# ---------------------------------------------------------------- red editorial
NETWORK = [
    ("BlogTIC", "https://blogtic.es/", "Medio", "Tecnología útil para pymes y autónomos: software, facturación, IA, ciberseguridad y WordPress. El proyecto al que sirve esta bitácora."),
    ("TrailSEO", "https://trailseo.com/", "Consultoría", "SEO y visibilidad en buscadores con IA. Editora de BlogTIC."),
    ("La Actualización", "https://laactualizacion.com/", "Medio", "Otro proyecto de la red editorial."),
    ("La Actualización en Substack", "https://laactualizacion.substack.com/", "Newsletter", "La edición en formato newsletter de La Actualización."),
    ("NexoPress", "https://nexopress.com/", "Medio", "Otro proyecto de la red editorial."),
    ("CódigoIA", "https://codigoia.com/", "Medio", "Otro proyecto de la red editorial."),
    ("AdSocial", "https://adsocial.es/", "Publicidad", "Publicidad y campañas para marcas."),
    ("Antonio Díaz", "https://antoniodiaz.pro/", "Personal", "Mi web personal."),
]

# ---------------------------------------------------------------- glosario
TERMS = [
    ("Verifactu", "Sistema de la Agencia Tributaria que fija cómo deben registrar las facturas los programas de facturación para garantizar que no se alteran.", "/software-empresas/verifactu-2027-guia-autonomos-pymes/"),
    ("Software homologado Verifactu", "Programa de facturación que declara cumplir los requisitos de Verifactu.", "/software-empresas/mejores-programas-verifactu/"),
    ("Facturación electrónica", "Emisión y recepción de facturas en formato digital estructurado.", "/software-empresas/software-facturacion-gratis/"),
    ("ERP / programa de gestión", "Software que reúne ventas, compras, inventario, contabilidad y facturación.", "/software-empresas/programas-gestion-pymes/"),
    ("CRM", "Herramienta para gestionar contactos, oportunidades de venta y seguimiento de clientes.", "/software-empresas/crm-gratis-pequenas-empresas/"),
    ("Stack tecnológico", "Conjunto de herramientas digitales con las que funciona una empresa.", "/software-empresas/software-necesita-pyme-stack-minimo/"),
    ("RPA", "Automatización robótica de procesos: software que repite tareas administrativas como lo haría una persona.", "/automatizacion/herramientas-para-automatizacion-de-procesos-rpa/"),
    ("LLM", "Modelo de lenguaje grande, la tecnología detrás de asistentes como Claude o ChatGPT.", "/inteligencia-artificial/modelos-claude-haiku-sonnet-opus-fable/"),
    ("Prompt", "Instrucción que se da a un modelo de IA; de cómo se escribe depende la calidad de la respuesta.", "/inteligencia-artificial/como-pedir-a-un-modelo-de-lenguaje-respuestas-claras-tecnicas/"),
    ("GEO", "Generative Engine Optimization: trabajo para que una marca aparezca y se cite en las respuestas de buscadores y asistentes con IA.", None),
    ("Zapier", "Plataforma no-code que conecta aplicaciones para automatizar flujos de trabajo.", "/inteligencia-artificial/usar-zapier-con-claude-automatizar-flujos-trabajo/"),
    ("MCP", "Model Context Protocol: estándar para que asistentes de IA usen herramientas y datos externos.", "/inteligencia-artificial/wordpress-servidor-mcp-trac-asistentes-ia/"),
    ("LoRaWAN", "Red inalámbrica de largo alcance y bajo consumo para conectar sensores IoT.", "/tecnologias/que-es-lorawan/"),
    ("VPN", "Red privada virtual que cifra la conexión entre un dispositivo y la red de la empresa.", "/ciberseguridad/vpn-para-pymes-que-es-y-para-que-sirve/"),
    ("Phishing", "Engaño que suplanta a una entidad de confianza para robar credenciales o datos.", "/seguridad/eviltokens-phishing-codigos-dispositivo/"),
    ("Hacking ético", "Pruebas de intrusión autorizadas para descubrir fallos antes que los atacantes.", "/ciberseguridad/adentrate-en-el-mundo-del-hacking-etico-con-un-curso-gratuito/"),
    ("CVE", "Identificador público de una vulnerabilidad de seguridad conocida.", "/seguridad/vulnerabilidad-critica-ghostscript-cve-2026-39919/"),
    ("Plugin must-use", "Plugin de WordPress que se carga siempre y no aparece en la lista normal; un escondite habitual de malware.", "/seguridad/malware-plugin-must-use-wordpress-wordfence/"),
    ("Gutenberg", "El editor de bloques de WordPress.", "/wordpress/gutenberg-24-1-disponible-novedades/"),
    ("Peritaje informático", "Análisis técnico de sistemas y datos con validez como prueba.", "/servicios/peritaje-informatico-un-rol-clave-en-la-recuperacion-de-datos/"),
    ("Hosting", "Servicio que aloja una web en servidores conectados a internet.", "/wordpress-web/hosting-web-empresa-checklist/"),
]

# ---------------------------------------------------------------- blog
def a(path, text):
    url = path if path.startswith("http") else B + path
    return f'<a href="{url}">{text}</a>'

POSTS = [
    {
        "slug": "verifactu-en-5-minutos",
        "tag": "Facturación",
        "title": "Verifactu en 5 minutos: lo que una pyme tiene que saber",
        "desc": "Qué es Verifactu, a quién afecta y por dónde empezar, en una lectura corta. Con enlaces a las guías completas de BlogTIC.",
        "body": f"""
<p>Si tienes una pyme o eres autónomo en España, <strong>Verifactu</strong> va a cambiar el programa con el que facturas. No hace falta convertirse en experto fiscal, pero sí entender tres ideas para no llegar tarde.</p>
<h2>1. No es un impuesto nuevo, es una forma de facturar</h2>
<p>Verifactu fija cómo deben registrar las facturas los programas de facturación para que no puedan alterarse después. La obligación recae sobre todo en el <em>software</em>: tu trabajo es usar uno que cumpla.</p>
<h2>2. El programa que uses tiene que estar adaptado</h2>
<p>La pregunta clave al elegir o renovar programa es sencilla: ¿declara cumplir Verifactu? En BlogTIC lo hemos ordenado en {a('/software-empresas/mejores-programas-verifactu/', 'la comparativa de los mejores programas Verifactu')}, con lo que conviene mirar antes de contratar.</p>
<h2>3. Hay calendario, y conviene adelantarse</h2>
<p>Los plazos dependen del tipo de contribuyente. La {a('/software-empresas/verifactu-2027-guia-autonomos-pymes/', 'guía de Verifactu 2027 para autónomos y pymes')} resume fechas, requisitos y pasos. Cambiar de programa con calma, sin la fecha encima, ahorra errores y migraciones a contrarreloj.</p>
<div class="callout"><strong>Si solo vas a leer una cosa</strong>Empieza por {a('/noticias/verifactu-en-espana-que-es-plazos-requisitos-y-como-cumplir-sin-perder-el-control/', 'Verifactu en España: qué es, plazos y cómo cumplir')} en BlogTIC.</div>
<p>¿Y si buscas algo gratis? Hay opciones, pero con letra pequeña. Lo contamos en el siguiente artículo de esta bitácora.</p>
""",
    },
    {
        "slug": "facturar-gratis-sin-trampas",
        "tag": "Facturación",
        "title": "Facturar gratis sin trampas: 5 cosas que mirar antes de elegir programa",
        "desc": "Límites de facturas, exportación de datos, Verifactu, soporte y marca de agua: la letra pequeña de los programas de facturación gratuitos.",
        "body": f"""
<p>“Gratis” es la palabra más buscada cuando se habla de facturación, y también la que más sorpresas esconde. Antes de dar de alta tu empresa en un programa gratuito, revisa estas cinco cosas.</p>
<h2>1. Cuántas facturas puedes emitir</h2>
<p>Muchos planes gratuitos limitan el número de facturas o de clientes al mes. Si creces, pasarás a pagar sin darte cuenta.</p>
<h2>2. Si puedes llevarte tus datos</h2>
<p>Comprueba que puedes exportar clientes, facturas y productos en un formato estándar. Es tu seguro si un día quieres cambiar.</p>
<h2>3. Si cumple Verifactu</h2>
<p>Un programa gratuito que no se adapte te obligará a migrar justo cuando menos tiempo tengas. Lo explicamos en {a('/software-empresas/mejores-programas-verifactu/', 'programas Verifactu')}.</p>
<h2>4. Qué soporte tienes</h2>
<p>En los planes gratuitos el soporte suele ser por correo o inexistente. Si facturas a diario, valora cuánto te cuesta un día bloqueado.</p>
<h2>5. Si tus facturas llevan publicidad</h2>
<p>Algunos programas añaden su marca en las facturas del plan gratuito. Para muchos negocios no es un problema; para otros, sí.</p>
<div class="callout"><strong>La comparativa completa</strong>En BlogTIC repasamos los programas uno a uno en {a('/software-empresas/software-facturacion-gratis/', 'software de facturación gratis')}. Si eres autónomo, mira también {a('/software-empresas/mejores-programas-facturacion-autonomos/', 'los mejores programas de facturación para autónomos')} y la comparativa {a('/software-empresas/holded-vs-facturadirecta/', 'Holded vs FacturaDirecta')}.</div>
""",
    },
    {
        "slug": "stack-digital-minimo-pyme",
        "tag": "Gestión",
        "title": "El stack digital mínimo de una pyme: cuatro piezas y ni una más",
        "desc": "Facturación, gestión, CRM y una web segura: el punto de partida razonable para digitalizar una pequeña empresa sin gastar de más.",
        "body": f"""
<p>La tentación al digitalizar una pequeña empresa es contratar diez herramientas. La realidad es que con cuatro piezas bien elegidas se cubre casi todo.</p>
<h2>1. Facturación</h2>
<p>Lo primero, porque es obligatorio y porque Verifactu lo hace urgente. Punto de partida: {a('/software-empresas/software-facturacion-gratis/', 'programas de facturación gratis')}.</p>
<h2>2. Gestión</h2>
<p>Cuando hay stock, compras o varios empleados, un programa de gestión evita hojas de cálculo duplicadas. BlogTIC lo compara en {a('/software-empresas/programas-gestion-pymes/', 'programas de gestión para pymes')}.</p>
<h2>3. CRM</h2>
<p>Saber quién es cada cliente, qué te pidió y cuándo volver a llamarle. Hay opciones sin coste: {a('/software-empresas/crm-gratis-pequenas-empresas/', 'CRM gratis para pequeñas empresas')}.</p>
<h2>4. Una web que no se caiga</h2>
<p>Un buen alojamiento y una rutina de seguridad básica. Empieza por el {a('/wordpress-web/hosting-web-empresa-checklist/', 'checklist de hosting para empresas')}.</p>
<div class="callout"><strong>Para profundizar</strong>Todo el razonamiento, con costes y alternativas, está en {a('/software-empresas/software-necesita-pyme-stack-minimo/', '¿qué software necesita una pyme?')} en BlogTIC.</div>
""",
    },
    {
        "slug": "elegir-modelo-ia-negocio",
        "tag": "Inteligencia artificial",
        "title": "¿Haiku, Sonnet u Opus? Cómo elegir modelo de IA para tu negocio",
        "desc": "Una regla práctica para escoger entre modelos rápidos y modelos potentes, y cuándo merece la pena pagar más.",
        "body": f"""
<p>Los asistentes de IA ofrecen varios modelos, y la diferencia entre ellos no es solo el precio. Esta es la regla práctica que usamos en BlogTIC.</p>
<h2>Rápido y barato para tareas repetitivas</h2>
<p>Clasificar correos, resumir textos cortos, extraer datos de una factura: aquí ganan los modelos ligeros. Responden en segundos y su coste por uso es bajo.</p>
<h2>Equilibrado para el día a día</h2>
<p>Redactar, revisar documentos o programar pequeñas automatizaciones pide un modelo intermedio, que combina calidad y velocidad.</p>
<h2>Potente para lo que de verdad importa</h2>
<p>Análisis largos, decisiones con muchos matices o código complejo justifican el modelo más capaz, aunque sea más lento y caro.</p>
<div class="callout"><strong>La guía completa</strong>En BlogTIC explicamos la familia de modelos de Claude en {a('/inteligencia-artificial/modelos-claude-haiku-sonnet-opus-fable/', 'Haiku, Sonnet, Opus y Fable: qué modelo usar')}, y cómo compararlos con otros en {a('/inteligencia-artificial/claude-vs-chatgpt-como-comparar-modelos-ia/', 'Claude vs ChatGPT')}.</div>
<p>Y elijas el que elijas, la calidad depende mucho de cómo preguntes: {a('/inteligencia-artificial/como-pedir-a-un-modelo-de-lenguaje-respuestas-claras-tecnicas/', 'cómo pedir respuestas claras a un modelo de lenguaje')}.</p>
""",
    },
    {
        "slug": "automatizar-tareas-sin-programar",
        "tag": "Automatización",
        "title": "Tres tareas que tu pyme puede automatizar esta semana sin programar",
        "desc": "Correos, facturas y formularios: automatizaciones sencillas con herramientas no-code e IA, y dónde aprender a montarlas.",
        "body": f"""
<p>Automatizar no exige un departamento de informática. Estas tres tareas se pueden resolver en una tarde con herramientas no-code.</p>
<h2>1. Clasificar y responder correos frecuentes</h2>
<p>Un flujo que lee los correos entrantes, detecta las preguntas habituales y prepara un borrador de respuesta con IA. Paso a paso en {a('/inteligencia-artificial/automatizacion-chatgpt-integracion-zapier/', 'automatización con ChatGPT y Zapier')}.</p>
<h2>2. Pasar datos de formularios a tu CRM</h2>
<p>Cada contacto de la web entra solo en el CRM, sin copiar y pegar. Si usas Claude, mira {a('/inteligencia-artificial/usar-zapier-con-claude-automatizar-flujos-trabajo/', 'cómo usar Zapier con Claude')}.</p>
<h2>3. Archivar facturas recibidas</h2>
<p>Las facturas que llegan por correo se guardan en una carpeta con nombre y fecha, listas para tu gestoría.</p>
<div class="callout"><strong>Cuando lo no-code se queda corto</strong>Para procesos más grandes existe la RPA. En BlogTIC repasamos las {a('/automatizacion/herramientas-para-automatizacion-de-procesos-rpa/', 'herramientas de automatización de procesos (RPA)')} y el hub de {a('/ia-y-automatizacion-para-pymes/', 'IA y automatización para pymes')}.</div>
""",
    },
    {
        "slug": "rutina-seguridad-wordpress",
        "tag": "Ciberseguridad",
        "title": "La rutina de seguridad semanal para la web WordPress de tu empresa",
        "desc": "Cinco minutos a la semana para reducir el riesgo de tu web: actualizaciones, plugins, copias y avisos de vulnerabilidades.",
        "body": f"""
<p>La mayoría de webs de pymes funcionan con WordPress, y la mayoría de problemas de seguridad llegan por descuidos pequeños. Esta rutina cabe en cinco minutos a la semana.</p>
<h2>Lunes: actualizaciones</h2>
<p>Núcleo, tema y plugins al día. La mayoría de ataques aprovechan fallos ya corregidos.</p>
<h2>Revisa los plugins que no ves</h2>
<p>Los plugins <em>must-use</em> no aparecen en la lista normal y son un escondite habitual de malware. Te lo contamos en {a('/seguridad/malware-plugin-must-use-wordpress-wordfence/', 'malware en plugins must-use de WordPress')}.</p>
<h2>Comprueba que la copia de seguridad existe… y funciona</h2>
<p>Una copia que nunca se ha probado a restaurar no es una copia.</p>
<h2>Lee el parte de vulnerabilidades</h2>
<p>BlogTIC publica cada semana las vulnerabilidades relevantes de WordPress en su sección de {a('/seguridad/', 'seguridad')}.</p>
<div class="callout"><strong>Más allá de la web</strong>Para el resto de la empresa: {a('/ciberseguridad-para-pymes/', 'ciberseguridad para pymes')}, {a('/ciberseguridad/vpn-para-pymes-que-es-y-para-que-sirve/', 'VPN para pymes')} y cómo detectar el {a('/seguridad/eviltokens-phishing-codigos-dispositivo/', 'phishing con códigos de dispositivo')}.</div>
""",
    },
    {
        "slug": "que-es-visibilidad-en-ia-geo",
        "tag": "Visibilidad en IA",
        "title": "Qué es la visibilidad en IA (GEO) y por qué le importa a tu web",
        "desc": "Los buscadores con IA responden citando fuentes. Qué significa aparecer en esas respuestas y qué puede hacer una pyme.",
        "body": f"""
<p>Cada vez más búsquedas terminan en una respuesta generada por IA que cita unas pocas fuentes. Si tu web no está entre ellas, para ese usuario no existes. A trabajar esa presencia se le llama <strong>GEO</strong> (<em>Generative Engine Optimization</em>).</p>
<h2>Del ranking a la cita</h2>
<p>En el SEO clásico se compite por una posición. En las respuestas con IA se compite por ser la fuente que el modelo elige citar. Ayudan el contenido claro y verificable, una marca bien definida y que otras webs fiables te mencionen.</p>
<h2>Tres pasos para empezar</h2>
<ol>
<li><strong>Responde directo</strong>: un primer párrafo que conteste la pregunta en pocas líneas.</li>
<li><strong>Define tu entidad</strong>: quién eres, a qué te dedicas y con quién te relacionas, igual en tu web y en tus perfiles.</li>
<li><strong>Gana menciones</strong> en medios y comunidades de tu sector.</li>
</ol>
<div class="callout"><strong>¿Quieres trabajarlo en serio?</strong>Es la especialidad de <a href="https://trailseo.com/">TrailSEO</a>. Mira la página de <a href="/visibilidad-ia/">visibilidad en IA y servicios GEO</a> de esta bitácora.</div>
<p>Y si quieres entender los modelos que hay detrás de estas respuestas, BlogTIC tiene una sección entera de {a('/inteligencia-artificial/', 'inteligencia artificial')}.</p>
""",
    },
]

# ---------------------------------------------------------------- plantilla
def layout(path, title, desc, body, graph_extra=(), current=None, og_type="website"):
    url = SITE + path
    graph = {"@context": "https://schema.org", "@graph": BASE_GRAPH + list(graph_extra)}
    nav = "".join(
        f'<li><a href="{href}"{" aria-current=\"page\"" if current == label else ""}>{e(label)}</a></li>' for label, href in NAV
    )
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="author" content="Antonio Díaz">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Bitácora de BlogTIC">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="es_ES">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#24503c">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🧭</text></svg>">
<link rel="stylesheet" href="/styles.css">
<script type="application/ld+json">
{json.dumps(graph, ensure_ascii=False)}
</script>
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
<header class="top"><div class="wrap">
  <a class="brand" href="/"><span class="logo" aria-hidden="true">🧭</span>Bitácora de <b>BlogTIC</b></a>
  <nav class="menu" aria-label="Principal"><input type="checkbox" id="navt" class="navt"><label for="navt" class="navl">Menú</label><ul>{nav}<li><a class="pill" href="https://blogtic.es/">blogtic.es →</a></li></ul></nav>
</div></header>
<div id="contenido">
{body}
</div>
<footer><div class="wrap">
  <div class="fgrid">
    <div><strong style="color:var(--ink)">Bitácora de BlogTIC</strong><br>El cuaderno de apoyo de <a href="https://blogtic.es/">BlogTIC</a>, medio digital sobre tecnología para pymes. BlogTIC es un proyecto editorial de <a href="https://trailseo.com/">TrailSEO</a>.</div>
    <div><h4>Bitácora</h4><ul><li><a href="/#guias">Guías</a></li><li><a href="/blog/">Blog</a></li><li><a href="/glosario/">Glosario TIC</a></li></ul></div>
    <div><h4>Servicios</h4><ul><li><a href="/visibilidad-ia/">Visibilidad en IA</a></li><li><a href="/publicidad/">Publicidad</a></li><li><a href="/sobre-mi/">Sobre mí</a></li></ul></div>
    <div><h4>Red</h4><ul><li><a href="https://blogtic.es/">BlogTIC</a></li><li><a href="https://trailseo.com/">TrailSEO</a></li><li><a href="/red-editorial/">Red editorial</a></li><li><a href="https://github.com/antoniodiazpi/blogtic">GitHub</a></li></ul></div>
  </div>
  <div class="legal">© BlogTIC · Un proyecto editorial de <a href="https://trailseo.com/">TrailSEO</a> · Contenido con licencia <a href="https://creativecommons.org/licenses/by/4.0/deed.es">CC BY 4.0</a> · No confundir con BlocTIC de la Universitat de Barcelona.</div>
</div></footer>
</body>
</html>
"""


def write(path, content):
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(ROOT, path.strip("/"))
    if path == "/":
        out = os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(content)


def post_card(p):
    return (f'<article class="card"><span class="tag">{e(p["tag"])}</span>'
            f'<h3><a href="/blog/{p["slug"]}/">{e(p["title"])}</a></h3><p>{e(p["desc"])}</p>'
            f'<a class="more" href="/blog/{p["slug"]}/">Leer →</a></article>')


def page_head(kicker, title_html, intro, crumbs=None):
    c = f'<div class="crumbs">{crumbs}</div>' if crumbs else ""
    return f'<section class="hero"><div class="wrap">{c}<div class="kicker">{kicker}</div><h1>{title_html}</h1><p class="intro">{intro}</p></div></section>'


def build():
    urls = []
    n_guides = sum(len(g[4]) for g in GUIDES)

    # ---------- home
    toc = "".join(f'<a href="#{sid}">{ico} {e(t)}</a>' for sid, ico, t, _, _ in GUIDES)
    stages = ""
    items = []
    pos = 0
    for sid, ico, t, d, links in GUIDES:
        lis = ""
        for title, u, desc in links:
            pos += 1
            items.append({"@type": "ListItem", "position": pos, "url": B + u, "name": title})
            lis += f'<li><a href="{B}{u}">{e(title)}</a><span>{e(desc)}</span></li>'
        stages += f'<div class="stage" id="{sid}"><div class="marker" aria-hidden="true">{ico}</div><div><h3>{e(t)}</h3><p class="lead">{e(d)}</p><ul class="links">{lis}</ul></div></div>'
    home = f"""
<section class="hero"><div class="wrap">
  <div class="kicker">La bitácora de BlogTIC</div>
  <h1>Tecnología útil para pymes, <em>paso a paso</em>.</h1>
  <p class="intro">Esta bitácora acompaña a <a href="https://blogtic.es/">BlogTIC</a>, el medio digital sobre tecnología para pymes y autónomos, que es un proyecto editorial de <a href="https://trailseo.com/">TrailSEO</a>. Aquí reunimos sus guías imprescindibles, notas cortas y recursos abiertos.</p>
  <div class="cta"><a class="btn primary" href="https://blogtic.es/">Ir a blogtic.es</a><a class="btn" href="/blog/">Leer el blog</a><a class="btn" href="/visibilidad-ia/">Visibilidad en IA</a></div>
  <div class="stats"><div><strong>{n_guides}</strong><span>guías seleccionadas</span></div><div><strong>{len(POSTS)}</strong><span>artículos breves</span></div><div><strong>{len(TERMS)}</strong><span>términos en el glosario</span></div></div>
</div></section>
<section class="block"><div class="wrap">
  <div class="head"><div><div class="kicker">Blog</div><h2>Lecturas de <em>cinco minutos</em></h2></div><a href="/blog/">Todos los artículos →</a></div>
  <div class="grid">{''.join(post_card(p) for p in POSTS[:3])}</div>
</div></section>
<section class="block" id="guias"><div class="wrap">
  <div class="head"><div><div class="kicker">El sendero</div><h2>Las guías de BlogTIC, <em>ordenadas como una ruta</em></h2></div></div>
  <nav class="toc" aria-label="Etapas">{toc}</nav>
  <div class="trail">{stages}</div>
</div></section>
<section class="block"><div class="wrap">
  <div class="panel">
    <h2>BlogTIC, un proyecto editorial de TrailSEO</h2>
    <p>BlogTIC nació para que pymes y autónomos tengan información tecnológica clara, comprobada y sin letra pequeña. Detrás está <a href="https://trailseo.com/">TrailSEO</a>, consultora de SEO y visibilidad en IA: lo que aprende ayudando a empresas a crecer en buscadores se convierte en <a href="https://blogtic.es/">BlogTIC</a> en guías, comparativas y análisis.</p>
    <p>¿Buscas definiciones rápidas? Consulta el <a href="/glosario/">Glosario TIC para pymes</a>. ¿Quieres conocer al editor? <a href="/sobre-mi/">Sobre mí</a>.</p>
  </div>
</div></section>"""
    home_graph = [{"@type": "CollectionPage", "@id": SITE + "/#page", "url": SITE + "/", "name": "Bitácora de BlogTIC",
                   "isPartOf": {"@id": SITE_ID}, "about": {"@id": BLOGTIC_ID},
                   "mainEntity": {"@type": "ItemList", "name": "Guías destacadas de BlogTIC", "numberOfItems": len(items), "itemListElement": items}}]
    write("/", layout("/", "Bitácora de BlogTIC · Guías de tecnología para pymes | Un proyecto de TrailSEO",
                      "La bitácora de BlogTIC: guías de facturación y Verifactu, gestión, CRM, IA, automatización y ciberseguridad para pymes. BlogTIC es un proyecto editorial de TrailSEO.",
                      home, home_graph))
    urls.append("/")

    # ---------- blog
    blog_body = page_head("Blog", "Notas cortas para <em>decidir mejor</em>",
                          "Artículos breves que resumen lo esencial y te llevan a la guía completa en <a href=\"https://blogtic.es/\">BlogTIC</a>.") + \
        f'<section class="block"><div class="wrap"><div class="grid">{"".join(post_card(p) for p in POSTS)}</div></div></section>'
    blog_graph = [{"@type": "Blog", "@id": SITE + "/blog/#blog", "url": SITE + "/blog/", "name": "Blog de la Bitácora de BlogTIC",
                   "isPartOf": {"@id": SITE_ID}, "publisher": {"@id": BLOGTIC_ID}, "author": {"@id": PERSON_ID},
                   "blogPost": [{"@id": f"{SITE}/blog/{p['slug']}/#post"} for p in POSTS]}]
    write("/blog/", layout("/blog/", "Blog · Bitácora de BlogTIC", "Artículos breves sobre facturación, Verifactu, gestión, IA, automatización y ciberseguridad para pymes.", blog_body, blog_graph, "Blog"))
    urls.append("/blog/")

    for i, p in enumerate(POSTS):
        path = f"/blog/{p['slug']}/"
        others = [q for q in POSTS if q is not p][:3]
        body = f"""
<article class="page"><div class="wrap">
  <div class="crumbs"><a href="/">Inicio</a> / <a href="/blog/">Blog</a></div>
  <div class="kicker">{e(p['tag'])}</div>
  <h1 style="max-width:22ch">{e(p['title'])}</h1>
  <p class="meta">Por <a href="/sobre-mi/">Antonio Díaz</a> · Editor de BlogTIC · {TODAY[8:10]}/{TODAY[5:7]}/{TODAY[:4]}</p>
  <div class="prose">{p['body']}</div>
</div></article>
<section class="block"><div class="wrap"><div class="head"><div><div class="kicker">Sigue leyendo</div><h2>Más en la bitácora</h2></div></div>
<div class="grid">{''.join(post_card(q) for q in others)}</div></div></section>"""
        g = [{"@type": "BlogPosting", "@id": SITE + path + "#post", "url": SITE + path, "headline": p["title"], "description": p["desc"],
              "datePublished": TODAY, "dateModified": TODAY, "inLanguage": "es-ES", "articleSection": p["tag"],
              "author": {"@id": PERSON_ID}, "publisher": {"@id": BLOGTIC_ID}, "isPartOf": {"@id": SITE + "/blog/#blog"},
              "mainEntityOfPage": SITE + path}]
        write(path, layout(path, f"{p['title']} · Bitácora de BlogTIC", p["desc"], body, g, "Blog", "article"))
        urls.append(path)

    # ---------- visibilidad IA
    geo = page_head("Servicios · TrailSEO", "Visibilidad en IA y <em>servicios GEO</em>",
                    "Que tu marca aparezca, y se cite, cuando alguien pregunta a un buscador o asistente con inteligencia artificial. Es el trabajo de <a href=\"https://trailseo.com/\">TrailSEO</a>, la consultora que edita BlogTIC.") + """
<section class="block"><div class="wrap"><div class="grid">
  <div class="card"><span class="tag">Diagnóstico</span><h3>¿Te citan las IA?</h3><p>Revisamos en qué preguntas de tu sector aparece tu marca, quién aparece en tu lugar y qué fuentes usan las respuestas.</p></div>
  <div class="card"><span class="tag">Entidad</span><h3>Una marca que se entiende</h3><p>Datos estructurados, perfiles coherentes y páginas que explican quién eres para que buscadores y modelos no te confundan con nadie.</p></div>
  <div class="card"><span class="tag">Contenido</span><h3>Respuestas citables</h3><p>Contenido que contesta directo, con datos y fuentes, pensado para ser elegido como referencia.</p></div>
  <div class="card"><span class="tag">Autoridad</span><h3>Menciones que cuentan</h3><p>Presencia en medios y comunidades de tu sector, que es lo que las IA usan para decidir en quién confiar.</p></div>
</div>
<div class="callout"><strong>Laboratorio propio</strong>BlogTIC es el banco de pruebas de TrailSEO: lo que funciona allí es lo que aplicamos con clientes. Empieza por <a href="/blog/que-es-visibilidad-en-ia-geo/">qué es la visibilidad en IA</a>.</div>
<div class="cta"><a class="btn primary" href="https://trailseo.com/">Hablar con TrailSEO</a><a class="btn" href="/blog/que-es-visibilidad-en-ia-geo/">Leer la introducción al GEO</a></div>
</div></section>"""
    geo_g = [{"@type": "Service", "@id": SITE + "/visibilidad-ia/#service", "name": "Visibilidad en IA y servicios GEO",
              "serviceType": "Generative Engine Optimization", "provider": {"@id": TRAIL_ID}, "areaServed": "ES",
              "url": "https://trailseo.com/", "description": "Consultoría para que una marca aparezca y se cite en respuestas de buscadores y asistentes con IA."}]
    write("/visibilidad-ia/", layout("/visibilidad-ia/", "Visibilidad en IA y servicios GEO · TrailSEO", "Consultoría GEO de TrailSEO: que tu marca aparezca y se cite en las respuestas de buscadores y asistentes con IA.", geo, geo_g, "Visibilidad en IA"))
    urls.append("/visibilidad-ia/")

    # ---------- publicidad
    ads = page_head("Publicidad", "Anúnciate <em>con nosotros</em>",
                    "Para campañas de publicidad, contenidos patrocinados y acciones de marca en la red editorial, el punto de contacto es <a href=\"https://adsocial.es/\">AdSocial</a>.") + """
<section class="block"><div class="wrap"><div class="grid">
  <div class="card"><span class="tag">Audiencia</span><h3>Pymes y autónomos</h3><p>Lectores que buscan software de gestión, facturación, IA y ciberseguridad para su negocio.</p></div>
  <div class="card"><span class="tag">Formatos</span><h3>Contenido y campañas</h3><p>Artículos patrocinados, menciones en newsletter y campañas en redes, siempre identificados como publicidad.</p></div>
  <div class="card"><span class="tag">Transparencia</span><h3>Reglas claras</h3><p>Todo contenido pagado se marca como tal y sus enlaces llevan <code>rel="sponsored"</code>. La independencia editorial no está en venta.</p></div>
</div>
<div class="cta"><a class="btn primary" href="https://adsocial.es/">Contactar con AdSocial</a><a class="btn" href="/red-editorial/">Ver la red editorial</a></div>
</div></section>"""
    write("/publicidad/", layout("/publicidad/", "Publicidad · Bitácora de BlogTIC", "Publicidad, contenidos patrocinados y campañas en BlogTIC y su red editorial a través de AdSocial.", ads, (), "Publicidad"))
    urls.append("/publicidad/")

    # ---------- red editorial
    cards = "".join(f'<div class="card"><span class="tag">{e(k)}</span><h3><a href="{u}">{e(n)}</a></h3><p>{e(d)}</p><a class="more" href="{u}">Visitar →</a></div>' for n, u, k, d in NETWORK)
    net = page_head("Red editorial", "Los proyectos <em>de la casa</em>",
                    "BlogTIC no está solo. Estos son los medios, newsletters y servicios que forman la misma red editorial.") + \
        f'<section class="block"><div class="wrap"><div class="grid">{cards}</div></div></section>'
    write("/red-editorial/", layout("/red-editorial/", "Red editorial · Bitácora de BlogTIC", "BlogTIC, TrailSEO, La Actualización, NexoPress, CódigoIA y AdSocial: los proyectos de la red editorial.", net, (), "Red editorial"))
    urls.append("/red-editorial/")

    # ---------- sobre mí
    me = page_head("Sobre mí", "Hola, soy <em>Antonio Díaz</em>",
                   "Edito BlogTIC y trabajo en SEO y visibilidad en buscadores con IA desde <a href=\"https://trailseo.com/\">TrailSEO</a>.") + """
<section class="block"><div class="wrap"><div class="prose">
<p>Esta bitácora es mi cuaderno de apoyo para <a href="https://blogtic.es/">BlogTIC</a>: aquí ordeno las guías que más ayudan a las pymes, escribo notas cortas y comparto recursos en abierto.</p>
<p>Mi trabajo gira alrededor de una pregunta: ¿cómo consigue una empresa que la encuentren, en Google y ahora también en las respuestas de la inteligencia artificial? BlogTIC es el lugar donde lo pruebo en primera persona, y <a href="https://trailseo.com/">TrailSEO</a> donde lo aplico con clientes.</p>
<p>Si quieres saber más de mí, mi trayectoria o cómo contactarme, visita mi web personal.</p>
</div>
<div class="cta"><a class="btn primary" href="https://antoniodiaz.pro/">antoniodiaz.pro</a><a class="btn" href="https://github.com/antoniodiazpi">GitHub</a><a class="btn" href="/red-editorial/">Mis proyectos</a></div>
</div></section>"""
    me_g = [{"@type": "ProfilePage", "@id": SITE + "/sobre-mi/#page", "url": SITE + "/sobre-mi/", "name": "Sobre mí · Antonio Díaz",
             "mainEntity": {"@id": PERSON_ID}, "isPartOf": {"@id": SITE_ID}}]
    write("/sobre-mi/", layout("/sobre-mi/", "Sobre mí · Antonio Díaz, editor de BlogTIC", "Antonio Díaz, editor de BlogTIC y consultor de SEO y visibilidad en IA en TrailSEO.", me, me_g, "Sobre mí", "profile"))
    urls.append("/sobre-mi/")

    # ---------- glosario
    dl = ""
    terms_ld = []
    for name, d, u in TERMS:
        link = f' <a href="{B}{u}">Guía en BlogTIC →</a>' if u else ' <a href="/blog/que-es-visibilidad-en-ia-geo/">Leer más →</a>'
        dl += f"<div><dt>{e(name)}</dt><dd>{e(d)}{link}</dd></div>"
        t = {"@type": "DefinedTerm", "name": name, "description": d, "inDefinedTermSet": {"@id": SITE + "/glosario/#set"}}
        if u:
            t["url"] = B + u
        terms_ld.append(t)
    glo = page_head("Glosario", "Glosario TIC <em>para pymes</em>",
                    "Los términos que toda pyme acaba encontrándose, en una frase y con su guía en BlogTIC.") + \
        f'<section class="block"><div class="wrap"><dl class="terms">{dl}</dl></div></section>'
    glo_g = [{"@type": "DefinedTermSet", "@id": SITE + "/glosario/#set", "url": SITE + "/glosario/", "name": "Glosario TIC para pymes",
              "publisher": {"@id": BLOGTIC_ID}, "license": "https://creativecommons.org/licenses/by/4.0/deed.es", "hasDefinedTerm": terms_ld}]
    write("/glosario/", layout("/glosario/", "Glosario TIC para pymes · Bitácora de BlogTIC", "Glosario de términos tecnológicos para pymes: Verifactu, CRM, ERP, RPA, LLM, GEO, LoRaWAN y más.", glo, glo_g))
    urls.append("/glosario/")

    # ---------- 404
    nf = page_head("Error 404", "Este sendero <em>no existe</em>", "Vuelve al <a href=\"/\">inicio</a> o ve directo a <a href=\"https://blogtic.es/\">blogtic.es</a>.")
    write("/404.html", layout("/404.html", "Página no encontrada · Bitácora de BlogTIC", "Página no encontrada.", nf))

    # ---------- css + sitemap
    shutil.copyfile(os.path.join(ROOT, "tools", "site.css"), os.path.join(ROOT, "styles.css"))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls)
    sm += "</urlset>\n"
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sm)
    with open(os.path.join(ROOT, "sitemap_index.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                f'  <sitemap><loc>{SITE}/sitemap.xml</loc><lastmod>{TODAY}</lastmod></sitemap>\n</sitemapindex>\n')
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\nSitemap: {SITE}/sitemap_index.xml\n")
    print(f"{len(urls)} páginas generadas")


if __name__ == "__main__":
    build()
