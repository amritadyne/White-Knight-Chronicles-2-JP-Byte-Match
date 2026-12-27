import os,sys,re,itertools
S=os.environ['S']
sys.path.insert(0,S+'/u2')
import tryd
z=open(S+'/u2/last_00b37c68.cpp.b').read(); V=[]
i=z.index('d->bin = (u32)bin_;'); j=z.index(' }\n// as'); H=z[:i]; T=z[j:]
U='d->u200 = u; d->u208 = c->b1 << 4; d->u216 = 0; d->u224 = (u32)g_01550c80_; '
for w20 in ('d->w20 = c->w64; d->h30 = c->w68; d->w20 += 1024; ','d->w20 = c->w64; d->h30 = c->w68; d->h28 = 0; d->w20 += 1024; ','d->w20 = c->w64; d->w24 = 0; d->h28 = 0; d->h30 = c->w68; d->w20 += 1024; '):
 for a in ('d->bin = (u32)bin_; d->sz = ((u32)size_ + 15) >> 4; d->w12 = 0; d->w16 = 1; W d->w24 = 0; d->w32 = 0; d->w36 = 0; d->dl = 152; ','d->bin = (u32)bin_; d->sz = ((u32)size_ + 15) >> 4; d->w12 = 0; d->w16 = 1; d->w32 = 0; d->w24 = 0; d->dl = 152; d->w36 = 0; d->h28 = 0; W','d->w12 = 0; d->w16 = 1; d->bin = (u32)bin_; d->sz = ((u32)size_ + 15) >> 4; d->w32 = 0; d->w24 = 0; W d->dl = 152; d->h28 = 0; d->w36 = 0; ','d->w16 = 1; d->bin = (u32)bin_; d->sz = ((u32)size_ + 15) >> 4; d->w12 = 0; d->w32 = 0; W d->w24 = 0; d->dl = 152; d->h28 = 0; d->w36 = 0; '):
  for o in (0,1,2):
   t=a.replace('W',w20); t=[U+t,t+U,t.replace('d->sz =',U+'d->sz =')][o]
   if 'h28' not in t: t+='d->h28 = 0; '
   V.append(H+t+T)
r=tryd.score('00b37c68',V,['-O3']); print([x[0] for x in r]); m=min(range(len(V)),key=lambda i:r[i][0]); z=V[m]
V=[]
for e in ('E(u64 p, u32 n) { return ((u64)n << 32) | p; }','E(u32 p, u32 n) { return p | ((u64)n << 32); }','E(u64 p, u64 n) { return p | (n << 32); }','E(u64 p, u64 n) { return (n << 32) | p; }','E(const void* p, u32 n) { return (u32)p | ((u64)n << 32); }','E(const void* p, u32 n) { return ((u64)n << 32) | (u32)p; }','E(u32 p, u32 n) { u64 v = p; v |= (u64)n << 32; return v; }','E(u32 p, u32 n) { u64 v = (u64)n << 32; return v | p; }'):
  for s in ('l[3] = E(c->h44, c->h48); l[4] = E(c->h46, c->h50);','{ u32 p = c->h44; l[3] = E(p, c->h48); p = c->h46; l[4] = E(p, c->h50); }','{ u32 q = c->h46, p = c->h44; l[3] = E(p, c->h48); l[4] = E(q, c->h50); }','l[3] = E(c->h44 + 0u, c->h48); l[4] = E(0u + c->h46, c->h50);','{ u32 p = 0; l[3] = E(p + c->h44, c->h48); l[4] = E(p + c->h46, c->h50); }'):
   y=z.replace('l[3] = E(c->h44, c->h48); l[4] = E(c->h46, c->h50);',s); y=re.sub(r'(?<=static inline u64 )E.*',lambda m:e,y)
   if 'void*' in e:
       y=re.sub(r'(?<![64] )\bE\((?!const)([^,()]+|\(u32\)c),',r'E((void*)(\1),',y)
   V.append(y); V.append(y.replace('u64* l = d->l;','Hd* d2 = d; u64* l = d2->l;'))
r=tryd.score('00b37c68',V,['-O3']); print([x[0] for x in r]); m=min(range(len(V)),key=lambda i:r[i][0]); print('; '.join(r[m][1])[:2500]); open(S+'/u2/last_00b37c68.cpp.c','w').write(V[m]); print(V[m][-600:])
