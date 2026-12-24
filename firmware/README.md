# Firmware Layer (Pengendali PID Python)

Implementasi low-level pengendali kecepatan PID motor DC beserta simulasi sistem orde-1 dan unit test.

- `pid_controller.py`: Kelas `PIDController` dengan pembatasan keluaran PWM (dan *anti-windup clamping* pada `feature/anti-windup`).
- `motor_params.py`: Konstanta gain PID (`Kp`, `Ki`, `Kd`) dan model motor DC orde-1.
- `sim_motor.py`: Simulasi respon *step* 2 detik pada frekuensi kendali 1 kHz.
- `tests/test_pid.py`: Pengujian unit menggunakan `pytest`.
