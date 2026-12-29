exec(open('build/heron/wt3.py').read())
import re,itertools
s0=open('/tmp/claude-0/z0_00116150.cpp').read(); hd=s0[:s0.index('#include')]; s=s0
F=['u32 a, b, c, d;','const char* a, *b, *c, *d;','u16 a[8];','int a, b, c, d;','u64 a, b;','u32 a[4];','int a[4];','enum E9 { e0, e1 = 0x7fffffff } a, b, c, d;','long a, b, c, d;','struct Q1 { u32 a, b; } a, b;','char a[16];']
Lt=['int','u32','const char*','long','enum E8 { x0, x1 = 0x7fffffff }','bool' if 0 else 'float']
def run(c):
  f,l=c
  t=s.replace('struct A16 { u32 a, b, c, d; }','struct A16 { %s }'%F[f]).replace('int l; int k; int v;',Lt[l]+' l; int k; int v;').replace('l = s ? fn_00bc2f00(s) : 0;','l = s ? (%s)fn_00bc2f00(s) : (%s)0;'%(('enum E8' if l==4 else Lt[l]),('enum E8' if l==4 else Lt[l])))
  return ns(t),c
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(4) as ex: R=list(ex.map(run,[(f,l) for f in range(len(F)) for l in range(len(Lt))]))
for r in sorted(R)[:14]: print(r[0],F[r[1][0]],'|',Lt[r[1][1]])
