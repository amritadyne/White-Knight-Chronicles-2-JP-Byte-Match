import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n874 import *
def ap(*fs):
  def f(t):
    for x in fs: t=x(t)
    return t
  return f
I2=dict(L); 
I2['q2']=W0.replace("if ('\\0' < q[1]) ++q;","if ('\\0' < *(q + 1)) q = q + 1;")
I2['q3']=W0.replace("if ('\\0' < q[1]) ++q;","q = '\\0' < q[1] ? q + 1 : q;")
I2['q4']=W0.replace("if ('\\0' < q[1]) ++q;","if ('\\0' < q[1]) q++;")
I2['q5']=W0.replace("if ('\\0' < q[1]) ++q;","if (q[1] <= '\\0') ; else ++q;")
I2['q6']=W0.replace("o -= *q, 1, ','","o - *q, 1, ','").replace("      if ('","      o -= *q;\n      if ('")
I2['q7']=W0.replace("gs.insert(o -= *q, 1, ',');","{ char k_ = *q; o -= k_; } gs.insert(o, 1, ',');")
I2['sep']=W0.replace("gs.insert(o -= *q, 1, ',');","o -= *q;\n      gs.insert(o, 1, ',');")
E2={'':R(),'cq':V['cq'],'e2':V['e2'],'g0':R(('*g.cstr() != 127 && \'\\0\' < *g.cstr()','g.cstr()[0] != 127 && \'\\0\' < g.cstr()[0]')),'qe':R(('  if (*g.cstr() != 127','  const char* q = g.cstr();\n  if (*g.cstr() != 127'),('    const char* q = g.cstr();\n    u32 o','    u32 o')),'qe2':R(('  if (*g.cstr() != 127 && \'\\0\' < *g.cstr())','  const char* q = g.cstr();\n  if (*q != 127 && \'\\0\' < *q)'),('    const char* q = g.cstr();\n    u32 o','    u32 o'))}
if __name__=='__main__':
  J=[(fp(OA,n,lambda t:spl(1)(E2[e](R((W0,I2[l]))(V['psg'](t))))),'%s,%s,%d'%(l,e,n)) for l in I2 for e in E2 for n in (31,)]
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r][:30]);open(S+'/ng_%s.cpp'%AP,'w').write(J[r[0][2]][0])
