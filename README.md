# `robot-Rizky_Putra` — Monorepo Sistem Robot

Repositori monorepo untuk **Tugas Praktikum Pendahuluan (Week 8 — Version Control System)** mata kuliah *Arsitektur Sistem Robot Cerdas / Version Control dan DevOps untuk Robotika*, Politeknik Negeri Batam.

- **Pemilik:** Rizky Putra Ramadhan (`4222411010` • GitHub: [`rizky-strg`](https://github.com/rizky-strg))
- **Reviewer Kolaborator:** [`trxxyxxrt-arch`](https://github.com/trxxyxxrt-arch)

---

## Struktur Monorepo

Mengikuti arsitektur monorepo terpadu untuk seluruh lapisan sistem robot (*Hardware → Low-Level Firmware → Mid/High-Level ROS 2 → Docker & CI/CD*):

```text
robot-Rizky_Putra/
├── hardware/                     # Skematik, Bill of Materials (BOM), & acuan CAD
├── firmware/                     # Pengendali PID Python, simulasi motor DC, & unit test
│   ├── pid_controller.py
│   ├── motor_params.py
│   ├── sim_motor.py
│   └── tests/test_pid.py
├── ros2_ws/src/                  # Paket ROS 2 (description, control, navigation, perception)
│   ├── robot_description/
│   ├── robot_control/
│   ├── robot_navigation/
│   └── robot_perception/
├── docker/                       # Dockerfile untuk lingkungan build reproducible
├── docs/                         # Dokumentasi arsitektur & Architecture Decision Records (ADR)
├── .github/workflows/ci.yml      # GitHub Actions CI: ruff check + pytest matrix (3.10 & 3.12)
├── .gitignore                    # Mengabaikan build/, install/, log/, *.bag, *.db3, .env, cache Python
├── .gitattributes                # Aturan Git LFS untuk berkas biner (*.stl, *.dae, *.step)
├── CHANGELOG.md
└── pyproject.toml
```

---

## Menjalankan Simulasi & Unit Test Secara Lokal

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt

# 1. Jalankan simulasi respon step motor DC orde-1 dengan pengendali PID
python firmware/sim_motor.py

# 2. Jalankan pemeriksaan gaya kode (ruff) & seluruh unit test (pytest)
ruff check .
pytest -v
```

---

## Alur Pengembangan & Konvensi

1. **Conventional Commits:** Seluruh pesan commit mengikuti format `<tipe>(<lingkup>): <deskripsi>` (`feat`, `fix`, `docs`, `test`, `ci`, `chore`).
2. **Branching & Code Review:** Pengembangan fitur baru (seperti `feature/anti-windup`) dikerjakan di branch terpisah lalu diajukan melalui **Pull Request** ke `main` dengan pemeriksaan CI otomatis dan peninjauan oleh kolaborator.
3. **Rilis SemVer:** Setiap versi stabil ditandai dengan tag teranotasi (misalnya `v0.1.0`) beserta *release notes*.
