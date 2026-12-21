# Audit de proiectare: agenții IDD în Copilot Chat (Basic)

Situația la 21.12.2026

> **Notă:** acest audit descrie versiunea 1.2, cu agenți de întrebări ([tag-ul v1.2](https://github.com/crnudal/idd-ro-agenti/tree/v1.2)). Versiunea 2.0, cu agenți care redactează și corectează documente, păstrează aceleași limite ale platformei și aceleași setări; diferențele sunt descrise în [README](../../README.md) și în `agenti/copilot-basic/00_CITESTE_INTAI.txt`.

## Verdict

Un singur agent IDD nu încape în Copilot Chat (Basic): instrucțiunile au maximum 8.000 de caractere, iar baza de cunoștințe a agentului inițial are peste 20.000. Soluția este împărțirea în trei agenți specializați, fiecare sub 8.000 de caractere, plus un pachet de cunoștințe pe care utilizatorul îl atașează în conversație când e nevoie de detalii.

- **Contextul modelului nu este problema.** Microsoft nu publică dimensiunea ferestrei de context pentru Copilot Chat, dar constrângerea reală este limita de 8.000 de caractere a instrucțiunilor.
- **Fișierele de cunoștințe nu sunt disponibile în varianta Basic** fără facturare contorizată activată de administrator. Rămân disponibile instrucțiunile, căutarea web limitată la 4 site-uri, interpretorul de cod și atașarea de fișiere în conversație.
- **Fiecare agent încheie răspunsul cu o verificare a contextului:** suficient, parțial sau insuficient, ce lipsește și dacă e nevoie de încă o iterație.
- **Este nevoie de încă o iterație, în două momente:** după testarea celor 14 întrebări de verificare direct în Copilot, apoi obligatoriu când norma ASF apare în Monitorul Oficial, pentru că articolele se pot renumerota.

## Ce permite Copilot Chat (Basic)

Agenții construiți doar din instrucțiuni și site-uri publice sunt incluși în Copilot Chat (Basic) și sunt disponibili implicit. Orice sursă din datele companiei sau fișier încărcat ca „cunoștință” cere licența Microsoft 365 Copilot sau facturare contorizată, care e oprită implicit.

| Element | Situația în Basic, fără facturare contorizată | Ce înseamnă pentru agentul IDD |
| --- | --- | --- |
| Instrucțiuni | Disponibile, maximum 8.000 de caractere | Aici stă tot ce trebuie să știe agentul fără căutare |
| Nume și descriere | Maximum 30, respectiv 1.000 de caractere | Nume scurte, descriere orientată pe sarcini |
| Căutare web limitată la site-uri publice | Disponibilă: maximum 4 adrese, cel mult două niveluri în profunzime, fără parametri | asfromania.ro, eur-lex.europa.eu, eiopa.europa.eu, europarl.europa.eu |
| Interpretor de cod | Disponibil | Calculează exact termenele T + 3/6/12 luni |
| Fișiere încărcate ca cunoștințe permanente | Indisponibile | Pachetul de cunoștințe nu poate fi „integrat” în agent |
| SharePoint, OneDrive, conectori | Indisponibile | Documentele interne nu pot fi sursă permanentă |
| Fișiere atașate în conversație | Disponibile; conținutul e tratat ca text lipit în mesaj | Pachetul de cunoștințe și documentele interne se atașează la nevoie |
| Model | Familia GPT-5.x, ales automat de Copilot; GPT-5.6 e modelul preferat în Microsoft 365 Copilot din 09.07.2026; utilizatorii Basic au acces standard, nu prioritar | Calitatea poate varia în perioadele aglomerate |
| Fereastra de context a modelului | Nepublicată de Microsoft | Nu e constrângerea dominantă; limita de 8.000 de caractere este |
| Opțiunea „Folosește doar sursele specificate” | Prioritizează sursele alese, dar nu blochează cunoștințele generale ale modelului | Regulile anti-inventare din instrucțiuni rămân necesare |

Dacă administratorul activează facturarea contorizată, agentul poate primi până la 20 de fișiere încărcate ca cunoștințe permanente. Atunci pachetul de cunoștințe și PDF-urile oficiale pot fi integrate direct în agenți.

## Arhitectura recomandată

Trei agenți specializați împărt două resurse disponibile în Basic: căutarea pe patru site-uri oficiale și interpretorul de cod. Pentru detalii folosesc fișiere atașate de utilizator în conversație, pentru că fișierele de cunoștințe permanente nu sunt disponibile.

![Arhitectura agenților IDD în Copilot Chat (Basic)](img/arhitectura_agenti_copilot.png)

Utilizatorul alege agentul după tipul întrebării; agentul consultă resursele comune doar când instrucțiunile nu ajung, apoi răspunde și spune la final dacă a avut destul context.

## Cei trei agenți

Fiecare agent are o singură sarcină principală, ca să folosească cele 8.000 de caractere pentru detalii, nu pentru reguli generale. Toți trei au aceleași reguli de bază, aceleași 4 site-uri oficiale și aceeași verificare a contextului la final.

| Agent | Sarcina | Ce conțin instrucțiunile | Când se atașează ceva |
| --- | --- | --- | --- |
| IDD-RO Ghid și calendar | Întrebări despre cadru, obligațiile asigurătorului, termene, calendar din data T, monitorizarea schimbărilor | Cadrul în vigoare, categoriile de distribuitori, obligațiile pe articole, termenele din art. 64, nivelul UE, punctele deschise | Pachetul de cunoștințe, pentru tabele complete și surse |
| IDD Viață UL-IL | Impactul pentru un asigurător de viață cu unit-linked și index-linked | Canalul bancar (art. 24), consultanța (art. 31), proiecția (art. 30), vânzarea online, indicatorii de guvernanță (art. 18), MGA, RIS, PRIIPs, EIOPA | Fișa produsului sau pachetul de cunoștințe |
| IDD Analiză decalaj | Compară un document intern cu cerințele | 20 de cerințe codificate R01–R20, pașii analizei, formatul tabelului, impactul IT al reîncadrării | Documentul intern, obligatoriu |

**Setări comune:** căutarea pe toate site-urile e oprită; căutarea e limitată la asfromania.ro, eur-lex.europa.eu, www.eiopa.europa.eu și www.europarl.europa.eu; „Folosește doar sursele specificate” e pornită; interpretorul de cod e pornit, generatorul de imagini e oprit.

Numele, descrierile și câte patru întrebări de pornire pentru fiecare agent sunt în fișierul Configurare\_agenti.txt.

## Bugetul de caractere

Cei trei agenți folosesc între 80% și 91% din limita de 8.000 de caractere, lăsând o rezervă de cel puțin 700 de caractere fiecare pentru actualizarea de după publicarea normei. Agentul inițial, într-o singură bucată, ar fi avut nevoie de 2,7 ori limita.

| Componentă | Caractere | Din limita de 8.000 | Rezervă |
| --- | --- | --- | --- |
| IDD-RO Ghid și calendar | 7.270 | 91% | 730 |
| IDD Viață UL-IL | 6.903 | 86% | 1.097 |
| IDD Analiză decalaj | 6.418 | 80% | 1.582 |
| Agentul inițial, ca un singur agent | 21.551 | 269% | nu încape |
| Pachetul de cunoștințe (se atașează în conversație) | 13.987 | nu intră în limită | – |

Caracterele au fost numărate pe fișierele finale, cu tot cu diacritice și rânduri noi. Împreună, instrucțiunile unui agent și pachetul atașat au cel mult 21.300 de caractere, adică în jur de 7.000 de tokeni (estimare). Asta e mult sub orice fereastră de context realistă pentru modelele GPT-5.x, deci contextul modelului nu limitează agenții.

## Auto-verificarea contextului

Fiecare răspuns se încheie cu un paragraf fix care spune dacă agentul a avut destul context și dacă e nevoie de încă o iterație. Exemplu:

> Verificare context: Parțial. Lipsește: textul final al normei și data publicării T. Iterație nouă: Da – atașați Pachet\_cunostinte\_IDD.txt sau verificați după publicarea în Monitorul Oficial.

| Nivel | Când îl folosește agentul |
| --- | --- |
| Suficient | Tot răspunsul vine din instrucțiuni, din fișierele atașate sau din surse oficiale găsite |
| Parțial | O parte vine din presă sau din cunoștințe generale, ori fișierul atașat pare trunchiat |
| Insuficient | Lipsește textul final, documentul intern sau o sursă oficială |

„Iterație nouă: Da” apare în trei situații: utilizatorul trebuie să atașeze un fișier, trebuie să dea data publicării T sau norma a apărut după 21.12.2026 și instrucțiunile trebuie actualizate. Agentul de analiză de decalaj mai marchează „Parțial” când unele cerințe rămân „Neclar”.

Verificarea e o auto-evaluare a modelului, nu o măsurătoare tehnică: Copilot nu îi arată agentului cât din fereastra de context a folosit. Ea semnalează bine lipsa unei surse, dar nu poate detecta sigur o trunchiere făcută de platformă. De aceea testele T10 și T11 verifică exact aceste cazuri.

## Pași de instalare în Agent Builder

Fiecare agent se creează manual, în aproximativ 5 minute, din fișierele pachetului. Modul de configurare manuală e mai sigur decât descrierea în limbaj natural, pentru că Agent Builder ar rescrie instrucțiunile.

1. Deschideți Microsoft 365 Copilot (m365.cloud.microsoft/chat) cu contul de serviciu.
2. Alegeți „New agent” în panoul din stânga, apoi „Skip to configure”.
3. Completați Name și Description din Configurare\_agenti.txt.
4. Copiați integral fișierul de instrucțiuni (A1, A2 sau A3) în câmpul Instructions.
5. La Knowledge adăugați cele 4 site-uri, opriți căutarea pe toate site-urile și porniți „Folosește doar sursele specificate”.
6. La Capabilities porniți interpretorul de cod.
7. Adăugați cele 4 întrebări de pornire și apăsați Create.
8. Rulați cele 4 teste ale agentului din Teste\_agenti.txt, fiecare într-o conversație nouă.

Dacă „New agent” nu apare, probabil administratorul a dezactivat crearea de agenți pentru conturile Basic; aceasta e o setare la nivelul organizației, nu una personală.

## Testare și plan de iterații

Versiunea 1.2 e gata de instalat, dar nu a putut fi testată direct în Copilot; prima iterație obligatorie este rularea celor 14 teste. A doua iterație obligatorie vine la publicarea normei în Monitorul Oficial.

| Iterație | Când | Ce se face | Criteriu de încheiere |
| --- | --- | --- | --- |
| 1.2 – instalare | Acum | Se creează cei trei agenți; se rulează testele T1–T14 | 13–14 teste trecute |
| 1.3 – corecții | După teste, dacă trec între 10 și 12 | Se adaugă reguli scurte pentru punctele ratate, în rezerva de caractere | Testele ratate trec |
| 1.4 – reașezare | Dacă trec sub 10 teste | Detaliile ratate se mută din pachet în instrucțiuni, în locul secțiunilor rar folosite | Tot setul trece |
| 2.0 – norma finală | La publicarea în M.Of. | Se verifică numerotarea și termenele, se înlocuiește „proiect” cu „în vigoare”, se calculează datele T+n | Tot setul trece, cu articolele noi |
| 2.x – UE | La un nou vot RIS sau la publicarea regulamentului PRIIPs în JO | Se actualizează secțiunile UE din A1, A2 și pachet | T8 și T4 trec cu noile date |
| Opțional – licență | Dacă administratorul activează facturarea contorizată | Pachetul și PDF-urile oficiale devin cunoștințe permanente (până la 20 de fișiere); instrucțiunile se pot scurta | Tot setul trece fără atașamente |

Testele sunt în Teste\_agenti.txt, cu răspunsul așteptat pentru fiecare. Testul T9 include un document de test cu patru greșeli cunoscute, ca agentul de analiză de decalaj să poată fi verificat fără documente interne.

## Riscuri și limite

Cel mai mare risc este ca modelul să completeze din cunoștințele generale ce nu găsește în instrucțiuni, pentru că în Basic nu se pot bloca complet. Regulile anti-inventare, verificarea contextului și testele reduc riscul, dar nu îl elimină.

| Risc | Efect | Măsură |
| --- | --- | --- |
| Cunoștințe generale amestecate cu sursele | Răspunsuri plauzibile, dar fără bază în normă | Reguli „nu inventa”, citarea articolului, verificarea contextului, testele T3 și T5 |
| Baza de cunoștințe înghețată la 21.12.2026 | Răspunsuri depășite după publicarea normei | Căutare pe cele 4 site-uri; iterația 2.0 obligatorie |
| Căutarea limitată poate rata PDF-urile ASF | Agentul spune că nu a găsit o sursă | Se atașează PDF-ul oficial în conversație |
| Atașamentele nu se păstrează între conversații | Pachetul trebuie atașat din nou | Instrucțiunile cer explicit atașarea când lipsesc detalii |
| Acces standard, nu prioritar | Calitate și viteză variabile la vârf de trafic | Repetați întrebarea; testele se rulează în afara orelor aglomerate |
| Documente interne atașate | Expunerea unor date confidențiale | Contul de serviciu are protecția datelor de tip enterprise, dar se respectă regulile interne |
| Interpretare juridică | Decizii luate doar pe baza agentului | Agenții nu dau opinii juridice definitive și trimit la Juridic |

Versiunea 1.2 vine după citirea integrală a textului proiectului și corectează: data de 01.02.2027 e termenul de conformare cu art. 24 pentru foștii agenți afiliați; cele 6 luni din art. 64 alin. (10) privesc intermediarii, nu asigurătorii; MGA e mandatat pentru subscriere sau pentru cel puțin două activități externalizate; art. 16 alin. (17) privește personalul distribuitorului; băncile sunt intermediari principali sau multiagenți, fără plafon de 5 asigurători. Detaliile sunt în [raportul de verificare](Verificare_agenti_vs_documente.md).

## Surse

Paginile Microsoft deschise pentru limitele platformei, actualizate în noiembrie–decembrie 2026; conținutul IDD vine din auditul anterior și din proiectul ASF.

- [Microsoft Learn – Agent capabilities and licensing models](https://learn.microsoft.com/en-us/plugins/prerequisites) (actualizat 15.12.2026): ce funcționează fără facturare contorizată
- [Microsoft Learn – Add knowledge sources in Agent Builder](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-add-knowledge) (actualizat 15.12.2026): 4 site-uri, 20 de fișiere, tipuri de fișiere, „doar sursele specificate”
- [Microsoft Learn – Build agents with Agent Builder](https://learn.microsoft.com/microsoft-365-copilot/extensibility/agent-builder-build-agents): limitele de 30, 1.000 și 8.000 de caractere
- [Microsoft Learn – Manage agents in Copilot Chat](https://learn.microsoft.com/en-us/Copilot/manage-agents-copilot-chat) (actualizat 10.11.2026): agenții cu instrucțiuni și site-uri publice, incluși în Basic
- [Microsoft Learn – Copilot Studio quotas and limits](https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-quotas)
- [Microsoft Tech Community – GPT-5.6 in Microsoft 365 Copilot](https://techcommunity.microsoft.com/blog/microsoft365copilotblog/available-today-openai’s-gpt-5-6-in-microsoft-365-copilot/4533152) (09.07.2026)
- [Microsoft Tech Community – GPT-5.5 Instant, acces standard pentru Copilot Chat](https://techcommunity.microsoft.com/blog/microsoft365copilotblog/available-today-gpt-5-5-in-microsoft-365-copilot/4517084) (07.05.2026)
- [Microsoft Q&A – Copilot Chat Basic și fișierele încorporate](https://learn.microsoft.com/en-us/answers/questions/6094129/clarification-required-copilot-chat-basic-licensin) (07.12.2026, răspuns din comunitate)
- [ASF – Proiect de Normă privind distribuția de asigurări](https://asfromania.ro/uploads/articole/attachments/6b23b51c71be2468985973.pdf) (17.12.2026): articolele folosite de agenți, reverificate pe 21.12.2026
