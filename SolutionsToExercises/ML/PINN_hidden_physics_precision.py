# Exercise C.1: how the precision of the learned rate law depends on the experiment.
# The whole hidden-physics PINN of §C.2 is wrapped in one function, run_experiment(),
# so that several experiments can be compared; its variables end in _ex, so that
# those of §C.2 (_hp) are left untouched.
# Duration: 9 trainings of 15 s to 1 min each, depending on the computer, i.e. 2 to
# 10 min in all; the progress is printed after each training.
import time
import numpy as np
import tensorflow as tf
import keras
from scipy.integrate import solve_ivp
from scipy.optimize import curve_fit

k1_ref_ex, rmax_ref_ex, KM_ref_ex, a0_ex, t_max_ex = 1.0, 0.3, 0.2, 1.0, 10.0
B_probe_values_ex = [0.05, 0.45]                         # mol/L

def true_rate_ex(B):
    return rmax_ref_ex * B / (KM_ref_ex + B)

def run_experiment(noise_std, n_data, t_last, n_epoch=8000, seed=0):
    """Simulates the experiment, trains the two networks of §C.2, and returns
    k2_app at the two probe concentrations, then r_max and K_M fitted to r2_hat.
    8000 epochs, as in §C.2: with fewer epochs, the low-noise experiment is not
    converged, and the comparison between experiments becomes misleading."""
    tf.keras.backend.clear_session()
    tf.random.set_seed(seed)

    # 1. simulated measurements, from the Michaelis-Menten law
    def rate_laws(t, c):
        return [-k1_ref_ex * c[0], k1_ref_ex * c[0] - true_rate_ex(c[1]), true_rate_ex(c[1])]
    rng = np.random.default_rng(seed)
    t_obs = np.linspace(0.25, t_last, n_data)
    ref = solve_ivp(rate_laws, (0, t_max_ex), [a0_ex, 0, 0], t_eval=t_obs,
                    rtol=1e-10, atol=1e-12).y.T
    c_obs = ref + noise_std * rng.standard_normal((n_data, 3))
    t_obs_tf = tf.constant(t_obs.reshape(-1, 1), dtype=tf.float32)
    c_obs_tf = tf.constant(c_obs, dtype=tf.float32)

    # 2. the two networks, as in §C.2.3
    inp = tf.keras.Input(shape=(1,))
    x = inp / t_max_ex
    for _ in range(4):
        x = tf.keras.layers.Dense(32, activation="tanh")(x)
    N = tf.keras.layers.Dense(3)(x)
    c0 = keras.ops.convert_to_tensor([[a0_ex, 0.0, 0.0]])
    model = tf.keras.Model(inp, c0 + (1.0 - keras.ops.exp(-inp)) * N)

    inp_B = tf.keras.Input(shape=(1,))
    h = inp_B
    for _ in range(2):
        h = tf.keras.layers.Dense(16, activation="tanh")(h)
    k2_app = tf.keras.layers.Dense(1, activation="softplus")(h)
    rate_network = tf.keras.Model(inp_B, inp_B * k2_app)

    # 3. training, as in §C.2.3
    t_col = tf.constant(np.linspace(0.0, t_max_ex, 400).reshape(-1, 1), dtype=tf.float32)
    log_k1 = tf.Variable(np.log(0.5), dtype=tf.float32)
    params = model.trainable_variables + rate_network.trainable_variables + [log_k1]
    optimizer = tf.keras.optimizers.Adam(tf.keras.optimizers.schedules.ExponentialDecay(
        initial_learning_rate=5e-3, decay_steps=1000, decay_rate=0.7))

    @tf.function
    def train_step():
        with tf.GradientTape() as outer:
            k1 = tf.exp(log_k1)
            with tf.GradientTape() as inner:
                inner.watch(t_col)
                c = model(t_col)
            dcdt = inner.batch_jacobian(c, t_col)[:, :, 0]
            r1 = k1 * c[:, 0]
            r2_hat = rate_network(c[:, 1:2])[:, 0]
            physics_loss = tf.reduce_mean((dcdt[:, 0] + r1) ** 2
                                          + (dcdt[:, 1] - r1 + r2_hat) ** 2
                                          + (dcdt[:, 2] - r2_hat) ** 2)
            data_loss = tf.reduce_mean((model(t_obs_tf) - c_obs_tf) ** 2)
            loss = physics_loss + 10.0 * data_loss
        optimizer.apply_gradients(zip(outer.gradient(loss, params), params))

    for _ in range(n_epoch + 1):
        train_step()

    # 4. what has been learned: the two probes, and a Michaelis-Menten fit of r2_hat
    probes = np.array(B_probe_values_ex, dtype="float32").reshape(-1, 1)
    k2_probes = rate_network(probes).numpy()[:, 0] / probes[:, 0]
    B_max = c_obs[:, 1].max()
    B_grid = np.linspace(1e-3, B_max, 100).astype("float32")
    r2 = rate_network(B_grid.reshape(-1, 1)).numpy()[:, 0]
    (rmax, KM), _ = curve_fit(lambda B, a, b: a * B / (b + B), B_grid, r2, p0=[0.5, 0.5])
    return k2_probes, rmax, KM


experiments = {                          # name: (noise_std, n_data, last measurement time)
    "8 points up to 8 s, noise 0.02 (§C.2)": (0.02, 8, 8.0),
    "8 points up to 8 s, noise 0.005": (0.005, 8, 8.0),
    "16 points up to 10 s, noise 0.02": (0.02, 16, 10.0),
}
# One run is one noise realization: to measure a precision, each experiment is
# repeated with 3 seeds (3 noise realizations, 3 initialisations of the networks),
# and the mean ± standard deviation over the 3 runs is printed.
seeds = [0, 1, 2]

t4pPC.centerTitle("Precision of the learned rate law: mean ± standard deviation over 3 runs")
true_k2 = [true_rate_ex(B) / B for B in B_probe_values_ex]
header = ["k2_app(0.05)", "k2_app(0.45)", "r_max", "K_M"]
lines = []
n_runs, i_run, t_start = len(experiments) * len(seeds), 0, time.time()
for name, (noise_std, n_data, t_last) in experiments.items():
    results = []
    for s in seeds:
        results.append(np.r_[run_experiment(noise_std, n_data, t_last, seed=s)])
        i_run += 1
        print(f"training {i_run}/{n_runs} done, {time.time() - t_start:.0f} s elapsed")
    results = np.array(results)                 # one row per run: 2 probes, r_max, K_M
    mean, std = results.mean(axis=0), results.std(axis=0, ddof=1)
    lines.append(f"{name:38s}" + "".join(f"{m:9.2f} ± {s:4.2f}" for m, s in zip(mean, std)))

print()
print(f"{'experiment':38s}" + "".join(f"{h:>15s}" for h in header))
print(f"{'true values':38s}" + "".join(f"{v:15.2f}" for v in true_k2 + [rmax_ref_ex, KM_ref_ex]))
print("\n".join(lines))
