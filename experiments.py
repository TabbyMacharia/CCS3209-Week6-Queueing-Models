from statistics import mean, stdev
from queue_des import simulate

scenarios = [
  ("M/M/1 baseline", 5, 8, 1, False),
  ("M/M/2 baseline", 5, 8, 2, False),
  ("M/M/1 high demand", 7, 8, 1, False),
  ("M/M/2 high demand", 7, 8, 2, False),
  ("M/D/1 baseline", 5, 8, 1, True),
]

print("Scenario | rho | Lq | Wq min | 95% CI | KES/h")

for name, lam, mu, c, det in scenarios:
  runs = [simulate(lam, mu, c, seed=1000+100*j,
             deterministic=det) for j in range(10)]
  waits = [r["Wq"] for r in runs]
  avg = mean(waits)
  half = 2.262*stdev(waits)/(len(waits)**0.5)
  lq = mean(r["Lq"] for r in runs)
  rho = mean(r["rho"] for r in runs)
  cost = 300 * c + 200 * lq
  print(f"{name} | {rho:.3f} | {lq:.3f} | {avg:.2f} | "
      f"[{avg-half:.2f}, {avg+half:.2f}] | {cost:.2f}")
