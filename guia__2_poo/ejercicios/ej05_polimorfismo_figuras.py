print("Inicio del programa");

class Empleado():
    def __init__(self, nombre):
        self.nombre = nombre;

    def calcular_pago():
        pass;

class EmpleadoTiempoCompleto (Empleado):
    def __init__(self, nombre, cantPago):
        super().__init__(nombre);

        self.cantPago = cantPago;
        
    def calcular_pago(self):
        print("-- Nuevo usuario de tipo Completo --");
        print(f"A {self.nombre} se le paga {self.cantPago}");

class EmpleadoPorHoras (Empleado):
    def __init__(self,nombre, tarifa, horas):
        super().__init__(nombre);
        self.tarifa = tarifa;
        self.horas = horas;
    
    def calcular_pago(self):
        print("-- Nuevo usuario de tipo Por Horas --");
        cantPago = self.tarifa * self.horas;
        print(f"A {self.nombre} se le paga {cantPago}");

# Lista 0 = Empleados de tiempo completo
# Lista 1 = Empleados por horas
listaEmpleados = [EmpleadoTiempoCompleto("Javier",6,),EmpleadoPorHoras("Sergio", 2,5000), EmpleadoTiempoCompleto("Laura",4,),EmpleadoPorHoras("Erika",2,4000)];

# For para recorrer el listado de empleados a tiempo completo
for i in listaEmpleados:
    i.calcular_pago();

print("Fin del programa");