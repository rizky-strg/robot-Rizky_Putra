# Arsitektur Monorepo `robot-Rizky_Putra`

Repositori ini menerapkan prinsip **Everything as Code** dengan menyatukan seluruh lapisan pengembangan sistem robot ke dalam satu pohon versi:

1. **Hardware (`hardware/`):** Bill of Materials (`bom.csv`) dan dokumentasi skematik.
2. **Low-Level Firmware (`firmware/`):** Pengendali PID kecepatan motor DC dalam bahasa Python (`pid_controller.py`), simulasi sistem orde-1 (`sim_motor.py`), dan unit test terisolasi (`tests/test_pid.py`).
3. **Mid & High-Level ROS 2 (`ros2_ws/src/`):** Paket terstruktur untuk `robot_description`, `robot_control`, `robot_navigation`, dan `robot_perception`.
4. **Reproducible Environment (`docker/`):** `Dockerfile` berbasis `ros:jazzy-ros-base`.
5. **CI/CD Pipeline (`.github/workflows/ci.yml`):** Pemeriksaan kualitas kode (`ruff`) dan pengujian unit otomatis (`pytest`).
