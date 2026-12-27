import os,sys,re
S=os.environ['S']
sys.path.insert(0,S+'/u2')
import tryd
z=open(S+'/u2/last_00b37c68.cpp').read(); V=[]
def chain(z,mode):
    z=z.replace('E(p + c->h20, ','E(p + c->h20, ')
    for a,b in (('h32','h34'),('h38','h40')):
        i=z.index('= E(p, c->%s);'%a); j0=z.rfind(' l[',0,i); j=z.index('}',i); seg=z[j0:j]; n=int(re.search(r'l\[(\d+)\]',seg)[1]); c={'h32':'h36','h38':'h42'}[a]
        if mode==0: new=' l[%d] = E(p, c->%s); u32 p2 = p + c->%s; l[%d] = E(p2, c->%s); u32 p3 = p2 + c->%s; l[%d] = E(p3, c->%s); '%(n,a,a,n+1,b,b,n+2,c)
        if mode==1: new=' u32 p2 = p + c->%s; u32 p3 = p2 + c->%s; l[%d] = E(p, c->%s); l[%d] = E(p2, c->%s); l[%d] = E(p3, c->%s); '%(a,b,n,a,n+1,b,n+2,c)
        if mode==2: new=' l[%d] = E(p, c->%s); p += c->%s; l[%d] = E(p, c->%s); p += c->%s; l[%d] = E(p, c->%s); '%(n,a,a,n+1,b,b,n+2,c)
        z=z[:j0]+new+z[j:]
    return z
for m in (0,1,2):
  y=chain(z,m)
  for s in ('l[3] = E(c->h44, c->h48); l[4] = E(c->h46, c->h50);','{ u32 p = c->h44; l[3] = E(p, c->h48); u32 q = c->h46; l[4] = E(q, c->h50); }','{ u32 p = c->h44, q = c->h46; l[3] = E(p, c->h48); l[4] = E(q, c->h50); }','{ int p = c->h44, q = c->h46; l[3] = E(p, c->h48); l[4] = E(q, c->h50); }','l[3] = E((int)c->h44, c->h48); l[4] = E((int)c->h46, c->h50);'):
   for h in ('u16 h32, h34, h36, h38, h40, h42, h44, h46, h48, h50, h52, h54;',):
    y2=y.replace('l[3] = E(c->h44, c->h48); l[4] = E(c->h46, c->h50);',s); V.append(y2)
    V.append(re.sub(r'static inline u64 E.*','static inline u64 E(u32 p, u32 n) { return (u64)p | ((u64)n << 32); }',y2)); V.append(re.sub(r'static inline u64 E.*','static inline u64 E(u32 p, u32 n) { return ((u64)n << 32) | (u64)p; }',y2))
    V.append(re.sub(r'static inline u64 E.*','static inline u64 E(int p, int n) { return ((u64)(u32)n << 32) | (u32)p; }',y2))
r=tryd.score('00b37c68',V,['-O3']); print([x[0] for x in r]); m=min(range(len(V)),key=lambda i:r[i][0]); print('; '.join(r[m][1])[:2200]); open(S+'/u2/last_00b37c68.cpp.b','w').write(V[m]); print(V[m][-1900:])
