import numpy as np
import matplotlib.pyplot as plt

# Parçacık sayısı
N = 10000

# Sıcaklıklar
temperatures = [100, 300, 600]

# Fizik sabitleri
k = 1.38e-23
m = 4.65e-26

plt.figure()

for T in temperatures:
    # Standart sapma (dağılım genişliği)
    sigma = np.sqrt(k * T / m)

    # Hız bileşenleri (Gaussian)
    vx = np.random.normal(0, sigma, N)
    vy = np.random.normal(0, sigma, N)
    vz = np.random.normal(0, sigma, N)

    # Hız büyüklüğü
    speeds = np.sqrt(vx**2 + vy**2 + vz**2)

    # Histogram (simülasyon)
    plt.hist(speeds, bins=50, density=True, alpha=0.5, label=f"Simulation T={T}")

    # Teorik eğri
    v_range = np.linspace(0, max(speeds), 500)

    factor = 4 * np.pi * (m / (2 * np.pi * k * T))**(3/2)
    f_v = factor * v_range**2 * np.exp(-m * v_range**2 / (2 * k * T))

    plt.plot(v_range, f_v, linestyle='--', label=f"Theory T={T}")

# Grafik ayarları
plt.title("Maxwell-Boltzmann Distribution at Different Temperatures")
plt.xlabel("Speed")
plt.ylabel("Probability Density")
plt.legend()
plt.show()