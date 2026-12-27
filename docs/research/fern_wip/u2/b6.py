exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
t=open(S+'/u2/b5.py').read(); exec(t[t.index("O=[]\nL4811"):t.index("G('00a89220'")])
O2=[]
for h,b in O:
  if 'extern Gv g_01534ce0_;' not in h: continue
  O2.append((h,'Gv* g = &g_01534ce0_; '+b.replace('g_01534ce0_','(*g)')))
  O2.append((h,'Gv& g = g_01534ce0_; '+b.replace('g_01534ce0_','g')))
  O2.append((h.replace('volatile int m_4','int m_4')+'#define V4 (*(volatile int*)&g_01534ce0_.m_4)\n',b.replace('g_01534ce0_.m_4 ','V4 ')))
  O2.append((h.replace('volatile int m_4','int m_4')+'static inline int gs() { return *(volatile int*)&g_01534ce0_.m_4; }\n',b.replace('g_01534ce0_.m_4 ','gs() ')))
G('00a89220','int k, int n','ii',O2,'int',w=1200)
