from co27 import *
PRR={'0':'','arr':'int q[1]; q[0] = 1; ','st':'struct { int a, b; } q; q.a = 1; ','ref':'int z; int& y = z; y = 0; ','cp':'const Bs<E>& y = s; const u32& w = c; u32 v = w; v++; ','g':'','g2':'','vol':'if (0) ; ','lb':'e_: ; '}
def pr(s,k):
  j=s.rindex('return s;')
  if k=='g': return s.replace('Bs<E> fn_0104ebb4(','struct Gx { u32 v; ~Gx() { v = 0; } };\nBs<E> fn_0104ebb4(').replace(' Bs<E> s;\n  c = ',' Bs<E> s; Gx g_; g_.v = 1;\n  c = ')
  if k=='g2': return s.replace('Bs<E> fn_0104ebb4(','struct Gx { const u32* v; Gx(const u32& a) : v(&a) {} ~Gx() { v = 0; } };\nBs<E> fn_0104ebb4(').replace(' Bs<E> s;\n  c = ',' Bs<E> s; Gx g_(t->h);\n  c = ')
  return s[:j]+PRR[k]+s[j:]
if __name__=='__main__':
  J=[(pr(m24(a,q,'0',e,t,'g',r=r),k),a+q+str(e)+t+r+'_'+k) for k in PRR for a in '12' for q in 'ab' for e in (0,1) for t in ('uiii',) for r in 'IJ']
  print(len(J)); runj2(J,top=30)
