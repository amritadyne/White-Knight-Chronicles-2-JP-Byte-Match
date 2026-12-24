import sys,os,itertools,re,subprocess
import nj1; from nj1 import *
bT=nj1.TGS
CTX='if (c0) { s.ct = 1; if (c1) { s.ct = 19; if (c2) { s.ct = 23; if (c3) s.ct = 31; } } } else if (c1) s.ct = 2; else { if (c0 || c1 || c2 || c3) return; s.ct = 0; } '
T2={
'i1':(CTX+'u32 q = (u32)c0; if (!q) q = (u32)c1;','if (q) { z = (Dz*)q; s.cf = z->b5; } else s.cf = 16; Dz* p = z;'),
'i2':('u32 q; if (c0) { q = (u32)c0; s.ct = 1; if (c1) { s.ct = 19; if (c2) { s.ct = 23; if (c3) s.ct = 31; } } } else { q = (u32)c1; if (c1) s.ct = 2; else { if (c0 || c1 || c2 || c3) return; s.ct = 0; } }','if (q) { s.cf = ((Dz*)q)->b5; z = (Dz*)q; } else s.cf = 16; Dz* p = z;'),
'i3':('int q; if (c0) { q = (int)c0; s.ct = 1; if (c1) { s.ct = 19; if (c2) { s.ct = 23; if (c3) s.ct = 31; } } } else { q = (int)c1; if (c1) s.ct = 2; else { if (c0 || c1 || c2 || c3) return; s.ct = 0; } }','if (q) { s.cf = ((Dz*)q)->b5; z = (Dz*)q; } else s.cf = 16; Dz* p = z;'),
'v1':(CTX+'void* q = c0; if (!q) q = c1;','if (q) { z = (Dz*)q; s.cf = z->b5; } else s.cf = 16; Dz* p = z;'),
'd1':(CTX,'Dz* p = c0 ? (s.cf = c0->b5, (Dz*)c0) : c1 ? (s.cf = c1->b5, (Dz*)c1) : (s.cf = 16, z);'),
'a1':(CTX,'Tg* q[2]; q[0] = c0; q[1] = c1; Tg* p = q[c0 == 0]; if (p) { s.cf = p->b5; } else { s.cf = 16; p = z; }'),
'u1':('Tg* q; switch ((c0 != 0) | ((c1 != 0) << 1) | ((c2 != 0) << 2) | ((c3 != 0) << 3)) { case 0: s.ct = 0; q = 0; break; case 1: s.ct = 1; q = c0; break; case 2: s.ct = 2; q = c1; break; case 3: s.ct = 19; q = c0; break; case 7: s.ct = 23; q = c0; break; case 15: s.ct = 31; q = c0; break; default: return; }','if (q) { z = (Dz*)q; s.cf = z->b5; } else s.cf = 16; Dz* p = z;'),
'm1':(CTX,'Tg* q = c0; for (int i = 0; i < 2; i++) { q = c[i]; if (q) break; } if (q) { z = (Dz*)q; s.cf = z->b5; } else s.cf = 16; Dz* p = z;'),
'x1':(CTX+'Tg* q = (Tg*)((u32)c0 ? (u32)c0 : (u32)c1);','if (q) { z = (Dz*)q; s.cf = z->b5; } else s.cf = 16; Dz* p = z;'),
'x2':(CTX.replace('(c0)','((u32)c0)').replace('(c1)','((u32)c1)')+'Tg* q = c0 ? c0 : c1;','if (q) { z = (Dz*)q; s.cf = z->b5; } else s.cf = 16; Dz* p = z;'),
'x3':('bool b0 = c0 != 0, b1 = c1 != 0; '+CTX.replace('(c0)','(b0)').replace('(c1)','(b1)')+'Tg* q = b0 ? c0 : c1;','if (q) { z = (Dz*)q; s.cf = z->b5; } else s.cf = 16; Dz* p = z;'),
'x4':('u32 b0 = (u32)c0, b1 = (u32)c1; '+CTX.replace('(c0)','(b0)').replace('(c1)','(b1)')+'Tg* q = b0 ? c0 : c1;','if (q) { z = (Dz*)q; s.cf = z->b5; } else s.cf = 16; Dz* p = z;'),
'x5':('int n = 0; '+CTX+'Tg* q = c0; if (c0 == 0) q = c1;','if (q != 0) { s.cf = q->b5; } else s.cf = 16; Tg* p = q; if (p == 0) p = z;'),
}
def mk(k,ty):
  import ni8
  nj1.TGS['A']=T2[k][0]
  o=dict(D,**{n:v[0] for n,v in O.items()}); o['tg']='A'; o['ty']=ty; o['bs']=T2[k][1]
  return build(o)
if __name__=='__main__':
 import mab
 for ty in ('DD','VV','TT'):
  for k in T2:
   mab.F.clear(); mab.C('00b8313c','P2RT',mk(k,ty)); f='build/try/z2.cpp'; open(f,'w').write(mab.F['00b8313c'][0][1])
   o=subprocess.run(['python3','tools/try.py',f,'-d','-O3'],capture_output=True,text=True); o=o.stdout+o.stderr
   R=[l.split(' | ')[1][9:] for l in o.splitlines() if ' | ' in l]
   i=[j for j,l in enumerate(R) if re.match(r'li r\d+,31 ',l)]
   import sweep
   print(ty,k,sweep.one(('00b8313c',1,'',mab.F['00b8313c'][0][1]))[0],[x.split(' #')[0] for x in R[i[0]+1:i[0]+7]] if i else o[-200:])
