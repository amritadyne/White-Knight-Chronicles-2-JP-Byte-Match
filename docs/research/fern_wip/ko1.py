from hv1 import *; from pm import PM as A
s=A+'''struct R3 : M3 { hkBool eq(const M3& o, float e) const; };
hkBool R3::eq(const M3& o, float e) const { BODY }
// as ._ZNK2R32eqERK2M3f 00cc09dc
'''
init('00cc09dc',s.replace('BODY','')); J=[]
for g in (('a','b','c'),('col(0)','col(1)','col(2)'),('a','col(1)','col(2)')):
  e=['%s.eq3(o.%s, e)'%(x,x) for x in g]
  J.append((s.replace('BODY','return '+' && '.join(e)+';'),(g[0],0)))
  J.append((s.replace('BODY','return bool('+' && '.join(e)+');'),(g[0],1)))
  J.append((s.replace('BODY','hkBool r = '+' && '.join(e)+'; return r;'),(g[0],2)))
  J.append((s.replace('BODY',' '.join('if (!%s) return false;'%x for x in e[:2])+' return %s;'%e[2]),(g[0],3)))
ev(J,out='hp/ko1',top=4); raw(open(S+'/hp/ko1.cpp').read(),n=0,m=40)
