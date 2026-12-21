#!/usr/bin/env python3
"""Descarcă documentele oficiale IDD (ASF, EUR-Lex, Consiliul UE, EIOPA, Comisia) în documente/oficiale/.

Rulare:  python3 scripts/descarca_documente.py
Opțiuni: --peste   suprascrie fișierele deja descărcate

Necesită doar biblioteca standard Python 3.8+.
Unele site-uri (mai ales EUR-Lex) pot cere o verificare în browser; în acest caz
scriptul raportează eroarea, iar documentul se descarcă manual de la adresa din REGISTRU.md.
"""
import argparse
import pathlib
import sys
import time
import urllib.request

DOCUMENTE = [
    # ASF – România
    ("ASF_2026-12_Proiect_Norma_distributia_de_asigurari_abroga_N22-2021.pdf",
     "https://asfromania.ro/uploads/articole/attachments/6b23b51c71be2468985973.pdf"),
    ("ASF_2026-12_Referat_aprobare_Proiect_Norma_distributie.pdf",
     "https://asfromania.ro/uploads/articole/attachments/6b23b51ca21c7755056121.pdf"),
    ("ASF_2026-07_Proiect_modificare_Norma_22-2021_multiagent_MGA.pdf",
     "https://asfromania.ro/uploads/articole/attachments/6a62098e95a68447900439.pdf"),
    ("ASF_2026-07_Referat_aprobare_modificare_Norma_22-2021.pdf",
     "https://asfromania.ro/uploads/articole/attachments/6a62098ded92e374430076.pdf"),
    ("ASF_2025-12_Proiect_Norma_28-2025_sucursale_OCDE.pdf",
     "https://asfromania.ro/uploads/articole/attachments/6942c8d0a0dd7562363596.pdf"),
    ("ASF_2025-12_Referat_Norma_28-2025_sucursale_OCDE.pdf",
     "https://asfromania.ro/uploads/articole/attachments/6942c8d0d864b773925514.pdf"),
    ("ASF_Norma_22-2021_distributia_de_asigurari_consolidata.pdf",
     "https://asfromania.ro/uploads/articole/attachments/6584557ec8b7b914323299.pdf"),
    ("Legea_236-2018_distributia_de_asigurari_consolidata.pdf",
     "https://asfromania.ro/uploads/articole/attachments/65841a445fa25075434013.pdf"),
    ("ASF_Norma_23-2021_pregatire_profesionala_distribuitori.pdf",
     "https://asfromania.ro/uploads/articole/attachments/65845562cc3e8425488167.pdf"),
    ("ASF_Norma_19-2018_abrogata_consolidata_istoric.pdf",
     "https://asfromania.ro/uploads/articole/attachments/60890d2703572049615670.pdf"),
    # EUR-Lex
    ("UE_Directiva_2016-97_IDD_RO.pdf",
     "https://eur-lex.europa.eu/legal-content/RO/TXT/PDF/?uri=CELEX:32016L0097"),
    ("UE_Reg_delegat_2017-2358_POG_RO.pdf",
     "https://eur-lex.europa.eu/legal-content/RO/TXT/PDF/?uri=CELEX:32017R2358"),
    ("UE_Reg_delegat_2017-2359_IBIP_RO.pdf",
     "https://eur-lex.europa.eu/legal-content/RO/TXT/PDF/?uri=CELEX:32017R2359"),
    ("UE_Reg_delegat_2021-1257_sustenabilitate_IDD_RO.pdf",
     "https://eur-lex.europa.eu/legal-content/RO/TXT/PDF/?uri=CELEX:32021R1257"),
    ("UE_COM-2023-278_Propunere_Regulament_PRIIPs_RO.pdf",
     "https://eur-lex.europa.eu/legal-content/RO/TXT/PDF/?uri=CELEX:52023PC0278"),
    # Consiliul UE
    ("Consiliu_ST-8703-2026_RIS_compromis_final_COREPER.pdf",
     "https://data.consilium.europa.eu/doc/document/ST-8703-2026-INIT/en/pdf"),
    ("Consiliu_WK-7356-2026_texte_Omnibus_si_PRIIPs.pdf",
     "https://data.consilium.europa.eu/doc/document/WK-7356-2026-COR-1/en/pdf"),
    ("Consiliu_WK-15847-2025_nonpaper_Comisie_VfM_IBIP.pdf",
     "https://data.consilium.europa.eu/doc/document/WK-15847-2025-INIT/en/pdf"),
    # EIOPA și Comisia Europeană
    ("EIOPA-26-077_Raport_3_aplicare_IDD_2026-03.pdf",
     "https://www.eiopa.europa.eu/document/download/7caeee72-a0fe-426b-8487-dbf6e3edb47b_en?filename=EIOPA-26-077%20-%203rd%20Report%20on%20the%20application%20of%20the%20IDD.pdf"),
    ("EIOPA_Factsheet_Raport_3_IDD_2026-03.pdf",
     "https://www.eiopa.europa.eu/document/download/1957cba8-284b-4621-a034-4592b59b2f39_en?filename=2026-03-30%20-%20Factsheet%20-%203d%20IDD%20application%20report.pdf"),
    ("Comisia_Call_for_Advice_EIOPA_IDD_RIS_2026-07-30.pdf",
     "https://www.eiopa.europa.eu/document/download/611e7ac4-1777-4145-9a27-05e506f75f3e_en?filename=20260730%20-%20CfA%20-%20RIS%20-%20IDD_final.pdf"),
    ("EIOPA-BoS-26-304_Metodologie_revizuita_VfM_2026-07.pdf",
     "https://www.eiopa.europa.eu/document/download/84bffd99-f8b8-4001-aa63-2196e83126ea_en?filename=EIOPA-BoS-26-304%20-%20Revised%20Methodology%20on%20Value%20for%20Money%20Benchmarks.pdf"),
    ("EIOPA_Consultare_Supervisory_Statement_vanzari_IBIP_2026-10.pdf",
     "https://www.eiopa.europa.eu/document/download/52ed9907-5b45-4a4a-b7ec-fdcd289f464f_en?filename=Consultation%20Paper%20on%20the%20draft%20Supervisory%20Statement%20on%20IBIP%20Sales%20Processes.pdf"),
    ("Comisia_IP-25-3125_acord_politic_RIS_2025-12-19.pdf",
     "https://europa.eu/newsroom/ecpc-failover/pdf/ip-25-3125_en.pdf"),
]

USER_AGENT = "Mozilla/5.0 (compatible; idd-ro-agenti document downloader)"


def descarca(url: str, destinatie: pathlib.Path) -> str:
    cerere = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(cerere, timeout=60) as raspuns:
        continut = raspuns.read()
    if not continut.startswith(b"%PDF"):
        return "nu e PDF (probabil o pagină de verificare); descărcați manual"
    destinatie.write_bytes(continut)
    return f"OK, {len(continut) // 1024} KB"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--peste", action="store_true", help="suprascrie fișierele existente")
    args = parser.parse_args()

    folder = pathlib.Path(__file__).resolve().parent.parent / "documente" / "oficiale"
    folder.mkdir(parents=True, exist_ok=True)

    erori = 0
    for nume, url in DOCUMENTE:
        destinatie = folder / nume
        if destinatie.exists() and not args.peste:
            print(f"[sărit]  {nume} (există deja)")
            continue
        try:
            rezultat = descarca(url, destinatie)
        except Exception as exc:  # rețea, 403, timeout
            rezultat = f"eroare: {exc}"
        if not rezultat.startswith("OK"):
            erori += 1
        print(f"[{'ok' if rezultat.startswith('OK') else '!!'}]     {nume}: {rezultat}")
        time.sleep(1)

    print(f"\nGata: {len(DOCUMENTE) - erori} din {len(DOCUMENTE)} documente disponibile în {folder}")
    return 1 if erori else 0


if __name__ == "__main__":
    sys.exit(main())
