import qrcode

# Texto o enlace que quieres convertir en QR
data = "https://www.youtube.com/watch?v=xvFZjo5PgG0&list=RDxvFZjo5PgG0&start_radio=1"

# Crear el código QR
qr = qrcode.QRCode(
    version=1,  # Controla el tamaño del QR (1 más pequeño, 40 más grande)
    error_correction=qrcode.constants.ERROR_CORRECT_L,  # Nivel de corrección de errores
    box_size=10,  # Tamaño de cada "cuadro" del QR
    border=4,  # Grosor del borde
)

qr.add_data(data)
qr.make(fit=True)

# Crear imagen del QR
img = qr.make_image(fill_color="black", back_color="white")

# Guardar el QR como archivo PNG
img.save("codigo_qr.png")

print("✅ Código QR generado y guardado como 'codigo_qr.png'")
