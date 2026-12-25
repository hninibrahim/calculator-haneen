from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput

class Calc(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
        self.add_widget(Label(text='Haneen Ibrahim', font_size='32sp', size_hint_y=0.12))
        self.display = TextInput(font_size='64sp', halign='right', multiline=False, size_hint_y=0.22)
        self.add_widget(self.display)
        grid = GridLayout(cols=4)
        for text in ['7','8','9','÷','4','5','6','×','1','2','3','-','C','0','=','+']:
            btn = Button(text=text, font_size='40sp')
            btn.bind(on_press=self.press)
            grid.add_widget(btn)
        self.add_widget(grid)

    def press(self, btn):
        if btn.text == 'C':
            self.display.text = ''
        elif btn.text == '=':
            try:
                expr = self.display.text.replace('×','*').replace('÷','/')
                self.display.text = str(eval(expr))
            except:
                self.display.text = 'Error'
        else:
            self.display.text += btn.text

class CalculatorApp(App):
    def build(self):
        return Calc()

if __name__ == '__main__':
    CalculatorApp().run()
