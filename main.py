from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.animation import Animation
from kivy.graphics import Color, RoundedRectangle, Line
from kivy.metrics import dp, sp


# ==========================================
# PALETA DE COLORES
# ==========================================

COLOR_FONDO = (0.025, 0.045, 0.05, 1)
COLOR_PETROLEO_OSC = (0.055, 0.17, 0.18, 1)
COLOR_PETROLEO = (0.02, 0.48, 0.43, 1)
COLOR_TURQUESA = (0.0, 0.78, 0.62, 1)
COLOR_CELESTE = (0.48, 0.88, 0.82, 1)
COLOR_BLANCO = (1, 0.97, 0.88, 1)


# ==========================================
# CONTENEDOR REDONDEADO
# ==========================================

class CajaRedondeada(BoxLayout):

    def __init__(self, bg_color=COLOR_PETROLEO_OSC,
                 radius=20, **kwargs):

        super().__init__(**kwargs)

        self.bg_color = bg_color
        self.radius = [dp(radius)]

        with self.canvas.before:
            self.color_instruction = Color(*self.bg_color)
            self.rect = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=self.radius
            )

        self.bind(
            pos=self.actualizar_rect,
            size=self.actualizar_rect
        )

    def actualizar_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


# ==========================================
# BOTONES REDONDEADOS
# ==========================================

class BotonRedondeado(Button):

    def __init__(self, bg_color=COLOR_PETROLEO_OSC,
                 radius=18, **kwargs):

        super().__init__(**kwargs)

        self.background_normal = ""
        self.background_down = ""
        self.background_color = (0, 0, 0, 0)

        self.bg_color = bg_color
        self.radius = [dp(radius)]

        with self.canvas.before:
            self.color_instruction = Color(*self.bg_color)
            self.rect = RoundedRectangle(
                pos=self.pos,
                size=self.size,
                radius=self.radius
            )

        self.bind(
            pos=self.actualizar_rect,
            size=self.actualizar_rect,
            state=self.actualizar_estado
        )

    def actualizar_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size

    def actualizar_estado(self, instance, value):

        if value == "down":
            self.color_instruction.rgba = [
                min(c + 0.12, 1)
                for c in self.bg_color[:3]
            ] + [1]

        else:
            self.color_instruction.rgba = self.bg_color

    def cambiar_color(self, nuevo_color):
        self.bg_color = nuevo_color
        self.color_instruction.rgba = nuevo_color


# ==========================================
# ICONO VECTORIAL DE HISTORIAL / CERRAR
# Sin imágenes ni librerías externas
# ==========================================

class BotonIcono(BotonRedondeado):

    def __init__(self, **kwargs):

        kwargs["text"] = ""

        super().__init__(**kwargs)

        self.icono = "historial"
        self.icon_color = COLOR_BLANCO

        self.bind(
            pos=self.dibujar_icono,
            size=self.dibujar_icono
        )

        self.dibujar_icono()

    def cambiar_icono(self, nuevo_icono):
        self.icono = nuevo_icono
        self.dibujar_icono()

    def dibujar_icono(self, *args):

        self.canvas.after.clear()

        cx = self.center_x
        cy = self.center_y
        radio = min(self.width, self.height) * 0.23

        with self.canvas.after:

            Color(*self.icon_color)

            if self.icono == "historial":

                # Círculo del reloj
                Line(
                    circle=(cx, cy, radio),
                    width=dp(2)
                )

                # Aguja de los minutos
                Line(
                    points=[
                        cx, cy,
                        cx, cy + radio * 0.55
                    ],
                    width=dp(2),
                    cap="round"
                )

                # Aguja de las horas
                Line(
                    points=[
                        cx, cy,
                        cx + radio * 0.48,
                        cy - radio * 0.30
                    ],
                    width=dp(2),
                    cap="round"
                )

                # Pequeño centro
                Line(
                    circle=(cx, cy, dp(1.8)),
                    width=dp(2)
                )

            elif self.icono == "cerrar":

                # Icono X
                margen = radio * 0.72

                Line(
                    points=[
                        cx - margen, cy - margen,
                        cx + margen, cy + margen
                    ],
                    width=dp(2.5),
                    cap="round"
                )

                Line(
                    points=[
                        cx - margen, cy + margen,
                        cx + margen, cy - margen
                    ],
                    width=dp(2.5),
                    cap="round"
                )


# ==========================================
# CALCULADORA PRINCIPAL
# ==========================================

class Calculadora(BoxLayout):

    def __init__(self, **kwargs):

        super().__init__(**kwargs)

        self.orientation = "vertical"
        self.spacing = dp(10)
        self.padding = [
            dp(18), dp(14),
            dp(18), dp(14)
        ]

        self.historial = []
        self.historial_visible = False

        Window.clearcolor = COLOR_FONDO

        # ----------------------------------
        # 1. ENCABEZADO
        # ----------------------------------

        encabezado = BoxLayout(
            orientation="horizontal",
            size_hint_y=0.08,
            spacing=dp(10)
        )

        titulo = Label(
            text="CALCULADORA",
            font_size=sp(19),
            bold=True,
            color=COLOR_CELESTE,
            halign="left",
            valign="middle"
        )

        titulo.bind(size=titulo.setter("text_size"))

        encabezado.add_widget(titulo)

        # Botón de historial con icono vectorial

        self.boton_historial = BotonIcono(
            size_hint_x=None,
            bg_color=COLOR_PETROLEO,
            radius=15
        )

        self.boton_historial.bind(
            height=lambda inst, val:
            setattr(inst, "width", val)
        )

        self.boton_historial.bind(
            on_press=self.mostrar_historial
        )

        encabezado.add_widget(self.boton_historial)
        self.add_widget(encabezado)

        # ----------------------------------
        # 2. PANTALLA DE RESULTADOS
        # ----------------------------------

        self.contenedor_pantalla = CajaRedondeada(
            bg_color=COLOR_PETROLEO_OSC,
            radius=22,
            size_hint_y=0.26,
            padding=[
                dp(15), dp(10),
                dp(15), dp(10)
            ]
        )

        self.pantalla = TextInput(
            text="0",
            font_size=sp(46),
            readonly=True,
            halign="right",
            multiline=False,
            background_normal="",
            background_active="",
            background_color=(0, 0, 0, 0),
            foreground_color=COLOR_BLANCO,
            cursor_color=COLOR_TURQUESA
        )

        self.pantalla.bind(
            size=self.centrar_texto_pantalla
        )

        self.contenedor_pantalla.add_widget(
            self.pantalla
        )

        self.add_widget(self.contenedor_pantalla)

        # ----------------------------------
        # 3. PANEL DEL HISTORIAL
        # ----------------------------------

        self.panel_historial = BoxLayout(
            orientation="vertical",
            spacing=dp(6),
            size_hint_y=0.0001,
            opacity=0,
            disabled=True
        )

        titulo_historial = Label(
            text="HISTORIAL",
            font_size=sp(13),
            bold=True,
            color=COLOR_CELESTE,
            size_hint_y=0.15
        )

        self.panel_historial.add_widget(
            titulo_historial
        )

        contenedor_texto_hist = CajaRedondeada(
            bg_color=COLOR_PETROLEO_OSC,
            radius=15,
            size_hint_y=0.62,
            padding=dp(8)
        )

        self.pantalla_historial = TextInput(
            text="No hay operaciones todavía",
            font_size=sp(14),
            readonly=True,
            multiline=True,
            background_normal="",
            background_color=(0, 0, 0, 0),
            foreground_color=COLOR_CELESTE,
            padding=dp(4)
        )

        contenedor_texto_hist.add_widget(
            self.pantalla_historial
        )

        self.panel_historial.add_widget(
            contenedor_texto_hist
        )

        borrar = BotonRedondeado(
            text="BORRAR HISTORIAL",
            font_size=sp(12),
            bold=True,
            color=COLOR_BLANCO,
            size_hint_y=0.23,
            bg_color=COLOR_PETROLEO,
            radius=13
        )

        borrar.bind(
            on_press=self.limpiar_historial
        )

        self.panel_historial.add_widget(borrar)

        self.add_widget(self.panel_historial)

        # ----------------------------------
        # 4. BOTONES DE LA CALCULADORA
        # ----------------------------------

        self.contenedor_botones = BoxLayout(
            orientation="vertical",
            spacing=dp(10),
            size_hint_y=0.62
        )

        botones = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["C", "0", "=", "+"]
        ]

        for fila in botones:

            fila_botones = BoxLayout(
                orientation="horizontal",
                spacing=dp(10)
            )

            for texto in fila:

                if texto == "C":
                    color_fondo_btn = COLOR_PETROLEO
                    color_texto_btn = COLOR_BLANCO

                elif texto == "=":
                    color_fondo_btn = COLOR_TURQUESA
                    color_texto_btn = COLOR_FONDO

                elif texto in ["+", "-", "*", "/"]:
                    color_fondo_btn = COLOR_PETROLEO
                    color_texto_btn = COLOR_CELESTE

                else:
                    color_fondo_btn = COLOR_PETROLEO_OSC
                    color_texto_btn = COLOR_BLANCO

                boton = BotonRedondeado(
                    text=texto,
                    font_size=sp(25),
                    bold=True,
                    color=color_texto_btn,
                    bg_color=color_fondo_btn,
                    radius=19
                )

                boton.bind(
                    on_press=self.presionar_boton
                )

                fila_botones.add_widget(boton)

            self.contenedor_botones.add_widget(
                fila_botones
            )

        self.add_widget(self.contenedor_botones)

        # ----------------------------------
        # 5. PIE DE PÁGINA
        # ----------------------------------

        pie = Label(
            text="SIMPLE • MODERNA • EFICIENTE",
            font_size=sp(11),
            color=COLOR_CELESTE,
            size_hint_y=0.04
        )

        self.add_widget(pie)

    # ======================================
    # CENTRAR TEXTO DE LA PANTALLA
    # ======================================

    def centrar_texto_pantalla(self, instance, value):

        nuevo_font = max(
            sp(24),
            min(sp(52), instance.height * 0.36)
        )

        instance.font_size = nuevo_font

        pad_y = max(
            0,
            (instance.height - instance.line_height) / 2
        )

        instance.padding = [
            dp(5), pad_y,
            dp(5), pad_y
        ]

    # ======================================
    # MOSTRAR / OCULTAR HISTORIAL
    # ======================================

    def mostrar_historial(self, boton):

        if self.historial_visible:

            Animation(
                size_hint_y=0.0001,
                opacity=0,
                duration=0.22,
                t="out_quad"
            ).start(self.panel_historial)

            Animation(
                size_hint_y=0.26,
                duration=0.22,
                t="out_quad"
            ).start(self.contenedor_pantalla)

            Animation(
                size_hint_y=0.62,
                duration=0.22,
                t="out_quad"
            ).start(self.contenedor_botones)

            self.panel_historial.disabled = True

            self.boton_historial.cambiar_icono(
                "historial"
            )

            self.boton_historial.cambiar_color(
                COLOR_PETROLEO
            )

            self.boton_historial.icon_color = COLOR_BLANCO
            self.boton_historial.dibujar_icono()

            self.historial_visible = False

        else:

            self.panel_historial.disabled = False

            Animation(
                size_hint_y=0.26,
                opacity=1,
                duration=0.25,
                t="out_quad"
            ).start(self.panel_historial)

            Animation(
                size_hint_y=0.17,
                duration=0.25,
                t="out_quad"
            ).start(self.contenedor_pantalla)

            Animation(
                size_hint_y=0.45,
                duration=0.25,
                t="out_quad"
            ).start(self.contenedor_botones)

            self.boton_historial.cambiar_icono(
                "cerrar"
            )

            self.boton_historial.cambiar_color(
                COLOR_TURQUESA
            )

            self.boton_historial.icon_color = COLOR_FONDO
            self.boton_historial.dibujar_icono()

            self.historial_visible = True

    # ======================================
    # OPERACIONES
    # ======================================

    def presionar_boton(self, boton):

        texto = boton.text

        if texto == "C":

            self.pantalla.text = "0"

        elif texto == "=":

            try:

                operacion = self.pantalla.text
                resultado = eval(operacion)

                if isinstance(resultado, float) and resultado.is_integer():
                    resultado = int(resultado)

                registro = f"{operacion} = {resultado}"

                self.historial.append(registro)

                self.pantalla_historial.text = "\n".join(
                    self.historial[-10:]
                )

                self.pantalla.text = str(resultado)

            except ZeroDivisionError:

                self.pantalla.text = "Error"

            except Exception:

                self.pantalla.text = "Error"

        else:

            if self.pantalla.text in ["0", "Error"]:

                self.pantalla.text = texto

            else:

                self.pantalla.text += texto

    # ======================================
    # BORRAR HISTORIAL
    # ======================================

    def limpiar_historial(self, boton):

        self.historial = []

        self.pantalla_historial.text = (
            "No hay operaciones todavía"
        )


# ==========================================
# APLICACIÓN
# ==========================================

class CalculadoraApp(App):

    def build(self):

        self.title = "Calculadora"

        Window.size = (360, 680)

        return Calculadora()


if __name__ == "__main__":
    CalculadoraApp().run()