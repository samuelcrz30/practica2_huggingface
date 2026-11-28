## Requisitos previos

- Tener instalado [Anaconda](https://www.anaconda.com/download) o [Miniconda](https://docs.conda.io/en/latest/miniconda.html).
- Tener instalado Git.
- Tener instalado **FFmpeg** a nivel de sistema (necesario para procesar las notas de voz):
  - **Windows:** `winget install Gyan.FFmpeg` (reiniciar la terminal tras instalar).
  - **macOS:** `brew install ffmpeg`
  - **Linux (Ubuntu/Debian):** `sudo apt install ffmpeg`

## Instalación y ejecución

> En Windows, ejecuta los comandos de Conda desde **Anaconda Prompt** o **Miniconda Prompt** si PowerShell no reconoce el comando `conda`.

1. **Clonar el repositorio:**
   ```bash
   git clone [https://github.com/samuelcrz30/practica2_huggingface.git](https://github.com/samuelcrz30/practica2_huggingface.git)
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
   Abre `http://127.0.0.1:8000/` en tu navegador (usa `127.0.0.1` o `localhost` y concede permisos de micrófono para grabar notas de voz).

> **Nota:** La primera incidencia enviada tardará más de lo habitual mientras se descargan y cargan en RAM los cuatro modelos de IA; las siguientes consultas se procesarán mucho más rápido gracias a la caché en memoria.

## Solución de problemas (Windows)

Si al ejecutar `migrate` o `runserver` aparece `OSError: [WinError 4551]` al importar `torch`, desbloquea los archivos del entorno en PowerShell con `proyecto_huggingface` activado:

```powershell
Get-ChildItem -Path "$env:CONDA_PREFIX" -Recurse | Unblock-File
```
