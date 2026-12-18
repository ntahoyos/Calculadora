"""Funciones matemáticas seguras de la calculadora."""
import ast
import operator
import re

OPERADORES = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def evaluar_nodo(nodo):
    """Evalúa únicamente números y operaciones aritméticas permitidas."""
    if isinstance(nodo, ast.Expression):
        return evaluar_nodo(nodo.body)

    if isinstance(nodo, ast.Constant) and type(nodo.value) in (int, float):
        return nodo.value

    if isinstance(nodo, ast.BinOp) and type(nodo.op) in OPERADORES:
        izquierda = evaluar_nodo(nodo.left)
        derecha = evaluar_nodo(nodo.right)
        if isinstance(nodo.op, ast.Pow) and abs(derecha) > 100:
            raise ValueError("Exponente demasiado grande")
        resultado = OPERADORES[type(nodo.op)](izquierda, derecha)
        if abs(resultado) > 1e100:
            raise ValueError("Resultado demasiado grande")
        return resultado

    if isinstance(nodo, ast.UnaryOp) and type(nodo.op) in OPERADORES:
        return OPERADORES[type(nodo.op)](evaluar_nodo(nodo.operand))

    raise ValueError("Operación no permitida")


def calcular(expresion):
    """Calcula una expresión sin usar eval()."""
    expresion = expresion.replace("×", "*").replace("÷", "/")
    expresion = expresion.replace("−", "-").replace(" ", "")

    if not expresion or not re.fullmatch(r"[0-9+*/().%\-]+", expresion):
        raise ValueError("Expresión no válida")

    # Convierte porcentajes escritos como 15% en (15/100).
    expresion = re.sub(r"(\d+(?:\.\d+)?)%", r"(\1/100)", expresion)
    arbol = ast.parse(expresion, mode="eval")
    resultado = evaluar_nodo(arbol)

    if isinstance(resultado, complex) or not isinstance(resultado, (int, float)):
        raise ValueError("Resultado no válido")
    if resultado != resultado or abs(resultado) == float("inf"):
        raise ValueError("Resultado no válido")
    return resultado


def mostrar_numero(numero):
    """Evita mostrar decimales innecesarios y limita cifras extensas."""
    if isinstance(numero, float):
        if numero.is_integer():
            return str(int(numero))
        return f"{numero:.10g}"
    return str(numero)

