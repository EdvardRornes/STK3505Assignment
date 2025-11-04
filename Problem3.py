import numpy as np
import math
from math import gamma

# Given parameters
J = 1000
mu = 0.1
lam = J*mu  # lambda for Poisson
alpha = 2.   # shape
beta = 3.    # scale for Weibull (alpha, beta)

# 3.1) Closed-form expectation and std of X
E_Z = beta*gamma(1+1/alpha)
E_Z2 = beta**2*gamma(1+2/alpha)
Var_Z = E_Z2-E_Z**2

E_X = lam*E_Z
Var_X = lam*E_Z2   # Var[X] = lambda * E[Z^2] for compound Poisson with Poisson N
SD_X = math.sqrt(Var_X)
pure_premium_per_policy = E_X/J  # = mu * E_Z

print("3.1) Closed-form calculations:")
print("E[Z] =", E_Z)
print("Var[Z] =", Var_Z)
print("E[X] =", E_X)
print("SD[X] =", SD_X)
print("Pure premium per policy =", pure_premium_per_policy)


# 3.2) Simulate n = 10000 simulations of X = sum_{i=1}^N Z_i
n_sims = 10000
samples_X = np.zeros(n_sims)
samples_N = np.random.poisson(lam, size=n_sims)

# numpy Weibull sampling convention: np.random.weibull(a) yields samples from distribution with 
# pdf a*x^(a-1) exp(-x^a), which is a Weibull with scale=1 and shape=a. To get scale beta, we multiply by beta.
for i in range(n_sims):
    Ni = samples_N[i]
    if Ni > 0:
        zs = np.random.weibull(alpha, size=Ni) * beta
        samples_X[i] = zs.sum()
    else:
        samples_X[i] = 0.0

sim_mean = samples_X.mean()
sim_std = samples_X.std()

print("\n3.2) Simulation results:")
print("Closed-form E[X] (total) =", E_X)
print("Simulated mean of X  =", sim_mean)
print("Closed-form SD[X]    =", SD_X)
print("Simulated SD of X    =", sim_std)

# 3.3) Excess of loss reinsurance: reinsurer covers loss between 2.5 and 5
# Reinsurer payment per claim = min(max(Z - 2.5, 0), 2.5)
def reins_payment(z):
    return np.minimum(np.maximum(z - 2.5, 0.0), 2.5)

# Simulate recoverables and net claims for each simulation
sums_recoverables = np.zeros(n_sims)
sums_net = np.zeros(n_sims)

for i in range(n_sims):
    Ni = samples_N[i]
    if Ni > 0:
        zs = np.random.weibull(alpha, size=Ni) * beta
        rec = reins_payment(zs).sum()
        net = zs.sum() - rec
        sums_recoverables[i] = rec
        sums_net[i] = net
    else:
        sums_recoverables[i] = 0.0
        sums_net[i] = 0.0

sim_reins_mean = sums_recoverables.mean()
sim_net_mean = sums_net.mean()
print("\n3.3) Excess of loss reinsurance results:")
print("Simulated mean total recoverables =", sim_reins_mean)
print("Simulated mean total net claims   =", sim_net_mean)

# 3.4) Pure reinsurance premium (expected recoverables) and mean of sum of net claims
m_large = 10_000_000
zs_large = np.random.weibull(alpha, size=m_large) * beta
rec_per_claim_est = reins_payment(zs_large).mean()
# Then expected total recoverables = lambda * E[rec per claim]
closed_reins_expect = lam * rec_per_claim_est
closed_net_expect = E_X - closed_reins_expect

print("\n3.4) Closed-form estimates via large MC:")
print("Closed-estimated total recoverables (via large MC) =", closed_reins_expect)
print("Closed-estimated mean total net claims =", closed_net_expect)