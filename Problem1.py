import numpy as np
import matplotlib.pyplot as plt
from utils import latex_fonts

latex_fonts(tot_scale=1.2)

def bond_value(r, c, P, T):
    return c*P*(1 - (1+r)**(-T))/r + P*(1+r)**(-T)

# params
P_fixed = 1000
r_fixed = 0.05
c_fixed = 0.04
T_fixed = 10

r_values = np.arange(0.01, 0.11, 0.01)
bond_vals_r = [bond_value(r, c_fixed, P_fixed, T_fixed) for r in r_values]

c_values = np.arange(0.01, 0.11, 0.01)
bond_vals_c = [bond_value(r_fixed, c, P_fixed, T_fixed) for c in c_values]

T_values = np.arange(2, 22, 2)
bond_vals_T = [bond_value(r_fixed, c_fixed, P_fixed, T) for T in T_values]

plt.figure(figsize=(6,10))

plt.subplot(3,1,1)
plt.plot(r_values, bond_vals_r)
plt.xlim(0.01, 0.10)
plt.xlabel(r"$r$")
plt.ylabel(r"$B(r)$")
plt.title(r"Bond value vs $r$")

plt.subplot(3,1,2)
plt.plot(c_values, bond_vals_c)
plt.xlim(0.01, 0.10)
plt.xlabel(r"$c$")
plt.ylabel(r"$B(c)$")
plt.title(r"Bond value vs $c$")

plt.subplot(3,1,3)
plt.plot(T_values, bond_vals_T)
plt.xlim(2, 20)
plt.xlabel(r"$T\,$[yrs]")
plt.ylabel(r"$B(T)$")
plt.title(r"Bond value vs $T$")

plt.tight_layout()
plt.savefig("Figures/bond_value.pdf")


def duration(r, c, P, T):
    """
    D = Macaulay duration
    D_mod = Macaulay duration/(1+r)
    b = bond value
    """
    cashflows = np.array([c*P]*(T-1) + [c*P + P])
    times = np.arange(1, T+1)
    b = np.sum(cashflows/(1+r)**times)
    D = np.sum(times*cashflows/(1+r)**times)/b
    D_mod = D/(1+r)
    return D, D_mod, b

D, D_mod, B0 = duration(r_fixed, c_fixed, P_fixed, T_fixed)

# approximate price change when r->0.06
delta_r = 0.01
approx_change = -D_mod * delta_r * B0

# numerical recalculation
B1 = bond_value(r_fixed + delta_r, c_fixed, P_fixed, T_fixed)
real_change = B1 - B0

print(f"B0 = {B0:.2f}, D = {D:.3f}, D* = {D_mod:.3f}")
print(f"Approx. DeltaB = {approx_change:.4f}, Real DeltaB = {real_change:.4f}")

plt.show()