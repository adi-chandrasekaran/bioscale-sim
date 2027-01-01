"""Glucose serves two important purposes in a growing tumour. It supplies energy, and it provides some of the raw materials a cell needs to make a copy of itself. When a cell takes up glucose, it can break it down through glycolysis to make ATP. It can also divert some of that glucose into other chemical reactions that produce the building blocks of DNA, proteins and the fats that form cell membranes. One of these pathways also helps protect the cell from damage caused by highly reactive molecules that can harm DNA and proteins. Many tumour cells take up large amounts of glucose and convert much of it into lactate even when oxygen is plentiful. This pattern is called the *Warburg effect*. When glucose becomes scarce, cells that rely heavily on it may struggle to produce enough energy, build new cell material and repair damage at the same time. They may slow or stop dividing to conserve resources. Some cells can make up part of the energy shortfall by using other nutrients, such as glutamine or fatty acids, especially when enough oxygen is available for mitochondrial respiration. How well a cell copes with glucose scarcity therefore depends on what else it can use for fuel and how much energy and material it needs to keep growing.

Aim
Measure how glucose changes each clone's net growth rate while holding the other
resource fixed. We hope to find whether scarcity can reverse the growth advantage.

Derivation
Let C be the local glucose concentration and R a positive reference concentration
in the same units. The fraction missing is x = (R - C)/R. We study 0 <= C <= R.
At R, x is zero. At zero supply, x is one.

Over a short time dt, each cell produces b dt new cells on average and loses
d dt cells to death. For N cells this gives dN/dt = (b - d)N. Write r = b - d
in inverse days. Let u be the rate at full supply and v the rate at zero supply.
Assume equal changes in supply produce equal changes in rate. The straight line
between these endpoints is r = (1-x)u + xv = u - (u-v)x. Negative rates mean
deaths exceed births. The penalty u-v can differ between clones.

Subtract A's rate from B's to obtain s = (uB-uA) - [(uB-vB)-(uA-vA)]x.
If the penalties differ, setting s to zero gives the crossing at
x = (uB-uA)/[(uB-vB)-(uA-vA)]. Only crossings between zero and one apply.
Equal penalties leave the original difference unchanged at every concentration.
"""


def shortage(concentration, reference):
    if reference <= 0 or not 0 <= concentration <= reference:
        raise ValueError("Expected a positive reference and concentration within its range")
    return 1 - concentration / reference


def rate(concentration, reference, full_rate, empty_rate):
    missing = shortage(concentration, reference)
    return full_rate - (full_rate - empty_rate) * missing
