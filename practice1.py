from manim import *

class MakingSquare(Scene):
    def construct(self):
        sq = VMobject()
        points = [
            [1, 1, 0], 
            [1, -1, 0],
            [-1, -1, 0],
            [-1, 1, 0]
        ]
        dots = VGroup(*[Dot(p) for p in points])
        self.add(dots)

        sq.set_points_as_corners(points)
       #  self.play(Create(sq), run_time = 2) # hasta aquí es en conexion de puntos en ciclo cerrado

        sq.add_points_as_corners([[1, 1, 0]]) # agregar un quinto punto para que la animación termine en este punto

        self.play(Create(sq), run_time = 2) # se cierra el cuadrado

        self.play(sq.animate.make_smooth(), run_time = 1.5) # se anima el suavizado

        self.play(sq.animate.make_jagged(), run_time = 1.5)

        self.wait(2) #eperamos 2 minutos para admirar la animacion

        # .set_points_as_corners
        # + .make_smooth
        # = .set_points_smoothly



        