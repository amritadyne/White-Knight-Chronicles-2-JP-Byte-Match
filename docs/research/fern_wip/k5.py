from k3 import *
# TLS free list
fs=[]
T='struct TM { u32 z[9]; int max; u32 y[2]; void* head; int n; };\nextern __thread TM* tls;\nextern "C" void fn_00bc3a90(TM* t, int k, void* p, u32 n);\n'
T2=T.replace('u32 y[2]; void* head; int n;','u32 y[2]; struct FL { void* head; int n; void put(void* p) { *(void**)p = head; head = p; ++n; } } f;')
B='struct B { virtual void k(); virtual ~B() { } u32 z[7]; };\nstruct M : B { };\nstruct Y : M { virtual ~Y() { } };\n'
B1='struct Y { virtual void k(); virtual ~Y() { } u32 z[7]; };\n'
for b,x in itertools.product((B1,B),range(3)):
    d=['TM* t = tls; if (t->n < t->max) { *(void**)o = t->head; t->head = o; ++t->n; } else fn_00bc3a90(t, 1, o, 32);','TM* t = tls; if (t->n >= t->max) { fn_00bc3a90(t, 1, o, 32); } else { *(void**)o = t->head; t->head = o; ++t->n; }','TM* t = tls; if (t->f.n >= t->max) fn_00bc3a90(t, 1, o, 32); else t->f.put(o);'][x]
    fs.append((T2 if x==2 else T)+b+'extern "C" void @(Y* o) { o->Y::~Y(); %s }\n'%d)
    fs.append((T2 if x==2 else T)+'struct MB { static void rel(void* o) { %s } void operator delete(void* p) { rel(p); } };\n'%d+b.replace('struct B {','struct B : MB {').replace('struct Y {','struct Y : MB {')+'extern "C" void @(Y* o) { o->Y::~Y(); Y::operator delete(o); }\n')
for a in ('00bdc7c0','00bdc850'): r=G(a,fs,D=34); print(r[3][-200:])
# string pair vector free
fs=[]
C='extern "C" void fn_00c2ee04(void*) throw();\nvoid operator delete(void* p) throw() __asm__("fn_01056574");\nstruct Sx { char z[16]; ~Sx() { fn_00c2ee04(this); } };\n'
for e,l in itertools.product(('struct E { u32 k[3]; Sx s; };\n','struct E { u32 k[3]; char z[16]; ~E() throw() { fn_00c2ee04(z); } };\n'),('for (E* i = p; i != e; ++i) i->~E();','E* i = p; while (i != e) { i->~E(); ++i; }','for (E* i = p, *z = e; i != z; ++i) des(i);')):
    fs.append(C+e+'inline void des(E* p) { p->~E(); }\nstruct V { u32 al; E *f, *l, *m; void d(E* p, E* e) { %s } void tidy() { if (f != 0) { d(f, l); ::operator delete(f); } f = 0; l = 0; m = 0; } };\nextern "C" void @(V* v) { v->tidy(); }\n'%l)
r=G('00c2f8d8',fs,D=30)
