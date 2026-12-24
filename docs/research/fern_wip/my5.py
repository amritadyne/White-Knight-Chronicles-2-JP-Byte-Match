import my4; from my4 import *
F.clear()
from mam import main
import itertools as it
LP=['for (int i = 0; i < 3; i++) d[i] = s[i];','for (u32 i = 0; i < 3; i++) d[i] = s[i];','for (int i = 0; i < 3; i++) *d++ = *s++;','int i = 3; do { *d++ = *s++; } while (--i);','for (int i = 3; i > 0; i--) *d++ = *s++;','for (u32 i = 3; i != 0; i--) *d++ = *s++;','const vf* e = s + 3; while (s != e) *d++ = *s++;','for (int i = 0; i < 3; i++) { *d = *s; d++; s++; }','*d++ = *s++; for (int i = 0; i < 2; i++) d[i] = s[i];','for (int i = 0; i < 3; ++i, ++d, ++s) *d = *s;']
P=[];Q=[]
H5=SA+HN2.replace('typedef vector float vf;','')+EX+VF+'struct M3 { vf a, b, c; };\n'
for lp in LP:
 for gt in ('if (!c->b->fit(16)) c->grow(); Pk* p = (Pk*)c->b->get(16);','if (!c->b->fit(16)) c->grow(); Bf* b = c->b; u32 o = b->cur; b->last = o; char* z = b->base; b->set = true; b->cur = o + 16;'):
  b='static inline void vc(void* r, const void* m) { vf* d = (vf*)r; const vf* s = (const vf*)m; %s }\n'%lp
  g='%s M3* r = (M3*)fn_00b32654(c->b, 48); vc(r, m); %s p->t = 22; p->n = 0; p->u.s.c = 0; p->u.s.d = 48; p->u.s.e = VV; p->u.s.g = (u32)r; Bf* q = c->b; q->set = false; q->cur = q->last + 16;'%(gt,'' if 'Pk*' in gt else 'Pk* p = (Pk*)(z + o);')
  P.append(H5+b+'void f(C* c, const M3* m, u32 v) { %s }'%g.replace('VV','v')); Q.append(H5+b+'void f(C* c, const M3* m) { %s }'%g.replace('VV','0'))
C('00b05574','P1CPK2M3j',*P); C('00b066c4','P1CPK2M3',*Q)
if __name__=='__main__': main()
