# pip install qrcode
import qrcode
text = input("Enter text/link: ")
img = qrcode.make(text)
img.save("my_qr.png")
print("QR saved as my_qr.png")
