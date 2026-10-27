# 📊 Estado Vivo del Proyecto (Memory Ledger)
> Este archivo mantiene la sincronización de contexto y decisiones entre la **PC de Escritorio** y la **Notebook**. Se actualiza al final de cada sesión de trabajo.

---

## 📅 Última Actualización (Sesión 5)
- **Fecha y Hora:** 19 de Octubre de 2026 – 15:52
- **Dispositivo emisor:** Notebook (Gabriel Pineda)
- **Hito alcanzado:** Elaboración y consolidación de la **Guía de Entrevista y Cuestionario Híbrido para Personal de Salud de CAPS** (`Plan de Trabajo/Entrevista_Personal_Salud_CAPS.md`). Estructurado en 5 bloques temáticos (17 preguntas abiertas con justificación técnica) listo para volcar a Google Forms o aplicar en entrevistas semiestructuradas, con foco en envejecimiento de colas, turnos de personal, derivaciones SIPEC, trazabilidad y trabas burocráticas del sistema provincial. El documento queda preparado para su revisión y cruce de feedback con el agente de Valeria Budiño.

---

## 🎯 Situación Actual del Proyecto
1. **Fase:** Plan de Trabajo formal cerrado e integrado al 100%, listo para revisión final y presentación a la cátedra.
2. **Aval Docente Confirmado:**
   - Cátedra TFI (Britez & Roig) aprobó la modalidad de *Propuesta de Innovación Tecnológica e Inventiva Propia* para la red de CAPS de Formosa Capital.
3. **Documentos Clave Disponibles:**
   - **`Plan de Trabajo/Plan_de_Trabajo_TIF.md`**: Documento formal completo con antecedentes, arquitectura distribuida Edge-to-Hub (Mermaid), matriz de 4 roles RBAC, resiliencia offline, requerimientos RF01 a RF12, RNF01 a RNF06, matriz de 8 Sprints (285 hs), Backlog de Jira, PERT/Gantt y articulación curricular.
   - **`Cuestionario_Roles_y_Arquitectura_Multitenant.md`**: Documento de debate grupal completado con los acuerdos técnicos de los 5 ejes.
   - **`Plan de Trabajo/Entrevista_Personal_Salud_CAPS.md`**: Instrumento formal de relevamiento de campo para el personal de salud de los CAPS de Formosa.
   - **`Plan de Trabajo/Formulario_Google_Relevamiento_CAPS.md`**: Plantilla unificada lista para copiar y pegar en Google Forms (preguntas integradas de Valeria adaptadas a cuestionario anónimo autoadministrado).

---

## 🔜 Próximos Pasos Inmediatos
1. Cargar el backlog formal de Historias de Usuario (HU01 a HU09) y tareas en los tableros Kanban de Jira Software (general e individual).
2. Coordinar con Valeria (y su agente) la versión final pulida del cuestionario para montar en Google Forms y enviar a la enfermera de contacto.
3. Presentación formal del Plan de Trabajo a los docentes Mg. Federico Britez y Lic. Eduardo Roig para la aprobación definitiva del TFI.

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


