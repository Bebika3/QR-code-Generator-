import qrcode

url = input("Enter the URL to generate QR code: ").strip()
file_path = "C:\\Users\\Admin\\Desktop\\qr_code.png"
qr = qrcode.QRCode(version=1, box_size=10, border=5)
qr.add_data(url)
qr.make(fit=True)
img = qr.make_image(fill='black', back_color='white')
img.save(file_path)
print(f"QR code generated and saved as {file_path}")
