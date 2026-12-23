import s5; from s5 import *
b=dict(sv['00b1c7b4'])['0']; a15=dict(F['00b15a14'])['0020']; F.clear()
def add(k,t,x='00b1c7b4'): F.setdefault(x,[]).append((k,t))
add('a',b.replace('void fn_00b239f8(void*);','int fn_00b239f8(void*);'))
add('b',b.replace('virtual void v16(void*, int);','virtual int v16(void*, int);'))
add('c',b.replace('return o; }','return o; }').replace('o->f36 = fn_00b2e154() - t0;','{ stub_G& g = *o; g.f36 = fn_00b2e154() - t0; }'))
add('d',b.replace('u32 t0 = fn_00b2e154(); ','Tk t0; ').replace('fn_00b2e154() - t0;','t0.el();').replace('stub_G* f(','struct Tk { u32 s; Tk() : s(fn_00b2e154()) {} u32 el() const { return fn_00b2e154() - s; } };\nstub_G* f('))
add('e',b.replace('fn_00b2e154() - t0;','(int)(fn_00b2e154() - t0);').replace('u32 f36;','int f36;'))
add('f',b.replace('o->f36 = fn_00b2e154() - t0;','o->f36 = -t0 + fn_00b2e154();'))
add('g',b.replace('o->f36 = fn_00b2e154() - t0;','o->f36 = fn_00b2e154(); o->f36 -= t0;'))
add('h',b.replace('fn_00b239f8(o);','if (o) fn_00b239f8(o);'))
add('i',b.replace('char y[12]; u32 f36; char w[16]','char y[8]; struct { u32 z; u32 f36; } q; char w[16]').replace('o->f36','o->q.f36'))
add('j',b.replace('fn_00b239f8(o);','o->fin();').replace('stub_G(); ','stub_G(); void fin() { fn_00b239f8(this); } ',1))
add('k',b.replace('while (r->nx(0))','for (bool g = r->nx(0); g; g = r->nx(0))'))
add('l',b.replace('while (r->nx(0)) { switch (r->kd()) { case 22','for (bool g = r->nx(0); g; g = r->nx(0)) { switch (r->kd()) { case 22'))
add('m',b.replace('while (r->nx(0)) { switch (r->kd()) { case 21','for (bool g = r->nx(0); g; g = r->nx(0)) { switch (r->kd()) { case 21'))
t=b
for m in ('v; r->v16(&v, 4); o->f16 = v;','v; r->v16(&v, 4); o->f20 = v;'): t=t.replace(m,m.replace('= v;','= (int)v;'))
add('n',t)
A={'0':'d.a = a; d.b = b; d.c = c; u32 z = t->f16;','1':'d.a = a; d.b = b; u32 z = t->f16; d.c = c;','2':'d.a = a; u32 z = t->f16; d.b = b; d.c = c;'}
O_='u32 z = t->f16; d.a = a; d.b = b; d.c = c;'; assert O_ in a15
IN='u32 n = r->v10(); p = r->v18(n); d.o = Op(t->fc->v6(p, n, d.b, &z));'; assert IN in a15
I={'0':IN,'1':'u32 n = r->v10(); p = r->v18(n); Op w(t->fc->v6(p, n, d.b, &z)); d.o = w;','2':'u32 n = r->v10(); p = r->v18(n); d.sO(t->fc->v6(p, n, d.b, &z));','3':'u32 n = r->v10(); p = r->v18(n); d.sP(Op(t->fc->v6(p, n, d.b, &z)));'}
for k,v in A.items():
  for k2,v2 in I.items(): add(k+k2,a15.replace(O_,v).replace(IN,v2).replace('D() : a(0), c(0), b(0) {}','D() : a(0), c(0), b(0) {} void sO(Rx* x) { o = Op(x); } void sP(const Op& x) { o = x; }'),'00b15a14')
if __name__=='__main__': main()
