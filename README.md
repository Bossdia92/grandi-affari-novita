# Grandi Affari · novità

Da questa cartella il gioco **Grandi Affari** (dalla versione 6.1) prende da solo le attività e i negozi nuovi, senza aggiornare l'app.

- Il file letto dal gioco è `novita.json`. Il gioco lo controlla ogni mezz'ora mentre si gioca.
- In `novita.json` ci sono solo descrizioni. Le voci sbagliate vengono scartate.
- Dalla versione 6.2 il gioco aggiorna anche se stesso: `versione.json` dice qual è l'ultima versione e la cartella `gioco` contiene il file, cifrato. Il gioco accetta solo file creati con la sua chiave, che qui non c'è.
- La cartella è pubblica: non va messo niente di personale.

## Come si aggiunge un'attività

Si aggiunge una voce in `attivita` e si aggiorna `data` in cima al file. Se la data è più vecchia di quella già scaricata, il gioco ignora il file.

| Campo | Valori |
|---|---|
| `id` | nome unico: lettere minuscole, numeri e trattini |
| `nome`, `emoji`, `testo`, `storia`, `fine` | i testi mostrati |
| `modo` | `percorso`, `gara`, `raccolta`, `semina`, `consegne`, `foto`, `discesa` |
| `ambiente` | `prato`, `citta`, `bosco`, `campagna`, `medit`, `neve`, `deserto`, `savana`, `giungla`, `spiaggia`, `mare`, `steppa` |
| `mezzo` | `piedi`, `quad`, `jeep`, `cavallo`, `dromedario`, `slitta`, `barca`, `kayak`, `bici`, `sci`, `gommone`, oppure uno nuovo: `{"velocita": 12, "forma": [...], "sella": [x, y, z, "s"]}` (la sella dice dove sta il personaggio: `s` seduto, `c` a cavallo, `p` in piedi, `k` gambe distese, `b` in bici) |
| `quanti` | da 3 a 14 tappe o oggetti |
| `cosa` | `nome`, `plurale`, `emoji` e una `forma` pronta oppure `pezzi` |
| `addobbi` | `bandierine`, `gazebo`, `palco`, `abetenatale`, `pupazzo`, `arco`, `lampioni`, `castello`, `falo`, `tavoli`, `segnale`, `casetta`, `telescopio` |
| `notte`, `fuochi` | `true` o `false` |
| `dal`, `al` | `MM-GG` ogni anno, oppure `AAAA-MM-GG` una volta sola |
| `dove` | facoltativo: `{"paese": "IT", "lat": 44.4, "lon": 8.9, "nome": "Genova"}` |

I pezzi 3D sono liste: `["b", larghezza, altezza, profondità, "#colore", x, y, z]` (scatola), `["s", raggio, ...]` (palla), `["c", raggio sopra, raggio sotto, altezza, ...]` (cilindro), `["k", raggio, altezza, ...]` (cono), `["t", raggio, spessore, ...]` (anello).

## Come si aggiunge un negozio

Una voce in `negozi`: `id`, `nome`, `emoji`, `colore`, `livello`, `licenza`, `costo`, `prezzo`, `richiesta`, `banco` (`vase`, `giftstand`, `crates`, `fryer`, `bookcase`, `winerack`), `pezzi`, `merce`, tre `prodotti`.

## I film in sala

`cinema` è la lista dei film usciti o in uscita nei cinema italiani: `["Titolo italiano", "AAAA-MM-GG", "Genere"]`, con la data di uscita italiana. Il gioco li mostra dal giorno di uscita per 38 giorni; se un film resta di più si aggiunge una quarta voce con l'ultimo giorno. Quelli con data futura vanno in «Prossimamente». Solo film e date trovati su fonti vere.

## Regole per chi aggiunge

- Non togliere mai un negozio: qualcuno potrebbe averlo aperto.
- Prima di salvare: `python3 controlla.py` deve dire `TUTTO OK`.
- Non toccare `versione.json` e le cartelle `gioco` e `voce`: servono all'app.
- Niente marchi, personaggi famosi o persone vere (i titoli dei film in `cinema` vanno bene). Testi brevi, in italiano semplice.
