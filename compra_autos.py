# =====================
# SISTEMA DE VENTA DE AUTOS CON TKINTER
# =====================

import tkinter as tk
from tkinter import messagebox  # Para mostrar mensajes emergentes
from tkinter import ttk         # Widgets temáticos como Combobox
from datetime import datetime   # Para fecha y hora actuales
import os                       # Para imprimir archivos en Windows

# Lista de autos disponibles: (marca, modelo, precio)
autos_disponibles = [
    ("Toyota", "Corolla 2023", 315000),
    ("Honda", "Civic 2024", 340000),
    ("Nissan", "Sentra 2023", 290000),
    ("Mazda", "Mazda 3 2024", 360000),
    ("Chevrolet", "Onix 2023", 275000),
    ("Volkswagen", "Jetta 2024", 370000),
    ("Kia", "Rio 2023", 265000),
    ("Hyundai", "Elantra 2024", 355000)
]

# Colores disponibles para el auto
colores_disponibles = ["Rojo", "Azul", "Negro", "Blanco", "Gris", "Plata"]

# Métodos de pago disponibles
metodos_pago = ["Efectivo", "Tarjeta de crédito", "Tarjeta de débito", "Transferencia"]

# Función que genera el texto del ticket con la información del cliente y la compra
def generar_ticket(cliente, marca, modelo, precio, color, metodo_pago):
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M")
    lugar = "Tijuana"
    direccion = "Av. Revolución 1234"
    separador = "-" * 32

    # Contenido del ticket formateado
    ticket = (
        "AUTO VENTAS EL RÁPIDO\n"
        f"{separador}\n"
        f"Fecha: {fecha}\n"
        f"Lugar: {lugar}\n"
        f"Dirección: {direccion}\n"
        f"Cliente: {cliente}\n"
        f"Auto: {marca}\n"
        f"Modelo: {modelo}\n"
        f"Color: {color}\n"
        f"Pago: {metodo_pago}\n"
        f"Precio: ${precio:,.2f}\n"
        f"{separador}\n"
        "¡Gracias por su compra!\n"
    )
    return ticket

# Función que manda el ticket a imprimir (solo funciona en Windows)
def imprimir_ticket(nombre_archivo):
    try:
        os.startfile(nombre_archivo, "print")
        print("🖨️ Imprimiendo ticket...")
    except Exception as e:
        print(f"❌ Error al imprimir: {e}")

# Función que guarda el ticket en un archivo de texto
def guardar_ticket(ticket, cliente):
    nombre_archivo = f"ticket_{cliente.replace(' ', '_')}.txt"
    with open(nombre_archivo, "w", encoding="cp1252") as archivo:
        archivo.write(ticket)
    imprimir_ticket(nombre_archivo)
    return nombre_archivo

# Función principal que ejecuta la compra
def realizar_compra():
    cliente = entrada_nombre.get().strip()

    # Validar nombre
    if not cliente:
        messagebox.showwarning("Campo vacío", "Por favor, ingrese el nombre del cliente.")
        return

    # Validar auto
    seleccion = combo_autos.current()
    if seleccion == -1:
        messagebox.showwarning("Auto no seleccionado", "Seleccione un auto para continuar.")
        return

    # Validar color
    color = combo_color.get()
    if not color:
        messagebox.showwarning("Color no seleccionado", "Seleccione un color para continuar.")
        return

    # Validar método de pago
    metodo = combo_pago.get()
    if not metodo:
        messagebox.showwarning("Método de pago no seleccionado", "Seleccione un método de pago para continuar.")
        return

    # Obtener los datos del auto seleccionado
    marca, modelo, precio = autos_disponibles[seleccion]

    # Generar y guardar el ticket
    ticket = generar_ticket(cliente, marca, modelo, precio, color, metodo)
    archivo = guardar_ticket(ticket, cliente)

    # Mostrar confirmación y limpiar campos
    messagebox.showinfo("Compra exitosa", f"Ticket generado y guardado como:\n{archivo}")
    entrada_nombre.delete(0, tk.END)
    combo_autos.set('')
    combo_color.set('')
    combo_pago.set('')

# ========================
# ESTILOS PARA COMBOBOXES
# ========================
style = ttk.Style()
style.theme_use('clam')
style.configure("TCombobox",
    fieldbackground="#e3eafc",
    background="#e3eafc",
    bordercolor="#283593",
    lightcolor="#e3eafc",
    darkcolor="#e3eafc",
    borderwidth=2,
    relief="flat",
    padding=4,
    font=("Arial", 11)
)
style.map("TCombobox",
    fieldbackground=[('readonly', '#e3eafc')],
    background=[('readonly', '#e3eafc')]
)

# ========================
# INTERFAZ GRÁFICA (GUI)
# ========================
ventana = tk.Tk()
ventana.title("Sistema de Venta de Autos")
ventana.geometry("500x470")
ventana.resizable(False, False)
ventana.configure(bg="#f4f6fa")

# Título principal
etiqueta_titulo = tk.Label(
    ventana, text="AUTO VENTAS EL RÁPIDO",
    font=("Arial", 20, "bold"),
    bg="#283593", fg="white", pady=12, padx=10, bd=3, relief="ridge"
)
etiqueta_titulo.pack(pady=18, fill=tk.X, padx=18)

# Campo para nombre del cliente
frame_nombre = tk.Frame(ventana, bg="#f4f6fa", bd=2, relief="groove")
frame_nombre.pack(pady=10, padx=18, fill=tk.X)
tk.Label(frame_nombre, text="Nombre del cliente:", bg="#f4f6fa", font=("Arial", 13, "bold")).pack(side=tk.LEFT, padx=7)
entrada_nombre = tk.Entry(frame_nombre, width=28, font=("Arial", 13), bg="#e3eafc", relief="flat", bd=2)
entrada_nombre.pack(side=tk.LEFT, padx=7, pady=7)

# Selector de auto (marca, modelo, precio)
frame_auto = tk.Frame(ventana, bg="#f4f6fa", bd=2, relief="groove")
frame_auto.pack(pady=10, padx=18, fill=tk.X)
tk.Label(frame_auto, text="Seleccione un auto:", bg="#f4f6fa", font=("Arial", 13, "bold")).pack(anchor="w", padx=7)
combo_autos = ttk.Combobox(
    frame_auto,
    values=[f"{marca} - {modelo} - ${precio:,.2f}" for marca, modelo, precio in autos_disponibles],
    width=45,
    state="readonly"
)
combo_autos.pack(pady=4, padx=7)

# Selector de color
frame_color = tk.Frame(ventana, bg="#f4f6fa", bd=2, relief="groove")
frame_color.pack(pady=10, padx=18, fill=tk.X)
tk.Label(frame_color, text="Seleccione color:", bg="#f4f6fa", font=("Arial", 13, "bold")).pack(anchor="w", padx=7)
combo_color = ttk.Combobox(
    frame_color,
    values=colores_disponibles,
    width=18,
    state="readonly"
)
combo_color.pack(pady=4, padx=7)

# Selector de método de pago
frame_pago = tk.Frame(ventana, bg="#f4f6fa", bd=2, relief="groove")
frame_pago.pack(pady=10, padx=18, fill=tk.X)
tk.Label(frame_pago, text="Método de pago:", bg="#f4f6fa", font=("Arial", 13, "bold")).pack(anchor="w", padx=7)
combo_pago = ttk.Combobox(
    frame_pago,
    values=metodos_pago,
    width=28,
    state="readonly"
)
combo_pago.pack(pady=4, padx=7)

# ========================
# BOTÓN DE COMPRA
# ========================

# Efecto hover del botón
def on_enter(e):
    btn_comprar['background'] = '#2e7031'
    btn_comprar['fg'] = '#e3eafc'

def on_leave(e):
    btn_comprar['background'] = '#388e3c'
    btn_comprar['fg'] = 'white'

# Botón para generar ticket
btn_comprar = tk.Button(
    ventana, text="Generar Ticket", command=realizar_compra,
    bg="#388e3c", fg="white", font=("Arial", 14, "bold"),
    activebackground="#2e7031", activeforeground="#e3eafc",
    relief="raised", bd=4, padx=14, pady=8, cursor="hand2"
)
btn_comprar.pack(pady=25)
btn_comprar.bind("<Enter>", on_enter)
btn_comprar.bind("<Leave>", on_leave)

# ========================
# EJECUTAR VENTANA
# ========================
ventana.mainloop()
