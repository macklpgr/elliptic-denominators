# Large simple primes in elliptic denominators

Mack Grenfell · 16 December 2026 · [Paper](paper/main.pdf) · [TeX](paper/main.tex) · [External theorem audit](INPUTS.md) · [Citation](#citation)

**Status.** This preprint uses three recent theorems of Alpöge, Anonymous and Claude. Section 8 specifies the translations. With those theorems cited, there is no outstanding conjectural hypothesis in the statements. The deductions in this preprint are mathematical proofs written in prose. They have no Lean certification.

**Disclosure.** This preprint is primarily AI-generated. OpenAI Codex developed the arguments, manuscript and checks. Separate AI reviews examined the external inputs, the deductions in Theorems 1–3 and 7 and the cutoff in Corollary 8. The paper has not been peer reviewed.

## Main results

The reduced denominator of the x-coordinate of nP is the square of a positive integer B_n. Count good primes that first occur at n and divide B_n exactly once. Their weight is the sum of their logarithms. All curves have scaling-minimal integral short equations over the rationals and P has infinite order.

* **Theorem 7 and Corollary 8, pages 7–9.** The curve and point can vary freely with the index. Almost the entire primitive logarithmic weight lies above n^(5/2−ε) at every sufficiently large square and above n^(8/3−ε) at every sufficiently large cube. For any fixed F tending to infinity with log F = o(log n), the cutoff n²F(n) works on a single density-one set for all curves and points. The cutoff n^(12/5−ε) works on a set of density 1 + log(4/5).
* **Theorem 1.** At each fixed rational j, a cutoff of n^(3−ε) works off a common set of indices with finite reciprocal sum. For non-CM curves, a separate density-one set depending on j and G admits n³/((log log n)^(5/2) G(n)) for each positive G tending to infinity.
* **Theorems 2–3.** For fixed rational CM invariant the n^(3−ε) bound holds at every large index. There are separate bounds for ordinary and supersingular primes. On multiples of a fixed product of split primes, a specified share is forced at the ordinary quartic scale. At j = 1728, multiples of five give at least one third in the limit.

[Yaroslav, Corollary 2](https://hexagonmath.org/pdf/2612.02656v1#page=2) already gives the uncut formula under truncated Vojta. [Pineda Montoya, §§10–11](https://hexagonmath.org/pdf/2612.02755v1#page=17) has quartic-scale results, counts and prescribed multiples for fixed CM data under the height hypotheses there. See pages 2 and 14 for the precise scope of the comparison.

## Reproduction

Run from this directory with Python 3.9 or newer and pdfLaTeX on PATH.

~~~sh
sh scripts/verify.sh
~~~

The offline script checks the SHA-256 manifest, runs the finite tests and makes three TeX passes in a temporary directory with shell escape disabled. It compares the PDF byte for byte. If the bytes differ on another TeX version, it tries a layout-preserving text comparison with Poppler's pdftotext and reports that weaker result.

The reference build used pdfTeX 1.40.29 from TeX Live 2026 with standard AMS, Palatino, Helvetica, microtype, booktabs, geometry, fancyhdr, xcolor and hyperref packages. The [finite tests](checks/check.py) check 21,270 matrices for determinant counts, 13,830 matrices for fixed primitive vectors and transitivity, 29,999 indices for divisor ranges, the fixed-line examples and 193 reductions of (2,2) on y² = x³ − 2x. The two matrix tests have overlapping inputs.

The [optional export trace](INPUTS.md) requires an external file and zstd. The finite tests do not prove asymptotic estimates. The trace checks references in an export and relies on the independent MIT checks for kernel verification.

## Citation

[Mack Grenfell](https://orcid.org/0009-0009-6690-5121) (contributor). *Large simple primes in elliptic denominators*. Preprint, 2026. [hexagon:2612.03156v1](https://hexagonmath.org/2612.03156v1).

The text is primarily AI-generated. The [citation file](CITATION.cff) lists names for contributor credit only.

[GitHub v1](https://github.com/macklpgr/elliptic-denominators/releases/tag/v1) · [Source and checks at `735041e72b9b`](https://github.com/macklpgr/elliptic-denominators/tree/735041e72b9ba78cdde65465da91765c620a4430) · [Original release PDF](https://github.com/macklpgr/elliptic-denominators/releases/download/v1/elliptic-denominators.pdf)

SHA-256 of the release PDF

`10b6b11c328dae059bc12993591d0469efa86c05071245121e5683847849e79b`
