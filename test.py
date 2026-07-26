import qrcode

qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=20,
    border=6
)

qr.add_data("Hello HAL")
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save("test.png")

print("QR created successfully")