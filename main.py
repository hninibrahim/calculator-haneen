import math
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.utils import get_color_from_hex

class Calculator(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', padding=6, spacing=6, **kwargs)
        with self.canvas.before:
            from kivy.graphics import Color, Rectangle
            Color(*get_color_from_hex('#111111'))
            self.bg = Rectangle(pos=self.pos, size=self.size)
        self.bind(pos=self.update_bg, size=self.update_bg)

        self.add_widget(Label(text='Haneen Ibrahim ♡', font_size=22, bold=True,
                              color=get_color_from_hex('#ff9ec6'), size_hint_y=0.08))
        self.entry = TextInput(font_size=36, halign='right', readonly=True,
                               background_color=get_color_from_hex('#222222'),
                               foreground_color=(1,1,1,1), size_hint_y=0.14)
        self.add_widget(self.entry)

        buttons = [
            ["sin", "cos", "tan", "√"],
            ["log", "ln", "π", "^"],
            ["!", "(", ")", "e"],
            ["C", "⌫", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
        ]
        grid = GridLayout(cols=4, spacing=6, size_hint_y=0.68)
        for row in buttons:
            for b in row:
                grid.add_widget(self.make_button(b))
        self.add_widget(grid)

        last = BoxLayout(spacing=6, size_hint_y=0.10)
        last.add_widget(self.make_button("0"))
        last.add_widget(self.make_button("."))
        eq = self.make_button("=")
        eq.size_hint_x = 2
        last.add_widget(eq)
        self.add_widget(last)

    def update_bg(self, *args):
        self.bg.pos = self.pos
        self.bg.size = self.size

    def make_button(self, b):
        if b in "0123456789.":
            bg, fg = "#2b2b2b", "white"
        elif b == "=":
            bg, fg = "#ff6fa5", "white"
        elif b in ["C", "⌫"]:
            bg, fg = "#4a4a4a", "#ff9ec6"
        else:
            bg, fg = "#3a3a3a", "#ffb3d1"
        btn = Button(text=b, font_size=22, bold=True,
                     background_normal='', background_color=get_color_from_hex(bg),
                     color=get_color_from_hex('#ffffff') if fg == "white" else get_color_from_hex(fg))
        btn.bind(on_press=lambda x, t=b: self.press(t))
        return btn

    def press(self, x):
        if x == "=":
            try:
                expr = self.entry.text
                expr += ")" * (expr.count("(") - expr.count(")"))
                expr = expr.replace("×", "*").replace("÷", "/")
                expr = expr.replace("^", "**").replace("π", "pi")
                expr = expr.replace("√", "sqrt")
                funcs = {
                    "sin": lambda a: math.sin(math.radians(a)),
                    "cos": lambda a: math.cos(math.radians(a)),
                    "tan": lambda a: math.tan(math.radians(a)),
                    "sqrt": math.sqrt, "log": math.log10,
                    "ln": math.log, "pi": math.pi, "e": math.e,
                    "fact": math.factorial,
                }
                result = eval(expr, {"__builtins__": {}}, funcs)
                self.entry.text = str(round(result, 10))
            except Exception:
                self.entry.text = "error"
        elif x == "C":
            self.entry.text = ""
        elif x == "⌫":
            self.entry.text = self.entry.text[:-1]
        elif x in ["sin", "cos", "tan", "√", "log", "ln"]:
            self.entry.text += x + "("
        elif x == "!":
            self.entry.text += "fact("
        else:
            if self.entry.text == "error":
                self.entry.text = ""
            self.entry.text += x

class HaneenCalculatorApp(App):
    title = "Haneen Ibrahim"
    def build(self):
        return Calculator()

if __name__ == '__main__':
    HaneenCalculatorApp().run()
