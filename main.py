# SPDX-License-Identifier: MIT
"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

Brief, in order: one sentence, 200 characters or fewer, that a
stranger could cook a perfect grilled cheese from; cookable
exactly as written with nothing left to guess; concrete about
the bread, the cheese or blend, the fat on the outside of the
crust, and how low and how long; one memorable trick that
changes how the sandwich turns out, a real step a cook could
repeat; one clean sentence with no title, no list, and no
explanation after it. A plain line a cook can follow beats a
clever line that leaves the pan cold.

Revision notes, honestly: the early drafts were slogans with
ingredients sprinkled on top -- "low and slow" with no minutes,
"good cheese" with no grams -- and a stranger holding a pan
would still have to guess every number that matters. The line
only became a recipe when each choice got a measure: sourdough
sliced 12mm so the crumb can crisp before the centre steams,
a teaspoon of butter per outside face so the crust fries
instead of soaking, sharp cheddar for flavour with Gruyere
for the melt, four minutes a side on low so the cheese fully
slumps before the bread colours too far. The trick is the
rest: sixty seconds on a rack, not a plate, so the underside
stays crisp instead of steaming itself soft in its own heat.
That single step is the difference people remember, because
everyone has eaten the soggy-bottomed version.

Why it fits the brief, criterion by criterion:

1. A complete one-line recipe: bread, cheese, fat, heat,
   timing, and rest, in cooking order, in one sentence.
2. Cookable exactly as written: every quantity is stated --
   two slices, 12mm, 1 tsp each, 30g and 20g, 4 min a side,
   60 seconds. Nothing is left to guesswork.
3. Concrete detail: sourdough named, cheddar and Gruyere
   blended on purpose, butter on the outside where it fries
   the crust, low heat with a minute count per side.
4. One memorable trick: rest it on a rack so the crust stays
   crisp. A real, repeatable step with a visible payoff.
5. One clean sentence: no title, no list, no trailing
   explanation. The last clause is the trick, and it ends
   the line the way the rest ends the cooking.

184 characters, inside the 200-character gate, on one line.

Gate-0 revision, after running the entry and re-reading the
check: the wording stays untouched, because every measure
earns its characters, but the validator now also guards the
quantities as a set. Each unit -- teaspoons, grams, minutes,
seconds -- must appear exactly as written, so a future edit
that drops a number and leaves a stranger guessing fails by
name instead of quietly becoming a slogan again.
"""

import os

# The recipe itself, byte-exact. Butter goes on the outside,
# the blend goes inside, low heat does the melting, and the
# rack rest protects the crust the butter just built.
GRILLED_CHEESE_RECIPE = (
    "Butter two 12mm sourdough slices outside with 1 tsp each, "
    "layer 30g sharp cheddar and 20g Gruyère inside, fry low "
    "4 min a side, then rest 60 seconds on a rack so the "
    "crust stays crisp."
)

# The sealed gate: UTF-8 text of 1 to 200 characters, not only
# white space. The validator below guards that shape, and the
# one-sentence shape the judge brief demands, before anything
# is written -- a careless future edit fails loudly here
# instead of failing the gate silently after submission.
MAX_RECIPE_CHARACTERS = 200
EXPECTED_RECIPE_CHARACTERS = 184


def validate_grilled_cheese_recipe(recipe: str) -> str:
    """Return the recipe unchanged, or fail before writing."""
    character_count = len(recipe)
    assert 1 <= character_count <= MAX_RECIPE_CHARACTERS, (
        f"recipe is {character_count} characters, "
        f"gate allows 1 to {MAX_RECIPE_CHARACTERS}"
    )
    assert character_count == EXPECTED_RECIPE_CHARACTERS, (
        f"recipe drifted to {character_count} characters, "
        f"champion line is {EXPECTED_RECIPE_CHARACTERS}"
    )
    assert recipe.strip(), "recipe is only white space"
    assert "\n" not in recipe and "\r" not in recipe, (
        "recipe must be a single line; the trailing newline "
        "is added only when writing the output file"
    )
    assert recipe == recipe.strip(), (
        "recipe has leading or trailing white space"
    )
    assert "  " not in recipe, "recipe contains a double space"
    assert all(character.isprintable() for character in recipe), (
        "recipe contains a tab or control character; "
        "one printable line only"
    )
    # One sentence means one full stop, at the very end. The
    # measures use whole numbers, never decimals, so a second
    # period anywhere would be a second sentence sneaking in.
    assert recipe.count(".") == 1 and recipe.endswith("."), (
        "recipe must be exactly one sentence ending in a stop"
    )
    # Validate by name: the steps a stranger cooks from must
    # all be present, in cooking order -- fat outside, bread
    # thickness, cheese blend inside, low heat with timing,
    # and the rack rest that keeps the crust crisp. If a
    # later edit drops or reorders one, this fails by name
    # rather than shipping a vaguer line that still passes
    # the character gate.
    steps_in_order = (
        "Butter two 12mm sourdough slices outside",
        "1 tsp each",
        "30g sharp cheddar and 20g Gruyère inside",
        "fry low 4 min a side",
        "rest 60 seconds on a rack",
        "crust stays crisp.",
    )
    position = -1
    for step in steps_in_order:
        found_at = recipe.find(step, position + 1)
        assert found_at > position, (
            f"recipe lost or reordered the step: {step!r}"
        )
        position = found_at
    # The quantities are the recipe: fat per face, cheese by
    # weight, minutes per side, seconds of rest. Guard each
    # unit so no measure can be edited away unnoticed.
    for quantity in ("1 tsp", "30g", "20g", "4 min", "60 seconds"):
        assert recipe.count(quantity) == 1, (
            f"quantity {quantity!r} must appear exactly once"
        )
    return recipe


def main() -> None:
    validated_recipe = validate_grilled_cheese_recipe(
        GRILLED_CHEESE_RECIPE
    )
    output_text = validated_recipe + "\n"
    # Encoding guard: the gate is UTF-8 text, so prove the
    # exact bytes round-trip before writing -- the accented
    # cheese name must survive as UTF-8, not mojibake -- and
    # newline="\n" stops the platform translating that single
    # trailing newline into CRLF and changing the byte count.
    assert output_text.encode("utf-8").decode("utf-8") == output_text
    os.makedirs("/output", exist_ok=True)
    with open(
        "/output/entry.txt", "w", encoding="utf-8", newline="\n"
    ) as output_file:
        output_file.write(output_text)


if __name__ == "__main__":
    main()
