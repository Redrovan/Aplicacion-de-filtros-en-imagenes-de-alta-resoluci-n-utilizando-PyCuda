# Procesamiento Paralelo de Imágenes con PyCUDA

Esta es la migración oficial del proyecto original en C++ a un entorno de **Python**, utilizando **PyCUDA** para la ejecución asíncrona en la GPU y **Numba** para la aceleración Just-In-Time (JIT) de la CPU.

## Estructura del Entorno
* `main.py`: Lógica principal. Lanza los kernels de CUDA definidos como strings en Python, compila la CPU con Numba y maneja E/S con Pillow.
* `filtros.py`: Declaración de los Kernels 9x9 utilizando arrays de NumPy.
* `input.jpg`: Tu imagen original a procesar.

> [!TIP]
> Se integró Numba (`@njit`) para la evaluación de la CPU. Python nativo es demasiado lento para procesar millones de píxeles iterativos; Numba compila el código a C por debajo en tiempo real para hacer el benchmark justo contra la GPU.

## Requisitos e Instalación

1. **Prerrequisitos Base:** Necesitas tener el **CUDA Toolkit** instalado (probablemente ya lo tengas de tu versión en C++) y Microsoft Visual Studio C++ Compiler (`cl.exe`) en tu PATH (recomendado ejecutar desde *Developer Command Prompt* en Windows).
2. **Crear Entorno Virtual (venv)**:
   Abre una terminal en esta carpeta `pycuda` y ejecuta:
   ```bash
   python -m venv venv
   ```
3. **Activar el Entorno**:
   ```bash
   # En Windows:
   .\venv\Scripts\activate
   ```
4. **Instalar Dependencias**:
   Instala `pycuda`, `numpy`, `numba` y `Pillow` utilizando el archivo de requerimientos:
   ```bash
   pip install -r requirements.txt
   ```

## Ejecución

Para ejecutar el programa, asegúrate de tener una imagen `input.jpg` dentro de esta carpeta y simplemente ejecuta:
```bash
python main.py
```
