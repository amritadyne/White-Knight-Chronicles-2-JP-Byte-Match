exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
t=open(S+'/u2/b5.py').read(); exec(t[t.index("O=[]\nL4811"):t.index("G('00a89220'")])
O2=[]
for h,b in O:
  for v in (0,1,2,3):
   h2=h
   if v&1: h2=h2.replace('int m_484;','volatile int m_484;')
   if v&2: h2=h2.replace('int m_8688;','volatile int m_8688;')
   O2.append((h2,b)); O2.append((h2,b.replace('(void*)((u32)&g_01534ce0_ + 496)','(void*)((u32)&g_01534ce0_.m_0 + 496)')))
G('00a89220','int k, int n','ii',O2,'int',w=1200)
