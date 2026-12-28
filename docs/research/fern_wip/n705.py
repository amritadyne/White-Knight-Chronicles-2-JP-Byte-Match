import os,sys,itertools; S=os.environ['S']; sys.path.insert(0,S); from n704 import *
A='0102dda8'; sw=sy.replace(a,A); b=wide('0',('*f >= Z && *f <= Z + 9',"*f - Z + '0'"),'const E&') if 1 else wide('0',('Z <= *f && *f <= Z + 9',"*f - Z + '0'"),'const E&'); J=[]
FL={'0':b,'e':b.replace("const E& Z = mk('0', cv)","E Z = mk('0', cv)")}
for k,b in FL.items():
 for c in itertools.product('01',repeat=3):
  for w in '0123':
   t=b
   for x,(s,d) in zip(c,(("*f == mk('+', cv)","mk('+', cv) == *f"),("*f == mk('-', cv)","mk('-', cv) == *f"),('*f == Z','Z == *f'))):
    assert s in t
    if x=='1': t=t.replace(s,d)
   if w in '13': t=t.replace("*f == mk(","*f == (const E&)mk(")
   if w in '23': t=t.replace('E tc(int c)','E tc(const int& c)')
   J.append((t,k+''.join(c)+w))
r=run(A,sw,J,['-O2']); print(r[:5],r[-1]); open(S+'/gi_%s.cpp'%A,'w').write(J[r[0][2]][0])
