# 03 · Entidades SEO: cómo hacer que Google entienda qué es BlogTIC

> Objetivo: que buscadores y modelos de IA reconozcan **BlogTIC** como un medio editorial sobre tecnología para pymes, **propiedad de TrailSEO**, con autores identificables y temas definidos. Hoy no existe ninguna búsqueda de marca y hay un homónimo (BlocTIC de la Universitat de Barcelona), así que la entidad debe quedar inequívoca.

## El grafo de entidades

```mermaid
graph TD
  T["TrailSEO<br/>Organization · ProfessionalService<br/>trailseo.com/#organization"]
  B["BlogTIC<br/>NewsMediaOrganization<br/>blogtic.es/#organization"]
  W["blogtic.es<br/>WebSite<br/>blogtic.es/#website"]
  E["Editor/a jefe<br/>Person<br/>blogtic.es/#editor"]
  A["Artículo<br/>NewsArticle · TechArticle · Review"]
  H["Hubs temáticos<br/>CollectionPage"]
  G["Glosario TIC<br/>DefinedTermSet"]
  D["Datasets abiertos<br/>Dataset"]
  K["Temas (knowsAbout)<br/>IA · Ciberseguridad · Software pymes · Verifactu · WordPress · IoT"]

  T -- "subOrganization" --> B
  B -- "parentOrganization" --> T
  W -- "publisher" --> B
  E -- "worksFor" --> T
  B -- "employee / founder" --> E
  A -- "publisher" --> B
  A -- "author" --> E
  A -- "isPartOf" --> W
  H -- "isPartOf" --> W
  G -- "publisher" --> B
  D -- "creator" --> B
  B -- "knowsAbout" --> K
```

## Ficha de cada entidad

### 1. TrailSEO (entidad madre)
- **Tipo:** `Organization` + `ProfessionalService`
- **@id:** `https://trailseo.com/#organization`
- **Rol:** propietaria y editora de BlogTIC. Se declara con `subOrganization` → BlogTIC.
- **Dónde vive el marcado completo:** en trailseo.com. En blogtic.es se referencia por `@id` con nombre, URL y `sameAs` mínimos para que el grafo se pueda resolver aunque Google no haya rastreado aún trailseo.com.
- Archivo: [`schema/trailseo-organization.jsonld`](../schema/trailseo-organization.jsonld)

### 2. BlogTIC (el medio)
- **Tipo:** `NewsMediaOrganization`. Es el tipo que Google y Schema.org prevén para medios y permite declarar políticas editoriales (`publishingPrinciples`, `correctionsPolicy`, `ethicsPolicy`, `masthead`, `actionableFeedbackPolicy`), que son señales de confianza (E-E-A-T).
- **@id:** `https://blogtic.es/#organization`
- **Nombre:** `BlogTIC` · **alternateName:** `blogtic.es`, `Blog TIC`, `BlogTIC by TrailSEO`
- **disambiguatingDescription:** *"Medio digital independiente sobre tecnología para pymes, editado por TrailSEO. No confundir con BlocTIC de la Universitat de Barcelona."* (la segunda frase va solo en el JSON-LD, no hace falta mostrarla).
- **parentOrganization:** TrailSEO
- **knowsAbout:** los clusters con demanda real en Search Console, enlazados a Wikipedia/Wikidata para anclarlos al Knowledge Graph.
- Archivo: [`schema/blogtic-organization-website.jsonld`](../schema/blogtic-organization-website.jsonld)

### 3. blogtic.es (el sitio)
- **Tipo:** `WebSite` · **@id:** `https://blogtic.es/#website`
- `publisher` → BlogTIC, `inLanguage` es-ES (y `ca` cuando exista la versión catalana), `potentialAction` → `SearchAction` del buscador de WordPress.

### 4. Personas (autores y editor/a)
- **Tipo:** `Person` · **@id:** `https://blogtic.es/#editor` (y uno por autor: `https://blogtic.es/autor/<slug>/#person`)
- `worksFor` → TrailSEO; `jobTitle` "Editor/a jefe de BlogTIC"; `sameAs` a LinkedIn, GitHub, X, perfiles de ponente.
- Cada autor necesita página `/autor/<slug>/` con bio, foto, experiencia y enlaces: es la pieza que más pesa en E-E-A-T.
- Archivo: [`schema/person-editor.jsonld`](../schema/person-editor.jsonld)

### 5. Contenidos
| Tipo de contenido | Schema | Ejemplos actuales |
|---|---|---|
| Noticias y actualidad | `NewsArticle` | vulnerabilidades, DevDay, chats de WordPress |
| Guías y tutoriales | `TechArticle` | ¿Qué es LoRaWAN?, recuperar datos de SD |
| Comparativas y "mejores X" | `Article` + `ItemList` (+ `Review` por producto si hay evaluación propia) | facturación gratis, CRM gratis, Holded vs FacturaDirecta |
| Hubs de categoría | `CollectionPage` + `ItemList` | /software-empresas/, /inteligencia-artificial/ |
| Glosario | `DefinedTermSet` + `DefinedTerm` | /glosario/ |
| Datos abiertos | `Dataset` | Observatorio Verifactu |

Plantillas: [`schema/article-template.jsonld`](../schema/article-template.jsonld), [`schema/hub-collectionpage.jsonld`](../schema/hub-collectionpage.jsonld), [`schema/glosario-definedtermset.jsonld`](../schema/glosario-definedtermset.jsonld), [`schema/dataset-observatorio-verifactu.jsonld`](../schema/dataset-observatorio-verifactu.jsonld).

## Temas (knowsAbout) priorizados por datos

| Tema | Por qué | Referencia para anclar la entidad |
|---|---|---|
| Software de gestión para pymes (ERP) | 1.134 impresiones | es.wikipedia.org/wiki/Sistema_de_planificación_de_recursos_empresariales |
| Software de facturación | 986 impresiones | Verifactu (sistema de la Agencia Tributaria) |
| CRM | 339 impresiones | es.wikipedia.org/wiki/Customer_relationship_management |
| Inteligencia artificial / LLM | 18 URLs, pos. 2–12 | es.wikipedia.org/wiki/Inteligencia_artificial |
| Automatización robótica de procesos (RPA) | 182 impresiones | es.wikipedia.org/wiki/Automatización_robótica_de_procesos |
| LoRaWAN / IoT | 129 impresiones | es.wikipedia.org/wiki/LoRaWAN |
| Ciberseguridad | 16 URLs | es.wikipedia.org/wiki/Seguridad_informática |
| WordPress | 10 URLs | es.wikipedia.org/wiki/WordPress |

> ⚠️ Comprobar que cada URL de Wikipedia/Wikidata existe antes de publicar el JSON-LD (no se pudieron verificar desde este entorno).

## Textos propuestos para las páginas de entidad

### Pie de página (todo el sitio)
> **BlogTIC** es un proyecto editorial de **[TrailSEO](https://trailseo.com)**. Tecnología útil para pymes, contada con datos.

### `/sobre-blogtic/` (extracto)
> **BlogTIC es el laboratorio editorial de TrailSEO.**
> Nacimos con una idea sencilla: las pymes y los autónomos merecen información tecnológica clara, comprobada y sin letra pequeña. En BlogTIC analizamos software de gestión, facturación y CRM, explicamos la inteligencia artificial que de verdad puedes usar el lunes por la mañana y seguimos de cerca la ciberseguridad y WordPress, porque ahí es donde vive la web de la mayoría de empresas.
>
> Detrás está **TrailSEO**, una consultora SEO. Lo que aprendemos ayudando a empresas a crecer en buscadores lo convertimos aquí en guías, comparativas y datos abiertos. Por eso cada comparativa explica su metodología y cada dato tiene fuente.
>
> **Cómo trabajamos:** probamos el software antes de recomendarlo, fechamos cada actualización y corregimos en público. Si un enlace es patrocinado, lo decimos. Consulta nuestros [principios editoriales](/principios-editoriales/).

### `/principios-editoriales/` (estructura)
1. Independencia: TrailSEO no vende software ni cobra por aparecer en comparativas.
2. Metodología: criterios publicados para cada ranking y sello.
3. Transparencia comercial: enlaces de afiliado o patrocinados marcados (`rel="sponsored"`).
4. Correcciones: fecha y nota visibles en el artículo.
5. Uso de IA: cuándo y cómo se usa IA en la redacción, siempre con revisión humana.
6. Contacto y derecho de réplica.

## GEO: que los modelos de IA citen a BlogTIC

- **`llms.txt`** en la raíz con la descripción de la entidad y las URLs pilar: propuesta en [`schema/llms.txt`](../schema/llms.txt).
- Primer párrafo de cada guía = respuesta directa de 40–60 palabras (ya funciona: consultas tipo prompt en top 10).
- Repetir la fórmula de marca de forma consistente en todas partes: **"BlogTIC, proyecto editorial de TrailSEO"**. La coherencia entre web, perfiles y menciones externas es lo que consolida la entidad.

## Checklist de implementación

- [ ] Sustituir los `{{MARCADORES}}` de `/schema` por los datos reales (logo, perfiles, nombre del editor, fecha de fundación).
- [ ] Insertar el grafo global (organización + web) en el `<head>` de todas las páginas, o configurarlo en el plugin SEO (Yoast/Rank Math permiten Organization + `sameAs`; el `NewsMediaOrganization` y `parentOrganization` suelen requerir un filtro o un bloque JSON-LD propio).
- [ ] Añadir el bloque `subOrganization` en trailseo.com.
- [ ] Crear `/sobre-blogtic/`, `/principios-editoriales/`, `/equipo/` y páginas de autor.
- [ ] Validar con la Prueba de resultados enriquecidos de Google y el validador de schema.org.
- [ ] Unificar descripción y logo en todos los perfiles del `sameAs`.
