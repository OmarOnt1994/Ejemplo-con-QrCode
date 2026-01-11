import qrcode

textoOmar= input("Escribe algo para el QR Omar: ")
img = qrcode.make(textoOmar)

textolog = input("Dime el nombre para la imagen de QR Omar:")
img.save(textolog + '.png')