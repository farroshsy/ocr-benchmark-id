"""Closed vocabularies as printed on a KTP, plus name and street pools.

The closed sets are the real permitted values — a benchmark that invented them
would reward systems for guessing rather than for constraining output to the
legal vocabulary, which is a technique worth rewarding.

The name and street pools are ordinary Indonesian names and street names used
to compose *fabricated* people. No pool entry identifies a real individual.
"""

AGAMA = ["ISLAM", "KRISTEN", "KATOLIK", "HINDU", "BUDDHA", "KHONGHUCU"]
JENIS_KELAMIN = ["LAKI-LAKI", "PEREMPUAN"]
STATUS_PERKAWINAN = ["BELUM KAWIN", "KAWIN", "CERAI HIDUP", "CERAI MATI"]
KEWARGANEGARAAN = ["WNI", "WNA"]

PEKERJAAN = [
    "PELAJAR/MAHASISWA", "KARYAWAN SWASTA", "WIRASWASTA", "PEGAWAI NEGERI SIPIL",
    "PETANI/PEKEBUN", "NELAYAN/PERIKANAN", "GURU", "PERAWAT", "SOPIR",
    "BURUH HARIAN LEPAS", "MENGURUS RUMAH TANGGA", "PENSIUNAN", "PEDAGANG",
    "KARYAWAN BUMN", "TUKANG BATU", "MEKANIK", "DOSEN", "BELUM/TIDAK BEKERJA",
]

FIRST_NAMES_M = [
    "AGUS", "BUDI", "DEDI", "EKO", "FAJAR", "GUNAWAN", "HENDRA", "IRFAN",
    "JOKO", "KRISNA", "LUKMAN", "MUHAMMAD", "NANDA", "OKI", "PUTRA", "RIZKY",
    "SANTOSO", "TAUFIK", "USMAN", "WAHYU", "YUDI", "ZAINAL", "BAMBANG", "DWI",
]

FIRST_NAMES_F = [
    "AYU", "BUNGA", "CITRA", "DEWI", "ERNA", "FITRI", "GITA", "HANA",
    "INDAH", "JULIA", "KARTIKA", "LESTARI", "MAYA", "NOVITA", "OKTAVIA",
    "PUTRI", "RATNA", "SARI", "TIARA", "UTAMI", "VINA", "WULAN", "YULIA",
]

SURNAMES = [
    "SETIAWAN", "WIJAYA", "PRATAMA", "NUGROHO", "SAPUTRA", "HIDAYAT",
    "KURNIAWAN", "RAMADHAN", "PERMANA", "SANTOSO", "HARTONO", "SUSANTO",
    "MAULANA", "FIRMANSYAH", "ANGGRAINI", "SAFITRI", "RAHAYU", "WATI",
    "LESTARI", "HANDAYANI", "PUSPITA", "MARDIANA",
]

STREETS = [
    "MERDEKA", "SUDIRMAN", "GATOT SUBROTO", "DIPONEGORO", "AHMAD YANI",
    "PEMUDA", "VETERAN", "KARTINI", "IMAM BONJOL", "HAYAM WURUK",
    "GAJAH MADA", "MELATI", "MAWAR", "KENANGA", "CEMPAKA", "TUNJUNGAN",
    "DARMO", "RAYA DARMO", "BASUKI RAHMAT", "PANGLIMA SUDIRMAN",
]
