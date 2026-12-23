import y1; from y1 import *
o=dict(F['00b5d300']); F.clear()
E0='t->cur->f4 = fn_00b63da8(r->v19(b));'
V={'a':'const char* s = r->v19(b); t->cur->f4 = fn_00b63da8(s);','b':'t->cur->s4(r->v19(b));','c':'t->s4(r->v19(b));','d':'const char* s = r->v19(b); Nd* n = t->cur; n->f4 = fn_00b63da8(s);'}
for f in ('uw0v','us0v'):
  for k,v in V.items():
    A_('00b5d300',f+k,o[f].replace(E0,'{ %s }'%v).replace('u32 f12, f16;','u32 f12, f16; void s4(const char* s);').replace('Nd* cur; ','Nd* cur; void s4(const char* s); ').replace('u32 f(','x').replace('void f(','inline void Nd::s4(const char* s) { f4 = fn_00b63da8(s); } inline void Tt::s4(const char* s) { cur->f4 = fn_00b63da8(s); }\nvoid f('))
# 00b5fd84
VV={'a':'const char* s = r->v19(b); t->cur->%s = fn_00b63da8(s);','c':'t->%s(r->v19(b));'}
M='''void s4(const char* s) { cur->f4 = fn_00b63da8(s); } void s8(const char* s) { cur->f8 = fn_00b63da8(s); }'''
C0={'0':'Nd() : f0(0), f4(0), f8(0), f12(0), f16(0), next(0) {}','1':'Nd() { next = 0; f0 = 0; f4 = 0; f8 = 0; f12 = 0; f16 = 0; }','2':'void z() { next = 0; f0 = 0; f4 = 0; f8 = 0; f12 = 0; f16 = 0; }'}
AL='char* al(u32 n) { char* p = 0; u32 e = used + n; if (e < cap) { p = base + used; used = e; } return p; }'
def rd(f,fld,d): 
  return y1.lp(f,fld,d).replace('t->cur->%s = fn_00b63da8(r->v19(b));'%fld,'{ const char* s = r->v19(b); t->cur->%s = fn_00b63da8(s); }'%fld)
import itertools
D2=['u16 %s, %s, %s;'%p for p in itertools.permutations('kxb')]
for ck,c in C0.items():
 for ins in range(2):
  for f in 'ws':
   for xo in (0,1):
    al='Nd* n = (Nd*)t->al(24); n->z();' if ck=='2' else 'Nd* n = new (t->al(24)) Nd;'
    I=['if (t->hd->head == 0) t->hd->head = n; else t->cur->next = n; t->cur = n; t->hd->cnt++;','t->add(n);'][ins]
    a=rd(f,'f4',D2[1]); b=rd(f,'f8',D2[0] if 0 else 'u16 x, k, b;')
    if xo: a='rd4(t, r);'; b='rd8(t, r);'
    fx='struct Tt;\n'
    t=W+P4+R3+EX+H%('u32',c,M+AL+' void add(Nd* n) { if (hd->head == 0) hd->head = n; else cur->next = n; cur = n; hd->cnt++; }','u32')
    t=t.replace('extern "C" { u32 fn_00b63da8(const char*); }\n','').replace('struct Nd {','extern "C" { u32 fn_00b63da8(const char*); }\ninline void* operator new(unsigned int, void* p) throw() { return p; }\nstruct Nd {'.replace('unsigned int','unsigned int'))
    t+=nt('void','fn_00b5f340','Tt*, Rd*')
    if xo: t+='static inline void rd4(Tt* t, Rd* r) { %s }\nstatic inline void rd8(Tt* t, Rd* r) { %s }\n'%(rd(f,'f4','u16 k, b, x;'),rd(f,'f8','u16 x, k, b;'))
    A_('00b5fd84',ck+str(ins)+f+str(xo),t+'void f(Tt* t, Rd* r) { const char* s = r->st(); %s n->f0 = fn_00b63da8(s); %s r->en(); while (r->nx(0)) { switch (r->kd()) { case 13: { %s break; } case 14: { %s break; } case 15: fn_00b5f340(t, r); break; } } r->lv(); }\n// as ._Z1fP2TtP2Rd 00b5fd84\n'%(al,I,a,b))
if __name__=='__main__': main()
