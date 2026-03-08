import math
import matplotlib.pyplot as plt

G = 9.81  # м/с², ускорение свободного падения

def velocity(flow_m3h, diameter_mm):
    """Скорость потока (м/с)"""
    Q = flow_m3h / 3600  # m³/h → m³/s
    D = diameter_mm / 1000  # мм → м
    A = math.pi * D**2 / 4
    return Q / A

def reynolds(v, diameter_mm, viscosity=1e-6):
    """Число Рейнольдса"""
    D = diameter_mm / 1000
    return v * D / viscosity

def flow_regime(Re):
    """Определение режима потока"""
    if Re < 2300:
        return "Ламинарный"
    elif Re < 4000:
        return "Переходный"
    else:
        return "Турбулентный"

def darcy_weisbach(v, diameter_mm, length_m, friction_factor=0.02):
    """Потери давления, Па"""
    D = diameter_mm / 1000
    return friction_factor * (length_m / D) * (v ** 2) / (2 * G)

def plot_pressure_loss(v, diameter_mm, lengths):
    """Строим график потерь давления vs длина трубы"""
    hf_values = [darcy_weisbach(v, diameter_mm, L) for L in lengths]
    plt.figure()
    plt.plot(lengths, hf_values, marker='o')
    plt.title("Потери давления vs длина трубы")
    plt.xlabel("Длина трубы (м)")
    plt.ylabel("Потери давления (Па)")
    plt.grid(True)
    plt.tight_layout()
    filename = "pressure_loss_plot.png"
    plt.savefig(filename)
    plt.close()
    return filename