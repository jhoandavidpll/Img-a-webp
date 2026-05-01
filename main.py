import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image
import os

def seleccionar_y_convertir():
    # Configurar la ventana de selección de archivos
    root = tk.Tk()
    root.withdraw() # Ocultar la ventana principal de tkinter
    
    # Abrir el explorador de archivos
    archivos = filedialog.askopenfilenames(
        title="Selecciona imágenes para convertir",
        filetypes=[("Imágenes", "*.jpg *.jpeg *.png")]
    )
    
    if not archivos:
        return

    convertidos = 0
    for ruta_original in archivos:
        try:
            img = Image.open(ruta_original)
            
            # Crear la ruta de salida (misma carpeta, extensión .webp)
            ruta_base = os.path.splitext(ruta_original)[0]
            ruta_webp = ruta_base + ".webp"
            
            # Guardar en formato WebP
            img.save(ruta_webp, "webp", quality=80)
            convertidos += 1
        except Exception as e:
            print(f"Error al convertir {ruta_original}: {e}")

    messagebox.showinfo("Proceso finalizado", f"Se han convertido {convertidos} imágenes con éxito.")

if __name__ == "__main__":
    seleccionar_y_convertir()
