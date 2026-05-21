#!/usr/bin/env python3
"""Basit karbon ayak izi tahmini (egitim amacli; resmi raporlama yerine gecmez)."""
from __future__ import annotations

FAKTORLER = {
    "elektrik_kwh": 0.42,
    "dogalgaz_m3": 2.0,
    "benzin_litre": 2.31,
    "dizel_litre": 2.68,
    "ucus_km": 0.15,
}


def hesapla() -> None:
    print("=== Karbon Ayak Izi Tahmini (kg CO2e) ===\n")
    toplam = 0.0
    for anahtar, etiket in [
        ("elektrik_kwh", "Elektrik (kWh/ay)"),
        ("dogalgaz_m3", "Dogalgaz (m3/ay)"),
        ("benzin_litre", "Benzin (litre/ay)"),
        ("dizel_litre", "Dizel (litre/ay)"),
        ("ucus_km", "Ucus (km/yil)"),
    ]:
        raw = input(f"{etiket}: ").strip().replace(",", ".")
        if not raw:
            continue
        try:
            miktar = float(raw)
        except ValueError:
            print("  Gecersiz deger, atlandi.")
            continue
        emisyon = miktar * FAKTORLER[anahtar]
        toplam += emisyon
        print(f"  -> {emisyon:.1f} kg CO2e\n")
    print(f"TOPLAM (tahmini): {toplam:.1f} kg CO2e")
    yillik_ton = (toplam * 12) / 1000
    print(f"Yillik tahmin (12 ay): {yillik_ton:.2f} ton CO2e")
    print("\nNot: GHG Protocol ve guncel ulusal faktorler kullanin.")


if __name__ == "__main__":
    hesapla()
