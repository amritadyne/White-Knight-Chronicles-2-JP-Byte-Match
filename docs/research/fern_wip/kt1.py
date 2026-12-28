from hv1 import *; from pm import PM2 as A; import itertools
s=A+'''typedef W W4; 
struct SH { virtual ~SH(); virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void ga(const Tf4& t, float f, Aa& o) const; inline float mp(const W& d) const; };
IDT
inline float SH::mp(const W& d) const { BODY }
float f_(const SH* s, const W& d) { return s->mp(d); }
// as ._Z2f_PK2SHRK1W 00d802f0
'''
init('00d802f0',s.replace('BODY','return 0;').replace('IDT','')); J=[]
ID=['a.zero(); b.zero(); c.zero(); d.zero(); a.at(0) = 1.0f; b.at(1) = 1.0f; c.at(2) = 1.0f;']
def idt(st): return 'static inline void idt(Tf4& t) { '+st+' }'
I=[]
for z in ('t.c0.zero(); t.col(1).zero(); t.col(2).zero(); t.col(3).zero(); ','{ const V4 z = ZERO(); t.c0.q = z; t.col(1).q = z; t.col(2).q = z; t.col(3).q = z; } ','t.c0.q = t.col(1).q = t.col(2).q = t.col(3).q = ZERO(); '):
  for a in ('t.c0.at(0) = 1.0f; t.col(1).at(1) = 1.0f; t.col(2).at(2) = 1.0f;','((UF&)t.c0).f[0] = 1.0f; ((UF&)t.col(1)).f[1] = 1.0f; ((UF&)t.col(2)).f[2] = 1.0f;'):
    I.append(idt(z+a)); I.append(idt(a.split(';')[0]*0+z.replace('t.col(3).zero(); ','')+a+(' t.col(3).zero();' if 'col(3).zero' in z else '')))
sg4=['for (int i = 0; i < 4; i++) XX; ',' '.join('X%d'%i for i in range(4))]
XX=['((UF&)h).i[I] ^= ((const UF&)d).i[I] & 0x80000000;','((u32*)&h)[I] ^= ((const u32*)&d)[I] & 0x80000000;','((UF&)h).i[I] = ((UF&)h).i[I] ^ (((const UF&)d).i[I] & 0x80000000);','*(u32*)&h.at(I) ^= *(const u32*)&d.at(I) & 0x80000000;']
C=['W h; b.ha(h); W c; b.ce(c); XS W p; p.add(h, c); return p.dot3(d);','W h; b.ha(h); W c; b.ce(c); XS h.add(h, c); return h.dot3(d);','W h, c; b.ha(h); b.ce(c); XS c.add(h, c); return c.dot3(d);','W h; b.ha(h); W c; b.ce(c); XS W p; p.add(h, c); return d.dot3(p);','W c; b.ce(c); W h; b.ha(h); XS W p; p.add(c, h); return p.dot3(d);','W h; b.ha(h); XS W c; b.ce(c); W p; p.add(h, c); return p.dot3(d);']
for (a,i),(b,x),l,(c,t) in itertools.product(enumerate(I),enumerate(XX),range(2),enumerate(C)):
  xs=('for (int i = 0; i < 4; i++) { '+x.replace('[I]','[i]').replace('(I)','(i)')+' } ') if l else ' '.join(x.replace('[I]','[%d]'%k).replace('(I)','(%d)'%k) for k in range(4))+' '
  J.append((s.replace('IDT',i).replace('BODY','Tf4 t; idt(t); Aa b; ga(t, 0.0f, b); '+t.replace('XS ',xs)),(a,b,l,c)))
print(len(J)); ev(J,out='hp/kt1',top=6); raw(open(S+'/hp/kt1.cpp').read(),n=0,m=45)
