# IDD România – agenți de conformitate și documente

Agenți AI și documente de lucru pentru aplicarea noii norme ASF privind distribuția de asigurări (IDD), din perspectiva unei societăți de asigurare. Situația la 21.12.2026.

> **Atenție:** proiectul de Normă ASF din 17.12.2026 nu este în vigoare. Conținutul acestui repo este analiză de lucru, nu consultanță juridică; verificați întotdeauna textul publicat în Monitorul Oficial.

## Ce conține

| Folder | Conținut |
| --- | --- |
| [agenti/copilot-basic](agenti/copilot-basic) | Trei agenți pentru Microsoft 365 Copilot Chat (Basic), fiecare sub limita de 8.000 de caractere: **IDD-RO Ghid și calendar**, **IDD Viață UL-IL**, **IDD Analiză decalaj**; configurare, pachet de cunoștințe, 14 teste. Versiunea 1.2. Începeți cu `00_CITESTE_INTAI.txt`. |
| [agenti/portabil](agenti/portabil) | Un singur agent, cu toată baza de cunoștințe, ca system prompt pentru modele fără limită strictă de instrucțiuni. |
| [documente/audit](documente/audit) | Auditul IDD (modificări, obligații pentru asigurători, termene, impact IT), auditul de proiectare a agenților pentru Copilot Chat (Basic) și [verificarea agenților față de textul documentelor](documente/audit/Verificare_agenti_vs_documente.md). |
| [documente/oficiale](documente/oficiale) | 13 PDF-uri oficiale (proiectul ASF din 17.12.2026, actele UE, documentele Consiliului, Comisiei și EIOPA) și registrul celor 24 de documente, cu link-uri la sursă. |
| [scripts](scripts) | `descarca_documente.py` descarcă în `documente/oficiale/` documentele care lipsesc (implicit nu suprascrie fișierele existente). |

## Pe scurt

- **Cadrul în vigoare:** Legea 236/2018 și Norma ASF 22/2021, completată prin Norma ASF 28/2025.
- **Proiectul ASF din 17.12.2026** înlocuiește Norma 22/2021: agent exclusiv, multiagent (maximum 5 asigurători; băncile nelimitat), agent general de management (MGA), consultanță obligatorie la IBIP, politică de acces IT pentru distribuitori, raportări noi. Consultare până la 27.12.2026.
- **Termene:** norma intră în vigoare la publicare (T). Pentru asigurători, cele mai multe obligații se aplică de la T; raportarea are 6 luni, accesul IT de la art. 38 are 12 luni, sistemele IT pentru vânzarea online au termen 30.06.2027. Foștii agenți afiliați respectă art. 24 până la 01.02.2027. Agenții aleg între exclusiv și multiagent în 6 luni.
- **Bănci:** sunt intermediari principali sau, când vând ca agenți ai asigurătorului, multiagenți fără plafon de 5 asigurători.
- **Nivelul UE:** directiva Omnibus RIS, care ar fi modificat IDD, a fost respinsă de Parlamentul European pe 12.11.2026; regulamentul PRIIPs (KID nou) a fost aprobat de PE.

## Instalarea agenților în Copilot Chat (Basic)

1. Deschideți Microsoft 365 Copilot > **New agent** > **Skip to configure**.
2. Copiați numele, descrierea, instrucțiunile și cele 4 site-uri din `agenti/copilot-basic/Configurare_agenti.txt` și fișierele A1–A3.
3. Porniți interpretorul de cod; opriți căutarea pe toate site-urile.
4. Rulați testele din `Teste_agenti.txt`.

În Copilot Chat (Basic) fișierele nu pot fi încărcate ca cunoștințe permanente ale agentului, așa că `Pachet_cunostinte_IDD.txt` se atașează în conversație când e nevoie de detalii.

## Documentele oficiale

13 PDF-uri sunt incluse în `documente/oficiale/` și au fost citite integral la verificarea din 21.12.2026. Celelalte 11 (în principal documentele ASF în vigoare) se descarcă de la sursă:

```
python3 scripts/descarca_documente.py
```

Documentele aparțin emitenților lor și sunt listate cu sursa în [REGISTRU.md](documente/oficiale/REGISTRU.md); verificați versiunea curentă pe site-ul oficial. Dacă un site cere o verificare în browser, descărcați documentul manual de la adresa din registru.

## Actualizare

La publicarea normei în Monitorul Oficial trebuie verificate numerotarea articolelor și termenele, apoi actualizate instrucțiunile agenților, pachetul de cunoștințe și auditul.
