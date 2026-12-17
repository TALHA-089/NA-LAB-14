# NA Lab 14: Newton's Law of Cooling with the Taylor Series Method

Models a heated metal rod cooling in air, `dT/dt = -k (T - Ta)`, and compares
Taylor series solutions of order 1, 2 and 4 with the analytical solution.

| File | Purpose |
|------|---------|
| `cooling.py` | Model parameters, analytical solution, Taylor solver |
| `task3_taylor.py` | Numerical solution |
| `task4_comparison.py` | Numerical against analytical values |
| `task5_error_analysis.py` | Error measures and observed order |
| `task6_graphs.py` | Saves the graphs in `screenshots/` |

```
pip install matplotlib
python task3_taylor.py
python task4_comparison.py
python task5_error_analysis.py
python task6_graphs.py
```

Parameters (T0 = 100 °C, Ta = 25 °C, k = 0.05 /min, h = 5 min) are assumed values
and can be changed at the top of `cooling.py`.
