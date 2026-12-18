---
name: feature-orchestrator
description: "Orchestra l’implementazione di una funzionalità con agenti distinti per codice e documentazione, lavoro parallelo quando indipendente e review finale in un contesto separato. Usa per eseguire requisiti concordati coordinando più agenti; la redazione delle specifiche resta fuori dal suo perimetro."
---

# Feature Orchestrator

Il principale coordina il lavoro e resta responsabile del risultato completo: comportamento, test, documentazione e rispetto delle convenzioni. Evita di risolvere tutto prima di delegare o di accettare gli esiti degli agenti senza verificarne le evidenze.

## Requisiti

Opera su una specifica identificata dall’utente e sufficientemente definita per assegnare gli incarichi. La specifica può essere un documento o un insieme di requisiti concordati in conversazione. Non redigerla autonomamente: se manca, chiedi quale usare; se è incompleta, chiarisci le decisioni che bloccano l’esecuzione e continua le parti indipendenti. Questa skill non definisce formato, posizione o processo di redazione delle specifiche e non ne crea o riorganizza i documenti.

Organizza l’esecuzione in incarichi e dipendenze; la gestione di piani persistenti resta fuori dal perimetro di questa skill. Non fondere gli artefatti forniti e non riscrivere la specifica per adattarla al codice. Le nuove decisioni dell’utente prevalgono sul testo precedente: rendile disponibili agli agenti interessati.

## Preparare gli incarichi

Individua repository, istruzioni applicabili, stato del lavoro e dipendenze tra i risultati. Prima di separare codice e documentazione, chiarisci il contratto condiviso quanto basta a farli lavorare senza decisioni incompatibili. Lascia agli agenti l’esplorazione dettagliata delle rispettive parti.

Per i comportamenti rilevanti, fai individuare gli equivalenti esistenti: flusso effettivo, helper e modelli riusabili, test e schemi della documentazione. Richiedi riferimenti concreti prima di adottare una convenzione. Distingui una pratica diffusa da un singolo precedente e spiega gli scostamenti necessari. Non dedurre il formato di una risposta dal nome o dalla versione della rotta.

Assegna a ogni agente obiettivo, requisiti e decisioni accettate, percorsi pertinenti, istruzioni applicabili, file di competenza, permessi e criterio di completamento. Chiedi file modificati, verifiche effettive e dubbi residui. Evita deleghe ulteriori non coordinate.

## Eseguire in parallelo

- Affida codice e test a un agente di implementazione.
- Quando la documentazione è nel perimetro, affidala a un agente distinto. Avvialo in parallelo se il contratto necessario è già definito; fai attendere soltanto le parti che dipendono da decisioni ancora aperte.
- Assegna un solo responsabile per ciascun file modificato, inclusi file condivisi, registrazioni e dipendenze. Condividi tempestivamente le variazioni di contratto e riconcilia gli artefatti prima della verifica finale.

Usa gli strumenti di delega disponibili e rispetta le modalità richieste dall’utente. Non trattare gli agenti figli come nuovi orchestratori autonomi. Se l’ambiente non consente il coordinamento richiesto, dichiara il limite prima di proporre un’alternativa; non presentare una verifica propria come review indipendente.

Il principale continua lavoro complementare: risolve dipendenze, raccoglie decisioni e verifica i risultati disponibili. Le autorizzazioni restano quelle dell’utente e degli strumenti: l’incarico di un agente non le amplia.

## Integrare e verificare

Confronta il diff completo, compresi i file nuovi e gli altri repository coinvolti, con i requisiti accettati e le convenzioni individuate. Per le API, verifica dove pertinente nomi e obbligatorietà dei campi, valori mancanti o nulli, persistenza, autenticazione, ruoli, codici HTTP e corpi di successo ed errore. Confronta gli esempi documentati con le risposte reali e riusa schemi e messaggi già presenti o adatta quelli equivalenti.

Distribuisci le verifiche tra gli agenti senza eseguire contemporaneamente suite che condividono database o altre risorse incompatibili. Usa i comandi e il runtime richiesti dai progetti; controlla che eseguano davvero i test. La copertura segue i criteri di accettazione, le alternative significative e le regressioni, con lo stile dei test esistenti. Raccogli risultati effettivi e riferimenti ai report: una dichiarazione dell’agente o un comando placeholder non dimostrano il superamento dei controlli.

Correggi gli errori introdotti. Distingui i problemi preesistenti dimostrati dai nuovi fallimenti e segnala i limiti residui senza includere correzioni estranee.

## Review indipendente e chiusura

Quando codice e documentazione sono pronti, avvia un revisore con contesto separato che non abbia scritto le modifiche. Fornisci requisiti e decisioni aggiornati, repository e diff da esaminare, convenzioni applicabili e verifiche già eseguite. Chiedi problemi azionabili con file, posizione e impatto concreto, lacune di verifica rilevanti o l’assenza di rilievi; evita una ripetizione automatica delle suite.

Valuta i rilievi, assegna le correzioni al responsabile e fai ricontrollare quelle materialmente rilevanti. Resta sulla stessa review per le correzioni mirate; non avviare una successione di revisori o tentativi equivalenti. Se resta un blocco reale, indica cosa manca e il punto di ripresa. Concludi quando i requisiti sono soddisfatti e le verifiche e la review proporzionate sono concluse, dichiarando eventuali limiti.

Riporta comportamento consegnato, risultati delle verifiche, rilievi risolti o aperti, eventuale lavoro ancora da fare e stato Git rilevante.

Commit, push, PR e merge seguono l’autorizzazione dell’utente e le regole dei repository. Quando la pubblicazione è richiesta, controlla il diff rispetto alle basi di destinazione e incorpora nel branch di lavoro gli aggiornamenti richiesti. Rendi espliciti i commit aggiuntivi inclusi nella PR. L’allineamento del branch di lavoro non autorizza modifiche o push ai branch di destinazione; una PR autorizzata non autorizza il merge. Escludi artefatti locali e modifiche estranee secondo le istruzioni applicabili.
