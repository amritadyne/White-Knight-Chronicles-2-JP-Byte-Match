import nm3; from nm3 import *
b=body(F['00b76498'][2][1]); b0=b[b.index('int f('):]; print(b0)
F.clear(); P=[]
seen=set()
for st in ('__stwcx(p, (u16)(v | m))','__stwcx(p, (u32)(u16)(v | m))','__stwcx(p, (v | m) & 0xffff)','__stwcx(p, w)','__stwcx(p, h)','__stwcx(p, h2)'):
 pre={'w)':'u32 w = (u16)(v | m); ','h)':'u16 h = v | m; ','2)':'u16 h = v; h |= m; u32 h2 = h; '}.get(st[-2:],'')
 for ty in ('u32 n, m;','u32 n; u16 m;','int n; u16 m;','int n; u32 m;'):
  for vt in ('u32 v;','u16 v;'):
   for tail in ('if (n == 16) return X; @ return 0;','if (n != 16) { @ return 0; } return X;','if (n >= 16) return X; @ return 0;','int r = 0; if (n == 16) r = X; else { @ } return r;','if (n > 15) return X; @ return 0;','if (n != 16) { @ return 0; } else return X;'):
    t=b0
    t=re.sub(r'(u32|int) n[;,] (u32 )?m;|u32 n; u16 m;|int n; u16 m;',ty,t,1)
    t=t.replace('u32 v;',vt,1)
    a=t.index('if (n == 16) return'); e=t.rindex('return 0;'); e1=t.index(';',a)+1
    mid=t[e1:e]; t=t[:a]+tail.replace('X','0x80410a0a').replace('@',mid)+t[e+9:]
    t2=re.sub(r'__stwcx\(p, \(u16\)\(v \| m\)\)|__stwcx\(p, v\)',lambda _:st,t,1)
    if pre: t2=re.sub(r'(m = [^;]*n < 16[^;]*;|m = 1 << \(15 - n\);)',lambda m:m[1]+' '+pre,t2,1); 
    if pre: 
      # declare outside while cond
      for d in ('u32 w = ','u16 h = '): 
        if d in t2: t2=t2.replace(d,d[4:]).replace(vt,vt+' '+d[:5]+'; u32 h2;',1)
      t2=t2.replace('u32 h2 = h','h2 = h')
    P.append(H+t2)
C('00b76498','P1QP1E',*dict.fromkeys(P))
if __name__=='__main__': main()
