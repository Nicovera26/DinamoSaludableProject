from plan import Plan

class Cliente:
    def __init__(self, identificacion, numero_contacto, fecha_nacimiento, correo):
        self.identificacion = identificacion
        self.numero_contacto = numero_contacto
        self.fecha_nacimiento = fecha_nacimiento
        self.correo = correo
        self.planes = []

    def adquirir_plan(self, plan):
        self.planes.append(plan) 
        print(f"usuartio {self.identificacion} adquirió exitosamente el plan {plan.tipo}")  
            
    def recargar(self, monto, plan):
        if plan.tipo == "prepago":
            plan.recargar(monto)
        else:
            print("Solo se puede recargar un plan de tipo prepago")
            
