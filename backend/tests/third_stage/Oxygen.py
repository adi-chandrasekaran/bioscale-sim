"""Oxygen helps cells extract energy from nutrients. Inside the mitochondria, the structures that carry out most of a cell’s energy production, oxygen accepts electrons at the end of a series of chemical reactions. This allows the cell to make large amounts of ATP, the molecule that supplies energy for everything from repairing damage to dividing into two daughter cells. When oxygen becomes scarce, a condition called *hypoxia*, cells can adjust how they produce and spend energy. One of the main ways they do this is through a protein called HIF. When oxygen is plentiful, cells continually break down HIF. When oxygen falls, HIF builds up and switches on genes that help cells take in more glucose and break it down through glycolysis. This process can produce ATP without oxygen, but it yields much less ATP per molecule of glucose than mitochondrial respiration. Cells can also slow down energy-intensive activities, such as making proteins and preparing to divide. Some enter a resting state called *quiescence* and resume dividing when conditions improve. Others keep growing despite the shortage. If oxygen levels fall far enough for long enough, cells may run out of the energy they need to maintain themselves and die. These differences in how cells respond to hypoxia help explain why some groups of tumour cells survive and expand while others shrink.

Aim
Measure how oxygen changes each clone's net growth rate while holding the other
resource fixed. We hope to find whether scarcity can reverse the growth advantage.

Derivation
Let C be the local oxygen concentration and R a positive reference concentration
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
