
import tkinter as tk
from tkinter import messagebox
import random
from modelo_espacial import Planeta, SateliteNatural, SateliteArtificial, Cohete, CentroControl

class SimuladorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador Espacial - Ejercicio 3")
        self.root.geometry("800x600")

        self.canvas = tk.Canvas(root, bg="#0b1026", width=600, height=600)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.panel = tk.Frame(root, bg="gray", width=200)
        self.panel.pack(side=tk.RIGHT, fill=tk.Y)

        self.info_label = tk.Label(self.panel, text="Info Objeto", bg="gray", fg="white", justify=tk.LEFT)
        self.info_label.pack(pady=20, padx=10)

        self.btn_avanzar = tk.Button(self.panel, text="Avanzar 1 paso", command=self.avanzar_un_paso)
        self.btn_avanzar.pack(pady=5)

        self.btn_animar = tk.Button(self.panel, text="Iniciar Animación", command=self.toggle_animacion)
        self.btn_animar.pack(pady=5)

        self.animando = False

        self.objetos = []
        self.crear_datos_demo()
        self.dibujar_objetos()

    def crear_datos_demo(self):
        cc = CentroControl("ESA Ops", "Europa", 20)

        tierra = Planeta("Tierra", "Solar", 5.9e24, 300, 300, 0, 0, 6000, 1, True)
        
        luna = SateliteNatural("Luna", "Solar", 7e22, 450, 300, 0, 2, "Tierra", 384000)
        sat = SateliteArtificial("Sat-X", "ESA", "EU", 300, 200, 3, 0, "Orbita", cc, "Tierra", 400, "Obs")
        cohete = Cohete("Ariane 6", "ESA", "EU", 300, 500, 0, -2, "Lanzamiento", cc, 5000, 1000)

        self.objetos = [tierra, luna, sat, cohete]
        self.graficos = {}

    def dibujar_objetos(self):
        self.canvas.delete("all")
        for obj in self.objetos:
            if isinstance(obj, Planeta):
                color = "blue"
                size = 30
                shape = "circle"
            elif isinstance(obj, SateliteNatural):
                color = "white"
                size = 10
                shape = "circle"
            elif isinstance(obj, Cohete):
                color = "orange"
                size = 15
                shape = "square" 
            else: 
                color = "red"
                size = 8
                shape = "square"

            x, y = obj.x, obj.y
            
            if shape == "circle":
                tag = self.canvas.create_oval(x-size, y-size, x+size, y+size, fill=color, outline="white")
            else:
                tag = self.canvas.create_rectangle(x-size, y-size, x+size, y+size, fill=color, outline="white")
            
            self.graficos[obj] = tag
            
            self.canvas.tag_bind(tag, "<Button-1>", lambda event, o=obj: self.mostrar_info(o))

    def avanzar_un_paso(self):
        for obj in self.objetos:
            if obj.x > 600 or obj.x < 0: obj.vx *= -1
            if obj.y > 600 or obj.y < 0: obj.vy *= -1
            
            obj.avanzar_tiempo()
            
            dx = obj.vx
            dy = obj.vy
            tag = self.graficos[obj]
            self.canvas.move(tag, dx, dy)
        
        if hasattr(self, 'seleccionado'):
            self.mostrar_info(self.seleccionado)

    def toggle_animacion(self):
        self.animando = not self.animando
        if self.animando:
            self.btn_animar.config(text="Parar Animación")
            self.bucle_animacion()
        else:
            self.btn_animar.config(text="Iniciar Animación")

    def bucle_animacion(self):
        if self.animando:
            self.avanzar_un_paso()
            self.root.after(50, self.bucle_animacion)

    def mostrar_info(self, obj):
        self.seleccionado = obj
        texto = f"Nombre: {getattr(obj, 'nombre', getattr(obj, 'id_mision', 'N/A'))}\n"
        texto += f"Tipo: {type(obj).__name__}\n"
        texto += f"Pos: ({obj.x:.1f}, {obj.y:.1f})\n"
        texto += f"Vel: ({obj.vx:.1f}, {obj.vy:.1f})\n"
        
        if isinstance(obj, Cohete):
             texto += f"Fuel: {obj.propulsion.cantidad_combustible}"
        
        self.info_label.config(text=texto)

if __name__ == "__main__":
    root = tk.Tk()
    app = SimuladorApp(root)
    root.mainloop()