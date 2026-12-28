import bat
H='#include "wkc2.h"\nstruct Q; struct M { void i() __asm__("a1"); void s(const Q&) __asm__("a2"); void t(const Q&,const Q&) __asm__("a4"); }; void h(const Q*) __asm__("a3"); void hv(const void*) __asm__("a3");\n'
B={'ref':'void f(M* m,const Q& q){m->i(); m->s(q);}','ptr':'void f(M* m,const Q* q){m->i(); m->s(*q);}','inl':'static inline void g(M*m,const Q&q){m->s(q);} void f(M* m,const Q& q){m->i(); g(m,q);}','h':'void f(M* m,const Q* q){m->i(); h(q);}','hv':'void f(M* m,const Q* q){m->i(); hv(q);}','u32':'void f(M* m,u32 q){m->i(); h((const Q*)q);}','two':'void f(M* m,const Q* q){m->i(); h(q); h(q);}','two2':'void f(M* m,const Q* q){m->i(); h(q); hv(q);}','cp':'void f(M* m,const Q* q){const Q* r=q; m->i(); h(r); h(q);}','inl2':'static inline void g(M*m,const Q&q){m->s(q); m->s(q);} void f(M* m,const Q& q){m->i(); g(m,q);}'}
import inspect,subprocess,os
for k,v in B.items():
    open('/tmp/claude-0/t1.cpp','w').write(H+v)
    subprocess.run(['tools/ppu-gcc/bin/ppu-lv2-g++','-O3','-fno-strict-aliasing','-fno-exceptions','-Iinclude','-S','-o','/tmp/claude-0/t1.s','/tmp/claude-0/t1.cpp'],stderr=2)
    print(k,' ; '.join(l.strip().replace('\t',' ') for l in open('/tmp/claude-0/t1.s') if l.startswith('\t') and any(l[1:].startswith(x) for x in('mr ','rldicl','clrldi','bl '))))
