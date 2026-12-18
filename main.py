"""CALCULADORA - interfaz premium desarrollada con Python y Kivy."""

import ast
import operator
import re

from kivy.app import App
from kivy.animation import Animation
from kivy.core.window import Window
from kivy.graphics import Color, RoundedRectangle, Line, Ellipse
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput

# ---------------------------------------------------------
# PALETA PREMIUM: negro profundo, cristal y turquesa neón
# ---------------------------------------------------------
BG = (0.012, 0.025, 0.031, 1)
BG_CARD = (0.025, 0.085, 0.091, 1)
BG_CARD_LIGHT = (0.035, 0.125, 0.13, 1)
BG_KEY = (0.035, 0.145, 0.15, 1)
BG_KEY_DOWN = (0.055, 0.24, 0.23, 1)
TEAL = (0.0, 0.82, 0.67, 1)
TEAL_SOFT = (0.25, 0.91, 0.79, 1)
MINT = (0.62, 0.96, 0.87, 1)
WHITE = (0.94, 0.99, 0.97, 1)
MUTED = (0.43, 0.68, 0.66, 1)

# ---------------------------------------------------------
# EVALUADOR MATEMÁTICO SEGURO (sin eval)
# ---------------------------------------------------------
_OPERACIONES = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _evaluar_nodo(nodo):
    if isinstance(nodo, ast.Expression):
        return _evaluar_nodo(nodo.body)
    if isinstance(nodo, ast.Constant) and type(nodo.value) in (int, float):
        return nodo.value
    if isinstance(nodo, ast.BinOp) and type(nodo.op) in _OPERACIONES:
        izquierda = _evaluar_nodo(nodo.left)
        derecha = _evaluar_nodo(nodo.right)
        if isinstance(nodo.op, ast.Pow) and abs(derecha) > 8:
            raise ValueError("Exponente demasiado grande")
        return _OPERACIONES[type(nodo.op)](izquierda, derecha)
    if isinstance(nodo, ast.UnaryOp) and type(nodo.op) in _OPERACIONES:
        return _OPERACIONES[type(nodo.op)](_evaluar_nodo(nodo.operand))
    raise ValueError("Operación no permitida")


def calcular(expresion):
    texto = expresion.replace("×", "*").replace("÷", "/").replace("−", "-")
    texto = texto.replace(",", ".").replace(" ", "")
    # El porcentaje convierte el número anterior en una fracción de 100.
    texto = re.sub(r"(\d+(?:\.\d+)?)%", r"(\1/100)", texto)
    if not texto or not re.fullmatch(r"[0-9.+\-*/()%]+", texto):
        raise ValueError("Expresión inválida")
    arbol = ast.parse(texto, mode="eval")
    resultado = _evaluar_nodo(arbol)
    if not isinstance(resultado, (int, float)) or abs(resultado) == float("inf"):
        raise ValueError("Resultado inválido")
    return resultado


def mostrar_numero(numero):
    if isinstance(numero, float) and numero.is_integer():
        return str(int(numero))
    return f"{numero:.10g}"


# ---------------------------------------------------------
# COMPONENTES VISUALES
# ---------------------------------------------------------
class FondoPremium(FloatLayout):
    """Fondo oscuro con halos turquesa sutiles."""

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            Color(0.0, 0.45, 0.38, 0.10)
            self.halo1 = Ellipse(size=(dp(310), dp(310)))
            Color(0.0, 0.72, 0.59, 0.055)
            self.halo2 = Ellipse(size=(dp(230), dp(230)))
        self.bind(size=self._posicionar, pos=self._posicionar)

    def _posicionar(self, *_):
        self.halo1.pos = (self.x + self.width * 0.48, self.y + self.height * 0.55)
        self.halo2.pos = (self.x - dp(125), self.y + self.height * 0.08)


class GlassCard(BoxLayout):
    def __init__(self, fill=BG_CARD, radius=24, **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            # Sombra suave y borde de cristal
            Color(0, 0, 0, 0.34)
            self.shadow = RoundedRectangle(radius=[dp(radius + 3)])
            Color(*fill)
            self.surface = RoundedRectangle(radius=[dp(radius)])
        with self.canvas.after:
            Color(0.32, 0.91, 0.81, 0.16)
            self.border = Line(rounded_rectangle=(0, 0, 100, 100, dp(radius)), width=1.0)
        self.bind(pos=self._sync, size=self._sync)

    def _sync(self, *_):
        self.shadow.pos = (self.x, self.y - dp(4))
        self.shadow.size = self.size
        self.surface.pos = self.pos
        self.surface.size = self.size
        self.border.rounded_rectangle = (self.x, self.y, self.width, self.height, dp(24))


class PremiumButton(Button):
    def __init__(self, text, kind="number", **kwargs):
        super().__init__(**kwargs)
        self.text = text
        self.kind = kind
        self.background_normal = ""
        self.background_down = ""
        self.background_color = (0, 0, 0, 0)
        self.markup = False
        self.bold = True
        self.font_size = sp(22 if kind == "number" else 18)
        self.color = WHITE
        self._colors = {
            "number": BG_KEY,
            "function": (0.035, 0.105, 0.115, 1),
            "operator": (0.015, 0.34, 0.30, 1),
            "equal": TEAL,
        }
        self._face_color = self._colors[kind]
        with self.canvas.before:
            Color(0, 0, 0, 0.34)
            self.shadow = RoundedRectangle(radius=[dp(19)])
            self.face_color = Color(*self._face_color)
            self.face = RoundedRectangle(radius=[dp(18)])
        with self.canvas.after:
            Color(0.55, 1.0, 0.91, 0.13)
            self.edge = Line(rounded_rectangle=(0, 0, 100, 100, dp(18)), width=1)
        if kind == "operator":
            self.color = TEAL_SOFT
        elif kind == "function":
            self.color = MINT
            self.font_size = sp(15)
        elif kind == "equal":
            self.color = (0.01, 0.10, 0.085, 1)
            self.font_size = sp(26)
        self.bind(pos=self._sync, size=self._sync, state=self._state)

    def _sync(self, *_):
        self.shadow.pos = (self.x, self.y - dp(3))
        self.shadow.size = self.size
        self.face.pos = self.pos
        self.face.size = self.size
        self.edge.rounded_rectangle = (self.x, self.y, self.width, self.height, dp(18))

    def _state(self, *_):
        if self.state == "down":
            self.face_color.rgba = BG_KEY_DOWN if self.kind != "equal" else (0.0, 0.95, 0.74, 1)
            self.opacity = 0.94
        else:
            self.face_color.rgba = self._face_color
            self.opacity = 1


class HistoryIcon(Button):
    """Icono de historial dibujado: no depende de fuentes ni glifos."""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ""
        self.background_down = ""
        self.background_color = (0, 0, 0, 0)
        with self.canvas.after:
            Color(*TEAL_SOFT)
            self.lines = [Line(points=[], width=dp(2.1), cap="round") for _ in range(3)]
            self.dot = Ellipse(pos=(0, 0), size=(dp(5), dp(5)))
        self.bind(pos=self._draw, size=self._draw)

    def _draw(self, *_):
        cx, cy = self.center_x, self.center_y
        for index, line in enumerate(self.lines):
            yy = cy + dp(8) - index * dp(8)
            line.points = [cx - dp(11), yy, cx + dp(12), yy]
        self.dot.pos = (cx - dp(15), cy - dp(2.5))


# ---------------------------------------------------------
# APLICACIÓN
# ---------------------------------------------------------
class Calculadora(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.expresion = "0"
        self.historial = []
        self.historial_visible = False
        self.resultado_mostrado = False

        self.fondo = FondoPremium()
        self.add_widget(self.fondo)

        self.contenido = BoxLayout(
            orientation="vertical",
            padding=[dp(17), dp(15), dp(17), dp(13)],
            spacing=dp(13),
        )
        self.add_widget(self.contenido)
        self._crear_encabezado()
        self._crear_pantalla()
        self._crear_teclado()
        self._crear_pie()
        self._crear_historial()

    def _crear_encabezado(self):
        header = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(8))
        textos = BoxLayout(orientation="vertical", spacing=dp(1))
        titulo = Label(text="CALCULADORA", color=WHITE, bold=True,
                       font_size=sp(19), halign="left", valign="middle")
        titulo.bind(size=titulo.setter("text_size"))
        subtitulo = Label(text="SMART  •  SIMPLE  •  PREMIUM", color=MUTED,
                          font_size=sp(8.5), halign="left", valign="middle")
        subtitulo.bind(size=subtitulo.setter("text_size"))
        textos.add_widget(titulo)
        textos.add_widget(subtitulo)
        header.add_widget(textos)
        header.add_widget(BoxLayout())
        icono = HistoryIcon(size_hint=(None, 1), width=dp(48))
        icono.bind(on_release=self.alternar_historial)
        header.add_widget(icono)
        self.contenido.add_widget(header)

    def _crear_pantalla(self):
        self.panel_pantalla = GlassCard(
            orientation="vertical", padding=[dp(19), dp(14)],
            spacing=dp(4), size_hint_y=0.29, fill=(0.025, 0.105, 0.11, 0.96)
        )
        fila = BoxLayout(size_hint_y=None, height=dp(25))
        self.estado = Label(text="●  READY TO CALCULATE", color=TEAL_SOFT,
                            font_size=sp(9), halign="left", valign="middle")
        self.estado.bind(size=self.estado.setter("text_size"))
        fila.add_widget(self.estado)
        fila.add_widget(BoxLayout())
        self.panel_pantalla.add_widget(fila)
        self.operacion_label = Label(text="", color=MUTED, font_size=sp(13),
                                     halign="right", valign="middle", size_hint_y=0.28)
        self.operacion_label.bind(size=self.operacion_label.setter("text_size"))
        self.panel_pantalla.add_widget(self.operacion_label)
        self.pantalla = TextInput(
            text="0", readonly=True, multiline=False, halign="right",
            font_size=sp(43), foreground_color=WHITE,
            cursor_color=TEAL, background_normal="", background_active="",
            background_color=(0, 0, 0, 0), padding=[dp(2), dp(7)],
        )
        self.panel_pantalla.add_widget(self.pantalla)
        self.contenido.add_widget(self.panel_pantalla)

    def _crear_teclado(self):
        teclado = GridLayout(cols=5, spacing=dp(9), padding=[0, dp(3)], size_hint_y=0.66)
        teclas = [
            ("AC", "DEL", "(", ")", "÷"),
            ("7", "8", "9", "%", "×"),
            ("4", "5", "6", "−", "+"),
            ("1", "2", "3", "0", "."),
            ("±", "00", "⌫", "=", "C"),
        ]
        for fila in teclas:
            for tecla in fila:
                if tecla == "=":
                    tipo = "equal"
                elif tecla in ("+", "−", "×", "÷", "%"):
                    tipo = "operator"
                elif tecla in ("AC", "DEL", "C", "⌫", "±", "(", ")"):
                    tipo = "function"
                else:
                    tipo = "number"
                boton = PremiumButton(tecla, kind=tipo)
                boton.bind(on_release=self.presionar_boton)
                teclado.add_widget(boton)
        self.contenido.add_widget(teclado)

    def _crear_pie(self):
        pie = BoxLayout(size_hint_y=None, height=dp(24), spacing=dp(5))
        pie.add_widget(BoxLayout())
        marca = Label(text="DESIGNED FOR EVERYDAY", color=MUTED, font_size=sp(9))
        pie.add_widget(marca)
        pie.add_widget(BoxLayout())
        self.contenido.add_widget(pie)

    def _crear_historial(self):
        self.panel_historial = GlassCard(
            orientation="vertical", padding=dp(14), spacing=dp(11),
            size_hint=(None, 1), width=dp(270), opacity=0,
            fill=(0.018, 0.075, 0.08, 0.98), radius=23
        )
        titulo = Label(text="HISTORIAL", color=WHITE, bold=True,
                       font_size=sp(16), size_hint_y=None, height=dp(34),
                       halign="left", valign="middle")
        titulo.bind(size=titulo.setter("text_size"))
        self.panel_historial.add_widget(titulo)
        detalle = Label(text="TUS CÁLCULOS RECIENTES", color=MUTED,
                        font_size=sp(8.5), size_hint_y=None, height=dp(18),
                        halign="left", valign="middle")
        detalle.bind(size=detalle.setter("text_size"))
        self.panel_historial.add_widget(detalle)
        self.texto_historial = Label(
            text="Todavía no hay operaciones.\n\nTus cálculos aparecerán aquí.",
            color=WHITE, font_size=sp(12), halign="left", valign="top"
        )
        self.texto_historial.bind(size=self.texto_historial.setter("text_size"))
        self.panel_historial.add_widget(self.texto_historial)
        limpiar = PremiumButton("BORRAR HISTORIAL", kind="operator",
                                size_hint_y=None, height=dp(43))
        limpiar.font_size = sp(11)
        limpiar.bind(on_release=self.limpiar_historial)
        self.panel_historial.add_widget(limpiar)
        self.panel_historial.disabled = True
        self.add_widget(self.panel_historial)
        self.bind(size=self._reposicionar_historial)
        self._reposicionar_historial()

    def _reposicionar_historial(self, *_):
        self.panel_historial.height = self.height
        self.panel_historial.y = self.y
        self.panel_historial.x = self.right if not self.historial_visible else self.right - self.panel_historial.width

    def alternar_historial(self, *_):
        Animation.cancel_all(self.panel_historial, "x", "opacity")
        if self.historial_visible:
            self.historial_visible = False
            self.panel_historial.disabled = True
            Animation(x=self.right, opacity=0, duration=0.23, t="out_quad").start(self.panel_historial)
        else:
            self.historial_visible = True
            self.panel_historial.disabled = False
            self.actualizar_texto_historial()
            self.panel_historial.x = self.right
            Animation(x=self.right - self.panel_historial.width, opacity=1,
                      duration=0.25, t="out_cubic").start(self.panel_historial)

    def actualizar_pantalla(self):
        self.pantalla.text = self.expresion

    def agregar(self, valor):
        if self.expresion == "Error" or self.resultado_mostrado:
            if valor in ("+", "−", "×", "÷") and self.resultado_mostrado:
                self.resultado_mostrado = False
            else:
                self.expresion = "0"
                self.resultado_mostrado = False
        if self.expresion == "0" and valor not in ("+", "−", "×", "÷", "."):
            self.expresion = valor
        elif self.expresion == "0" and valor == ".":
            self.expresion = "0."
        else:
            self.expresion += valor
        self.actualizar_pantalla()
        self.estado.text = "●  ENTER AN EXPRESSION"

    def presionar_boton(self, boton):
        tecla = boton.text
        if tecla == "AC":
            self.expresion = "0"
            self.operacion_label.text = ""
            self.estado.text = "●  READY TO CALCULATE"
            self.resultado_mostrado = False
        elif tecla in ("DEL", "⌫"):
            self.expresion = self.expresion[:-1] or "0"
            self.resultado_mostrado = False
        elif tecla == "C":
            self.expresion = "0"
            self.resultado_mostrado = False
        elif tecla == "±":
            if self.expresion != "0":
                if self.expresion.startswith("-"):
                    self.expresion = self.expresion[1:]
                else:
                    self.expresion = "-" + self.expresion
        elif tecla == "00":
            self.agregar("00")
            return
        elif tecla == "%":
            if re.search(r"\d(?:\.\d*)?$", self.expresion):
                self.expresion += "%"
        elif tecla == "=":
            self.resolver()
            return
        else:
            self.agregar(tecla)
            return
        self.actualizar_pantalla()

    def resolver(self):
        try:
            operacion = self.expresion
            resultado = calcular(operacion)
            salida = mostrar_numero(resultado)
            self.historial.append(f"{operacion}  =  {salida}")
            self.historial = self.historial[-30:]
            self.operacion_label.text = f"{operacion}  ="
            self.estado.text = "●  CALCULATION COMPLETE"
            self.expresion = salida
            self.resultado_mostrado = True
            self.actualizar_texto_historial()
        except ZeroDivisionError:
            self.expresion = "Error"
            self.estado.text = "●  CANNOT DIVIDE BY ZERO"
            self.resultado_mostrado = False
        except (ValueError, SyntaxError, OverflowError, TypeError):
            self.expresion = "Error"
            self.estado.text = "●  CHECK YOUR EXPRESSION"
            self.resultado_mostrado = False
        self.actualizar_pantalla()

    def actualizar_texto_historial(self):
        if self.historial:
            self.texto_historial.text = "\n\n".join(self.historial[-8:][::-1])
        else:
            self.texto_historial.text = "Todavía no hay operaciones.\n\nTus cálculos aparecerán aquí."

    def limpiar_historial(self, *_):
        self.historial = []
        self.actualizar_texto_historial()


class CalculadoraApp(App):
    def build(self):
        self.title = "Calculadora"
        Window.clearcolor = BG
        Window.size = (440, 760)
        Window.minimum_width = 320
        Window.minimum_height = 560
        return Calculadora()


if __name__ == "__main__":
    CalculadoraApp().run()
