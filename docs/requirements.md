## Requisitos previos

- Tener instalado [Anaconda](https://www.anaconda.com/download) o [Miniconda](https://docs.conda.io/en/latest/miniconda.html).
- Tener instalado Git.

## Instalación y ejecución

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/samuelcrz30/practica2_huggingface.git
   cd practica2_huggingface
   ```

2. **Crear y activar el entorno de Conda:**
   ```bash
   conda env create -f environment.yml
   conda activate proyecto_huggingface
   ```

3. **Aplicar las migraciones de la base de datos:**
   ```bash
   python manage.py migrate
   ```

4. **Iniciar el servidor de desarrollo:**
   ```bash
   python manage.py runserver
   ```
   Abre `http://127.0.0.1:8000/` en tu navegador.  
   

> **Nota:** La primera incidencia que se envíe tardará unos instantes adicionales mientras se descargan y cargan en memoria los cuatro modelos de IA; las siguientes consultas se procesarán mucho más rápido gracias a la caché en RAM.