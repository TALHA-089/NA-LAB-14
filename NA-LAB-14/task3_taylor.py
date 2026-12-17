"""Task 3 - Numerical solution using the Taylor series method."""
from cooling import H, K, ORDERS, T0, T_END, TA, solve

print("TASK 3: TAYLOR SERIES METHOD")
print(f"T0 = {T0} C, Ta = {TA} C, k = {K} /min, h = {H} min, t = 0 to {T_END} min\n")

results = [solve(p)[1] for p in ORDERS]
times = solve(1)[0]

print(f"{'t (min)':>8}" + "".join(f"{f'Order {p} (C)':>15}" for p in ORDERS))
print("-" * 53)
for i, t in enumerate(times):
    print(f"{t:8.1f}" + "".join(f"{r[i]:15.6f}" for r in results))
