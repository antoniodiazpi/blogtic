# 01 · Diagnóstico: qué nos dice Search Console de blogtic.es

> Fuente: export de Google Search Console, búsqueda web, últimos 3 meses (12/09/2026 – 12/12/2026).
> Este diagnóstico es la base de la [estrategia de link building](02-estrategia-link-building.md) y del [mapa de entidades](03-entidades-seo.md).

## Foto general

| Métrica | Valor |
|---|---|
| Clics | 10 |
| Impresiones | 4.993 |
| CTR medio | 0,2 % |
| Posición media | ~53 |
| Consultas distintas | 694 |
| URLs con impresiones | 104 |

**Tendencia de impresiones por mes:** sep 153 → oct 979 → nov 2.509 → dic (12 días) 1.352.
Google ya está "probando" blogtic.es en muchas consultas: la visibilidad se multiplicó por 16 en tres meses, pero casi todo vive en las páginas 4 a 9 de resultados. **El contenido existe; lo que falta es autoridad y señales de entidad.** Es el escenario perfecto para link building.

## Hallazgo clave nº 1: cero búsquedas de marca

Ninguna de las 694 consultas contiene "blogtic" ni "trailseo". Google aún no reconoce a BlogTIC como entidad (marca) y, además, existe un homónimo fuerte: **BlocTIC de la Universitat de Barcelona** (bloctic.ub.edu), que aparece al buscar el nombre. Por eso el trabajo de entidades (Schema.org, `sameAs`, menciones de marca, relación con TrailSEO) es tan prioritario como los enlaces.

## Hallazgo clave nº 2: la consulta que más clics da es "datos abiertos"

"herramientas tech basadas en datos abiertos" generó **4 de los 10 clics** (CTR 80 %). Es una señal de que el ángulo *open data* encaja con la marca y nos da un gancho para activos enlazables (ver campaña "BlogTIC Open Data" en la estrategia).

## Clusters temáticos (dónde está la demanda)

| Cluster | Impresiones aprox. | Posición | URL principal |
|---|---|---|---|
| Programas de gestión para pymes | 1.134 | 58 | `/software-empresas/programas-gestion-pymes/` |
| Software de facturación gratis | 986 | 47 | `/software-empresas/software-facturacion-gratis/` |
| Formación / cursos TIC | 571 | 81 | `/formacion/` |
| CRM gratis pequeñas empresas | 339 | 41 | `/software-empresas/crm-gratis-pequenas-empresas/` |
| Modelos de Claude (IA) | 298 | **12,6** | `/inteligencia-artificial/modelos-claude-haiku-sonnet-opus-fable/` |
| RPA / automatización | 182 | 68 | `/automatizacion/herramientas-para-automatizacion-de-procesos-rpa/` |
| Consultoría de reestructuración | 134 | 60 | `/empresa/consultor-de-reestructuracion-...` |
| LoRaWAN / IoT | 129 | 48 | `/tecnologias/que-es-lorawan/` |
| Facturación autónomos | 129 | 81 | `/software-empresas/mejores-programas-facturacion-autonomos/` |
| Verifactu | 109 | 33 | `/software-empresas/mejores-programas-verifactu/` |
| Holded vs FacturaDirecta | 75 | **11,5** | `/software-empresas/holded-vs-facturadirecta/` |

Consultas ya en top 10–20 que solo necesitan un empujón: *software homologado verifactu* (pos. 1,9), *opus vs sonnet* (2,0), *sonnet vs haiku* (3,5), *que es claude haiku* (7,0), *programas gratis para facturar* (7,6), *free crm* (9,5), *digitaldefynd español* (10,7), *crm para pequeñas empresas* (17).

## Señales de mercado

- **España** concentra el 84 % de impresiones, pero en **Perú, Colombia, Chile y EE. UU.** la posición media es mucho mejor (12–28): hay hueco en LatAm.
- Hay demanda en **catalán** que nadie atiende: *automatització amb chatgpt* (72 impr.), *software de facturació gratuït* (32), *programa de factura digital gratuït* (8, pos. 10).
- Consultas tipo **prompt de IA** ("¿existen opciones de CRM gratuitas para startups?", "recomiéndame un sistema de gestión sencillo para mi pyme") ya muestran a blogtic.es en top 10: el sitio es candidato natural a ser citado por buscadores generativos (GEO).

## Deuda técnica que frena la autoridad (arreglar antes de captar enlaces)

1. **URLs duplicadas o rotas**: `/recuperacion-datos/` y `/recuperacion-de-datos/` con el mismo artículo; slugs con caracteres perdidos (`cmo-recuperar-...`, `daada`, `recuperacin-...mtodos`); `/discord-2/`; un post de Vuela AI publicado en raíz y en `/inteligencia-artificial/`. Consolidar con 301 para no repartir enlaces.
2. **Demasiadas categorías finas** (drones, fintech, pendrive, drupal, podcast…) con 1–5 impresiones: fusionarlas en 6–8 hubs temáticos que sean las páginas que reciben enlaces.
3. Clusters que compiten entre sí (*programas de gestión* vs *software para empresas* vs *ia-y-automatizacion-para-pymes*): definir una URL canónica por intención.

El detalle por URL está en [`data/paginas-gsc-prioridad.csv`](../data/paginas-gsc-prioridad.csv).
