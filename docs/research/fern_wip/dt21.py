from dt17 import *
import itertools
if __name__=='__main__':
 VE=F('0018af00','void','void*')
 vb='struct Vb { struct El { char p[160]; }; El* b; int n; int c; int d; ~Vb() { %s } };\n'
 lp='El* e = b; if (e) { int i = n; while (i != 0) { fn_0018af00(e); i--; e++; } } n = 0; c = 0; d = 0; b = 0;'
 for i,vc in enumerate((vb%'n = 0; b = 0; c = 0; d = 0;'+'struct Vm : Vb {};\nstruct Vc : Vm { ~Vc() { '+lp+' } };\n',
   vb%'n = 0; b = 0; c = 0; d = 0;'+'struct Vc { Vb v; typedef Vb::El El; ~Vc() { '+lp.replace('= b','= v.b').replace('= n;','= v.n;').replace(' n = 0; c = 0; d = 0; b',' v.n = 0; v.c = 0; v.d = 0; v.b')+' } };\n',
   vb%'n = 0; b = 0; c = 0; d = 0;'+'struct Vm : Vb { ~Vm() {} };\nstruct Vc : Vm { ~Vc() { '+lp+' } };\n')):
  D('00beb3e4',R+BS('00085244','char q[36]; ')+VE+vc+'struct M : Bs { virtual ~M() {} };\nstruct D : M { Vc v; virtual ~D(); };\nD::~D() {}\n',D0)
 for p in itertools.permutations(('t->h = -1;','t->a = -1;','t->b = -1;')):
   D('006a5f9c',R+F('00035cc0','void','u32')+F('000c0304','void','void*')+'struct T { char p[272]; int st; char q[12]; int h; int z[2]; int a, b; char w[500]; Res r; };\nextern "C" void fn_006a5f9c(T* t) { if (t->h != -1) { fn_00035cc0(t->h); '+' '.join(p)+' } fn_000c0304(t); Res& r = t->r; if (r.p) r = Res(); t->st = 0; }\n','.fn_006a5f9c')
 D('004cffc0',R+F('00035ad4','void','u32')+F('004cf620','void','void*, int')+'extern "C" __attribute__((noinline)) void stub_004cf5bc(void*, int) { stub_any(); }\nstruct T { char p[60]; Ref<2> r; int x; int h; u8 a, b; };\nextern "C" void fn_004cffc0(T* t) { if (t->h != -1) { fn_00035ad4(t->h); t->h = -1; } t->r.free(); t->a = 0; t->b = 0; fn_004cf620(t, 0); stub_004cf5bc(t, 0); }\n','.fn_004cffc0')
 D('00c1b6f4',R+'struct Bs { virtual ~Bs() {} };\nstruct M : Bs { };\nstruct D : M { int a; Ref<2> r[4]; virtual ~D(); };\nD::~D() {}\n',D1)
 for g in ('G1* g = G_a; ','void* m = G_a->m; ',''):
  for e in ('fn_004c84a4(%s, s, &r);',):
   gg='g->m' if 'g =' in g else 'm' if g else 'G_a->m'
   D('004c6bc8',R+'extern "C" { void fn_00bc49d0(Res*, void*, int); void fn_004c84a4(u32, void*, Res*); }\nstruct V { virtual void a(); virtual void b(); virtual void c(); virtual void d(); virtual void e(); virtual void f(void*); };\nstruct E1 { int a; V* v; int b[3]; };\nstruct T { char p[20]; E1* e; };\nstruct G1 { char p[12]; u32 m; };\nextern G1* G_a;\nextern "C" void fn_004c6bc8(T* t, void* s, int i) { V* v = t->e[i].v; if (v) { v->f(s); return; } '+g.replace('void*','u32')+'Res r; fn_00bc49d0(&r, s, 0); '+e%gg+' }\n','.fn_004c6bc8')
 D('000c617c',R+'extern "C" u32 fn_00bc47f0(void*, int);\nstruct T { u8 a; char p[11]; Ref<1> r; u32 h; };\nextern "C" void fn_000c617c(T* t, const Ref<1>& o) { Ref<1>& r = t->r; r = o; RefItem* e = r.p->e; t->h = fn_00bc47f0((char*)*(int*)e->a.p + e->k, 0); t->a = 0; }\n','.fn_000c617c')
