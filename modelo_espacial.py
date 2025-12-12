class SistemaPropulsion:
    def __init__(self, tipo_combustible, cantidad_combustible, empuje_max):
        self.tipo_combustible = tipo_combustible
        self.cantidad_combustible = cantidad_combustible
        self.empuje_max = empuje_max

    def consumir_combustible(self, cantidad):
        if self.cantidad_combustible >= cantidad:
            self.cantidad_combustible -= cantidad
            return True
        return False

    def queda_combustible(self):
        return self.cantidad_combustible > 0

class SistemaComunicaciones:
    def __init__(self, potencia_max, frecuencias):
        self.potencia_max = potencia_max
        self.frecuencias = frecuencias 
        self.operativo = True 

    def enviar_mensaje(self, mensaje):
        if self.operativo:
            print(f"[COMMS]: Enviando '{mensaje}' a {self.potencia_max}W.")
        else:
            print("[COMMS]: Error, sistema averiado.")

class CentroControl:
    def __init__(self, nombre, pais, operadores):
        self.nombre = nombre
        self.pais = pais
        self.operadores = operadores

    def enviar_orden(self, estructura, orden):
        print(f"[{self.nombre}] enviando orden a {estructura.id_mision}: {orden}")


class CuerpoCeleste:
    def __init__(self, nombre, tipo, sistema_estelar, masa, x, y, vx, vy):
        self.nombre = nombre
        self.tipo = tipo
        self.sistema_estelar = sistema_estelar
        self.masa = masa
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy

    def avanzar_tiempo(self):
        self.x += self.vx
        self.y += self.vy

    def __str__(self):
        return f"{self.nombre} ({self.tipo}) pos:({self.x}, {self.y})"

class EstructuraEspacial:
    def __init__(self, id_mision, agencia, pais, x, y, vx, vy, estado, centro_control):
        self.id_mision = id_mision
        self.agencia = agencia
        self.pais = pais
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.estado = estado
        self.centro_control = centro_control

    def avanzar_tiempo(self):
        self.x += self.vx
        self.y += self.vy

    def __str__(self):
        return f"Misión: {self.id_mision} [{self.estado}] pos:({self.x}, {self.y})"


class Planeta(CuerpoCeleste):
    def __init__(self, nombre, sistema_estelar, masa, x, y, vx, vy, radio, max_satelites, tiene_atmosfera):
        super().__init__(nombre, "Planeta", sistema_estelar, masa, x, y, vx, vy)
        self.radio = radio
        self.max_satelites = max_satelites
        self.tiene_atmosfera = tiene_atmosfera

class SateliteNatural(CuerpoCeleste):
    def __init__(self, nombre, sistema_estelar, masa, x, y, vx, vy, cuerpo_orbitado, distancia_media):
        super().__init__(nombre, "Satélite Natural", sistema_estelar, masa, x, y, vx, vy)
        self.cuerpo_orbitado = cuerpo_orbitado
        self.distancia_media = distancia_media


class SateliteArtificial(EstructuraEspacial):
    def __init__(self, id_mision, agencia, pais, x, y, vx, vy, estado, centro_control, cuerpo_orbitado, altura, funcion):
        super().__init__(id_mision, agencia, pais, x, y, vx, vy, estado, centro_control)
        self.cuerpo_orbitado = cuerpo_orbitado
        self.altura = altura
        self.funcion = funcion
        self.comunicaciones = SistemaComunicaciones(100, ["UHF", "S-Band"])

class Cohete(EstructuraEspacial):
    def __init__(self, id_mision, agencia, pais, x, y, vx, vy, estado, centro_control, empuje_total, carga_max):
        super().__init__(id_mision, agencia, pais, x, y, vx, vy, estado, centro_control)
        self.empuje_total = empuje_total
        self.carga_max = carga_max
        self.lanzamientos = 0
        self.propulsion = SistemaPropulsion("Hidrógeno Líquido", 1000, empuje_total)

class SistemaPlanetario:
    def __init__(self, nombre, estrella):
        self.nombre = nombre
        self.estrella = estrella
        self.cuerpos = []

    def agregar_cuerpo(self, cuerpo):
        self.cuerpos.append(cuerpo)

class Constelacion:
    def __init__(self, nombre, tipo_orbita):
        # [cite: 77-78]
        self.nombre = nombre
        self.tipo_orbita = tipo_orbita
        self.satelites = [] 

    def agregar_satelite(self, sat):
        self.satelites.append(sat)

if __name__ == "__main__":
    print("--- INICIO SIMULACIÓN CONSOLA ---")

    houston = CentroControl("Houston", "USA", 50)

    sistema_solar = SistemaPlanetario("Sistema Solar", "Sol")
    tierra = Planeta("Tierra", "Sistema Solar", 5.97e24, 0, 0, 0, 0, 6371, 1, True)
    luna = SateliteNatural("Luna", "Sistema Solar", 7.34e22, 10, 10, 1, 0, "Tierra", 384400)
    
    sistema_solar.agregar_cuerpo(tierra)
    sistema_solar.agregar_cuerpo(luna)

    starlink_net = Constelacion("Starlink Alpha", "LEO") 
    
    sat1 = SateliteArtificial("Sat-1", "SpaceX", "USA", 2, 2, 1, 1, "En órbita", houston, "Tierra", 550, "Internet")
    cohete1 = Cohete("Falcon-9", "SpaceX", "USA", 0, 0, 0, 5, "En plataforma", houston, 7600, 22800)

    starlink_net.agregar_satelite(sat1)

    print("\n--- ESTADO INICIAL ---")
    print(tierra)
    print(luna)
    print(sat1)
    print(f"Cohete Propulsión: {cohete1.propulsion.cantidad_combustible}L") 

    print("\n... Ejecutando simulación ...")
    luna.avanzar_tiempo() 
    sat1.avanzar_tiempo()
    
    cohete1.estado = "En lanzamiento"
    cohete1.propulsion.consumir_combustible(200)
    cohete1.avanzar_tiempo()

    houston.enviar_orden(sat1, "Ajustar paneles solares")

    print("\n--- ESTADO FINAL ---")
    print(luna)
    print(sat1)
    print(f"Cohete Estado: {cohete1.estado}")
    print(f"Cohete Propulsión: {cohete1.propulsion.cantidad_combustible}L")