def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un artículo.
    Si el stock actual es menor que el mínimo requerido, retorna la diferencia.
    Si es mayor o igual, retorna 0.
    """
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0
    return cantidad_pedir


def generar_informe_reabastecimiento(matriz_inventario):
    """
    Recorre la matriz de inventario e imprime el nombre de cada artículo
    junto con la cantidad exacta que debe solicitarse.
    """
    print("=== INFORME DE REABASTECIMIENTO DE INVENTARIO ===\n")
    
    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        
        unidades_a_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        
        print(f"Artículo: {nombre} ({codigo}) | Cantidad a solicitar: {unidades_a_pedir} unidades")


def main():
    # Matriz con formato: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-001", "Teclado mecánico", 8, 15],      # Déficit: debe pedir 7
        ["ART-002", "Mouse inalámbrico", 20, 20],    # Stock exacto: debe pedir 0
        ["ART-003", "Monitor 24 pulgadas", 12, 5],   # Stock suficiente: debe pedir 0
        ["ART-004", "Cable HDMI 2m", 4, 18],         # Déficit: debe pedir 14
        ["ART-005", "Memoria USB 64GB", 30, 25],     # Stock suficiente: debe pedir 0
        ["ART-006", "Audífonos diadema", 2, 10]      # Déficit: debe pedir 8
    ]
    
    generar_informe_reabastecimiento(inventario)


if __name__ == "__main__":
    main()