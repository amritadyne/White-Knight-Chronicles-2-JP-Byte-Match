from dt75 import *
from dt78 import vc
if __name__=='__main__':
  a='00294cf8'; it=[]
  h=R+X+B3+lx('void*','002918d4','void*, int')+lx('void','00292da4','void*, void*, int, int, X*, int')+'struct Q { void* a; u16 b; };\nstruct T { u16 k; int a; char w[42]; u8 c; char z[6]; u8 d; };\nstruct G { char p[100]; void* q; };\nextern G* G_t;\nextern "C" { void* fn_0054bb50(); Q* fn_00189e78(u16); u8 fn_00563c90(void*, X*, u16); void fn_00310d80(void*); void fn_00310900(void*); }\nextern "C" void fn_00294cf8(T* t) { '
  y='void* y = G_t->q; if (y) { fn_00310d80(y); fn_00310900(y); }'
  for g in ([('?','g','t->a')],[('?','g'),('?','t->a')]):
   for x in ([('?','fn_0055b318(&x)')],):
    st=['void* g = fn_0054bb50();']+[tuple(t[0:1])+t[1:] for t in g]+['Q* q = fn_00189e78(t->k);',('?','q->a'),'void* r = stub_002918d4(q->a, 0);',('?','r'),'X x; fn_00563c90(g, &x, q->b);']+x+['stub_00292da4(t, r, 0, 0, &x, 1); t->c = 0; t->d |= 1;',y]
    for l,b in nest(st): it.append((f'{len(g)}{l}',h+b+' }\n'+A%(a,a)))
  r=sweep(a,it,4); show(a,r[0][2],50)
  a='003779e8'; it=[]
  h=R+X+'struct G1a { char p[268]; void* v; };\nstruct G1b { char p[8]; G1a* a; };\nstruct G1t { char p[108]; G1b* q; };\nextern G1t* G1;\nstruct G2t { void** p; };\nextern G2t* G2;\nextern "C" { void* fn_00039e24(void*); void** fn_002e58d4(void*, void*, int); void** fn_002e59c8(void*, void*); void* fn_003a1cb0(void*); int fn_00189f14(void*); void* fn_0054bb50(); u8 fn_00563c90(void*, X*, u16); int fn_00558894(X*); void fn_0003b008(void*, int); }\nextern "C" void fn_003779e8(void* h, int n, void** p) { '
  for i,q in enumerate(('void* w = *G2->p; void* t = G1->q->a->v; void** q; if (n > 0) q = fn_002e58d4(w, fn_00039e24(*p), 0); else q = fn_002e59c8(w, fn_003a1cb0(t));','void* t = G1->q->a->v; void* w; w = *G2->p; void** q = n > 0 ? fn_002e58d4(w, fn_00039e24(*p), 0) : fn_002e59c8(w, fn_003a1cb0(t));')):
   for idd in ('u16 id = fn_00189f14(*q);','int id = (u16)fn_00189f14(*q);','int id = fn_00189f14(*q);'):
    c='(u16)id'
    for l,b in nest([q,('?','q'),idd,('?',c),'X x;',('?','fn_00563c90(fn_0054bb50(), &x, id)'),'fn_0003b008(h, fn_00558894(&x)); return;'],'{ fn_0003b008(h, 0); return; }'):
     it.append((f'{i}{idd[:20]}{l}',h+b+(' fn_0003b008(h, 0);' if 'n' in l else '')+' }\n'+A%(a,a)))
     if l[-1]=='n': it.append((f'{i}{idd[:20]}{l}int',h.replace('extern "C" void fn_0037','extern "C" int fn_0037')+b.replace('return;','return 0;')+(' fn_0003b008(h, 0); return 0;' if 'n' in l else '')+' }\n'+A%(a,a)))
  r=sweep(a,it,4); show(a,r[0][2],50)
  a='00246d04'; it=[]
  for r1 in ('u8','bool','int','u32'):
   for r2 in ('u8','bool','int'):
    for ty in ('u8','bool'):
     for e in ('r = stub_002468d8(g, p, k, &x, a, b) & r;','r = (stub_002468d8(g, p, k, &x, a, b) & r) != 0;','u32 s = r; r = (stub_002468d8(g, p, k, &x, a, b) & s) != 0;','int s = (u8)r; r = (stub_002468d8(g, p, k, &x, a, b) & s) != 0;','r &= stub_002468d8(g, p, k, &x, a, b);'):
      it.append((f'{r1} {r2} {ty} {e[:20]}',R+X+lx('u8','0023a980','void*, u32, u32*, X*')+lx(r1,'0023f0b0','void*, void*, u32, X*, void*, float, int')+lx(r2,'002468d8','void*, void*, u32, X*, u8, u8')+'struct P { int a; u32 b; };\nextern void* G;\nextern "C" int fn_00246d04(P* p, u8 a, u8 b, void* c, float f) { if (!p) return 0; void* g = G; if (!g) return 0; u32 k = 0; X x; '+ty+' r = 0; if (stub_0023a980(g, p->b, &k, &x)) { r = stub_0023f0b0(g, p, k, &x, c, f, 1); '+e+' } return r; }\n'+A%(a,a)))
  r=sweep(a,it,2); show(a,r[0][2],50)
