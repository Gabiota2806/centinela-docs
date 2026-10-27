# 📊 Estado Vivo del Proyecto (Memory Ledger)
> Este archivo mantiene la sincronización de contexto y decisiones entre la **PC de Escritorio** y la **Notebook**. Se actualiza al final de cada sesión de trabajo.

---

## 📅 Última Actualización (Sesión 6 - Cierre de Sesión en PC Escritorio)
- **Fecha y Hora:** 27 de Octubre de 2026 – 14:15
- **Dispositivo emisor:** PC Escritorio (Gabriel Pineda)
- **Hito alcanzado:** 
  1. **Configuración Integral de Jira:** Estructuración y limpieza del proyecto `Centinela` (`CEN`). Sprint 1 cerrado en "Listo" (24 SP / 36 hs). Sprint 2 activado. Asignación directa y formal de miembros (`accountId`) en cada tarea en lugar de nombres en el título (Valeria Budiño, Enrique González y Gabriel Pineda) y mantenimiento de horas como Story Points. Tarea T2.1 en "En curso" (*In Progress*).
  2. **Análisis de Relevamiento de Campo (CAPS Codda):** Integración con Google Sheets para procesar la entrevista de enfermería del CAPS Luis María Codda y compilación de `Plan de Trabajo/Analisis_Entrevista_CAPS_Codda.md`, validando empíricamente los 8 requerimientos principales (SIGHO 4.0, Ficha SFI, Clinical Override y Offline-First).
  3. **Justificación Arquitectónica SOLID (Enums PHP 8.3):** Elaboración y versionado de `Plan de Trabajo/Justificacion_Arquitectonica_Roles_Enum_SOLID.md` fundamentando la adopción de Enums para dominios cerrados/regulados desacoplados con Gates/Policies de Laravel.
  4. **Repositorio de Documentación:** Publicación del repositorio privado [`Gabiota2806/centinela-docs`](https://github.com/Gabiota2806/centinela-docs) en GitHub con tags semánticos `v1.0.0` y `v1.1.0`.
  5. **Repositorio de Código Laravel (`Centinela`):** Creación del directorio hermano `../Centinela`, boilerplate limpio de Laravel 13 con Livewire 3, Breeze, TailwindCSS, `docker-compose.yml` para PostgreSQL 16 + PostGIS, Enum `UserRole` y Gates de autorización. Publicación del repositorio privado [`Gabiota2806/centinela`](https://github.com/Gabiota2806/centinela) con ramas `main` y `develop`.

---

## 🎯 Situación Actual del Proyecto
1. **Fase:** Plan de Trabajo formal cerrado e integrado al 100%, listo para revisión final y presentación a la cátedra.
2. **Aval Docente Confirmado:**
   - Cátedra TFI (Britez & Roig) aprobó la modalidad de *Propuesta de Innovación Tecnológica e Inventiva Propia* para la red de CAPS de Formosa Capital.
3. **Documentos Clave Disponibles:**
   - **`Plan de Trabajo/Plan_de_Trabajo_TIF.md`**: Documento formal completo con antecedentes, arquitectura distribuida Edge-to-Hub (Mermaid), matriz de 4 roles RBAC, resiliencia offline, requerimientos RF01 a RF12, RNF01 a RNF06, matriz de 8 Sprints (285 hs), Backlog de Jira, PERT/Gantt y articulación curricular.
   - **`Plan de Trabajo/Analisis_Entrevista_CAPS_Codda.md`**: Documento formal de relevamiento empírico y validación de requerimientos con el personal de salud del CAPS Dr. Luis María Codda (Barrio Bernardino Rivadavia / Lote 4).
   - **`Plan de Trabajo/Justificacion_Arquitectonica_Roles_Enum_SOLID.md`**: Justificación formal ante tribunal docente sobre la adopción de Enums nativos PHP 8.3 y desacoplamiento con Gates/Policies bajo principios SOLID y DDD.
   - **`Cuestionario_Roles_y_Arquitectura_Multitenant.md`**: Documento de debate grupal completado con los acuerdos técnicos de los 5 ejes.
   - **`Plan de Trabajo/Entrevista_Personal_Salud_CAPS.md`**: Instrumento formal de relevamiento de campo para el personal de salud de los CAPS de Formosa.
   - **`Plan de Trabajo/Formulario_Google_Relevamiento_CAPS.md`**: Plantilla unificada lista para copiar y pegar en Google Forms.
   - **Repositorio de Documentación:** [`Gabiota2806/centinela-docs`](https://github.com/Gabiota2806/centinela-docs) (Privado, con tags `v1.0.0` y `v1.1.0`).
   - **Repositorio de Código del Sistema:** [`Gabiota2806/centinela`](https://github.com/Gabiota2806/centinela) (Privado, ramas `main` y `develop`).

---

## 🔜 Próximos Pasos Inmediatos (Para continuar en la Notebook)
1. **Sincronización en la Notebook:**
   - En la carpeta de documentación (`Proyecto/`): ejecutar `git pull`.
   - En la carpeta de código (`Centinela/`): clonar o ejecutar `git pull origin develop`.
2. **Entorno Local en la Notebook:**
   - Levantar la base de datos local con `docker compose up -d` en `Centinela/`.
   - Ejecutar migraciones con `php artisan migrate`.
3. **Desarrollo del Sprint 2:**
   - Continuar con **T2.1** ([`CEN-11`](https://gabrielp2806.atlassian.net/browse/CEN-11)) y coordinar con Valeria (**T2.2**, maquetación Livewire/Tailwind) y Enrique (**T2.3** / **T2.4**, persistencia y diagrama ER).

---

## 💡 Acuerdos y Decisiones Técnicas Consolidadas
- **Arquitectura Global:** **Distribuida "Edge-to-Hub"**. Nodos periféricos on-premise en cada CAPS comunicados vía HTTPS REST API con un Hub Central ministerial.
- **Core Web Local (Edge):** **Laravel 13.x (PHP 8.3+)** con Livewire 3, Alpine.js, TailwindCSS y colas de sincronización asíncrona (*Laravel Queues / Outbox Pattern*) con reintentos automáticos (*Offline-First*).
- **Base de Datos Local & Central:** **PostgreSQL 16** local en cada CAPS para transaccionalidad clínica (datos identificatorios nunca salen a la WAN). **PostgreSQL 16 + PostGIS** central para ingesta analítica y cruce espacial con barrios de Formosa.
- **Seguridad e Ingesta:** Endpoint central `POST /api/v1/telemetry` en **FastAPI (Python 3.12)** con validación Pydantic y autenticación de nodos mediante API Key fija en cabecera (`X-CAPS-Key`).
- **Motor Analítico & Machine Learning:** **Python 3.12+ (FastAPI)** con **Scikit-Learn** (Random Forest / Detección de Anomalías) y **Pandas**.
- **Visualización Geoespacial Híbrida:** **Leaflet.js + OpenStreetMap + Capas GeoJSON** de barrios de Formosa Capital con mapas de calor y coropletas. Tablero ministerial completo y visor en modo lectura para personal de CAPS cuando hay red.
- **APIs Meteorológicas:** **Open-Meteo API** (datos meteorológicos de Formosa: -26.18, -58.17).
- **Protocolo Clínico de Triage:** **Sistema Manchester de Triage (MTS)** de 5 niveles por colores, como CDSS con **Clinical Override** (reclasificación manual justificada y auditoría inmutable en `triage_audit_logs`).
- **Aspectos Éticos y Sustentabilidad:** Privacidad por diseño (*Privacy by Design*) según Ley N° 25.326 y prácticas de Green Software.
- **Gestión Ágil:** 8 Sprints semanales (máximo 1 semana por Sprint) computando **95 horas por alumno (285 hs globales)**; tableros Kanban en Jira y repositorio GitHub bajo GitFlow.

---

## 📝 Bitácora de Sesiones

### Sesión 1 (11/09/2026 - PC Escritorio):
- Análisis completo de los 3 documentos iniciales de la cátedra.
- Definición del stack híbrido inicial y protocolo Manchester.
- Creación de `Cuestionario_Decisiones_Equipo.md`.
- Configuración del sistema de sincronización multiescritorio (`AGENTS.md`, `ESTADO_DEL_PROYECTO.md`, `FLUJO_DE_TRABAJO_DISPOSITIVOS.md`).
- Creación de `Plan de Trabajo/Guia_Conceptos_Clave_Plan_de_Trabajo.md`.

### Sesión 2 (18/09/2026 - PC Escritorio tras reunión grupal y consulta docente):
- Integración de las respuestas completas de `Cuestionario_Decisiones_Equipo.md`.
- Incorporación de la aprobación docente para la modalidad de *Inventiva Propia*.
- Selección definitiva de **PostgreSQL + PostGIS** y **Machine Learning con Scikit-learn**.
- Actualización de stack a **Laravel 13.x**.
- Adopción de regla estricta de Sprints semanales (máximo 1 semana por sprint).
- Integración del **Plan de Estudio 2024 de la TUP** (materias cursadas y planificaciones de Programación 3 y 4).
- Redacción y generación del documento formal completo: **`Plan de Trabajo/Plan_de_Trabajo_TIF.md`**.
- Incorporación del requerimiento de **Clinical Override y auditoría clínica inmutable** (RF11 y HU09) respetando la modificación manual de barrios del usuario.

### Sesión 3 (22/09/2026 - PC Escritorio):
- Análisis arquitectónico de roles y alcance institucional (multi-inquilino vs. monocentro).
- Creación de [`Cuestionario_Roles_y_Arquitectura_Multitenant.md`](file:///mnt/Datos/Datos/Documentos/TUP/Cuarto%20Cuatrimestre/TIF/Proyecto/Cuestionario_Roles_y_Arquitectura_Multitenant.md) estructurado en 5 ejes de discusión técnica para debate con Valeria y Maximiliano.
- Planificación para la actualización quirúrgica de RF01, RNF01, HU01 y arquitectura Mermaid en `Plan_de_Trabajo_TIF.md` tras el consenso del equipo.

### Sesión 4 (22/09/2026 - PC Escritorio):
- Entrevista de diseño técnico (`/grill-me`) sobre modelo de despliegue, offline-first y Ley 25.326.
- Definición de la **Arquitectura Distribuida Edge-to-Hub**: servidores locales físicos en cada CAPS (Laravel 13 + PostgreSQL 16) con cola asíncrona (Outbox Pattern) y envío de telemetría anonimizada a FastAPI central vía API Key (`X-CAPS-Key`).
- Aprobación del esquema de 4 roles (Admisión, Triage MTS, Médico y Autoridad Ministerial) con panel híbrido de visualización epidemiológica.
- Actualización de [`Cuestionario_Roles_y_Arquitectura_Multitenant.md`](file:///mnt/Datos/Datos/Documentos/TUP/Cuarto%20Cuatrimestre/TIF/Proyecto/Cuestionario_Roles_y_Arquitectura_Multitenant.md) con las opciones y notas de acuerdo unánimes.
- Actualización integral de [`Plan de Trabajo/Plan_de_Trabajo_TIF.md`](file:///mnt/Datos/Datos/Documentos/TUP/Cuarto%20Cuatrimestre/TIF/Proyecto/Plan%20de%20Trabajo/Plan_de_Trabajo_TIF.md) (RF01, RF12, RNF01, RNF06, diagrama Mermaid Edge-to-Hub, HU01 y HU06).

### Sesión 5 (19/10/2026 - Notebook):
- Diseño y generación del cuestionario híbrido para el personal de salud de CAPS (`Plan de Trabajo/Entrevista_Personal_Salud_CAPS.md`).
- Integración de preguntas clave sobre: dotación y roles por turno, envejecimiento de cola médica (pacientes verdes/azules que esperan de más), desacuerdos clínicos médico-enfermero (*Clinical Override*), derivaciones de emergencia (SIPEC), y propuestas de mejora adaptadas a restricciones burocráticas reales.
- Inclusión de guía para Google Forms con recomendación de preguntas obligatorias vs. opcionales y preservación del anonimato.
- Handoff para revisión y contraste conjunto con el agente de Valeria Budiño.

### Sesión 6 (27/10/2026 - PC Escritorio):
- **Verificación y Configuración de Jira:** Operación exitosa de credenciales vía Jira MCP Server en el proyecto `Centinela` (`CEN`, Tablero 102). Creación de Épicas `CEN-1` (Sprint 1) y `CEN-2` (Sprint 2).
- Carga de HU00 (`CEN-3`) y 6 subtareas (T1.1 a T1.6, `CEN-4` a `CEN-9`) asociadas al Sprint 1 (186), transicionadas a "Listo" (*Done*) y cierre formal del Sprint 1.
- Creación y activación de Sprint 2 (`187`, "Sprint 2: Repositorio y BD") con Historia HU01 (`CEN-10`) y subtareas T2.1 a T2.6 (`CEN-11` a `CEN-16`), dejando T2.1 en "En curso" (*In Progress*).
- **Limpieza de Jira y Asignación de Miembros:** Actualización de títulos eliminando nombres y horas del texto, asignando formalmente a cada integrante vía `accountId` (Valeria, Enrique, Gabriel) e imputando la estimación en el campo nativo de Story Points.
- **Extracción y Análisis de Relevamiento de Campo:** Integración con Google Sheets para procesar la entrevista al CAPS Dr. Luis María Codda (Barrio Bernardino Rivadavia / Lote 4).
- Generación de [`Plan de Trabajo/Analisis_Entrevista_CAPS_Codda.md`](file:///home/gabrielp2806/Documentos/TUP/Cuarto%20Cuatrimestre/TIF/Proyecto/Plan%20de%20Trabajo/Analisis_Entrevista_CAPS_Codda.md), convalidando empíricamente los 8 requerimientos principales (SIGHO 4.0, Ficha SFI, Clinical Override y Offline-First).
- **Versionado de Documentación:** Creación del repositorio Git local en `Proyecto/`, publicación del repositorio privado [`Gabiota2806/centinela-docs`](https://github.com/Gabiota2806/centinela-docs) en GitHub con tags semánticos: `v1.0.0` y `v1.1.0`.
- **Justificación Arquitectónica SOLID:** Redacción y versionado de [`Plan de Trabajo/Justificacion_Arquitectonica_Roles_Enum_SOLID.md`](file:///home/gabrielp2806/Documentos/TUP/Cuarto%20Cuatrimestre/TIF/Proyecto/Plan%20de%20Trabajo/Justificacion_Arquitectonica_Roles_Enum_SOLID.md) fundamentando la adopción de Enums para tipos de dominio cerrados desacoplados con Gates/Policies de Laravel.
- **Inicialización del Repositorio de Código (`Centinela`):** Creación del directorio hermano `../Centinela`, boilerplate limpio de Laravel 13 con Livewire 3, Breeze, TailwindCSS y `docker-compose.yml` para PostgreSQL 16 + PostGIS. Publicación del repositorio privado [`Gabiota2806/centinela`](https://github.com/Gabiota2806/centinela) bajo GitFlow (`main` y `develop`).




