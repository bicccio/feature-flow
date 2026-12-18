# Feature Flow

Plugin personale per collegare una specifica fornita dall’utente, un piano persistente e l’esecuzione coordinata degli item. Contiene quattro skill: `workflow`, `feature-workplan`, `feature-orchestrator` e `model-delegation`.

## Workflow

1. Indica la specifica da usare.
2. Chiedi al workflow di trasformarla in un workplan. Il piano collega la specifica e i requisiti pertinenti agli item.
3. Chiedi esplicitamente l’esecuzione con orchestrator per gli item scelti. In questa fase si attiva anche model-delegation, senza un secondo comando.
4. Il principale aggiorna il piano con esito, blocchi e ripresa.

Entrare nel workflow o approvare il piano non avvia orchestrator. La disattivazione esplicita della delega prevale sull’attivazione congiunta. Le autorizzazioni del repository per Git e azioni esterne restano applicabili.

```text
$feature-flow:workflow prepara il piano dalla specifica docs/specs/notifiche.md
```

Nella stessa conversazione:

```text
Usa orchestrator per WP-02 e WP-03 del piano .agent-workplans/notifiche.md
```

Per riprendere in una nuova conversazione:

```text
$feature-flow:workflow usa orchestrator per WP-02 del piano .agent-workplans/notifiche.md
```

## Skill singole

Le skill operative non dipendono dalla skill workflow e si possono invocare direttamente:

```text
$feature-flow:feature-workplan aggiorna il piano X
$feature-flow:feature-orchestrator implementa la specifica X
$feature-flow:model-delegation
$feature-flow:model-delegation report
```

Fuori dal workflow, invocare una skill operativa non attiva le altre. Le tre skill operative sono incluse senza modifiche alle istruzioni e alle policy originali. Soltanto la nuova skill workflow aggiunge le regole di composizione e ha `allow_implicit_invocation: false`.

## Pacchetto e installazione

Il plugin usa il manifest portabile `plugins/feature-flow/plugin.json` e il catalogo `.agents/plugins/marketplace.json`. Non richiede MCP, hook o una configurazione globale del workflow.

Dal client Codex locale:

```sh
codex plugin marketplace add git@github-bicccio:bicccio/feature-workflow.git --ref main
codex plugin add feature-flow@bicccio-local
```

Il repository GitHub è privato: serve un accesso SSH personale autorizzato. Su questa macchina l’alias `github-bicccio` seleziona la chiave di `bicccio`; su altre macchine usa un alias equivalente o l’URL SSH appropriato. `bicccio-local` è il nome del catalogo, anche quando viene scaricato da GitHub.

Per lo sviluppo puoi registrare invece il checkout locale eseguendo `codex plugin marketplace add .` dalla radice del repository. Il percorso `./plugins/feature-flow` nel catalogo individua il pacchetto all’interno del repository scaricato.

Le tre skill operative si installano tramite il plugin. Dopo aver verificato l’identità dei file, le precedenti copie autonome sono state rimosse e le relative voci di disabilitazione eliminate dalla configurazione. Non installarle nuovamente nelle directory delle skill personali. Restano richiamabili singolarmente con i comandi qualificati mostrati sopra. Riavvia il client dopo la migrazione.

Il sorgente mantenuto è `plugins/feature-flow/` in questa directory; è l’unico punto in cui aggiornare queste skill. Dopo commit e push, aggiorna il catalogo con `codex plugin marketplace upgrade bicccio-local` e reinstalla il plugin tramite il client. La cache è la copia installata gestita da Codex.

## Verifica della prima installazione

Il 18 dicembre 2026 la CLI Codex ha installato e riconosciuto Feature Flow 0.1.0 come abilitato. Le quattro skill superano la validazione del formato; il confronto ricorsivo delle tre skill operative installate con le cartelle originali prima della loro rimozione non mostra differenze. La prova di installazione è stata eseguita prima con un profilo temporaneo isolato, poi nel profilo personale. `publish-pr-and-monitor-qa` resta disabilitata. Non sono state eseguite implementazioni o deleghe reali come test.

`model-delegation/scripts/usage.py` conserva il report locale della skill originale: legge i log Codex solo quando chiedi il report e non invia dati in rete. Il pacchetto non contiene una licenza globale; la licenza MIT originale di feature-workplan è conservata nella sua directory.
