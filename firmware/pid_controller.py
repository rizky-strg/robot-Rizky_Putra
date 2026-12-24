"""Pengendali PID kecepatan motor DC untuk robot differential drive."""

from dataclasses import dataclass


@dataclass
class PIDController:
    """Pengendali PID diskrit dengan pembatasan aktuator dan anti-windup clamping."""

    kp: float
    ki: float
    kd: float
    out_min: float = -12.0
    out_max: float = 12.0
    anti_windup: bool = True
    integral: float = 0.0
    prev_error: float = 0.0

    def reset(self) -> None:
        """Setel ulang suku integral dan error sebelumnya ke nol."""
        self.integral = 0.0
        self.prev_error = 0.0

    def update(self, setpoint: float, measured: float, dt: float) -> float:
        """Hitung sinyal kendali untuk satu langkah waktu dt (detik)."""
        if dt <= 0.0:
            raise ValueError("dt harus bernilai positif (> 0)")

        error = setpoint - measured
        self.integral += error * dt
        derivative = (error - self.prev_error) / dt
        self.prev_error = error

        out = self.kp * error + self.ki * self.integral + self.kd * derivative

        # Anti-windup (clamping): hentikan integrasi saat keluaran tersaturasi
        if out > self.out_max:
            out = self.out_max
            if self.anti_windup and error > 0.0:
                self.integral -= error * dt
        elif out < self.out_min:
            out = self.out_min
            if self.anti_windup and error < 0.0:
                self.integral -= error * dt
        return out
