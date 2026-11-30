"""Educational static lifting calculations; not approved for operational use."""
import math

def positive(value):
    if not math.isfinite(value) or value <= 0:
        raise ValueError('Expected a finite positive value')
    return value

def sling_tension_kn(load_kn, angle_from_vertical_deg):
    """Ideal symmetric two-leg sling, equal load sharing, static conditions."""
    positive(load_kn)
    if not 0 <= angle_from_vertical_deg < 90:
        raise ValueError('Angle must be in [0, 90) degrees')
    return load_kn / (2 * math.cos(math.radians(angle_from_vertical_deg)))

def average_pressure_kpa(force_kn, area_m2):
    """Uniform average contact pressure, not peak pressure or bearing capacity."""
    return positive(force_kn) / positive(area_m2)

def support_reactions_kn(load_kn, span_m, offset_m):
    """Simply supported ideal beam with one point load between supports."""
    positive(load_kn); positive(span_m)
    if not 0 <= offset_m <= span_m:
        raise ValueError('Load must lie between supports')
    right = load_kn * offset_m / span_m
    return load_kn - right, right
