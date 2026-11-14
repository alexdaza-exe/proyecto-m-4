class Alumno:
    def __init__(self,name, matricula, calificaciones):
        self.name = name
        self.matricula = matricula
        self.calificaciones = calificaciones
        self.promedio = sum(calificaciones) / len(calificaciones)
        if self.promedio >= 70:
            self.estado = "Aprobado"
        else:
            self.estado = "No aprobado"
grupo = []

print("Hola, bienvenido al programa para calcular la calificacion de tu grupo")
materia = input("Que materia estamos calificando? ")

while True:
    op = int(input (f" Seleccione la opcion deseada: \n 1. Altas \n 2. Bajas \n 3. Consulta por alumno \n 4. Consulta General \n 5. Ordenar \n 6.Estadísticas: " ))
    match op:
        case 1:
            print("\n" + "=" * 75)
            print("ALTAS")
            clase = int(input (f"Cuantos alumnos hay en clase de {materia}: " ))
            for a in range(clase):
                nombre = input(f"ingrese el nombre del alumno {a+1}: ")
                mat=input(f"ingrese la matricula del alumno {a+1}: ")
                calificaciones=[]
                for c in range(3):
                    while True:
                        cal = int(input(f"Ingrese la calificacion {c+1} del alumno: "))
                        if cal >= 0 and cal <= 100:
                            calificaciones.append(cal)
                            break
                        else:
                            print("Error, calificacion  debe estar en un rango de 0 a 100. ")
                alumno = Alumno(nombre,mat,calificaciones)
                grupo.append(alumno)

        case 2:
            print("\n" + "=" * 75)
            print("BAJAS")
            cons = input("Ingrese el nombre o matricula del alumno que desea eliminar: ")
            encontrado = False

            for alumno in grupo:
                if cons.lower() == alumno.name.lower() or cons == alumno.matricula :
                    grupo.remove(alumno)
                    encontrado = True
                    print(f"El alumno {cons} ha sido eliminado correctamente.")
                    break

            if not encontrado:
                print("Alumno no encontrado.")

            print("\n" + "=" * 75)

        case 3:
            print("\n" + "=" * 75)
            print("CONSULTAS")
            cons = input(f"Ingrese el nombre o matricula del alumno a buscar: ")
            encontrado = False
            for alumno in grupo:
                if cons.lower() == alumno.name.lower() or cons == alumno.matricula :
                    encontrado = True
                    print(f"Nombre: {alumno.name}")
                    print(f"Calificaciones: {alumno.calificaciones}")
                    print(f"Promedio: {alumno.promedio:.2f}")
                    print(f"Estado: {alumno.estado}")
                    break
            if not encontrado:
                print("Alumno no encontrado")
            print("\n" + "=" * 75)

        case 4:
            print("\n" + "=" * 75)
            print("CONSULTA GENERAL")
            print(f"{'NOMBRE':<20}{'MATRICULA':<15}{'CALIFICACIONES':<20}{'PROMEDIO':<10}{'ESTADO':<10}")
            print("=" * 75)

            for alumno in grupo:
                print(f"{alumno.name:<20}{alumno.matricula:<15}{str(alumno.calificaciones):<20}{alumno.promedio:<10.2f}{alumno.estado:<10}")
                print("-" * 75)
            print("=" * 75)
        case 5:
            print("\n" + "=" * 75)
            while True:
                print("Ordenar por: ")
                print("1.- Aprobados / reprobados")
                print("2.- Orden Alfabetico")
                print("3.- Mayor promedio")
                print("4.- Menor promedio")
                filtro = int(input("seleccione la opcion de orden (cambios visibles en consulta general) "))

                match (filtro):
                    case 1:
                        grupo.sort(key= lambda alumno: alumno.estado)
                        break
                    case 2:
                        grupo.sort(key= lambda alumno: alumno.name.lower())
                        break
                    case 3:
                        grupo.sort(key= lambda alumno: alumno.promedio , reverse=True)
                        break
                    case 4:
                        grupo.sort(key= lambda alumno: alumno.promedio)
                        break

                    case _:
                        print("opcion no válida, retornando..")
                        continue
            print("\n" + "=" * 75)

        case 6:
            print("\n" + "=" * 75)
            if len(grupo)== 0:
                print("Lista del grupo vacia, para usar esta opcion añada alumnos...")

            else:
                promedios=[]
                for alumno in grupo:
                    promedios.append(alumno.promedio)
                while True:
                    print("Ordenar por: ")
                    print("1.- promedio maximo alcanzado")
                    print("2.- promedio minimo alcanzado")
                    print("3.- Promedio del grupo")
                    estat = int(input("Seleccione su opcion deseada: "))
                    match estat:
                        case 1:
                            maximo=max(promedios)
                            for alumno in grupo:
                                if maximo == alumno.promedio:
                                    print(alumno.name)
                            print(maximo)
                            break
                        case 2:
                            minimo=min(promedios)
                            for alumno in grupo:
                                if minimo == alumno.promedio:
                                    print(alumno.name)
                            print(minimo)
                            break
                        case 3:
                            promedio_general=sum(promedios)/len(promedios)
                            print(promedio_general)
                            break
                        case _:
                            print("Opcion invalida, retornando..")
                            continue
            print("\n" + "=" * 75)
        case _:
            print("Error, opcion no valida..")

    exit = int(input("Desea realizar otra operacion 1. si 2.no "))
    if exit == 2:
        break

    else:
        continue