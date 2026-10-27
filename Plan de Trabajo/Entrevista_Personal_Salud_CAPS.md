# 📋 Guía de Entrevista y Cuestionario para Personal de Salud de CAPS
**Proyecto TFI:** Sistema de Gestión de Triage Digital y Alerta Temprana Epidemiológica para Centros de Atención Primaria de la Salud (CAPS)  
**Institución:** UTN – Facultad Regional Resistencia | Extensión Áulica Formosa Capital (Instituto Politécnico Formosa)  
**Equipo de Proyecto:** Antonio Gabriel Pineda, Valeria Budiño, Enrique Maximiliano González  
**Modalidad de Aplicación:** Híbrida (Formulario web / Google Forms con preguntas abiertas de desarrollo o Entrevista semiestructurada presencial/telefónica).

---

## 🎯 Objetivo del Instrumento
Recopilar información primaria y directa del personal de salud (enfermería, médicos de guardia y personal administrativo) que se desempeña en los Centros de Atención Primaria de la Salud (CAPS) de Formosa. 

El propósito es:
1. Mapear el flujo operativo real del paciente desde su arribo hasta la atención médica o derivación.
2. Identificar los principales cuellos de botella, fuentes de fricción y sobrecarga administrativa en salas de espera.
3. Contrastar y validar los requerimientos de software planificados (Triage Manchester, arquitectura Edge-to-Hub Offline-First, visor de sala de espera anónimo, Clinical Override y telemetría epidemiológica barrial).

---

## 📌 Mensaje de Presentación (Encabezado para Google Forms o Apertura Oral)

> *"¡Hola! Somos estudiantes de la Tecnicatura Universitaria en Programación de la UTN – Extensión Áulica Formosa (Instituto Politécnico Formosa). Estamos desarrollando nuestro Trabajo Final Integrador con el objetivo de diseñar una herramienta tecnológica que ayude a organizar el flujo de atención en salas de espera y agilizar el trabajo diario en los CAPS de nuestra provincia.*
>
> *Queremos conocer de primera mano la realidad cotidiana de quienes están en la trinchera de la salud pública: sus tiempos, sus dificultades reales y cómo manejan la demanda diaria. Tus respuestas son totalmente anónimas y confidenciales, y nos serán de enorme valor para que la propuesta se adapte a lo que verdaderamente necesitan en el centro.*
>
> *¡Muchísimas gracias por tu tiempo y colaboración!"*

---

## 📝 Banco de Preguntas Estructuradas por Bloques Temáticos

### Bloque 1: Contexto, Dotación de Personal y Funciones por Turno
*Finalidad del bloque: Conocer el volumen asistencial del centro, la capacidad humana real del CAPS y cómo se distribuyen las responsabilidades en el día a día.*

1. **¿En qué CAPS o barrio trabajás actualmente y cuántos pacientes estimás que atienden en una guardia habitual?**
   - *Objetivo técnico:* Dimensionar el volumen de transacciones diarias que soportará el nodo local (PostgreSQL Edge) según se trate de un centro de alta demanda (ej. Circuito Cinco) o de una sala barrial intermedia.

2. **¿Cuántas personas trabajan aproximadamente por turno en tu sala y qué función cumple cada una?** *(Por ejemplo: cantidad de médicos, enfermeros, personal de mesa de entrada/estadística, farmacia, etc.)*
   - *Objetivo técnico:* Validar si los 4 roles definidos en el sistema (Mesa de Entrada, Triage/Enfermería, Médico, Autoridad) operan por separado o si el personal de enfermería cumple múltiples roles simultáneamente.

3. **Cuando un paciente llega a la sala, ¿quién lo recibe habitualmente y qué datos se le solicitan en ese primer contacto? ¿Suelen registrar el barrio exacto de donde proviene?**
   - *Objetivo técnico:* Corroborar la disponibilidad del dato de residencia territorial del paciente para alimentar las capas geoespaciales (GeoJSON/PostGIS) y la correlación barrial.

---

### Bloque 2: Admisión, Historias Clínicas y Dinámica de la Sala de Espera
*Finalidad del bloque: Analizar la gestión documental inicial, la asignación de turnos y los motivos de quejas o conflictos en la sala.*

4. **En cada consulta espontánea, ¿el paciente ya cuenta con una historia clínica en papel que se busca en el archivo en el momento, o se abre una ficha en blanco/hoja de guardia?**
   - *Objetivo técnico:* Identificar los tiempos muertos asociados a la búsqueda documental en papel y definir el alcance de la ficha médica digital en el MVP.

5. **¿Cómo se determina hoy el orden en que los pacientes pasan al consultorio médico?** *(¿Por orden de llegada estricto, por entrega de numeritos, a criterio del enfermero/médico, etc.?)*
   - *Objetivo técnico:* Contrastar el método actual contra la priorización clínica automatizada por colores del Sistema Manchester de Triage (MTS).

6. **¿Qué situaciones suelen generar mayores demoras, quejas o discusiones en la sala de espera de tu centro?**
   - *Objetivo técnico:* Fundamentar la problemática de la saturación de salas y la necesidad de transparentar la prioridad clínica ante los pacientes.

---

### Bloque 3: Clasificación de Urgencias, Signos Vitales y Manejo del Tiempo de Espera
*Finalidad del bloque: Conocer el protocolo clínico aplicado, la toma de signos vitales, el manejo de discrepancias y la atención de pacientes que esperan demasiado tiempo.*

7. **¿A qué pacientes se les toman los signos vitales (presión, temperatura, saturación, etc.) antes de ver al médico: a todos en una pre-consulta, o solo a quienes refieren ciertos síntomas? ¿Dónde y cómo se registran esos datos?**
   - *Objetivo técnico:* Evaluar la viabilidad operativa de una estación de pre-triage obligatoria frente a un modelo condicional por síntomas.

8. **¿Cuentan actualmente con algún protocolo formal o guía escrita de triage para clasificar la gravedad de los pacientes, o la prioridad se decide según la experiencia e intuición del personal de guardia?**
   - *Objetivo técnico:* Justificar la adopción del estándar Manchester (MTS) como Sistema de Soporte a la Decisión Clínica (CDSS).

9. **Si llega una urgencia o un paciente descompensado mientras la sala está saturada, ¿cuál es el procedimiento habitual paso a paso para atenderlo de inmediato?**
   - *Objetivo técnico:* Modelar el circuito de interrupción crítica y respaldar el requerimiento de reclasificación inmediata (*Clinical Override* de nivel Rojo/Naranja).

10. **Cuando hay pacientes con cuadros leves (código verde o azul) que quedan esperando mucho tiempo porque siguen ingresando personas con mayor urgencia, ¿tienen alguna pauta o momento para intercalarlos y atenderlos, o pueden quedar esperando indefinidamente?**
    - *Objetivo técnico:* Validar la necesidad de incorporar una regla de envejecimiento de cola (*Time-to-Serve* / elevación progresiva de prioridad) para evitar descompensaciones desatendidas en la sala.

11. **¿Ocurre a veces que el personal de enfermería considera que un paciente debe ser atendido con urgencia, pero el médico de guardia o la administración difieren con ese criterio (o viceversa)? ¿Cómo suelen resolver esas diferencias de criterio?**
    - *Objetivo técnico:* Validar la trazabilidad y la bitácora inmutable de auditoría para cambios de prioridad manuales en el sistema (`triage_audit_logs`).

---

### Bloque 4: Manejo de Brotes Epidemiológicos y Derivaciones
*Finalidad del bloque: Analizar la carga de trabajo ante patologías vectoriales (Dengue), la burocracia de reportes ministeriales y el protocolo de derivación a centros de mayor complejidad.*

12. **En épocas de alta concurrencia de cuadros febriles o sospechas de Dengue, ¿cómo cambia la rutina de la sala y qué tareas administrativas extra les toca realizar?**
    - *Objetivo técnico:* Fundamentar la relevancia del módulo de alerta temprana y correlación ambiental (temperatura/lluvias de Open-Meteo).

13. **¿Notan que en ciertas semanas o temporadas se concentran muchos pacientes que vienen del mismo barrio con los mismos síntomas? ¿Cómo reportan esos casos a epidemiología o al Ministerio y cuánto tiempo les lleva completar esas planillas?**
    - *Objetivo técnico:* Medir el ahorro de tiempo y la reducción de subregistro que aporta la telemetría automática y continua hacia el Hub central.

14. **Cuando un caso supera la capacidad de atención de la salita y requiere ser derivado de urgencia (por ejemplo al Hospital Central o al Distrital 8), ¿cómo coordinan y registran esa derivación y el pedido de ambulancia (SIPEC)?**
    - *Objetivo técnico:* Incorporar los estados de egreso clínico adecuados en la cola de atención médica (*Derivado a SIPEC / Traslado*).

---

### Bloque 5: Infraestructura, Comunicación y Oportunidades de Mejora Realistas
*Finalidad del bloque: Evaluar el estado de equipamiento informático, la estabilidad de la red y las demandas de cambio adaptadas a la realidad de la salud pública provincial.*

15. **En cuanto al equipamiento en tu CAPS: ¿cuentan con computadoras funcionando en enfermería y consultorios? ¿Cómo suele comportarse la conexión a internet en la sala?**
    - *Objetivo técnico:* Validar en territorio la decisión arquitectónica *Offline-First* (operatividad 100% garantizada en red LAN ante cortes de internet).

16. **¿Creés que ayudaría a calmar la ansiedad de la sala de espera contar con una pantalla o monitor donde los pacientes puedan ver el estado de la cola y su nivel de prioridad por colores (sin exponer sus nombres ni datos personales)?**
    - *Objetivo técnico:* Validar el diseño de la interfaz pública de sala de espera en estricto cumplimiento de la Ley N° 25.326 de Protección de Datos Personales.

17. **Teniendo en cuenta las limitaciones burocráticas y presupuestarias habituales del sistema público, ¿qué aspectos o tareas del trabajo cotidiano sentís que son los más urgentes de mejorar o agilizar para que la atención sea más humana y menos desgastante?**
    - *Objetivo técnico:* Identificar requerimientos de alto valor y bajo costo operativo que le den viabilidad, relevancia y sustentabilidad al proyecto de grado.

---

## 💡 Recomendaciones para la Implementación en Google Forms (Pautas para el Grupo)

1. **Configuración de Campos Obligatorios vs. Opcionales:**
   - Si se envía vía formulario web para responder de forma asíncrona, se sugiere marcar como **Obligatorias** las preguntas nucleares: **1, 2, 3, 5, 6, 8, 10, 12, 15 y 17**.
   - Las preguntas **4, 7, 9, 11, 13, 14 y 16** pueden quedar como **Opcionales** o reservarse para profundizar en caso de coordinar una entrevista presencial o llamada telefónica.
2. **Tipo de Respuesta en Google Forms:**
   - Utilizar el componente de **"Párrafo (Respuesta larga)"** en todas las preguntas abiertas.
   - Añadir una breve línea de ayuda (descripción secundaria debajo de la pregunta) para guiar al encuestado con ejemplos concretos.
3. **Privacidad y Anonimato:**
   - Desactivar la opción de "Recopilar direcciones de correo electrónico" en la configuración del formulario para generar mayor confianza y espontaneidad en las respuestas del personal.
