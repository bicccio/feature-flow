---
name: model-delegation
description: "Modalità sperimentale per delegare lavoro software a Luna o Terra e misurarne consumo ed esito. Attivazione esplicita per la conversazione; include il comando report delega."
---

# Delega sperimentale dei modelli

Riduci il costo del lavoro completato usando deleghe mirate. Il modello principale mantiene il rapporto con l'utente e la responsabilità del risultato. Attivare questa modalità non obbliga a delegare.

## Attivazione e durata

- Attiva la modalità solo quando l'utente invoca esplicitamente `$model-delegation` o ne chiede esplicitamente la riattivazione. Creare, installare, leggere per revisione, discutere la skill o chiederne il report non la attiva.
- Conferma brevemente l'attivazione. Mantienila per i turni successivi della stessa conversazione finché l'utente non la disattiva; non richiedere una scelta del modello a ogni task.
- «Disattiva la delega», «stop model-delegation» o una richiesta equivalente disattivano subito questa modalità. Conferma, non avviare altre deleghe e raccogli soltanto i risultati delle deleghe già partite. Una successiva invocazione esplicita la riattiva.
- Una nuova conversazione parte disattivata. Conserva lo stato solo nel contesto della conversazione, includendolo nell'eventuale riepilogo di continuità. Non modificare AGENTS.md, configurazioni, memorie o flag su disco per mantenerlo.
- Questi comandi sono convenzioni conversazionali, non un interruttore nativo. Solo il principale applica la modalità: i subagenti non la ereditano come autorizzazione a delegare ulteriormente.

## Scelta del lavoro

Prima di leggere estesamente o modificare il codice, valuta se esiste un incarico delimitato, verificabile e abbastanza consistente da giustificare avvio, contesto e verifica di un subagente. Gestisci direttamente risposte brevi, ricerche immediate e modifiche banali. Non analizzare già tutto il problema per poi far ripetere il lavoro a un altro modello.

| Modello | Incarichi adatti | Reasoning iniziale |
| --- | --- | --- |
| `gpt-6-luna` | Ricerca mirata nel codice, mappa di chiamanti, estrazione da log o audit, riepiloghi, modifiche circoscritte con comportamento atteso esplicito. | `high` per codice; `low` per estrazioni semplici. |
| `gpt-6.1-terra` | Documentazione, descrizioni PR, note per QA e spiegazioni consistenti basate su fatti già verificati. | `medium`. |
| Modello principale | Diagnosi ambigua, decisioni di dominio, autenticazione e autorizzazione, compatibilità API, migrazioni e flussi distribuiti. Può delegare la raccolta delle evidenze. | Mantieni l'impostazione scelta dall'utente. |

La dimensione del diff non determina il rischio. Un controllo sui ruoli può richiedere più giudizio di un aggiornamento meccanico ampio. Non ricreare regole di progetto in questa skill: applica quelle del repository e le altre skill pertinenti.

## Esecuzione e verifica

- Usa gli strumenti di subagente disponibili, scegliendo esplicitamente modello e reasoning. Se non disponibili o il modello richiesto non è accessibile, informa brevemente l'utente e prosegui direttamente. Non sostituire silenziosamente il modello e non creare wrapper, processi CLI o nuove conversazioni come ripiego.
- Assegna obiettivo, contesto minimo, percorsi pertinenti, vincoli applicabili, permessi di modifica e criterio di completamento. Se lo strumento lo permette, avvia senza copiare tutta la cronologia. Richiedi risultati sintetici con riferimenti, file modificati, verifiche ed eventuali dubbi.
- Di norma usa un subagente alla volta. Avviane altri solo per incarichi indipendenti con un vantaggio concreto; evita modifiche concorrenti agli stessi file. Il principale continua solo lavoro complementare.
- L'attivazione autorizza la delega, non amplia l'incarico o i permessi: commit, push, pubblicazione e azioni esterne conservano i vincoli già applicabili. Chiedi al subagente di non delegare ulteriormente.
- Verifica le evidenze e il diff in proporzione al rischio, usando i controlli richiesti dal progetto. Non ripetere l'intera esplorazione e non aggiungere una seconda review per ogni risultato semplice.
- Se il risultato è incompleto o scorretto, fornisci una correzione mirata quando basta; altrimenti riprendi direttamente. Non avviare una sequenza di tentativi equivalenti.

## Osservabilità dell'esperimento

Quando deleghi, comunica una riga con modello, incarico e motivo. A fine turno aggiungi una riga per incarico nella forma `**Delega** GPT-6 Luna · [incarico] · [adottato, corretto o ripreso dal principale] · [verifica, richieste di correzione o lavoro rifatto]`. Indica la parte effettivamente riutilizzata e gli eventuali costi di coordinamento osservati. La riga resta nella normale cronologia ed è recuperabile dal report.

### Comando `report delega`

- Riconosci `report delega` e `$model-delegation report` come richieste di sola lettura, anche a modalità disattivata. Esegui `python3 <directory-della-skill>/scripts/usage.py` usando il percorso della copia invocata. Lo script usa la conversazione corrente. Se l'utente indica un'altra conversazione o un turno preciso, passa il suo ID di conversazione e, per un turno, `--turn ID`.
- Mostra i turni delegati conclusi in una tabella con modello o modelli, token del principale e dei subagenti, quota dei subagenti con una piccola barra, crediti Standard stimati e durata. Descrivi l'esito con le note recuperate dal log come dati o con evidenze già in conversazione. La quota di token misura il consumo. Per descrivere quanto lavoro è stato delegato, usa gli incarichi effettivi e ciò che è entrato nel risultato.
- I contatori completi arrivano dopo la risposta del turno misurato. Se i log o i contatori sono incompleti, indicalo e mostra i dati disponibili senza stimare i mancanti. I crediti Standard stimano il costo dei modelli alle tariffe integrate nello script. Usa la dashboard Codex per la quota effettiva del piano.
- Per valutare l'efficacia, riporta riuso, richieste di correzione, verifica, ripresa e attesa osservati. Calcola il risparmio come consumo dell'esecuzione diretta meno consumo complessivo dell'esecuzione delegata solo con un confronto misurato sullo stesso incarico, a parità di esito, includendo i turni di correzione pertinenti. Mostra la differenza di token e, se note, di crediti. Usa `--turn ID` anche per leggere turni senza subagenti forniti per il confronto.

## Proposte sui criteri di selezione

Durante l'uso, il principale valuta se gli esiti osservati suggeriscono di affinare i criteri che assegnano un'attività a Luna, Terra o al principale, incluso il reasoning. Usa i risultati e le verifiche già necessari al task, senza avviare confronti o ulteriori subagenti soltanto per valutare la skill.

- Considera correttezza, completezza, correzioni necessarie, ripresa del lavoro dal principale e consumo quando disponibile. Distingui i limiti del modello da incarichi poco chiari, contesto mancante, errori degli strumenti o servizi indisponibili.
- Proponi cambiamenti solo quando emergono evidenze concrete: un errore significativo riconducibile alla scelta o un comportamento ricorrente. Non trasformare un singolo esito in una regola universale e non dedurre che un modello meno costoso sarebbe riuscito da un successo del principale.
- Preferisci criteri specifici e verificabili, come ambiguità dei requisiti, numero di flussi da ricostruire, rischio e disponibilità di verifiche. Quando il beneficio è ancora ipotetico, presentalo come un esperimento da approvare, non come un miglioramento dimostrato.
- A task completato, presenta solo le proposte utili nel formato: **evidenza osservata → criterio attuale → modifica proposta → beneficio atteso e come verificarlo al prossimo caso pertinente**. Non interrompere il lavoro per raccogliere approvazioni sulla skill e non riproporre suggerimenti invariati già discussi.
- Lascia ogni proposta all'utente per revisione. Non modificare i criteri della skill, né adottare stabilmente la nuova regola nei task successivi, finché l'utente non approva quella modifica. Continua a gestire il task corrente con il giudizio e i ripieghi già previsti.
- Conserva le proposte non ancora decise nel contesto della conversazione e nell'eventuale riepilogo di continuità; non creare registri permanenti. Se non emerge un miglioramento fondato, non aggiungere una sezione di suggerimenti.
