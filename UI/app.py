import arabic_reshaper
from bidi.algorithm import get_display
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.text import LabelBase

# register persian font
try:
    LabelBase.register(name='PersianFont', fn_regular='assets/fonts/Amiri-Regular.ttf')
except:
    pass


def fix_text(text):
    # reshape and bidi for rtl
    if not text: return ""
    return get_display(arabic_reshaper.reshape(text))


class PersianInput(TextInput):
    # custom textinput for persian
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.font_name = 'PersianFont'
        self.base_direction = 'rtl'
        self.alignment = 'right'
        self.multiline = False


class Root(BoxLayout):
    # main layout container
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', padding=20, spacing=15, **kwargs)

        # input field
        self.input_field = PersianInput(
            hint_text=fix_text("متن را وارد کنید"),
            size_hint_y=None, height=60
        )

        # scan button
        self.scan_btn = Button(
            text=fix_text("تحلیل"),
            size_hint_y=None, height=50,
            font_name='PersianFont'
        )
        self.scan_btn.bind(on_press=self.on_scan)

        # output display
        self.output_label = Label(
            text=fix_text("خروجی"),
            font_name='PersianFont',
            halign='right'
        )
        self.output_label.bind(size=lambda s, w: setattr(s, 'text_size', (s.width, None)))

        self.add_widget(self.input_field)
        self.add_widget(self.scan_btn)
        self.add_widget(self.output_label)

    def on_scan(self, instance):
        # execute analysis logic
        from core.syllable import analyze_line
        raw_input = self.input_field.text
        if not raw_input.strip(): return

        try:
            results = analyze_line(raw_input)
            out = "  ".join([f"{s.text}[{s.weight}]" for s in results])
            self.output_label.text = fix_text(out)
        except Exception as e:
            self.output_label.text = str(e)


class AruzApp(App):
    # app entry point
    def build(self):
        return Root()
