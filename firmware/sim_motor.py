"""Simulasi motor DC orde-1 yang dikendalikan oleh PID kecepatan."""

from firmware.motor_params import (
    DT,
    MOTOR_GAIN,
    MOTOR_TAU,
    PID_KD,
    PID_KI,
    PID_KP,
    PWM_MAX,
    PWM_MIN,
)
from firmware.pid_controller import PIDController


def run_step_simulation(setpoint: float = 100.0, steps: int = 2000) -> tuple[float, float]:
    """Simulasikan respon step motor DC orde-1 dan kembalikan (omega_akhir, overshoot_persen)."""
    pid = PIDController(kp=PID_KP, ki=PID_KI, kd=PID_KD, out_min=PWM_MIN, out_max=PWM_MAX)
    omega = 0.0
    peak = 0.0

    print("  t(s)   omega(rad/s)   u(V)")
    for k in range(steps + 1):
        u = pid.update(setpoint=setpoint, measured=omega, dt=DT)
        omega += DT * (MOTOR_GAIN * u - omega) / MOTOR_TAU
        peak = max(peak, omega)
        if k % 250 == 0:
            print(f"{k * DT:6.2f}   {omega:12.2f}   {u:6.2f}")

    overshoot_pct = ((peak - setpoint) / setpoint) * 100.0
    print(f"Overshoot: {overshoot_pct:.1f} %")
    return omega, overshoot_pct


if __name__ == "__main__":
    run_step_simulation()
