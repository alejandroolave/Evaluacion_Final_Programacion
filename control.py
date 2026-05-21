# *****************************************************************
# Curso: Fundamentos de Programación - (213022A_2201)
# Evaluación Final POA - Fase 5
# Problema Seleccionado: Problema 5 (Control de Horas)
# Desarrollado por: Kevin Alejandro Olave Arcos
# *****************************************************************

def clasificar_jornada(total_horas):
    """
    Módulo (Función) para clasificar la jornada según las horas totales.
    Lógica de Negocio: 
    - "Sobretiempo" si total_horas > 40
    - "Horario Estándar" en caso contrario
    """
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario Estándar"

def calcular_horas_equipo():
    # Inicialización de la Matriz con 4 recursos y espacio para 5 días (Lunes a Viernes)
    # Formato: [Nombre, Lun, Mar, Mie, Jue, Vie]
    matriz_equipo = [
        ["Recurso 1", 0, 0, 0, 0, 0],
        ["Recurso 2", 0, 0, 0, 0, 0],
        ["Recurso 3", 0, 0, 0, 0, 0],
        ["Recurso 4", 0, 0, 0, 0, 0]
    ]
    
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
    
    print("==================================================")
    print("   SISTEMA DE CONTROL DE HORAS - EVALUACIÓN FINAL  ")
    print("==================================================")
    
    # Estructura cíclica para registrar los datos (Captura de datos)
    for i in range(len(matriz_equipo)):
        nombre = input(f"\nIngrese el nombre del recurso {i+1}: ")
        matriz_equipo[i][0] = nombre
        
        # Ciclo anidado para recorrer los días de la semana
        for j in range(len(dias)):
            while True:
                try:
                    horas = float(input(f"  Horas trabajadas el {dias[j]}: "))
                    # Validación de datos: No se permiten horas negativas
                    if horas >= 0:
                        matriz_equipo[i][j+1] = horas
                        break
                    else:
                        print("  [Error]: Las horas no pueden ser negativas. Intente de nuevo.")
                except ValueError:
                    print("  [Error]: Debe ingresar un valor numérico válido.")

    # Estructura de Salida: Generación del Informe Final
    print("\n" + "="*55)
    print(f"{'NOMBRE DEL RECURSO':<20} | {'TOTAL HORAS':<13} | {'CLASIFICACIÓN'}")
    print("-" * 55)
    
    # Recorrido de la matriz para procesar y mostrar resultados
    for recurso in matriz_equipo:
        nombre = recurso[0]
        # Sumatoria de las horas usando rebanado de listas (Slicing) desde el índice 1 al 5
        total_horas_semanales = sum(recurso[1:])
        
        # Llamado a la función de clasificación
        clasificacion = clasificar_jornada(total_horas_semanales)
        
        # Impresión formateada con alineación y un decimal
        print(f"{nombre:<20} | {total_horas_semanales:<13.1f} | {clasificacion}")
    
    print("="*55)

# Punto de inicio del programa (Buena práctica en Python)
if __name__ == "__main__":
    calcular_horas_equipo()