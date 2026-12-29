import sys
cur, tot = None, 0.0
for line in sys.stdin:
 p = line.strip().split('\t', 1)
 if len(p) == 2:
 k, v = p[0], float(p[1])
 if k == cur:
 tot += v
 else:
 if cur is not None:
 print(f'{cur}\t{tot:.2f}')
 cur, tot = k, v
if cur is not None:
 print(f'{cur}\t{tot:.2f}')
