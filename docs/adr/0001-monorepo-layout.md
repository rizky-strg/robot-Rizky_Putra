# ADR-0001: Pemilihan Struktur Monorepo untuk Sistem Robot

- **Status:** Diterima
- **Tanggal:** 2026-12-24

## Konteks
Pengembangan robot melibatkan perubahan lintas lapisan antara hardware, firmware PID, parameter YAML ROS 2, serta dokumentasi. Memisahkan tiap lapisan ke repositori berbeda pada tim kecil berisiko menimbulkan ketidaksinkronan versi antar-lapisan.

## Keputusan
Menggunakan struktur **Monorepo** (`hardware/`, `firmware/`, `ros2_ws/src/`, `docker/`, `docs/`, `.github/workflows/`) lengkap dengan `.gitignore` dan `.gitattributes` (Git LFS untuk aset biner 3D).

## Konsekuensi
Seluruh perubahan antar-lapisan tercatat secara atomik dalam satu riwayat commit dan diverifikasi oleh satu pipeline CI terpadu.
