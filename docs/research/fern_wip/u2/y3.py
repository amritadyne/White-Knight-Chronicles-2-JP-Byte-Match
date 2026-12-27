exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
S9='struct Sn { char z[60]; char m_60[304]; s8 m_364[16]; }; extern "C" { Sn* fn_00a9c84c(int, const char*); void fn_00aa6e64(void*, int, int); }\n'
H=DL+S9
e=EE('sgxsnd.c',1911,'out of bus index (%d)','b')
A='Sn* s = fn_00a9c84c(id, "SetBusLevel"); if (!s) return; '
O=[]
for g in ('if ((u32)b > 3) { %s return; } '%e,'if ((u32)b <= 3) { @ } else { %s }'%e):
 for q in ('if (v < 0) K(0); else if (v > 4096) K(4096); else K(v);','if (v > -1) { if (v > 4096) K(4096); else K(v); } else K(0);','if (v <= -1) K(0); else if (v <= 4096) K(v); else K(4096);','if (v > 4096) K(4096); else if (v < 0) K(0); else K(v);'):
  q=q.replace('K(','fn_00aa6e64(s->m_60, b + 20, ')
  O.append(A+(g.replace('@',q) if '@' in g else g+q))
G('00aa1344','int id, int b, int v','iii',O)
for a,nm,lim,c1,ex,off in (('00aa2440','SetFilterGain','4.0f','16384','v * 4096.0f','34'),('00aa254c','SetFilterFc','24000.0f','24000','v','26'),):
 e=EE('sgxsnd.c',1996,'out of filter index (%d)','i')
 O=[]
 for g in ('if ((u32)i > 3) { %s return; } '%e,):
  for q in ('if (v < L) { if (v < 0.0f) K(0); else K((int)(X)); } else K(C);','if (!(v < L)) K(C); else if (v < 0.0f) K(0); else K((int)(X));','if (v < L) { if (!(v < 0.0f)) K((int)(X)); else K(0); } else K(C);','if (v >= L) K(C); else if (v < 0.0f) K(0); else K((int)(X));','if (v < 0.0f) K(0); else if (v < L) K((int)(X)); else K(C);'):
   O.append('Sn* s = fn_00a9c84c(id, "%s"); if (!s) return; '%nm+g+q.replace('X',ex).replace('L',lim).replace('C',c1).replace('K(','fn_00aa6e64(s->m_60, i + %s, '%off))
 G(a,'int id, int i, float v','iif',O)
