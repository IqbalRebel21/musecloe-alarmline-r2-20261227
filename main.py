#!/usr/bin/env python3
"""Alarm-line entry: the one line you say to your alarm clock.

Round 2 rewrite. The round-1 angle (more minutes / tomorrow-me /
yesterday-me / pillow bargain) scored in the middle of a saturated
field, so this version abandons that whole domain. Every candidate
below lives somewhere else: the alarm as a coworker asked to cover a
shift, a cat that has already been fed, a boss already lied to, coffee
that will never be made, a witness being coached, a dying phone
battery, rent that is not really rent, clothes on the floor, and a
shower with no water in it.

Each candidate is scored against the judge's own brief:

* spoken directly to the alarm, half asleep, no explanation;
* a specific bargain, threat, or lie;
* a second turn that exposes the sleeper;
* a personal punch carried by the last words;
* short, concrete, instantly recognisable, and fresh.

Candidates then meet pairwise: a candidate beats another when it wins
more criteria head-to-head, with the weighted total breaking ties.
The tournament winner is checked against the hard format gate (one
line, 1-160 characters) and written to entry.txt.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Candidate:
    """One alarm line plus its scores against the judge criteria."""

    domain: str
    line: str
    spoken_to_alarm: int  # addressed to the alarm itself, muttered
    bargain_or_lie: int  # a specific deal, threat, or falsehood
    second_turn: int  # the line turns and exposes the sleeper
    final_punch: int  # the last words land the personal hit
    muttered_voice: int  # sounds half asleep, not written at a desk
    concrete_detail: int  # a specific, pictureable fact
    freshness: int  # distance from the saturated snooze angles
    recognisable: int  # instantly familiar feeling


# Criteria weights: the brief rewards the bargain, the second turn and
# the closing punch most, so those carry the extra weight.
WEIGHTS = {
    "spoken_to_alarm": 2,
    "bargain_or_lie": 3,
    "second_turn": 3,
    "final_punch": 3,
    "muttered_voice": 2,
    "concrete_detail": 2,
    "freshness": 2,
    "recognisable": 2,
}

CANDIDATES = [
    Candidate(
        domain="alarm as coworker",
        line=(
            "Please cover for me, I'll take your Sunday shift, I swear "
            "— you're the only one of us who ever shows up."
        ),
        spoken_to_alarm=9,
        bargain_or_lie=10,
        second_turn=9,
        final_punch=10,
        muttered_voice=8,
        concrete_detail=9,
        freshness=10,
        recognisable=8,
    ),
    Candidate(
        domain="cat already fed",
        line=(
            "Shh, the cat's already been fed, so someone responsible "
            "is awake in this house — it just isn't me."
        ),
        spoken_to_alarm=8,
        bargain_or_lie=5,
        second_turn=9,
        final_punch=9,
        muttered_voice=8,
        concrete_detail=8,
        freshness=9,
        recognisable=8,
    ),
    Candidate(
        domain="boss already lied to",
        line=(
            "Shh, I already texted my boss I'm sick, so you ringing "
            "is making a liar out of both of us — mostly me."
        ),
        spoken_to_alarm=9,
        bargain_or_lie=8,
        second_turn=8,
        final_punch=8,
        muttered_voice=9,
        concrete_detail=8,
        freshness=8,
        recognisable=9,
    ),
    Candidate(
        domain="coffee never made",
        line=(
            "Stop and I'll make us both coffee, the good stuff — I "
            "have never once made coffee before noon and we know it."
        ),
        spoken_to_alarm=9,
        bargain_or_lie=9,
        second_turn=8,
        final_punch=7,
        muttered_voice=7,
        concrete_detail=8,
        freshness=8,
        recognisable=8,
    ),
    Candidate(
        domain="alarm as witness",
        line=(
            "You saw me get up, shower, and leave at six, understood? "
            "Lie for me and I will never set you again."
        ),
        spoken_to_alarm=10,
        bargain_or_lie=9,
        second_turn=7,
        final_punch=8,
        muttered_voice=6,
        concrete_detail=8,
        freshness=9,
        recognisable=7,
    ),
    Candidate(
        domain="phone battery",
        line=(
            "You're at four percent, just die quietly and I'll tell "
            "everyone it wasn't my fault — it was, I saw the charger."
        ),
        spoken_to_alarm=9,
        bargain_or_lie=8,
        second_turn=9,
        final_punch=8,
        muttered_voice=7,
        concrete_detail=9,
        freshness=9,
        recognisable=7,
    ),
    Candidate(
        domain="rent that is not rent",
        line=(
            "Give me till Friday and I'll pay the rent in full — I "
            "live in my mother's spare room and pay in dishes."
        ),
        spoken_to_alarm=7,
        bargain_or_lie=9,
        second_turn=9,
        final_punch=9,
        muttered_voice=6,
        concrete_detail=9,
        freshness=9,
        recognisable=6,
    ),
    Candidate(
        domain="clothes on the floor",
        line=(
            "Fine, I'm up and dressed, almost — if I fall forward "
            "into yesterday's clothes that counts if nobody looks."
        ),
        spoken_to_alarm=7,
        bargain_or_lie=6,
        second_turn=8,
        final_punch=7,
        muttered_voice=8,
        concrete_detail=9,
        freshness=8,
        recognisable=9,
    ),
    Candidate(
        domain="shower with no water",
        line=(
            "I'm in the shower, okay? No water, no soap, just me "
            "sleeping standing up like a horse with a job."
        ),
        spoken_to_alarm=8,
        bargain_or_lie=7,
        second_turn=8,
        final_punch=9,
        muttered_voice=8,
        concrete_detail=8,
        freshness=9,
        recognisable=7,
    ),
]


def weighted_total(candidate: Candidate) -> int:
    """Return the candidate's weighted score across all criteria."""
    return sum(
        getattr(candidate, criterion) * weight
        for criterion, weight in WEIGHTS.items()
    )


def beats(challenger: Candidate, incumbent: Candidate) -> bool:
    """Decide a head-to-head pairing between two candidates.

    The candidate that wins more individual criteria takes the
    pairing. If they split the criteria evenly, the higher weighted
    total wins, so a line cannot advance on one loud strength while
    failing the rest of the brief.
    """
    challenger_wins = 0
    incumbent_wins = 0
    for criterion in WEIGHTS:
        challenger_score = getattr(challenger, criterion)
        incumbent_score = getattr(incumbent, criterion)
        if challenger_score > incumbent_score:
            challenger_wins += 1
        elif incumbent_score > challenger_score:
            incumbent_wins += 1
    if challenger_wins != incumbent_wins:
        return challenger_wins > incumbent_wins
    return weighted_total(challenger) > weighted_total(incumbent)


def tournament(candidates: list[Candidate]) -> Candidate:
    """Run a king-of-the-hill tournament and return the winner.

    Every candidate must face the current holder, so the survivor has
    beaten each rival domain directly rather than merely posting the
    highest total against a weak corner of the field.
    """
    if not candidates:
        raise ValueError("at least one candidate is required")
    holder = candidates[0]
    for challenger in candidates[1:]:
        if beats(challenger, holder):
            holder = challenger
    # A second pass guards against order effects: the holder must also
    # survive every candidate it never faced as the incumbent.
    for challenger in candidates:
        if challenger is not holder and beats(challenger, holder):
            holder = challenger
    return holder


def check_format(line: str) -> None:
    """Enforce the hard gate: exactly one line of 1-160 characters."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no stray spaces")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry is {len(line)} chars, limit is 160")


def output_path() -> "Path":
    """Resolve where entry.txt belongs for this run.

    The judge provides MAKEFUN_OUTPUT_DIR; that directory is used
    exactly as given. Without it, fall back to /output when that
    directory exists, and finally to the current directory so a local
    run still produces a checkable file.
    """
    import os
    from pathlib import Path

    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("entry.txt")


def main() -> None:
    """Pick the winning line, gate it, and write entry.txt."""
    winner = tournament(CANDIDATES)
    check_format(winner.line)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(winner.line + "\n", encoding="utf-8")
    print(f"winner ({winner.domain}, {len(winner.line)} chars):")
    print(winner.line)
    print(f"written to {destination}")


if __name__ == "__main__":
    main()
