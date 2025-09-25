import math
import matplotlib.pyplot as plt

# --- Bearing Capacity Factors ---

def bearing_capacity_factors(phi_deg):
    phi = math.radians(phi_deg)
    if phi == 0:
        Nc = 5.7
        Nq = 1.0
        Ngamma = 0.0
    else:
        Nq = math.exp(math.pi * math.tan(phi)) * (math.tan(math.radians(45) + phi/2))**2
        Nc = (Nq - 1) / math.tan(phi)
        Ngamma = 2 * (Nq + 1) * math.tan(phi)
    return Nc, Nq, Ngamma

def shape_factors(B, L, shape):
    if shape == "Square":
        s_c = 1 + 0.2 * (B / L)
        s_q = 1 + 0.1 * (B / L)
        s_gamma = 1 - 0.4 * (B / L)
    elif shape == "Rectangle":
        s_c = 1 + 0.3 * (B / L)
        s_q = 1 + 0.2 * (B / L)
        s_gamma = 1 - 0.2 * (B / L)
    elif shape == "Circular":
        s_c = 1.3
        s_q = 1.2
        s_gamma = 0.9
    else:
        s_c = s_q = s_gamma = 1
    return s_c, s_q, s_gamma

def depth_factors(Df, B):
    d_c = 1 + 0.2 * (Df / B)
    d_q = 1 + 0.1 * (Df / B)
    d_gamma = 1
    return d_c, d_q, d_gamma

# --- Bearing Capacity Formulas ---

def terzaghi_bearing_capacity(c, gamma, Df, B, phi_deg):
    Nc, Nq, Ngamma = bearing_capacity_factors(phi_deg)
    return c * Nc + gamma * Df * Nq + 0.5 * gamma * B * Ngamma

def meyerhof_bearing_capacity(c, gamma, Df, B, L, phi_deg, shape):
    Nc, Nq, Ngamma = bearing_capacity_factors(phi_deg)
    s_c, s_q, s_gamma = shape_factors(B, L, shape)
    d_c, d_q, d_gamma = depth_factors(Df, B)
    return (c * Nc * s_c * d_c) + (gamma * Df * Nq * s_q * d_q) + (0.5 * gamma * B * Ngamma * s_gamma * d_gamma)

def skempton_bearing_capacity(c, gamma, Df, B, L, phi_deg):
    Nc = 5.14
    return c * Nc + gamma * Df

def hansen_bearing_capacity(c, gamma, Df, B, L, phi_deg):
    Nc, Nq, Ngamma = bearing_capacity_factors(phi_deg)
    s_c, s_q, s_gamma = shape_factors(B, L, "Rectangle")
    d_c, d_q, d_gamma = depth_factors(Df, B)
    return (c * Nc * s_c * d_c) + (gamma * Df * Nq * s_q * d_q) + (0.5 * gamma * B * Ngamma * s_gamma * d_gamma)

# --- Terminal Giriş ve Hesaplama ---

def main():
    print("Bearing Capacity Calculator (Terminal Version)\n")

    c = float(input("Enter cohesion (c) [kPa]: "))
    gamma = float(input("Enter soil unit weight (γ) [kN/m³]: "))
    Df = float(input("Enter foundation depth (Df) [m]: "))
    B = float(input("Enter foundation width (B) [m]: "))
    L = float(input("Enter foundation length (L) [m]: "))
    phi = float(input("Enter internal friction angle (φ) [°]: "))
    shape = input("Enter shape (Square / Rectangle / Circular): ").capitalize()
    formula = input("Select formula (Terzaghi / Meyerhof / Skempton / Hansen): ").capitalize()

    # Validation (optional)
    if not (0 <= phi <= 45):
        print("Error: φ must be between 0 and 45 degrees.")
        return

    if formula == "Terzaghi":
        qu = terzaghi_bearing_capacity(c, gamma, Df, B, phi)
    elif formula == "Meyerhof":
        qu = meyerhof_bearing_capacity(c, gamma, Df, B, L, phi, shape)
    elif formula == "Skempton":
        qu = skempton_bearing_capacity(c, gamma, Df, B, L, phi)
    elif formula == "Hansen":
        qu = hansen_bearing_capacity(c, gamma, Df, B, L, phi)
    else:
        print("Invalid formula selected.")
        return

    print(f"\n{formula} bearing capacity: {qu:.2f} kPa")

    # Grafik (opsiyonel)
    plot = input("Do you want to plot φ vs qu graph? (y/n): ").lower()
    if plot == 'y':
        phi_vals = list(range(0, int(phi) + 1, 2))
        qu_vals = []

        for p in phi_vals:
            if formula == "Terzaghi":
                qu_vals.append(terzaghi_bearing_capacity(c, gamma, Df, B, p))
            elif formula == "Meyerhof":
                qu_vals.append(meyerhof_bearing_capacity(c, gamma, Df, B, L, p, shape))
            elif formula == "Skempton":
                qu_vals.append(skempton_bearing_capacity(c, gamma, Df, B, L, p))
            elif formula == "Hansen":
                qu_vals.append(hansen_bearing_capacity(c, gamma, Df, B, L, p))

        plt.plot(phi_vals, qu_vals, marker='o')
        plt.xlabel("φ (degrees)")
        plt.ylabel("qu (kPa)")
        plt.title(f"{formula} - Bearing Capacity vs φ")
        plt.grid(True)
        plt.show()

if __name__ == "__main__":
    main()