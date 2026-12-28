from k3 import *
print('-----'); fs=[]
C='extern "C" void fn_00c2ee04(void*)%s;\nvoid operator delete(void* p) throw() __asm__("fn_01056574");\nstruct Sx { char z[16]; ~Sx() { fn_00c2ee04(this); } };\nstruct E { u32 k[3]; Sx s; };\n'
IT=['struct It { union { u32 u; E* p; }; It(E* q) { p = q; } };\n','struct It { union { E* p; u32 u; }; It(E* q) : p(q) { } };\n','struct It { E* p; It(E* q) : p(q) { } };\n','typedef E* It;\n']
L=[('It','It'),('It','E*'),('E*','It')]
B=['for (; P(p) != P(e); ++P(p)) P(p)->~E();','E* i = P(p); E* z = P(e); for (; i != z; ++i) i->~E();','for (E* i = P(p); i != P(e); ++i) i->~E();','d2(P(p), P(e));','E* z = P(e); for (E* i = P(p); i != z; ++i) d1(i);']
for t,it,(x,y),b,td in itertools.product(('',' throw()'),IT,L,B,('if (f != 0) { d(f, l); ::operator delete(f); } f = 0; l = 0; m = 0;','E* q = f; if (q != 0) { d(q, l); ::operator delete(f); } f = 0; l = 0; m = 0;','if (f != 0) { d(f, l); ::operator delete(f); } m = 0; f = 0; l = 0;')):
    fs.append(C%t+it+'inline E*& P(E*& p) { return p; }\n'+('inline E*& P(It& p) { return p.p; }\n' if 'struct' in it else '')+'struct V { u32 al; E *f, *l, *m; static void d1(E* q) { q->~E(); } static void d2(E* p, E* e) { for (; p != e; ++p) p->~E(); } static void d(%s p, %s e) { %s } void tidy() { %s } };\nextern "C" void @(V* v) { v->tidy(); }\n'%(x,y,b,td))
r=G('00c2f8d8',fs,D=30); print(r[3][-700:])
