import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n876 import *
T0='''    while (*q != 127 && '\\0' < *q && (u32)*q < o - sg) {'''
def W(b): return W0[:0]+b
I3=dict(I2)
I3['g3']='''  ag:
    if (*q != 127 && '\\0' < *q && (u32)*q < o - sg) {
      gs.insert(o -= *q, 1, ',');
      if ('\\0' < q[1]) ++q;
      goto ag;
    }
'''
I3['g4']='''  ag:
    if (*q != 127 && '\\0' < *q && (u32)*q < o - sg) {
      gs.insert(o -= *q, 1, ',');
      if (q[1] <= '\\0') goto ag;
      ++q;
      goto ag;
    }
'''
I3['w4']='''    while (*q != 127 && '\\0' < *q && (u32)*q < o - sg) {
      gs.insert(o -= *q, 1, ',');
      if (q[1] <= '\\0') continue;
      ++q;
    }
'''
I3['w5']='''    for (;;) {
      if (*q == 127 || *q <= '\\0' || o - sg <= (u32)*q) break;
      gs.insert(o -= *q, 1, ',');
      if ('\\0' < q[1]) { ++q; continue; }
    }
'''
if __name__=='__main__':
  J=[]
  for l in I3:
   for x in ('lab','0'):
    try: J.append((fp(OA,31,lambda t:X[x](spl(1)(R((W0,I3[l]))(V['psg'](t))))),l+'/'+x))
    except AssertionError: print('A',l,x)
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r]);open(S+'/ng_%s.cpp'%AP,'w').write(J[r[0][2]][0])
