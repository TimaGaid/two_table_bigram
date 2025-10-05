# two_table_bigram.py — README

## Опис
`two_table_bigram.py` — CLI-реалізація двотабличного (Two‑Square) шифру.

## Використання
```bash
# Шифрування
python two_table_bigram.py encrypt --text "FUNCTION" --left-key "CYBER" --right-key "SECURITY"
# Дешифрування
python two_table_bigram.py decrypt --text "<CIPHERTEXT>" --left-key "CYBER" --right-key "SECURITY"
```
## Примітки
- Для біграм у одному рядку/стовпці застосовано Playfair‑подібний зсув, інакше — прямокутник.
