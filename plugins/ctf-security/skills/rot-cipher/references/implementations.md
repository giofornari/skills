# ROT Cipher - Implementazioni Multi-Linguaggio

Questo documento fornisce implementazioni di riferimento del cifrario ROT in vari linguaggi di programmazione.

## Python

### Implementazione Base

```python
def rot_decode(text, shift):
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            decoded = chr((ord(char) - base - shift) % 26 + base)
            result.append(decoded)
        else:
            result.append(char)
    return ''.join(result)

# Uso
print(rot_decode("Uryyb Jbeyq!", 13))  # Output: Hello World!
```

### Con Modulo String

```python
import string

def rot13(text):
    rot13_trans = str.maketrans(
        string.ascii_lowercase + string.ascii_uppercase,
        string.ascii_lowercase[13:] + string.ascii_lowercase[:13] +
        string.ascii_uppercase[13:] + string.ascii_uppercase[:13]
    )
    return text.translate(rot13_trans)
```

## JavaScript

### Implementazione Standard

```javascript
function rotDecode(text, shift) {
    return text.split('').map(char => {
        if (/[a-zA-Z]/.test(char)) {
            const base = char === char.toUpperCase() ? 65 : 97;
            return String.fromCharCode(((char.charCodeAt(0) - base - shift + 26) % 26) + base);
        }
        return char;
    }).join('');
}

// Uso
console.log(rotDecode("Uryyb Jbeyq!", 13)); // Output: Hello World!
```

### Versione Arrow Function

```javascript
const rot = (text, shift) => 
    text.replace(/[a-z]/gi, c => 
        String.fromCharCode(
            (c.charCodeAt(0) + (c <= 'Z' ? 90 : 122) - shift) % 26 + 
            (c <= 'Z' ? 65 : 97)
        )
    );
```

## Java

```java
public class ROTCipher {
    public static String rotDecode(String text, int shift) {
        StringBuilder result = new StringBuilder();
        
        for (char c : text.toCharArray()) {
            if (Character.isLetter(c)) {
                char base = Character.isUpperCase(c) ? 'A' : 'a';
                c = (char) ((c - base - shift + 26) % 26 + base);
            }
            result.append(c);
        }
        
        return result.toString();
    }
    
    public static void main(String[] args) {
        System.out.println(rotDecode("Uryyb Jbeyq!", 13)); // Hello World!
    }
}
```

## C++

```cpp
#include <iostream>
#include <string>
#include <cctype>

std::string rotDecode(const std::string& text, int shift) {
    std::string result;
    
    for (char c : text) {
        if (std::isalpha(c)) {
            char base = std::isupper(c) ? 'A' : 'a';
            c = ((c - base - shift + 26) % 26) + base;
        }
        result += c;
    }
    
    return result;
}

int main() {
    std::cout << rotDecode("Uryyb Jbeyq!", 13) << std::endl; // Hello World!
    return 0;
}
```

## C#

```csharp
using System;
using System.Text;

public class ROTCipher {
    public static string RotDecode(string text, int shift) {
        StringBuilder result = new StringBuilder();
        
        foreach (char c in text) {
            if (Char.IsLetter(c)) {
                char offset = Char.IsUpper(c) ? 'A' : 'a';
                result.Append((char)((c - offset - shift + 26) % 26 + offset));
            } else {
                result.Append(c);
            }
        }
        
        return result.ToString();
    }
    
    static void Main() {
        Console.WriteLine(RotDecode("Uryyb Jbeyq!", 13)); // Hello World!
    }
}
```

## Ruby

```ruby
def rot_decode(text, shift)
  text.chars.map do |char|
    if char =~ /[a-zA-Z]/
      base = char == char.upcase ? 'A'.ord : 'a'.ord
      ((char.ord - base - shift) % 26 + base).chr
    else
      char
    end
  end.join
end

puts rot_decode("Uryyb Jbeyq!", 13) # Hello World!
```

## Go

```go
package main

import (
    "fmt"
    "strings"
    "unicode"
)

func rotDecode(text string, shift int) string {
    var result strings.Builder
    
    for _, c := range text {
        if unicode.IsLetter(c) {
            base := 'A'
            if unicode.IsLower(c) {
                base = 'a'
            }
            c = rune((int(c) - int(base) - shift + 26) % 26 + int(base))
        }
        result.WriteRune(c)
    }
    
    return result.String()
}

func main() {
    fmt.Println(rotDecode("Uryyb Jbeyq!", 13)) // Hello World!
}
```

## Rust

```rust
fn rot_decode(text: &str, shift: u8) -> String {
    text.chars()
        .map(|c| {
            if c.is_ascii_alphabetic() {
                let base = if c.is_ascii_uppercase() { b'A' } else { b'a' };
                let offset = (c as u8 - base - shift + 26) % 26;
                (base + offset) as char
            } else {
                c
            }
        })
        .collect()
}

fn main() {
    println!("{}", rot_decode("Uryyb Jbeyq!", 13)); // Hello World!
}
```

## PHP

```php
<?php
function rot_decode($text, $shift) {
    return preg_replace_callback('/[a-zA-Z]/', function($matches) use ($shift) {
        $char = $matches[0];
        $base = ctype_upper($char) ? ord('A') : ord('a');
        return chr((ord($char) - $base - $shift + 26) % 26 + $base);
    }, $text);
}

echo rot_decode("Uryyb Jbeyq!", 13); // Hello World!
?>
```

## Bash

```bash
#!/bin/bash

rot_decode() {
    local text="$1"
    local shift="$2"
    echo "$text" | tr "A-Za-z" "$(echo {A..Z} {a..z} | tr -d ' ' | 
        sed "s/\(.\{$shift\}\)\(.\{$((26-shift))\}\)\(.\{$shift\}\)\(.\{$((26-shift))\}\)/\2\1\4\3/")"
}

# Uso semplice con tr per ROT13
echo "Uryyb Jbeyq!" | tr 'A-Za-z' 'N-ZA-Mn-za-m'  # Hello World!
```

## Kotlin

```kotlin
fun rotDecode(text: String, shift: Int): String {
    return text.map { char ->
        when {
            char.isLetter() -> {
                val base = if (char.isUpperCase()) 'A' else 'a'
                ((char - base - shift + 26) % 26 + base.code).toChar()
            }
            else -> char
        }
    }.joinToString("")
}

fun main() {
    println(rotDecode("Uryyb Jbeyq!", 13)) // Hello World!
}
```

## Swift

```swift
func rotDecode(_ text: String, shift: Int) -> String {
    return String(text.map { char in
        guard char.isLetter else { return char }
        let base = char.isUppercase ? Character("A") : Character("a")
        let offset = Int(char.asciiValue! - base.asciiValue! - UInt8(shift) + 26) % 26
        return Character(UnicodeScalar(base.asciiValue! + UInt8(offset)))
    })
}

print(rotDecode("Uryyb Jbeyq!", shift: 13)) // Hello World!
```

## Algoritmo Brute Force

Per trovare automaticamente il valore di shift corretto quando non è noto:

### Approccio 1: Analisi di Frequenza

Prova tutti i 25 possibili shift e calcola un punteggio basato sulla frequenza delle lettere comuni nella lingua target.

### Approccio 2: Ricerca di Parole Comuni

Prova tutti i shift e cerca parole comuni nel testo decodificato (es. "the", "and", "il", "di", "la" per italiano).

### Approccio 3: Entropia

Calcola l'entropia di Shannon per ogni possibile decodifica - il testo in chiaro dovrebbe avere entropia più bassa rispetto al testo cifrato casuale.

## Note Importanti

- ROT preserva maiuscole/minuscole
- Caratteri non alfabetici rimangono invariati
- ROT-13 è il suo stesso inverso (codificare due volte riporta al testo originale)
- Shift di 26 equivale a shift di 0 (nessuna modifica)
- Valori di shift validi: 1-25
