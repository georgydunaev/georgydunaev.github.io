# Dunaev Ordered Pairs

**Author:** Georgy Dunaev

This note describes the ordered pair used in the Obelisk proof assistant. The definitions and
proofs referred to here are entries of the Obelisk catalogue; their exact statements are on the
linked pages.

## 1. Why another ordered pair

In a class theory such as Morse–Kelley, the usual Kuratowski pair
$$(a, b)_K = \{\{a, a\}, \{a, b\}\}$$
works only for sets: a proper class cannot be an element of $\{a, a\}$. Constructions with
families of classes, such as dependent sums, need pairs of proper classes as well.

## 2. Definition

Write $1 = \{\emptyset\}$ and $2 = \{\emptyset, \{\emptyset\}\}$. For a class $A$ and a tag $n$ let
$$\mathrm{mark}(A, n) = \{\{\emptyset, n\}\} \cup \{\, \{\{\{\{a\}\}\}, n\} \mid a \in A \,\}.$$
The Dunaev pair of two classes is
$$(A, B) = \mathrm{mark}(A, 1) \cup \mathrm{mark}(B, 2).$$
Only the elements of $A$ and $B$ are used, never $A$ and $B$ themselves, so $A$ and $B$ may be
proper classes. Every element of $(A, B)$ is an ordinary set.

Catalogue entries: [3.51 def_class_lists](https://obeliskproofassistant.github.io/generated/proofs/def_class_lists.html)
(the marks and lists of classes) and
[3.76 def_dunaev_ordered_pair](https://obeliskproofassistant.github.io/generated/proofs/def_dunaev_ordered_pair.html).

## 3. What is proved

In the MKTD1 system of Obelisk, the kernel has checked:

- the first and the second component can be recovered from the pair:
  [3.77 thm_dunaev_first_projection](https://obeliskproofassistant.github.io/generated/proofs/thm_dunaev_first_projection.html),
  [3.78 thm_dunaev_second_projection](https://obeliskproofassistant.github.io/generated/proofs/thm_dunaev_second_projection.html);
- consequently $(A, B) = (C, D)$ implies $A = C$ and $B = D$, for all classes
  (`thm_dunaev_opair_injective` in `set_theory_prover/program/types/universe_definitions.ML`);
- if $d$ and $e$ are sets, then $(d, e)$ is a set (`thm_dunaev_pair_set` in
  `set_theory_prover/program/types/omega_cardinal.ML`).

These are machine-checked in Obelisk only. They are not formalised in any other proof assistant.

## 4. Where it is used

Families of classes, class functions, dependent sums and products
([3.38](https://obeliskproofassistant.github.io/generated/proofs/thm_sigma_model.html),
[3.39](https://obeliskproofassistant.github.io/generated/proofs/thm_pi_predicate_model.html)) and the
proof that ω is a cardinal
([3.65](https://obeliskproofassistant.github.io/generated/proofs/thm_omega_cardinal.html)) all use
this pair. Short explanations of the words used here are in the
[Obelisk glossary](https://obeliskproofassistant.github.io/generated/glossary.html#dunaev-pair).
