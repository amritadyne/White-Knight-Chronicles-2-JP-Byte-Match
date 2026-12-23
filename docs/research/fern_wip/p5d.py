import p5a; from p5a import *
s=C['00fce0c8'][0][1]; C.clear()
i=s.index('static inline u32 hs'); j=s.index('\n',i)
C['00fce0c8']=[(str(k)+w,(s[:i]+h+s[j:]).replace('M* t, u32 k, int v',w)) for w in ('M* t, u32 k, int v','M* t, const char* k, int v') for k,h in enumerate((
 'static inline int hs(const char* k) { int h = 0; int j = 0; char c; while ((c = k[j]) != 0) { h = 31 * h + c; j++; } return h & 0x7fffffff; }',
 'static inline int hs(const char* k) { u32 h = 0; for (int j = 0; k[j] != 0; ++j) h = 31 * h + k[j]; return h & 0x7fffffff; }',
 'static inline int hs(const char* k) { int h = 0; for (int j = 0; char c = k[j]; j++) h = 31 * h + c; return h & 0x7fffffff; }',
 'static inline int hs(const signed char* k) { int h = 0; for (int j = 0; int c = k[j]; j++) h = 31 * h + c; return h & 0x7fffffff; }',
 'static inline int hs(const char* k) { int h = 0; for (int j = 0; k[j] != \'\\0\'; j++) { h = 31 * h + k[j]; } return h & 0x7fffffff; }',
 'static inline int hs(const char* k) { int h = 0; int j = 0; if (k[0]) do { h = 31 * h + k[j]; j++; } while (k[j]); return h & 0x7fffffff; }',
 'static inline int hs(const char* k) { int h = 0; int j = 0; for (;;) { int c = k[j]; if (c == 0) break; h = 31 * h + c; j++; } return h & 0x7fffffff; }',
 'static inline int hs(const char* k) { int h = 0; int j = 0; int c = k[0]; while (c) { h = 31 * h + c; c = k[++j]; } return h & 0x7fffffff; }'))]
C['00fce0c8']=[(l,t.replace('hs((const char*)k)','hs((const signed char*)k)') if 'signed char* k)' in t else t) for l,t in C['00fce0c8']]
if __name__=='__main__':
  flags(HK); go('00fce0c8',C['00fce0c8'],5,3)
