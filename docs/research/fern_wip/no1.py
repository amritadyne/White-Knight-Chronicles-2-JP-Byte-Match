import nm3,nm9,re; from nn9 import *
z=open(os.environ['S']+'/keep/00b7578c_24.cpp').read(); z=z.replace('extern "C" int fn_00b75f94(u64, u64, u64, u64, u16, u16);',st(0,'fn_00b75f94',['u64','u64','u32','u32','u16','u16']))
i=z.index('else { W4 w; ')+5; j=z.index('} while',i); j=z.index('; }',j)+3
F.clear()
TK={"ab":"a = w.s.b; b = w.s.a; w.s.b = 0; w.s.a = 0; w.s.c = 0;"}
R="if (R) { w.s.c += n; a = 0; b = 0; }"; TKs=TK["ab"]
for rt in ('bool','u32'):
 for sig in ('volatile u64* p, u16 m, u32 n, u16& a, u16& b','volatile u64* p, u32 m, u32 n, u16& a, u16& b','volatile u64* p, PE e, u32 n, u16& a, u16& b'):
  for cond in ('m & w.s.b','(m & w.s.b) != 0'):
   for rr in ('b | a','a | b','a || b'):
    for ord_ in ('if (C) { T } else X','if (!(C)) { X } else { T }'):
     for lp in ('while (!an(&q->st, M, n, a, b)) ;','do {} while (!an(&q->st, M, n, a, b));'):
      fn='static inline %s an(%s) { W4 w; w.v = __ldarx(p); %s return __stdcx(p, w.v)%s; }\n'%(rt,sig,ord_.replace('C',cond,1).replace(' T ',' '+TKs+' ').replace('X',R.replace('(R)','(%s)'%rr)),' != 0' if rt=='bool' else '')
      if 'PE' in sig: fn=fn.replace('m &','e->h264 &')
      C('00b7578c','P1QjP1E',z[:i].replace('void f(',fn+'void f(')+'{ '+lp.replace('M','e' if 'PE' in sig else 'e->h264')+' }'+z[j:])
if __name__=='__main__': par('00b7578c',F['00b7578c'])
