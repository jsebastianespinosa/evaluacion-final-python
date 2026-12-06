# ====================================================================
# CURSO: FUNDAMENTOS DE PROGRAMACIÓN (213022) - ECBTI
# FASE 5: EVALUACIÓN FINAL
# PROBLEMA 4: VIDEOTECA DIGITAL (POPULARIDAD Y ACTUALIDAD)
# ESTUDIANTE: Juan Sebastian Rodriguez Espinosa
# CÓDIGO: 213022A_2204
# PROGRAMA: Ingeniería Multimedia
# CÓDIGO FUENTE: Autoría propia
# ====================================================================


def contar_titulos_criterio(matriz_catalogo, calificacion_minima, anio_limite):
    """
    Cuenta cuántos títulos del catálogo cumplen simultáneamente con una
    calificación mínima y un año de lanzamiento igual o superior al límite.
    
    Parámetros:
        matriz_catalogo (list): Matriz donde cada fila tiene el formato
                                [Título, Año de lanzamiento, Calificación, Género].
        calificacion_minima (float): Umbral mínimo de calificación (1 a 10).
        anio_limite (int): Año mínimo de lanzamiento permitido.
        
    Retorna:
        int: Número total de títulos que cumplen ambos criterios.
    """
    contador = 0
    for pelicula in matriz_catalogo:
        anio = pelicula[1]
        calificacion = pelicula[2]
        
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1
            
    return contador


def main():
    """
    Función principal que inicializa el catálogo de la videoteca,
    define los criterios de búsqueda y muestra el total en pantalla.
    """
    # Matriz con al menos 7 títulos: [Título, Año, Calificación (1-10), Género]
    catalogo = [
        ["Dune: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
        ["El Padrino", 1972, 9.2, "Drama"],
        ["Oppenheimer", 2023, 7.4, "Biografía"],
        ["Spider-Man: A través del Spider-Verso", 2023, 8.6, "Animación"],
        ["Interestelar", 2014, 8.7, "Ciencia Ficción"],
        ["Un poeta", 2025, 9.9, "Comedia"],
        ["Intensamente 2", 2024, 8.1, "Animación"],
        ["Matrix", 1999, 8.7, "Acción"]
    ]
    
    # Criterios establecidos de popularidad y actualidad
    CALIFICACION_OBJETIVO = 8.0
    ANIO_OBJETIVO = 2020
    
    print("=================================================================")
    print("            CATÁLOGO DE VIDEOTECA DIGITAL - UNAD                 ")
    print("=================================================================")
    print(f"{'TÍTULO':<38} | {'AÑO':<6} | {'CALIF.':<6} | {'GÉNERO'}")
    print("-" * 65)
    
    for item in catalogo:
        print(f"{item[0]:<38} | {item[1]:<6} | {item[2]:<6} | {item[3]}")
        
    print("=" * 65)
    
    total_cumplen = contar_titulos_criterio(catalogo, CALIFICACION_OBJETIVO, ANIO_OBJETIVO)
    
    print(f"Criterios: Calificación >= {CALIFICACION_OBJETIVO} y Año >= {ANIO_OBJETIVO}")
    print(f"Total de títulos que cumplen ambos criterios: {total_cumplen}")
    print("=================================================================")


if __name__ == "__main__":
    main()