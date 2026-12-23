from dt75 import *
from dt78 import vc,PH,HK
if __name__=='__main__':
  h0=R+X+B3+'struct Q { void* a; u16 b; };\nstruct Rr { char p[2]; u8 a, b, c, d; };\nstruct Tb { char p[728]; };\nstruct G { char p[288]; Tb t[1]; };\nextern G* G_t;\nextern "C" { int fn_00189ed4(void*); void* fn_0054bb50(); Q* fn_00189e78(u16); u8 fn_00563c90(void*, X*, u16); void fn_0055bdcc(X*, u8); void fn_005570c0(X*, u8, void*); Rr* fn_00238a30(void*, void*); }\n'
  for a,sg,B in (('00291a40','void* t, u8 k','fn_0055bdcc(&x, k); Rr* p = fn_00238a30(G_t, G_t->t + (u16)i); r = 1; if (p) { p->a = k; if (p->b > k) p->d = 3; else p->d = 4; }'),
                 ('00291bd0','void* t, u8 k, void* c','fn_005570c0(&x, k, c); r = 1; if (k > 1) { Rr* p = fn_00238a30(G_t, G_t->t + (u16)i); if (p) { p->d = 2; p->a = k; } }')):
   it=[]
   Bs=[B]
   if a=='00291a40': Bs+=[B.replace('p->b > k) p->d = 3; else p->d = 4','p->b <= k) p->d = 4; else p->d = 3'),B.replace('if (p->b > k) p->d = 3; else p->d = 4','p->d = p->b > k ? 3 : 4'),B.replace(' r = 1;','').replace('if (p) {','if (!p) r = 1; else {').replace('p->d = 3; else p->d = 4;','{ p->d = 3; r = 1; } else { p->d = 4; r = 1; }')]
   else: Bs+=[B.replace(' r = 1;','').replace('if (k > 1) {','if (k <= 1) r = 1; else {').replace('p->a = k; }','p->a = k; r = 1; } else r = 1;')]
   for bi,b in enumerate(Bs):
    for idt in ('int','u16'):
     for rt in ('int','u8'):
      for l,bb in nest([idt+' i = fn_00189ed4(t);',('?','(u16)i <= 39'),'Q* q = fn_00189e78(i); void* g = fn_0054bb50();',('?','g'),'X x; fn_00563c90(g, &x, q->b); '+rt+' r = 0; if (fn_0055b318(&x)) { '+b+' } return r;'],'return 0;'):
       it.append((f'{bi}{idt}{rt}{l}',h0+f'extern "C" int fn_{a}({sg}) {{ '+bb+' return 0; }\n'+A%(a,a)))
   r=sweep(a,it,3); show(a,r[0][2],40)
  a='002aac04'; it=[]
  for i,b in enumerate(('if (!(int)t->r.p) { W* w = new W; w->t = t; t->r = Res(fn_00bc47b0(*g_p, w)); } ','if (!(int)t->r.p) { W* w = new W; w->t = t; t->r = Res(fn_00bc47b0(g_p, w)); } ','if ((u32)t->r.p == 0) { W* w = new W(t); t->r = Res(fn_00bc47b0(g_p, w)); } ')):
   for j,c in enumerate(('stub_002a9d28(t, 2, 0); stub_002a9c60(t, 2, 0, 0); t->b = 0; t->c = 0; return 0;','stub_002a9d28(t, 2, 0); stub_002a9c60(t, 2, 0, 0); t->c = 0; t->b = 0; return 0;')):
    for nw in ('throw()',''):
     it.append((f'{i}{j}{nw}',R+'extern "C" { void* fn_00bc47a0(int); void* fn_00bc47b0(void*, void*); }\n'+lx('void','002a9d28','void*, int, int')+lx('void','002a9c60','void*, int, int, int')+'struct T;\nstruct W { int a, b; T* t; W() __asm__("stub_002aaba4"); W(T* q) { ini(); t = q; } void ini() __asm__("stub_002aaba4"); void* operator new(__SIZE_TYPE__ n) '+nw+' { return fn_00bc47a0(n); } };\n'+('W::W() { stub_any(); }\n' if i!=2 else 'void W::ini() { stub_any(); }\n').replace('W::','__attribute__((noinline)) W::',1).replace('void __attribute__((noinline)) W::','__attribute__((noinline)) void W::')+'extern void* g_p;\nstruct T { char p[1024]; u8 b; int c; char q[824]; Res r; };\nextern "C" int fn_002aac04(T* t) { '+b.replace('*g_p','*(void**)g_p')+c+' }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],40)
  a='0020d738'; it=[]
  PG='struct Pg { void** p; Pg(void** q) : p(0) { if (q) { p = q; fn_00032e9c(*p); } } ~Pg() { fn_00032f00(*p); } };\n'
  PG2='struct Pg { void** p; Pg(void** q) : p(q) { if (p) fn_00032e9c(*p); } ~Pg() { fn_00032f00(*p); } };\n'
  for pi,pg in enumerate((PG,PG2)):
   for i,b in enumerate(('int n = t->n; Vh* h = t->a; for (int i = 0; i != n; i++, h++) { if (fn_00be8a08(h) && (*h)->v->k == k) { fn_00bf2ab8(h); t->n--; fn_00bc2ee0(h, &t->a[i + 1], (t->n - i) * 4); return; } }','for (int i = 0, n = t->n; i != n; i++) { if (fn_00be8a08(&t->a[i]) && t->a[i]->v->k == k) { Vh* h = &t->a[i]; fn_00bf2ab8(h); t->n--; fn_00bc2ee0(h, &t->a[i + 1], (t->n - i) * 4); return; } }','for (int i = 0, n = t->n; i != n; i++) { if (fn_00be8a08(&t->a[i]) && t->a[i]->v->k == k) { fn_00bf2ab8(&t->a[i]); t->n--; fn_00bc2ee0(&t->a[i], &t->a[i + 1], (t->n - i) * 4); return; } }','int n = t->n; for (int i = 0; i != n; i++) { Vh* h = &t->a[i]; if (fn_00be8a08(h) && h->p->v->k == k) { fn_00bf2ab8(h); int m = --t->n; fn_00bc2ee0(h, h + 1, (m - i) * 4); return; } }')):
    for sc in ('{ Pg g(t->g); fn_002026f4(*g.p, k); }',):
     s=R+PH+pg+lx('void','0020b670','void*, void*')+'struct V1 { char p[12]; void* k; };\nstruct Vo { V1* v; };\nstruct Vh { Vo* p; Vo* operator->() { return p; } };\nextern "C" { void fn_002026f4(void*, void*); u8 fn_00be8a08(Vh*); void fn_00bf2ab8(Vh*); void fn_00bc2ee0(void*, void*, u32); }\nstruct T { char p[32]; void** g; char q[8]; Vh a[16]; int n; };\nextern "C" void fn_0020d738(T* t, void* k) { stub_0020b670(t, k); '+sc+b+' }\n'+A%(a,a)
     it.append((f'{pi}{i}',s)); it.append((f'{pi}{i}u',s.replace(') * 4)',') * 4u)').replace('t->a[i + 1]','t->a[i] + 1')))
  r=sweep(a,it,3); show(a,r[0][2],60)
  a='0020dddc'; it=[]
  PE='struct Pe0 { ~Pe0() {} };\nstruct Pg : Pe0 { void** p; ~Pg() { if (p) { fn_00032f00(*p); p = 0; } } };\nstruct Pf0 { void** p; ~Pf0() { if (p) { fn_00032f00(*p); p = 0; } } };\nstruct Pf : Pf0 {};\nstruct Ph2 : Pf0 { ~Ph2() {} };\nstruct Pe { void** p; ~Pe() { if (p) { fn_00032f00(*p); p = 0; } } };\n'
  for i,(arr) in enumerate(('Pe a[16];','Pf a[16];','Pg a[16];','Ph2 a[16];')):
   for thr in (0,1):
    for ha in ('P1','P1x'):
     f=lambda n:('__attribute__((noinline)) '+n+'::~'+n+'() { '+('stub_any();' if thr else '__asm__("");')+' }\n')
     s=R+PH+PE+lx('void','0020ba30','void*')+'struct stub_A { int x[3]; ~stub_A() __asm__("stub_00207ed4a"); };\nstruct stub_B { int x[3]; ~stub_B() __asm__("stub_00207ed4"); };\n'+f('stub_A')+f('stub_B')+'struct D { int v[2]; stub_A x; stub_B y; Pe g; char q[8]; '+arr+' int n; ~D(); };\nD::~D() { stub_0020ba30(this); }\n// as ._ZN1DD1Ev 0020dddc\n'
     it.append((f'{i}{thr}{ha}',s))
  r=sweep(a,it,3); show(a,r[0][2],60)
