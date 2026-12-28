import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n781 import *; import n776
J=[(AI(ch('a','1','0','D',n)),'%03d'%n) for n in range(362,382)]
r=run(A,SY,J,['-O2']); print(' '.join('%s:%s'%(x[1],x[0]) for x in sorted(r,key=lambda x:x[1])))
B=AI(ch('a','1','0','D',int(r[0][1]))); open(S+'/ng_%s.cpp'%A,'w').write(B)
D=n776.H; U0='int getifld(char* a, Ii_0103d110& f, Ii_0103d110& l, u32 fl, const Lo& lo) const'; U1='Ng_0103d110::'+U0.replace('int ','int ',1)[4:]
X={'0':lambda t:t}
def sg(p,s,pre=''):
  def f(t):
    t=t.replace(U0,'int getifld('+p+') const').replace('int Ng_0103d110::getifld(char* a, Ii_0103d110& f, Ii_0103d110& l, u32 fl, const Lo& lo) const {','int Ng_0103d110::getifld('+p+') const {'+pre)
    return t.replace(SY,s)
  return f
X['cf']=sg('char* a, Ii_0103d110& f, Ii_0103d110& l, int fl, const Lo& lo',SY.replace('S2_jRK','S2_iRK'))
X['ptr']=sg('char* a0, Ii_0103d110& f, Ii_0103d110& l, u32 fl, const Lo& lo',SY,' char* a = a0;')
X['ptc']=sg('char* a0, Ii_0103d110& f, Ii_0103d110& l, u32 fl, const Lo& lo',SY,' char* const a = a0;')
X['fr']=sg('char* a, Ii_0103d110& f0, Ii_0103d110& l, u32 fl, const Lo& lo',SY,' Ii_0103d110& f = f0;')
X['lr']=sg('char* a, Ii_0103d110& f, Ii_0103d110& l0, u32 fl, const Lo& lo',SY,' Ii_0103d110& l = l0;')
X['por']=lambda t: t.replace('  char* p = a;\n','').replace('  if (f.eq(l)) ;','  char* p = a;\n  if (f.eq(l)) ;')
X['pend']=lambda t: t.replace('  pad_(fl);\n','').replace('  char* p = a;\n','  pad_(fl);\n  char* p = a;\n') 
X['pad0']=lambda t: t.replace('  pad_(fl);\n','').replace('  const Pf_0103d110& pf','  pad_(fl);\n  const Pf_0103d110& pf')
X['pada']=lambda t: t.replace('  pad_(fl);\n','  pad_((u32)a);\n')
X['padp']=lambda t: t.replace('  pad_(fl);\n','').replace('  char* p = a;\n','  char* p = a;\n  pad_((u32)p);\n')
X['padf']=lambda t: t.replace('  pad_(fl);\n','  pad_((u32)&f);\n')
X['pad0f']=lambda t: t.replace('  pad_(fl);\n','').replace('  const Pf_0103d110& pf','  pad_((u32)&f);\n  const Pf_0103d110& pf')
X['e31']=lambda t: t.replace('for (char* const e = &a[31]; ','char* const e = &a[31];\n  for (; ')
X['e31b']=lambda t: t.replace('for (char* const e = &a[31]; ','for (; ').replace('p < e','p < &a[31]')
X['pf']=lambda t: t.replace('else if (!sd) p = a;','else if (!sd) p = &a[0];')
X['pp']=lambda t: t.replace("*p++ = '0'","*p = '0', ++p")
J=[]
for k in X:
  t=X[k](B); y=re.search(r'// as \.(\S+)',t).group(1); q=run(A,y,[(t,k)],['-O2']); print(k,q[0][:2])
