from hv1 import *; import itertools
s=open(S+'/hp/kt4.cpp').read(); init('00d802f0',s); J=[]
o1='r.q = vec_madd(half_(), vec_sub(b.q, a.q), ZERO());'; c1='r.q = vec_madd(half_(), vec_add(a.q, b.q), ZERO());'; assert o1 in s and c1 in s
def F(op,a,b):
  x='%s(%s, %s)'%(op,a,b); H='half_()'
  return ['r.q = vec_madd(%s, %s, ZERO());'%(H,x),'r.q = vec_madd(%s, %s, ZERO());'%(x,H),'const V4 h = %s; r.q = vec_madd(h, %s, ZERO());'%(H,x),'const V4 h = %s; const V4 x = %s; r.q = vec_madd(h, x, ZERO());'%(H,x),'const V4 x = %s; r.q = vec_madd(%s, x, ZERO());'%(x,H),'const V4 x = %s; const V4 h = %s; r.q = vec_madd(x, h, ZERO());'%(x,H),'r.q = %s; r.q = vec_madd(r.q, %s, ZERO());'%(x,H),'const V4 h = %s; const V4 x = %s; r.q = vec_madd(x, h, ZERO());'%(H,x),
  'const V4 A = %s, B = %s; r.q = vec_madd(%s, %s(A, B), ZERO());'%(a,b,H,op),'const V4 B = %s, A = %s; r.q = vec_madd(%s, %s(A, B), ZERO());'%(b,a,H,op),'const V4 h = %s; const V4 A = %s, B = %s; r.q = vec_madd(h, %s(A, B), ZERO());'%(H,a,b,op),'const V4 h = %s; const V4 B = %s, A = %s; r.q = vec_madd(h, %s(A, B), ZERO());'%(H,b,a,op)]
for (a,x),(b,y) in itertools.product(enumerate(F('vec_sub','b.q','a.q')),enumerate(F('vec_add','a.q','b.q')+F('vec_add','b.q','a.q'))):
  z=s.replace(o1,x).replace(c1,y); J.append((z,(a,b))); J.append((z.replace('W h; b.ha(h); W c; b.ce(c);','W c; b.ce(c); W h; b.ha(h);'),(a,b,'r')))
print(len(J)); ev(J,out='hp/kt5',top=6); raw(open(S+'/hp/kt5.cpp').read(),n=0,m=60)
