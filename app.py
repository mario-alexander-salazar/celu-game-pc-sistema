from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# --- 1. DEFINICIÓN DE CLASES (Cumpliendo Diagrama de Clases UML) ---

# Clase Padre (Herencia)
class Persona:
    def __init__(self, nombre, cedula, telefono):
        self.nombre = nombre
        self.cedula = cedula
        self.telefono = telefono

# Clase Hija 1 (Hereda de Persona)
class Cliente(Persona):
    def __init__(self, nombre, cedula, telefono, direccion):
        super().__init__(nombre, cedula, telefono)
        self.direccion = direccion
        self.historial_ordenes = [] # Agregación

# Clase Hija 2 (Hereda de Persona)
class Tecnico(Persona):
    def __init__(self, nombre, cedula, telefono, especialidad):
        super().__init__(nombre, cedula, telefono)
        self.especialidad = especialidad

# Clase para Composición (Parte de la Orden)
class DetalleOrden:
    def __init__(self, servicio, costo):
        self.servicio = servicio
        self.costo = float(costo)

# Clase Principal (Todo)
class OrdenServicio:
    def __init__(self, id_orden, cliente, equipo, falla):
        self.id_orden = id_orden
        self.fecha = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.cliente = cliente # Asociación
        self.equipo = equipo
        self.falla = falla
        self.estado = "Ingresado"
        self.detalles = [] # Composición: Lista de objetos DetalleOrden

    def agregar_detalle(self, servicio, costo):
        nuevo_detalle = DetalleOrden(servicio, costo)
        self.detalles.append(nuevo_detalle)

    def calcular_total(self):
        return sum(d.costo for d in self.detalles)

# --- 2. BASE DE DATOS SIMULADA (Listas en memoria) ---
clientes_db = []
ordenes_db = []
tecnicos_db = [Tecnico("Tu Papa", "170000001", "0999999", "Hardware"), Tecnico("Tu", "170000002", "0988888", "Software")]

# --- 3. RUTAS DEL SISTEMA (Controlador) ---

@app.route('/')
def home():
    # Dashboard: Muestra resumen
    total_ordenes = len(ordenes_db)
    return render_template('index.html', ordenes=ordenes_db, total=total_ordenes)

@app.route('/nueva_orden', methods=['POST'])
def nueva_orden():
    # Recibir datos del formulario (Wireframe de Registro)
    nombre = request.form['nombre']
    cedula = request.form['cedula']
    telefono = request.form['telefono']
    equipo = request.form['equipo']
    falla = request.form['falla']

    # Lógica de Negocio
    # 1. Buscar o Crear Cliente
    cliente_obj = next((c for c in clientes_db if c.cedula == cedula), None)
    if not cliente_obj:
        cliente_obj = Cliente(nombre, cedula, telefono, "Dirección Local")
        clientes_db.append(cliente_obj)
    
    # 2. Crear Orden
    nuevo_id = len(ordenes_db) + 1
    nueva_orden = OrdenServicio(nuevo_id, cliente_obj, equipo, falla)
    
    # 3. Guardar
    ordenes_db.append(nueva_orden)
    
    return redirect(url_for('home'))

@app.route('/actualizar/<int:id_orden>', methods=['POST'])
def actualizar(id_orden):
    # Simula el proceso de diagnóstico y reparación
    orden = next((o for o in ordenes_db if o.id_orden == id_orden), None)
    if orden:
        accion = request.form['accion']
        if accion == "diagnosticar":
            orden.estado = "Diagnosticado"
            orden.agregar_detalle("Revisión Técnica", 10.00)
        elif accion == "reparar":
            orden.estado = "Reparado"
            orden.agregar_detalle("Repuesto/Mano de Obra", 25.00)
        elif accion == "entregar":
            orden.estado = "Entregado"
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)