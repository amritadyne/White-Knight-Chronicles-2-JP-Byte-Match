import qj1
from qj1 import *
qj1.h=qj1.h.replace('struct T_tw : T {};','''struct T_tw : T {}; struct Op_t3 : Op {};
static inline void q6(Op** p, void* v, Op* w) { if (likely(v != 0)) { w->nx = *p; *p = (Op*)v; } }
static inline void q7(Op** p, u32 v, Op* w) { if (likely(v != 0)) { w->nx = *p; *p = (Op*)v; } }
static inline void q8(Op** p, Op_t3* v, Op* w) { if (likely(v != 0)) { w->nx = *p; *p = v; } }
static inline void q9(Op** p, void* v) { if (likely(v != 0)) { ((Op*)v)->nx = *p; *p = (Op*)v; } }
static inline void qa(Op** p, Op_t3* v) { if (likely(v != 0)) { ((Op*)v)->nx = *p; *p = v; } }
''',1)
Hs=[x%y for y in ('t2->act','t->act') for x in ('q6(&%s, o2, o);','q6(&%s, o, o);','q7(&%s, (u32)o2, o);','q7(&%s, (u32)o, o);','q8(&%s, (Op_t3*)o2, o);','q8(&%s, (Op_t3*)o, o);','q8(&%s, o3, o);','q9(&%s, o2);','qa(&%s, o3);','q6(&%s, o3, o);')]
O=[]
for c in cs+['u8 c = (@2->fl >> 9) & 1;','bool c = gc(o3);']:
  for z in zs+['int z = isf(&@3->r.ty) && @4->a128 == 0;','u32 z = isz(@3);','u8 z = isz(@3);']:
    for H in Hs:
      for p in ([z,J,H,c],[c,z,J,H],[z,c,J,H],[c,z,H,J],[z,J,c,H],[z,H,J,c]): O.append(' '.join(p))
o1['O']=O; o1['TW']=['Op_tw* o2 = (Op_tw*)o; T_tw* t2 = (T_tw*)t; Op_t3* o3 = (Op_t3*)o;','Op_tw* o2 = (Op_tw*)o; T_tw* t2 = (T_tw*)t; Op_t3* o3 = (Op_t3*)o2;']
o1['I']+=['Rs_tw* r = (Rs_tw*)&@9->r; e->ty = &@9->r; r->er = 0x80010701;','e->ty = &@9->r; Rs* r = (Rs*)(Rs_tw*)&@9->r; r->er = 0x80010701;','Rs* r = &@9->r; e->ty = r; ((Rs_tw*)r)->er = 0x80010701;']
qj1.h=qj1.h.replace('struct T_tw : T {};','struct T_tw : T {}; struct Rs_tw : Rs {};',1)
if __name__=='__main__': desc(a,o1,g,105)
