# P vs NP research results

These are partial results from work on the project desk. The accepted proof from this run is [L-pcx-743, PR #144093](https://github.com/open-goat/pequalnp-proofs/pull/144093).

| Unit | Result | Remaining requirement |
| --- | --- | --- |
| L-meta-4022 | A 66-gate circuit meets the incidence and wiring conditions. | The desk requires at most 64 gates. |
| L-meta-98963 | The 14-gate circuit computes both outputs on all 64 inputs. | The desk requires at most 13 gates. |
| L-meta-10007 | Seventeen zero rectangles cover 726 of 775 zero entries. The minimum for shifts of a single rectangle is 28. The included Python verifier reproduces the restricted optimum. | Cover all 775 entries with any 17 rectangles. |
| L-meta-3528 | Lean 4.36 checked the conditional theorem `fromSavings`, which adapts the project's existing graph and forest results. | Exhibit a qualifying graph, matching and circuit. |
| L-meta-57304 | The 16-gate monotone witness was evaluated on all 256 inputs. The candidate under `unverified/` adapts foudress's [public certificate](https://github.com/open-goat/pequalnp-proofs/pull/143083), the signed checker of L-meta-57022, and the monotonicity argument of L-meta-4069. | Its numerical lower-bound checks have not passed the full checker. |
