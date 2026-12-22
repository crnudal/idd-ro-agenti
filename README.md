# IDD România – agenți de conformitate și documente

Agenți AI și documente de lucru pentru aplicarea noii norme ASF privind distribuția de asigurări (IDD), din perspectiva unei societăți de asigurare. Situația la 21.12.2026.

> **Atenție:** proiectul de Normă ASF din 17.12.2026 nu este în vigoare. Conținutul acestui repo este analiză de lucru, nu consultanță juridică; verificați întotdeauna textul publicat în Monitorul Oficial.

## Ce conține

| Folder | Conținut |
| --- | --- |
| [agenti/copilot-basic](agenti/copilot-basic) | Patru agenți pentru Microsoft 365 Copilot Chat (Basic), fiecare sub limita de 8.000 de caractere: **IDD Checklist și audit** (punctul de pornire), **IDD Redactare documente**, **IDD Revizuire documente**, **IDD Viață UL-IL documente**; configurare, pachet de cunoștințe, linkuri la articole, [analiza de decalaj față de Norma 22/2021](agenti/copilot-basic/Gap_N22-2021_vs_proiect_2026.txt), 19 teste. Versiunea 2.4. Începeți cu `00_CITESTE_INTAI.txt`. Agenții de întrebări din versiunea 1.2 sunt în ramura [v1.2](https://github.com/crnudal/idd-ro-agenti/tree/v1.2). |
| [agenti/portabil](agenti/portabil) | Un singur agent, cu toată baza de cunoștințe, ca system prompt pentru modele fără limită strictă de instrucțiuni. |
| [documente/audit](documente/audit) | Auditul IDD (modificări, obligații pentru asigurători, termene, impact IT), auditul de proiectare a agenților pentru Copilot Chat (Basic) și [verificarea agenților față de textul documentelor](documente/audit/Verificare_agenti_vs_documente.md) și [analiza de decalaj în Excel](documente/audit/Analiza_decalaj_IDD_N22-2021_vs_proiect_2026.xlsx), cu coloane de completat pentru stare, dovadă și responsabil. |
| [documente/text](documente/text) | Textul proiectului ASF din 17.12.2026, pe capitole, în fișiere .txt de atașat în conversațiile cu agenții. |
| [documente/oficiale](documente/oficiale) | 13 PDF-uri oficiale (proiectul ASF din 17.12.2026, actele UE, documentele Consiliului, Comisiei și EIOPA) și registrul celor 24 de documente, cu link-uri la sursă. |

## Pe scurt

- **Cadrul în vigoare:** Legea 236/2018 și Norma ASF 22/2021, completată prin Norma ASF 28/2025.
- **Proiectul ASF din 17.12.2026** înlocuiește Norma 22/2021: agent exclusiv, multiagent (maximum 5 asigurători; băncile nelimitat), agent general de management (MGA), consultanță obligatorie la IBIP, politică de acces IT pentru distribuitori, raportări noi. Consultare până la 27.12.2026.
- **Termene:** norma intră în vigoare la publicare (T). Pentru asigurători, cele mai multe obligații se aplică de la T; raportarea are 6 luni, accesul IT de la art. 38 are 12 luni, sistemele IT pentru vânzarea online au termen 30.06.2027. Foștii agenți afiliați respectă art. 24 până la 01.02.2027. Agenții aleg între exclusiv și multiagent în 6 luni.
- **Bănci:** sunt intermediari principali sau, când vând ca agenți ai asigurătorului, multiagenți fără plafon de 5 asigurători.
- **Nivelul UE:** directiva Omnibus RIS, care ar fi modificat IDD, a fost respinsă de Parlamentul European pe 12.11.2026; regulamentul PRIIPs (KID nou) a fost aprobat de PE.

## Configurarea în Microsoft 365 Copilot (aplicația desktop, Copilot Chat Basic)

Cei patru agenți se creează manual, fiecare în aproximativ 5 minute. Aveți nevoie doar de contul de serviciu cu Copilot Chat; nu e nevoie de licența Microsoft 365 Copilot.

### Înainte de a începe

1. Descărcați repository-ul: **Code → Download ZIP**, apoi dezarhivați. Fișierele de care aveți nevoie sunt în `agenti/copilot-basic/`.
2. Deschideți aplicația **Microsoft 365 Copilot** pe desktop și autentificați-vă cu contul de serviciu. Dacă sus apare comutatorul **Work / Web**, alegeți **Work**.
3. Verificați că în panoul din stânga, la **Agents**, apare **New agent** (sau **Create agent**).
   - Dacă nu apare în aplicația desktop, creați agenții din browser, la [m365.cloud.microsoft/chat](https://m365.cloud.microsoft/chat), sau din Teams. Microsoft listează oficial ca locuri de creare microsoft365.com/chat, office.com/chat și Teams. Agenții creați acolo apar apoi în lista **Agents**, inclusiv în aplicația desktop.
   - Dacă nu apare nicăieri, agenții sunt dezactivați la nivelul organizației; doar administratorul îi poate activa.

### Pașii pentru fiecare agent

Repetați pașii de patru ori, câte o dată pentru fiecare rând din tabel:

| Agent (Name) | Fișierul de instrucțiuni | Teste |
| --- | --- | --- |
| IDD Checklist și audit | `D0_IDD_Checklist_instructiuni.txt` | T15–T19 |
| IDD Redactare documente | `D1_IDD_Redactare_instructiuni.txt` | T1–T4, T14 |
| IDD Revizuire documente | `D2_IDD_Revizuire_instructiuni.txt` | T5–T8, T13 |
| IDD Viață UL-IL documente | `D3_IDD_Viata_UL_IL_documente_instructiuni.txt` | T9–T12 |

1. Alegeți **New agent**, apoi **Skip to configure** (sau tab-ul **Configure**). Nu folosiți tab-ul **Describe**: Copilot ar rescrie instrucțiunile.
2. **Name** și **Description**: copiați-le din `Configurare_agenti.txt`, de la agentul respectiv. Limitele sunt 30 și 1.000 de caractere; textele din fișier le respectă.
3. **Model**: lăsați **Auto**.
4. **Instructions**: deschideți fișierul D0, D1, D2 sau D3 în Notepad, **Ctrl+A**, **Ctrl+C**, apoi lipiți în câmp. Fiecare fișier are sub 7.900 de caractere (limita e 8.000). Verificați că textul lipit se termină cu secțiunea „CE FACI ACUM” și regulile pentru prompturi; dacă lipsesc, textul a fost tăiat.
5. **Knowledge**: la **Enter URL** adăugați, pe rând, cu **Enter** după fiecare:
   - `https://asfromania.ro`
   - `https://eur-lex.europa.eu`
   - `https://www.eiopa.europa.eu`
   - `https://www.europarl.europa.eu`

   Apoi opriți **Search all websites** și porniți **Only use specified sources**. Nu încărcați fișiere aici: în Copilot Chat (Basic) fișierele ca surse permanente cer facturare contorizată.
6. **Capabilities**: porniți **Create documents, charts, and code** (interpretorul de cod, care generează fișierul Word sau Excel la final). Lăsați **Create images** oprit.
7. **Starter prompts**: adăugați cele 4 prompturi de pornire din `Configurare_agenti.txt`.
8. Testați în tab-ul **Try it** cu testele agentului din `Teste_agenti.txt`. Fiecare răspuns trebuie să citeze articolele și să se încheie cu blocul „CE FACI ACUM”.
9. Apăsați **Create**. Agentul apare în panoul din stânga, la **Agents**.

### Cum lucrați cu agenții

Agenții lucrează pe pași, pentru că un răspuns din Copilot nu poate cuprinde un document lung. Fiecare răspuns se încheie cu blocul **CE FACI ACUM**, care spune ce să verificați și ce prompt să trimiteți mai departe, de exemplu:

```
CE FACI ACUM
Stadiu: Secțiunile 1–2 din 6
Verifică: criteriile de acces din secțiunea 2; [DE COMPLETAT: termenul intern de răspuns la cereri]
Următorul prompt (copiază unul):
1. „Continuă cu secțiunile 3–4.”
2. „Rescrie secțiunea 2: termenul intern de răspuns este 15 zile.”
Iterație: Continuă – mai sunt secțiuni
Context: Suficient
```

**Începeți cu checklistul și auditul** (agentul **IDD Checklist și audit**). Are trei moduri:

- **Checklist:** parcurge 28 de cerințe în 6 secțiuni (guvernanță, rețeaua de distribuție, produse și informare, online și IT, raportare, proiect) și notează ce aveți: Avem, Parțial, Lipsește, Nu se aplică sau Necunoscut, cu dovada, termenul, prioritatea și linkul la articol. „Avem” fără un document numit rămâne „de confirmat”.
- **Audit (analiză de decalaj față de Norma 22/2021):** pentru fiecare cerință arată sursa, cerința explicată pe înțelesul afacerii, ce prevedea Norma 22/2021, ce trebuie schimbat, procesele, sistemele, documentele și controalele afectate, departamentul care validează, livrabilul și ambiguitățile pentru Juridic sau Conformitate. Separă obligațiile legale de politicile interne și de bunele practici. Pentru detalii pe articole atașați [Gap_N22-2021_vs_proiect_2026.txt](agenti/copilot-basic/Gap_N22-2021_vs_proiect_2026.txt).
- **Acțiuni:** urmărește acțiunile cu responsabil, prioritate, ultima actualizare, pasul următor și stare. O acțiune devine „Finalizată – confirmat” doar când o confirmați explicit, cu dovada.

Pașii:

1. „Începe checklistul IDD.” Răspundeți la cele 4 întrebări de context sau scrieți „Folosește valorile implicite.”
2. Pentru fiecare secțiune răspundeți scurt, cu codurile: „C01 da: Politica de distribuție v4; C02 parțial: fără praguri; C03 nu.”
3. „Fă auditul pentru cerințele Parțial și Lipsește.”, cu fișierul de decalaj atașat.
4. „Consolidează.” vă dă tabelul complet, primele 5 acțiuni, fiecare cu agentul și promptul de folosit, și lista ambiguităților. „Generează fișierul Excel.” vă dă foile Checklist, Audit și Acțiuni.
5. Data viitoare atașați fișierul Excel și scrieți „Continuă checklistul din fișierul atașat.”

**Cum primește agentul documentele.** Copilot nu are acces la calculator: nu poate deschide un folder sau o cale locală și nu caută singur fișiere. Agentul lucrează doar cu ce atașați în conversație, iar când are nevoie de textul normei vă spune exact ce fișier să atașați.

- **De pe calculator:** + > **Upload images and files**.
- **Din OneDrive** (mai comod): copiați o dată folderul `documente/text` în OneDrive. În conversație tastați `/` și începutul numelui fișierului, de exemplu `ASF_proiect_04`, sau folosiți + > **Attach cloud files**.
- Atașați fișierele .txt din [documente/text](documente/text), nu PDF-ul de 91 de pagini: sunt mici și se citesc integral. Cel mult 2 deodată.

| Document | Ce atașați din `documente/text` |
| --- | --- |
| Politica de distribuție și guvernanță | `ASF_proiect_02_Cap_III_art_16-21.txt` |
| Procedura pentru intermediari | `ASF_proiect_01_Cap_I-II_art_1-15.txt`, `ASF_proiect_02_Cap_III_art_16-21.txt` |
| Politica de acces IT | `ASF_proiect_04_Cap_VI_art_33-39.txt`, `ASF_proiect_09_Anexe_13-17.txt` (anexa 17) |
| Vânzarea online | `ASF_proiect_04_Cap_VI_art_33-39.txt`, `ASF_proiect_09_Anexe_13-17.txt` (anexa 14) |
| Contracte multiagent, MGA, bancassurance | `ASF_proiect_03_Cap_IV-V_art_22-32.txt`, `ASF_proiect_06_Cap_IX-X_art_56-65.txt` (art. 64) |
| Documente pentru unit-linked și index-linked | `ASF_proiect_03_Cap_IV-V_art_22-32.txt` |
| Notificări către agenți, termene | `ASF_proiect_06_Cap_IX-X_art_56-65.txt` |
| Orice document, pentru rezumatul cerințelor | `agenti/copilot-basic/Pachet_cunostinte_IDD.txt` |
| Analiza față de Norma 22/2021 | `agenti/copilot-basic/Gap_N22-2021_vs_proiect_2026.txt` |

**Linkuri la articole.** Agenții pun link la fiecare articol citat, în text, în tabele și în constatări, în forma `[art. 38 alin. (2)](link)`:

- **Proiectul ASF:** linkul deschide PDF-ul de pe asfromania.ro direct la pagina articolului, de exemplu [art. 38](https://asfromania.ro/uploads/articole/attachments/6b23b51c71be2468985973.pdf#page=39). Paginile tuturor articolelor sunt în instrucțiuni.
- **Actele UE:** linkul deschide articolul sau alineatul pe EUR-Lex, de exemplu [art. 29 alin. (1) din IDD](https://eur-lex.europa.eu/legal-content/RO/TXT/HTML/?uri=CELEX:32016L0097#029.001).
- **[Linkuri_articole_IDD.txt](agenti/copilot-basic/Linkuri_articole_IDD.txt):** linkurile la fiecare articol și alineat, plus Norma 22/2021, Legea 236/2018, Solvabilitate II și documentele EIOPA. Atașați-l când vreți linkuri exacte la alineatele de pe pagina următoare sau la alte acte.
- Fișierele din `documente/text` au marcaje de pagină, ca agentul să pună linkul corect și pe textul atașat.
- Agentul nu poate deschide linkurile ca să le testeze: verificați câteva înainte de a trimite documentul.

**Document nou** (agenții Redactare și Viață UL-IL):

1. „Redactează <documentul>.” Atașați, dacă aveți, șablonul intern și fișierul din `documente/text` potrivit documentului.
2. Răspundeți la cel mult 5 întrebări sau scrieți „Folosește valorile implicite.”
3. Aprobați sau modificați planul.
4. Agentul scrie câte 2 secțiuni. Citiți punctele de la „Verifică” și trimiteți promptul propus sau observațiile voastre.
5. „Consolidează documentul final.”, apoi „Generează fișierul Word.” Descărcați fișierul imediat: rămâne disponibil doar în conversația curentă.
6. Opțional, verificați draftul cu **IDD Revizuire documente**, într-o conversație nouă, cu fișierul atașat.

**Document existent** (agenții Revizuire și Viață UL-IL):

1. Atașați documentul și scrieți „Verifică documentul atașat față de noua normă.”
2. Verificați ce spune agentul că a citit. Dacă ultimul titlu de secțiune nu e ultimul din document, atașați restul pe bucăți.
3. Alegeți constatările: „Aplică constatările 1–5.” sau „Constatarea 3 nu se aplică, pentru că …”.
4. Aplicați în Word perechile „Înlocuiește: / Cu:” (Ctrl+H) sau cereți „Consolidează documentul revizuit.” și „Generează fișierul Word.”

Reguli de bază:

- Conversațiile lungi pierd detalii. După consolidare sau după circa 12 schimburi, începeți o conversație nouă și atașați ultima versiune.
- Agenții nu țin minte între conversații: salvați fiecare versiune consolidată.
- Dacă sub răspuns apare **Edit in Pages**, puteți lucra direct pe text, iar pagina se poate transforma apoi în document Word.
- Câmpurile **[DE COMPLETAT]** le completați voi; temeiurile dintre paranteze drepte, de tipul [art. 38], le puteți șterge din versiunea finală.
- Respectați regulile interne înainte de a atașa documente confidențiale.

### Probleme frecvente

| Problemă | Ce faceți |
| --- | --- |
| Nu apare **New agent** | Creați agenții din browser sau din Teams; dacă nu apare nici acolo, cereți administratorului să activeze agenții |
| Un URL nu e acceptat | Adresele trebuie să aibă cel mult două niveluri și fără parametri după `?`, maximum 4; cele de mai sus respectă regulile |
| Răspunsul nu citează articolul sau inventează detalii | Atașați `Pachet_cunostinte_IDD.txt` și repetați cererea |
| Agentul scrie tot documentul deodată și se oprește la jumătate | Scrieți „Continuă de la <ultimul titlu>.”; data viitoare cereți întâi planul |
| Răspunsul nu se încheie cu „CE FACI ACUM” | Scrieți „Încheie cu blocul CE FACI ACUM.”; dacă se repetă, verificați că instrucțiunile au fost lipite integral |
| Fișierul Word nu se mai poate descărca | Fișierele generate rămân disponibile doar în conversația curentă; cereți din nou „Generează fișierul Word.” |
| Răspunsurile diferă de la o zi la alta | În Basic accesul la model e standard, nu prioritar; repetați cererea sau testați în afara orelor aglomerate |

### Actualizarea agenților

Când norma apare în Monitorul Oficial sau când repository-ul primește o versiune nouă, deschideți fiecare agent în modul de editare, înlocuiți textul din **Instructions** cu fișierul nou, salvați și repetați testele.

Surse Microsoft: [Refer to specific files](https://support.microsoft.com/en-us/microsoft-365-copilot/refer-to-specific-files-and-more-in-microsoft-365-copilot), [Agent Builder](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder), [Build agents](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-build-agents), [Add knowledge sources](https://learn.microsoft.com/en-us/microsoft-365-copilot/extensibility/agent-builder-add-knowledge).

## Documentele oficiale

13 PDF-uri sunt incluse în `documente/oficiale/` și au fost citite integral la verificarea din 21.12.2026. Celelalte 11 (în principal documentele ASF în vigoare) se descarcă direct de la sursă, din link-urile din [REGISTRU.md](documente/oficiale/REGISTRU.md).

Documentele aparțin emitenților lor; verificați versiunea curentă pe site-ul oficial.

## Actualizare

La publicarea normei în Monitorul Oficial trebuie verificate numerotarea articolelor și termenele, apoi actualizate instrucțiunile agenților, pachetul de cunoștințe și auditul.
