"""Kitchen Perfumery Libre-inspired recipe - make.fun $2/5, cap 800.

Tipe formula/resep terukur: satu mekanisme, yaitu pyramid top-heart-base
dalam gram yang jumlahnya tertutup persis ke total botol. Kunci wajib dari
kekalahan formula sebelumnya: dosis desimal yang bisa ditimbang (skala 0.1g),
urutan base-heart-top saat mencampur, alkohol perfumer 95% bukan vodka,
maserasi terukur 28 hari dengan jadwal kocok, cabang perbaikan dua arah
(terlalu soapy / terlalu manis), dan batas aman IFRA plus patch test 24 jam
pada parfum jadi, bukan minyak murni.

Angka menutup sendiri: top 2.0g + heart 2.8g + base 2.4g = 7.2g minyak,
ditambah alkohol 32.8g = 40.0g total, yaitu 18% konsentrasi EDP. Lavender
muncul di top dan heart sebagai jembatan, sesuai notes publik Libre:
lavender, mandarin, blackcurrant, petitgrain, orange blossom, jasmine,
vanilla, musk, cedar, ambergris accord. Resep original inspired-by,
bukan formula proprietary.

Entry final 785 dari 800 karakter, dihitung program di bawah.
"""

ENTRY = """Lavender Orange-Blossom Vanilla 40.0g, 18% EDP (0.1g scale). TOP 2.0g: lavender 0.9, mandarin 0.6, blackcurrant 0.3, petitgrain 0.2. HEART 2.8g: orange blossom 1.4, lavender 0.8, jasmine 0.6. BASE 2.4g: vanilla 0.9, musk 0.8, cedar 0.4, ambergris accord 0.3. Check 2.0+2.8+2.4=7.2g; perfumer's alcohol 95% 32.8g; total 40.0g. Weigh base, heart, top into amber glass; alcohol last, swirl 30 sec. Macerate cool/dark 28 days: shake daily days 1-7, then weekly; lavender bridges top to heart. Filter, rest 3 days, label date/18%. Fixes: too soapy, lavender -0.2g/orange blossom +0.2g; too sweet, vanilla -0.2g/cedar +0.2g. Safety: never patch-test neat oils; spray finished perfume on inner forearm, wait 24h. Check IFRA limits; scale oils down if lower, top up alcohol to 40.0g. No vodka."""

if __name__ == "__main__":
    import os

    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    for key in ("40.0g", "28 days", "IFRA", "18% EDP", "orange blossom 1.4",
                "perfumer's alcohol 95% 32.8g", "No vodka"):
        assert key in ENTRY, key
    # Pyramid arithmetic must close: 2.0 + 2.8 + 2.4 = 7.2g oils,
    # 7.2g + 32.8g alcohol = 40.0g total at 18% EDP.
    assert "2.0+2.8+2.4=7.2g" in ENTRY
    assert abs((2.0 + 2.8 + 2.4 + 32.8) - 40.0) < 1e-9
    assert abs(7.2 / 40.0 - 0.18) < 1e-9
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))
    print(ENTRY)
