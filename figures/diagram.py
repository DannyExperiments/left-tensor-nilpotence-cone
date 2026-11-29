"""Exact evaluation of normalized tensor multipliers along five slices."""
from math import prod

title = "The zero persists and so does its slope"
subtitle = "The twisted tensor powers"
formula = "F_n(t) = t · product of (1 − t/j),  1 ≤ j < n"
notes = [
    "Each teal curve is the tensor multiplier",
    "divided by its nonzero derivative at zero.",
    "The five slices show powers n = 1 to 5.",
    "",
    "On A = Q[t]/(t), only the value survives.",
    "Every curve goes through zero.",
    "",
    "On B = Q[t]/(t²), the slope survives too.",
    "At zero the normalized slope is exactly 1",
    "for every n. The middle term still sees",
    "the tensor map after any number of powers."
]
alt = "Five normalized falling factorials all cross zero and share slope one there. Values vanish modulo t and the slopes survive modulo t squared."
lines=[]
dots=[]
labels=[]
for n in range(1,6):
    y=(n-3)*.47
    lines.append(('grid',[(-1.25,y,0),(1.25,y,0)]))
    curve=[]
    for k in range(121):
        t=(k/120-.5)*.8
        value=t*prod(1-t/j for j in range(1,n))
        curve.append((3*t,y,2.2*value))
    lines.append(('curve',curve))
    lines.append(('tangent',[(-.54,y,-.396),(.54,y,.396)]))
    dots.append(('focus',(0,y,0)))
    labels.append((f'n={n}',(.97,y,curve[110][2]),2,-12))
for x in (-1.2,0,1.2):
    lines.append(('grid',[(x,-.94,0),(x,.94,0)]))
