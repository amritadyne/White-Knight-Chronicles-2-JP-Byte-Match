import bat,os,re
S=os.environ['S']
for a in ('00b5c6a8','00b5c5f8'):
  s=open(S+'/keep/hj_%s.cpp'%a).read(); V=[]
  L='for (; n; n--, e++) {'
  for x in ('while (n--) {','while (n-- != 0) {'):
    t=s.replace(L,x).replace('continue;','break;'); t=t.replace(' } return r;',' e++; } return r;'); V.append(t)
    V.append(s.replace(L,x).replace('e->t','(e++)->t'))
    V.append(s.replace(L,'for (; n--; e++) {')); V.append(s.replace(L,'for (; n--; e++) {').replace('continue;','break;'))
    V.append(s.replace(L,'for (; n--; e++) {').replace('u16 t = e->t; u16 k = t - 13; if (k <= 10) r |= 1 << (t - 13);','u32 t = e->t; if ((u16)(t - 13) <= 10) r |= 1 << ((u16)t - 13);'))
    V.append(V[-1].replace('u32 n','int n'))
  r,D=bat.score(a,V,fl=['-O2']); print(a,r)
  if 0 in r: open(S+'/gm/u2_%s.cpp'%a,'w').write(V[r.index(0)])
  else: bat.show(a,D[r.index(min(r))],400)
# scan nears with clrldi width differences
import glob
