# Solution: residual of dy/dt = -2y, second and third derivatives, with GradientTape
import tensorflow as tf

t = tf.constant([0.0, 0.5, 1.0, 2.0])

t4pPC.centerTitle("1. first derivative and residual of the differential equation")
with tf.GradientTape() as tape:
    tape.watch(t)                      # t is a constant: it must be watched
    y = tf.exp(-2.0 * t)
dy_dt = tape.gradient(y, t)            # valid here: each y_i depends on t_i only
residual = dy_dt + 2.0 * y             # zero if y obeys dy/dt = -2y

print("t           :", t.numpy())
print("dy/dt       :", dy_dt.numpy())
print("exact -2y   :", (-2.0 * y).numpy())
print("residual    :", residual.numpy())

t4pPC.centerTitle("2. second derivative: two nested tapes, as in the training function of the PINN")
with tf.GradientTape() as outer:
    outer.watch(t)
    with tf.GradientTape() as inner:
        inner.watch(t)
        y = tf.exp(-2.0 * t)
    dy_dt = inner.gradient(y, t)       # computed INSIDE the outer block, so it is recorded
d2y_dt2 = outer.gradient(dy_dt, t)

print("d2y/dt2     :", d2y_dt2.numpy())
print("exact 4y    :", (4.0 * y).numpy())

t4pPC.centerTitle("3. third derivative: three nested tapes")
with tf.GradientTape() as tape3:
    tape3.watch(t)
    with tf.GradientTape() as tape2:
        tape2.watch(t)
        with tf.GradientTape() as tape1:
            tape1.watch(t)
            y = tf.exp(-2.0 * t)
        dy_dt = tape1.gradient(y, t)      # inside tape2 and tape3: recorded by both
    d2y_dt2 = tape2.gradient(dy_dt, t)    # inside tape3: recorded by it
d3y_dt3 = tape3.gradient(d2y_dt2, t)

print("d3y/dt3     :", d3y_dt3.numpy())
print("exact -8y   :", (-8.0 * y).numpy())
