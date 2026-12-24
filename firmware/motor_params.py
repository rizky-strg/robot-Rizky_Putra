"""Konstanta parameter PID dan model motor DC orde-1."""

# Penguatan PID kecepatan motor DC
PID_KP = 0.80
PID_KI = 2.00
PID_KD = 0.00

# Batas tegangan PWM ekuivalen (volt)
PWM_MAX = 12.0
PWM_MIN = -12.0

# Parameter plant motor DC orde-1
MOTOR_GAIN = 10.0  # (rad/s) per volt
MOTOR_TAU = 0.25   # konstanta waktu (detik)
DT = 0.001         # periode kendali 1 kHz
