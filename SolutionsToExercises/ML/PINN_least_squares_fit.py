# Solution to question 2: least-squares fit of the integrated rate laws
from scipy.optimize import curve_fit

def integrated_rate_laws(t, k1, k2):
    """[A], [B], [C] at times t, for given k1 != k2, stacked in a single 1D array."""
    CA = a0 * np.exp(-k1 * t)
    CB = a0 * k1 / (k2 - k1) * (np.exp(-k1 * t) - np.exp(-k2 * t))
    return np.concatenate([CA, CB, a0 - CA - CB])

rng = np.random.default_rng(1)          # fixed seed: the same noise at every run

t4pPC.centerTitle("Least-squares fit of k1 and k2, for decreasing data quality")
print(f"{'n_data':>6s} {'noise':>6s}   {'k1':>15s}   {'k2':>15s}")
for n, sigma in [(8, 0.02), (8, 0.10), (3, 0.02), (3, 0.10)]:
    t_obs = np.linspace(0.5, 8.0, n)
    c_obs = integrated_rate_laws(t_obs, k1_ref, k2_ref) + sigma * rng.standard_normal(3 * n)
    # p0: deliberately wrong initial guess, as in the PINN, but with k1 != k2, where
    # the integrated rate law of [B] is singular; bounds keep the rate constants > 0
    popt, pcov = curve_fit(integrated_rate_laws, t_obs, c_obs, p0=[0.5, 0.6],
                           bounds=(1e-6, np.inf))
    perr = np.sqrt(np.diag(pcov))       # standard errors, from the covariance matrix
    print(f"{n:6d} {sigma:6.2f}   {popt[0]:6.3f} ± {perr[0]:5.3f}   {popt[1]:6.3f} ± {perr[1]:5.3f}")
print(f"\ntrue values:     k1 = {k1_ref}, k2 = {k2_ref}")
