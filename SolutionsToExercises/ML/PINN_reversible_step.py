# Solution: A <=> B -> C, recovering k1, k-1 and k2 at once
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares

t4pPC.centerTitle("Simulated experiment: A <=> B -> C")
k1_rev, km1_rev, k2_rev = 1.0, 0.5, 0.3        # s-1, true values, hidden from the network

def rate_laws_rev(t, c):
    CA, CB, CC = c
    r1, rm1, r2 = k1_rev * CA, km1_rev * CB, k2_rev * CB     # rates of the three steps
    return [-r1 + rm1, r1 - rm1 - r2, r2]                    # balances of A, B, C

# no simple integrated rate laws to type in here: the reference is computed numerically
t_obs_rev = np.linspace(0.5, 8.0, n_data)
ref_obs = solve_ivp(rate_laws_rev, (0, t_max), [a0, 0.0, 0.0], t_eval=t_obs_rev,
                    rtol=1e-10, atol=1e-12).y.T
rng_rev = np.random.default_rng(0)      # own generator, fixed seed: same data at every run
c_obs_rev = ref_obs + noise_std * rng_rev.standard_normal((n_data, 3))
t_obs_rev_tf = tf.constant(t_obs_rev.reshape(-1, 1), dtype=tf.float32)
c_obs_rev_tf = tf.constant(c_obs_rev, dtype=tf.float32)

t4pPC.centerTitle("Training: three unknown rate constants")
tf.keras.backend.clear_session()
model_rev = build_model()
log_k1 = tf.Variable(np.log(0.5), dtype=tf.float32)     # deliberately wrong initial guesses
log_km1 = tf.Variable(np.log(0.5), dtype=tf.float32)
log_k2 = tf.Variable(np.log(0.5), dtype=tf.float32)
parameters_rev = model_rev.trainable_variables + [log_k1, log_km1, log_k2]
schedule_rev = tf.keras.optimizers.schedules.ExponentialDecay(
    initial_learning_rate=5e-3, decay_steps=1000, decay_rate=0.7)
optimizer_rev = tf.keras.optimizers.Adam(schedule_rev)


@tf.function
def train_step_rev():
    with tf.GradientTape() as outer:
        k1, km1, k2 = tf.exp(log_k1), tf.exp(log_km1), tf.exp(log_k2)
        with tf.GradientTape() as inner:
            inner.watch(t_collocation)
            c = model_rev(t_collocation)
        dcdt = inner.batch_jacobian(c, t_collocation)[:, :, 0]
        CA, CB = c[:, 0], c[:, 1]
        # rates of the three steps (law of mass action), as in §B.1
        r1, rm1, r2 = k1 * CA, km1 * CB, k2 * CB
        # the only change with respect to train_step_inverse: the reverse step
        # adds +r_-1 to d[A]/dt and -r_-1 to d[B]/dt
        physics_loss = tf.reduce_mean((dcdt[:, 0] + r1 - rm1) ** 2       # d[A]/dt = -r1 + r_-1
                                      + (dcdt[:, 1] - r1 + rm1 + r2) ** 2  # d[B]/dt = r1 - r_-1 - r2
                                      + (dcdt[:, 2] - r2) ** 2)            # d[C]/dt = r2
        data_loss = tf.reduce_mean((model_rev(t_obs_rev_tf) - c_obs_rev_tf) ** 2)
        loss = physics_loss + lambda_data * data_loss
    optimizer_rev.apply_gradients(zip(outer.gradient(loss, parameters_rev), parameters_rev))
    return k1, km1, k2


history_rev = np.zeros((n_epoch + 1, 3))
for epoch in range(n_epoch + 1):
    history_rev[epoch] = [x.numpy() for x in train_step_rev()]
    if epoch % 500 == 0:
        k1, km1, k2 = history_rev[epoch]
        print(f"epoch {epoch:5d}   k1 {k1:.3f}   k-1 {km1:.3f}   k2 {k2:.3f}")
print()

for name, fitted, true in zip(["k1", "k-1", "k2"], history_rev[-1],
                              [k1_rev, km1_rev, k2_rev]):
    print(f"{name:4s} = {fitted:.3f}   (true value {true})")

t4pPC.centerTitle("Convergence of the three rate constants")
fig, ax = plt.subplots(figsize=(7, 4))
for j, (label, true, colour) in enumerate(zip([r"$k_1$", r"$k_{-1}$", r"$k_2$"],
                                              [k1_rev, km1_rev, k2_rev],
                                              ["#1f77b4", "#9467bd", "#d62728"])):
    ax.plot(history_rev[:, j], color=colour, label=label)
    ax.axhline(true, color=colour, ls=":", lw=1, label=f"true {label}")
ax.set_xlabel("epoch")
ax.set_ylabel("rate constant / s$^{-1}$")
ax.legend(fontsize=8)
fig.tight_layout()
t4pPC.save_fig('FiguresCreatedInNotebooks/PINN_reversible_step.png', dpi=300)
plt.show()

t4pPC.centerTitle("Same data, classical fit: ODE solver + least squares")
def gap_to_data_rev(log_k):
    k1, km1, k2 = np.exp(log_k)
    sol = solve_ivp(lambda t, c: [-k1 * c[0] + km1 * c[1],
                                  k1 * c[0] - km1 * c[1] - k2 * c[1],
                                  k2 * c[1]],
                    (0, t_max), [a0, 0.0, 0.0], t_eval=t_obs_rev, rtol=1e-10, atol=1e-12)
    return (sol.y.T - c_obs_rev).ravel()

fit = least_squares(gap_to_data_rev, x0=np.log([0.5, 0.5, 0.5]))
k_fit = np.exp(fit.x)
# covariance of the fitted parameters (here, of the logarithms of the rate constants)
dof = fit.fun.size - fit.x.size
cov = np.linalg.inv(fit.jac.T @ fit.jac) * (fit.fun ** 2).sum() / dof
k_err = k_fit * np.sqrt(np.diag(cov))    # error on k from the error on ln k
corr = cov[0, 1] / np.sqrt(cov[0, 0] * cov[1, 1])

for name, val, err, true in zip(["k1", "k-1", "k2"], k_fit, k_err,
                                [k1_rev, km1_rev, k2_rev]):
    print(f"{name:4s} = {val:.3f} ± {err:.3f}   (true value {true})")
print(f"\ncorrelation between k1 and k-1: {corr:+.2f}")
