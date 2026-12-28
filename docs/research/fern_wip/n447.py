import sys,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n446; from n446 import *
def im2(x,c,o):
  t=im(x,c)
  k='struct Li%s {'%x
  if 'n' in o: t=t.replace(k,'void* operator new(__SIZE_TYPE__) throw() __asm__("fn_00bb3234");\n'+k,1)
  if 'c' in o: t=t.replace('bool alw() const { return an(); }','bool alw() const { return an(); }').replace('{ cvt = p; Sb%s<E>::init(); }'%x,'{ cvt = p; this->init(); }')
  if 'e' in o: t=t.replace('if (p->alw()) cvt = 0; else {','if (p->alw()) { cvt = 0; } else {')
  if 'r' in o: t=t.replace('icv(&uf','Cx%s<E>& r = uf'%x).replace('SV));','')
  if 'p' in o: t=t.replace('*p = new Cx%s<E>(Li%s('%(x,x),'*p = new Cx%s<E>(Li%s('%(x,x))
  if 'i' in o: t=t.replace('virtual bool an() const; virtual int maxl() const; bool alw() const','virtual bool an() const throw(); virtual int maxl() const throw(); bool alw() const throw()')
  return t
if __name__=='__main__':
  for x,c,a,m in (('_01025020','char','01025020','c'),('_01027748','wchar_t','01027748','w')):
    s='_ZN11Fb%sI%sE5imbueERK11Lc%s'%(x,m,x); J=[(im2(x,c,o),o) for o in ('n','nc','ni')]
    r=run(a,s,J,['-O2']); print(a,[(q[0],J[q[2]][1]) for q in r],r[0][1][:900] if r[0][0]>9000 else ''); open(S+'/w59%s.cpp'%m,'w').write(J[r[0][2]][0])
