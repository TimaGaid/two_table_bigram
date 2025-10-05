import argparse
from typing import List, Tuple

ALPHABET = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

def clean_text(s: str) -> str:
    return "".join(ch for ch in s.upper() if ch.isalpha()).replace("J","I")

def make_square(key: str, alphabet: str=ALPHABET) -> List[List[str]]:
    key = clean_text(key)
    seen=set(); seq=[]
    for ch in key + alphabet:
        if ch not in seen:
            seen.add(ch); seq.append(ch)
    return [seq[i:i+5] for i in range(0,25,5)]

def loc(square, ch):
    for r in range(5):
        for c in range(5):
            if square[r][c]==ch:
                return r,c
    raise ValueError(f"{ch} not in square")

def make_bigrams(text: str, filler="X"):
    t = clean_text(text)
    out=[]; i=0
    while i < len(t):
        a=t[i]; b=t[i+1] if i+1<len(t) else None
        if b is None or a==b:
            out.append((a,filler)); i+=1
        else:
            out.append((a,b)); i+=2
    return out

def two_square_encrypt(plaintext: str, left_key: str, right_key: str) -> str:
    L = make_square(left_key); R = make_square(right_key)
    out=[]
    for a,b in make_bigrams(plaintext):
        ra,ca = loc(L,a); rb,cb = loc(R,b)
        if ra!=rb and ca!=cb:
            ea = L[ra][cb]; eb = R[rb][ca]
        elif ra==rb:  # same row: shift right
            ea = L[ra][(ca+1)%5]; eb = R[rb][(cb+1)%5]
        else:         # same column: shift down
            ea = L[(ra+1)%5][ca]; eb = R[(rb+1)%5][cb]
        out.append(ea+eb)
    return "".join(out)

def two_square_decrypt(ciphertext: str, left_key: str, right_key: str) -> str:
    L = make_square(left_key); R = make_square(right_key)
    t = clean_text(ciphertext)
    if len(t)%2!=0:
        raise ValueError("Ciphertext length must be even.")
    out=[]
    for i in range(0,len(t),2):
        a,b = t[i], t[i+1]
        ra,ca = loc(L,a); rb,cb = loc(R,b)
        if ra!=rb and ca!=cb:
            da = L[ra][cb]; db = R[rb][ca]
        elif ra==rb:  # same row: shift left
            da = L[ra][(ca-1)%5]; db = R[rb][(cb-1)%5]
        else:         # same column: shift up
            da = L[(ra-1)%5][ca]; db = R[(rb-1)%5][cb]
        out.append(da+db)
    return "".join(out)

def main():
    ap = argparse.ArgumentParser(description="Two-Table (Two-Square) bigram cipher")
    ap.add_argument("mode", choices=["encrypt","decrypt"])
    ap.add_argument("--text", required=True)
    ap.add_argument("--left-key", required=True)
    ap.add_argument("--right-key", required=True)
    args = ap.parse_args()
    if args.mode=="encrypt":
        print(two_square_encrypt(args.text, args.left_key, args.right_key))
    else:
        print(two_square_decrypt(args.text, args.left_key, args.right_key))

if __name__ == "__main__":
    main()
