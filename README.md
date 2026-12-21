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

## Pe scurt

- **Cadrul în vigoare:** Legea 236/2018 și Norma ASF 22/2021, completată prin Norma ASF 28/2025.
- **Proiectul ASF din 17.12.2026** înlocuiește Norma 22/2021: agent exclusiv, multiagent (maximum 5 asigurători; băncile nelimitat), agent general de management (MGA), consultanță obligatorie la IBIP, politică de acces IT pentru distribuitori, raportări noi. Consultare până la 27.12.2026.
- **Termene:** norma intră în vigoare la publicare (T). Pentru asigurători, cele mai multe obligații se aplică de la T; raportarea are 6 luni, accesul IT de la art. 38 are 12 luni, sistemele IT pentru vânzarea online au termen 30.06.2027. Foștii agenți afiliați respectă art. 24 până la 01.02.2027. Agenții aleg între exclusiv și multiagent în 6 luni.
- **Bănci:** sunt intermediari principali sau, când vând ca agenți ai asigurătorului, multiagenți fără plafon de 5 asigurători.
- **Nivelul UE:** directiva Omnibus RIS, care ar fi modificat IDD, a fost respinsă de Parlamentul European pe 12.11.2026; regulamentul PRIIPs (KID nou) a fost aprobat de PE.

## Configurarea în Microsoft 365 Copilot (aplicația desktop, Copilot Chat Basic)

Cei trei agenți se creează manual, fiecare în aproximativ 5 minute. Aveți nevoie doar de contul de serviciu cu Copilot Chat; nu e nevoie de licența Microsoft 365 Copilot.

### Înainte de a începe

1. Descărcați repository-ul: **Code → Download ZIP**, apoi dezarhivați. Fișierele de care aveți nevoie sunt în `agenti/copilot-basic/`.
2. Deschideți aplicația **Microsoft 365 Copilot** pe desktop și autentificați-vă cu contul de serviciu. Dacă sus apare comutatorul **Work / Web**, alegeți **Work**.
3. Verificați că în panoul din stânga, la **Agents**, apare **New agent** (sau **Create agent**).
   - Dacă nu apare în aplicația desktop, creați agenții din browser, la [m365.cloud.microsoft/chat](https://m365.cloud.microsoft/chat), sau din Teams. Microsoft listează oficial ca locuri de creare microsoft365.com/chat, office.com/chat și Teams. Agenții creați acolo apar apoi în lista **Agents**, inclusiv în aplicația desktop.
   - Dacă nu apare nicăieri, agenții sunt dezactivați la nivelul organizației; doar administratorul îi poate activa.

### Pașii pentru fiecare agent

Repetați pașii de trei ori, câte o dată pentru fiecare rând din tabel:

| Agent (Name) | Fișierul de instrucțiuni | Teste |
| --- | --- | --- |
| IDD-RO Ghid și calendar | `A1_IDD_RO_Ghid_instructiuni.txt` | T1–T4, T13 |
| IDD Viață UL-IL | `A2_IDD_Viata_UL_IL_instructiuni.txt` | T5–T8, T14 |
| IDD Analiză decalaj | `A3_IDD_Analiza_decalaj_instructiuni.txt` | T9–T12 |

1. Alegeți **New agent**, apoi **Skip to configure** (sau tab-ul **Configure**). Nu folosiți tab-ul **Describe**: Copilot ar rescrie instrucțiunile.
2. **Name** și **Description**: copiați-le din `Configurare_agenti.txt`, de la agentul respectiv. Limitele sunt 30 și 1.000 de caractere; textele din fișier le respectă.
3. **Model**: lăsați **Auto**.
4. **Instructions**: deschideți fișierul A1, A2 sau A3 în Notepad, **Ctrl+A**, **Ctrl+C**, apoi lipiți în câmp. Fiecare fișier are sub 7.300 de caractere (limita e 8.000). Verificați că ultimul paragraf lipit este cel care începe cu „VERIFICARE CONTEXT”; dacă lipsește, textul a fost tăiat.
5. **Knowledge**: la **Enter URL** adăugați, pe rând, cu **Enter** după fiecare:
   - `https://asfromania.ro`
   - `https://eur-lex.europa.eu`
   - `https://www.eiopa.europa.eu`
   - `https://www.europarl.europa.eu`

   Apoi opriți **Search all websites** și porniți **Only use specified sources**. Nu încărcați fișiere aici: în Copilot Chat (Basic) fișierele ca surse permanente cer facturare contorizată.
6. **Capabilities**: porniți **Create documents, charts, and code** (interpretorul de cod, folosit pentru calculul termenelor). Lăsați **Create images** oprit.
7. **Starter prompts**: adăugați cele 4 întrebări de pornire din `Configurare_agenti.txt`.
8. Testați în tab-ul **Try it** cu întrebările agentului din `Teste_agenti.txt`. Fiecare răspuns trebuie să citeze articolul și să se încheie cu paragraful „Verificare context”.
9. Apăsați **Create**. Agentul apare în panoul din stânga, la **Agents**.

### Folosirea zilnică

- Alegeți agentul din panoul **Agents** și puneți întrebarea.
- Pentru tabele complete, termene și surse, atașați `Pachet_cunostinte_IDD.txt` la începutul conversației. Atașamentul nu se păstrează între conversații, deci se atașează din nou de fiecare dată.
- Pentru analiza de decalaj, atașați documentul intern în conversația cu **IDD Analiză decalaj**. Respectați regulile interne înainte de a atașa documente confidențiale.
- Citiți paragraful final „Verificare context”. Dacă scrie „Iterație nouă: Da”, faceți ce cere: atașați fișierul, dați data publicării T sau actualizați agentul.

### Probleme frecvente

| Problemă | Ce faceți |
| --- | --- |
| Nu apare **New agent** | Creați agenții din browser sau din Teams; dacă nu apare nici acolo, cereți administratorului să activeze agenții |
| Un URL nu e acceptat | Adresele trebuie să aibă cel mult două niveluri și fără parametri după `?`, maximum 4; cele de mai sus respectă regulile |
| Răspunsul nu citează articolul sau inventează detalii | Atașați `Pachet_cunostinte_IDD.txt` și repetați întrebarea |
| Răspunsurile diferă de la o zi la alta | În Basic accesul la model e standard, nu prioritar; repetați întrebarea sau testați în afara orelor aglomerate |

### Actualizarea agenților

Când norma apare în Monitorul Oficial sau când repository-ul primește o versiune nouă, deschideți fiecare agent în modul de editare, înlocuiți textul din **Instructions** cu fișierul nou, salvați și repetați testele.

Surse Microsoft: [Agent Builder](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder), [Build agents](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents), [Add knowledge sources](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge).

## Documentele oficiale

13 PDF-uri sunt incluse în `documente/oficiale/` și au fost citite integral la verificarea din 21.12.2026. Celelalte 11 (în principal documentele ASF în vigoare) se descarcă direct de la sursă, din link-urile din [REGISTRU.md](documente/oficiale/REGISTRU.md).

Documentele aparțin emitenților lor; verificați versiunea curentă pe site-ul oficial.

## Actualizare

La publicarea normei în Monitorul Oficial trebuie verificate numerotarea articolelor și termenele, apoi actualizate instrucțiunile agenților, pachetul de cunoștințe și auditul.
