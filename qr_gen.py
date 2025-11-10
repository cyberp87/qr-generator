import qrcode

# Contenido del QR (puede ser texto, URL, etc.)
data = "https://www.instagram.com/lepetitdejeunernovias"

# Crear el objeto QR
qr = qrcode.QRCode(
    version=1,  # Controla el tamaño (1 = pequeño, 40 = grande)
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)

qr.add_data(data)
qr.make(fit=True)

# Generar imagen
img = qr.make_image(fill_color="black", back_color="white")

# Guardar como archivo
img.save("codigo_qr.png")
