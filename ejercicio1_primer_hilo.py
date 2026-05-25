# ============================================================
# EJERCICIO 1 – Tu primer hilo
# Objetivo: entender Thread(), start() y join()
# Tiempo estimado: 5 minutos
# ============================================================

import threading
import time

# ------ Función que ejecutará el hilo ------
def saludar(nombre, repeticiones):
    for i in range(repeticiones):
        print(f"  [Hilo '{nombre}'] Mensaje {i + 1} de {repeticiones}")
        time.sleep(0.5)  # Simula trabajo (espera 0.5 s)
    print(f"  [Hilo '{nombre}'] ✅ Terminado")


# ------ Programa principal ------
print("=" * 50)
print("EJERCICIO 1 – Tu primer hilo")
print("=" * 50)

# 1. Crear el hilo (aún NO empieza a ejecutarse)
hilo = threading.Thread(
    target=saludar,          # Función a ejecutar
    args=("MiPrimerHilo", 3) # Argumentos como tupla
)

print("\n▶ Iniciando el hilo...")
inicio = time.time()

# 2. Lanzar la ejecución del hilo
hilo.start()

# 3. El hilo principal puede seguir trabajando mientras tanto
print("  [Hilo PRINCIPAL] Sigo ejecutándome mientras el otro hilo trabaja")
print("  [Hilo PRINCIPAL] Esperando que el hilo secundario termine...")

# 4. join() hace que el hilo principal espere a que el secundario acabe
hilo.join()

fin = time.time()
print(f"\n✅ Todo terminado en {fin - inicio:.2f} segundos")

# ------ ¿Qué pasa si quitamos join()? ------
print("\n" + "=" * 50)
print("EXPERIMENTO: Sin join()")
print("=" * 50)

hilo2 = threading.Thread(target=saludar, args=("SinJoin", 3))
hilo2.start()
# Sin join(), el hilo principal no espera:
print("  [PRINCIPAL] Yo ya terminé (sin esperar al hilo secundario)")
# El hilo2 puede seguir imprimiendo después de esta línea
