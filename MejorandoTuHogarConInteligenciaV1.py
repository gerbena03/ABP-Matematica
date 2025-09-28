"""clase que genera objetos """

ambientes=[] #lista para guardar los ambientes creados (Objetos)



def crearAmbiente():
        print("Vamos a crear el ambiente a remodelar")
        ambiente1=input(("Ingrese el nombre del ambiente: (Ej: Cocina, Baño, Habitación)\n"))

        while True:
            print("Ingrese las siguientes dimensiones de :" +ambiente1)
            largo1=float(input("Largo (m): "))
            ancho1=float(input("Ancho (m): "))
            alto1=float(input("Alto (m): "))
            puertas1=float(input("Area (m2) de las puertas en total: "))
            ventanas1=float(input("Area (m2) de las ventanas en total: "))

        #-----------Lógica proposicional---------
        #valida si el alto, largo y ancho es mayor a 0
            if alto1 > 0 and largo1 > 0 and ancho1 > 0:
                hogar1=Hogar(ambiente1,largo1,ancho1,alto1,puertas1,ventanas1)
                ambientes.append(hogar1)
                for elemento in ambientes:
                    print(elemento)
                    
                return hogar1
            else:
                print("Dimensiones inválidas, intenta de nuevo")
                print("")

                continue



class Hogar(): 

    def __init__(self, ambiente, largo, ancho, alto, puertas, ventanas) -> None:
        
        self.nombre=ambiente
        self._largo=largo
        self._ancho=ancho
        self._alto=alto
        self.puertas=puertas
        self.ventanas=ventanas

    def __str__(self):
        return (f"Ambiente: {self.nombre} | "
                f"Dimensiones: largo {self._largo}m x ancho {self._ancho}m x alto {self._alto}m | "
                f"Puertas: {self.puertas} m² | Ventanas: {self.ventanas} m²")


    def menuPrincipal(self):
        """Menu que muestra las diferentes opciones 
         para comenzar a remodelar el ambiente"""

        print("---------------------------------------------------------")
        print("¿Por dónde quieres comenzar con la remodelacion de:", self.nombre ,"?")
        print("")
        print("1. Calcular materiales para pintar\n"
        "2. Calcular materiales para colocar cerámicos \n" 
        "3. Calcular materiales para empapelar\n"
        "4. Recomendaciones para evitar desperdicios\n"
        "5. Información sobre uso responsable de los recursos\n"
        "6. Remodelar un nuevo ambiente\n"
        "7. SALIR")
        print("---------------------------------------------------------")

    def conjuntoMateriales(self):

        materiales={"ecologicos": {"pintura": {"pintura al agua"}, #dic ecologico y convencional
        "empapelado": {"papel reciclado"},
        "ceramicos": {"cerámico reciclado"}},
        
        "convencionales": {                                 #dic ecologico: pintura
        "pintura": {"pintura sintética"},                   #dic convencional : empapelado
        "empapelado": {"papel vinílico"},
        "ceramicos": {"cerámico convencional"}}}            #set ceramico convencional (no tiene clave, valor)

        ecologicos=materiales["ecologicos"]
        convencionales=materiales["convencionales"]
        print("---------------------------------------------------------")
        print("Conjunto de materiales disponibles:")
        print("")
        print("Materiales ecológicos:")
        print("")
        for clave, valor in ecologicos.items():
            print(f"- {clave}: {', '.join(valor)}")
        print("")
        print("Materiales convencionales:")
        
        for clave, valor in convencionales.items():
            print(f"- {clave}: {', '.join(valor)}")
        print("---------------------------------------------------------")



    

       

    def menu2(self):

        while True:
            self.menuPrincipal()
            opcionMenuPrincipal=int(input("Seleccione la opción deseada: "))

        
            if opcionMenuPrincipal == 1:
                self.conjuntoMateriales()
            if opcionMenuPrincipal == 2:
                "2. Calcular materiales para colocar cerámicos \n" 
            if opcionMenuPrincipal == 3:
                "3. Calcular materiales para empapelar\n"
            if opcionMenuPrincipal == 4:
                "4. Recomendaciones para evitar desperdicios\n"
            if opcionMenuPrincipal == 5:
                "5. Información sobre uso responsable de los recursos\n"
            if opcionMenuPrincipal == 6:
                nuevoAmbiente=crearAmbiente()
                
            if opcionMenuPrincipal == 7:
                break
            



            
         

    
        


   


        
print("Matemática y Lógica en acción: Mejorando tu hogar con inteligencia")    

hogarNuevo=crearAmbiente()
hogarNuevo.menu2()


            
        