import os,re,itertools; S=os.environ['S']; from kp import *
s=open(S+'/l99b8c.cpp').read(); s2=open(S+'/l981c0.cpp').read(); h=open(S+'/inc/wkc2_gstring.h').read()
L=['u32 k = m_n - off; if (k < n) n = k;','if (m_n - off < n) n = m_n - off;']
MV={'':None,'nb':'extern "C" void* mm_x(void*, const void*, sz) __asm__("fn_00b9148c");','nbt':'extern "C" void* mm_x(void*, const void*, sz) throw() __asm__("fn_00b9148c");'}
A=[('','my() + off'),('E* a = my() + off; ','a'),('E* a = my(); a += off; ','a'),('','off + my()'),('','&my()[off]')]
B=[('const E* b = my(); b += off; ','b + n'),('const E* b = my(); b += off; b += n; ','b'),('u32 b = (u32)my(); b += off; ','(const E*)(b + n)'),('u32 b = (u32)my(); b += off; b += n; ','(const E*)b'),('u32 b = off; b += n; ','my() + b'),('const E* b = my(); b = b + off; const E* c = b + n; ','c'),('const E* b = my(); b = b + off; ','n + b'),('const E* b = my() + off; const E* c = b; c += n; ','c'),('const E* b = my(); ','b + off + n'),('const E* b = my(); ','(b += off) + n'),('','my() + off + n')]
B+=[('','n + (my() + off)'),('const E* b = my() + off + n; ','b'),('const E* b = n + (my() + off); ','b')]
M=[]
for a,b in itertools.product(A,B):
  M.append(a[0]+b[0]+'mm_x(%s, %s, m_n - off - n);'%(a[1],b[1]))
  if a[0] and b[0]: M.append(b[0]+a[0]+'mm_x(%s, %s, m_n - off - n);'%(a[1],b[1]))
W=['if (0 < n) { %s u32 s = m_n - n; eos(s); }','if (0 < n) { %s eos(m_n - n); }']
def mk(s,L_,m,w,d):
  e='Bs& erasg(u32 off = 0, u32 n = (u32)-1) { if (m_n < off) ((Xb*)this)->xran(); '+L_+' '+w%m+' return *this; }\n'
  hh=h.replace('  Bs& assigng(',e+'  Bs& assigng(',1); x=hh.index('Bs& assigng('); hh=hh[:x]+hh[x:].replace('erase((u32)(o + k)), erase(0, o)','erasg((u32)(o + k)), erasg(0, o)',1)
  hh=hh.replace('template <class E> struct Bs' if 'template <class E> struct Bs' in hh else 'typedef __SIZE_TYPE__ sz;\n',(d+'\ntemplate <class E> struct Bs') if 'template <class E> struct Bs' in hh else 'typedef __SIZE_TYPE__ sz;\n'+d+'\n',1)
  return s.replace('#include "wkc2_gstring.h"\n',hh)
K=[(0,m,1,'nbt') for m in range(len(M))]
for ad,sy,ss in (('00bb9b8c','_ZN7Lc_loc2C1ERKS_PKci',s),('00bb81c0','_ZN6Lf_locC1EiPKc',s2)):
  J=[(mk(ss,L[l],M[m],W[w],MV[d]),(l,m,w,d)) for l,m,w,d in K]
  R=run(ad,sy,J,['-O2']); print([(x[0],J[x[2]][1],M[J[x[2]][1][1]] if x[0]<11 else '') for x in R][:12]); open(S+'/w_%s.cpp'%ad,'w').write(J[R[0][2]][0])
  for j in J:
    if j[1][1] in (28,54,29): open(S+'/w_%s_%d.cpp'%(ad,j[1][1]),'w').write(j[0])
