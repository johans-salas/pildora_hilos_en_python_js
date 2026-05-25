# ============================================================
# EJERCICIO 4 – Caso real: scraping simulado con medición
# Objetivo: comparar tiempos en un caso de uso real (I/O bound)
#           Simula consultas HTTP a varias URLs con urllib
# Tiempo estimado: 10 minutos
# ============================================================
# 💡 Este ejercicio usa urllib (librería estándar) para hacer
#    peticiones HTTP reales a URLs públicas.
#    Si no tienes conexión, usa el modo simulado (ver abajo).
# ============================================================

import threading
import time
import urllib.request
import urllib.error

# URLs públicas y ligeras para consultar
URLS = [
    "https://httpbin.org/delay/1",   # Responde tras 1 segundo
    "https://httpbin.org/delay/1",
    "https://httpbin.org/delay/1",
    "https://httpbin.org/delay/1",
    "https://httpbin.org/delay/1",
]

MODO_SIMULADO = False   # Cambia a True si no tienes internet


# ------ Función de consulta ------
def consultar_url(url, resultados, indice):
    """Consulta una URL y guarda el resultado en la lista."""
    try:
        if MODO_SIMULADO:
            time.sleep(1)   # Simula 1 segundo de espera
            resultados[indice] = f"✅ [{indice + 1}] Simulado OK"
        else:
            inicio = time.time()
            with urllib.request.urlopen(url, timeout=10) as resp:
                estado = resp.status
            duracion = time.time() - inicio
            resultados[indice] = (f"✅ [{indice + 1}] "
                                  f"Status {estado} en {duracion:.2f}s")
    except urllib.error.URLError as e:
        resultados[indice] = f"❌ [{indice + 1}] Error: {e.reason}"
    except Exception as e:
        resultados[indice] = f"❌ [{indice + 1}] Error: {e}"


# ══════════════════════════════════════════════
# VERSIÓN 1 – Secuencial
# ══════════════════════════════════════════════
print("=" * 55)
modo = "SIMULADO" if MODO_SIMULADO else "REAL (urllib)"
print(f"VERSIÓN SECUENCIAL ({modo})")
print("=" * 55)

resultados_seq = [None] * len(URLS)
inicio = time.time()

for i, url in enumerate(URLS):
    print(f"  Consultando URL {i + 1}...")
    consultar_url(url, resultados_seq, i)
    print(f"  {resultados_seq[i]}")

tiempo_seq = time.time() - inicio
print(f"\n⏱  Tiempo secuencial: {tiempo_seq:.2f} segundos")


# ══════════════════════════════════════════════
# VERSIÓN 2 – Con hilos
# ══════════════════════════════════════════════
print("\n" + "=" * 55)
print(f"VERSIÓN CON HILOS ({modo})")
print("=" * 55)

resultados_hilo = [None] * len(URLS)
inicio = time.time()

hilos = []
for i, url in enumerate(URLS):
    print(f"  Lanzando hilo {i + 1}...")
    hilo = threading.Thread(
        target=consultar_url,
        args=(url, resultados_hilo, i)
    )
    hilos.append(hilo)
    hilo.start()

# Esperar a todos
for hilo in hilos:
    hilo.join()

tiempo_hilo = time.time() - inicio

# Mostrar resultados
print("\n  Resultados:")
for r in resultados_hilo:
    print(f"  {r}")

print(f"\n⏱  Tiempo con hilos: {tiempo_hilo:.2f} segundos")


# ══════════════════════════════════════════════
# Comparativa final
# ══════════════════════════════════════════════
print("\n" + "=" * 55)
print("COMPARATIVA FINAL")
print("=" * 55)
print(f"  URLs consultadas : {len(URLS)}")
print(f"  Secuencial       : {tiempo_seq:.2f} s")
print(f"  Con hilos        : {tiempo_hilo:.2f} s")
if tiempo_hilo > 0:
    mejora = tiempo_seq / tiempo_hilo
    print(f"  Mejora           : {mejora:.1f}x más rápido")
print(f"""
💡 Conclusión:
   - En tareas I/O bound (esperar red, disco, BD)
     los hilos son MUY eficientes
   - Para CPU bound (cálculos) usar multiprocessing
   - ThreadPoolExecutor simplifica esto en producción:

   from concurrent.futures import ThreadPoolExecutor
   with ThreadPoolExecutor(max_workers=5) as executor:
       resultados = list(executor.map(mi_funcion, lista))
""")
