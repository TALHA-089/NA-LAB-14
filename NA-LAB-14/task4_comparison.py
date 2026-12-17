"""Task 4 - Numerical results compared with the analytical solution."""
from cooling import ORDERS, exact, solve

print("TASK 4: NUMERICAL vs ANALYTICAL SOLUTION")
print("Analytical: T(t) = Ta + (T0 - Ta) e^(-kt)\n")

results = [solve(p)[1] for p in ORDERS]
times = solve(1)[0]

print(f"{'t (min)':>8}{'Exact (C)':>13}"
      + "".join(f"{f'Order {p}':>13}" for p in ORDERS)
      + "".join(f"{f'|Err {p}|':>12}" for p in ORDERS))
print("-" * 96)
for i, t in enumerate(times):
    T = exact(t)
    print(f"{t:8.1f}{T:13.6f}"
          + "".join(f"{r[i]:13.6f}" for r in results)
          + "".join(f"{abs(r[i] - T):12.2e}" for r in results))
