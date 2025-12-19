from kivy.app import App
from kivy.metrics import dp
from kivy.properties import StringProperty, BooleanProperty
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.stacklayout import StackLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.pagelayout import PageLayout
import time

class WidgetsExample(GridLayout):
    counter = 0
    my_text = StringProperty("Hello!")
    toggled = BooleanProperty(False)
    #slider_value_txt = StringProperty("value")
    text_input_str = StringProperty('foo')
    def on_button_click(self):
        if self.toggled:
            self.counter += 1
            print("Button clicked:", self.counter, "times")
            self.my_text = str(self.counter)

    def on_toggle_button_state(self, toggle_button):
        print("Toggling button state: " + toggle_button.state)
        if toggle_button.state == "down":
            toggle_button.text = "ON"
            self.toggled = True
        else:
            "OFF"
            self.toggled = False

    def on_switch_active(self, switch):
        print("Switch active: " + str(switch.active))

    #def slider_value(self, slider):
       # print("Slider value is: " + str(int(slider.value)))
        #self.slider_value_txt = str(int(slider.value))
    def text_validation(self, input):
        print("Text validation")
        self.text_input_str = input.text






class StackLayoutExample(StackLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "lr-tb"
        #self.padding = dp(10)
        #self.spacing = dp(10)
        for i in range(0, 100):
            size = dp(100)
            b = Button(text=str(i+1), size_hint=(None, None), size=(size, size))
            self.add_widget(b)

#class GridLayoutExample(GridLayout):
    #pass

class AnchorLayoutExample(AnchorLayout):
    pass

class BoxLayoutExample(BoxLayout):
  '''  def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        b1= Button(text="Yann")
        b2=Button(text="Nzoudja")
        self.add_widget(b1)
        self.add_widget(b2)'''
  pass


class MainWidget(Widget):
    pass

class TheLabApp(App):
    pass


TheLabApp().run()
# This is a simple Kivy application that serves as a template for building a more complex app.