# Changelog

All notable changes to this project are documented in this file. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [0.4.0] - 2026-12-27

### Added

- Column type `email`: `validate_email()` checks the structure (one `@`, a domain
  with a TLD, no consecutive dots) and `normalize_email()` trims, drops a
  `mailto:` prefix, and lowercases, so case-only duplicates collapse when
  cleaning. Invalid email examples are masked by default like NIK/NPWP/phone.

## [0.3.1] - 2026-11-30

### Fixed

- All 13 bugs reported in issue #3 (thanks @saimskywalker):
  - `parse_rupiah`: `Rp 1.500.000,-` now parses, `1.500rb` is 1500000 (thousand separator before a suffix), and huge numbers return None instead of raising OverflowError or returning inf.
  - `parse_tanggal`: Excel-style datetime strings (`2026-08-17 00:00:00`) are detected, 3-digit years are rejected, `17-Agu-2026` and `Senin, 17 Agustus 2026` are recognized, and datetime objects are returned as date.
  - `normalize_telepon`: `+62 (0)8...` numbers parse, and numbers read as float no longer gain a trailing 0.
  - `validate_nik`: district code 00 and serial number 0000 are rejected.
  - `normalize_provinsi`: `Jawa Selatan` no longer fuzzy-matches Papua Selatan, and the old spelling `Propinsi` is accepted.
  - `normalize_plat`: full-width digits and letters are normalized to ASCII.
  - `normalize_jk`: `Lelaki` is recognized as L.
  - `profil` and `bersihkan` no longer crash on duplicate column names.
- NIK province codes 91, 92, and 96 now follow the Kemendagri codes (Papua, Papua Barat, Papua Barat Daya).

## [0.3.0] - 2026-11-05

### Added

- Excel input: `kualitasid data.xlsx` reads the first sheet, and `--sheet NAME` picks another one. Install with `pip install "kualitasid[excel]"`.
- `kualitasid.tabel.baca_tabel()` reads CSV or Excel into a text-only DataFrame.
- Clear errors (exit code 2) for a missing sheet, an invalid `.xlsx`, the old `.xls` format, and a missing `openpyxl`.

## [0.2.0] - 2026-11-02

### Added

- Column types `npwp` (15 or 16 digits, structure only) and `plat` (Indonesian vehicle plates), with `validate_npwp`, `normalize_npwp`, `validate_plat`, and `normalize_plat`.
- `info_nik()`: province code, birth day/month/two-digit year, and gender encoded in a NIK.
- Cross-column consistency checks (`cek_konsistensi`): NIK versus a birth-date column and a gender column. The province column is deliberately not compared, because the NIK province is the registration place, not the current home.
- `samarkan_nik()` and `samarkan_nilai()`. Examples of invalid NIK, NPWP, and phone values are masked by default (`samarkan=False` shows raw values).
- JSON (`--json`) and single-file HTML (`--html OUT`) reports.
- GitHub Actions CI with ruff, mypy, and a coverage gate.

### Changed

- The overall score now also drops with the share of rows that fail a consistency check.
- The CLI reports unreadable files with exit code 2 instead of a traceback.

## [0.1.0] - 2026-11-01

### Added

- Column type detection for NIK, phone, date, Rupiah, and province.
- Parsers for Rupiah (`Rp 1.500.000,50`, `1,5 jt`, `500rb`), Indonesian dates, and `+62` phone numbers.
- Quality score, duplicate and whitespace detection, and automatic cleaning.
