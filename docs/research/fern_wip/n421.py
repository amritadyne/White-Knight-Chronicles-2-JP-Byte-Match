import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n381 import *
x='_01026c7c'; b=open(S+'/w48_01026e74.cpp').read(); J1=[(b,'b')]; J2=[(b,'b')]
i=b.index('::seekoff('); j=b.index('template <class E>',i); f=b[i:j]
def v(n,*ab):
  t=f
  for u,w in ab: assert u in t,(n,u); t=t.replace(u,w)
  J1.append((b[:i]+t+b[j:],n))
c='if (!(this->gptr() < this->egptr() && this->gptr() == &mc && way == 1 && cvt == 0)) ; else --off;'; g='if (this->gptr() < this->egptr() && this->gptr() == &mc && way == 1 && cvt == 0) --off;'
v('and',(c,g))
v('loc',('Fz%s fp;'%x,'Fz%s fp; int o = off;'%x),(c,c.replace('--off','--o')),('(off !=','(o !='),('fi, off,','fi, o,'))
v('locand',('Fz%s fp;'%x,'Fz%s fp; int o = off;'%x),(c,g.replace('--off','--o')),('(off !=','(o !='),('fi, off,','fi, o,'))
v('tern',(c,'off = this->gptr() < this->egptr() && this->gptr() == &mc && way == 1 && cvt == 0 ? off - 1 : off;'))
v('ternb',(c,'off -= this->gptr() < this->egptr() && this->gptr() == &mc && way == 1 && cvt == 0 ? 1 : 0;'))
v('sub',(c,c.replace('--off','off -= sizeof(E)')))
v('subi',(c,c.replace('--off','off -= (int)sizeof(E)')))
v('subl',(c,c.replace('--off','off = (long)off - 1')))
v('andL',(c,g.replace('--off;','{ --off; for (int i = 0; i < 2; ++i) ; }')))
v('andLb',(c,g.replace('--off;','{ for (int i = 0; i < 2; ++i) ; --off; }')))
v('andLc',(c,g+' for (int i = 0; i < 2; ++i) ;'))
v('Lc',(c,c+' for (int i = 0; i < 2; ++i) ;'))
v('Lp',(c,'for (int i = 0; i < 2; ++i) ; '+c)); v('andLp',(c,'for (int i = 0; i < 2; ++i) ; '+g))
v('while',(c,g.replace('if (','while (').replace('--off;','{ --off; break; }')))
v('sw',(c,'if (this->gptr() < this->egptr() && this->gptr() == &mc) { if (way == 1) if (cvt == 0) --off; }'))
v('goto',(c,g.replace('--off;','goto dec; go: ; ')),('Ps%s(st, fp); }'%x,'Ps%s(st, fp); dec: --off; goto go; }'%x))
v('w2',(c,c),('(off != 0 || way != 1)','!(off == 0 && way == 1)'))
# types
t=b.replace('seekoff(int off, int way, int)','seekoff(long off, int way, int)'); J1.append((t,'long'))
J1.append((b.replace('fn_00b90958(fi, off, way)','fn_00b90958(fi, (long)off, way)'),'cast'))
i=b.index('::seekpos('); f=b[i:i+430]
def w(n,*ab):
  t=b
  for u,z in ab: assert u in t,(n,u); t=t.replace(u,z)
  J2.append((t,n))
Q='Fz%s fp = p.fp; int off = p.off;'%x
w('st',(Q,Q+' Mb%s s = p.st;'%x),('st = p.st;','st = s;'))
w('st0',(Q,'Mb%s s = p.st; '%x+Q),('st = p.st;','st = s;'))
w('ref',(Q,'Fz%s fp = p.fp; const int& off = p.off;'%x)); w('nooff',(Q,'Fz%s fp = p.fp;'%x),('off != 0 && fn_00b90958(fi, off, 1)','p.off != 0 && fn_00b90958(fi, p.off, 1)'))
w('mbs',(Q,Q),('struct Fz%s { int a; Mb%s s; };'%(x,x),'struct Fz%s { long long z; int s; };'%x)) if 0 else None
w('assign',(Q,'int off = p.off; Fz%s fp; fp.s = p.fp.s; fp.a = p.fp.a;'%x)); w('assign2',(Q,'Fz%s fp; fp.a = p.fp.a; fp.s = p.fp.s; int off = p.off;'%x))
w('copyctor',('struct Fz%s { int a; Mb%s s;'%(x,x),'struct Fz%s { int a; Mb%s s; Fz%s() {} Fz%s(const Fz%s& q) : a(q.a), s(q.s) {}'%((x,)*5)))
w('memcpy',(Q,'Fz%s fp; __builtin_memcpy(&fp, &p.fp, 12); int off = p.off;'%x))
for a,s,J in (('01026e74','_ZN11Fb_01026c7cIcE7seekoffEiii',J1),('01026c7c','_ZN11Fb_01026c7cIcE7seekposE11Ps_01026c7ci',J2)):
  r=run(a,s,J,['-O2']); print([(q[0],J[q[2]][1],q[1][:100] if q[0]>9000 else '') for q in r]); open(S+'/w49_%s.cpp'%a,'w').write(J[r[0][2]][0])
