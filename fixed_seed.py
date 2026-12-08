import time
import math
import hashlib
import random
import csv
import os

import numpy as np
import sounddevice as sd

# Experiment settings
ATTEMPTS = 10
INITIAL_SEED = 123456789
DURATION = 3
SAMPLE_RATE = 44100
CSV_FILE = "fixed_seed_results.csv"


def collect_microphone():
    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="float32"
    )
    sd.wait()

    audio = np.asarray(audio, dtype=np.float32)
    mic_rms = float(np.sqrt(np.mean(audio ** 2)))

    return audio, mic_rms


def get_cpu_temperature():
    try:
        import wmi

        computer = wmi.WMI(
            namespace="root\\LibreHardwareMonitor"
        )

        sensors = computer.Sensor(SensorType="Temperature")

        cpu_sensors = [
            sensor for sensor in sensors
            if "CPU" in sensor.Name.upper()
            and sensor.Value is not None
        ]

        if cpu_sensors:
            return float(cpu_sensors[0].Value)

    except Exception:
        pass

    return None


def generate_number(attempt):
    print(f"\n========== ATTEMPT {attempt} ==========")

    print("Collecting microphone noise...")
    audio, mic_rms = collect_microphone()

    print("Collecting CPU temperature...")
    temperature = get_cpu_temperature()

    print("Microphone RMS:", mic_rms)
    print("CPU Temperature:", temperature)

    # Fixed initial seed
    seed = INITIAL_SEED

    # Placeholder if temperature is unavailable
    thermal_value = (
        temperature if temperature is not None else 1.0
    )

    # Your mathematical formula
    new_seed = (
        seed * thermal_value
    ) / (
        1 + math.sqrt(mic_rms * 1_000_000_000)
    )

    # Combine measurements and hash them
    seed_material = (
        str(seed).encode()
        + str(temperature).encode()
        + str(mic_rms).encode()
        + str(new_seed).encode()
        + audio.tobytes()
    )

    digest = hashlib.sha256(seed_material).digest()
    final_seed = int.from_bytes(digest, "big")

    # Generate exactly one number
    rng = random.Random(final_seed)
    result = rng.randint(1, 1_000_000)

    print("Fixed Seed:", seed)
    print("New Seed:", new_seed)
    print("Result:", result)

    return [
        attempt,
        seed,
        mic_rms,
        temperature if temperature is not None else "Unavailable",
        result
    ]


def save_results(rows):
    file_exists = os.path.isfile(CSV_FILE)

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(CSV_FILE) == 0:
            writer.writerow([
                "attempt",
                "Seed",
                "Microphone RMS",
                "CPU Temperature",
                "Results"
            ])

        writer.writerows(rows)

    print("\nResults saved to:", CSV_FILE)


def main():
    results = []

    for attempt in range(1, ATTEMPTS + 1):
        row = generate_number(attempt)
        results.append(row)

    save_results(results)

    print("\nExperiment completed!")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("\nERROR:", error)
