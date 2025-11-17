import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, filtfilt
from scipy.fft import fft, fftfreq

# -----------------------------
# 1. CONFIGURACIÓN INICIAL
# -----------------------------
fs = 5000   # Frecuencia de muestreo
t = np.arange(0, 1, 1/fs)  # Vector de tiempo

# -----------------------------
# 2. CREAR SEÑAL DE MENSAJE
# -----------------------------
fm = 50  # Frecuencia del mensaje
mensaje = np.sin(2*np.pi*fm*t)

plt.figure(figsize=(10, 4))
plt.plot(t[0:1000], mensaje[0:1000])
plt.title("Señal de Mensaje (Entrada)")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid()
plt.show()

# -----------------------------
# 3. CREAR SEÑAL PORTADORA
# -----------------------------
fc = 500  # Frecuencia portadora
portadora = np.sin(2*np.pi*fc*t)

# -----------------------------
# 4. MODULACIÓN AM
# -----------------------------
m = 0.8  # Índice de modulación
senal_am = (1 + m * mensaje) * portadora

plt.figure(figsize=(10, 4))
plt.plot(t[0:1000], senal_am[0:1000])
plt.title("Señal AM - Dominio del Tiempo")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid()
plt.show()

# -----------------------------
# 5. ANÁLISIS EN FRECUENCIA
# -----------------------------
N = len(senal_am)
frecuencias = fftfreq(N, 1/fs)
espectro = np.abs(fft(senal_am))

plt.figure(figsize=(10, 4))
plt.plot(frecuencias[:N//2], espectro[:N//2])
plt.title("Espectro de Frecuencia de la Señal AM")
plt.xlabel("Frecuencia (Hz)")
plt.ylabel("Magnitud")
plt.grid()
plt.show()

# -----------------------------
# 6. AGREGAR RUIDO
# -----------------------------
ruido = np.random.normal(0, 0.4, len(senal_am))
senal_ruidosa = senal_am + ruido

plt.figure(figsize=(10, 4))
plt.plot(t[0:1000], senal_ruidosa[0:1000])
plt.title("Señal AM con Ruido")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid()
plt.show()

# -----------------------------
# 7. SIMULAR ATENUACIÓN
# -----------------------------
senal_atenuada = 0.3 * senal_am

plt.figure(figsize=(10, 4))
plt.plot(t[0:1000], senal_atenuada[0:1000])
plt.title("Señal AM Atenuada")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid()
plt.show()

# -----------------------------
# 8. SIMULAR DISTORSIÓN
# -----------------------------
limite = 0.5
senal_distorsionada = np.clip(senal_am, -limite, limite)

plt.figure(figsize=(10, 4))
plt.plot(t[0:1000], senal_distorsionada[0:1000])
plt.title("Señal AM Distorsionada")
plt.xlabel("Tiempo (s)")
plt.ylabel("Amplitud")
plt.grid()
plt.show()
