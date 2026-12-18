# Omega Generator Project

**Can a vibration harvester deliver more useful energy by changing its electrical load as the vibration changes?**

Brittick Davis · Open hardware research · CC0 1.0 · OCLEM 0.15

[Run the model](#run-the-model) · [Bench brief](docs/Omega_Bench_Brief.pdf) · [Research plan](docs/RESEARCH.md) · [Contribute](CONTRIBUTING.md)

Omega couples a piezoelectric element and a magnet-coil generator to a vibrating structure. Both draw energy from the same motion. Drawing more current changes that motion, so adding two separately measured peaks can give the wrong answer.

**Status** · Simulation and proposed experiments. No validated Omega prototype or claim of self-sustaining power. The present model covers passive AC loads. Feedback, storage and pulsed operation remain research questions.

![Mean simulated AC output for a coil load, a fixed hybrid and frequency-selected loads](assets/comparison.svg)

| Held-out comparison | Mean AC output | What changed |
| --- | ---: | --- |
| Coil loaded, piezo open | 855.2 µW | 390 Ω coil load |
| Both loaded, fixed | 929.8 µW | 150 kΩ piezo and 430 Ω coil |
| Both loaded, frequency-selected | 957.4 µW | Same piezo load, eight coil-load settings by frequency band, with repeats |

The last row adds **27.6 µW** over the fixed hybrid. That margin is small enough to disappear in the electronics. The first experiment should compare manual load changes against a fixed resistor before adding a powered controller.

## Run the model

Download the repository and open [Omega_Lab.html](lab/Omega_Lab.html) locally for the interactive fixed-load model. To reproduce the tables, start from the repository root with Python 3.10+ and NumPy. Use a virtual environment if desired.

```sh
python -m pip install -r requirements.txt
cd lab
python screen.py
python adaptive.py
python test_bench.py
```

Optional with Node.js 18+ · Run `node verify.cjs` in the lab directory to check the browser calculations against 964 frequency-response rows.

- [Fixed-load results](lab/results.csv) and [frequency policy](lab/policy.csv) are simulated.
- [Bench sheet](lab/bench.csv) contains a randomized plan with blank measurement fields.
- [Lab instructions](lab/README.md) explain the model and how to analyze measurements. Copy the sheet before entering data.
- [Methods and limitations](docs/RESEARCH.md) explain where the example values come from.

## Help test Omega

The highest priority is a shared-structure rig with independently accessible piezo and coil terminals. We welcome published datasets, corrections to the model and reproducible negative results. Open a GitHub issue describing the hardware and which quantities were measured simultaneously.

This work began in May 2025. The original vision is an affordable, repairable platform for independent builders and labs. [Earlier public materials](https://archive.org/details/omega-generator) are historical design notes. Treat earlier build documents as concepts pending engineering review.

Original code and documentation are dedicated under [CC0 1.0](LICENSE). External research and datasets retain their own terms.
