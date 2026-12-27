import os,re,itertools
t=open(os.environ['S']+'/u2/g1.py').read(); exec(t[:t.index("g='g_013544c4_'")]); H0=H
Vs={'plain':'struct V { float x, y, z, w; };','volop':'struct V { float x, y, z, w; void operator=(const V& o) { volatile V* d = this; const volatile V* s = &o; d->x = s->x; d->y = s->y; d->z = s->z; d->w = s->w; } };',
'arr':'struct V { float v[4]; void operator=(const V& o) { for (int i = 0; i < 4; i++) v[i] = o.v[i]; } };','arr2':'struct V { float v[4]; void operator=(const V& o) { v[0] = o.v[0]; v[1] = o.v[1]; v[2] = o.v[2]; v[3] = o.v[3]; } };',
'cx':'struct V { __complex__ float a, b; };','nest':'struct W { float x, y; }; struct V { W a, b; };','un':'union V { float v[4]; struct { float x, y, z, w; }; };','mem':'struct V { float x, y, z, w; void operator=(const V& o) { __builtin_memcpy(this, &o, 16); } };',
'rop':'struct V { float x, y, z, w; V& operator=(const V& o) { x = o.x; y = o.y; z = o.z; w = o.w; return *this; } };'}
old=re.search(r'struct V \{.*\n',H0).group(0)
for k,v in Vs.items():
    H=H0.replace(old,v+'\n'); print(k)
    b=['V* b = (V*)__builtin_alloca(n * 16); for (u32 i = 0; i < n; i++) b[i] = p[i]; for (u32 m = n - 1; m; m--) for (u32 i = 0; i < m; i++) fn_00a81860(t, &b[i], &b[i + 1], &b[i]); *o = b[0];',
    'u32 a = (u32)__builtin_alloca(n * 16); V* b = (V*)a; for (u32 i = 0; i < n; i++) b[i] = p[i]; for (u32 m = n - 1; m; m--) for (u32 i = 0; i < m; i++) fn_00a81860(t, &b[i], &b[i + 1], &b[i]); *o = b[0];']
    r,D=bat.score('00a81b10',[H+'void f(void* t, V* p, u32 n, V* o) { %s }\n// as ._Z1fPvP1VjS1_ 00a81b10\n'%x for x in b]); print(r)
