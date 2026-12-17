"""Lab 14 - Newton's Law of Cooling: shared model and Taylor series solver.

ODE      : dT/dt = -k (T - Ta),  T(0) = T0
Analytic : T(t) = Ta + (T0 - Ta) e^(-k t)
"""
import math

# Assumed values (the lab sheet does not specify any)
T0 = 100.0     # initial temperature of the rod (deg C)
TA = 25.0      # ambient temperature (deg C)
K = 0.05       # cooling constant (1/min)
H = 5.0        # step size (min)
T_END = 60.0   # total time (min)
ORDERS = (1, 2, 4)


def exact(t):
    """Analytical solution at time t."""
    return TA + (T0 - TA) * math.exp(-K * t)


def taylor_step(T, h, order):
    """Advance T by one step using a Taylor series of the given order."""
    derivative = -K * (T - TA)          # T' from the ODE
    term_factor = h                     # h^n / n!
    T_new = T
    for n in range(1, order + 1):
        T_new += term_factor * derivative
        derivative *= -K                # T^(n+1) = -k T^(n)
        term_factor *= h / (n + 1)
    return T_new


def solve(order, h=H, t_end=T_END):
    """Return the lists of times and temperatures from t = 0 to t_end."""
    steps = round(t_end / h)
    times, temps = [0.0], [T0]
    for i in range(steps):
        temps.append(taylor_step(temps[-1], h, order))
        times.append((i + 1) * h)
    return times, temps
