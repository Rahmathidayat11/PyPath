"""Modul statistik: perhitungan statistik dasar tanpa library eksternal."""


def rata_rata(data: list[float]) -> float:
    """Rata-rata (mean) dari data."""
    if not data:
        raise ValueError("Data tidak boleh kosong")
    return sum(data) / len(data)


def median(data: list[float]) -> float:
    """Nilai tengah setelah data diurutkan."""
    if not data:
        raise ValueError("Data tidak boleh kosong")
    urut = sorted(data)
    n = len(urut)
    tengah = n // 2
    if n % 2 == 1:
        return urut[tengah]
    return (urut[tengah - 1] + urut[tengah]) / 2


def modus(data: list) -> list:
    """Nilai yang paling sering muncul (bisa lebih dari satu)."""
    if not data:
        raise ValueError("Data tidak boleh kosong")
    frekuensi = {}
    for item in data:
        frekuensi[item] = frekuensi.get(item, 0) + 1
    tertinggi = max(frekuensi.values())
    return sorted([k for k, v in frekuensi.items() if v == tertinggi], key=str)


def standar_deviasi(data: list[float]) -> float:
    """Simpangan baku populasi."""
    if len(data) < 2:
        return 0.0
    r = rata_rata(data)
    varians = sum((x - r) ** 2 for x in data) / len(data)
    return varians ** 0.5


if __name__ == "__main__":
    contoh = [4, 8, 6, 5, 3, 8, 9, 8]
    print("Demo statistik:", contoh)
    print("  rata-rata :", rata_rata(contoh))
    print("  median    :", median(contoh))
    print("  modus     :", modus(contoh))
    print("  stdev     :", round(standar_deviasi(contoh), 3))
