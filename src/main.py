from tramites import suma

# Función principal

def main():
    a = int(input("Introduzca un número entero:"))
    b = int(input("Introduzca otro número entero:"))
    c = suma(a,b)
    print(f"La suma de {a}+{b}={c}")

if __name__=="__main__":
    main()
