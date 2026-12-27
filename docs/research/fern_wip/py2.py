import py1
from py1 import *
h=h.replace('u8 z1[164]; s64 a496; u8* p; u32 z2;','u8 z1[164]; s64 a496; u32 z2; u8* p;')
i=h.index('@W'); h=h[:i]+'@W\n@F }\n'
NC=['(*pp)->tm = tm; pp = &(*pp)->nx;','Op* w = *pp; w->tm = tm; pp = &w->nx;','{ Op* w = *pp; pp = &w->nx; w->tm = tm; }','o = *pp; o->tm = tm; pp = &o->nx;']
R='s8 old = pri; if (fn_00ad0428(t, o, &pri, &cnt, &tm, buf)) { @C } @E'
Ws=[]
for c in ('while (*pp)','for (; *pp != 0; )'):
  for b in ('Op* o; while (likely((o = *pp) != 0) && unlikely((o->st & 0x200) != 0)) { @M } if (o == 0) break;','Op* o = *pp; while (likely(o != 0) && unlikely((o->st & 0x200) != 0)) { @M o = *pp; } if (o == 0) break;',
     'Op* o; for (;;) { o = *pp; if (unlikely(o == 0)) goto end; if (likely((o->st & 0x200) == 0)) break; @M }','again: Op* o = *pp; if (unlikely(o == 0)) break; if (unlikely((o->st & 0x200) != 0)) { @M goto again; }'):
    Ws.append(c+' { '+b+' '+R+' }'+(' end:;' if 'goto end' in b else ''))
o1['W']=Ws; o1['E']=NC
o1['C']=o1['C']+['s64 d = tm - (*pp)->dl; if (old != pri) { best = pp; bd = d; } else if (bd < d || best == hd) { best = pp; bd = d; }']
o1['H']=['Op** const hd = &t->q; Op** pp = hd;','Op** hd = &t->q; Op** pp = hd;']
o1['F']=[x.replace('&t->q','hd') for x in o1['F']]; o1['C']=[x.replace('&t->q','hd') for x in o1['C']]
def g2(c):
    s=h
    for k in ('Nt','A','I','H','W','M','C','E','F'): s=s.replace('@'+k,c[k])
    return s
if __name__=='__main__':
    desc(a,o1,g2,100)
