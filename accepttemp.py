import sys

temp_c = 25.0

if len(sys.argv) > 1:
    try:
        temp_c = float(sys.argv[1])
    except ValueError:
        print("Invalid input! Using default temperature (25°C).")

if temp_c < 15:
    status = "Cold"
elif 15 <= temp_c <= 30:
    status = "Normal"
else:
    status = "Hot"

print(f"Temperature: {temp_c:.2f}°C -> {status}")
