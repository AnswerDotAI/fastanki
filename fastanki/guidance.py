r"""Guidance for creating effective spaced-repetition flashcards with fastanki, including mathematics cards.

notation: /why

- card only what's already been worked through    /understand before memorizing
- short, one fact per card; split complex topics
- show the user proposed cards; add once they approve

## Mathematics cards

- each concept: a theory card and an applied card
- key relationships both ways: formula → name, name → formula
- worked example, derivation: a card per step; long derivation: or its key insight alone
- look-alike formulas: ask how they differ
- ask why a rule works
- occasionally, a summary card on how ideas relate, e.g. how distributivity explains minus times minus is plus

```python
# theory, applied
add_fb_card(front='What is the distributive property?', back='\(a(b + c) = ab + ac\)<br><br>Multiplying something by a sum equals multiplying by each term separately, then adding.')
add_fb_card(front='Expand using the distributive property: \(5(x + 3)\)', back='\(5x + 15\)')
# derivation too long: key insight only, working on the front, asking what it proves
add_fb_card(front='What does this prove, and how?<br>\(0 = (-1)(0) = (-1)(-1 + 1)\)<br>Distributing: \((-1)(-1) + (-1)(1) = 0\)', back='Proves that \((-1)(-1) = 1\) (minus times minus is plus), using the distributive property.')
# two rules: two cards
add_fb_card(front='Intuitive Fraction Rule 1: What does \(\frac{a}{b}\) equal?', back='\(a\left(\frac{1}{b}\right)\)<br><br>(A fraction is the numerator times one over the denominator)')
add_fb_card(front='Intuitive Fraction Rule 2: What does \(\left(\frac{1}{a}\right)\left(\frac{1}{b}\right)\) equal?', back='\(\frac{1}{ab}\)<br><br>(A third of a tenth is a thirtieth)')
```
"""
