#!/usr/bin/env python3
"""
ROT Cipher Decoder - Decifra testo cifrato con ROT-N (Cifrario di Cesare)
Supporta sia decodifica con shift noto che brute force per trovare il shift corretto.
"""

import string
import sys
from collections import Counter


def rot_decode(text, shift):
    """
    Decodifica un testo con ROT-N usando uno shift specifico.
    
    Args:
        text: Testo cifrato da decodificare
        shift: Numero di posizioni da ruotare (1-25)
    
    Returns:
        Testo decodificato
    """
    result = []
    
    for char in text:
        if char.isalpha():
            # Determina se maiuscolo o minuscolo
            base = ord('A') if char.isupper() else ord('a')
            # Applica la rotazione inversa
            decoded = chr((ord(char) - base - shift) % 26 + base)
            result.append(decoded)
        else:
            # Mantieni caratteri non alfabetici invariati
            result.append(char)
    
    return ''.join(result)


def rot_encode(text, shift):
    """
    Codifica un testo con ROT-N usando uno shift specifico.
    
    Args:
        text: Testo in chiaro da codificare
        shift: Numero di posizioni da ruotare (1-25)
    
    Returns:
        Testo codificato
    """
    result = []
    
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            encoded = chr((ord(char) - base + shift) % 26 + base)
            result.append(encoded)
        else:
            result.append(char)
    
    return ''.join(result)


def calculate_frequency_score(text):
    """
    Calcola un punteggio basato sulla frequenza delle lettere italiane/inglesi comuni.
    Lettere più comuni in italiano: E, A, I, O, N, L, R, T, S
    Lettere più comuni in inglese: E, T, A, O, I, N, S, H, R
    
    Args:
        text: Testo da analizzare
    
    Returns:
        Punteggio (più alto = più probabile sia testo in chiaro)
    """
    # Frequenze combinate per italiano e inglese
    common_letters = {
        'e': 11, 'a': 10, 'i': 9, 'o': 9, 't': 8, 
        'n': 7, 'l': 6, 'r': 6, 's': 6, 'h': 5
    }
    
    text_lower = text.lower()
    score = 0
    
    for char, weight in common_letters.items():
        score += text_lower.count(char) * weight
    
    return score


def brute_force_rot(text, top_n=5):
    """
    Prova tutti i possibili shift ROT (1-25) e restituisce i risultati più probabili.
    
    Args:
        text: Testo cifrato
        top_n: Numero di risultati migliori da restituire
    
    Returns:
        Lista di tuple (shift, testo_decodificato, punteggio)
    """
    results = []
    
    for shift in range(1, 26):
        decoded = rot_decode(text, shift)
        score = calculate_frequency_score(decoded)
        results.append((shift, decoded, score))
    
    # Ordina per punteggio decrescente
    results.sort(key=lambda x: x[2], reverse=True)
    
    return results[:top_n]


def main():
    """Funzione principale per uso da command line."""
    if len(sys.argv) < 2:
        print("Uso:")
        print("  Decodifica con shift noto:")
        print("    python3 rot_decipher.py 'testo cifrato' --shift 13")
        print("  Codifica:")
        print("    python3 rot_decipher.py 'testo in chiaro' --shift 13 --encode")
        print("  Brute force (trova shift automaticamente):")
        print("    python3 rot_decipher.py 'testo cifrato' --brute-force")
        print("  Brute force con più risultati:")
        print("    python3 rot_decipher.py 'testo cifrato' --brute-force --top 10")
        sys.exit(1)
    
    text = sys.argv[1]
    
    # Parsing argomenti
    if '--brute-force' in sys.argv:
        top_n = 5
        if '--top' in sys.argv:
            try:
                top_n = int(sys.argv[sys.argv.index('--top') + 1])
            except (ValueError, IndexError):
                print("Errore: --top richiede un numero intero")
                sys.exit(1)
        
        print(f"Brute force in corso... (mostrando top {top_n} risultati)\n")
        results = brute_force_rot(text, top_n)
        
        for i, (shift, decoded, score) in enumerate(results, 1):
            print(f"#{i} ROT-{shift} (score: {score}):")
            print(f"   {decoded}")
            print()
    
    elif '--shift' in sys.argv:
        try:
            shift = int(sys.argv[sys.argv.index('--shift') + 1])
            if not 1 <= shift <= 25:
                print("Errore: shift deve essere tra 1 e 25")
                sys.exit(1)
        except (ValueError, IndexError):
            print("Errore: --shift richiede un numero intero")
            sys.exit(1)
        
        if '--encode' in sys.argv:
            result = rot_encode(text, shift)
            print(f"Testo codificato con ROT-{shift}:")
        else:
            result = rot_decode(text, shift)
            print(f"Testo decodificato da ROT-{shift}:")
        
        print(result)
    
    else:
        print("Errore: specificare --shift N o --brute-force")
        sys.exit(1)


if __name__ == '__main__':
    main()
