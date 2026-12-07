def mm1(lam, mu):
  if not 0 < lam < mu:
     raise ValueError("Require 0 < arrival rate < service rate")
  rho = lam / mu
  return {"rho": rho, "L": lam/(mu-lam),
       "Lq": rho**2/(1-rho), "W": 1/(mu-lam),
       "Wq": rho/(mu-lam), "P0": 1-rho,
       "P(N>=3)": rho**3}

if __name__ == "__main__":
   for lam in [5, 6, 7, 7.6, 8]:
      print(f"Arrival rate: {lam}/hour")
      if lam >= 8:
          print("Unstable: no finite steady-state mean")
          continue
      m = mm1(lam, 8)
      for k, v in m.items():
          print(k, round(v*60 if k in ("W", "Wq") else v, 4))
      assert abs(m["L"] - lam*m["W"]) < 1e-9
      assert abs(m["Lq"] - lam*m["Wq"]) < 1e-9
