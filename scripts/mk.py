# -*- coding: utf-8 -*-
"""Regenerate expanded docs with citations."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PARTS = Path(__file__).resolve().parent / "parts"
sys.path.insert(0, str(PARTS.parent))

from parts.alintilar import ALINTILAR  # noqa: E402
from parts.kaynakca import KAYNAKCA  # noqa: E402
from parts.negatif import NEGATIF  # noqa: E402
from parts.pigou import PIGOU  # noqa: E402
from parts.karbon import KARBON  # noqa: E402
from parts.yesil import YESIL  # noqa: E402
from parts.uluslararasi import ULUSLARARASI  # noqa: E402
from parts.mevzuat import MEVZUAT  # noqa: E402
from parts.makaleler import MAKALELER  # noqa: E402
from parts.raporlar import RAPORLAR  # noqa: E402
from parts.readme import README  # noqa: E402


def w(rel: str, text: str) -> None:
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.strip() + "\n", encoding="utf-8")
    print("wrote", rel)


def main() -> None:
    w("resources/alintilar.md", ALINTILAR)
    w("resources/kaynakca.md", KAYNAKCA)
    w("docs/negatif-dissallik.md", NEGATIF)
    w("docs/pigou-vergisi.md", PIGOU)
    w("docs/karbon-vergisi-ve-cbam.md", KARBON)
    w("docs/yesil-yikama.md", YESIL)
    w("docs/uluslararasi-politikalar.md", ULUSLARARASI)
    w("docs/mevzuat-notlari.md", MEVZUAT)
    w("resources/makaleler.md", MAKALELER)
    w("resources/raporlar.md", RAPORLAR)
    w("README.md", README)

    docs_readme = """# Dokümantasyon

Alıntılı kavram rehberleri. **Merkezi alıntılar:** [../resources/alintilar.md](../resources/alintilar.md)

| Rehber | Dosya |
|--------|-------|
| Negatif dışsallık | [negatif-dissallik.md](./negatif-dissallik.md) |
| Pigou vergisi | [pigou-vergisi.md](./pigou-vergisi.md) |
| Karbon vergisi & CBAM | [karbon-vergisi-ve-cbam.md](./karbon-vergisi-ve-cbam.md) |
| Yeşil yıkama | [yesil-yikama.md](./yesil-yikama.md) |
| Uluslararası politikalar | [uluslararasi-politikalar.md](./uluslararasi-politikalar.md) |
| Mevzuat notları | [mevzuat-notlari.md](./mevzuat-notlari.md) |
"""
    w("docs/README.md", docs_readme)

    res_readme = """# Kaynaklar

| Dosya | İçerik |
|-------|--------|
| [alintilar.md](./alintilar.md) | **Alıntı ve özlü sözler koleksiyonu** |
| [kaynakca.md](./kaynakca.md) | Akademik kaynakça |
| [makaleler.md](./makaleler.md) | Kitap ve makale önerileri |
| [raporlar.md](./raporlar.md) | IPCC, OECD, AB raporları |
| [araclar.md](./araclar.md) | Hesaplama araçları |
| [sozluk.md](./sozluk.md) | Terimler |
"""
    w("resources/README.md", res_readme)
    w(
        "resources/araclar.md",
        """# Karbon Hesaplama Araçları

## Bu repo

```bash
python tools/karbon_hesaplayici.py
```

> *"Measure what matters, reduce what you can, offset only what you must."*
> — GHG Protocol yaklaşımı (ölç – azalt – telafi hiyerarşisi)

## Dış platformlar

| Araç | Kullanım |
|------|----------|
| [GHG Protocol Tools](https://ghgprotocol.org/calculation-tools) | Kurumsal envanter |
| [EPA Equivalencies](https://www.epa.gov/energy/greenhouse-gas-equivalencies-calculator) | Eğitim |
| [OpenLCA](https://www.openlca.org/) | LCA |
| [Climate TRACE](https://climatetrace.org/) | Açık emisyon verisi |

CBAM: AB **Transitional Registry** (ithalatçı raporlama).

İlgili: [raporlar.md](./raporlar.md) · [alintilar.md](./alintilar.md)
""",
    )
    w(
        "resources/sozluk.md",
        """# Sözlük

| Terim | Tanım | Kaynak |
|-------|--------|--------|
| **CBAM / SKDM** | AB sınırında gömülü emisyon maliyeti | EU 2023/956 |
| **CO₂e** | CO₂ eşdeğeri | IPCC / GHG Protocol |
| **Dışsallık** | Fiyata yansımayan etki | Pigou (1920) |
| **ETS** | Cap-and-trade | AB EU ETS |
| **Pigou vergisi** | İçselleştirme vergisi | Pigou (1920) |
| **SCC** | Sosyal karbon maliyeti | Stern, EPA |
| **Scope 1–3** | Doğrudan, enerji, zincir | GHG Protocol |
| **Greenwashing** | Yanıltıcı yeşil iddia | TerraChoice |

Alıntılar: [alintilar.md](./alintilar.md)
""",
    )
    print("done")


if __name__ == "__main__":
    main()
