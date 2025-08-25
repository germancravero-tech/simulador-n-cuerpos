import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# --- PARÁMETROS DE LA SIMULACIÓN ---
G = 1.0
DT = 0.005

# --- CLASE PARA LOS CUERPOS CELESTES ---
class Body:
    def __init__(self, mass, position, velocity, name=""):
        self.mass = mass
        self.position = np.array(position, dtype=float)
        self.velocity = np.array(velocity, dtype=float)
        self.name = name

# --- MOTOR DE FÍSICA ---
def calculate_gravity_force(body1, body2):
    dist_vec = body2.position - body1.position
    dist_mag = np.linalg.norm(dist_vec) + 1e-9
    direction_vec = dist_vec / dist_mag
    force_mag = (G * body1.mass * body2.mass) / (dist_mag ** 2)
    force_vec = force_mag * direction_vec
    return force_vec

def update_bodies(bodies):
    body1 = bodies[0]
    body2 = bodies[1]
    force_on_1 = calculate_gravity_force(body1, body2)
    force_on_2 = -force_on_1
    acceleration1 = force_on_1 / body1.mass
    acceleration2 = force_on_2 / body2.mass
    body1.velocity += acceleration1 * DT
    body2.velocity += acceleration2 * DT
    body1.position += body1.velocity * DT
    body2.position += body2.velocity * DT

# --- CONFIGURACIÓN DE LA ESCENA INICIAL ---
star = Body(mass=39500.0, position=[0, 0], velocity=[0, -50], name="Estrella")
planet = Body(mass=500.0, position=[20, 0], velocity=[0, 0], name="Planeta")
all_bodies = [star, planet]

# --- VISUALIZACIÓN Y ANIMACIÓN ---
fig, ax = plt.subplots()
ax.set_aspect('equal')
ax.set_xlim(-50, 50)
ax.set_ylim(-50, 50)
ax.grid()
ax.set_title("Simulación Gravitacional de 2 Cuerpos")
ax.set_xlabel("Posición X")
ax.set_ylabel("Posición Y")

star_plot, = ax.plot([], [], 'o', ms=10, color='yellow', label=star.name)
planet_plot, = ax.plot([], [], 'o', ms=5, color='blue', label=planet.name)
ax.legend()

def init():
    star_plot.set_data([], [])
    planet_plot.set_data([], [])
    return star_plot, planet_plot

def animate(frame):
    update_bodies(all_bodies)
    star_pos = all_bodies[0].position
    planet_pos = all_bodies[1].position
    
    # LA CORRECCIÓN ESTÁ AQUÍ: envolvemos las coordenadas en listas
    star_plot.set_data([star_pos[0]], [star_pos[1]])
    planet_plot.set_data([planet_pos[0]], [planet_pos[1]])
    
    return star_plot, planet_plot

ani = FuncAnimation(fig, animate, frames=2000, interval=10, init_func=init, blit=False)

plt.show()