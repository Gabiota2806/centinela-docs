# Cuestionario de Decisiones de Diseño y Planificación de Proyecto (TIF)
**Tecnicatura Universitaria en Programación – UTN FRRe (Extensión Áulica Formosa / IPP)**  
**Cátedra:** Trabajo Final Integrador  
**Docentes:** Mg. Federico Horacio Britez – Lic. Eduardo Roig  
**Equipo:** Valeria Budiño | Enrique Maximiliano González | Antonio Gabriel Pineda  
**Proyecto:** *Sistema de Gestión de Triage Digital y Alerta Temprana Epidemiológica para Centros de Atención Primaria de la Salud (CAPS)*  
**Fecha de reunión de equipo:** 11 de Septiembre de 2026  

---

## 📌 1. Estado de Situación y Acuerdos Preliminares

Antes de iniciar la discusión, resumimos los puntos ya definidos y alineados:
1. **Propuesta Aprobada:** La cátedra aprobó la propuesta orientada a Salud Pública y Epidemiología en Centros de Atención Primaria de la Salud.
2. **Arquitectura Base Híbrida Acordada:**
   - **Core Web (Gestión Operativa):** **Laravel** (con Laravel Breeze para autenticación y roles, y **Livewire / Alpine.js + TailwindCSS** para reactividad en tiempo real sin recarga de página).
   - **Motor Analítico & Epidemiológico:** **Python** (FastAPI o scripts con Pandas / Scikit-learn para procesamiento de datos, correlación con clima y alertas tempranas).
3. **Protocolo Clínico de Triage:**
   - Adopción del estándar internacional **Sistema Manchester de Triage (MTS)** de 5 niveles (🔴 Rojo: Inmediato, 🟠 Naranja: Muy urgente, 🟡 Amarillo: Urgente, 🟢 Verde: Estándar, 🔵 Azul: No urgente).

---

## 📋 2. Ejes de Decisión para la Reunión Grupal

> **Instrucciones para la reunión:**  
> Revisen cada pregunta en conjunto. Cada opción cuenta con una recomendación técnica y justificación. Marquen con una `[X]` la opción elegida o anoten los ajustes acordados.

---

### Eje 1: Flujo de Ingreso y Carga del Triage (UX & Operativa del CAPS)
*Responsable de referencia:* **Valeria Budiño** (Frontend & UX/UI) / **Gabriel Pineda** (Full Stack)

**Pregunta 1.1: ¿Quién realiza la carga de los datos del paciente y el triage en la sala de espera?**
- [] **Opción A (Recomendada): Flujo Asistido Principal + Autogestión Complementaria.**  
  - *Cómo funciona:* La recepcionista o enfermera de triage realiza la carga formal en ventanilla (garantiza datos correctos y contempla a personas mayores o sin smartphone). Se ofrece adicionalmente un código QR o pantalla táctil en sala de espera para que pacientes con smartphone puedan adelantar su precarga de síntomas.
  - *Ventajas:* Accesible para toda la población barrial de Formosa, sin excluir a quienes tengan brecha digital, pero modernizando la sala de espera.
- [x] **Opción B: Flujo Exclusivamente Asistido por Personal de Salud.**  
  - *Cómo funciona:* Solo el personal del CAPS (Mesa de Entradas o Enfermería de Triage) tiene acceso al formulario de clasificación.
  - *Ventajas:* Máxima rigurosidad clínica en la recolección de signos vitales (temperatura, tensión, saturometría).
- [] **Opción C: Flujo Centrado en el Paciente (Autogestión Web Móvil).**  
  - *Cómo funciona:* El paciente escanea un QR al entrar y llena todo el formulario de triage desde su celular.
  - *Riesgo:* Puede haber sesgos en la autoevaluación de gravedad y exclusión de pacientes sin conectividad.

*Acuerdo del equipo / Notas:*  
Decidimos quedarnos con la opción B para asegurar la integridad de los datos que se van a recolectar ya que la probabilidad de que los pacientes u otras personas que accedan mediante el QR carguen datos erroneos es muy alta, y esto haría la predicciones de los brotes estén perjudicados afectando uno de los principales objetivos del sistema.

---

**Pregunta 1.2: ¿Qué datos mínimos se deben solicitar al paciente en el Triage inicial?**
- [x] **Opción A (Recomendada): Ficha Rápida Epidemiológica.**  
  - *Datos:* DNI, Nombre y Apellido, Fecha de Nacimiento / Edad, Barrio de residencia (desplegable de barrios de Formosa Capital), Teléfono de contacto.
  - *Signos vitales rápidos:* Temperatura (°C), Frecuencia cardíaca o presión (opcional si es asistido).
  - *Cuestionario:* Motivo de consulta, lista de síntomas guía (árbol de decisión Manchester) y días de evolución del síntoma.
- [ ] **Opción B: Ficha Clínica Completa.**  
  - Incluye antecedentes médicos, alergias, medicación habitual, cobertura médica/obra social. (Nota: Puede ralentizar la cola de espera de guardia).

*Acuerdo del equipo / Notas:*  
Nos quedamos con la opción A con un poco de debate ya que también pensamos que es importante tener algunos datos de los antecedentes de los pacientes para que el médico que lo atienda pueda tener un mejor contexto al hacerlo y evitar los errores lo más que se pueda. Tenemos pensado hacer entrevistas a personales de la salud que trabajan justamente en este sector de las salitas.

---

### Eje 2: Motor Analítico Epidemiológico y Alertas Climáticas
*Responsables de referencia:* **Enrique Maximiliano González** (Backend & Data) / **Gabriel Pineda** (Analítica)

**Pregunta 2.1: ¿Qué patologías o síndromes priorizará el motor de alerta temprana en su primera versión (MVP)?**
- [x] **Opción A (Recomendada): Enfoque en Dengue (Síndrome Febril Inespecífico) + Virosis Respiratorias Agudas (Gripe/Bronquiolitis).**  
  - *Justificación:* El Dengue es una problemática sanitaria crítica y recurrente en Formosa y la región NEA. Las variables de temperatura alta (>25°C) y acumulados de precipitaciones (lluvias) tienen una correlación biológica directa con el ciclo del mosquito *Aedes aegypti*. Las virosis respiratorias se correlacionan con caídas de temperatura. Es de enorme valor para la salud pública local.
- [] **Opción B: Detección multivariable amplia (Enfermedades gastrointestinales, dermatológicas, etc.).**  
  - *Riesgo:* Requiere clasificación CIE-10 exhaustiva y dispersa el foco del modelo en 3 meses.

*Acuerdo del equipo / Notas:*  
Elejimos la opción A porque nos permité hacer que el sistema este terminado en el tiempo que tenemos, y estas patologías son las que más afectan a la región por lo que el sistema tendría un gran impacto en la sociedad. Pero queremos dejar el sistema preparado para poder seguir agregando patologías o enfermadades en las cuales podemos alertar de forma temprana sus brotes.

---

**Pregunta 2.2: ¿De dónde obtendremos los datos meteorológicos de Formosa Capital?**
- [x] **Opción A (Recomendada): Open-Meteo API.**  
  - *Por qué:* Es 100% gratuita para uso no comercial, no requiere tarjeta de crédito ni API Key compleja, ofrece datos históricos por coordenadas de Formosa Capital (-26.18, -58.17) y pronósticos diarios/horarios de temperatura y lluvia.
- [ ] **Opción B: WeatherAPI o OpenWeatherMap.**  
  - Requiere registro de API Key y tiene límites mensuales de consultas gratuitas.
- [ ] **Opción C: Dataset simulado / Datos históricos precargados del SMN.**  
  - Para pruebas offline o si no hay conexión a internet en el entorno de demostración.

*Acuerdo del equipo / Notas:*  
Nos quedamos con la opción A porque es muy buena y es gratuita, lo que nos deja un margen económico mejor y podemos usar ese capital en los servidores que vamos a necesitar para alojar el sistema de forma eficiente. El capital que tenemos es de nuestro bolsillo.

---

**Pregunta 2.3: ¿Cómo funcionará el algoritmo de alerta temprana en Python?**
- [ ] **Opción A (Recomendada): Modelo Basado en Reglas Epidemiológicas + Correlación Clima/Casos (Lag Temporal).**  
  - *Lógica:* Si en un barrio `X` se detecta un aumento del 30% en consultas por fiebre/dolor retroocular, y en los 7-14 días previos hubo precipitaciones > 30mm y temperatura media > 26°C (condiciones óptimas de eclosión del vector), se dispara automáticamente una **Alerta Amarilla / Naranja de Riesgo de Brote**.
  - *Ventaja:* Completamente explicable, científicamente fundamentado y viable de programar y defender ante el tribunal docente.
- [x] **Opción B: Modelo Predictivo de Machine Learning (Scikit-Learn: Regresión / Random Forest / Clasificador de Anomalías).**  
  - *Ventaja:* Destaca en la defensa del TIF en el área temática de Inteligencia Artificial.
  - *Desafío:* Requiere alimentar el modelo con un dataset sintético o histórico realista de casos de Formosa para entrenarlo.

*Acuerdo del equipo / Notas:*  
Elejimos la opción B ya que por más que sea mucho más complejo es una de nuestras propuestas más novedosas que implementamos en el sistema. Entendemos que la curva de aprendisaje es mucho más empinada pero estamos dispuestos a hacerlo para cumplir con lo innovador del sistema.

---

### Eje 3: Visualización Geoespacial (Mapas de Calor por Barrio)
*Responsable de referencia:* **Gabriel Pineda** (Full Stack & Analítica)

**Pregunta 3.1: ¿Qué tecnología utilizaremos para los mapas interactivos?**
- [x] **Opción A (Recomendada): Leaflet.js con OpenStreetMap + Leaflet.heat (o polígonos GeoJSON de barrios).**  
  - *Justificación:* Completamente Open Source, no consume créditos de Google Maps, es liviano, reactivo y permite colorear polígonos de barrios (Choropleth map) o pintar mapas de calor según densidad de casos febriles.
- [ ] **Opción B: Mapbox GL JS.**  
  - Muy vistoso visualmente, pero requiere registrar token de acceso y tiene cuotas de uso.

*Acuerdo del equipo / Notas:*  
Elejimos la opción A porque estuvimos investigando las tecnologías y la de esta opción cumple muy bien y es totalmente de código abierto y nos permite dejar el cápital para otros gastos y también no perdemos mucho tiempo con API key con límites.

---

**Pregunta 3.2: ¿Cómo delimitaremos los barrios de Formosa Capital?**
- [x] **Opción A (Recomendada): Archivo GeoJSON con los polígonos de los principales barrios de Formosa Capital.**  
  - (Ej.: Circuito Cinco, San Miguel, Bernardino Rivadavia, La Nueva Formosa, San Francisco, etc.). Obtenido de datos abiertos o delimitado vectorialmente para el proyecto.
- [ ] **Opción B: Puntos geográficos centrales (coordenadas lat/lng por centroide de barrio).**  
  - Más simple si no se consiguen todos los polígonos exactos.

*Acuerdo del equipo / Notas:*  
Nos quedamos con la opción A porque además de ser gratuita se lleva muy bien con la tecnología de mapas interactivos que elejimos previamente, y hay muchos casos en internet en donde lo usan convinandolos.

---

### Eje 4: Base de Datos, Seguridad y Aspectos Éticos (Unidad 5 de la Cátedra)
*Responsables:* Todo el equipo

**Pregunta 4.1: ¿Qué gestor de Base de Datos principal usaremos?**
- [ ] **Opción A (Recomendada): MySQL / MariaDB (Relacional).**  
  - *Justificación:* Es la tecnología nativa estándar con Laravel Eloquent ORM. Garantiza integridad referencial estricta (pacientes, usuarios, turnos, logs clínicos, roles Spatie) y cumple perfectamente con los contenidos de Base de Datos de la TUP.
- [x] **Opción B: PostgreSQL.**  
  - Excelente si se quiere usar PostGIS para consultas geoespaciales avanzadas en SQL.
- [ ] **Opción C: SQLite.**  
  - Solo recomendada para prototipo rápido local o testing de unidad.

*Acuerdo del equipo / Notas:*  
elejimos la opción B porque PostgreSQL con su herramienta de consultas geoespaciales nos va a ayudar a obtener mejores resultados en el mapa y será mucho más eficiente que el uso de MySQL o MariaDB.

---

**Pregunta 4.2: ¿Cómo abordaremos la confidencialidad médica y la Ley 25.326 de Protección de Datos Personales?**
- [ ] **Estrategia Recomendada para el informe:**
  - **Separación de capas:** Los datos identificatorios del paciente (DNI, nombre) solo son accesibles por el personal asistencial del CAPS.
  - **Capa analítica anonimizada:** El motor de Python y los mapas de calor solo consumen datos disociados/anonimizados (ej: `id_barrio`, `rango_etario`, `sintoma_reportado`, `fecha`), sin exponer información sensible individual.
  - **Green Software / Sustentabilidad:** Consultas optimizadas e indexadas para minimizar huella de cómputo y consumo de energía en el servidor.

*Acuerdo del equipo / Notas:*  
En este caso no hay opciones para elejir pero estamos de acuerdo con forma de repetar la confidencialidad y la protección de los datos personales.

---

### Eje 5: Planificación de Horas (95 hs por alumno = 285 hs) y Sprints
*Requerimiento formal de la Cátedra: Plantilla de Plan de Trabajo*

La cátedra exige computar exactamente **95 horas por alumno** (Total: **285 horas** para el equipo de 3). Proponemos estructurarlo en **4 Sprints de desarrollo** dentro del cronograma:

| Sprint / Etapa | Foco Principal | Carga Estimada por Alumno | Entregables Clave |
| :--- | :--- | :---: | :--- |
| **Sprint 1: Análisis, Diseño & Arquitectura** | Modelado de BD, diseño UX/UI en Figma, setup de repositorios Laravel/Python, configuración de Jira. | ~20 hs c/u | Esquema relacional, wireframes validados, boilerplate funcional con autenticación Breeze y roles. |
| **Sprint 2: Core Operativo de Triage** | Formulario Manchester interactivo, lógica de reglas clínicas, cola de atención y dashboard médico en tiempo real. | ~25 hs c/u | Módulo de ingreso de pacientes, asignación automática de prioridad MTS (colores), panel médico para llamar turnos. |
| **Sprint 3: Módulo Analítico & Geoespacial** | Microservicio Python, consumo de API climática, algoritmo de correlación de brotes, mapa de calor Leaflet por barrios. | ~25 hs c/u | API en Python funcionando, cruce de datos epidemiológicos con lluvia/temperatura, mapa dinámico de Formosa. |
| **Sprint 4: Testing, Refinamiento & Documentación** | Pruebas integrales (QA), manual de usuario, informe final bajo normas APA, preparación de video y defensa. | ~25 hs c/u | Sistema testeado sin bugs críticos, métricas de rendimiento (Green Software), repositorio GitHub con releases e informe formal listo. |
| **TOTAL** | | **95 hs x 3 = 285 hs** | **Proyecto Completo y Defendido** |

- ¿Están de acuerdo con este esquema de 4 Sprints y distribución de 95 horas para volcarlo a la plantilla del Plan de Trabajo?
  - `[] Sí, aprobado`
  - `[x] Proponer ajustes en la reunión`
No queremos tener Sprints con periodos muy largos porque dificulta el control constante y se pierdo la metodología de trabajo Ágil que es importante en el desarrollo de software. Pero dejemos la parte de los Sprints para cuando tengamos todo el resto armado.
---

### Eje 6: Planteo para la Clase del Martes con los Profesores (Britez y Roig)
*Tema pendiente:* Vinculación institucional / Lugar de realización

Para la clase del martes, se recomienda llevar una postura clara:
- **Estrategia A (Recomendada para plantearles a los docentes):**  
  Presentar el proyecto como una **Propuesta de Innovación Pública e Inventiva Propia** basada en la realidad de la red de CAPS de Formosa Capital (usando datos geoespaciales y meteorológicos reales de la ciudad). Consultarle a los profesores si es suficiente con esta modalidad (que está contemplada en el programa analítico) o si la cátedra exige gestionar una nota formal / tutor con un CAPS puntual (como el Centro de Salud San Antonio o el Hospital Distrital 8).

*Notas para el martes:*  
Hablamos con los profesores y nos dejaron presentar el proyecto como una Propuesta de innovación Pública e Inventiva Propia lo que nos saca la carga de buscar un CAPS puntual y tener que gestionar los documentos de convenio con el mismo.

---

## 🚀 3. Siguientes Pasos al finalizar la reunión de hoy:
1. Marcar las opciones elegidas en este archivo.
2. Tras la reunión, procederemos a redactar y completar directamente el archivo `Plan de Trabajo/plantillaDePlanDeTrabajo.md` con todos los cuadros, requerimientos, arquitectura, backlog de Jira e historias de usuario listas para presentar a los docentes.
