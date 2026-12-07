import random
import heapq
from collections import deque
from statistics import mean

def simulate(lam, mu, c=1, warm=500, duration=5000,
        seed=42, deterministic=False):
  if not (0 < lam < c*mu and mu > 0 and c >= 1
       and warm >= 0 and duration > 0):
     raise ValueError("Use positive rates and stable capacity")
  arng = random.Random(2*seed)
  srng = random.Random(2*seed+1)
  end = warm + duration
  events, queue = [], deque()
  busy = 0
  clock = 0.0
  area_q = area_n = area_busy = 0.0
  waits, totals = [], []
  admitted = completed_window = 0

  def start(a, now):
    nonlocal busy
    busy += 1
    service = 1/mu if deterministic else srng.expovariate(mu)
    heapq.heappush(events, (now+service, 0, a))
    if warm <= a < end:
       waits.append(now-a)

  first = arng.expovariate(lam)
  if first < end:
      heapq.heappush(events, (first, 1, first))

  while events:
     now, kind, a = heapq.heappop(events)
     dt = max(0, min(now, end)-max(clock, warm))
     area_q += len(queue)*dt
     area_n += (len(queue)+busy)*dt
     area_busy += busy*dt
     clock = now
     if kind == 1: # arrival
        if warm <= now < end:
           admitted += 1
        if busy < c:
           start(a, now)
        else:
           queue.append(a)
        nxt = now + arng.expovariate(lam)
        if nxt < end:
           heapq.heappush(events, (nxt, 1, nxt))
     else: # departure
        busy -= 1
        if warm <= now < end:
           completed_window += 1
        if warm <= a < end:
           totals.append(now-a)
        if queue:
           start(queue.popleft(), now)
  assert len(waits) == len(totals) == admitted
  if not admitted:
     raise ValueError("No observed arrivals; increase duration")
  return {"rho": area_busy/(c*duration),
        "L": area_n/duration, "Lq": area_q/duration,
        "W": mean(totals)*60, "Wq": mean(waits)*60,
        "throughput": completed_window/duration,
        "arrival_rate": admitted/duration}

if __name__ == "__main__":
   for k, v in simulate(5, 8).items():
      print(k, round(v, 4))