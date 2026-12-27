exec(open(__import__('os').environ['S']+'/u2/qh1.py').read().split("s=open(S+'/gm/u2_00b33d60")[0])
print(bat.score('00b5d9c0',[open(S+'/gm/o3_00b5d9c0.cpp').read()],fl=['-O3']))
for a in ('00b5eb54','00b5ed70'):
 s=open(S+'/tym/p2_%s.cpp'%a).read(); V=[]
 s=re.sub(r'inline void add\(.*?\); inline void add\(.*?\);','',s); s=re.sub(r'(?m)^inline void Qq::add.*\n','',s)
 m0=re.search(r'inline void\* al\((s8|u8) k\) \{.*?\} \};',s)[0]
 for ap in ('int k','u32 k','s8 k','u8 k'):
  for bd in ('u32 e = pos + k; if (e < cap) { void* r = (void*)(pos + base); pos = e; return r; } return 0;','void* r = 0; u32 e = pos + k; if (cap > e) { r = (void*)(pos + base); pos = e; } return r;','u32 r = 0; u32 e = pos + k; if (cap > e) { r = pos + base; pos = e; } return (void*)r;','u32 p = pos; u32 e = p + k; if (cap <= e) return 0; pos = e; return (void*)(p + base);','u32 r = 0; if (pos + k < cap) { r = pos + base; pos += k; } return (void*)r;','void* r = 0; if (cap > pos + k) { r = (void*)(pos + base); pos += k; } return r;'):
   z=s.replace(m0,'inline void* al(%s) { %s } };'%(ap,bd))
   V.append(z)
   mm=re.search(r'R3 w = r; Tt\* t.*?t->b = w\.p;',z)[0]
   V.append(z.replace(mm,'R3 w = r; Tt* t = (Tt*)o->al(12); u32 h = fn_00b63da8(s); t->a = h; t->b = w.p; t->c = w.q;'))
   V.append(z.replace(mm,'R3 w = r; Tt* t = (Tt*)o->al(12); t->a = fn_00b63da8(s); t->b = w.p; t->c = w.q;'))
 V=[v.replace('->c = w.q','->c = (u32)w.q') for v in V]
 go(a,V,'u2_%s.cpp'%a)
