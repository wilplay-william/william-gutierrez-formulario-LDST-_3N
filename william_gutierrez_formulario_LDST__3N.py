import tkinter as tk
from tkinter import messagebox

def calcular_temps():
    if tbCelsius.get() or tbFahrenheit.get() or tbKelvin.get():
        try:
           if tbCelsius.get():
                
                ce=float(tbCelsius.get())
                fa=(ce *9/5) + 32
                tbFahrenheit.delete(0, tk. END) 
                tbFahrenheit.insert(8, str(round(fa, 2)))
                kel=ce + 273.15
                tbKelvin.delete(0, tk.END)
                tbKelvin.insert(0, str(round (kel, 2)))
   
           elif tbFahrenheit.get():
               fa = float (tbFahrenheit.get())
               ce= (fa - 32)* 5/9
               kel=ce +273.15
               tbCelsius.delete(2, tk.END)
               tbCelsius.insert(8, str(round (ce, 2)))
               tbKelvin.delete(0, tk.END)
               tbKelvin.insert(0, str(round (kel, 2)))
           elif tbKelvin.get():
               kel =float(tbKelvin.get())
               ce=kel+ 273.15
               fa=(ce*9/5) + 32
               tbCelsius.delete(2, tk.END)
               tbCelsius.insert(0, str(round (ce, 2)))
               tbFahrenheit.delete(0, tk.END)
               tbFahrenheit.insert(0, str(round(fa, 2)))
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores validos para el calculo.")
    else:
        messagebox.showwarning("Advertencia", "Ingrese valores para el calculo de temperatura")
   

 


def limpiar():
    tbCelsius.delete(0, tk.END)
    tbFahrenheit.delete(0, tk.END)
    tbKelvin.delete(0, tk.END)
    messagebox.showinfo("Limpiar", "Se borraron todos los valores de los campos.")


# Crear ventana principal
ventana = tk.Tk()
ventana.title("Conversor Basico de Temperaturas")

# Etiquetas
lblCelsius = tk.Label(ventana, text="Celsius :")
lblCelsius.grid(row=0, column=0, padx=10, pady=10)
lblFahrenheit = tk.Label(ventana, text="Fahrenheit :")
lblFahrenheit.grid(row=1, column=0, padx=10, pady=10)
lblKelvin = tk.Label(ventana, text="Kelvin :")
lblKelvin.grid(row=2, column=0, padx=10, pady=10)

# Entradas
tbCelsius = tk.Entry(ventana)
tbFahrenheit = tk.Entry(ventana)
tbKelvin = tk.Entry(ventana)

tbCelsius.grid(row=0, column=1, padx=10, pady=10)
tbFahrenheit.grid(row=1, column=1, padx=10, pady=10)
tbKelvin.grid(row=2, column=1, padx=10, pady=10)

# Botones
btnCalcular = tk.Button(ventana, text="Calcular", command=calcular_temps)
btnLimpiar = tk.Button(ventana, text="Limpiar", command=limpiar)
btnSalir = tk.Button(ventana, text="Salir", command=ventana.quit)

btnCalcular.grid(row=3, column=0, padx=10, columnspan=2, pady=10)
btnLimpiar.grid(row=4, column=0, padx=10, columnspan=2, pady=10)
btnSalir.grid(row=5, column=0, padx=10, columnspan=2, pady=10)

# Ejecución de la ventana
ventana.mainloop()

	


