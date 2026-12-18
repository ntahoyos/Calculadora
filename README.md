# Calculadora

Aplicación de calculadora desarrollada en **Python + Kivy**, con interfaz oscura en tonos verde petróleo y turquesa.

## Funciones

- Suma, resta, multiplicación y división.
- Operaciones con paréntesis y números decimales.
- Porcentajes y cambio de signo.
- Borrar un carácter o reiniciar la operación.
- Historial de las operaciones recientes.
- Evaluación matemática controlada: no utiliza `eval()`.

## Requisitos para ejecutar en computadora

- Python 3.10 o superior.
- Kivy 2.3.1.

```bash
python -m pip install kivy==2.3.1
python main.py
```

## Crear el APK en Linux o WSL2

1. Instala las dependencias de Buildozer para Ubuntu.
2. Instala Buildozer y Cython:

```bash
python3 -m pip install --user buildozer cython==0.29.36
```

3. Desde la carpeta del proyecto ejecuta:

```bash
buildozer android debug
```

4. El APK se genera dentro de la carpeta `bin/`.

## Crear el APK desde GitHub

1. Sube el proyecto a GitHub en la rama `main` o `master`.
2. Abre la pestaña **Actions** del repositorio.
3. Selecciona **Compilar APK Android**.
4. Pulsa **Run workflow** o espera a que termine la compilación al subir cambios.
5. Descarga el artefacto **Calculadora-APK** cuando el proceso finalice correctamente.

## Ejecutar las pruebas matemáticas

```bash
python -m unittest discover -s tests -v
```

## Estructura

```text
Calculadora/
├── .github/workflows/build.yml
├── assets/
│   ├── icon.png
│   └── presplash.png
├── tests/
│   └── test_calculator.py
├── .gitignore
├── buildozer.spec
├── calculator_core.py
├── main.py
└── README.md
```

## Tecnologías

- **Python:** lógica y operaciones matemáticas.
- **Kivy:** interfaz gráfica multiplataforma.
- **Buildozer:** empaquetado para Android.
- **GitHub Actions:** automatización de la compilación del APK.
