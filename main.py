import numpy as np

def simular_juego(capital_inicial, objetivo, p, apuesta):
    """
    Simula un juego completo hasta ganar o perder todo.
    Retorna: (ganó, número de apuestas, trayectoria del capital)
    """
    capital = capital_inicial
    num_apuestas = 0
    trayectoria = [capital]
    
    while capital > 0 and capital < objetivo:
        # Realizar apuesta
        num_apuestas += 1
        
        # Determinar resultado
        if np.random.random() < p:
            # Gana
            capital += apuesta
        else:
            # Pierde
            capital -= apuesta
        
        trayectoria.append(capital)
    
    gano = (capital >= objetivo)
    return gano, num_apuestas, trayectoria

def simular_juego_progresivo(capital_inicial, objetivo, p, incremento=5):
    """
    Simula un juego con estrategia progresiva: incrementa la apuesta en $5 cada vez.
    Primera apuesta: $5, segunda: $10, tercera: $15, etc.
    Retorna: (ganó, número de apuestas, trayectoria del capital)
    """
    capital = capital_inicial
    num_apuestas = 0
    trayectoria = [capital]
    apuesta_actual = incremento
    
    while capital > 0 and capital < objetivo:
        # Ajustar apuesta si excede el capital disponible
        apuesta_efectiva = min(apuesta_actual, capital)
        
        # Realizar apuesta
        num_apuestas += 1
        
        # Determinar resultado
        if np.random.random() < p:
            # Gana
            capital += apuesta_efectiva
        else:
            # Pierde
            capital -= apuesta_efectiva
        
        trayectoria.append(capital)
        
        # Incrementar apuesta para la próxima ronda
        apuesta_actual += incremento
    
    gano = (capital >= objetivo)
    return gano, num_apuestas, trayectoria

def ejecutar_simulaciones(capital_inicial, objetivo, p, apuesta, num_sim):
    """
    Ejecuta múltiples simulaciones y recopila estadísticas.
    """
    resultados = []
    num_apuestas_list = []
    
    for i in range(num_sim):
        gano, num_apuestas, trayectoria = simular_juego(
            capital_inicial, objetivo, p, apuesta
        )
        resultados.append(gano)
        num_apuestas_list.append(num_apuestas)
    
    return resultados, num_apuestas_list

def ejecutar_simulaciones_progresivas(capital_inicial, objetivo, p, incremento, num_sim):
    """
    Ejecuta múltiples simulaciones con estrategia progresiva.
    """
    resultados = []
    num_apuestas_list = []
    
    for i in range(num_sim):
        gano, num_apuestas, trayectoria = simular_juego_progresivo(
            capital_inicial, objetivo, p, incremento
        )
        resultados.append(gano)
        num_apuestas_list.append(num_apuestas)
    
    return resultados, num_apuestas_list

def analizar_estrategia(capital_inicial, objetivo, p, apuesta, num_sim):
    """
    Analiza una estrategia específica y retorna las métricas clave.
    """
    # Ejecutar simulaciones
    resultados, num_apuestas_list = ejecutar_simulaciones(
        capital_inicial, objetivo, p, apuesta, num_sim
    )
    
    # Calcular estadísticas
    victorias = sum(resultados)
    prob_empirica = victorias / num_sim
    duracion_promedio = np.mean(num_apuestas_list)
    
    victorias_apuestas = [num_apuestas_list[i] for i in range(len(resultados)) if resultados[i]]
    derrotas_apuestas = [num_apuestas_list[i] for i in range(len(resultados)) if not resultados[i]]
    
    duracion_victorias = np.mean(victorias_apuestas) if victorias_apuestas else 0
    duracion_derrotas = np.mean(derrotas_apuestas) if derrotas_apuestas else 0
    
    return {
        'apuesta': apuesta,
        'tipo': 'Fija',
        'prob_empirica': prob_empirica,
        'victorias': victorias,
        'derrotas': num_sim - victorias,
        'duracion_promedio': duracion_promedio,
        'duracion_victorias': duracion_victorias,
        'duracion_derrotas': duracion_derrotas,
        'max_apuestas': max(num_apuestas_list),
        'min_apuestas': min(num_apuestas_list)
    }

def analizar_estrategia_progresiva(capital_inicial, objetivo, p, incremento, num_sim):
    """
    Analiza la estrategia progresiva y retorna las métricas clave.
    """
    # Ejecutar simulaciones
    resultados, num_apuestas_list = ejecutar_simulaciones_progresivas(
        capital_inicial, objetivo, p, incremento, num_sim
    )
    
    # Calcular estadísticas
    victorias = sum(resultados)
    prob_empirica = victorias / num_sim
    duracion_promedio = np.mean(num_apuestas_list)
    
    victorias_apuestas = [num_apuestas_list[i] for i in range(len(resultados)) if resultados[i]]
    derrotas_apuestas = [num_apuestas_list[i] for i in range(len(resultados)) if not resultados[i]]
    
    duracion_victorias = np.mean(victorias_apuestas) if victorias_apuestas else 0
    duracion_derrotas = np.mean(derrotas_apuestas) if derrotas_apuestas else 0
    
    return {
        'apuesta': f'+${incremento}',
        'tipo': 'Progresiva',
        'prob_empirica': prob_empirica,
        'victorias': victorias,
        'derrotas': num_sim - victorias,
        'duracion_promedio': duracion_promedio,
        'duracion_victorias': duracion_victorias,
        'duracion_derrotas': duracion_derrotas,
        'max_apuestas': max(num_apuestas_list),
        'min_apuestas': min(num_apuestas_list)
    }

def main():
    # Parámetros del problema
    capital_inicial = 100
    objetivo = 200
    probabilidad_ganar = 0.47
    num_simulaciones = 100000

    print("=" * 80)
    print("SIMULADOR DE RUINA DEL JUGADOR - ANÁLISIS DE ESTRATEGIAS")
    print("=" * 80)
    print(f"\nParámetros de la simulación:")
    print(f"  • Capital inicial: ${capital_inicial}")
    print(f"  • Objetivo: ${objetivo}")
    print(f"  • Probabilidad de ganar cada apuesta: {probabilidad_ganar}")
    print(f"  • Número de simulaciones por estrategia: {num_simulaciones:,}")
    print(f"\n  Analizando estrategias fijas desde $5 hasta $100 en incrementos de $5...")
    print(f"  Y estrategia progresiva (incremento de $5 por apuesta)...")

    estrategias = []
    apuestas = range(5, 105, 5)  # De 5 a 100 en incrementos de 5
    
    print(f"\n{'─' * 80}")
    print("EJECUTANDO SIMULACIONES...")
    print(f"{'─' * 80}\n")
    
    for apuesta in apuestas:
        print(f"Analizando estrategia: Apostar ${apuesta} cada vez...", end=" ")
        resultado = analizar_estrategia(
            capital_inicial, objetivo, probabilidad_ganar, apuesta, num_simulaciones
        )
        estrategias.append(resultado)
        print(f"✓ Completado (P(ganar) = {resultado['prob_empirica']*100:.4f}%)")

    print(f"Analizando estrategia: Incrementar $5 cada apuesta...", end=" ")
    resultado_progresivo = analizar_estrategia_progresiva(
        capital_inicial, objetivo, probabilidad_ganar, 5, num_simulaciones
    )
    estrategias.append(resultado_progresivo)
    print(f"✓ Completado (P(ganar) = {resultado_progresivo['prob_empirica']*100:.4f}%)")

    print(f"\n{'=' * 80}")
    print("CUADRO COMPARATIVO DE ESTRATEGIAS")
    print(f"{'=' * 80}\n")
    
    # Encabezado
    print(f"{'Tipo':<12} {'Apuesta':<12} {'P(Empírica)':<15} {'Victorias':<12} {'Duración':<12}")
    print(f"{'':<12} {'':<12} {'(%)':<15} {'(#)':<12} {'(promedio)':<12}")
    print("─" * 80)
    
    for est in estrategias:
        print(f"{est['tipo']:<12} "
              f"${est['apuesta']:<11} "
              f"{est['prob_empirica']*100:<15.4f} "
              f"{est['victorias']:<12,} "
              f"{est['duracion_promedio']:<12.2f}")
    
    print(f"\n{'=' * 80}")
    print("ANÁLISIS DE LA MEJOR ESTRATEGIA")
    print(f"{'=' * 80}\n")
    
    mejor_estrategia = max(estrategias, key=lambda x: x['prob_empirica'])
    peor_estrategia = min(estrategias, key=lambda x: x['prob_empirica'])
    
    print(f"MEJOR ESTRATEGIA (Mayor probabilidad de ganar):")
    print(f"  • Tipo: {mejor_estrategia['tipo']}")
    print(f"  • Apuesta: ${mejor_estrategia['apuesta']}")
    print(f"  • Probabilidad de ganar: {mejor_estrategia['prob_empirica']*100:.4f}%")
    print(f"  • Victorias: {mejor_estrategia['victorias']:,} de {num_simulaciones:,}")
    print(f"  • Duración promedio: {mejor_estrategia['duracion_promedio']:.2f} apuestas")
    
    print(f"\nPEOR ESTRATEGIA (Menor probabilidad de ganar):")
    print(f"  • Tipo: {peor_estrategia['tipo']}")
    print(f"  • Apuesta: ${peor_estrategia['apuesta']}")
    print(f"  • Probabilidad de ganar: {peor_estrategia['prob_empirica']*100:.4f}%")
    print(f"  • Victorias: {peor_estrategia['victorias']:,} de {num_simulaciones:,}")
    print(f"  • Duración promedio: {peor_estrategia['duracion_promedio']:.2f} apuestas")
    
    print(f"\n{'─' * 80}")
    print("CONCLUSIONES")
    print(f"{'─' * 80}")
    print(f"\nObservaciones:")
    print(f"  • Apostar cantidades más grandes aumenta la probabilidad de ganar")
    print(f"  • La estrategia progresiva ofrece un balance entre riesgo y oportunidad")
    print(f"  • Con p={probabilidad_ganar} < 0.5, el juego es desfavorable para el jugador")
    print(f"  • La mejor estrategia es {mejor_estrategia['tipo']} con apuesta ${mejor_estrategia['apuesta']}, "
          f"pero aún así la probabilidad de ganar es solo {mejor_estrategia['prob_empirica']*100:.2f}%")
    print("=" * 80)

if __name__ == "__main__":
    main()
