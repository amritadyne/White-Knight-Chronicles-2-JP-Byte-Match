import os,sys,re,itertools; S=os.environ['S']; sys.path.insert(0,S); from n587 import *; from sh import shape
t0=w3(0,796,'a')
SP='int sputc(E c) { return 0 < pn() ? ti(*pi() = c) : over(ti(c)); }'; TI='static int ti(const E& c) { return (unsigned char)c; }'; OP='Oi_%s& operator=(E c) { if (b == 0 || eqi(eof_(), b->sputc(c))) f = true; return *this; }'%a
assert SP in t0 and TI in t0 and OP in t0
SV={'0':SP,'1':SP.replace('(E c)','(const E& c)'),'2':'int sputc(E c) { if (0 < pn()) return ti(*pi() = c); return over(ti(c)); }','3':'int sputc(E c) { int r = ti(c); if (0 < pn()) { *pi() = c; return r; } return over(r); }','4':'int sputc(E c) { if (0 < pn()) { E x = c; *pi() = x; return ti(x); } return over(ti(c)); }','5':'int sputc(E c) { return 0 < pn() ? ti(*pi() = c) : over(ti(c)); }'.replace('E c','int c').replace('ti(*pi() = c)','ti(*pi() = (E)c)').replace('ti(c)','ti((E)c)')}
TV={'0':TI,'1':'static int ti(E c) { return (unsigned char)c; }','2':'static int ti(const E& c) { return (int)(unsigned int)(unsigned char)c; }','3':'static int ti(const E& c) { return (int)c & 255; }'}
OV={'0':OP,'1':OP.replace('(E c)','(const E& c)'),'2':OP.replace('(E c)','(int c)').replace('sputc(c)','sputc((E)c)'),'3':OP.replace('(E c) {','(const E& c_) { E c = c_;')}
LS=LL['0']; assert LS in t0
LX={'0':LS,'1':'for (const E* p = s.my(); 0 < --c; ) { E x = *++p; *d++ = x; }','2':'for (const E* p = s.my(); 0 < --c; ) { ++p; *d++ = *p; }','3':'for (const E* p = s.my(); 0 < --c; ) { int x = *++p; *d++ = x; }','4':'for (const E* p = s.my(); 0 < --c; ) *d++ = E(*++p);'}
J=[]
for (sn,s_),(tn,t_),(on,o_),(ln,l_) in itertools.product(SV.items(),TV.items(),OV.items(),LX.items()): J.append((t0.replace(SP,s_).replace(TI,t_).replace(OP,o_).replace(LS,l_),sn+tn+on+ln))
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:20]); print([x[:2] for x in r if x[0]>9000][:2])
  r=run(a,sy,[J[x[2]] for x in r[:40]],['-O2']); print(r[0]); 
  open(S+'/tpo.cpp','w').write(dict((n,t) for t,n in J)[[x for x in shape(a,sy,J,['-O2'])][0][1].split(':')[0]])
