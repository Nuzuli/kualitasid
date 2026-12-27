import pandas as pd

from kualitasid import (bersihkan, deteksi_tipe, normalize_email, profil,
                        validate_email)


def test_validate_email():
    assert validate_email("budi.santoso@gmail.com")
    assert validate_email("Budi+promo@sub.domain.co.id")
    assert validate_email(" mailto:budi@gmail.com ")
    assert not validate_email("budi@gmail")        # tanpa TLD
    assert not validate_email("budi@@gmail.com")   # '@' ganda
    assert not validate_email("budi..s@gmail.com")  # titik berurutan
    assert not validate_email(".budi@gmail.com")   # titik di awal lokal
    assert not validate_email("budi@-gmail.com")   # label domain diawali '-'
    assert not validate_email("bukan email")
    assert not validate_email("")
    assert not validate_email(None)


def test_normalize_email():
    assert normalize_email(" Budi.Santoso@Gmail.COM ") == "budi.santoso@gmail.com"
    assert normalize_email("mailto:Budi@Gmail.com") == "budi@gmail.com"
    assert normalize_email("budi@gmail") is None


def test_deteksi_dan_profil_email():
    df = pd.DataFrame({"email": ["Budi@Gmail.com", "siti@yahoo.co.id",
                                 "rusak@", "agus@outlook.com"]})
    tipe, rasio = deteksi_tipe(df["email"])
    assert tipe == "email" and rasio == 0.75
    laporan = profil(df)
    info = laporan["kolom"]["email"]
    assert info["tipe"] == "email"
    assert info["tidak_valid"] == 1
    # Contoh tidak valid disamarkan secara bawaan (email = data pribadi).
    assert info["contoh_tidak_valid"] == ["ru**k@"]


def test_bersihkan_email():
    df = pd.DataFrame({"email": ["Budi@Gmail.com", "budi@gmail.com", "rusak"]})
    bersih = bersihkan(df)
    assert bersih["email"].tolist()[:2] == ["budi@gmail.com", "budi@gmail.com"]
    assert pd.isna(bersih["email"].tolist()[2])  # tidak valid -> kosong
