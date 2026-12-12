"""Calculate monthly contribution and minimum views for a profit target."""
import argparse
from fractions import Fraction
from math import ceil

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("views", type=int)
for field in ("rpm", "fixed", "variable_per_thousand", "target"):
    parser.add_argument(field, type=Fraction)
a = parser.parse_args()
if min(vars(a).values()) < 0:
    parser.error("Use nonnegative amounts and views")
margin = a.rpm - a.variable_per_thousand
print(f"Revenue {float(a.views*a.rpm/1000):.2f}")
print(f"Contribution {float(a.views*margin/1000-a.fixed):.2f}")
if margin <= 0:
    print("Nonpositive margin. More traffic cannot increase profit.")
else:
    print("Required monthly views", ceil(1000*(a.fixed+a.target)/margin))
