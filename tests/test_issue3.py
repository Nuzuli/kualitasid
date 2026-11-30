"""Regresi untuk GitHub issue #3 (laporan saimskywalker)."""
from datetime import date, datetime

import pandas as pd

from kualitasid.parsers import (normalize_jk, normalize_plat,
                                normalize_provinsi, normalize_telepon,
                                parse_rupiah, parse_tanggal, validate_nik)
from kualitasid.profiler import bersihkan, profil


def test_rupiah_ekor_koma_garis():
    assert parse_rupiah("Rp 1.500.000,-") == 1500000.0


def test_rupiah_ribuan_plus_sufiks():
    assert parse_rupiah("1.500rb") == 1500000.0
    assert parse_rupiah("1,5 jt") == 1500000.0
    assert parse_rupiah("1.5jt") == 1500000.0


def test_rupiah_angka_raksasa_tidak_crash():
    assert parse_rupiah(10**400) is None
    assert parse_rupiah("9" * 400) is None


def test_tanggal_string_datetime_excel():
    assert parse_tanggal("2026-08-17 00:00:00") == date(2026, 8, 17)


def test_tanggal_tahun_tiga_digit_ditolak():
    assert parse_tanggal("17/08/202") is None


def test_tanggal_nama_bulan_pemisah_garis_dan_hari():
    assert parse_tanggal("17-Agu-2026") == date(2026, 8, 17)
    assert parse_tanggal("Senin, 17 Agustus 2026") == date(2026, 8, 17)


def test_tanggal_objek_datetime_jadi_date():
    hasil = parse_tanggal(datetime(2026, 8, 17, 10, 0))
    assert hasil == date(2026, 8, 17) and type(hasil) is date


def test_telepon_kurung_nol_dan_float():
    assert normalize_telepon("+62 (0)812-3456-7890") == "+6281234567890"
    assert normalize_telepon(6281234567890.0) == "+6281234567890"


def test_nik_kecamatan_00_dan_urut_0000():
    assert validate_nik("3201001708450001") is False
    assert validate_nik("3201011708450000") is False
    assert validate_nik("3201011708450001") is True


def test_provinsi_tidak_salah_cocok():
    assert normalize_provinsi("Jawa Selatan") is None
    assert normalize_provinsi("Propinsi Jawa Barat") == "Jawa Barat"


def test_plat_fullwidth_dinormalkan():
    assert normalize_plat("B１２３４ABC") == "B 1234 ABC"


def test_jk_lelaki():
    assert normalize_jk("Lelaki") == "L"


def test_profil_kolom_duplikat_tidak_crash():
    df = pd.DataFrame(
        [["3201011708450001", "x"], ["3201011708450002", "y"]],
        columns=["nik", "nik"],
    )
    assert profil(df)["baris"] == 2
    assert bersihkan(df).shape == (2, 2)
