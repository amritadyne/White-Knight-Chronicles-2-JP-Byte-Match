import os,re,itertools
src=open(os.environ['S']+'/u2/qz3.py').read(); exec(src[:src.index("s=open(S+'/best/00b5c894")])
V=[]
D='struct R { u32 b, x4, e, w, x16; u32* rp; u32 x24, rc, busy, sz; };\n'
TA=['static inline u32 ta(R* r, u32 b, u32 e, u32 w, u32 rd, u32 n) { if (e - w > n) { if (w >= rd || rd - w > n) return w; } else if (w < rd) { if (rd - w > n) return w; } else if (rd - b > n) { r->w = b; return b; } return 0; }',
'static inline u32 ta(R* r, u32 b, u32 e, u32 w, u32 rd, u32 n) { if (e - w > n) { if (w < rd && rd - w <= n) return 0; return w; } if (w >= rd) { if (rd - b > n) { r->w = b; return b; } return 0; } if (rd - w > n) return w; return 0; }',
'static inline u32 ta(R* r, u32 b, u32 e, u32 w, u32 rd, u32 n) { u32 p = 0; if (e - w > n) { if (w >= rd || rd - w > n) p = w; } else if (w < rd) { if (rd - w > n) p = w; } else if (rd - b > n) { r->w = b; p = b; } return p; }',
'static inline u32 ta(R* r, u32 b, u32 e, u32 w, u32 rd, u32 n) { if (e - w <= n) { if (w >= rd) { if (rd - b <= n) return 0; r->w = b; return b; } if (rd - w <= n) return 0; return w; } if (w < rd && rd - w <= n) return 0; return w; }',
'static inline u32 ta(R* r, u32 b, u32 e, u32 w, u32 rd, u32 n) { if (e - w <= n) { if (w < rd) { if (rd - w > n) return w; return 0; } if (rd - b > n) { r->w = b; return b; } return 0; } if (w >= rd) return w; if (rd - w > n) return w; return 0; }']
C='ta(r, b, e, w, rd, n)'
for t in TA:
 for ld in ('u32 e = r->e, w = r->w, b = r->b, rd = r->rc; u32* q = r->rp; ','u32 w = r->w, e = r->e; u32* q = r->rp; u32 b = r->b, rd = r->rc; ','u32 b = r->b, e = r->e, w = r->w; u32* q = r->rp; u32 rd = r->rc; '):
  for rf in ('rd = *q; r->rc = rd; ','r->rc = *q; rd = r->rc; '):
   for rl in ('r->rc = *q; ',):
    for m in ('u32 p = CC; if (p) goto ok; RF p = CC; if (p) goto ok; RL return 0; ok: r->sz = n; r->busy = 1; return (void*)p;',
     'u32 p = CC; if (!p) { RF p = CC; if (!p) { RL return 0; } } r->busy = 1; r->sz = n; return (void*)p;',
     'u32 p = CC; if (!p) { RF p = CC; } if (p) { r->busy = 1; r->sz = n; } else { RL } return (void*)p;',
     'u32 p; for (int i = 0; i < 2; i++) { p = CC; if (p) { r->busy = 1; r->sz = n; return (void*)p; } RF } return 0;',
     'u32 p = CC; if (!p) { RF p = CC; if (!p) { RL p = 0; goto end; } } r->busy = 1; r->sz = n; end: return (void*)p;'):
     V.append('#include "wkc2.h"\n'+D+t+'\nvoid* f(R* r, u32 n) { if (r->busy) __asm__ volatile ("tw 31,1,1"); '+ld+m.replace('CC',C).replace('RF ',rf).replace('RL ',rl)+' }\n// as ._Z1fP1Rj 00b3f180\n')

print('----')
W=[]
for v in V:
    W.append(v); W.append(v.replace('__asm__ volatile ("tw 31,1,1");','__asm__ volatile ("tw 31,1,1"); ').replace('static inline u32 ta(R* r,','static inline char* ta(R* r,').replace('return w;','return (char*)w;').replace('return b;','return (char*)b;').replace('p = w;','p = (char*)w;').replace('p = b;','p = (char*)b;').replace('u32 p','char* p').replace('char* p, ','u32 p, '))
for fl in (['-O2'],['-O3'],['-O2','-fno-exceptions'],['-Os']):
    r,D=bat.score('00b3f180',W,fl=fl); o=sorted(range(len(r)),key=lambda i:r[i])[:3]; print(fl,[(i,r[i]) for i in o])
bat.show('00b3f180',D[o[0]],100)
r,D=bat.score('00b3f180',W,fl=['-O3']); i=r.index(0); open(S+'/gm/o3_00b3f180.cpp','w').write(W[i])
