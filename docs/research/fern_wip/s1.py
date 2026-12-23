import r9; from r9 import *
b=dict(F['00b149d8'])['base']; F.clear()
i=b.index('u16 a, b; u32'); j=b.index(' }\n// as'); bd=b[i:j]
R='r->v16(&%s, %d);'
h2='static inline bool h2(Rd* r, u16* a, u16* b, u32* c) { %s return true; }\n'%(R%('a',2)+R%('b',2)+R%('c',4)).replace('&','')
def add(k,t): F.setdefault('00b149d8',[]).append((k,t))
def pre(t,h): return t.replace('void f(',h+'void f(')
add('a',b.replace('r->v16(&d, 4);','u32 n = 0; r->v16(&n, 4); d = n;'))
add('b',pre(b,'struct Hd { u16 a, b; u32 c; void rd(Rd* r) { r->v16(&a, 2); r->v16(&b, 2); r->v16(&c, 4); } };\n').replace(bd,'Hd h; h.rd(r); u32 d; r->v16(&d, 4); if (d) o->a.push(E3(h.a, h.c, d));'))
add('c',b.replace('virtual void v16(void*, int);','virtual int v16(void*, int);'))
add('d',b.replace('virtual void v16(void*, int);','virtual bool v16(void*, int);'))
add('e',b.replace('virtual void v16(void*, int);','virtual void v16(void*, int, int = 0);') )
add('f',b.replace('void f(void*, Rd* r, T* o)','void f(void*, void* q, T* o)').replace(bd,'Rd* r = (Rd*)q; '+bd))
add('g',b.replace(bd,'{ '+bd.replace('if (d)','} if (d)') if 0 else bd.replace('u16 a, b; u32 c, d;','u16 a; r->v16(&a, 2); u16 b; r->v16(&b, 2); u32 c; r->v16(&c, 4); u32 d; r->v16(&d, 4); if (d) o->a.push(E3(a, c, d));').split(' r->v16(&a, 2); r->v16(&b, 2); r->v16(&c')[0]))
add('h',b.replace('struct T { char x[52];','struct Bq { char x[52]; }; struct T : Bq {'))
add('i',b.replace('if (d) o->a.push(E3(a, c, d));','if (d) { Ar<E3>& w = o->a; w.push(E3(a, c, d)); }'))
add('j',b.replace('if (d) o->a.push(E3(a, c, d));','u32 z = d; if (z) o->a.push(E3(a, c, z));'))
add('k',b.replace('struct Rd {','struct __attribute__((may_alias)) Rd {'))
add('l',b.replace(bd,'for (;;) { '+bd+' break; }'))
add('m',b.replace('void f(','int f(').replace(bd,bd+' return 0;'))
add('n',b.replace('u16 a, b; u32 c, d;','u16 a; u16 b; u32 c; union { u32 d; float df; };'))
for k,pr in (('o','static'),('p','inline')):
  pass
add('q',b.replace('struct Rd { ','struct Ra { virtual void q0(); }; struct Rd { ') )
add('r',b.replace('void f(void*, Rd* r, T* o)','struct Zz { int q; void m(Rd* r, T* o); };\nvoid Zz::m(Rd* r, T* o)').replace('._Z1fPvP2RdP1T','._ZN2Zz1mEP2RdP1T'))
if __name__=='__main__': main()
