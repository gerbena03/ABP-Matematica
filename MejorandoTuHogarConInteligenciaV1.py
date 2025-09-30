
"""clase que genera objetos """

import math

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

    def conjuntoMateriales(self, parametro):

        #--------------conjuntos----------------------------

        materiales={"ecologicos": {"pintura": {"pintura al agua"}, #dic ecologico y convencional
        "empapelado": {"papel reciclado"},
        "ceramicos": {"cerámico reciclado"}},
        
        "convencionales": {                                 #dic ecologico: pintura
        "pintura": {"pintura sintética"},                   #dic convencional : empapelado
        "empapelado": {"papel vinílico"},
        "ceramicos": {"cerámico convencional"}}}            #set ceramico convencional (no tiene clave, valor)

        ecologicos=materiales["ecologicos"]
        convencionales=materiales["convencionales"]

        #--------------union de conjuntos-------------
        unirConjunto=set() #conjunto vacio
        if parametro == 1:      #pintura
            
            for tipo in materiales:
                unirConjunto |= materiales[tipo]["pintura"]  #Union del conjunto ecologicos y convencionales 
            return unirConjunto

        if parametro == 2:      #ceramicos
            for tipo in materiales:
                unirConjunto |= materiales[tipo]["ceramicos"]  #Union del conjunto ecologicos y convencionales 
            return unirConjunto
    
        if parametro == 3:      #empapelado
            for tipo in materiales:
                unirConjunto |= materiales[tipo]["empapelado"]  #Union del conjunto ecologicos y convencionales 
            return unirConjunto

    


    


    def areaParedes(self):
        #se restan las areas de las ventanas y las puertas
        return 2 * self._alto * (self._largo + self._ancho) - (self.puertas + self.ventanas)
    
    def manosDePintura(self, manos, area, rendimiento=10): #rendimiento por defecto 10 L x m2
        
        #----------función (area)=area/rendimiento------------

        litrosPorMano= area / rendimiento
        #----------generar sucesion manos por litro------------
        #litros de pintura por capas, sucesion aritmética

        sucesion=[]

        for i in range(manos):
            sucesion.append(litrosPorMano)

        totalPintura=int(sum(sucesion))
        
        return sucesion, totalPintura


    def colocacionCeramicos(self, ladoCeramico=0.6, cantCaja=4):

        areaPiso= (self._largo * self._ancho)
        areaCeramicos= (ladoCeramico * ladoCeramico  )  

        #------------------vectores filas y columnas----------------

        columnas= math.ceil(self._largo / ladoCeramico)
        filas=math.ceil(self._ancho / ladoCeramico)
        total=filas * columnas

        #------------funcion Cajas -------------
        cajas= math.ceil(total / cantCaja)

        return total , cajas
    
    def colocacionPapel(self,anchoRollo=0.53, largoRollo=10): #valores por defecto rollo 0.53 * 10 largo

        #funcion area pared
        areaPared=self.areaParedes() 
        areaPorRollo= anchoRollo * largoRollo
        totalRollos= math.ceil(areaPared / areaPorRollo)

        return areaPared, totalRollos


                    



       

    def menu2(self):

        while True:
            self.menuPrincipal()
            opcionMenuPrincipal=int(input("Seleccione la opción deseada: "))

        
            if opcionMenuPrincipal == 1:

                self.areaParedes()
                valor=self.conjuntoMateriales(opcionMenuPrincipal)
                print("")
                print(f"Tipos de pinturas disponibles ecológicas y convencionales: {valor} ")
                valorManos=int(input("Cuántas manos de pintura necesita aplicar? "))
                sucesion, total=self.manosDePintura(valorManos,self.areaParedes())
                print("Litros por cada mano:", sucesion)
                print("Total de pintura:", total, "L")
                
            if opcionMenuPrincipal == 2:

                totalCeramicos, totalCajas=self.colocacionCeramicos()
                valor=self.conjuntoMateriales(opcionMenuPrincipal)
                print("")
                print(f"Tipos de ceramicos disponibles ecológicas y convencionales: {valor} ")
                print(f"Total de ceramicos: {totalCeramicos}")
                print(f"Total de cajas necesarias: {totalCajas}")                
                
            if opcionMenuPrincipal == 3:

                areaEmpapelar, totalRollos=self.colocacionPapel()
                valor=self.conjuntoMateriales(opcionMenuPrincipal)
                print("")
                print(f"Tipos de empapelados disponibles ecológicas y convencionales: {valor} ")
                print(f"Area a empapelar: {areaEmpapelar}")
                print(f"Cantidad de rollos: {totalRollos}")  

            if opcionMenuPrincipal == 4:
                "4. Recomendaciones para evitar desperdicios\n"
            if opcionMenuPrincipal == 5:
                "5. Información sobre uso responsable de los recursos\n"
            if opcionMenuPrincipal == 6:
                return crearAmbiente()               
            if opcionMenuPrincipal == 7:
                return "SALIR"
            



            
         

    
        


   


        
print("Matemática y Lógica en acción: Mejorando tu hogar con inteligencia")    




hogarActual = crearAmbiente()

while True:
    nuevoAmbiente = hogarActual.menu2()
    if nuevoAmbiente == "SALIR":
        print("Gracias por usar la aplicación. ¡Hasta luego!")
        break
    elif nuevoAmbiente:  # Se creó un nuevo ambiente
        hogarActual = nuevoAmbiente