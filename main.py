import matplotlib.pyplot as plt
import numpy as np
from matplotlib import pyplot

# Parameters
tau_m = 15.0  # membrane time constant (ms)
V_rest = -65.0  # resting potential (mV)
V_reset = -65.0  # reset potential (mV)
V_th = -50.0  # spike threshold (mV)
V_spike = 20.0  # visual spike peak for plotting (mV)
t_ref = 3.0  # refractory period (ms); set to 0.0 to disable
RI_const = 25.0  # constant input R * I (mV); rheobase is 15.0 mV

dt = 0.1  # time step (ms)
T = 200.0  # total simulation time (ms)
t = np.arange(0.0, T + dt, dt)
n_steps = len(t)

# Constant input array
I_in = np.full(n_steps, RI_const)

# State arrays & tracking
V = np.zeros(n_steps)
V_plot = np.zeros(n_steps)
V[0] = V_rest
V_plot[0] = V_rest

refrac_left = 0.0
spike_times = []

# Forward Euler simulation
for i in range(n_steps - 1):
    if refrac_left > 0.0:
        V[i + 1] = V_reset
        V_plot[i + 1] = V_reset
        refrac_left = max(0.0, refrac_left - dt)
    else:
        dV_dt = (-(V[i] - V_rest) + I_in[i]) / tau_m
        v_next = V[i] + dV_dt * dt

        if v_next >= V_th:
            spike_times.append(t[i + 1])
            V_plot[i + 1] = V_spike  # visible spike marker in plot
            V[i + 1] = V_reset  # actual state resets to V_reset
            refrac_left = t_ref
        else:
            V[i + 1] = v_next
            V_plot[i + 1] = v_next

# Analytical inter-spike interval check (for RI > V_th - V_rest)
V_inf = V_rest + RI_const
t_charge = -tau_m * np.log((V_inf - V_th) / (V_inf - V_reset))
T_isi_analytical = t_charge + t_ref

if len(spike_times) > 1:
    isi_sim = np.mean(np.diff(spike_times))
    print(f"Spikes emitted: {len(spike_times)}")
    print(f"Simulated mean ISI:  {isi_sim:.3f} ms")
    print(f"Analytical ISI:      {T_isi_analytical:.3f} ms")

# Plot V(t)
plt.figure(figsize=(10, 4.5))
plt.plot(t, V_plot, label="Membrane potential V(t)", linewidth=1.6)
plt.axhline(
    V_th, color="red", linestyle="--", linewidth=1.0, label="Threshold V_th (-50 mV)"
)
plt.axhline(
    V_rest, color="gray", linestyle=":", linewidth=1.0, label="Rest / Reset (-65 mV)"
)

if spike_times:
    plt.scatter(
        spike_times,
        [V_spike] * len(spike_times),
        color="red",
        s=25,
        zorder=5,
        label="Spike times",
    )

plt.title(
    f"LIF Neuron — Constant Input (R·I = {RI_const} mV, τ_m = {tau_m} ms, t_ref = {t_ref} ms)"
)
plt.xlabel("Time (ms)")
plt.ylabel("Membrane Potential V (mV)")
plt.legend(loc="upper right")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("neuron_plot.png", dpi=150, bbox_inches="tight")

plt.show()
