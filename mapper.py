#!/usr/bin/env python3
import csv,io,sys
for i,row in enumerate(csv.reader(io.TextIOWrapper(sys.stdin.buffer,encoding="utf-8-sig",newline=""))):
 if i==0 or len(row)<9: continue
 try: print(f"{row[8].strip()}\t{float(row[3])*float(row[7]):.2f}")
 except ValueError: pass
