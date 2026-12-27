import sys, py3
from py3 import *
h=h.replace('@Fn(T* t)','static inline bool bt(Op** pp, Op** best, Op** hd, s8 old, s8 pri, s64 d, s64 bd) { if (old != pri) return true; if (bd < d) return true; return best == hd; }\nstatic inline bool bu(Op** best, Op** hd, s8 old, s8 pri, s64 d, s64 bd) { return old != pri || bd < d || best == hd; }\nstatic inline void sv(Op**& pp, s64 tm) { (*pp)->tm = tm; pp = &(*pp)->nx; }\nstatic inline void sw(Op**& pp, s64 tm) { Op* w = *pp; pp = &w->nx; w->tm = tm; }\n@Fn(T* t)')
CL='fn_00ad0428(t, o, &pri, &cnt, &tm, buf)'
E_='{ Op* w = *pp; pp = &w->nx; w->tm = tm; }'
Rs=['s8 old = pri; if (!%s) { %s continue; } { @C } @E'%(CL,E_),'s8 old = pri; if (!%s) { @E continue; } @C @E'%CL,'s8 old = pri; if (likely(%s)) { @C } @E'%CL,'s8 old = pri; if (%s) { @C @E continue; } @E'%CL,
 's8 old = pri; if (__builtin_expect(%s, 1)) { @C } @E'%CL,'s8 old = pri; if (!%s) { @E } else { @C @E }'%CL,'s8 old = pri; if (%s) { @C @E } else { @E }'%CL]
B1=['Op* o; while (likely((o = *pp) != 0) && unlikely((o->st & 0x200) != 0)) { @M } if (o == 0) break;','Op* o = *pp; if (unlikely(o == 0)) break; if (unlikely((o->st & 0x200) != 0)) { @M continue; }','Op* o; if (unlikely((o = *pp) == 0)) break; if (unlikely(ck(o))) { @M continue; }']
o1['W']=[]
for c in ('while (*pp)','while (*pp != 0)','if (*pp) for (;;)','if (*pp) do'):
  for b in B1:
    for r in Rs:
      if c[:2]=='if' and ('continue' in r or 'continue' in b): continue
      if 'continue' in b: b2='for (;;) { '+b+' '+r+' }' if 0 else b
      o1['W'].append(c+' { '+b+' '+r+(' if (*pp == 0) break;' if '(;;)' in c else '')+' }'+(' while (*pp);' if c.endswith('do') else ''))
o1['C']=[c for c in o1['C'] if not c.startswith('bool ch')]+['if (bt(pp, best, hd, old, pri, tm - (*pp)->dl, bd)) { best = pp; bd = tm - (*pp)->dl; }','s64 d = tm - (*pp)->dl; if (bt(pp, best, hd, old, pri, d, bd)) { best = pp; bd = d; }','s64 d = tm - (*pp)->dl; if (bu(best, hd, old, pri, d, bd)) { best = pp; bd = d; }']
o1['E']+=['sv(pp, tm);','sw(pp, tm);']; o1['E']=[o1['E'][2]]+o1['E']
o1['Fn']=['void f']
if __name__=='__main__': desc(a,o1,g3,int(sys.argv[1]) if 'sys' in globals() else 90)
