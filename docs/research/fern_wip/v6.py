import v2; from v2 import *
b15=dict(F['00b15308']); F.clear()
R='Ar<Ki>& A = o->a; Ar<Kf>& B = o->f;'
for w in ('w001s','f001s','w000s','f000s'):
  if w not in b15: continue
  b=b15[w]
  for n in (0,2,3,4):
   t=b
   if n: t=b.replace('{ float v; if','{ float v[%d]; if'%n).replace('{ int v; if','{ int v[%d]; if'%n).replace('&v','v').replace('(k, v)','(k, v[0])')
   A_('00b15308',w+str(n),t)
   A_('00b15308',w+str(n)+'i',t.replace('ae5020(r, v, 1, b, x)','ae5020(r, v, 1, x, b)').replace('ae4ec4(r, v, 1, b, x)','ae4ec4(r, v, 1, x, b)').replace('&k, &b, &x','&k, &x, &b').replace('(r, x)','(r, b)').replace('b == 1','x == 1'))
   if n==4 and R in t:
    A_('00b15308',w+'x',t.replace(R,R+' Ar<Ki>& A2 = A;').replace('A.push(Ki(k, b == 1))','A2.push(Ki(k, b == 1))'))
    A_('00b15308',w+'y',t.replace('A.push(Ki(k, b == 1))','pb(A, k, b == 1)').replace('void f(void*,','static inline void pb(Ar<Ki>& a, u32 k, bool v) { a.push(Ki(k, v)); }\nvoid f(void*,'))
    A_('00b15308',w+'z',t.replace('void f(void*,','struct Wr { Ar<Ki>& a; Ar<Kf>& f; Wr(O* o) : a(o->a), f(o->f) {} void b(u32 k, bool v) { a.push(Ki(k, v)); } void i(u32 k, int v) { a.push(Ki(k, v)); } };\nvoid f(void*,').replace(R,'Wr w(o); Ar<Kf>& B = o->f;').replace('A.push(Ki(k, b == 1))','w.b(k, b == 1)').replace('A.push(Ki(k, v[0]))','w.i(k, v[0])'))
if __name__=='__main__': main()
