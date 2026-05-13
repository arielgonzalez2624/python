menu = 0

while menu != 2:
    print("---Lita menu---")
    print("1. resgistro compra")
    print("2. salir")
    
    try: 
        opcion = int(input("seleccione una opcion"))
    except:
        print("Error seleccione una opcioon")
    
    if opcion == 1:
        monto_valido = False
        
        while monto_valido == False:
            try:
                monto = int(input("Ingrese un monto $$:"))
                
                if monto > 0:
                    monto_valido = True
                else:
                    print("El número debe ser mayor a cero")
            except:
                print("Error ingrese un número entero")
            
