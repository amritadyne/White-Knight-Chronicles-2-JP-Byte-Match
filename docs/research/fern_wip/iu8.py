from iu2 import *
s=open(S+'/hp/iu7.cpp').read(); init('00e7ca30',s)
hd=s[s.index('  Ck* src = '):s.index('  for (;;)')]; print(hd)
s1=s.replace('rs(k < c2 ? c2 : k, sizeof(T))','rsf(this, k < c2 ? c2 : k, sizeof(T))')
J=[(s,'s'),(s1,'s1')]
H2=[]
for a in ('nk()','new Ck'):
  for d in ('Ck* src = ch[0];','Ck* src = ch.d[0];'):
    H2+=['  %s char* end = src->en(); Ck* dst = %s; char* in = src->bg(); int rd = 1, wr = 0; Ck* sp = 0; char* beg = dst->bg(); char* out = beg;\n'%(d,a),'  %s int len = src->m_0; Ck* dst = %s; char* in = src->bg(); char* end = (char*)((u32)src + (len + 16)); int rd = 1, wr = 0; Ck* sp = 0; char* beg = dst->bg(); char* out = beg;\n'%(d,a),'  %s Ck* dst = %s; char* in = src->bg(); char* end = src->en(); char* beg = dst->bg(); char* out = beg; int rd = 1, wr = 0; Ck* sp = 0;\n'%(d,a),'  int rd = 1, wr = 0; Ck* sp = 0; %s char* in = src->bg(); char* end = src->en(); Ck* dst = %s; char* out = dst->bg(); char* beg = out;\n'%(d,a),'  %s char* in = src->bg(); char* end = src->en(); int rd = 1; Ck* dst = %s; int wr = 0; Ck* sp = 0; char* out = dst->bg(); char* beg = out;\n'%(d,a)]
for x,n in ((s,'s'),(s1,'s1')):
  for i,h in enumerate(H2): J.append((x.replace(hd,h),(n,i)))
ev(J,out='hp/iu8',top=6); r=open(S+'/hp/iu8.cpp').read(); show(r,w=170)
O=O_(r)
print([ (i,l) for i,l in enumerate(O) if re.search(r'r(25|28)\b',l)])
print(r[r.index('  for (;;)'):])
