from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label

from core.syllable import scan_word


class Root(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)

        self.input = TextInput(
            hint_text="Enter Persian text",
            size_hint_y=0.4
        )

        self.button = Button(
            text="Scan",
            size_hint_y=0.2
        )

        self.output = Label(
            text="",
            size_hint_y=0.4
        )

        self.button.bind(on_press=self.analyze)

        self.add_widget(self.input)
        self.add_widget(self.button)
        self.add_widget(self.output)

    def analyze(self, instance):
        text = self.input.text.strip()

        if not text:
            return

        result = scan_word(text)
        self.output.text = result


class AruzApp(App):
    def build(self):
        return Root()

class AruzApp(App):
    def build(self):
        return Root()

class AruzApp(App):
    def build(self):
        return Root()

if __name__ == "__main__":
    AruzApp().run()
