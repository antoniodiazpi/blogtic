# 02 · Estrategia de link building para blogtic.es

> **blogtic.es es un proyecto editorial de [TrailSEO](https://trailseo.com).**
> TrailSEO aporta la metodología SEO, los datos y el equipo; BlogTIC es el laboratorio editorial donde esa metodología se publica, se prueba y se comparte en abierto.

## La idea central: "El sendero" 🥾

TrailSEO = *trail*, sendero. La estrategia se plantea como una ruta de montaña con **cuatro etapas**, cada una con su "refugio" (activo enlazable) y su "cumbre" (objetivo de autoridad). Así el relato de marca de TrailSEO y el link building de BlogTIC cuentan la misma historia, y cada enlace que se gana refuerza a las dos entidades.

| Etapa | Nombre | Meses | Objetivo |
|---|---|---|---|
| 0 | **Campamento base** | dic 2026 | Limpieza técnica, entidad y enlaces "de casa" |
| 1 | **Primer refugio** | ene–feb 2027 | Activos enlazables + quick wins en top 20 |
| 2 | **Paso de montaña** | mar–abr 2027 | Digital PR con datos propios |
| 3 | **Cumbre** | may–jun 2027 | Autoridad temática en software para pymes, Verifactu e IA |

---

## Principios (no negociables)

1. **Ganar, no comprar.** Cualquier colaboración pagada lleva `rel="sponsored"`, como exigen las políticas de spam de Google. Nada de PBN ni granjas de enlaces.
2. **Enlace a hubs, no a posts sueltos.** Cada campaña apunta a una página pilar que reparte autoridad con enlazado interno.
3. **Toda mención es una señal de entidad.** Aunque sea sin enlace, pedimos que se escriba "BlogTIC, proyecto editorial de TrailSEO".
4. **Datos propios > opiniones.** Los periodistas y las universidades enlazan datos, herramientas y metodologías.

---

## Etapa 0 · Campamento base (diciembre 2026)

**Antes de pedir un solo enlace:**

- Consolidar URLs duplicadas y rotas con 301 (ver diagnóstico).
- Publicar las páginas de entidad: `/sobre-blogtic/`, `/equipo/`, `/principios-editoriales/`, `/metodologia/` y una página "Un proyecto de TrailSEO". Texto propuesto en [03-entidades-seo.md](03-entidades-seo.md).
- Implementar el grafo JSON-LD de la carpeta [`/schema`](../schema/).
- Pie de página en todo blogtic.es: *"BlogTIC es un proyecto editorial de TrailSEO"* con enlace a trailseo.com (enlace natural de pertenencia, no de intercambio).
- En trailseo.com: sección **"Proyectos editoriales"** con una ficha de BlogTIC, y casos de estudio que enlacen contextualmente a artículos concretos. Evitar enlaces sitewide desde TrailSEO hacia BlogTIC: con una ficha y enlaces contextuales basta.
- Crear y alinear perfiles (`sameAs`): LinkedIn (página de BlogTIC como *showcase page* de TrailSEO), X/Bluesky, YouTube, GitHub (este repo), Crunchbase y Google Business Profile de TrailSEO. Misma descripción en todos.

**Enlaces "de casa" (5–10):** perfiles sociales, GitHub, autor en Medium/Dev.to con bio enlazada, directorios de medios digitales (Feedspot, Blogs TIC de referencia), perfil de TrailSEO en directorios de agencias.

---

## Etapa 1 · Primer refugio: activos enlazables

Seis "refugios" diseñados a partir de lo que ya posiciona en Search Console.

### 1. 🧾 Observatorio Verifactu (URL pilar: `/verifactu/`)
La consulta *software homologado verifactu* ya está en posición 1,9. Convertimos la guía en un **observatorio vivo**:
- Tabla actualizada de programas que declaran cumplir Verifactu, con precio, plan gratuito, fecha de verificación y fuente.
- Contador de días hasta cada plazo legal y un **"semáforo Verifactu"** que la gestoría puede incrustar (iframe o widget) en su web con crédito y enlace a BlogTIC.
- Descarga del listado en CSV en el GitHub de BlogTIC (licencia CC BY 4.0, atribución obligatoria → enlaces).
- **A quién se lo llevamos:** gestorías y asesorías, colegios de economistas y de gestores administrativos, asociaciones de autónomos, cámaras de comercio, foros de contabilidad y comunidades de WordPress/WooCommerce que facturan.

### 2. 🏷️ Sello "Gratis de verdad" (URL pilar: `/software-empresas/software-facturacion-gratis/`)
La página con más impresiones (986) está en posición 47. Creamos una **metodología pública** que puntúa cada programa "gratis" según su letra pequeña: límite de facturas, marca de agua, exportación de datos, Verifactu, soporte.
- Los programas que superen el test reciben un **badge** para su web ("Gratis de verdad · Evaluado por BlogTIC") con enlace a la ficha de evaluación.
- Los fabricantes suelen enlazar estas distinciones desde su página de precios o prensa. Los badges se ofrecen **sin pedir nada a cambio** y la evaluación es independiente, para que el enlace sea editorial.
- Se repite con CRM (339 impr.) y programas de gestión (1.134 impr.).

### 3. 🧮 Calculadora "Stack mínimo de tu pyme" (URL: `/software-empresas/software-necesita-pyme-stack-minimo/`)
Herramienta interactiva: sector + nº de empleados + presupuesto → stack recomendado (facturación, CRM, gestión, ciberseguridad) con coste anual estimado.
- Público enlazador: ayuntamientos y agencias de desarrollo local, oficinas de transformación digital, agentes digitalizadores, incubadoras y coworkings.
- Ángulo de nota de prensa: *"Una pyme de 5 empleados puede digitalizarse por menos de X € al año"* (con datos de la propia calculadora).

### 4. 📖 Glosario TIC en abierto (URL: `/glosario/`)
200 términos (LoRaWAN, RPA, Verifactu, LLM, MCP, CRM, ERP…) con definición corta, ejemplo pyme y enlace al artículo profundo.
- Marcado como `DefinedTermSet` (ver schema) → candidato a respuesta directa y a cita en buscadores con IA.
- Público enlazador: **centros de FP, universidades, centros de profesorado y plataformas educativas** (responde a *cursos tic* 228 impr. y *formación tic* 80 impr.). Se ofrece como recurso de aula con fichas descargables.

### 5. 🤖 Comparador vivo de modelos de IA (URL: `/inteligencia-artificial/modelos-claude-haiku-sonnet-opus-fable/`)
Ya en posición 12,6 y con consultas en top 3 (*opus vs sonnet*, *sonnet vs haiku*). Lo convertimos en una **tabla viva** de modelos (Claude, GPT, Gemini…) en castellano: precio por millón de tokens, ventana de contexto, casos de uso pyme y fecha de última revisión.
- Público enlazador: newsletters de IA en español, comunidades de desarrolladores (foros, Discord, Telegram), blogs de no-code y automatización (Zapier, n8n, Make).

### 6. 🗂️ BlogTIC Open Data (GitHub: `antoniodiazpi/blogtic`)
La consulta con más clics es *herramientas tech basadas en datos abiertos*. Este mismo repositorio se convierte en un **activo de marca**:
- Publicar aquí los datasets (Verifactu, software gratis, modelos de IA, periódicos digitales más leídos) en CSV/JSON con licencia CC BY 4.0 y cita sugerida: *"Fuente: BlogTIC (proyecto editorial de TrailSEO)"*.
- Registrar los datasets en catálogos de datos abiertos y enlazarlos desde la ficha del dataset (`schema:Dataset`).
- GitHub entra en el `sameAs` de la organización: refuerza la entidad.

### Quick wins de la etapa 1 (sin outreach, solo enlazado interno)

| Página | Posición | Acción |
|---|---|---|
| Holded vs FacturaDirecta | 11,5 | Enlazar desde facturación gratis, Verifactu y autónomos con anclas "comparativa Holded vs FacturaDirecta" |
| Modelos de Claude | 12,6 | Enlazar desde todos los posts de IA (18 URLs con impresiones) |
| DigitalDefynd | 12,5 | Enlazar desde `/formacion/` y glosario |
| Zapier + Claude | 12,6 | Enlace cruzado con "Automatización ChatGPT + Zapier" y RPA |

---

## Etapa 2 · Paso de montaña: Digital PR con datos

### 📊 "Barómetro TIC de la pyme española 2027"
Encuesta trimestral (mínimo 300 respuestas) hecha con la red de clientes de TrailSEO, asociaciones empresariales y la newsletter de BlogTIC: qué software usan, cuánto gastan, cuánto usan IA y cómo llevan Verifactu.
- **Titulares pensados para prensa**, por ejemplo: "X de cada 10 pymes no sabe si su programa de facturación cumple Verifactu".
- Distribución: prensa económica y tecnológica, agencias de noticias, medios regionales con el dato de su comunidad autónoma (segmentar los resultados por CC. AA. multiplica las notas).
- Cada nota cita "BlogTIC, proyecto editorial de TrailSEO" → enlace + mención de marca para las dos entidades.

### 🗞️ "Ranking de periódicos digitales más leídos" (anual)
El artículo ya recibe 87 impresiones. Convertirlo en un **informe anual con metodología** que los propios medios citan cuando salen bien parados ("según BlogTIC, somos el Nº X").

### 🛡️ "Parte semanal de seguridad WordPress"
BlogTIC ya cubre cada semana vulnerabilidades y chats de desarrollo de WordPress (10 URLs con impresiones). Darle formato de **serie con número** (Parte #1, #2…), RSS propio y newsletter.
- Comunidad enlazadora: meetups y WordCamps de España y LatAm (proponer charlas), agencias WordPress, foros de hosting, Make WordPress Polyglots ES.
- Patrocinio o charla en una WordCamp → enlace desde la web del evento (patrocinio con `rel="sponsored"`, charla editorial normal).

### 🎙️ Expertos de TrailSEO como fuente
Darse de alta en plataformas de solicitud de fuentes para periodistas y responder sobre SEO, IA en buscadores y software para pymes con la firma: *"Nombre, consultor SEO en TrailSEO y editor de BlogTIC"*.

---

## Etapa 3 · Cumbre: expansión y consolidación

### 🌍 Dos "senderos" nuevos sin competencia
1. **Catalán** (`/ca/`): traducir los 5 artículos con demanda en catalán (*automatització amb chatgpt*, *software de facturació gratuït*…). Enlaces desde el ecosistema digital catalán: cámaras de comercio, asociaciones de pymes, medios tecnológicos en catalán, y centros de formación.
2. **LatAm**: en Perú, Colombia, Chile y México BlogTIC ya posiciona mejor que en España. Versiones adaptadas (facturación electrónica SUNAT, DIAN, SII, CFDI) y outreach a comunidades de pymes de esos países.

### 🔁 Recuperación de enlaces perdidos
- Buscar menciones sin enlace de "BlogTIC" y "TrailSEO" cada mes y pedir el enlace.
- Revisar backlinks que apuntan a URLs antiguas o rotas (las de slugs con caracteres perdidos) y garantizar 301 o pedir corrección.

### 🧑‍🏫 Colaboraciones con centros de formación
Ofrecer el glosario + fichas de ejercicios ("Diseña el stack digital de una pyme") a ciclos de FP de informática y administración. Las páginas de recursos de estos centros dan enlaces educativos muy valiosos y estables.

---

## Distribución de anclas objetivo

| Tipo de ancla | % | Ejemplo |
|---|---|---|
| Marca | 40 % | BlogTIC, blogtic.es |
| Marca + entidad madre | 15 % | BlogTIC de TrailSEO, proyecto editorial de TrailSEO |
| URL desnuda | 15 % | https://blogtic.es/verifactu/ |
| Temática parcial | 20 % | observatorio Verifactu, comparativa de CRM gratis |
| Exacta | ≤ 5 % | software de facturación gratis |
| Genéricas | 5 % | este análisis, según este informe |

La alta proporción de anclas de marca es intencionada: el diagnóstico muestra **cero búsquedas de marca**, y lo primero es que Google entienda qué es BlogTIC.

---

## KPIs y metas a 6 meses (hasta junio 2027)

| KPI | Hoy | Meta |
|---|---|---|
| Dominios de referencia nuevos (editoriales) | — | 40–60 |
| Menciones de marca "BlogTIC" + "TrailSEO" | — | 100 |
| Impresiones de consultas de marca | 0 | > 0 de forma estable (entidad reconocida) |
| Posición media "software facturación gratis" | 47 | < 15 |
| Posición media "programas gestión pymes" | 58 | < 20 |
| Posición media "modelos de Claude" | 12,6 | top 5 |
| Clics/mes | ~4 | 300 |
| Descargas de datasets en GitHub | 0 | 500 |

Medición: Search Console (consultas de marca y por cluster), una herramienta de backlinks y alertas de menciones.

## Plan de trabajo mensual

| Mes | Entregables |
|---|---|
| Dic 2026 | Etapa 0 completa: 301, páginas de entidad, schema, perfiles `sameAs`, ficha en TrailSEO |
| Ene 2027 | Observatorio Verifactu + dataset en GitHub; quick wins de enlazado interno |
| Feb 2027 | Sello "Gratis de verdad" (facturación y CRM) + calculadora de stack + glosario |
| Mar 2027 | Barómetro TIC (encuesta) + serie "Parte semanal de seguridad WordPress" |
| Abr 2027 | Publicación y difusión del barómetro a prensa nacional y regional |
| May 2027 | Versión en catalán + primeras adaptaciones LatAm |
| Jun 2027 | Ranking anual de periódicos digitales; revisión de KPIs y nueva ruta |

Lista de URLs priorizadas: [`data/paginas-gsc-prioridad.csv`](../data/paginas-gsc-prioridad.csv) · Plantillas de outreach: [04-plantillas-outreach.md](04-plantillas-outreach.md).
