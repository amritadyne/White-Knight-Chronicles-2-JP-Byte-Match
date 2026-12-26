import nn4; from nn4 import *
A=[body(s).replace('if (fl)','if (@fl)').replace('if (!fl)','if (fl)').replace('@','!') for l,s in F['00b76130']]
F.clear()
C('00b76130','yyPjyi',*[b for b in A if 'f(u64 q' in b]); C('00b76130','P1QS0_Pjyi',*[b for b in A if 'f(Q* q' in b])
P=[]
Hh=H+'struct R { u8 z[128]; u64 d[256]; };\n'
W=['((R*)t)->d[i] = %s;','*(u64*)((u32)t + 128 + i * 8) = %s;']
for sg in ('u32 q_, u32 t_, u64 a, u16 b, u16 c, u16 d','Q* q_, R* t_, u64 a, u16 b, u16 c, u16 d','u64 q_, u64 t_, u64 a, u16 b, u16 c, u16 d'):
 pass
CALL='fn_00b75ba0(%s, %s, &i, %d, &x, &y)'
for w in W[:1]:
 for dc in ('u32 x, y, i; u64 bk[N];','u32 i, x, y; u64 bk[N];','u32 i, y, x; u64 bk[N];'):
  for N in (2,):
   for ty in (('Q*','R*'),('u32','u32'),('u64','u64')):
    for a3 in ('u32',):
     for a4 in ('u16','u32'):
      d=dc.replace('N',str(N))
      ww=w.replace('((R*)t)','((R*)(u32)t)') if ty[0]=='u64' else w
      q,t=('q','t') if ty[0]=='u64' else ('(u32)q','(u32)t')
      A3='(u32)a' if a3!='u64' else 'a'
      P.append((ty[0],a3,a4,Hh+'extern "C" int fn_00b759a4(u64, u64, u32, u32, u64, u16, u16);\nint f(%s q, %s t, %s a, u32 e, %s c, %s g) { %s fn_0105b008(bk); int r = %s; if (r) return r; %s r = %s; if (r) return r; fn_00b759a4(%s, %s, x, y, e, c, g); __lwsync(); %s return fn_01059508(%s); }'%(ty[0],ty[1],a3,a4,a4,d,CALL%(q,t,0),ww%'10',CALL%(q,t,1),t,A3,ww%('(%s & ~7ULL)'%A3),q)))
M={'Q*':'P1QP1R','u32':'jj','u64':'yy'};M3={'u32':'j','u64':'y','void*':'Pv'};M4={'u16':'tt','u32':'jj'}
import collections; D=collections.defaultdict(list)
for a,b,c,s in P: D[M[a]+M3[b]+'j'+M4[c]].append(s)
for k,v in D.items(): C('00b75f94',k,*v)
if __name__=='__main__': main()
