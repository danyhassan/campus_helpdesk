"""Estimate backup storage and ideal transfer time for lab files."""
import math

def read_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
        except ValueError:
            pass
        print("Enter a whole number greater than zero.")

def read_positive_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            if math.isfinite(value) and value > 0:
                return value
        except ValueError:
            pass
        print("Enter a number greater than zero.")

def main():
    count = read_positive_int("Number of files: ")
    sizes = [read_positive_float(f"Size of file {i} (MB): ") for i in range(1, count + 1)]
    available_gb = read_positive_float("Available storage (GB): ")
    speed_mbps = read_positive_float("Transfer speed (Mbps): ")
    copies = read_positive_int("Number of backup copies (feature): ")
    total_mb = sum(sizes) * copies
    total_gb = total_mb / 1024
    seconds = (total_mb * 8) / speed_mbps
    print(f"One copy: {sum(sizes):.2f} MB; total for {copies} copies: {total_mb:.2f} MB ({total_gb:.3f} GB)")
    if total_gb <= available_gb:
        print(f"Storage result: FITS; remaining: {available_gb-total_gb:.3f} GB")
        if available_gb - total_gb < available_gb * 0.10:
            print("Low-space warning: less than 10% of available storage remains.")
    else:
        print(f"Storage result: DOES NOT FIT; shortfall: {total_gb-available_gb:.3f} GB")
    print(f"Estimated transfer time: {seconds:.1f} seconds ({seconds/60:.2f} minutes)")
    print(f"Estimated transfer time: {seconds:.1f} seconds ({seconds/60:.2f} minutes)")
    if seconds >= 3600:
        print("Long transfer warning: estimate is at least one hour.")

if __name__ == "__main__":
    main()

