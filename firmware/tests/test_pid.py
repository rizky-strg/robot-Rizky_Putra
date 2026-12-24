"""Unit test pengendali PID dan simulasi motor DC."""

import pytest

from firmware.pid_controller import PIDController
from firmware.sim_motor import run_step_simulation


def test_proportional_output_and_saturation():
    pid = PIDController(kp=2.0, ki=0.0, kd=0.0, out_min=-12.0, out_max=12.0)
    assert pid.update(setpoint=10.0, measured=0.0, dt=0.01) == pytest.approx(12.0)
    assert pid.update(setpoint=0.0, measured=10.0, dt=0.01) == pytest.approx(-12.0)


def test_step_response_reaches_setpoint():
    omega_final, _ = run_step_simulation(setpoint=100.0, steps=2000)
    assert omega_final == pytest.approx(100.0, abs=2.0)


def test_reset_clears_internal_state():
    pid = PIDController(kp=1.0, ki=1.0, kd=0.0, out_min=-12.0, out_max=12.0)
    pid.update(setpoint=5.0, measured=0.0, dt=0.01)
    assert pid.integral != 0.0
    pid.reset()
    assert pid.integral == 0.0
    assert pid.prev_error == 0.0


def test_anti_windup_prevents_integral_accumulation_when_saturated():
    pid_clamped = PIDController(kp=2.0, ki=5.0, kd=0.0, out_min=-12.0, out_max=12.0, anti_windup=True)
    pid_unclamped = PIDController(
        kp=2.0, ki=5.0, kd=0.0, out_min=-12.0, out_max=12.0, anti_windup=False
    )
    for _ in range(50):
        pid_clamped.update(setpoint=100.0, measured=0.0, dt=0.01)
        pid_unclamped.update(setpoint=100.0, measured=0.0, dt=0.01)

    assert pid_clamped.integral < pid_unclamped.integral
    assert pid_clamped.integral == pytest.approx(0.0)


def test_anti_windup_reduces_step_overshoot():
    omega_final, overshoot_pct = run_step_simulation(setpoint=100.0, steps=2000)
    assert omega_final == pytest.approx(100.0, abs=1.0)
    assert overshoot_pct <= 1.0
