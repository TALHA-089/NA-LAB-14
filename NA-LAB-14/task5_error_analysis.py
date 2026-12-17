"""Task 5 - Error analysis: error measures and observed order of accuracy."""
import math

from cooling import H, ORDERS, exact, solve


def errors(order, h):
    times, temps = solve(order, h)
    return [abs(T - exact(t)) for t, T in zip(times, temps)]


print("TASK 5: ERROR ANALYSIS\n")
print(f"(a) Error measures with h = {H} min")
print(f"{'Order':>6}{'Max error (C)':>16}{'Mean error (C)':>17}"
      f"{'RMSE (C)':>13}{'Max rel. (%)':>15}")
print("-" * 67)
for p in ORDERS:
    times, _ = solve(p)
    e = errors(p, H)
    rmse = math.sqrt(sum(x * x for x in e) / len(e))
    rel = max(100 * x / exact(t) for x, t in zip(e, times))
    print(f"{p:>6}{max(e):16.3e}{sum(e) / len(e):17.3e}{rmse:13.3e}{rel:15.3e}")

print("\n(b) Maximum error when the step size is halved")
print("    observed order = log2(error(h) / error(h/2))")
print(f"{'h (min)':>8}" + "".join(f"{f'Order {p}':>13}{'observed':>10}" for p in ORDERS))
print("-" * 77)
previous = None
for h in (10.0, 5.0, 2.5, 1.25, 0.625):
    current = [max(errors(p, h)) for p in ORDERS]
    row = f"{h:8.3f}"
    for j, e in enumerate(current):
        rate = f"{math.log2(previous[j] / e):.2f}" if previous else "-"
        row += f"{e:13.3e}{rate:>10}"
    print(row)
    previous = current
