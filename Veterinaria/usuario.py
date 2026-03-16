class Usuario:
    def __init__(self, nombre, identificacion, correo, telefono):
        self.nombre = self.validar_nombre(nombre)
        self.identificacion = identificacion
        self.correo = self.validar_correo(correo)
        self.telefono = self.validar_telefono(telefono)
        self.tipo = None

    def validar_nombre(self, nombre):
        if not nombre.replace(" ", "").isalpha():
            raise ValueError("El nombre debe contener solo letras y espacios")
        return nombre.title()

    def validar_correo(self, correo):
        correo = correo.lower()
        if ("@" in correo) and ("." in correo[correo.index("@")+1:]) and (correo.count("@") == 1):
            return correo
        else:
            raise ValueError("Correo electrónico no válido")

    def validar_telefono(self, telefono):
        if not telefono.isdigit():
            raise ValueError("El teléfono debe contener solo números")
        if len(telefono) == 10 and telefono[0] == "3":
            return telefono
        else:
            raise ValueError("Número celular no válido")

class Dueño(Usuario):
    def __init__(self, nombre, identificacion, correo, telefono):
        super().__init__(nombre, identificacion, correo, telefono)
        self.tipo = "Dueño"
        self.mascotas = []

    def registrar_mascota(self, mascota):
        self.mascotas.append(mascota)

class Veterinario(Usuario):
    def __init__(self, nombre, identificacion, correo, telefono):
        super().__init__(nombre, identificacion, correo, telefono)
        self.tipo = "Veterinario"
    
    def registrar_diagnostico(self, consulta, diagnostico, tratamiento):
        consulta.diagnostico = diagnostico
        consulta.tratamiento = tratamiento
