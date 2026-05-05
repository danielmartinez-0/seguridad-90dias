contrasena = input("contraseña:")
longitud = len(contrasena)
if (longitud < 8):
    print("Debil")
elif (contrasena.isalpha() or  contrasena.isdigit()):
    print("Media")
else :
    print("FUERTE")
