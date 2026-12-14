# Enigma Simulator (Phase 1)

A text-based three-rotor Enigma I simulator in Python (rotors I, II, III and reflector B,
with a plugboard and correct double-stepping).

## How to run
Requires Python 3.10+ (standard library only).

```
python enigma.py
```

You are asked for the starting windows (default AAA), optional plugboard pairs
(e.g. `AB CD`), and a message. The program prints the output and the final windows.
Decrypt by running the program again with the SAME starting windows and plugboard.

## Tests
```
python -m unittest -v test_enigma_public_simplified.py   # public tests (use the starter module)
python -m unittest -v test_enigma_student.py             # my own tests (use enigma.py)
python -m doctest enigma.py                              # doctest examples
```

## Files
- `enigma.py` - finished simulator (copy of `enigma_starter_simplified.py` with TODO 1-8 completed)
- `enigma_starter_simplified.py` - the starter file, completed in place so the public tests can import it
- `test_enigma_public_simplified.py`, `test_enigma_student.py` - tests

## Limitations
- Ring settings are fixed at A (no ring-setting option).
- Only rotors I, II, III and reflector B are included.
- Letters A-Z only; spaces, digits and punctuation are discarded.
- No GUI, no Bombe / codebreaking in phase 1.

## Phase 2 (Bombe simulator)
- `bombe_starter_simplified.py` - crib alignment, crib menu, exhaustive search without plugboard, plugboard constraint propagation, candidate checker
- `test_bombe_public_simplified.py` - public tests, `test_bombe_student.py` - my own tests
- `phase2_intercepts_simplified.txt` - the two classroom intercepts
- `phase2_results.md` - short report with the results for both intercepts

```
python -m unittest -v test_bombe_public_simplified.py test_bombe_student.py
python bombe_starter_simplified.py
```
It needs the completed phase 1 `enigma_starter_simplified.py` in the same folder. Stops from the Bombe part are only partial hypotheses, not proven keys.
