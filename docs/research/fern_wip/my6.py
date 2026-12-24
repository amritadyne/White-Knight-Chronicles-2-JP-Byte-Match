import sys
import my5; from my5 import *
F.clear()
IN0='static inline void* cp(Bf* b, const u32* s) { u32* a = (u32*)fn_00b32654(b, 16); a[0] = s[0]; a[1] = s[1]; a[2] = s[2]; a[3] = s[3]; return a; }'
from hc import hc
b='static inline void vc(void* r, const void* m) { vf* d = (vf*)r; const vf* s = (const vf*)m; for (int i = 0; i < 3; i++) *d++ = *s++; }\n'
G='if (!c->b->fit(16)) c->grow(); Bf* b = c->b; u32 o = b->cur; b->last = o; char* z = b->base; b->set = true; b->cur = o + 16; M3* r = (M3*)fn_00b32654(c->b, 48); vc(r, m); Pk* p = (Pk*)(z + o); @@ Bf* q = c->b; q->set = false; q->cur = q->last + 16;'
st=['p->n = 0;','p->u.s.c = 0;','p->u.s.d = 48;','p->u.s.e = VV;','p->u.s.g = (u32)r;','p->t = 22;']
w=sys.argv[1:]
if 'a' in w: hc('00b05574','._Z1fP1CPK2M3j',H5+b+'void f(C* c, const M3* m, u32 v) { '+G+' }',[x.replace('VV','v') for x in st],8)
if 'b' in w: hc('00b066c4','._Z1fP1CPK2M3',H5+b+'void f(C* c, const M3* m) { '+G+' }',[x.replace('VV','0') for x in st],8)
if 'c' in w:
  h='struct M4 { vf a, b, c, d; };\nstatic inline void tr(M4* r, const M4* m) { %s %s }\n'
  s=open('/tmp/claude-0/s/551377546439/scratchpad/my4_85.txt').read()
  hc('00b034f0','._Z1fP1CPK2M4',s,[x.replace('VV','0') for x in st],8)
if 'd' in w:
  hc('00b027c4','._Z1fP1CjPKj',SA+HV+IN0+'\nvoid f(C* c, u32 i, const u32* v) { void* d = cp(c->b, v); Pk* p = (Pk*)fn_00c62684(c, 32); @@ '+END%32+' }',['((vf*)p)[1] = *(vf*)d;','p->u.s.c = 0;','p->u.s.d = 0;','p->n = 16;','p->u.i.e = i + 9;','p->t = 25;'],8)
