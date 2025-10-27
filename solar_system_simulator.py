'''
Shahzaib Awan
12/08/2023
CS 152 - A

this program is a solar system simulator that uses 
the tkinter and ttk modules to create a GUI and 
the math module to calculate the positions of the
celestial bodies in the solar system. It uses the
CelestialBody class to create the sun, planets and
moons and the SolarSystemSimulator class to create
the GUI and the dropdown menu to select the solar
system to be simulated. It also uses the Sun, Planet
and Moon classes to create the sun, planets and moons.
Once the solar system is selected, the program creates
a visual representation of the solar system with the 
bodies and their names moving in their orbits.
It also gives a fun fact about every system.

to To run this program type
python3 solar_system_simulator.py in the command line'''

import tkinter as tk
from tkinter import ttk
import math

class CelestialBody:
    '''Class to represent a celestial body in the solar system
    Attributes: canvas, name, color, radius, orbit_radius, orbit_speed, angle
    Methods: update_position'''


    def __init__(self, canvas, name, color, radius, orbit_radius, orbit_speed):
        '''Constructor for the CelestialBody class'''
        self.canvas = canvas
        self.name = name
        self.color = color
        self.radius = radius
        self.orbit_radius = orbit_radius
        self.orbit_speed = orbit_speed
        self.angle = 0

        self.body = canvas.create_oval(0, 0, 0, 0, fill=color)
        self.label = canvas.create_text(0, 0, text=name, fill="white")


    def update_position(self):
        '''Function to update the position of the celestial body
        and redraw it on the canvas'''
        self.angle += self.orbit_speed
        new_x = 400 + self.orbit_radius * math.cos(math.radians(self.angle))
        new_y = 400 + self.orbit_radius * math.sin(math.radians(self.angle))

        self.canvas.coords(self.body, new_x - self.radius, new_y - self.radius, new_x + self.radius, new_y + self.radius)
        self.canvas.coords(self.label, new_x, new_y)

class Sun(CelestialBody):
    '''Class to represent the sun in the solar system'''


    def __init__(self, canvas):
        '''Constructor for the Sun class'''
        super().__init__(canvas, "Sun", "yellow", 30, 0, 0)

class Planet(CelestialBody):
    '''Class to represent a planet in the solar system'''


    def __init__(self, canvas, name, color, radius, orbit_radius, orbit_speed):
        '''Constructor for the Planet class'''
        super().__init__(canvas, name, color, radius, orbit_radius, orbit_speed)

class Moon(CelestialBody):
    '''Class to represent a moon in the solar system'''


    def __init__(self, canvas, name, color, radius, orbit_radius, orbit_speed, parent_planet):
        '''Constructor for the Moon class'''
        super().__init__(canvas, name, color, radius, orbit_radius, orbit_speed)
        self.parent_planet = parent_planet


    def update_position(self):
        '''Function to update the position of the moon
        and redraw it on the canvas'''
        self.angle += self.orbit_speed
        parent_coords = self.canvas.coords(self.parent_planet.body)
        parent_center_x = (parent_coords[0] + parent_coords[2]) / 2
        parent_center_y = (parent_coords[1] + parent_coords[3]) / 2

        new_x = parent_center_x + self.orbit_radius * math.cos(math.radians(self.angle))
        new_y = parent_center_y + self.orbit_radius * math.sin(math.radians(self.angle))

        self.canvas.coords(self.body, new_x - self.radius, new_y - self.radius, new_x + self.radius, new_y + self.radius)
        self.canvas.coords(self.label, new_x, new_y)


class SolarSystemSimulator:
    '''Class to represent the solar system simulator
    with a GUI created using tkinter and ttk modules
    it has a canvas to draw the solar system and a dropdown menu
    to select the solar system to be simulated. We use a class
    because it is easier to create multiple instances of the
    solar system simulator using global variables and it is
    easier to manage the code.'''

    def __init__(self, root):
        '''Constructor for the SolarSystemSimulator class'''
        self.root = root
        self.root.title("Solar System Simulator")

        self.canvas = tk.Canvas(root, width=800, height=800, bg="black")
        self.canvas.grid(column=0, row=0, padx=10, pady=10)

        self.background_image = tk.PhotoImage(file="back.gif")
        self.canvas.create_image(400, 400, image=self.background_image)

        self.label = self.canvas.create_text(400, 100, text="Choose what planet you want to go to", fill="white")

        # Dropdown menu for selecting solar system
        self.system_choice = tk.StringVar()
        self.system_dropdown = ttk.Combobox(root, textvariable=self.system_choice, values=["Solar System", "Mercury System", "Venus System" ,"Earth System", "Mars System", "Jupiter System", "Saturn System", "Uranus System", "Neptune System"])
        self.system_dropdown.grid(column=0, row=1, padx=10, pady=10)
        self.system_dropdown.set("Please select")  # Default selection

        # Button to start the simulation
        start_button = tk.Button(root, text="Start Simulation", command=self.start_simulation)
        start_button.grid(column=1, row=1, padx=10, pady=10)

        self.celestials = []


    def start_simulation(self):
        '''Function to start the simulation using the selected solar system'''
        selected_system = self.system_choice.get()
        self.plot_solar_system(selected_system)


    def plot_solar_system(self, selected_system):
        '''Function to plot the solar system based on the selected solar system
        and delete the previous solar system'''
        if selected_system == "Solar System":
            self.create_solar_system()
        elif selected_system == "Mercury System":
            self.create_mercury_system()
        elif selected_system == "Venus System":
            self.create_venus_system()
        elif selected_system == "Earth System":
            self.create_earth_system()
        elif selected_system == "Mars System":
            self.create_mars_system()
        elif selected_system == "Jupiter System":
            self.create_jupiter_system()
        elif selected_system == "Saturn System":
            self.create_saturn_system()
        elif selected_system == "Uranus System":
            self.create_uranus_system()
        elif selected_system == "Neptune System":
            self.create_neptune_system()


    def create_solar_system(self):
        '''Function to create the solar system with the sun and all the planets
        it uses the CelestialBody class to create the sun and planets'''
        sun = Sun(self.canvas)

        # Create Planets
        mercury = Planet(self.canvas, "Mercury", "gray", 3, 30, 2.1)
        venus = Planet(self.canvas, "Venus", "orange", 7, 55, 0.86)
        earth = Planet(self.canvas, "Earth", "blue", 7, 80, 0.24)
        mars = Planet(self.canvas, "Mars", "red", 5, 110, 0.12)
        jupiter = Planet(self.canvas, "Jupiter", "tan", 15, 150, 0.02)
        saturn = Planet(self.canvas, "Saturn", "gold", 12, 230, 0.007)
        uranus = Planet(self.canvas, "Uranus", "lightblue", 10, 310, 0.002)
        neptune = Planet(self.canvas, "Neptune", "darkblue", 9, 380, 0.001)
        moon_earth = Moon(self.canvas, "Moon", "gray", 2, 15, 1.5, earth)

        self.canvas.delete(self.label)
        self.label = self.canvas.create_text(400, 100, text="Did you Know? The sun accounts for 99. 8% of the whole mass of the Solar System.", fill="white")
        for body in self.celestials:
            self.canvas.delete(body.body)
            self.canvas.delete(body.label)

        self.celestials = [sun, mercury, venus, earth, mars, jupiter, saturn, uranus, neptune, moon_earth]
        self.update_celestials()


    def create_mercury_system(self):
        '''Function to create the mercury system'''
        mercury = Planet(self.canvas, "Mercury", "gray", 3, 0, 0)
        self.canvas.delete(self.label)
        self.label = self.canvas.create_text(400, 100, text="Did you Know? Mercury is hot, but it has ice on its surface", fill="white")
        for body in self.celestials:
            self.canvas.delete(body.body)
            self.canvas.delete(body.label)
        self.celestials = [mercury]
        self.update_celestials()


    def create_venus_system(self):
        '''Function to create the venus system'''
        venus = Planet(self.canvas, "Venus", "orange", 7, 0, 0)
        self.canvas.delete(self.label)
        self.label = self.canvas.create_text(400, 100, text="Did you Know? A day on Venus is longer than a year.", fill="white")
        for body in self.celestials:
            self.canvas.delete(body.body)
            self.canvas.delete(body.label)
        self.celestials = [venus]
        self.update_celestials()
    

    def create_earth_system(self):
        '''Function to create the earth system'''
        earth = Planet(self.canvas, "Earth", "blue", 7, 0, 0)
        moon = Moon(self.canvas, "Moon", "gray", 2, 15, 1.5, earth)
        self.canvas.delete(self.label)
        self.label = self.canvas.create_text(400, 100, text="Did you Know? Earth is in the middle of nowhere. So, there's stars below you right now. There is no true 'bottom' of things.", fill="white")
        for body in self.celestials:
            self.canvas.delete(body.body)
            self.canvas.delete(body.label)

        self.celestials = [earth, moon]
        self.update_celestials()


    def create_mars_system(self):
        '''Function to create the mars system'''
        mars = Planet(self.canvas, "Mars", "red", 5, 0, 0)
        moon_phobos = Moon(self.canvas, "Phobos", "gray", 2, 20, 2, mars)
        moon_deimos = Moon(self.canvas, "Deimos", "lightgray", 1, 30, 1, mars)
        self.canvas.delete(self.label)
        self.label = self.canvas.create_text(400, 100, text="Did you Know? The largest volcano is Olympus Mons on Mars. It is almost 3 times as tall as Mount Everest.", fill="white")
        for body in self.celestials:
            self.canvas.delete(body.body)
            self.canvas.delete(body.label)

        self.celestials = [mars, moon_phobos, moon_deimos]
        self.update_celestials()


    def create_jupiter_system(self):
        '''Function to create the jupiter system'''
        jupiter = Planet(self.canvas, "Jupiter", "tan", 15, 0, 0)
        moon_io = Moon(self.canvas, "Io", "gray", 2, 20, 2, jupiter)
        moon_europa = Moon(self.canvas, "Europa", "lightgray", 1, 30, 1, jupiter)
        moon_ganymede = Moon(self.canvas, "Ganymede", "gray", 2, 40, 2, jupiter)
        moon_callisto = Moon(self.canvas, "Callisto", "lightgray", 1, 50, 1.5, jupiter)
        moon_amalthea = Moon(self.canvas, "Amalthea", "lightgray", 1, 15, 1, jupiter)
        moon_adrastea = Moon(self.canvas, "Adrastea", "gray", 2, 25, 2.5, jupiter)
        self.canvas.delete(self.label)
        self.label = self.canvas.create_text(400, 100, text="Did you Know? Jupiter has more than double the mass of all the other planets combined.", fill="white")
        for body in self.celestials:
            self.canvas.delete(body.body)
            self.canvas.delete(body.label)

        self.celestials = [jupiter, moon_io, moon_europa, moon_ganymede, moon_callisto, moon_amalthea, moon_adrastea]
        self.update_celestials()


    def create_saturn_system(self):
        '''Function to create the saturn system'''
        saturn = Planet(self.canvas, "Saturn", "gold", 12, 0, 0)
        moon_titan = Moon(self.canvas, "Titan", "gray", 2, 20, 2, saturn)
        moon_rhea = Moon(self.canvas, "Rhea", "lightgray", 1, 30, 1, saturn)
        moon_iapetus = Moon(self.canvas, "Iapetus", "gray", 2, 40, 2, saturn)
        moon_dione = Moon(self.canvas, "Dione", "lightgray", 1, 25, 1, saturn)
        moon_enceladus = Moon(self.canvas, "Enceladus", "gray", 2, 35, 2, saturn)
        self.canvas.delete(self.label)
        self.label = self.canvas.create_text(400, 100, text="Did you Know? Titan, Saturn's biggest moon, is the only moon that has an atmosphere.", fill="white")
        for body in self.celestials:
            self.canvas.delete(body.body)
            self.canvas.delete(body.label)

        self.celestials = [saturn, moon_titan, moon_rhea, moon_iapetus, moon_dione, moon_enceladus]
        self.update_celestials()


    def create_uranus_system(self):
        '''Function to create the uranus system'''
        uranus = Planet(self.canvas, "Uranus", "lightblue", 10, 0, 0)
        moon_oberon = Moon(self.canvas, "Oberon", "gray", 2, 20, 2, uranus)
        moon_titania = Moon(self.canvas, "Titania", "lightgray", 1, 30, 1, uranus)
        moon_umbriel = Moon(self.canvas, "Umbriel", "gray", 2, 40, 2, uranus)
        moon_miranda = Moon(self.canvas, "Miranda", "lightgray", 1, 25, 1, uranus)
        moon_caliban = Moon(self.canvas, "Caliban", "gray", 2, 35, 2, uranus)
        self.canvas.delete(self.label)
        self.label = self.canvas.create_text(400, 100, text="Did you Know? Uranus has only been visited by a single spacecraft, Voyager 2.", fill="white")
        for body in self.celestials:
            self.canvas.delete(body.body)
            self.canvas.delete(body.label)

        self.celestials = [uranus, moon_oberon, moon_titania, moon_umbriel, moon_miranda, moon_caliban]
        self.update_celestials()


    def create_neptune_system(self):
        '''Function to create the neptune system'''
        neptune = Planet(self.canvas, "Neptune", "darkblue", 9, 0, 0)
        moon_triton = Moon(self.canvas, "Triton", "gray", 2, 20, 2, neptune)
        moon_proteus = Moon(self.canvas, "Proteus", "lightgray", 1, 30, 1, neptune)
        moon_nereid = Moon(self.canvas, "Nereid", "gray", 2, 40, 2, neptune)
        moon_despina = Moon(self.canvas, "Despina", "lightgray", 1, 25, 1, neptune)
        moon_galatea = Moon(self.canvas, "Galatea", "gray", 2, 35, 2, neptune)
        self.canvas.delete(self.label)
        self.label = self.canvas.create_text(400, 100, text="Did you Know? A year on Neptune is 165 years long.", fill="white")
        for body in self.celestials:
            self.canvas.delete(body.body)
            self.canvas.delete(body.label)

        self.celestials = [neptune, moon_triton, moon_proteus, moon_nereid, moon_despina, moon_galatea]
        self.update_celestials()


    def update_celestials(self):
        '''Function to update the positions of the celestial bodies'''
        for body in self.celestials:
            body.update_position()

        self.root.after(33, self.update_celestials)


def main():
    '''Main function for the solar system simulator
    which creates the window and the solar system simulator object'''
    root = tk.Tk()
    app = SolarSystemSimulator(root)
    root.mainloop()


if __name__ == "__main__":
    """We use the main function so it only runs when you call it from the terminal.
    So when you import it in another file it does not run code inside the main function
    """
    main()