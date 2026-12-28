from co29 import *
PRR.update({'asm':'__asm__ volatile(""); ','self':'s.m_n = s.m_n; ','mv':'{ Bs<E>* p = &s; if (p == 0) return *p; } ','exp':'','h':'c = 0; ','t1':'','t2':'','t3':''})
_pr=pr
def pr(s,k):
  if k=='t1': j=s.rindex('return s;'); return s[:j]+'return s;'+s[j+9:].replace('}','  return s;\n}',1)
  if k=='t2': return s.replace('  s.resize(c);\n  return s;','  { Bs<E>& r = s; r.resize(c); }\n  { return s; }')
  if k=='t3': 
    j=s.rindex('s.resize(c);\n  return s;'); return s[:j]+'try { s.resize(c); } catch (...) { throw; }\n  return s;'+s[j+len('s.resize(c);\n  return s;'):]
  return _pr(s,k)
if __name__=='__main__':
  J=[(pr(m24('1',q,'0',e,'uiii','g',r='J'),k),q+str(e)+'_'+k) for k in ('0','asm','self','mv','h','t1','t2','t3') for q in 'ab' for e in (0,1)]
  runj2(J,top=30)
