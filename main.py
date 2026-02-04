import requests
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import io

MIN_SIZE = 100
MAX_SIZE = 1000


def generar_oso():
    try:
        ancho = int(entry_ancho.get())
        alto = int(entry_alto.get())

        if not (MIN_SIZE <= ancho <= MAX_SIZE and MIN_SIZE <= alto <= MAX_SIZE):
            messagebox.showerror(
                "Error",
                f"Las dimensiones deben estar entre {MIN_SIZE} y {MAX_SIZE}"
            )
            return

        url = f"https://placebear.com/{ancho}/{alto}"
        response = requests.get(url)

        if response.status_code != 200:
            raise Exception("No se pudo obtener la imagen")

        imagen_bytes = io.BytesIO(response.content)
        imagen = Image.open(imagen_bytes)
        imagen_tk = ImageTk.PhotoImage(imagen)

        label_imagen.config(image=imagen_tk)
        label_imagen.image = imagen_tk  # evitar garbage collector

    except ValueError:
        messagebox.showerror("Error", "Ingrese valores numéricos válidos")
    except Exception as e:
        messagebox.showerror("Error", str(e))


# -------- INTERFAZ --------
root = tk.Tk()
root.title("🐻 Generador de Osos - Placebear")
root.geometry("500x550")
root.resizable(False, False)

tk.Label(root, text="Ancho (100 - 1000):").pack(pady=5)
entry_ancho = tk.Entry(root)
entry_ancho.pack()

tk.Label(root, text="Alto (100 - 1000):").pack(pady=5)
entry_alto = tk.Entry(root)
entry_alto.pack()

tk.Button(
    root,
    text="Generar oso 🐻",
    command=generar_oso,
    bg="#4CAF50",
    fg="white",
    width=20
).pack(pady=15)

label_imagen = tk.Label(root)
label_imagen.pack(pady=10)

root.mainloop()
