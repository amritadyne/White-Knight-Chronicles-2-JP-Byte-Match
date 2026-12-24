from mk2 import c
from mab import *; F.clear()
from mam import main
import itertools as it
def cb(o,extra=''):
  return 'struct Cb { int x[2]; u32* p; void w(u32 a, u32 b) { %s p += 2; } void w3(u32 a, u32 b, u32 d) { %s p += 3; } %s }; struct X { int x[2]; char* q; Cb* cb() { return (Cb*)(q + 8); } };\n'%(('p[0] = a; p[1] = b;','p[0] = a; p[1] = b; p[2] = d;') if o==0 else ('p[1] = b; p[0] = a;','p[2] = d; p[1] = b; p[0] = a;') if o==1 else ('u32* q = p; q[0] = a; q[1] = b;','u32* q = p; q[0] = a; q[1] = b; q[2] = d;'))+(extra,) if False else 'struct Cb { int x[2]; u32* p; void w(u32 a, u32 b) { %s p += 2; } void w3(u32 a, u32 b, u32 d) { %s p += 3; } %s }; struct X { int x[2]; char* q; Cb* cb() { return (Cb*)(q + 8); } };\n'%((('p[0] = a; p[1] = b;','p[0] = a; p[1] = b; p[2] = d;') if o==0 else ('p[1] = b; p[0] = a;','p[2] = d; p[1] = b; p[0] = a;'))+(extra,))
U0='union Cl { struct { float r, g, b, a; }; float f[4]; };\n'
P=[]
for o in (0,1):
 for e in it.permutations(('G << 8','A << 24','R << 16','B')):
  ex=' | '.join(e)
  for l,m in zip('GARB',('k->g','k->a','k->r','k->b')): ex=ex.replace(l,c(m))
  P.append(cb(o)+U0+'void f(void* o, char* s, X* x) { Cl* k = (Cl*)(s + 16); x->cb()->w(0x41d90, %s); }'%ex)
C('00b4171c','PvPcP1X',*P)
C('00b41674','PvP1CP1X',*[cb(o)+'%s C { int x[4]; int v; };\nvoid f(void* o, C* c, X* x) { %s }'%(st.replace('int v; }','int v; }'),b) for o in (0,1) for st in ('struct',) for b in ('Cb* b = x->cb(); b->w(0x41d94, c->v); b->w(0x40100, 0);','x->cb()->w(0x41d94, c->v); x->cb()->w(0x40100, 0);')])
C('00b45cb4','P1TP2CbPi',*[]) ; F.pop('00b45cb4',None)
C('00b45b34','P1TP2CbPh',*[cb(o).split(' struct X')[0]+'\nstruct T { char x[48]; u16 s; }; %s\nvoid f(T* t, Cb* c, u8* h) { %s }'%(d,b) for o in (0,1) for d,b in (('','u16 v = *(u16*)h; if (t->s == v) return; t->s = v; c->w3(0x80308, h[0] | 512, h[1]);'),('union Hv { u16 v; u8 b[2]; };','Hv* k = (Hv*)h; if (t->s == k->v) return; t->s = k->v; c->w3(0x80308, k->b[0] | 512, k->b[1]);'))])
GL='struct S { int y; int v4; int v; int z; }; struct T { char x[336]; S s[4]; };\n'
P=[]
for o in (0,1):
 for e in it.permutations(('k->b[0]','k->b[1] << 8','k->b[2] << 16','k->b[3] << 12')):
  P.append(cb(o).split(' struct X')[0]+'\n'+GL+'union Hv { int v; u8 b[4]; };\nvoid f(T* t, Cb* c, u32 i, Hv* k) { if (t->s[i].v == k->v) return; t->s[i].v = k->v; c->w((i * 32 + 6664) & 0x1fff | 0x40000, %s); }'%(' | '.join(e)))
P+=[x.replace('(i * 32 + 6664) & 0x1fff | 0x40000','((i & 255) * 32 + 6664) | 0x40000') for x in P]
C('00b45e64','P1TP2CbjP2Hv',*P)
P=[]
for o in (0,1):
 for e in it.permutations(('(k->s | 0x2000)','k->b[2] << 16','k->b[3] << 24')):
  P.append(cb(o).split(' struct X')[0]+'\n'+GL+'union Hv { int v; u8 b[4]; u16 s; };\nvoid f(T* t, Cb* c, u32 i, Hv* k) { if (t->s[i].v4 == k->v) return; t->s[i].v4 = k->v; c->w(((i & 255) * 32 + 6676) | 0x40000, %s); }'%(' | '.join(e)))
C('00b45ed8','P1TP2CbjP2Hv',*P)
C('00b4112c','PvP2Cb',*[cb(o).split(' struct X')[0]+'\nvoid f(void* t, Cb* c) { c->w(0x41748, 2); c->w(0x41688, 0); c->w(0x41778, 2); c->w(0x416b8, 0); }' for o in (0,1)])
tb='extern u16 gt[][16] __asm__("lbl_011be370");\n'
if __name__=='__main__': main()
