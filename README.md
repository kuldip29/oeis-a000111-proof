# Proof of the OEIS A000111 continued-fraction g.f. conjecture

The OEIS entry [A000111](https://oeis.org/A000111) (Euler or up/down numbers: 1, 1, 1, 2, 5, 16, 61, 272, ...) lists:

> G.f.: conjecture: 1 + T(0)\*x/(1-x), where T(k) = 1 - x^2\*(k+1)\*(k+2)/(x^2\*(k+1)\*(k+2) - 2\*(1-x\*(k+1))\*(1-x\*(k+2))/T(k+1)).

**This is true.** As far as I can find, no written proof existed before this one.

## Key identity

Let J(k) be the tails of the known J-fraction for the same sequence,

    1 + x/(1 - x - x^2/(1 - 2x - 3x^2/(1 - 3x - 6x^2/...))),
    J(k) = 1 - (k+1)x - ((k+1)(k+2)/2) x^2 / J(k+1).

Then for every k,

    T(k) = (1 - (k+1)x) / J(k).

So `1 + T(0)x/(1-x) = 1 + x/J(0)`, which is the J-fraction. The identity is proved by downward induction at each truncation depth, and the truncations converge as formal power series.

## Honest scope

The proof is short. It reduces the conjecture to a known theorem: the J-fraction above, found by P. D. Hanna (OEIS, 2006) and proved via Stieltjes (1890) and Josuat-Vergès; see A. D. Sokal, *The Euler and Springer numbers as moment sequences*, arXiv:1804.04498, eq. (4.13). The contribution here is the identity that connects the two fractions and the first written proof of the labeled conjecture.

The proof was developed with AI assistance (Claude, Anthropic) and checked by hand and by exact computation.

## Files

- `a000111_proof.pdf`: full proof (3 pages)
- `a000111_proof.tex`: LaTeX source
- `verify.py`: exact rational-arithmetic check, no dependencies

## Verify

    python3 verify.py

This checks that the formula reproduces the first 16 terms of A000111, and that T(k) = (1-(k+1)x)/J(k) holds exactly at every level of a depth-14 truncation.

## References

1. OEIS Foundation, A000111, https://oeis.org/A000111
2. A. D. Sokal, The Euler and Springer numbers as moment sequences, Expositiones Mathematicae (2019); arXiv:1804.04498
3. S. N. Gladkovskii, Continued fraction expansion for function sec(x) + tan(x), arXiv:1208.2243

## Author

Kuldip Kayada, November 2026
