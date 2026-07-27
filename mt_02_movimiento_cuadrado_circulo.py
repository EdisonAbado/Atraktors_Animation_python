from manim import *
import numpy as np

class DynamicToObjects(Scene):
    def construct(self):
        # 1. Crear el cuadrado
        sq = Square()
        sq.set_fill(TEAL, opacity=0.5)
        sq.to_edge(LEFT, buff=1)
        sq.rotate(45 * DEGREES)
        
        # Reloj interno para el cuadrado
        sq.time = 0 

        # 2. Crear el círculo
        circle = Circle().set_fill(RED, 0.5)
        circle.set_width(sq.width)
        circle.next_to(sq, DOWN, buff=0.5)

        # 4. Función actualizadora del cuadrado
        def update_square(s, dt):
            s.time += dt 
            s.shift(2 * RIGHT * dt)
            
            # Palpitación con el seno (asegurando que el ancho no sea 0)
            nuevo_ancho = abs(2 * np.sin(s.time))
            if nuevo_ancho < 0.1:
                nuevo_ancho = 0.1
            s.set_width(nuevo_ancho)

        # 5. Aparecen en pantalla
        self.play(Create(sq), FadeIn(circle))
        
        # 6. Activamos los motores (los updaters)
        sq.add_updater(update_square)
        circle.add_updater(lambda c: c.set_width(sq.width).next_to(sq, DOWN, buff=0.5))

        # 7. Dejamos correr el tiempo por 10 segundos
        self.wait(10)

class DifferentRotations(Scene):
    def construct(self):
        left_square = Square(color=BLUE, fill_opacity=0.7).shift(2 * LEFT)
        right_square = Square(color=GREEN, fill_opacity=0.7).shift(2 * RIGHT)
        self.play(
            left_square.animate.rotate(PI), Rotate(right_square, angle=PI), run_time=2
        )
        self.wait()



class TwoTransforms(Scene):
    def transform(self):
        a = Circle()
        b = Square()
        c = Triangle()
        self.play(Transform(a, b))
        self.play(Transform(a, c))
        self.play(FadeOut(a))

    def replacement_transform(self):
        a = Circle()
        b = Square()
        c = Triangle()
        self.play(ReplacementTransform(a, b))
        self.play(ReplacementTransform(b, c))
        self.play(FadeOut(c))

    def construct(self):
        self.transform()
        self.wait(0.5)  # wait for 0.5 seconds
        self.replacement_transform()


class BouncingBall(Scene):
    def construct(self):
        box_width = 12
        box_height = 6
        box = Rectangle(width=box_width, height=box_height)
        box.set_stroke(width=8)

        ball = Dot(radius=0.15, color=YELLOW)
        
        # Velocidades en unidades por segundo
        ball.vx = 5 
        ball.vy = 4 

        def update_circle(c, dt):
            # Aquí están los corchetes intactos
            right_point = c.get_right()[0]
            left_point = c.get_left()[0]
            top_point = c.get_top()[1]
            bottom_point = c.get_bottom()[1]

            # Rebote horizontal
            if right_point >= box_width / 2:
                c.vx = -abs(c.vx) 
            elif left_point <= -box_width / 2:
                c.vx = abs(c.vx)  

            # Rebote vertical
            if top_point >= box_height / 2:
                c.vy = -abs(c.vy) 
            elif bottom_point <= -box_height / 2:
                c.vy = abs(c.vy)  

            # Movimiento con dt
            c.shift((c.vx * RIGHT + c.vy * UP) * dt)

        self.play(Create(box), Create(ball))
        ball.add_updater(update_circle)
        self.wait(10)

# 1. Agregamos los dos puntos al final
class RossePattern(VMobject):
    def __init__(self, radius: float = 2, k: float = 3, **kwargs):
        super().__init__(**kwargs)
        self.radius = radius
        self.k = k

        step_size = 0.05
        # 2. Corregimos np.arange y la sintaxis de TAU
        theta = np.arange(0, TAU + step_size, step_size)

        points = [
            [
                radius * np.cos(k * t) * np.cos(t), # 3. Agregamos la coma
                radius * np.cos(k * t) * np.sin(t), # 3. Agregamos la coma
                0
            ] for t in theta
        ]
        
        # 4. PASO CRUCIAL: Le decimos al objeto que dibuje estos puntos
        self.set_points_smoothly(points)

class ShowingRosePattern(Scene):
    def construct(self):
        cs = [BLUE, WHITE, RED]
        rose = RossePattern(k = 10)
        rose.set_color_by_gradient(cs)

        rose.set_stroke(width=4)
        
        self.play(Create(rose), run_time = 5)

        self.wait()

def get_rose_pattern(k: float, colors: list = [BLUE, WHITE, RED]):
    return RossePattern(k=k).set_color(colors)
    
class AnimatingWithUpdateFunction(Scene):
    
    def construct(self):
        rose = get_rose_pattern(k=0)
        rose.k = 0

        self.play(Create(rose))

        def update_pattern(pat, dt):
            pat.k += dt
            new_pat = get_rose_pattern(k = pat.k)
            pat.become(new_pat)

        rose.add_updater(update_pattern)
        self.wait(10)