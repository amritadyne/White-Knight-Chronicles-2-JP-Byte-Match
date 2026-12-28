"01054074 narrow double"
import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n671 import *
a='01054074'
RS='  void reserve(u32 n = 0) { if (m_n <= n && m_r != n) { u32 z = m_n; if (grow(n, true)) eos(z); } }\n  E& at(u32 i) { return my()[i]; }\n'
H9=HB.replace('  Bs& operator=(const Bs& s)',RS+'  Bs& operator=(const Bs& s)')
X='extern "C" double sto_A(const char* s, char** e, int p, int* err) __asm__("fn_00bc0b2c");'
def body(c,lp,e):
  return "Bs<E> s = getm(f, l, i, io); if (f.eq(l)) *st |= 1; if (s.size() == 0) *st |= 2; else { Bs<char> t; t.reserve(s.size()); u32 k; "+c+' '+lp+' '+e+' } return f;'
C={'0':"k = 0; if (s.at(0) < '0' || '9' < s.at(0)) { t.appendi(1, '-'); k = 1; }",'1':"if (s.at(0) >= '0' && s.at(0) <= '9') k = 0; else { t.appendi(1, '-'); k = 1; }",'2':"if (s.at(0) < '0' || '9' < *s.my()) { t.appendi(1, '-'); k = 1; } else k = 0;",'3':"k = 0; if ('0' <= s.at(0) && *s.my() <= '9') ; else { t.appendi(1, '-'); k = 1; }",'4':"k = 0; if (s.at(0) < '0' || '9' < *s.my()) { t.appendi(1, '-'); k = 1; }"}
L={'0':'for (; k < s.size(); ++k) t.appendi(1, s.at(k));'}
E_={'0':'int er = 0; const char* b = t.my(); char* ep; double x = sto_A(b, &ep, 0, &er); if (ep == b || er != 0) *st |= 2; else v = x;','1':'const char* b = t.my(); char* ep; int er = 0; double x = sto_A(b, &ep, 0, &er); if (ep == b || er != 0) *st |= 2; else v = x;','2':'const char* b = t.my(); int er = 0; char* ep; double x = sto_A(b, &ep, 0, &er); if (ep == b || er != 0) *st |= 2; else v = x;'}
if __name__=='__main__':
  J=[]
  for c in C:
   for e in E_:
    for thr in (0,1):
     x=X.replace(' __asm__',' throw() __asm__') if thr else X
     t,sy=mk(a,'char','01051358','double&',body(C[c],L['0'],E_[e]),h=H9,X=x); J.append((t,c+e+str(thr)))
  r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:14],str(r[-1])[:200]); open(S+'/mg_%s.cpp'%a,'w').write(J[r[0][2]][0]); open(S+'/mg_%s.sy'%a,'w').write(sy)
