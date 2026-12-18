# Cambios realizados

Se mantuvo Python + Kivy y la identidad de color verde petróleo/turquesa del proyecto original.

- Se reorganizó la interfaz para mostrar mejor la operación, el teclado y el historial.
- Se añadieron paréntesis, porcentaje, decimales, doble cero, cambio de signo, borrar carácter y borrar entrada.
- Se conservó el historial reciente y se amplió su capacidad interna.
- Se sustituyó `eval()` por un evaluador basado en el árbol de sintaxis de Python que acepta solo números y operadores aritméticos autorizados.
- Se separó la lógica matemática en `calculator_core.py` para probarla sin abrir la interfaz gráfica.
- Se añadieron pruebas automáticas, icono y pantalla de inicio.
- Se renovó `buildozer.spec` y el flujo de GitHub Actions para generar el APK como artefacto.
- Se eliminó la carpeta `.github/wokrflows` mal escrita y el archivo de configuración duplicado con nombre incorrecto.

## Validación realizada

- 6 pruebas automáticas de operaciones y seguridad: aprobadas.
- Compilación sintáctica de los archivos Python: aprobada.
- No se pudo ejecutar la interfaz Kivy ni compilar un APK en este entorno porque Kivy y el toolchain Android no están instalados. La compilación final se debe verificar en GitHub Actions o en Linux/WSL2.
