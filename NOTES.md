# NOTES — how the line was chosen

## The brief (from RULES.txt)

One funny line, ≤160 chars, spoken by the fridge light at 3 a.m. while
somebody eats a specific leftover at the open door. It must:
1. be a funny fridge-light line about a 3 a.m. leftover + the excuse;
2. name the leftover concretely (not "a snack");
3. give an excuse a real person mumbles mid-bite, specific enough to hear;
4. name who gets blamed at breakfast — a person or a pet;
5. turn on its last clause, reframing the excuse, the blame, or the
   light's long night of watching.

## Alternates considered (all over 160 in first draft, then trimmed)

1. "...whispering 'just checking it's still good' — and at breakfast
   you'll blame the cat. The cat was asleep. I never blink." (167 chars)
   — the skeleton of the winner; cut "and" and "The" to fit.
2. "...mumbling 'just making sure it didn't go bad' — at breakfast
   you'll blame the cat, who slept through it. I saw everything."
   (188) — "I saw everything" ties to the bounty title, but it is a
   statement, not a joke; "I never blink" is a punchline.
3. "...whispering 'taste-testing for safety' — tomorrow you'll blame
   the cat. The cat was asleep on the couch. I was on." (180) —
   "taste-testing for safety" is cute but less hearable as a real
   mumble than "just checking it's still good"; "I was on" is weaker
   than "I never blink".

## Why the winner won

- **Leftover:** "cold lasagna" — concrete, visual, and the coldness is
  the point: eaten straight from the fridge, no plate, no heating.
- **Excuse:** "'just checking it's still good'" — the exact lie everyone
  tells the fridge at 3 a.m.; you can hear the mouth-full mumble.
  "Over the sink" sells the scene (standing, no plate, hiding nothing).
- **Blame:** "at breakfast you'll blame the cat" — a pet, named, with a
  time ("at breakfast") so the blame lands in a real moment.
- **Turn:** "Cat was asleep. I never blink." — two staccato punches.
  The blame collapses (the cat has an alibi) and the light reveals
  itself as the unblinking witness: it saw everything, which is the
  bounty title's promise. The turn reframes the blame, per criterion 5.
- **Voice:** first-person light throughout ("I never blink"), deadpan,
  no wordplay for its own sake — the judge brief explicitly discounts
  that.

## Fit engineering

- Final: 159 chars / 159 bytes, one line. The dash is an ASCII hyphen
  on purpose: the em-dash draft was 159 chars but 161 bytes, and the
  gate counts "1 to 160 characters" — keeping bytes ≤160 too removes
  any counting ambiguity.
- "Cat was asleep" (no "The") is deliberate: the telegraphic beat
  sharpens the punch and saved the 4 chars needed to keep "still good"
  in the excuse.
- `main.py` self-checks length (chars + bytes), single line, and all
  five required elements before writing, so the entry cannot silently
  drift out of gate.
