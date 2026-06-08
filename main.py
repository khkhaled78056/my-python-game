import random
from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label


class BounceGame(FloatLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.score = 0

        # 1. Create a Score Tracker at the top of the screen
        self.score_label = Label(
            text="Score: 0",
            size_hint=(1, 0.1),
            pos_hint={"x": 0, "top": 1},
            font_size="24sp",  # 'sp' scales cleanly across different screens
        )
        self.add_widget(self.score_label)

        # 2. Create the Target Button
        self.target = Button(
            text="TAP ME!",
            size_hint=(0.3, 0.15),
            pos_hint={"x": 0.35, "y": 0.4},
            background_color=(0.1, 0.7, 1, 1),  # Bright Cyan
        )

        # 3. Connect the tap gesture to our game function
        self.target.bind(on_press=self.target_tapped)
        self.add_widget(self.target)

    def target_tapped(self, instance):
        # Increase the score when touched
        self.score += 1
        self.score_label.text = f"Score: {self.score}"

        # Teleport the target to a completely new random spot
        new_x = random.uniform(0.0, 0.7)
        new_y = random.uniform(0.1, 0.75)
        self.target.pos_hint = {"x": new_x, "y": new_y}


class MobileGameApp(App):

    def build(self):
        return BounceGame()


if __name__ == "__main__":
    MobileGameApp().run()