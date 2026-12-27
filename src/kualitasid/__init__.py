from .konsistensi import cek_konsistensi
from .laporan import ke_html, ke_json
from .parsers import (info_nik, normalize_email, normalize_jk, normalize_npwp,
                      normalize_plat, normalize_provinsi, normalize_telepon,
                      parse_rupiah, parse_tanggal, samarkan_nik, samarkan_nilai,
                      validate_email, validate_nik, validate_npwp, validate_plat)
from .profiler import bersihkan, deteksi_tipe, profil, teks

__version__ = "0.4.0"
__all__ = [
    "bersihkan", "cek_konsistensi", "deteksi_tipe", "info_nik", "ke_html",
    "ke_json", "normalize_email", "normalize_jk", "normalize_npwp",
    "normalize_plat", "normalize_provinsi", "normalize_telepon", "parse_rupiah",
    "parse_tanggal", "profil", "samarkan_nik", "samarkan_nilai", "teks",
    "validate_email", "validate_nik", "validate_npwp", "validate_plat",
]
