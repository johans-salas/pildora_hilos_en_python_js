# ============================================================
# EJERCICIO 2 – Múltiples hilos y ganancia de tiempo
# Objetivo: ver la diferencia real entre ejecución
#           secuencial vs concurrente con hilos
# Tiempo estimado: 7 minutos
# ============================================================

import threading
import time

ARCHIVOS = ["reporte_enero.pdf",
            "reporte_febrero.pdf",
            "reporte_marzo.pdf",
            "reporte_abril.pdf",
            "reporte_mayo.pdf"]

# ------ Simula la descarga de un archivo ------
def descargar_archivo(nombre):
    print(f"  ⬇  Descargando {nombre}...")
    time.sleep(2)   # Simula 2 segundos de espera de red (I/O bound)
    print(f"  ✅ {nombre} descargado")


# ══════════════════════════════════════════════
# VERSIÓN 1 – Secuencial (sin hilos)
# ══════════════════════════════════════════════
print("=" * 55)
print("VERSIÓN SECUENCIAL (sin hilos)")
print("=" * 55)

inicio = time.time()

for archivo in ARCHIVOS:
    descargar_archivo(archivo)

tiempo_secuencial = time.time() - inicio
print(f"\n⏱  Tiempo secuencial: {tiempo_secuencial:.2f} segundos\n")


# ══════════════════════════════════════════════
# VERSIÓN 2 – Con hilos (concurrente)
# ══════════════════════════════════════════════
print("=" * 55)
print("VERSIÓN CON HILOS (concurrente)")
print("=" * 55)

inicio = time.time()

# Crear un hilo por cada archivo
hilos = []
for archivo in ARCHIVOS:
    hilo = threading.Thread(target=descargar_archivo, args=(archivo,))
    hilos.append(hilo)

# Lanzar todos los hilos
for hilo in hilos:
    hilo.start()

# Esperar a que todos terminen
for hilo in hilos:
    hilo.join()

tiempo_concurrente = time.time() - inicio
print(f"\n⏱  Tiempo con hilos: {tiempo_concurrente:.2f} segundos")

# ══════════════════════════════════════════════
# Comparativa de resultados
# ══════════════════════════════════════════════
print("\n" + "=" * 55)
print("COMPARATIVA DE RESULTADOS")
print("=" * 55)
print(f"  Secuencial : {tiempo_secuencial:.2f} s")
print(f"  Con hilos  : {tiempo_concurrente:.2f} s")
mejora = tiempo_secuencial / tiempo_concurrente
print(f"  Mejora     : {mejora:.1f}x más rápido con hilos")
print(f"\n💡 Con {len(ARCHIVOS)} archivos de 2s cada uno:")
print(f"   - Secuencial espera {len(ARCHIVOS) * 2}s (uno por uno)")
print(f"   - Hilos esperan ≈ 2s (todos a la vez)")
