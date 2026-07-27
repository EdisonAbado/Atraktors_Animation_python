from manim import *

class UpdateExample(Scene):
    def construct(self):
        sq = Square().set_fill(TEAL, 0.5)
        sq.to_edge(LEFT, buff = 1)
        sq.rotate(45*DEGREES)

        # 1. Agregamos 'dt' como segundo parámetro
        # def update_square(s, dt):
            # 2. Multiplicamos la dirección por 'dt'
            # s.shift(RIGHT * 1 * dt)

        def update_square(s, dt):
           s.shift(2*RIGHT * dt)
           s.rotate(-5 * DEGREES)

        self.play(Create(sq))
        sq.add_updater(update_square)

        self.wait(5)