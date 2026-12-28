from ig2 import *; import re
b=w1; init('00d11bc0',b)
f1=re.search(r' void f1\(\) \{.*',b).group(0); lp='for (int i = m_16.fi(); m_16.ok(i); i = m_16.nx(i)) {'
fi=re.search(r'int fi\(\) const .*? return i; \} int nx',b).group(0)[:-7]; nx=re.search(r'int nx\(int i\) const .*? return i; \}',b).group(0)
ok='bool ok(int i) const { return i <= m_h; }'
J=[(b,'0')]
def add(n,types,F,N,O,loop,gk='gk(i)',gv='gv(i)'):
  x=b.replace('struct Pm {',types+' struct Pm {').replace(fi,F).replace(nx,N).replace(ok,O)
  g=f1.replace(lp,loop).replace('gk(i)',gk).replace('gv(i)',gv); J.append((x.replace(f1,g),n))
W='for (; i <= m_h; i++) if ((int)m_d[i].k != -1) break;'
for tn,ty in (('un','union It { int i; Du* p; };'),('st','struct It { int i; };'),('un2','union It { int i; Du* p; long long l; };')):
  T='struct Du; '+ty
  add(tn+'1',T,'It fi() const { int i = 0; %s It r; r.i = i; return r; }'%W,'It nx(It q) const { int i = q.i; ++i; %s It r; r.i = i; return r; }'%W,'bool ok(It q) const { return q.i <= m_h; }','for (It i = m_16.fi(); m_16.ok(i); i = m_16.nx(i)) {','gk(i.i)','gv(i.i)')
  add(tn+'2',T,'void fi(It& r) const { int i = 0; %s r.i = i; }'%W,'void nx(It& q) const { int i = q.i; ++i; %s q.i = i; }'%W,'bool ok(const It& q) const { return q.i <= m_h; }','It i; for (m_16.fi(i); m_16.ok(i); m_16.nx(i)) {','gk(i.i)','gv(i.i)')
  add(tn+'3',T,'void fi(It& r) const { for (r.i = 0; r.i <= m_h; r.i++) if ((int)m_d[r.i].k != -1) break; }','void nx(It& r) const { for (++r.i; r.i <= m_h; r.i++) if ((int)m_d[r.i].k != -1) break; }','bool ok(const It& q) const { return q.i <= m_h; }','It i; for (m_16.fi(i); m_16.ok(i); m_16.nx(i)) {','gk(i.i)','gv(i.i)')
  add(tn+'4',T,fi,nx,ok,'It z; for (z.i = m_16.fi(); m_16.ok(z.i); z.i = m_16.nx(z.i)) {','gk(z.i)','gv(z.i)')
  for q in ('1','4'):
    x=[s for s,n in J if n==tn+q][0]; J.append((x.replace('<= m_h; }','<= m_h; }').replace('bool ok(','hkBool ok('),tn+q+'h'))
add('refi','',fi,'void nx(int& q) const { int i = q; ++i; %s q = i; }'%W,ok,'int i = m_16.fi(); for (; m_16.ok(i); m_16.nx(i)) {')
add('lng','','long fi() const { int i = 0; %s return i; }'%W,nx.replace('int nx(int i)','long nx(long j)').replace('for (++i;','int i = (int)j; for (++i;'),'bool ok(long i) const { return (int)i <= m_h; }','for (long i = m_16.fi(); m_16.ok(i); i = m_16.nx(i)) {')
add('ll','','long long fi() const { int i = 0; %s return i; }'%W,nx.replace('int nx(int i)','long long nx(long long j)').replace('for (++i;','int i = (int)j; for (++i;'),'bool ok(long long i) const { return (int)i <= m_h; }','for (long long i = m_16.fi(); m_16.ok(i); i = m_16.nx(i)) {')
add('gt','',fi,nx,'bool ok(int i) const { return !(m_h < i); }',lp); add('nge','',fi,nx,'bool ok(int i) const { return m_h >= i; }',lp); add('end','',fi,nx,'int en() const { return m_h + 1; }','for (int i = m_16.fi(); i != m_16.en(); i = m_16.nx(i)) {'); add('u','',fi,nx,'bool ok(int i) const { return (u32)i <= (u32)m_h; }',lp)
ev(J,out='hp/ig4',top=14); s=open(S+'/hp/ig4.cpp').read(); show(s)
