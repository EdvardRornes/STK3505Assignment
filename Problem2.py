import numpy as np
import pandas as pd
import math

def rayleigh_inverse_sampler(sigma, n):
    u = np.random.rand(n)
    return sigma*np.sqrt(-2*np.log(u))

def sigma_moment_estimator(sample):
    mean = np.mean(sample)
    return mean*math.sqrt(2/math.pi)

def sigma_mle(sample):
    n = len(sample)
    return math.sqrt(np.sum(sample**2)/(2*n))

def rayleigh_mean(sigma):
    return sigma*math.sqrt(math.pi/2)

def rayleigh_std(sigma):
    return sigma*math.sqrt((4-math.pi)/2)

def rayleigh_quantile(sigma, p):
    return sigma*np.sqrt(-2*np.log(1-p))

# simulation parameters
sig_true = 3.0
sample_sizes = [10, 100, 1000, 10000, 1000000]
results = []

for n in sample_sizes:
    sample = rayleigh_inverse_sampler(sig_true, n)
    s_mm = sigma_moment_estimator(sample)
    s_ml = sigma_mle(sample)
    results.append({"n": n, "sigma_MM": s_mm, "sigma_ML": s_ml})

df_est = pd.DataFrame(results)

df_est["abs_err_MM"] = np.abs(df_est["sigma_MM"] - sig_true)
df_est["abs_err_ML"] = np.abs(df_est["sigma_ML"] - sig_true)
df_est["rel_err_MM_%"] = 100 * df_est["abs_err_MM"] / sig_true
df_est["rel_err_ML_%"] = 100 * df_est["abs_err_ML"] / sig_true


### ChatGPT used to avoid manual pasting into latex format ###
print("\n=== Table 1: Estimators and errors ===")
print(df_est.to_string(index=False, float_format=lambda x: f"{x:.6f}"))

rows = []
rows.append({
    "method": "True",
    "n": "-",
    "sigma": sig_true,
    "mean": rayleigh_mean(sig_true),
    "std": rayleigh_std(sig_true),
    "q_0.025": rayleigh_quantile(sig_true, 0.025),
    "q_0.975": rayleigh_quantile(sig_true, 0.975),
})

for _, row in df_est.iterrows():
    for method in ["MM", "ML"]:
        est_sigma = row[f"sigma_{method}"]
        rows.append({
            "method": method,
            "n": int(row["n"]),
            "sigma": est_sigma,
            "mean": rayleigh_mean(est_sigma),
            "std": rayleigh_std(est_sigma),
            "q_0.025": rayleigh_quantile(est_sigma, 0.025),
            "q_0.975": rayleigh_quantile(est_sigma, 0.975),
        })

df_stats = pd.DataFrame(rows)

print("\n===== TABLE 1: Estimators and errors (LaTeX syntax) =====\n")
print("\\begin{tabular}{rcccccc}")
print("\\hline")
print("$n$ & $\\hat{\\sigma}_{MM}$ & $\\hat{\\sigma}_{ML}$ & $|\\hat{\\sigma}_{MM}-\\sigma|$ & $|\\hat{\\sigma}_{ML}-\\sigma|$ & Rel. Err. MM (\\%) & Rel. Err. ML (\\%) \\\\")
print("\\hline")
for _, r in df_est.iterrows():
    print(f"{int(r['n'])} & {r['sigma_MM']:.6f} & {r['sigma_ML']:.6f} & {r['abs_err_MM']:.6f} & {r['abs_err_ML']:.6f} & {r['rel_err_MM_%']:.3f} & {r['rel_err_ML_%']:.3f} \\\\")
print("\\hline")
print("\\end{tabular}")

print("\n===== TABLE 2: Theoretical mean, std, and quantiles (LaTeX syntax) =====\n")
print("\\begin{tabular}{lcccccc}")
print("\\hline")
print("Method & $n$ & $\\sigma$ & Mean & Std & $q_{0.025}$ & $q_{0.975}$ \\\\")
print("\\hline")
for _, r in df_stats.iterrows():
    print(f"{r['method']} & {r['n']} & {r['sigma']:.6f} & {r['mean']:.6f} & {r['std']:.6f} & {r['q_0.025']:.6f} & {r['q_0.975']:.6f} \\\\")
print("\\hline")
print("\\end{tabular}")