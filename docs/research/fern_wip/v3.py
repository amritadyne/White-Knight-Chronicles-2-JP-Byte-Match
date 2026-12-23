import v2; from v2 import *
b13=dict(F['00b13c18'])['w002']; b15=dict(F['00b15308']); F.clear()
for n in (1,2,4,6):
  t=b13.replace('int v;','int v[%d];'%n).replace('&v','v').replace('k, v)','k, v[0])')
  A_('00b13c18','a%d'%n,t)
  A_('00b13c18','b%d'%n,t.replace('int v[%d];'%n,'').replace('switch (k) {','int v[%d]; switch (k) {'%n))
A_('00b13c18','c',b13.replace('int v;','').replace('switch (k) {','int v; switch (k) {'))
A_('00b13c18','d',b13.replace('int v;','u32 v;').replace('&v','(int*)&v'))
for w in ('w001s','f001s','w001','f000','f000s'):
  b=b15[w]
  for n in (1,2,3,4):
   t=b.replace('float v;','float v[%d];'%n).replace('int v; if','int v[%d]; if'%n).replace('&v','v').replace('(k, v)','(k, v[0])'); A_('00b15308',w+str(n),t)
   if n==4:
    R='Ar<Ki>& A = o->a; Ar<Kf>& B = o->f;'
    A_('00b15308',w+'x',t.replace(R,'Ar<Ki>& A = o->a; Ar<Kf>& B = o->f; Ar<Ki>& A2 = A;').replace('A.push(Ki(k, b == 1))','A2.push(Ki(k, b == 1))'))
    A_('00b15308',w+'y',t.replace('A.push(Ki(k, b == 1))','pb(A, k, b == 1)').replace('void f(void*,','static inline void pb(Ar<Ki>& a, u32 k, bool v) { a.push(Ki(k, v)); }\nvoid f(void*,'))
if __name__=='__main__': main()
