exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
import itertools
O=[]
L='static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\n'
for hs in ('struct Hd { char z[8]; u8 m_8; s8 m_9; char z1[6]; u32 m_16, m_20; char z2[20]; u32 m_44; };',):
 for d in ('int d = c > 2 ? 637 : 256;','int d = 256; if (c > 2) d = 637;','int d; if (c <= 2) d = 256; else d = 637;','int d = c <= 2 ? 256 : 637;','int d = dl(c);'):
  for c in ('int c = h->m_9; ','s8 c = h->m_9; ','const int c = h->m_9; ',''):
   for g in ('if (h->m_8 != 6 || n < 0) return -1; ','if (h->m_8 != 6) return -1; if (n < 0) return -1; '):
    for st in ('fn','stub'):
     for t in ('int','s8'):
      for tl in ('int m = CALL; D if (n + d > m) n = m - d; return n;','int m = CALL; D return n + d > m ? m - d : n;','D int m = CALL; if (n + d > m) n = m - d; return n;'):
       b=g+c+tl.replace('D ',d+' ').replace('CALL','%s_00aa4f48(6, c, le(h->m_16), le(h->m_20), 0, le(h->m_44))'%st)
       if not c: b=re.sub(r'\bc\b','h->m_9',b)
       O.append((L+hs+'\nstatic inline int dl(int c) { if (c > 2) return 637; return 256; }\n'+(stub('int','stub_00aa4f48','int, %s, int, int, int, int'%t) if st=='stub' else 'extern "C" int fn_00aa4f48(int, %s, int, int, int, int);\n'%t),b))
G('00aa50d4','Hd* h, int n','P2Hdi',O,'int',w=600)
