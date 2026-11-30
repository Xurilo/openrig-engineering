# OpenRig Engineering

An early-stage open-source educational Python toolkit for transparent lifting and rigging calculations.

## Quick start
Requires Python 3.10+; no external dependencies.

```python
from openrig import sling_tension_kn, average_pressure_kpa, support_reactions_kn
print(sling_tension_kn(100, 60)) # approximately 100 kN per leg
print(average_pressure_kpa(100, 2)) # 50 kPa
print(support_reactions_kn(100, 4, 1)) # (75, 25) kN
```

Run tests: `python -m unittest discover -s tests -v`.

## Methods and limitations
- Symmetric two-leg sling: T = W/(2 cos(theta)), angle measured from vertical. Assumes ideal equal sharing and static loading.
- Average pressure: p = F/A, with kN and m² yielding kPa. Does not establish ground bearing capacity or peak pressure.
- Support reactions: R_B = W*x/L and R_A = W-R_B, for a single point load on ideal simple supports.

Experimental educational software only. No certification or independent engineering validation. Do not use for lift approval or operational decisions. Dynamic effects, equipment ratings, load factors, ground conditions and applicable standards require independent professional assessment.

## Roadmap (proposed)
1. Expand input validation and reference examples.
2. Add unit handling and independent calculation verification.
3. Add educational load distribution scenarios.
4. Develop a browser interface and report exports.
5. Invite independent engineering review and contributions.
6. Improve documentation and release tooling.

## Contributing
Open an issue describing a reproducible example, assumptions, units and expected results. Do not include confidential project data.

## License
MIT.
