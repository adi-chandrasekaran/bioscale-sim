"""What spatial constraints contribute to this

A solid tumor is a 3D structure with uneven access to resources. Where a clone is physically located often matters more than its genetic mutations.

- The Core vs. The Edge: Cells at the outer edge of a tumor have easy access to oxygen, nutrients, and room to expand. Cells trapped in the dense core face extreme crowding, physical pressure, and starvation, forcing them to either die or evolve survival mechanisms like hibernation (quiescence).
- Distance from Blood Vessels: Oxygen and glucose can only diffuse a tiny distance (about 100 to 200 micrometers) from a blood vessel. Clones located far from vessels live in hypoxic (low-oxygen) and acidic zones, which selects for cells that can switch their metabolism to survive without oxygen.
- Physical Barriers: Tumors are surrounded by a dense mesh of proteins called the extracellular matrix (ECM). To escape and spread, a clone must either evolve the ability to secrete enzymes that chew through this mesh or physically squeeze through tight spaces, which can actually deform the cell's nucleus and cause even more DNA damage.
- Spatial Isolation (Genetic Drift): Because solid tumor cells are packed tightly together and cannot easily move past one another, a slightly weaker clone might survive simply because it is physically walled off from a stronger, faster-growing competitor.

Aim
Predict where each clone exceeds half the local population after a given
time. We hope to explain changes in dominance from vessel placement and
starting composition. The introduction describes possible pressures.
The model uses measured supply at vessel sites and fixed local populations
of competitors in the sense that cells stay in place. It omits movement,
crowding and random drift. The quoted distance is illustrative.

Derivation
Divide the tumour into cubes of side h. For each nutrient let D be its
diffusion coefficient in square micrometres per day and k its removal
rate per day. Assume consumption is proportional to concentration C.
Across a face with neighbour concentration T, diffusion brings in
D(T-C)/h per unit area per day. Multiply by face area h² and divide
by cube volume h³ to get D(T-C)/h². Missing neighbours represent
sealed faces. At steady state the sum of these gains balances kC.
For n neighbours this gives sum(T) - nC = kh²C/D, hence
C = sum(T)/(n + kh²/D). Hold vessel cubes fixed and repeat the update
until changes are small. Positive k makes the weights sum to less than
one, so errors shrink. Each nutrient has its own D and k. The length
sqrt(D/k) sets the scale of spread, with no sharp cutoff.

Use Both.py to turn each pair of concentrations into s and then into
the local B fraction. B dominates above half, A below half, with a tie
at half. For mixed starting populations this follows from the odds
p/(1-p) times exp(st) exceeding one. A faster clone may need time to
catch up. Supply is assumed steady throughout that interval.
"""

from math import dist

import Both


def field(sites, vessels, spacing, diffusion, removal):
    if min(spacing, diffusion, removal) <= 0 or not vessels.keys() <= sites:
        raise ValueError("Check transport parameters and vessel positions")
    neighbours = {p: [q for q in sites if dist(p, q) == 1] for p in sites}
    loss = removal * spacing**2 / diffusion
    values = dict.fromkeys(sites, 0.0)
    values.update(vessels)
    for _ in range(10000):
        change = 0
        for p in sites - vessels.keys():
            nearby = neighbours[p]
            updated = sum(values[q] for q in nearby) / (len(nearby) + loss)
            change = max(change, abs(updated - values[p]))
            values[p] = updated
        if change < 1e-10:
            return values
    raise RuntimeError("Supply calculation failed to converge")


def predict(initial, oxygen, glucose, references, a, b, days):
    result = {}
    for site, share in initial.items():
        s = Both.selection(oxygen[site], glucose[site], *references, a, b)
        result[site] = Both.fraction(share, s, days)
    return result


if __name__ == "__main__":
    origin = (0, 0, 0)
    sites = {origin, (1, 0, 0), (0, 1, 0), (0, 0, 1)}
    oxygen = field(sites, {origin: 1}, 1, 1, 3)
    glucose = field(sites, {origin: 1}, 1, 1, 1)
    shares = predict(dict.fromkeys(sites, 0.5), oxygen, glucose, (1, 1),
                     (0.3, 0.1, 0.2, 0), (0.2, 0.2, 0.1, 0.1), 5)
    assert shares[origin] < 0.5
    for site in sites - {origin}:
        assert oxygen[site] == 0.25 and glucose[site] == 0.5
        assert shares[site] > 0.5
