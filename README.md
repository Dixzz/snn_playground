# Leaky Integrate-and-Fire (LIF) Neuron Simulation

A Python implementation of a **Leaky Integrate-and-Fire (LIF) spiking neuron** using forward Euler integration.

This project explores neuronal membrane dynamics, threshold firing, refractory periods, step responses, firing-rate behavior, and numerical convergence.

## Model & Intuition

The membrane potential V(t) evolves according to:

```text
tau_m * dV/dt = -(V - V_rest) + R*I(t)
```

When the membrane potential reaches the firing threshold, the neuron emits a spike and resets its membrane potential:

```text
V >= V_th  =>  V = V_reset
```

Optionally, the neuron enters a refractory period of duration `t_ref`, during which the membrane potential remains at the reset potential.

### Leaky Bucket Analogy

- **Input current:** Water flowing into the bucket.
- **Leak term:** Water draining out.
- **Membrane time constant:** Determines how quickly the membrane responds.
- **Threshold:** The water level at which a spike occurs.
- **Reset:** The bucket is emptied after a spike.
- **Refractory period:** A short pause before another spike can occur.

### Rheobase

The rheobase is the minimum constant input required to reach the firing threshold at steady state.

```text
(RI)_rh = V_th - V_rest
```

For the default parameters:

- Resting potential: `V_rest = -65 mV`
- Threshold potential: `V_th = -50 mV`

Therefore:

```text
(RI)_rh = 15 mV
```

## Default Parameters

| Parameter | Description | Typical Value |
|---|---|---|
| `tau_m` | Membrane time constant | 15 ms |
| `V_rest` | Resting membrane potential | -65 mV |
| `V_reset` | Post-spike reset potential | -65 mV |
| `V_th` | Firing threshold | -50 mV |
| `RI` | Effective input drive | Variable |
| `t_ref` | Refractory period | 2–5 ms |
| `dt` | Forward Euler integration step | 0.1 ms |

## Experiments & Verification

### 1. Constant Input

Apply a constant above-rheobase input (`RI > 15 mV`).

Observe:
- Initial membrane charging.
- Threshold crossings.
- Spike generation and resets.
- Refractory periods.
- Regular spike trains.

### 2. Subthreshold Input

Apply a constant input below rheobase (`RI < 15 mV`).

Verify that the membrane potential approaches its steady-state value without generating spikes.

### 3. Firing Rate vs. Input (f-I Curve)

Sweep the input current across a range of values.

Calculate firing frequency:

```text
f = number_of_spikes / simulation_duration_seconds
```

The firing rate is expressed in Hz.

The resulting f-I curve illustrates how neuronal firing frequency depends on input strength.

### 4. Refractory Period Effect

Compare firing-rate curves for:

- `t_ref = 0 ms`
- `t_ref > 0 ms`

A nonzero refractory period limits the maximum firing frequency:

```text
f_max = 1000 / t_ref
```

Here, `t_ref` is expressed in milliseconds and the firing rate is in Hz.

### 5. Step Input

Apply an input current during a defined time window.

Observe:
- Membrane charging.
- Spike generation during stimulation.
- Passive exponential decay toward the resting potential after the input is removed.

### 6. Numerical Verification

**Analytical inter-spike interval**

For a constant input above rheobase, the steady-state membrane potential is:

```text
V_inf = V_rest + RI
```

The analytical inter-spike interval is:

```text
T_ISI = -tau_m * ln((V_inf - V_th) / (V_inf - V_reset)) + t_ref
```

Compare analytical and simulated inter-spike intervals.

**Step-size refinement**

Repeat simulations with:

- `dt`
- `dt / 2`

Verify that spike times converge as the integration step decreases.

## Installation & Setup (NixOS)

This project uses Nix, Python 3.12, and `uv` for environment management.

### Requirements

- Nix package manager
- Python 3.12 (provided through Nix)
- `uv` (provided through Nix)

### Start the environment

```bash
nix-shell
```

The `shell.nix` configuration automatically:

1. Creates a `.venv` virtual environment if necessary.
2. Activates the virtual environment.
3. Installs dependencies from `req.txt`.

### Dependencies

- NumPy
- Matplotlib
- JupyterLab (optional)
- IPython kernel (optional)

### Run the simulation

```bash
python main.py
```

## Project Structure

```text
lif-neuron/
├── shell.nix
├── req.txt
├── README.md
├── main.py
├── src/
│   ├── __init__.py
│   ├── lif_model.py
│   └── experiments.py
├── plots/
│   ├── constant_input.png
│   ├── subthreshold.png
│   ├── fi_curve.png
│   └── step_input.png
└── .gitignore
```

## Simulation Results

### Membrane Potential

![LIF Membrane Potential](neuron_plot.png)


## Learning Objectives

- Understand neuronal membrane dynamics.
- Implement numerical integration using forward Euler.
- Explore spike generation and refractory behavior.
- Analyze firing-rate responses.
- Compare numerical simulations against analytical solutions.
- Investigate numerical accuracy and convergence.

## Technologies

- Python 3.12
- NumPy
- Matplotlib
- NixOS
- uv
