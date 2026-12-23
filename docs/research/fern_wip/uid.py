"""uid.py ADDR...: does a dummy declaration (shifts the decl uids) lower the score of build/try/ke/ADDR.cpp"""
import sys,re,os,io,contextlib
import fam
def dum(n,tag='z'): return ''.join(f'extern int zz_{tag}{i};\n' for i in range(n))
for a in sys.argv[1:]:
    t=open(f'build/try/ke/{a}.cpp').read()
    i=t.index('\n')+1
    T={f'k{n:02}':t[:i]+dum(n)+t[i:] for n in range(int(os.environ.get("N","33")))}
    r=fam.sv(int(a,16),T,3)
    print(a,r if not isinstance(r,str) else r[:200])
