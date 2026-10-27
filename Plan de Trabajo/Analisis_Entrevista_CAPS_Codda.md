# 📋 Informe de Relevamiento de Campo y Validación Clínica
## Análisis de Entrevista a Personal de Salud – CAPS "Dr. Luis María Codda"

---

## 📌 Control de Versiones y Revisiones del Documento

| Versión | Fecha | Autor(es) | Descripción del Cambio / Hito |
| :---: | :---: | :--- | :--- |
| **v1.0.0** | 19/10/2026 | Gabriel Pineda, Valeria Budiño | Diseño inicial de la guía y formulario de entrevista para CAPS. |
| **v1.1.0** | 27/10/2026 | Gabriel Pineda, Valeria Budiño, Enrique González | Consolidación, transcripción analítica y cruce de validación empírica con la arquitectura del sistema Centinela. |

---

## 1. Contexto Institucional y Metodología de Relevamiento

En el marco del **Trabajo Final Integrador (TFI)** de la Tecnicatura Universitaria en Programación (UTN FRRe – Extensión Áulica Formosa) y como parte de las actividades del **Sprint 1 (Relevamiento, Análisis de Dominio y Diseño Arquitectónico)**, se implementó el instrumento de recolección de datos de campo estructurado en `Plan de Trabajo/Entrevista_Personal_Salud_CAPS.md`.

* **Establecimiento Relevado:** **Centro de Salud "Dr. Luis María Codda"** (CAPS de referencia del Distrito Sanitario N° 1).
* **Ubicación Territorial:** Barrio Bernardino Rivadavia (Lote 4), Formosa Capital.
* **Fecha y Hora de Respuesta:** 21 de Octubre de 2026 – 21:15:49 hs.
* **Informante Clave:** Profesional del servicio de enfermería de guardia activa.
* **Medio de Recolección:** Formulario Google autoadministrado con exportación a Google Sheets.

---

## 2. Ficha Operativa del CAPS Relevado

* **Dotación del Personal por Turno:** **9 integrantes** (administrativos, médicos, enfermeros, odontólogos y personal de farmacia).
* **Distribución de Carga:** El servicio de **enfermería** es el nodo operativo más sobrecargado; realiza múltiples tareas críticas de forma paralela (recepción de pacientes, pre-consulta, controles antropométricos, registros en papel, carga informática en SIGHO, curaciones y derivaciones).
* **Volumen de Pacientes:** 
  * Guardia habitual o día moderado: **~35 pacientes**.
  * Días de alta concurrencia o brotes epidémicos: **Se duplica el volumen habitual**, generando situaciones de saturación física de la sala de espera.

---

## 3. Análisis Pregunta por Pregunta y Hallazgos de Campo

### Eje I: Circuito de Admisión y Registro de Pacientes
* **Declaración del Personal:**
  > *"Es el servicio de enfermería quien los recibe, evalúa el cuadro para identificar si es una urgencia o una emergencia sanitaria. Se solicita el domicilio exacto para identificar el centro de salud que le corresponda por área programática y de esta manera fomentar que su continuidad de tratamiento lo realice allí."*
* **Análisis Técnico:**
  1. A diferencia de un hospital de tercer nivel con mesa de entrada administrativa independiente, en el CAPS la enfermería realiza la recepción y la primera evaluación simultáneamente.
  2. La solicitud del **domicilio exacto** no es un dato accesorio: es fundamental para la adscripción territorial por **Área Programática**. Esto convalida el diseño de nuestro selector georreferenciado normalizado con IDs de PostGIS (`RF02`, `HU02`).

### Eje II: Convivencia de Sistemas Digitales y Registro en Papel (El Problema de la Doble Carga)
* **Declaración del Personal:**
  > *"Actualmente se utiliza un sistema virtual llamado SIGHO 4.0 el cual está conectado con todos los centros de salud de provincia. Ahí se registran las atenciones de tal manera que se realiza una HC virtual. Los registros diarios de la guardia si se realiza en formato papel y en el sistema SIGHO."*
  > *(Ante cortes de luz o red)*: *"Se continúan los registros en papel y una vez que vuelve la luz o el sistema se deben cargar todos al sistema."*
* **Análisis Técnico:**
  1. **SIGHO 4.0** es el sistema provincial de historia clínica. Sin embargo, no resuelve la dinámica en tiempo real de la guardia ni la resiliencia offline.
  2. Existe una **doble carga obligatoria** (papel + SIGHO) que genera estrés y desgaste burocrático.
  3. Esto valida al 100% nuestra arquitectura **Edge-to-Hub Offline-First**: el nodo local en CAPS (Laravel + SQLite/PostgreSQL) permite continuar registrando en la computadora local aunque no haya internet provincial, y la sincronización asíncrona (*Outbox Pattern*) evita la doble carga manual posterior.

### Eje III: Protocolo Manchester de Triage y Toma de Signos Vitales
* **Declaración del Personal:**
  > *"Generalmente es enfermería quien determina, porque es quien recibe a los pacientes y logra evaluar su condición de salud previamente a la revisión del médico. Basándonos en la clasificación del triage. Si llega una persona con dolor precordial, dificultad respiratoria, sudoración excesiva es prioridad para el control a diferencia de una persona con un cuadro gripal."*
  > *(Sobre protocolo escrito)*: *"No lo tenemos por escrito, pero es de completo conocimiento para el servicio."*
  > *(Sobre signos vitales)*: *"A todos! Inclusive los controles antropométricos. Se registran en planillas de registros de enfermería diaria y en el sistema SIGHO. Suele completarse el trabajo, con mayor número de estrés y tensión pero se completa."*
* **Análisis Técnico:**
  1. La clasificación actual es **empírica y no protocolizada formalmente por escrito**, lo que introduce riesgos de discrecionalidad y error humano. La adopción formal del **Sistema Manchester de Triage (MTS)** en 5 colores brindará respaldo técnico-legal determinístico (`RF03`).
  2. La toma obligatoria de signos vitales a todos los pacientes justifica una interfaz ágil de carga en 1 pantalla (tensión arterial, frecuencia cardíaca, temperatura, saturometría y dolor).

### Eje IV: Envejecimiento de Colas y Clima en Sala de Espera
* **Declaración del Personal:**
  > *(Sobre quejas)*: *"Con bastante frecuencia suelen acercarse a preguntar asumiendo que es responsabilidad de enfermería apresurar al médico."*
  > *(Sobre pacientes leves)*: *"Deben quedar esperando. Las urgencias son prioridades."*
  > *(Sobre monitor de turnos)*: *"Podría funcionar. De esta manera podrían notar qué tan próximo están."*
* **Análisis Técnico:**
  1. La falta de visibilidad del orden de atención genera ansiedad e interrupciones constantes al personal de enfermería.
  2. Se confirma la hipótesis del **envejecimiento de colas** (pacientes verdes y azules que esperan horas).
  3. El diseño del **Monitor de Sala de Espera anónimo** por turnos y códigos de colores MTS (`RF04`, `HU03`) resolverá de raíz la opacidad percibida por los pacientes sin vulnerar la privacidad médica (Ley N° 25.326).

### Eje V: Discrepancias Clínicas y Clinical Override
* **Declaración del Personal:**
  > *(Sobre desacuerdos médico-enfermería)*: *"Sí, muy a menudo. Generalmente se termina haciendo lo que el médico considere. Porque enfermería sin indicación médica no puede realizar algunos procedimientos."*
* **Análisis Técnico:**
  1. Confirma contundentemente la necesidad del requerimiento **`RF11` y `HU09` (Clinical Override)**: el médico debe poder reclasificar el nivel Manchester asignado por enfermería o el sistema, pero con **justificación obligatoria (rápida o diferida)** y trazabilidad inmutable en `triage_audit_logs`.
  2. Garantiza la supremacía del criterio médico sin perder la auditoría del proceso.

### Eje VI: Vigilancia Epidemiológica de Dengue y Notificación Ministerial
* **Declaración del Personal:**
  > *(En temporada de calor/dengue)*: *"Se trabaja el doble. Mucha concurrencia."*
  > *(Sobre notificación)*: *"Se completa una ficha, llamada Síndrome febril inespecífico SFI. La cual solicitan para la realización del laboratorio para confirmar o descartar."*
* **Análisis Técnico:**
  1. Incorporación del término técnico oficial: **Ficha de Síndrome Febril Inespecífico (SFI)**.
  2. La carga manual en papel de la ficha SFI en días de saturación es el principal cuello de botella burocrático.
  3. El subsistema analítico de *Centinela* (FastAPI + Pandas + Scikit-Learn) permite generar la telemetría agregada de casos febriles y correlacionarla con lluvias (Open-Meteo) de forma automatizada, ahorrando valioso tiempo al personal sanitario.

### Eje VII: Derivaciones SIPEC
* **Declaración del Personal:**
  > *"Actualmente existe un protocolo de derivación, no se puede realizar la derivación solo llamando al SIPEC. Y sí, todo queda registrado en cuaderno de novedades de enfermería y en sistema SIGHO."*
* **Análisis Técnico:**
  1. Se convalida la inclusión de campos de derivación asistida a hospitales de referencia (Hospital Central, Distrital 8, Madre y Niño) en el módulo de egreso médico (`RF05`).

---

## 4. Matriz de Validación de Requerimientos del Sistema

| Requerimiento en Plan de Trabajo | Estado según Relevamiento Empírico | Observación de Campo |
| :--- | :---: | :--- |
| **RF01: Matriz RBAC de 4 Roles** | **Confirmado** | Enfermería, médicos y administrativos conviven en el centro; enfermería requiere acceso a admisión y signos vitales. |
| **RF02: Admisión con Georreferenciación Barrial** | **Confirmado Crítico** | El domicilio exacto es mandatorio para la delimitación por área programática. |
| **RF03: Clasificación Manchester MTS** | **Confirmado Crítico** | El triage se realiza por conocimiento empírico sin protocolo escrito; requiere estandarización en 5 colores. |
| **RF04: Monitor de Sala de Espera Anónimo** | **Confirmado Muy Favorable** | Calmará la ansiedad del paciente que hoy interrumpe permanentemente a enfermería. |
| **RF05: Cierre Diagnóstico y Derivación** | **Confirmado** | Necesidad de registrar sospechas febriles (SFI) y constancia de derivación SIPEC. |
| **RF06: Telemetría Febril y Clima** | **Confirmado** | En picos de dengue se duplica la demanda; la automatización evitará la carga manual de fichas SFI. |
| **RF11: Clinical Override Auditado** | **Confirmado Crítico** | Ocurre *"muy a menudo"*; el médico prevalece pero debe quedar registrado en bitácora inmutable. |
| **RNF01: Resiliencia Offline (Edge-to-Hub)** | **Confirmado Vital** | Ante caídas de red o cortes eléctricos, la doble carga papel-sistema es la mayor fuente de estrés y demora. |

---

## 5. Directivas de Implementación para el Sprint 2

A partir de los resultados de este relevamiento de campo, se establecen las siguientes directivas directas para la arquitectura y modelado del Sprint 2:
1. **Esquema de Base de Datos (T2.4):** 
   * Incluir tabla `barrios` con soporte PostGIS y relación al área programática del CAPS.
   * Modelar tabla `triage_records` con campos antropométricos completos (peso, talla, tensión, temperatura, saturometría, pulso).
   * Incorporar tabla inmutable `triage_audit_logs` para el registro de discrepancias y *Clinical Override*.
2. **Cola de Sincronización Asíncrona (T2.1 / T2.2):**
   * Priorizar la robustez del *Outbox Pattern* local para garantizar que ningún dato cargado durante una desconexión o corte eléctrico se pierda o requiera retrabajo manual.
