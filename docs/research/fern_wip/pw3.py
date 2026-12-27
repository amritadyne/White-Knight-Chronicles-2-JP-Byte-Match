import pw2
from pw2 import *
o1['P']=[o1['P'][4]]+o1['P'][:4]+o1['P'][5:12]
o1['D']=['o->at.set(at)','o->at.sr(*at)','{ At& q = o->at; q = *at; }']
o1['X']=['u32 c = ld(p); while (v > c) { if (cas(p, c, v)) break; c = ld(p); }','u32 c = ld(p); while (v > c && !cas(p, c, v)) c = ld(p);','for (;;) { u32 c = ld(p); if (v <= c) return; if (cas(p, c, v)) return; }','u32 c; do { c = ld(p); if (v <= c) return; } while (!cas(p, c, v));','for (u32 c = ld(p); v > c; c = ld(p)) { if (cas(p, c, v)) return; }','u32 c; while (v > (c = ld(p))) if (cas(p, c, v)) return;','u32 c = ld(p); if (v > c) do { if (cas(p, c, v)) return; c = ld(p); } while (v > c);']
o1['O']=[]
for q in ('Op* o; if (unlikely(pr) || (o = pop(&t->fr)) == 0) { @N }','Op* o = 0; if (!unlikely(pr)) o = pop(&t->fr); if (o == 0) { @N }','Op* o = 0; if (likely(!pr)) o = pop(&t->fr); if (!o) { @N }','Op* o; if (unlikely(pr)) { al: @N } else { o = pop(&t->fr); if (o == 0) goto al; }','Op* o = unlikely(pr) ? 0 : pop(&t->fr); if (o == 0) { @N }'):
  for n in ('void* q = AL; if (unlikely(q == 0)) return 0; o = new (q) Op(1); pr = true;','o = (Op*)AL; if (unlikely(o == 0)) return 0; pr = true; fn_00aca484(o, o + 1);','o = (Op*)AL; if (unlikely(o == 0)) return 0; fn_00aca484(o, o + 1); pr = true;','void* q = AL; o = likely(q != 0) ? new (q) Op(1) : 0; if (unlikely(o == 0)) return 0; pr = true;'):
    o1['O'].append(q.replace('@N',n).replace('AL',AL))
if __name__=='__main__': desc(a,o1,g2,108)
