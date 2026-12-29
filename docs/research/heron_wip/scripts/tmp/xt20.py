import sys,re,itertools; sys.path.insert(0,'build/heron'); from nsc import *
s=open('build/heron/uk/00342a5c.cpp').read()
m=re.search(r'p\+\+; (q = v; )?(int i = 0; while|for \(int i = 0; i < cnt; \)).*? return 1; \}',s); o=m[0]; print(o)
F=['i++; fn_0003fab4(p, *q); p++; q++;','int x = v[i]; i++; p++; fn_0003fab4(p - 1, x);','int x = v[i++]; p++; fn_0003fab4(&p[-1], x);','int j = i++; Sv* w = p++; fn_0003fab4(w, v[j]);','int j = i; i++; Sv* w = p; p++; fn_0003fab4(w, v[j]);','Sv* w = p; i++; p++; fn_0003fab4(w, *q++);','fn_0003fab4((Sv*)u, v[i++]); u += 8;','u32 w = u; u += 8; fn_0003fab4((Sv*)w, v[i++]);','fn_0003fab4((Sv*)(u += 8) - 1, v[i++]);','i++; fn_0003fab4(p++, *q++);']
L=[]
for f in F:
  for lp in ('int i = 0; while (i < cnt) { %s }','int i = 0; if (cnt > 0) do { %s } while (i != cnt);','for (int i = 0; i != cnt; ) { %s }','for (int i = 0; cnt > i; ) { %s }'):
    t='p++; q = v; u32 u = (u32)p; '+lp%f+' return 1; }'
    L.append((ns(s.replace(o,t)),t))
L.sort(); print(L[:5])
open('build/heron/uk/00342a5c.cpp','w').write(s.replace(o,L[0][1]))
