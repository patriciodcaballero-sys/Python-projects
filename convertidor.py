from PIL import Image
import os

def convertir_jpeg_a_jpg(ruta_imagen):
    try:
        if not os.path.exists(ruta_imagen):
            print("No existe la imagen")
            return

        # Crear nombre de salida automáticamente
        ruta_destino = os.path.splitext(ruta_imagen)[0] + "_convertido.jpg"

        img = Image.open(ruta_imagen)
        img = img.convert('RGB')
        img.save(ruta_destino, 'JPEG', quality=95)

        print(f"✅ Convertida: {ruta_destino}")

    except Exception as e:
        print(f"❌ Error: {e}")


# USO
archivo_original = "imagen2.jpeg"
convertir_jpeg_a_jpg(archivo_original)
