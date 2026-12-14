# Phase 2 results

Order I-II-III, all rings at A. Times are rough, from plain Python on the box.

## Intercept A (no plugboard)
- Ciphertext: CLLRHUOGSYSDBJNMEBPBEVSGHYBSB (29 letters), crib WETTERVORHERSAGE (16 letters)
- No-self-encryption filter: possible offsets are 0, 2, 3, 4, 7, 8, 11, 13 (8 of the 14 positions).
- Offset 0, all 17,576 windows: one match, windows MCK. This took about 0.9 s.
- All 8 alignments: still only one match, (I-II-III, MCK, offset 0). No extra candidates.
- Full decryption with MCK: WETTERVORHERSAGEFOLGTAMMORGEN ("Wettervorhersage folgt am Morgen"). The crib matches and the rest is readable German, so I trust it.
- Unknown rotor order (offset 0 only, 105,456 combinations): still the same single match, about 5.5 s.

## Intercept B (unknown plugboard)
- Ciphertext: PBFOFEPATRCLANWUMDYLLECSCMBTU, crib WETTERVORHERSAGE at offset 0.
- Highest degree letter in the menu is E (degree 5), then R (4).
- Candidate windows AAA, PRA, ZZZ, test letter E, 26 partners each (78 hypotheses): AAA and ZZZ contradict every time. Only PRA with E<->N survives.
- Partial stop: pairs AT, EN, RS. Fixed letters B, C, F, H, L, O, U. 13 menu edges checked, 3 not checked (edges 0, 6 and 14, the letters W, P, V, G).
- CandidateChecker with order I-II-III, windows PRA and pairs AT EN RS: plaintext WETTERVORHERSAGEFOLGTAMMORGEN, crib matches. So this stop turned out to be a full key, but the program could not know that from the partial stop alone.

## Timing / design note
- My search makes one fresh machine per (order, window) and decrypts the whole ciphertext once, then compares the slice for each offset. Intercept A with 17,576 windows took about 0.8-0.9 s.
- Making a new machine for every crib character (with early stop on the first wrong letter) took about 0.6 s for offset 0, so for this small case it was not slower, but it creates many more machines. The early stop helps because most wrong windows fail on the first letter.

## Limits
- Partial stops are only hypotheses. A short crib gives false positives (a 2-letter crib WE found 25 windows at offset 0).
- The program does not search unknown plugboard letters outside the menu and it is not a real Bombe.
