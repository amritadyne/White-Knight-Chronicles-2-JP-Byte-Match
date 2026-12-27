import sys
from pz11 import *
import bat
L=[];T=[]
for t1 in 'xcuvsiw':
 for t2 in 'xcuvsiw':
  for l in ('unlikely',''):
   for sh in range(3):
    for en in ('*p = 0;','*p = c;'):
     for sx in ("c == '\\\\' || c == '/'",):
      if t1=='x': a1,b1,c1='','q++;','q[1]'
      else: a1,b1,c1=tmp('m',t1,1)
      if t2=='x': a2,b2,c2='','q += 2;','q[2]'
      else: a2,b2,c2=tmp('n',t2,2)
      X2="%s if (se(%s)) { %s %s goto nx; }"%(a2,c2,b2,BB)
      X3="{ %s if (se(%s)) { %s %s } else *p++ = '/'; }"%(a2,c2,b2,BB)
      if sh==0: b="if (likely(!se(*q))) { if (likely(*q != '.')) *p++ = '/'; else { %s if (%s(se(%s))) %s else if (%s == '.') %s else *p++ = '/'; } }"%(a1,l,c1,b1,c1,X3)
      if sh==1: b="if (likely(!se(*q))) { if (unlikely(*q == '.')) { %s if (%s(se(%s))) { %s goto nx; } if (%s == '.') { %s } } *p++ = '/'; }"%(a1,l,c1,b1,c1,X2)
      if sh==2: b="if (unlikely(se(*q))) ; else if (likely(*q != '.')) *p++ = '/'; else { %s if (!%s(se(%s))) { if (%s != '.') goto sl; %s goto nx; sl: *p++ = '/'; } else %s }"%(a1,l,c1,c1,X3.replace("*p++ = '/'","goto sl"),b1)
      L.append(H+"if ("+sx+") { "+b+" } else { *p++ = c; } "+Tt.replace('*p = 0;',en)); T.append((t1,t2,l,sh,en))
r,O=bat.score(a,[x+'\n// as ._Z1f 0' for x in L]); o=sorted(range(len(L)),key=lambda i:r[i]); print('RR',[(r[i],T[i]) for i in o][:14]); bat.show(a,O[o[0]],2000)
