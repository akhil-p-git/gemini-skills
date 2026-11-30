#!/usr/bin/env python3
import argparse
import re

# Dictionnaires de valeurs
HEBREW_LETTERS = {
    'א': {'gadol': 1, 'sidouri': 1, 'katan': 1},
    'ב': {'gadol': 2, 'sidouri': 2, 'katan': 2},
    'ג': {'gadol': 3, 'sidouri': 3, 'katan': 3},
    'ד': {'gadol': 4, 'sidouri': 4, 'katan': 4},
    'ה': {'gadol': 5, 'sidouri': 5, 'katan': 5},
    'ו': {'gadol': 6, 'sidouri': 6, 'katan': 6},
    'ז': {'gadol': 7, 'sidouri': 7, 'katan': 7},
    'ח': {'gadol': 8, 'sidouri': 8, 'katan': 8},
    'ט': {'gadol': 9, 'sidouri': 9, 'katan': 9},
    'י': {'gadol': 10, 'sidouri': 10, 'katan': 1},
    'כ': {'gadol': 20, 'sidouri': 11, 'katan': 2},
    'ך': {'gadol': 20, 'sidouri': 11, 'katan': 2, 'sofit_gadol': 500},
    'ל': {'gadol': 30, 'sidouri': 12, 'katan': 3},
    'מ': {'gadol': 40, 'sidouri': 13, 'katan': 4},
    'ם': {'gadol': 40, 'sidouri': 13, 'katan': 4, 'sofit_gadol': 600},
    'נ': {'gadol': 50, 'sidouri': 14, 'katan': 5},
    'ן': {'gadol': 50, 'sidouri': 14, 'katan': 5, 'sofit_gadol': 700},
    'ס': {'gadol': 60, 'sidouri': 15, 'katan': 6},
    'ע': {'gadol': 70, 'sidouri': 16, 'katan': 7},
    'פ': {'gadol': 80, 'sidouri': 17, 'katan': 8},
    'ף': {'gadol': 80, 'sidouri': 17, 'katan': 8, 'sofit_gadol': 800},
    'צ': {'gadol': 90, 'sidouri': 18, 'katan': 9},
    'ץ': {'gadol': 90, 'sidouri': 18, 'katan': 9, 'sofit_gadol': 900},
    'ק': {'gadol': 100, 'sidouri': 19, 'katan': 1},
    'ר': {'gadol': 200, 'sidouri': 20, 'katan': 2},
    'ש': {'gadol': 300, 'sidouri': 21, 'katan': 3},
    'ת': {'gadol': 400, 'sidouri': 22, 'katan': 4},
}

# Alphabet hébreu pur (22 lettres) pour l'Atbash (sans les lettres finales)
ALPHABET_22 = ['א', 'ב', 'ג', 'ד', 'ה', 'ו', 'ז', 'ח', 'ט', 'י', 'כ', 'ל', 'מ', 'נ', 'ס', 'ע', 'פ', 'צ', 'ק', 'ר', 'ש', 'ת']

# Mapping pour transformer les lettres finales en lettres normales avant Atbash
SOFIT_TO_NORMAL = {'ך': 'כ', 'ם': 'מ', 'ן': 'נ', 'ף': 'פ', 'ץ': 'צ'}

def clean_hebrew_text(text):
    # Conserver uniquement les lettres hébraïques (ignorer la ponctuation, les espaces, les voyelles)
    return re.sub(r'[^א-ת]', '', text)

def apply_atbash(text):
    cleaned_text = clean_hebrew_text(text)
    result = ""
    for char in cleaned_text:
        # Convertir la lettre finale en lettre normale si nécessaire
        norm_char = SOFIT_TO_NORMAL.get(char, char)
        if norm_char in ALPHABET_22:
            # L'index dans l'alphabet inversé est (21 - index normal)
            index = ALPHABET_22.index(norm_char)
            atbash_char = ALPHABET_22[21 - index]
            result += atbash_char
        else:
            result += char
    return result

def calculate_gematria(text, method='gadol', use_sofit=False):
    cleaned_text = clean_hebrew_text(text)
    total = 0
    details = []

    for char in cleaned_text:
        if char not in HEBREW_LETTERS:
            continue
            
        val = 0
        if method == 'gadol':
            if use_sofit and 'sofit_gadol' in HEBREW_LETTERS[char]:
                val = HEBREW_LETTERS[char]['sofit_gadol']
            else:
                val = HEBREW_LETTERS[char]['gadol']
        elif method in ['sidouri', 'katan']:
            val = HEBREW_LETTERS[char][method]
            
        total += val
        details.append(f"{char}({val})")

    return total, details

def main():
    parser = argparse.ArgumentParser(description="Outil d'Exégèse Hébraïque : Guématria et Atbash")
    parser.add_argument("text", type=str, help="Le texte hébreu à analyser")
    parser.add_argument("--method", choices=['gadol', 'sidouri', 'katan'], default='gadol', 
                        help="Méthode de calcul (défaut: gadol)")
    parser.add_argument("--sofit", action="store_true", 
                        help="Utiliser les valeurs élevées (500-900) pour les lettres finales en Mispar Gadol")
    parser.add_argument("--kollel", action="store_true", 
                        help="Ajouter 1 au total (Kollel) pour le mot lui-même")
    parser.add_argument("--atbash", action="store_true", 
                        help="Appliquer la cryptographie Atbash (inverse le mot)")

    args = parser.parse_args()

    print(f"Texte d'origine : {clean_hebrew_text(args.text)}")
    
    if args.atbash:
        atbash_result = apply_atbash(args.text)
        print(f"Décryptage Atbash : {atbash_result}")
        print("---")
        print("Note : La Guématria calculée ci-dessous est celle du mot d'origine (non décrypté).")

    total, details = calculate_gematria(args.text, args.method, args.sofit)
    
    if args.kollel:
        total += 1
        details.append("+1(kollel)")

    print(f"Méthode Gematria : {args.method.capitalize()}{' (avec Sofit)' if args.sofit else ''}")
    print(f"Détail           : {' + '.join(details)}")
    print(f"Total            : {total}")

if __name__ == "__main__":
    main()
