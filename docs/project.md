## Gestor Multimodal de Incidencias para un Hotel

Una aplicación web desarrollada en **Django** que permite a huéspedes o empleados reportar averías y peticiones mediante **una fotografía y una nota de voz**. El sistema procesa ambas entradas en cadena, unifica su información en un único informe textual, clasifica automáticamente qué departamento del hotel debe atender el parte (*Mantenimiento*, *Limpieza*, *Recepción*, etc.) y guarda el historial en base de datos, permitiendo ajustar parámetros desde la interfaz (como el umbral mínimo de confianza o el idioma).

* **Flujo de datos entre modelos:**
1. **Entrada multimodal:** El usuario sube una foto del problema y un audio explicándolo.
2. **Procesamiento paralelo y normalización:** La imagen se convierte en texto descriptivo o lista de objetos detectados, mientras el audio se transcribe. El modelo de traducción actúa como puente para llevar ambas salidas al mismo idioma (por ejemplo, todo a inglés para maximizar la precisión de los modelos ligeros, o todo a español).
3. **Fusión y triaje final:** Ambos textos se concatenan y pasan al clasificador, que determina el departamento responsable y el nivel de prioridad del ticket.


* **Arquitectura y rendimiento:** Para proteger la RAM, los **4 modelos definitivos** se cargan una sola vez en memoria dentro de Django, mientras que la comparativa exigida entre **dos modelos por cada tarea** se ejecuta de forma aislada mediante **tests unitarios** sobre baterías fijas de 4 pruebas por tarea.



---

## Tareas de Hugging Face (`huggingface.co/tasks`) que cubre el proyecto

El flujo cumple con el mínimo de **4 tareas distintas** repartidas en las tres grandes categorías de la plataforma:

* **Computer Vision — `Object Detection` (o `Image-to-Text`)**
* **Función en el proyecto:** Analiza la fotografía subida por el usuario para identificar elementos clave del incidente (mobiliario dañado, fugas, objetos fuera de lugar) o generar una descripción breve de la escena.
* **Identificador de pipeline:** `object-detection` (devuelve etiquetas y porcentajes de acierto, ideal para conectar con un *slider* de confianza en el HTML) o `image-to-text` (devuelve directamente una frase descriptiva).


* **Audio — `Automatic Speech Recognition` (ASR)**
* **Función en el proyecto:** Transcribe a texto el archivo de audio donde el huésped o trabajador explica qué ocurre en la habitación o instalación.
* **Identificador de pipeline:** `automatic-speech-recognition`.


* **Natural Language Processing — `Translation**`
* **Función en el proyecto:** Unifica el idioma de las dos ramas anteriores (traduciendo la transcripción del huésped al inglés o la salida visual al español) para que el clasificador reciba una única cadena coherente sin mezclar idiomas.
* **Identificador de pipeline:** `translation`.


* **Natural Language Processing — `Zero-Shot Classification**`
* **Función en el proyecto:** Recibe el texto combinado (contexto visual + mensaje de voz traducido) y asigna la incidencia a las categorías propias del hotel (*Mantenimiento*, *Limpieza*, *Atención al cliente*, *Urgencia*) sin necesidad de reentrenar el modelo.
* **Identificador de pipeline:** `zero-shot-classification`.