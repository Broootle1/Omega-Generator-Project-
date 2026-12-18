# Omega Generator Project | OCLEM 0.14
Brittick Davis • December 2026 • Proposed experiment, simulations only.
CC0 1.0 for original code and text https://creativecommons.org/publicdomain/zero/1.0/
Project https://github.com/Broootle1/Omega-Generator-Project-

Read Omega_Bench_Brief.pdf first. Open Omega_Lab.html locally in a browser. No server or account needed. The chart always spans 15 to 27 Hz. The readout follows the entered frequency.

## Reproduce
From this directory run python screen.py with Python 3 and NumPy to replace the two result tables. Run node verify.cjs to compare the browser math to all 964 Python sweep rows. Run python test_bench.py to test the analyzer with synthetic data. No measured data are supplied.

v0.13 reproduction: original run.py regenerated a byte-identical uncertainty.csv here. Its disabled piezo had zero coupling. v0.14 retains open-circuit stiffness. Zero resistance in files is a sentinel for disconnected, never a short. Coil only means piezo open and vice versa.
Peak velocity = ma / [b + j(wm-k/w) + theta²/Y + g²/Z]. b=sqrt(km)/Q, Y=1/Rp+jwC, Z=145+Re+jwL. The effective drive sign defines the phase reference. P = peak voltage squared / (2R). Parameters in SI: m .092, k 1586, C 52.1 nF, theta .00073 N/V, g 13.158 N/A, L 31.6 mH. Nominal peak acceleration 1 m/s². Single linear mode. No dielectric, core, contact, switching or parasitic losses beyond the specified viscous and winding terms. No travel clipping. Modal input is not total shaker input.
Source: Sosna, Hadas & Gaska https://zenodo.org/records/10794063 CC BY 4.0. Adapted through the existing OCLEM 0.13 nominal parameters. No MATLAB code included. Check piezo aggregation, damping and load conventions with authors before replication. Prior coupling work https://doi.org/10.1088/0964-1726/23/6/065016 and https://pmc.ncbi.nlm.nih.gov/articles/PMC6189814/
Choose one fixed pair by mean power on 10,000 synthetic draws (seed 14). Score on 10,000 fresh draws (1401). 180 pairs and 28 single-load options. Same draws within each comparison. The distributions in the brief are design assumptions. Held-out scenarios test numerical selection under those assumptions only. Sweep curves use nominal parameters. No claim of global optimum.

## Build the passive load fixture first
Borrow an existing hybrid rig. Two isolated terminal pairs, two insulated resistor holders, measured 1% resistors (150 k, 430, 390, 140 k and 1.2 k ohms), two differential probes, base accelerometer, travel sensor, calibrated simultaneous recorder and a controlled vibration source. Use decade boxes for pilot tuning. Check voltage and power ratings against measured maxima. Never tie the output returns together through common scope grounds.
With excitation off and voltage verified discharged, connect P+ and P- to opposite ends of Rp, and E+ and E- to opposite ends of Re. Measure directly across each resistor. Verify resistance with the transducers disconnected. Change loads only with drive off. For open branches remove the resistor. Measure probe capacitance and resistance or disconnect that probe. Secure moving parts and follow the host rig's operating limits. Do not infer a safe amplitude from the model.
Before the run, check the channels with a known sine and a zero-drive recording. At 1 Vrms across 150 kOhm the calculation should return 6.667 microwatts. Record calibration IDs and raw traces. Distinguish drive peak from RMS. No lab equipment is assumed owned.

## Confirmation
Use a copy of bench.csv. Pilot first, freeze measured resistances, replace nominal values throughout. Keep the independent reference pair. The 340 windows cover four modes, 17 frequencies and five blocks. Use the same safe acceleration target throughout. Each row needs true RMS voltage in V, measured acceleration peak and peak relative travel in mm. Enter 0 V as placeholder for disconnected channels only. Note raw trace IDs. Reject clipped or unstable runs, preserve rejected data and document repeats. The template assumes the specified band. Adapt bench.py and regenerate with python bench.py > new.csv if a different rig needs another band.
Run python bench.py completed.csv. The primary contrast is both minus coil. The t interval assumes independent approximately normal block differences. It excludes instrument errors and systematic bias. For each branch combine independent relative standard uncertainties as sqrt((2uV/V)^2+(uR/R)^2); propagate shared calibration covariance separately. Check acceleration mismatch sensitivity by repeating at the measured extremes. Require a positive lower bound after uncertainty before advancing. Report other comparisons descriptively.

## Next decisions
Tier 1: validate the passive baseline. Tier 2: compare a measured lossy shunt or switched circuit against the best passive pair and measure net DC output. Tier 3: independent replication with full input work, energy storage and calibrated losses. Defer vacuum, custom crystals, acoustic feedback and custom electronics until a measured need is established. 432 Hz lies outside this mode's validated scope. The model cannot establish self-sustaining operation.
