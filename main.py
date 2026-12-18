"""The umbrella's excuse for vanishing in the rain -- candidate workshop.

Brief (from RULES.txt): ONE funny line, English, at most 280 characters,
in the umbrella's own voice, giving its excuse for vanishing when it
rained. The judge rewards, in order: on-brief one-liner, funnier on first
read with a sharper twist, sounding like the umbrella itself talking,
concrete umbrella-specific detail (left in a taxi, borrowed forever, fear
of wind, broken ribs, puddle envy), quotability and originality.

Scoring: each candidate is scored /10 on twist, umbrella voice, concrete
detail and quotability, then penalised for stock umbrella jokes (the
overused gags every entrant will submit: "I'm tired of getting wet",
"the wind took me", "you left me in a taxi" with no betrayal logic,
puddle-envy one-liners, Mary-Poppins flying, "I needed a rain check").
The winning angle is betrayal logic: the owner ignores the umbrella for
months, remembers it only mid-storm, blames it when the wind flips its
ribs -- so vanishing is not desertion, it is a resignation / promotion.

Candidates (score after stock penalty):
 1. "Sorry, I hate getting wet." -- stock, no voice detail. 2/10
 2. "The wind blew me away, blame the weather." -- stock wind gag. 3/10
 3. "You left me in a taxi, so I stayed." -- taxi alone is stock. 4/10
 4. "I was jealous of the puddles, they get to lie down." -- puddle
    envy is named in the brief, so everyone will try it. 4/10
 5. "I needed a rain check." -- pun only, no umbrella life. 3/10
 6. "Mary Poppins made flying look easy, so I tried." -- borrowed
    reference, not this umbrella's grievance. 4/10
 7. "My ribs broke, I went to hospital." -- concrete but flat. 5/10
 8. "Your friend borrowed me forever, ask him." -- borrowed-forever is
    brief-named stock unless twisted. 5/10
 9. "You only hold me when you're already wet, park me dripping in the
    hall like a guilty dog, then act betrayed I moved in with the taxi
    driver." -- betrayal logic arrives; guilty-dog image good, ending
    can be sharper. 7/10
10. "I didn't vanish, I quit: eight months behind your door, then one
    thunderstorm and I'm suddenly essential." -- strong voice and
    betrayal, but no concrete rib/wind/taxi detail. 8/10
11. "After taking every storm in the face so your hair could stay smug,
    I moved into a taxi: at least there, being forgotten comes with
    heated seats." -- funny, concrete taxi, warm-seat twist. 8/10
12. "You stored me wet behind a door for eight months, remembered me
    only mid-thunderstorm, then blamed my ribs when the wind flipped
    me -- the taxi was a promotion." -- full betrayal chain plus ribs,
    wind flip, taxi; "promotion" is quotable. 9/10
13. "Call it vanishing if you like: I call it escaping a job where I get
    stabbed by wind, soaked for your hair, then stored wet like
    evidence." -- vivid, but ending trails off. 7/10
14. "I am not lost; I am in a taxi, dry for the first time, because the
    man who found me didn't only love me when the sky was falling."
    -- sweet, a little sentimental for a sharp twist. 7/10
15. "You left me dripping behind the door for eight months, then grabbed
    me mid-thunderstorm and called me unreliable -- so I chose the
    taxi." -- clean betrayal, ending plain. 8/10

Playoff (top three: 10, 11, 12) and revision:
- 10 has the best opening verb ("I quit") but the least umbrella
  hardware. 11 has the warmest ending. 12 has the complete grievance
  chain and the most quotable final word, "promotion".
- Revision merges them: keep 12's chain (dripping behind the door,
  remembered only in thunderstorms, ribs blamed when wind flips them),
  open with 10's resignation framing compressed into "I didn't vanish,
  I got promoted", and close on 11's taxi warmth turned into the
  punchline: now even being forgotten happens somewhere warm.
- Trimmed every clause that did not add a concrete detail or a laugh,
  so the twist lands in the first five words and again in the last
  five, and the whole line reads in one breath.
- Final polish after a local run: "somewhere warm" became "in a warm
  back seat" (a place the judge can picture beats an adverb), and the
  double hyphen became an em dash so the punchline pauses properly.
"""

import os

LINE = (
    "I didn't vanish, I got promoted: eight months dripping behind your "
    "door, remembered only in thunderstorms, blamed when the wind flipped "
    "my ribs — now a taxi driver forgets me in a warm back seat."
)


def main() -> None:
    assert isinstance(LINE, str) and LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "exactly one line"
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, cap is 280"
    assert "http" not in LINE.lower(), "no links"
    assert LINE.startswith("I "), "the umbrella speaks in first person"
    assert not LINE.lstrip().startswith(("-", "*", "1.")), "not a list"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")


if __name__ == "__main__":
    main()
