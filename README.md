# PhysiRand Experiment

**Version:** 1.0.0  
**Status:** Initial Experimental Version  
**Language:** Python

## About the Project

This is the very first version of a personal experimental project.

I started this project simply because I wanted to experiment with pseudorandom number generation and explore whether environmental measurements could influence the generated numbers.

The initial implementation uses microphone noise, CPU temperature, and a timestamp to construct a seed for Python's pseudorandom number generator.

This is an experiment, not a finished product. There is still a lot to explore, improve, and test.

## Current Variables

- **Microphone RMS:** Measures the amplitude of recorded microphone audio.
- **CPU Temperature:** Collects CPU temperature when available through LibreHardwareMonitor.
- **Timestamp:** Provides a changing initial seed.

## How It Works

1. Collect microphone audio.
2. Calculate its RMS value.
3. Retrieve CPU temperature.
4. Combine the measurements with the initial seed using a mathematical formula.
5. Hash the resulting data with SHA-256.
6. Use the resulting value to initialize Python's random number generator.
7. Generate a number and record the measurements in a CSV file.

## Future Plans

I intend to experiment with adding more environmental variables and investigate how they affect the unpredictability of the generated numbers.

Future possibilities include:
- Additional hardware measurements.
- Different environmental signals.
- More sophisticated entropy collection.
- Statistical testing and comparisons between different versions.

The long-term objective is to explore how multiple sources of physical measurements can contribute to a more unpredictable random-number generation process.

## Technologies

- Python
- NumPy
- SoundDevice
- WMI
- SHA-256
- Python Random

## Important Disclaimer

This project is experimental and educational.

It is not a cryptographically secure random-number generator. Adding more variables does not automatically make a generator harder to crack. The quality, independence, unpredictability, and proper handling of entropy sources all matter.

## Version History

### 1.0.0 — Initial Experiment
- First implementation.
- Microphone RMS measurement.
- CPU temperature collection.
- Timestamp-based initial seed.
- Mathematical seed transformation.
- SHA-256 hashing.
- CSV experiment logging.