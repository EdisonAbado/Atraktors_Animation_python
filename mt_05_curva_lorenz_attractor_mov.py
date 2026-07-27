from manim import *
import numpy as np
from scipy.integrate import solve_ivp

class LorenzAttractorScene(ThreeDScene):
    pos = np.array([0.1, 0.0, 0.0])
    num_points = int(1e4)
    sim_time = 75
    constants = (10, 28, 8/3) # lorenz Attractor

    def construct(self):
        pass

    def get_lorenz_curve(self):
        pts = np.empty((self.num_points, 3))
        x, y, z = pts = self.pos
        dt = self.sim_time / self.num_points
        for i in range(1, self.num_points):
            x_dot, y_dot, z_dot = self.update_curve(t=0, pos=(x, y, z))
            x += x_dot * dt
            y += y_dot * dt
            z += z_dot * dt
            pts[i] = np.array([x, y, z])
        curve = VMobject()
        curve.set_points_as_corners(pts)
        return curve

    def update_curve(self, t, pos):
        x, y, z = pos
        a, b, c = self.constants

        # ecuaciones de lorenz attractor
        x_dot = a * (y - x)
        y_dot = x * (b - z) - y
        z_dot = x * y - c * z

        return np.array([x_dot, y_dot, z_dot])
    
class ImprovedLorenzAttractorScene(LorenzAttractorScene):
    def get_lorenz_curve(self):
        solution = solve_ivp(
            fun = self.update_curve,
            t_span = (0.0, self.sim_time),
            y0 = self.pos,
            dense_output = True
        )
        t_eval = np.linspace(0, self.sim_time, self.num_points)
        pts = solution.sol(t_eval).T 
        curve = VMobject()
        curve.set_points_as_corners(pts)
        return curve

class RotatingLorenzAttractor(ImprovedLorenzAttractorScene):
    def construct(self):
        # configuración inicial de la cámara
        # phi controla la inclinación (0 es desde arriba, 90 es de frente
        self.set_camera_orientation(phi=65 * DEGREES, theta=25 * DEGREES)
        
        # obtenemos la curva profesional (usando Scipy de la clase base)
        lorenz_curve = self.get_lorenz_curve()
        
        # estilo moderna para Manim CE
        lorenz_curve.set_width(config.frame_width / 2.5).center()
        # probar otros gradientes como: set_color_by_gradient(RED, YELLOW, BLUE)
        lorenz_curve.set_color([RED, WHITE, YELLOW])
        
        # iniciamos la rotación ambiental
        # 'rate' es la velocidad de giro (radianes por segundo)
        self.begin_ambient_camera_rotation(rate=0.35)
        
        # animación de creación
        # el Create avanzará mientras la cámara gira
        # aumenté el run_time a 15s para apreciar mejor ambos movimientos
        self.play(
            Create(lorenz_curve), 
            run_time = 15, 
            rate_func=linear # lineal hace que la velocidad de dibujo sea constante
        )
        
        # paramos la rotación (opcional, si quieres que se quede quieto al final)
        self.stop_ambient_camera_rotation()
        
        # Una pausa final para admirar el resultado
        # self.wait(2)


        # manim -pql mt_05_curva_lorenz_attractor_mov.py RotatingLorenzAttractorScene
    


