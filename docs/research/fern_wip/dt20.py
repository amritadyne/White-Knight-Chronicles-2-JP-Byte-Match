from dt17 import *
if __name__=='__main__':
 # vector member
 VE=F('0018af00','void','void*')
 for i,vc in enumerate(('struct Vc { struct El { char p[160]; }; El* b; int n; int c; int d; void clear() { if (b) { El* e = b; int i = n; while (i != 0) { fn_0018af00(e); e++; i--; } } b = 0; n = 0; c = 0; d = 0; } ~Vc() { clear(); } };\n',
   'struct Vb { struct El { char p[160]; }; El* b; int n; int c; int d; ~Vb() { n = 0; b = 0; c = 0; d = 0; } };\nstruct Vc : Vb { ~Vc() { El* e = b; if (e) { int i = n; while (i != 0) { fn_0018af00(e); i--; e++; } } n = 0; c = 0; d = 0; b = 0; } };\n',
   'struct Vb { struct El { char p[160]; }; El* b; int n; int c; int d; ~Vb() { n = 0; b = 0; c = 0; d = 0; } };\nstruct Vc : Vb { ~Vc() { El* e = b; if (e) { for (int i = n; i != 0; e++) { fn_0018af00(e); i--; } } n = 0; c = 0; d = 0; b = 0; } };\n')):
  D('00beb3e4',R+BS('00085244','char q[36]; ')+VE+vc+'struct M : Bs { virtual ~M() {} };\nstruct D : M { Vc v; virtual ~D(); };\nD::~D() {}\n',D0)
 D('0068ec40',R+F('0068e848','void','void*')+'struct D0_ { virtual ~D0_(); char q[144]; int a; Ref<2> r; D0_() { a = 0; } };\nstruct D { virtual ~D(); char q[144]; int a; Ref<2> r; D(); };\nD::D() { a = 0; fn_0068e848(this); }\n','._ZN1DC1Ev')
 D('0068ec40',R+F('0068e848','void','void*')+'struct M_ { int a; M_() : a(0) {} };\nstruct D { virtual ~D(); char q[144]; M_ a; Ref<2> r; D(); };\nD::D() { fn_0068e848(this); }\n','._ZN1DC1Ev')
 D('0068ec40',R+F('0068e848','void','void*')+'extern int V_t[];\nstruct D { int* v; char q[144]; int a; Ref<2> r; };\nextern "C" void fn_0068ec40(D* t) { t->v = V_t; }\n','.fn_0068ec40')
 for b in ('Res& r = t->r; if (r.p) r = Res();','if (t->r.p != 0) { t->r = Res(); }'):
  for pre in ('int m = -1; t->h = m; t->a = m; t->b = m;','t->h = -1; t->a = -1; t->b = -1;'):
   D('006a5f9c',R+F('00035cc0','void','u32')+F('000c0304','void','void*')+'struct T { char p[272]; int st; char q[12]; int h; int z[2]; int a, b; char w[500]; Res r; };\nextern "C" void fn_006a5f9c(T* t) { if (t->h != -1) { fn_00035cc0(t->h); '+pre+' } fn_000c0304(t); '+b+' t->st = 0; }\n','.fn_006a5f9c')
 for e in ('Ref<1>& r = t->r; r = o; RefItem* e = r.p->e;',):
  D('000c617c',R+'extern "C" u32 fn_00bc47f0(void*, int);\nstruct T { u8 a; char p[11]; Ref<1> r; u32 h; };\nextern "C" void fn_000c617c(T* t, const Ref<1>& o) { '+e+' t->h = fn_00bc47f0((char*)*(int*)e->a.p + e->k, 0); t->a = 0; }\n','.fn_000c617c')
 for w in ('t->b = 0; t->a = 0;','t->a = 0; t->b = 0;'):
  D('004cffc0',R+F('00035ad4','void','u32')+F('004cf620','void','void*, int')+F('004cf5bc','void','void*, int')+'struct T { char p[60]; Ref<2> r; int x; int h; u8 a, b; };\nextern "C" void fn_004cffc0(T* t) { if (t->h != -1) { fn_00035ad4(t->h); t->h = -1; } t->r.free(); '+w+' int z = 0; fn_004cf620(t, z); return fn_004cf5bc(t, z); }\n','.fn_004cffc0')
 D('00c1b6f4',R+'struct Bs { virtual ~Bs() {} };\nstruct M : Bs { int a; Ref<2> r[4]; ~M() {} };\nstruct D : M { virtual ~D(); };\nD::~D() {}\n',D1)
 D('00c1b6f4',R+'struct Bs { virtual ~Bs() {} };\nstruct RA : RefBase { Ref<2> r[4]; };\nstruct D : Bs { int a; RA r; virtual ~D(); };\nD::~D() {}\n',D1)
 D('004c6bc8',R+'extern "C" { void fn_00bc49d0(Res*, void*, int); void fn_004c84a4(void*, void*, Res*); }\nstruct V { virtual void a(); virtual void b(); virtual void c(); virtual void d(); virtual void e(); virtual void f(void*); };\nstruct E1 { int a; V* v; int b[3]; };\nstruct T { char p[20]; E1* e; };\nstruct G1 { char p[12]; void* m; };\nextern G1* G_a;\nextern "C" void fn_004c6bc8(T* t, void* s, int i) { V* v = t->e[i].v; if (v) v->f(s); else { G1* g = G_a; Res r; fn_00bc49d0(&r, s, 0); fn_004c84a4(g->m, s, &r); } }\n','.fn_004c6bc8')
