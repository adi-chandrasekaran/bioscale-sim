"""A solid tumour has an uneven blood supply. As it grows, it can outgrow the vessels that feed it. New vessels may form, but they often follow irregular paths, and pressure from the surrounding tissue can squeeze them enough to restrict blood flow. Oxygen and glucose travel from the blood into nearby tissue by diffusion. As they spread, cells along the way take them up, leaving less for cells farther from a functioning vessel. This is why a tumour can contain well-supplied areas alongside patches where cells are starved of oxygen, glucose or both. A cell deep inside a tumour may have a good supply if it sits beside a functioning vessel, while one near the edge may struggle if local blood flow is poor. Conditions can also change over time as blood flow through individual vessels rises and falls. These local differences matter because the two resources affect how cells use each other. Where oxygen is scarce but glucose is plentiful, cells that can increase glycolysis may keep dividing while their neighbours slow down. Where glucose is scarce but oxygen is available, cells that can use other fuels may have the advantage. Where both are scarce, even cells well adapted to low oxygen can struggle because they lack the glucose needed to sustain glycolysis. In that setting, cells that can survive for long periods with very little energy may outlast faster-growing neighbours. This is how different groups of tumour cells can come to dominate different parts of the same tumour.

Aim
Find whether the effect of oxygen shortage depends on glucose supply and
whether that dependence changes which clone grows faster.

Derivation
Let x and y be the missing fractions of oxygen and glucose. For each clone
measure four net rates per day. In order these are u with both plentiful,
v with oxygen absent, w with glucose absent and z with both absent.
At full glucose the oxygen line is u + (v-u)x. At zero glucose it is
w + (z-w)x. Interpolate between those lines using y as the weight of
the second line. Expanding gives r = u + (v-u)x + (w-u)y + Ixy
where I = z-v-w+u. Without interaction the two changes simply add,
predicting z = v+w-u. I measures the departure from that prediction.
The oxygen slope is v-u+Iy, so the glucose level changes that slope.

Subtract the two rates to get s. Its interaction coefficient is IB-IA.
Even strong interactions cancel in s if both clones respond equally.
For constant conditions integrate dN/dt = rN to obtain N(t)=N(0)exp(rt).
Dividing B's count by A's gives initial odds times exp(st). With initial
B fraction p the odds are p/(1-p). Converting back gives
p(t) = p exp(st)/(1-p+p exp(st)). A positive s increases B's share
even if both populations shrink.

Three synthetic checks below represent equal responses, an oxygen-driven
reversal and an extra penalty under joint scarcity. These are invented
rates for checking arithmetic. Real validation needs independent labelled
counts over time at measured concentrations. Estimate each rate from
log(final count / initial count) divided by elapsed days for positive
counts and compare predictions against conditions withheld from fitting.
"""

from math import exp

import Glucose
import Oxygen


def rate(x, y, corners):
    u, v, w, z = corners
    return u + (v - u) * x + (w - u) * y + (z - v - w + u) * x * y


def selection(oxygen, glucose, oxygen_reference, glucose_reference, a, b):
    x = Oxygen.shortage(oxygen, oxygen_reference)
    y = Glucose.shortage(glucose, glucose_reference)
    return rate(x, y, b) - rate(x, y, a)


def fraction(initial, s, days):
    if not 0 <= initial <= 1 or days < 0:
        raise ValueError("Expected a fraction and nonnegative elapsed days")
    if initial in (0, 1):
        return initial
    if s > 0:
        return initial / (initial + (1 - initial) * exp(-s * days))
    weighted = initial * exp(s * days)
    return weighted / (1 - initial + weighted)


if __name__ == "__main__":
    from math import isclose

    a = (0.3, 0.1, 0.2, 0.0)
    cases = [
        (a, (0, 0, 0)),
        ((0.2, 0.2, 0.1, 0.1), (0, -0.1, 0)),
        ((0.3, 0.1, 0.2, -0.4), (0, 0, -0.1)),
    ]
    for b, expected in cases:
        for clone in (a, b):
            u, v, w, _ = clone
            assert isclose(rate(0.5, 0, clone), Oxygen.rate(1, 2, u, v))
            assert isclose(rate(0, 0.5, clone), Glucose.rate(1, 2, u, w))
        for (o, g), target in zip(((1, 2), (2, 1), (1, 1)), expected):
            assert abs(selection(o, g, 2, 2, a, b) - target) < 1e-12
    assert selection(0, 2, 2, 2, a, cases[1][0]) > 0
