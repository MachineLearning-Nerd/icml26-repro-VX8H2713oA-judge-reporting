# Claim 5 method

The formal HF job ran two independent 10,000-replication experiments at each
of the 21 paper theta values. Each replication:

1. draws true test labels, then noisy judge labels;
2. draws an independent `100/100` equal calibration;
3. computes the clipped Equation 5 plug-in point estimate and adjusted
   Equation 6 CI, including the Equation 8 center shift;
4. draws ten pilot examples per true label;
5. applies Algorithm 1's add-one/add-two pilot smoothing, paper allocation
   ratio, nearest-integer rounding, and pilot clamp;
6. draws the remaining calibration examples and computes the adaptive CI;
7. reverses the adaptive `m0,m1` allocation for a negative control.

Equal, adaptive, and control strategies share the test-set draw, enabling
paired length differences. They use independent calibration draws, matching
the authors' public simulation. Every theta reports a standard error and 95%
normal Monte Carlo interval for the paired difference.

The independent checker does not call the simulator. It reads the frozen HF
JSON, validates the full parameter lattice, pools the two seeds using their
reported independent standard errors, recomputes all headline extrema, and
checks all 42 control intervals.
