import qrcode 
from datetime import datetime
qr = qrcode.QRCode(
    version=1,
    box_size=10,
    border=4
)
data="https://www.instagram.com/reel/DSPvY3YjDy7h0Zt9aqEgU4wco42XEaQqSPaJEo0/?igsh=b256Y3lhN2g3cXFj"
qr.add_data(data) 


qr.make(fit=True)

img=qr.make_image(fill_color="black",black_color="white")

filename = f"qr_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
img.save(filename)

print("QR Code generated bhidu:", filename)



