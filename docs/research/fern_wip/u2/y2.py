exec(open(__import__('os').environ['S']+'/u2/base7.py').read())
e1=EE('sgxsnd.c',1996,'out of filter index (%d)','i'); e2=EE('sgxsnd.c',2039,'unknown fileter mode (%d)\\n','m')
h=DL+'struct Sn { char z[60]; char m_60[508]; s8 m_568[4]; } __attribute__((aligned(16))); extern "C" Sn* fn_00a9c84c(int, const char*);\n'+stub('void','stub_00aa6dcc','void*, int')
A='Sn* s = fn_00a9c84c(id, "SetFilterMode"); if (!s) return; '
O=[]
BD='s->m_568[i] = m; stub_00aa6dcc(s->m_60, i + 26);'
for g in ('if ((u32)i > 3) { %s return; } '%e1,'switch (i) { case 0: case 1: case 2: case 3: break; default: %s return; } '%e1):
  O.append((h,A+g+'switch (m) { '+' '.join('case %d: %s break;'%(k,BD) for k in range(5))+' default: %s }'%e2))
  O.append((h,A+g+'switch (m) { '+' '.join('case %d: %s break;'%(k,BD.replace('= m','= %d'%k)) for k in range(5))+' default: %s }'%e2))
  O.append((h,A+g+'switch (m) { '+' '.join('case %d:'%(k) for k in range(5))+BD+' break; default: %s }'%e2))
  O.append((h,A+g+'if ((u32)m > 4) { %s return; } '%e2+BD))
  O.append((h,A+g+'if ((u32)m <= 4) { %s } else { %s }'%(BD,e2)))
  O.append((h,A+g+'if ((u32)m > 4) { %s } else { %s }'%(e2,BD)))
G('00a9f080','int id, int i, int m','iii',O)
t=open(S+'/u2/y1.py').read(); i=t.index("for a,nm,lim"); j=t.index("H=DL+stub('int','stub_00aa150c'")
exec(t[t.index("S9="):t.index("e=EE")]); 
Oc=[]
G0=G
def G(a,sg,m,O,**k):
  sc,D=bat.score(a,['#include "wkc2.h"\n'+H+'void f(%s) { %s }\n// as ._Z1f%s %s\n'%(sg,b,m,a) for b in O]); print(a,sc); bat.show(a,D[3],900)
exec(t[i:j].replace("('00aa2440'","('00aa2440'"))
