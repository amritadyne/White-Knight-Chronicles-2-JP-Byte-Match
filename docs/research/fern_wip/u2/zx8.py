s=open(__import__('os').environ['S']+'/u2/zx7.py').read().split('r,D=')[0]; exec(s)
b=V[2]; V=[]
for kt in ('u16','u32'):
 for c2 in ('u16 c = s + i * 8 + b; u32 m = 1 << b;','u32 m = 1 << b; u16 c = s + i * 8 + b;'):
  for idx in ('o[k]','*(o + k)'):
   x=b.replace('u32 k = 0','%s k = 0'%kt).replace('u16 c = s + i * 8 + b; u32 m = 1 << b;',c2).replace('o[k]',idx).replace('(u16)k',kt=='u16' and 'k' or '(u16)k')
   V.append(x); V.append(x.replace('else { *o = 0xffff; *cnt = 1; }','else { o[0] = 0xffff; *cnt = 1; }')); V.append(x.replace('if (!p) return;','if (p) {').replace('*cnt = 1; } }','*cnt = 1; } } }')); V.append(x.replace('*o = 0xffff; *cnt = 1;','*cnt = 1; *o = 0xffff;'))
r,D=bat.score('00a457f0',V,fl=['-O2']); print(r); k=r.index(min(r)); bat.show('00a457f0',D[k],700); open(S+('/gm/u2_' if not r[k] else '/keep/hj_')+'00a457f0.cpp','w').write(V[k])
