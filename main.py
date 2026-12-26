#!/usr/bin/env python3
"""Write the plain-text high-protein bowl recipe to /output/entry.txt."""

import os

ENTRY = """Chili-Crisp Tuna & Cottage Cheese Crunch Bowl
One bowl, five minutes, about 43 g protein, no protein powder.

You need: 1 small can tuna in water, drained (about 95 g, 22 g protein);
125 g cottage cheese (14 g protein); 60 g frozen shelled edamame
(7 g protein); 1/2 cucumber and 6 cherry tomatoes, chopped; 1 spring
onion, sliced; 2 tsp chili crisp, plus a little extra to finish;
1 tsp soy sauce; zest and juice of 1/2 lemon; black pepper.

Minute 0-2: Microwave the edamame in your serving bowl for 90 seconds;
tip away any water. While it heats, chop the cucumber, tomatoes and
spring onion.
Minute 2-4: Add the cottage cheese to the warm edamame and stir in the
chili crisp, soy sauce, lemon zest and juice, and black pepper. This
becomes the creamy, spicy dressing - no mayonnaise needed.
Minute 4-5: Fold in the tuna, cucumber and tomatoes, keeping the tuna
in big flakes rather than mashing it. Top with the spring onion and a
final drizzle of chili crisp, taste for salt, and eat straight from
the bowl with a spoon.

Why it works: warm edamame against cold, crunchy cucumber; creamy
cottage cheese carrying chili heat and lemon; flaky tuna making it
feel like a proper meal. About 380 kcal, filling for hours, and every
ingredient is an ordinary supermarket staple.
"""


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
