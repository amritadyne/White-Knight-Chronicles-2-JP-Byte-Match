exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
import itertools
O=[]
C=['if (x < -6144) { h = 0; l = 128; } else { X }','int h = 0, l = 128; if (x >= -6144) { X }']
for tb in ('extern short g_0141b85c_[]; extern int g_0141b6d8_[];','extern const short g_0141b85c_[]; extern const int g_0141b6d8_[];'):
 for d in ('int x = c; ','','int x = c; int h, l; ','int h, l; '):
  for X in ('if (x > 6144) x = 6144; int n = ABS(x); l = n & 127; h = n >> 7; if (x < 0) { l = 128 - l; h = 48 - h; } else { l += 128; h += 48; }','if (x > 6144) x = 6144; int n = ABS(x); int a = n & 127, b = n >> 7; if (x >= 0) { l = a + 128; h = b + 48; } else { l = 128 - a; h = 48 - b; }','if (x > 6144) x = 6144; int n = ABS(x); int a = n & 127, b = n >> 7; if (x < 0) { l = 128 - a; h = 48 - b; } else { l = a + 128; h = b + 48; }','int s = x > 6144 ? 6144 : x; int n = ABS(s); int a = n & 127, b = n >> 7; if (s < 0) { l = 128 - a; h = 48 - b; } else { l = a + 128; h = b + 48; }'):
   for c in C+['if (x < -6144) { l = 128; h = 0; } else { X }','int l = 128, h = 0; if (x >= -6144) { X }']:
    if ('int h' in d)==('int h' in c or 'int l' in c): continue
    for ab in ('__builtin_abs','ab'):
     for r in ('return g_0141b85c_[l] * g_0141b6d8_[h] >> 12;','return (g_0141b6d8_[h] * g_0141b85c_[l]) >> 12;','int s_ = g_0141b85c_[l]; return s_ * g_0141b6d8_[h] >> 12;'):
      b=d+c.replace('X',X).replace('ABS',ab)+' '+r
      if 'x = c' not in d: b=re.sub(r'\bx\b','c',b)
      O.append((tb+'\nstatic inline int ab(int v) { return v < 0 ? -v : v; }\n',b))
G('00aa4d84','int c','i',O,'int',w=900)
G('00aa4d84','s16 c','s',O[:80],'int',w=200)
O=[]
for t in ('int','u32','s16','u16','s64'):
 O+=[('static inline %s q(int k) { %s }\n'%(t,b),'return q(k);') for b in ('if (k == 5) return 6; if (k == 6) return 1536; if (k == 3) return 28; return 1;','switch (k) { case 5: return 6; case 6: return 1536; case 3: return 28; default: return 1; }','return k == 5 ? 6 : k == 6 ? 1536 : k == 3 ? 28 : 1;')]
 O+=[('',b.replace('int r',t+' r')) for b in ('int r; if (k == 5) r = 6; else if (k == 6) r = 1536; else if (k == 3) r = 28; else r = 1; return r;','int r = 6; if (k != 5) { r = 1536; if (k != 6) { r = 1; if (k == 3) r = 28; } } return r;','int r = 1; if (k == 5) r = 6; else if (k == 6) r = 1536; else if (k == 3) r = 28; return r;','if (k == 5) return 6; if (k == 6) return 1536; int r = 1; if (k == 3) r = 28; return r;','if (k == 5) goto a; if (k == 6) goto b; if (k == 3) goto c; return 1; a: return 6; b: return 1536; c: return 28;','if (k == 5) return 6; else if (k == 6) return 1536; else if (k != 3) return 1; return 28;')]
O+=[('enum E { A = 3, B = 5, C = 6 };\n',b) for b in ('switch ((E)k) { case B: return 6; case C: return 1536; case A: return 28; } return 1;',)]
O+=[('static inline int sz(int k, int c) { %s }\n'%b,'return sz(k, 1);') for b in ('if (k == 5) return 6; if (k == 6) return 1536; if (k == 3) return 28 * c; return c;','if (k == 5) return 6 * c; if (k == 6) return 1536 * c; if (k == 3) return 28 * c; return 1 * c;')]
G('00aa509c','int k','i',O,'int',w=500); G('00aa509c','u32 k','j',O,'int',w=300)
O=[]
L='static inline u32 le(u32 x) { return (x << 24) | ((x << 8) & 0xff0000) | ((x >> 8) & 0xff00) | (x >> 24); }\n'
for hs in ('struct Hd { char z[8]; u8 m_8, m_9; char z1[6]; u32 m_16, m_20; char z2[20]; u32 m_44; };',):
 for d in ('int d = c > 2 ? 637 : 256;','int d = 256; if (c > 2) d = 637;','int d; if (c <= 2) d = 256; else d = 637;','int d = c <= 2 ? 256 : 637;','int d = dl(c);'):
  for c in ('int c = h->m_9; ','u8 c = h->m_9; ','const int c = h->m_9; ',''):
   for g in ('if (h->m_8 != 6 || n < 0) return -1; ','if (h->m_8 != 6) return -1; if (n < 0) return -1; '):
    for st in ('fn','stub'):
     for t in ('int','u8'):
      for tl in ('int m = CALL; D if (n + d > m) n = m - d; return n;','int m = CALL; D return n + d > m ? m - d : n;','D int m = CALL; if (n + d > m) n = m - d; return n;'):
       b=g+c+tl.replace('D ',d+' ').replace('CALL','%s_00aa4f48(6, c, le(h->m_16), le(h->m_20), 0, le(h->m_44))'%st)
       if not c: b=re.sub(r'\bc\b','h->m_9',b)
       O.append((L+hs+'\nstatic inline int dl(int c) { if (c > 2) return 637; return 256; }\n'+(stub('int','stub_00aa4f48','int, %s, int, int, int, int'%t) if st=='stub' else 'extern "C" int fn_00aa4f48(int, %s, int, int, int, int);\n'%t),b))
G('00aa50d4','Hd* h, int n','P2Hdi',O,'int',w=600)
