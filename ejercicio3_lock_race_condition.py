# ============================================================
# EJERCICIO 3 – Race Condition y threading.Lock
# Objetivo: visualizar el problema de condición de carrera
#           y resolverlo con un Lock
# Tiempo estimado: 8 minutos
# ============================================================
# 💡 IMPORTANTE: Ejecuta varias veces para ver resultados
#    distintos en la versión SIN Lock. Con Lock siempre
#    dará 1.000.000.
# ============================================================

import threading

INCREMENTOS = 100_000   # Cada hilo suma este número
NUM_HILOS   = 10        # Número de hilos


# ══════════════════════════════════════════════
# VERSIÓN 1 – SIN Lock (problema de race condition)
# ══════════════════════════════════════════════

contador_sin_lock = 0

def sumar_sin_lock():
    global contador_sin_lock
    for _ in range(INCREMENTOS):
        # ⚠️ Esta operación NO es atómica:
        #    1. Lee el valor actual
        #    2. Suma 1
        #    3. Escribe el nuevo valor
        # → Otro hilo puede interrumpir entre el paso 1 y 3
        contador_sin_lock += 1

print("=" * 55)
print("VERSIÓN SIN LOCK (race condition)")
print("=" * 55)

hilos = [threading.Thread(target=sumar_sin_lock)
         for _ in range(NUM_HILOS)]

for h in hilos:
    h.start()
for h in hilos:
    h.join()

esperado = INCREMENTOS * NUM_HILOS
print(f"  Esperado  : {esperado:>10,}")
print(f"  Obtenido  : {contador_sin_lock:>10,}")
if contador_sin_lock != esperado:
    perdidos = esperado - contador_sin_lock
    print(f"  ⚠️  ¡Se perdieron {perdidos:,} incrementos!")
else:
    print("  (Esta vez salió bien, vuelve a ejecutar)")


# ══════════════════════════════════════════════
# VERSIÓN 2 – CON Lock (solución correcta)
# ══════════════════════════════════════════════

contador_con_lock = 0
lock = threading.Lock()   # 🔐 Creamos el candado

def sumar_con_lock():
    global contador_con_lock
    for _ in range(INCREMENTOS):
        # 'with lock' garantiza que solo 1 hilo a la vez
        # puede ejecutar el bloque interior
        with lock:
            contador_con_lock += 1   # Zona crítica protegida

print("\n" + "=" * 55)
print("VERSIÓN CON LOCK (solución correcta)")
print("=" * 55)

hilos = [threading.Thread(target=sumar_con_lock)
         for _ in range(NUM_HILOS)]

for h in hilos:
    h.start()
for h in hilos:
    h.join()

print(f"  Esperado  : {esperado:>10,}")
print(f"  Obtenido  : {contador_con_lock:>10,}")
if contador_con_lock == esperado:
    print("  ✅ ¡Resultado correcto siempre!")


# ══════════════════════════════════════════════
# Explicación del Lock
# ══════════════════════════════════════════════
print("\n" + "=" * 55)
print("¿CÓMO FUNCIONA EL LOCK?")
print("=" * 55)
print("""
  lock = threading.Lock()

  # Forma explícita:
  lock.acquire()     # Pide el candado (espera si está ocupado)
  contador += 1      # Zona crítica
  lock.release()     # Libera el candado

  # Forma recomendada (equivalente y más segura):
  with lock:
      contador += 1  # Se acquire() y release() automáticamente
""")
