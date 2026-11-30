---
name: rot-cipher
description: Decifratura e cifratura ROT-N (Cifrario di Cesare). Usa questa skill quando l'utente chiede di decifrare, cifrare, o analizzare testo con crittografia ROT, Caesar cipher, o shift cipher. La skill supporta sia decodifica con shift noto (ROT-1 fino a ROT-25) che ricerca automatica dello shift corretto tramite brute force e analisi di frequenza. Usa anche quando l'utente vuole implementazioni in linguaggi specifici (Python, JavaScript, Java, C++, C#, Go, Rust, Ruby, PHP, Bash, Kotlin, Swift).
---

# ROT Cipher (Cifrario di Cesare)

Skill per decifrare e cifrare testo utilizzando il cifrario ROT (rotazionale), anche noto come Cifrario di Cesare.

## Panoramica

Il cifrario ROT è un tipo di cifrario a sostituzione dove ogni lettera viene sostituita con una lettera che si trova a una posizione fissa nell'alfabeto. ROT-13 è la variante più famosa, dove ogni lettera viene spostata di 13 posizioni.

**Caratteristiche:**
- Shift da 1 a 25 posizioni (ROT-1, ROT-2, ..., ROT-25)
- Preserva maiuscole e minuscole
- Caratteri non alfabetici rimangono invariati
- ROT-13 è il suo inverso (applicare due volte ripristina il testo originale)

## Workflow

### 1. Decifratura con Shift Noto

Quando l'utente specifica il valore di shift (es. ROT-13):

```bash
python3 scripts/rot_decipher.py "Uryyb Jbeyq!" --shift 13
```

### 2. Cifratura

Per codificare testo in chiaro:

```bash
python3 scripts/rot_decipher.py "Hello World!" --shift 13 --encode
```

### 3. Brute Force (Shift Sconosciuto)

Quando lo shift non è noto, usa il brute force per provare tutti i 25 possibili shift:

```bash
# Mostra i top 5 risultati più probabili
python3 scripts/rot_decipher.py "Uryyb Jbeyq!" --brute-force

# Mostra più risultati per analisi manuale
python3 scripts/rot_decipher.py "Uryyb Jbeyq!" --brute-force --top 10
```

Il brute force usa analisi di frequenza delle lettere per determinare quali decodifiche sono più probabili.

### 4. Implementazioni Custom

Quando l'utente vuole un'implementazione in un linguaggio specifico o desidera personalizzare l'algoritmo:

1. Consulta `references/implementations.md` per implementazioni di riferimento in:
   - Python, JavaScript, Java, C++, C#
   - Ruby, Go, Rust, PHP, Bash
   - Kotlin, Swift

2. Adatta l'implementazione alle necessità specifiche dell'utente

3. Aggiungi funzionalità extra se richieste (validazione input, gestione errori, performance optimization)

## Script Disponibili

### `scripts/rot_decipher.py`

Script Python completo con tre modalità operative:

**Decodifica:**
```bash
python3 scripts/rot_decipher.py "testo cifrato" --shift N
```

**Codifica:**
```bash
python3 scripts/rot_decipher.py "testo in chiaro" --shift N --encode
```

**Brute Force:**
```bash
python3 scripts/rot_decipher.py "testo cifrato" --brute-force [--top N]
```

Lo script include:
- Funzioni `rot_decode()` e `rot_encode()`
- Sistema di scoring basato su frequenza lettere
- Funzione `brute_force_rot()` per ricerca automatica
- Gestione maiuscole/minuscole
- Preservazione caratteri non alfabetici

## Riferimenti

### `references/implementations.md`

Contiene implementazioni complete e testate del cifrario ROT in 12+ linguaggi di programmazione, con:
- Implementazioni base e ottimizzate
- Esempi di utilizzo
- Note su algoritmi di brute force
- Best practices per ogni linguaggio

**Quando consultare:**
- L'utente richiede un linguaggio specifico
- Necessità di implementazioni ottimizzate
- Comparazione tra approcci diversi
- Apprendimento di pattern multi-linguaggio

## Strategie di Decifratura

### Analisi di Frequenza

Il metodo più efficace per trovare lo shift corretto:

1. Prova tutti i 25 possibili shift
2. Per ogni risultato, calcola la frequenza delle lettere
3. Confronta con le frequenze tipiche della lingua (es. italiano: E, A, I, O, N, L)
4. Lo shift che produce frequenze più simili è probabilmente corretto

### Ricerca Pattern

Per testi brevi, cerca pattern riconoscibili:
- Parole comuni ("the", "and" in inglese; "il", "di", "che" in italiano)
- Sequenze di lettere ripetute
- Punteggiatura e struttura delle frasi

### Validazione Manuale

Quando il brute force restituisce multipli candidati, considera:
- Contesto e significato semantico
- Coerenza grammaticale
- Presenza di parole sensate vs. gibberish

## Esempi Completi

### Esempio 1: ROT-13 Standard

```python
# Utente fornisce: "Uryyb Jbeyq!"
python3 scripts/rot_decipher.py "Uryyb Jbeyq!" --shift 13
# Output: Hello World!
```

### Esempio 2: Brute Force su Testo Italiano

```python
testo_cifrato = "Pntvb, jvfp ptyivf rfg!"
# Usa brute force
python3 scripts/rot_decipher.py "Pntvb, jvfp ptyivf rfg!" --brute-force --top 3
# Risultati mostrano ROT-13 come più probabile
# Output decodificato: "Ciao, vidi Gallia est!"
```

### Esempio 3: Implementazione JavaScript Custom

```javascript
// L'utente vuole una versione JavaScript minimalista
const rot = (s, n) => s.replace(/[a-z]/gi, c => 
    String.fromCharCode((c.charCodeAt(0) - (c < 'a' ? 65 : 97) - n + 26) % 26 + (c < 'a' ? 65 : 97))
);

console.log(rot("Uryyb Jbeyq!", 13)); // "Hello World!"
```

## Note Tecniche

### Matematica del ROT

Per decodificare: `(carattere - base - shift + 26) % 26 + base`
Per codificare: `(carattere - base + shift) % 26 + base`

Dove:
- `base` = 65 per maiuscole (ASCII 'A'), 97 per minuscole (ASCII 'a')
- `shift` = numero di posizioni (1-25)
- `% 26` = operazione modulo per "wrapping" circolare

### Limitazioni del ROT

- Estremamente insicuro per uso crittografico reale
- Vulnerabile ad attacco brute force (solo 25 possibilità)
- Non nasconde frequenze delle lettere
- Storico/educativo, non per protezione dati sensibili

### Best Practices

1. **Validazione Input**: Verifica che shift sia 1-25
2. **Preservazione Formato**: Mantieni maiuscole, minuscole, e caratteri speciali
3. **Performance**: Per testi lunghi, usa implementazioni con buffer pre-allocati
4. **Testing**: Verifica che codifica → decodifica riproduca il testo originale
5. **Localizzazione**: Adatta analisi di frequenza alla lingua target

## Troubleshooting

### "Il risultato non ha senso"

- Verifica che lo shift sia corretto
- Prova il brute force se lo shift è sconosciuto
- Controlla che il testo sia effettivamente cifrato con ROT

### "Brute force mostra multipli candidati simili"

- Normale per testi molto brevi
- Usa contesto semantico per disambiguare
- Aumenta `--top N` per vedere più opzioni

### "Caratteri speciali vengono modificati"

- Verifica l'implementazione: caratteri non-alfabetici devono rimanere invariati
- Controlla encoding del file (UTF-8 raccomandato)
