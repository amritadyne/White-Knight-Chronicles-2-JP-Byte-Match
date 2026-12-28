from hv1 import *; import itertools
s=open(S+'/hp/jz2a.cpp').read(); init('00e01db4',s)
F=re.search(r'const float.*?= .*?&u;',s).group(0)
cv=s[s.index('static inline void cv('):s.index('void Ph::f')]
J=[]
B=['o[0] = (int)f[0]; o[1] = (int)f[1]; o[2] = (int)f[2]; o[3] = (int)f[3];','for (int i = 0; i < 4; i++) o[i] = (int)f[i];','const float a = f[0]; o[0] = (int)a; const float b = f[1]; o[1] = (int)b; const float c = f[2]; o[2] = (int)c; const float d = f[3]; o[3] = (int)d;']
Fd=[('struct F4 { float f[4]; };','F4& r = *(F4*)&u;','r.f'),('union UQ { V4 q; float f[4]; };','UQ& r = *(UQ*)&u;','r.f'),('union UQ { V4 q; float f[4]; };','UQ* const r = (UQ*)&u;','r->f'),('','const float (&r)[4] = (const float (&)[4])u;','r'),('','const float* r = (const float*)&u;','r')]
for (a,(d,r,e)),(b,bd) in itertools.product(enumerate(Fd),enumerate(B)):
  for m in range(3):
    t=s.replace(F,r)
    if m==0:
      ty={0:'F4& R',1:'UQ& R',2:'UQ* R',3:'const float (&R)[4]',4:'const float* R'}[a]; acc=e.replace('r','R',1)
      c='static inline void cv(int* o, %s) { %s }\n'%(ty,re.sub(r'\bf\[',acc+'[',bd)); t=t.replace(cv,d+'\n'+c).replace('cv(m_48, f)','cv(m_48, r)').replace('cv(m_64, f)','cv(m_64, r)')
    else:
      c='#define CV(o) { %s }\n'%re.sub(r'\bf\[',e+'[',bd); 
      if '\n' in c[:-1]: continue
      t=t.replace(cv,d+'\n'+c).replace('cv(m_48, f)','CV(m_48)').replace('cv(m_64, f)','{ int* p = m_64; CV(p) }' if m==2 else 'CV(m_64)')
      if m==2: t=t.replace('CV(m_48)','{ int* p = m_48; CV(p) }')
    J.append((t,(a,b,m)))
R=ev(J,out='hp/ka1',top=6); raw(open(S+'/hp/ka1.cpp').read(),n=0,m=70)
