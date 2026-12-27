import pw1,pm6
from pw1 import *
Hx=pm6.Hx.split('\n',1)[1]
h=pw1.h.replace('static inline u32 fadd(',Hx+'static inline u32 fadd(',1)
i=h.index('bool pr = false; if (at) {'); j=h.index('@O')
h=h[:i]+'@S\n'+h[j:]
h=h.replace('if (at) o->at = *at;','if (at) @D;').replace('add(&t->n, 1); mxs(&t->mx, ld(&t->n));','@A')
h=h.replace('u64 d; u64 e; };','u64 d; u64 e; void set(const At* a) { *this = *a; } void sr(const At& a) { *this = a; } At& eq(const At* a) { dl = a->dl; b = a->b; c = a->c; fl = a->fl; d = a->d; e = a->e; return *this; } };')
o1['G']=['G2 g __asm__("lbl_0153d244");']
ck='if (unlikely((fl & 0xffffc700) != 0)) fn_00adea8c(MSG, (int)fl, 14591);'
o1['S']=['%s pr = %s; if (at) { u32 fl = at->fl; %s %s }'%(t,z,x,y) for t,z in (('bool','false'),('u8','0'),('int','0'),('u32','0')) for x,y in ((ck,'pr = (fl & 0x800) != 0;'),('pr = (fl & 0x800) != 0;',ck),('pr = (fl >> 11) & 1;',ck))]
o1['D']=['o->at.set(at)','o->at.sr(*at)','o->at.eq(at)','{ At& q = o->at; q = *at; }','o->at = *at']
o1['A']=['volatile u32* q = &t->n; add(q, 1); mxs(&t->mx, ld(q));','add(&t->n, 1); mxs(&t->mx, ld(&t->n));','volatile u32& q = t->n; add(&q, 1); mxs(&t->mx, ld(&q));','mxs(&t->mx, inc(&t->n));']
h=h.replace('static inline Op* pop','static inline u32 inc(volatile u32* p) { add(p, 1); return ld(p); }\nstatic inline Op* pop')
P=[]
for c in ('!q3(p, o, o->nx)','q2(p, o, o->nx) != o','q1(p, o, o->nx) != o','q5(p, o, o->nx) != o'):
  for l in ('lp(p)','(Op*)ld((volatile u32*)p)'):
    P+=['Op* o; do { o = %s; if (o == 0) return 0; } while (unlikely(%s)); o->nx = 0; return o;'%(l,c),'Op* o; do { o = %s; if (o == 0) break; } while (unlikely(%s)); if (o) o->nx = 0; return o;'%(l,c),'for (;;) { Op* o = %s; if (o == 0) return 0; if (unlikely(%s)) continue; o->nx = 0; return o; }'%(l,c),'Op* o; while ((o = %s) != 0) { if (unlikely(%s)) continue; o->nx = 0; break; } return o;'%(l,c)]
o1['P']=P; o1['O']=o1['O'][2:]+o1['O'][:2]
def g2(c):
    s=h
    for k in 'SDAKGPXBOQ': s=s.replace('@'+k,c[k])
    return s.replace('MSG','"Invalid fios::opattr_t.opflags: 0x%08X     Valid mask: 0x%08X\\n"')
if __name__=='__main__': desc(a,o1,g2,100)
