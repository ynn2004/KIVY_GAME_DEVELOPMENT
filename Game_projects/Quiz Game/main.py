from astropy.io.fits.scripts.fitscheck import update
from kivy.config import Config
Config.set('graphics', 'width', '900')
Config.set('graphics', 'height', '400')

from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.properties import StringProperty, BooleanProperty
import random
from quiz_dict import dict

class MainWidget(GridLayout):
    quiz_dict = dict
    quiz_text = StringProperty('Quiz')
    label_a = StringProperty('A')
    label_b = StringProperty('B')
    label_c = StringProperty('C')
    loesung = StringProperty('Loesung')

    enable_a = BooleanProperty(True)
    enable_b = BooleanProperty(True)
    enable_c = BooleanProperty(True)
    enable_next = BooleanProperty(False)


    answer_right = False
    quiz = None

    quiz_answer = StringProperty('')

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.update()

    def check_answer(self, label):
        self.enable_a = self.enable_b = self.enable_c = False
        self.quiz_answer = "You choose: " + label + "."
        if label == self.quiz[self.loesung]:
            self.answer_right = True
            self.quiz_answer += " Congratulations! You right!"
        else:
            self.answer_right = False
            self.quiz_answer += "  the right answer is: "+ self.quiz[self.loesung]

        self.enable_next = True


    def on_button_click_a(self):
        print("A pressed")
        self.check_answer(self.label_a)

    def on_button_click_b(self):
        print("B pressed")
        self.check_answer(self.label_b)

    def on_button_click_c(self):
        print("C pressed")
        self.check_answer(self.label_c)

    def on_button_click_next(self):
        print("Next pressed")

        self.update()

    def update(self):
        r = random.randint(0, len(self.quiz_dict)-1)
        self.quiz = self.quiz_dict[r]
        self.quiz_text = self.quiz['frage']
        self.label_a = self.quiz['a']
        self.label_b = self.quiz['b']
        self.label_c = self.quiz['c']
        self.loesung = self.quiz['loesung']
        self.enable_a = self.enable_b = self.enable_c = True
        self.quiz_answer = ""


class QuizApp(App):
    pass


QuizApp().run()