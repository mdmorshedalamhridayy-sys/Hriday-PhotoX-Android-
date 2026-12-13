import os
from pathlib import Path
from PIL import Image, ImageEnhance, ImageOps
from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.image import Image as KivyImage
from kivy.uix.slider import Slider
from kivy.uix.popup import Popup
from kivy.uix.filechooser import FileChooserListView
from kivy.core.window import Window
from kivy.graphics.texture import Texture

APP_NAME = "Hriday PhotoX Pro"
BG = (0.035, 0.05, 0.12, 1)
PANEL = (0.075, 0.09, 0.19, 1)
BLUE = (0.05, 0.48, 0.98, 1)
PURPLE = (0.55, 0.20, 0.95, 1)

class PhotoXRoot(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", spacing=dp(8), padding=dp(10), **kwargs)
        self.original = None
        self.current_path = None
        self.preview = KivyImage(allow_stretch=True, keep_ratio=True)
        self.add_widget(self.header())
        self.add_widget(self.preview)
        self.status = Label(text="একটি ছবি খুলুন", size_hint_y=None, height=dp(28), color=(.8,.85,1,1))
        self.add_widget(self.status)
        self.add_widget(self.controls())

    def header(self):
        bar = BoxLayout(size_hint_y=None, height=dp(62), spacing=dp(8))
        logo_path = str(Path(__file__).parent / "assets" / "logo.png")
        if os.path.exists(logo_path):
            logo = KivyImage(source=logo_path, size_hint_x=None, width=dp(54))
            bar.add_widget(logo)
        titlebox = BoxLayout(orientation="vertical")
        titlebox.add_widget(Label(text="[b]Hriday PhotoX Pro[/b]", markup=True, color=(1,1,1,1), halign="left"))
        titlebox.add_widget(Label(text="Edit • Enhance • Create", color=(.55,.65,1,1), font_size="12sp", halign="left"))
        bar.add_widget(titlebox)
        return bar

    def make_button(self, text, callback):
        b = Button(text=text, size_hint_y=None, height=dp(46),
                   background_normal="", background_color=BLUE, color=(1,1,1,1))
        b.bind(on_release=lambda *_: callback())
        return b

    def controls(self):
        panel = BoxLayout(orientation="vertical", spacing=dp(7), size_hint_y=None, height=dp(280))
        row = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(7))
        row.add_widget(self.make_button("ছবি খুলুন", self.open_picker))
        row.add_widget(self.make_button("রিসেট", self.reset))
        row.add_widget(self.make_button("সেভ", self.save_image))
        panel.add_widget(row)
        self.sliders = {}
        for key, label, lo, hi, val in [
            ("brightness","Brightness",0.2,2.0,1.0),
            ("contrast","Contrast",0.2,2.0,1.0),
            ("color","Saturation",0.0,2.0,1.0),
        ]:
            line = BoxLayout(size_hint_y=None, height=dp(54), spacing=dp(6))
            line.add_widget(Label(text=label, size_hint_x=.30, font_size="13sp"))
            slider = Slider(min=lo, max=hi, value=val)
            slider.bind(value=lambda inst, value, k=key: self.adjust(k, value))
            line.add_widget(slider)
            self.sliders[key] = slider
            panel.add_widget(line)
        panel.add_widget(Label(text="Premium Dark Blue • Purple", color=(.65,.55,1,1),
                               size_hint_y=None, height=dp(24), font_size="12sp"))
        return panel

    def open_picker(self):
        chooser = FileChooserListView(path="/storage/emulated/0", filters=["*.png","*.jpg","*.jpeg","*.webp","*.bmp"])
        box = BoxLayout(orientation="vertical", spacing=dp(6))
        box.add_widget(chooser)
        actions = BoxLayout(size_hint_y=None, height=dp(46), spacing=dp(6))
        pop = Popup(title="ছবি নির্বাচন করুন", content=box, size_hint=(.96,.9))
        def load(*_):
            if chooser.selection:
                path = chooser.selection[0]
                pop.dismiss()
                self.load_image(path)
        actions.add_widget(self.make_button("খুলুন", load))
        actions.add_widget(self.make_button("বাতিল", pop.dismiss))
        box.add_widget(actions)
        pop.open()

    def load_image(self, path):
        try:
            self.original = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
            self.current_path = path
            self.apply_adjustments()
            self.status.text = f"{Path(path).name} • {self.original.width} × {self.original.height}"
        except Exception as e:
            self.status.text = f"ছবি খোলা যায়নি: {e}"

    def adjust(self, key, value):
        if self.original is not None:
            self.apply_adjustments()

    def apply_adjustments(self):
        img = self.original.copy()
        img = ImageEnhance.Brightness(img).enhance(self.sliders["brightness"].value)
        img = ImageEnhance.Contrast(img).enhance(self.sliders["contrast"].value)
        img = ImageEnhance.Color(img).enhance(self.sliders["color"].value)
        self.show_image(img)

    def show_image(self, img):
        data = img.tobytes()
        tex = Texture.create(size=img.size, colorfmt="rgb")
        tex.blit_buffer(data, colorfmt="rgb", bufferfmt="ubyte")
        tex.flip_vertical()
        self.preview.texture = tex
        self.preview.canvas.ask_update()

    def reset(self):
        for s in self.sliders.values():
            s.value = 1.0
        if self.original is not None:
            self.apply_adjustments()

    def save_image(self):
        if self.original is None:
            self.status.text = "আগে একটি ছবি খুলুন"
            return
        img = self.original.copy()
        img = ImageEnhance.Brightness(img).enhance(self.sliders["brightness"].value)
        img = ImageEnhance.Contrast(img).enhance(self.sliders["contrast"].value)
        img = ImageEnhance.Color(img).enhance(self.sliders["color"].value)
        out = os.path.join(App.get_running_app().user_data_dir, "Hriday-PhotoX-Edited.jpg")
        img.save(out, quality=95)
        self.status.text = f"সেভ হয়েছে: {out}"

class HridayPhotoXApp(App):
    def build(self):
        self.title = APP_NAME
        Window.clearcolor = BG
        return PhotoXRoot()

if __name__ == "__main__":
    HridayPhotoXApp().run()
