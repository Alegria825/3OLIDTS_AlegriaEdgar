import tkinter as tk
from tkinter import messagebox

#Crear ventana principal
ventana = tk.Tk()
ventana.title("Conversor Basico de Temperatura")

#Etiquetas
tk.Label(ventana, text="Celsius: ").grid(row=0, column=0, padx=10, pady=10)
tk.Label(ventana, text="Fahrenheit: ").grid(row=1, column=0, padx=10, pady=10)
tk.Label(ventana, text="Kelvin: ").grid(row=2, column=0, padx=10, pady=10)

#Entradas
celcius_entry = tk.Entry(ventana)
fahrenheit_entry = tk.Entry(ventana)
kelvin_entry = tk.Entry(ventana)

celcius_entry.grid(row = 0, column=1, padx=10, pady=10)
fahrenheit_entry.grid(row = 1, column=1, padx=0, pady=0)
kelvin_entry.grid(row = 2, column=1, padx=10, pady=10)

#Botones
btn_calcular = tk.Button(ventana, text = "Calcular")#, command=calcular_temps)
btn_limpiar = tk.Button(ventana, text = "Limpiar")#, command=limpiar)
btn_calcular.grid(row = 3, column = 0, columnspan=2, pady=10)
btn_limpiar.grid(row = 4, column = 0, columnspan=2, pady=10)

#Ejecucion de la ventana
ventana.mainloop()  