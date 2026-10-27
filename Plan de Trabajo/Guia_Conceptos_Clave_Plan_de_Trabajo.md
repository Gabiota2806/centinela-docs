# 🧭 Guía de Conceptos Clave para el Plan de Trabajo y Reunión de Equipo
**Tecnicatura Universitaria en Programación – UTN FRRe (Extensión Áulica Formosa / IPP)**  
**Cátedra:** Trabajo Final Integrador (TIF)  
**Docentes:** Mg. Federico Horacio Britez – Lic. Eduardo Roig  
**Equipo:** Valeria Budiño | Enrique Maximiliano González | Antonio Gabriel Pineda  
**Proyecto:** *Sistema de Gestión de Triage Digital y Alerta Temprana Epidemiológica para Centros de Atención Primaria de la Salud (CAPS)*  
**Ubicación:** Carpeta `Plan de Trabajo/` (Junto a `plantillaDePlanDeTrabajo.md`)

---

## 📌 Introducción
Este documento recopila los **5 puntos estratégicos** que todo el equipo debe tener claros para completar con éxito la `plantillaDePlanDeTrabajo.md` y desenvolverse con fluidez tanto en las reuniones internas de equipo como en las clases y revisiones con los profesores.

---

## 1. La Estructura de la Plantilla: Los 4 Bloques Clave
La plantilla oficial exigida por la cátedra se articula en cuatro áreas principales:

1. **El Problema y la Solución:**
   - **Problema:** Sobrecarga y tiempos de espera desorganizados en las salas de espera de los CAPS barriales; falta de herramientas digitales para priorizar urgencias; detección tardía de brotes de dengue o virosis respiratorias cuando el pico ya colapsó el centro de salud.
   - **Solución:** Plataforma web con triage clínico sistematizado que ordena la atención en tiempo real según gravedad y un motor analítico que cruza consultas barriales con datos climáticos para emitir alertas preventivas.
2. **Cuadro de Tecnologías y Reparto de Roles:**
   - **Valeria Budiño:** Frontend & UX/UI (diseño responsive en TailwindCSS, módulo interactivo de triage en Blade/Livewire, portal administrativo).
   - **Enrique Maximiliano González:** Backend & Arquitectura de Datos (migraciones y modelos MySQL, APIs RESTful en Laravel, integración de servicios y motor Python).
   - **Antonio Gabriel Pineda:** Full Stack, Analítica Geoespacial & QA (dashboard médico interactivo, integración de mapas Leaflet.js por barrios de Formosa, testing integral y control de calidad).
3. **Cómputo Matemático de Horas (95 hs x 3 = 285 hs):**
   - La cátedra exige exactamente 95 horas formales de dedicación por cada estudiante. Se organizan en **4 Sprints de desarrollo** (~24 horas por alumno por sprint).
4. **Historias de Usuario (Backlog) y Plan de Sprints:**
   - Requerimientos desglosados en formato ágil para su posterior seguimiento en Jira y GitHub.

---

## 2. Términos y Metodologías Ágiles que Exige la Cátedra
Para hablar el mismo lenguaje técnico que los profesores Britez y Roig y completar los cuadros correspondientes:

* **Historias de Usuario (HU):** Estructura estándar para describir funcionalidades desde la perspectiva del usuario final:
  > *“Como [rol del usuario], quiero [acción o funcionalidad] para [beneficio o resultado esperado].”*  
  *Ejemplo:* *“Como médico de guardia, quiero visualizar la cola de espera clasificada por código de color Manchester para atender con prioridad inmediata a los casos más graves.”*
* **Criterios de Aceptación:** Conjunto de condiciones verificables que determinan cuándo una tarea está completamente terminada (*Definition of Done*).
  *Ejemplo:* *“El ticket emitido al paciente debe incluir número de turno, color Manchester asignado, tiempo máximo de espera sugerido y estar registrado en la base de datos sin errores.”*
* **Diagrama de PERT vs. Diagrama de Gantt:**
  * **PERT (Program Evaluation and Review Technique):** Grafo de red que muestra las dependencias técnicas y el camino crítico (*ejemplo: no se puede pintar el mapa de calor sin antes tener el endpoint de datos agregados por barrio*).
  * **Gantt:** Cronograma temporal de barras que muestra las semanas y fechas de inicio/fin de cada etapa o sprint.
* **Gestión en Jira:**
  * La cátedra exige un **Tablero Kanban general del proyecto** y un **Tablero Kanban individual por cada alumno** (o vistas personalizadas por responsable).
* **Gestión en GitHub:**
  * Repositorio con control de versiones (GitFlow: ramas `main`, `develop` y ramas de características `feature/*`), registro de incidencias (*GitHub Issues*) y lanzamientos etiquetados (*Releases/Tags*).

---

## 3. El Corazón Clínico y Epidemiológico: Manchester + Dengue y Clima
Los fundamentos técnicos que dan valor académico al trabajo:

* **¿Por qué el Sistema Manchester de Triage (MTS)?:**
  - Es el estándar clínico de clasificación de 5 niveles adoptado en los principales centros de salud y hospitales de Argentina y el mundo:
    - 🔴 **Rojo (Nivel 1):** Inmediato / Reanimación (0 min).
    - 🟠 **Naranja (Nivel 2):** Muy urgente (10–15 min).
    - 🟡 **Amarillo (Nivel 3):** Urgente (hasta 60 min).
    - 🟢 **Verde (Nivel 4):** Poco urgente / Estándar (hasta 120 min).
    - 🔵 **Azul (Nivel 5):** No urgente / Administrativo o control (hasta 240 min).
  - *Ventaja académica:* No inventamos un algoritmo empírico; aplicamos un árbol de decisión clínico estandarizado y científicamente validado.
* **¿Por qué correlacionar Consultas Barriales con el Clima?:**
  - **Dengue (Síndrome Febril Inespecífico):** El mosquito vector (*Aedes aegypti*) responde a condiciones meteorológicas exactas: lluvias acumuladas seguidas de temperaturas medias > 25°C disparan la eclosión de huevos en recipientes con agua estancada. Existe un retardo (*lag*) biológico de 7 a 14 días entre las lluvias y la aparición de casos en la salita médica.
  - **Virosis Respiratorias (Gripe / Neumonía):** Se correlacionan de forma inversa con caídas bruscas de temperatura.
  - Al cruzar los datos de las consultas de triage geolocalizadas por barrio con la **API meteorológica abierta (Open-Meteo)**, el sistema alerta al epidemiólogo o director del CAPS antes de que el brote se propague.

---

## 4. Aspectos Éticos, Legales y Green Software (Unidad 5 del Programa)
Requisitos curriculares clave para el marco normativo del informe:

* **Ley Nacional N° 25.326 de Protección de Datos Personales (Habeas Data):**
  - **Separación de capas:** Los datos personales sensibles (nombre, apellido, DNI) solo residen en la base de datos relacional para el uso clínico en la sala de atención médica.
  - **Capa analítica disociada/anonimizada:** El motor de Python y los mapas de calor consumen únicamente información disociada por barrio (`id_barrio`, `grupo_etario`, `sintoma_reportado`, `fecha`), imposibilitando la reidentificación de los pacientes.
* **Green Software (Software Sustentable y Eficiente):**
  - Arquitectura optimizada con índices en MySQL para minimizar tiempos de CPU.
  - Consumo en caché de datos climáticos (para evitar peticiones redundantes a la API externa).
  - Reducción de la huella de carbono digital mediante código limpio y eficiente.

---

## 5. Estrategia respecto al "Lugar de Realización / Tutor de Empresa"
Cómo plantear y resolver este punto sin bloquear el avance del trabajo:

* **Contemplado en el programa analítico:** La fundamentación del programa de TIF señala expresamente que los proyectos pueden realizarse *"de acuerdo a las especificaciones de un cliente real o de su inventiva propia"*.
* **Postura del equipo:**
  - El proyecto se diseña para la red de **Centros de Atención Primaria de la Salud (CAPS) de Formosa Capital**, contemplando barrios y condiciones climáticas reales de nuestra ciudad.
  - En la clase de consulta con los docentes Britez y Roig se consultará si la cátedra prefiere mantenerlo como **Propuesta de Innovación Pública / Inventiva Propia** o si se debe gestionar un convenio formal con un CAPS específico (ej. Hospital Distrital 8 o Centro de Salud San Antonio).
  - Esta duda no impide completar el 90% restante del Plan de Trabajo (arquitectura, requerimientos, horas, cronograma e historias de usuario).

---

## 🔗 Documentos de Consulta Rápida
- 📄 **Plantilla oficial a completar:** `Plan de Trabajo/plantillaDePlanDeTrabajo.md`
- 📋 **Cuestionario con opciones para la reunión:** `Cuestionario_Decisiones_Equipo.md`
- 📊 **Estado vivo y memoria del proyecto:** `ESTADO_DEL_PROYECTO.md`
- 🔄 **Guía de sincronización entre PC y Notebook:** `FLUJO_DE_TRABAJO_DISPOSITIVOS.md`
