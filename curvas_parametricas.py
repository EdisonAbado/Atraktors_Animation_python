from manim import *

class DynamicToObjects(Scene):
    def construct(self):
        sq = Square()
        sq.set_fill(TEAL, opacity=0.5)
        sq.move_to(2.5*LEFT)

        circle = Circle()
        circle.set_fill(RED, opacity = 0.5)

        self.play(DrawBorderThenFill(sq))

        self.play(sq.animate.move_to(ORIGIN))

        self.play(sq.animate.rotate(45 * DEGREES))

        self.play(sq.animate.scale(2))

        self.play(sq.animate.become(circle))

        self.wait(2)