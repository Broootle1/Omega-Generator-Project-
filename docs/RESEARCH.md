# From a passive baseline to adaptive harvesting

## OCLEM 0.15 experiment

The 0.14 linear model assumes prescribed peak base acceleration of 1 m/s². Its piezo branch stays mechanically coupled when electrically open. The same single-mode assumptions, 19 to 23 Hz uniform drive distribution, independent parameter variations and seeds are reused here. See the [lab notes](../lab/README.md). The source device's element count and electrical scaling still need confirmation.

Fix the piezo load at 150 kΩ. For each half-hertz band select the coil load with greatest mean predicted AC output on 10,000 total training draws. Candidates include open circuit and 18 resistors from 100 to 2,200 Ω. Apply that frozen table to 10,000 other draws. The fixed control chooses once across the whole training band. The final mean weights each draw equally. Zero in a load field means open circuit.

These are independent steady states. Frequency is assumed known exactly. There is no simulated time sequence, dynamic switching, rectifier, measurement noise or transition loss. The held-out draws were also used for 0.14 reporting. A new physical test is essential. The best choice with perfect knowledge of each draw averages 980.2 µW within this candidate set. That is a model bound with unavailable information.

## Bench sequence

1. Check the transducer wiring and instrument loading. Fit the measured resonance and damping at low drive. Reject any unsafe travel and report exclusions. Do not copy the illustrative band onto a different rig.
2. Follow the [baseline protocol](Omega_Bench_Brief.pdf). Compare optimized single branches and the fixed hybrid first. Record excitation, travel, both load voltages, measured resistance and uncertainty.
3. For the extension, learn a band table from a separate pilot and freeze it. Randomize fixed versus manually selected loads within each frequency. Change resistors with excitation off. Use an independent confirmation sweep and repeat blocks. The supplied baseline CSV does not include this extra arm.
4. If there is a repeatable margin, measure net DC output with automatic switching. Compare equal intervals and matched starting and ending storage. Count controller supply, sensor draw, leakage and switching loss exactly once. For external work measure synchronized force and velocity. Equal acceleration alone does not imply equal input energy.
5. For pulses, integrate load voltage times current. Track capacitor energy change as C(V_end² - V_start²)/2 for constant C. Use both pulse energy and average power. A temporary discharge can inflate apparent output.

## Longer-term architecture

| Stage | Question | Evidence needed |
| --- | --- | --- |
| Seed | Can a low-cost replaceable piezo cartridge and coil outperform either loaded alone? | Calibrated AC sweeps and a reusable fixture |
| Lab | When should the controller select piezo, coil, hybrid, retention, recovery, tuning or pulse delivery? | Paired net DC energy after all overhead |
| Replication | Will an independent lab reproduce the result? | Frozen protocol, raw signals, uncertainty and null tests |

Evaluate quartz, PZT, GaPO4, langasite and PMN-PT only with measured material and geometry data. Compare magnet geometry, plucking, arrays, optional tapped toroids and parallel capacitors one factor at a time. Distinguish moving-magnet generation from passive magnetic bias. Compare 432 Hz and historical 528 Hz only where the test fixture supports them. Measure the natural modes first.

For the acoustic path, break the loop. Measure drive power, mechanical response and recovered power before feeding any energy back. Test drive removal and storage isolation. Vacuum changes damping and removes the airborne sound path. Separate those experiments. No passive loop is expected to replace dissipated energy indefinitely.

## Research lineage

- [Sosna, Hadaš and Gaska](https://zenodo.org/records/10794063) provided the source dataset for nominal parameters inherited from OCLEM 0.13. CC BY 4.0. This implementation simplifies the apparatus and omits the original MATLAB code.
- [Chen et al., Sensors](https://doi.org/10.3390/s26092757) examine shared magnetic excitation at low frequencies. The question for comparison is simultaneous branch loading.
- [Augustine and Sundaram](https://zenodo.org/records/20765460) list a vibration harvesting workbook. Verify the device and operating points before using it for any benchmark.
- [Prior hybrid coupling analysis](https://doi.org/10.1088/0964-1726/23/6/065016) motivates the open-branch control.

No outside dataset is presented here as an Omega measurement. No collaboration or endorsement is implied.
