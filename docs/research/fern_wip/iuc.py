from iu2 import *
s=open(S+'/hp/iub.cpp').read(); init('00e7ca30',s)
hd=s[s.index('  Ck* src = '):s.index('  for (;;)')]; print(hd)
B='int rd = 1, wr = 0; Ck* sp = 0;'
P_=['Ck* src = ch[0]; int len = src->m_0; Ck* dst = nk(); ','Ck* src = ch[0]; char* end = src->en(); Ck* dst = nk(); ']
parts={'in':'char* in = src->bg();','end':'char* end = src->en();','out':'char* out = dst->bg();','beg':'char* beg = out;','b0':'char* beg = dst->bg();','o0':'char* out = beg;'}
R=['int rd = 1; int wr = 0; Ck* sp = 0;','int wr = 0; int rd = 1; Ck* sp = 0;','Ck* sp = 0; int rd = 1; int wr = 0;']
HDS=[]
for p in P_:
  E='char* end = (char*)((u32)src + (len + 16)); ' if 'len' in p else ''
  for r in R:
    for bo in ('char* out = dst->bg(); %s char* beg = out;','char* beg = dst->bg(); %s char* out = beg;','%s char* out = dst->bg(); char* beg = out;','%s char* beg = dst->bg(); char* out = beg;','char* out = dst->bg(); char* beg = out; %s'):
      HDS.append('  '+p+'char* in = src->bg(); '+E+bo%r+'\n')
      HDS.append('  '+p+E+bo%r+' char* in = src->bg();\n')
cqn=re.search(r'static inline void cq.*?\n',s).group(0); print(cqn)
CQ2=CQ+['static inline void cq(void* d, const void* s, int n) { const V4* b = (const V4*)s; V4* a = (V4*)d; do { *a++ = *b++; } while (--n > 0); }\n','static inline void cq(void* d, const void* s, int n) { const V4* b = (const V4*)s; V4* a = (V4*)d; for (int i = n - 1; i >= 0; i--) { *a++ = *b++; } }\n','static inline void cq(void* d, const void* s, int n) { const V4* b = (const V4*)s; V4* a = (V4*)d; do { *a = *b; b++; a++; } while (--n > 0); }\n','static inline void cq(void* d, const void* s, int n) { const V4* b = (const V4*)s; V4* a = (V4*)d; do { const V4 v = *b; b++; *a = v; a++; } while (--n > 0); }\n','static inline void cq(void* d, const void* s, int n) { const V4* b = (const V4*)s; V4* a = (V4*)d; int i = 0; do { a[i] = b[i]; } while (++i < n); }\n','static inline void cq(void* d, const void* s, int n) { cqq((V4*)d, (const V4*)s, n); }\n']
s=s.replace(cqn,'static inline void cqq(V4* a, const V4* b, int n) { do { *a++ = *b++; } while (--n > 0); }\n'+cqn)
r=cds('00e7ca30',s,[('hd',hd,HDS),('cq',cqn,CQ2)],secs=100,out='hp/iuc'); show(r,w=170); raw(r,n=0,m=40)
