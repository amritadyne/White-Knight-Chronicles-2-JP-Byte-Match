import re,itertools,random
from pk8 import desc
from pw1 import F,add,run,S
import os
F.clear(); a='00ad5620'
s=open(os.environ['S']+'/keep/bat_00ad5620.cpp').read(); s=re.sub(r'\n// as.*','',s)
i=s.index('s8 pri = -128;'); hd=s[:i]
h=hd+'''@I Op** const hd = &t_r->q; Op** pp = hd; while (*pp) { Op* o; while (likely((o = *pp) != 0) && unlikely((0x200 & o->st) != 0)) { *pp = o->nx; o->nx = can; can = o; } if (unlikely(o == 0)) break; s8 old = pri; @C { Op* w = *pp; w->tm = tm; pp = &w->nx; } } @Z if (best != hd && best != 0) fn_00ad0674(t, tk(best)); if (@U) fn_00ad54e4(t, can); }'''
assert 'bt(Op**' not in s
CL='fn_00ad0428(t, o, &pri, &cnt, &tm, buf)'
E_='{ Op* w = *pp; w->tm = tm; pp = &w->nx; }'
D='s64 d = tm - (*pp)->dl;'; Y='{ best = pp; bd = d; }'
bod=[D+' if (pri != old) '+Y+' else if (@u) '+Y, D+' if (pri != old || @u) '+Y, D+' if (pri == old) { if (@u) '+Y+' } else '+Y, D+' if (pri != old) goto tk; if (@u) { tk: best = pp; bd = d; }', D+' if (pri != old || bd < d || hd == best) '+Y, D+' if (pri != old) '+Y+' else if (bd < d) '+Y+' else if (hd == best) '+Y, D+' if (pri == old && !(@u)) ; else '+Y]
us=['bd < d || hd == best','unlikely(bd < d || hd == best)','unlikely(bd < d) || hd == best','bd < d || unlikely(hd == best)']
C=[]
for b in bod:
  for u in us:
    B=b.replace('@u',u)
    for f in ('if (likely(%s)) { @B }','if (%s) { @B }','if (!%s) goto nx; { @B } nx: ;','if (!%s) { @E continue; } { @B }','if (%s == 0) { @E continue; } { @B }','bool r = %s; if (!r) goto nx; { @B } nx: ;','if (%s) { @B @E continue; }','bool r = %s; if (r) { @B }','int r = %s; if (r) { @B }','if (%s) { @B @E } else { @E } continue;'):
      x=(f%CL).replace('@B',B).replace('@E',E_)
      if x not in C: C.append(x)
pa={'p':'s8 pri = -128;','t':'s64 tm = t_r->a512 + t_r->a496;','b':'Op** best = 0;','c':'u32 cnt = 0;','d':'s64 bd = 0;','n':'Op* can = 0;'}
I=[' '.join(pa[k] for k in o) for o in ('ptbcdn',)]+[' '.join(pa[k] for k in o) for o in itertools.permutations('ptbcdn') if o.index('p')<o.index('c')]
o1=dict(I=I,C=C,Z=['bool z = can == 0;','int z = 0 == can;','u8 z = can == 0;','bool z = !can;','bool z = can != 0;'],U=['!likely(z)','unlikely(!z)','unlikely(z)','unlikely(z == false)'])
def g(c):
    x=h
    for k in 'ICZU': x=x.replace('@'+k,c[k])
    return x
if __name__=='__main__': desc(a,o1,g,100)
