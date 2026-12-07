arrivals = [0, 2, 4, 8, 10]
services = [3, 4, 2, 3, 2]
previous = 0
waits, times, departures = [], [], []
print("ID Arrival Service Start Departure Wait System")
for i, (a, s) in enumerate(zip(arrivals, services), 1):
  start = max(a, previous)
  departure = start + s
  wait = start - a
  total = departure - a
  print(i, a, s, start, departure, wait, total)
  waits.append(wait)
  times.append(total)
  departures.append(departure)
  previous = departure
T = previous
print("Wq:", sum(waits)/len(waits))
print("W:", sum(times)/len(times))
print("Lq:", sum(waits)/T)
print("L:", sum(times)/T)
print("Utilization:", sum(services)/T)
print("Throughput per minute:", len(waits)/T)
assert departures == [3, 7, 9, 12, 14]
assert waits == [0, 1, 3, 1, 2]
