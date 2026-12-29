open("/content/reducer.py", "w").write("\n".join([
"import sys",
"cur, tot = None, 0.0",
"for line in sys.stdin:",
" p = line.strip().split('\\t', 1)",
" if len(p) == 2:",
" k, v = p[0], float(p[1])",
" if k == cur:",
" tot += v",
" else:",
" if cur is not None:",
" print(f'{cur}\\t{tot:.2f}')",
" cur, tot = k, v",
"if cur is not None:",
" print(f'{cur}\\t{tot:.2f}')",
]) + "\n")
!head -n 50 /content/coffee_sales.csv | python3 /content/mapper.py | awk -F'\t' 'NF!=2 || ($2+0)!=$2 {print "BAD:", $0}'
!head -n 50 /content/coffee_sales.csv | python3 /content/mapper.py | sort -t$'\t' -k1,1 | head -n 15
