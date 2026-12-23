import p5v; from p5v import *
PV=dict(C); C.clear()
s=PV['00b0f168'][1][1]
C['00b0f168']=[('a',s.replace('int k = a.n; for (int i = 0; i < k; i++)','int k = a.n; for (int i = 0; i != k; i++)'))]
s=PV['00cca938'][1][1]
C['00cca938']=[('a',s.replace('fn_00c8e590(TM*, void*, int, int)','fn_00c8e590(TM*, int, void*, int)').replace('fn_00c8e590(m, p, 5, 28)','fn_00c8e590(m, 5, p, 28)'))]
s=PV['00d95c70'][2][1].replace('void* s, u8 m','void* s, int m')
C['00d95c70']=[]
for k,(r1,r2) in enumerate((('int c = cap & 0x3fffffff; if (c < m) fn_00c86700(this, m, sizeof(T));','rs(m); int c = cap & 0x3fffffff; if (c < m) {'),('if ((cap & 0x3fffffff) < m) fn_00c86700(this, m, sizeof(T));','rs(m); int c = cap & 0x3fffffff; if (m > c) {'),('int c = gc(); if (c < m) fn_00c86700(this, m, sizeof(T));','rs(m); int c = gc(); if (c < m) {'),('if (m > gc()) fn_00c86700(this, m, sizeof(T));','rs(m); if (gc() < m) { int c = gc();'))):
  t=s.replace('int c = cap & 0x3fffffff; if (c < m) fn_00c86700(this, m, sizeof(T));',r1).replace('rs(m); int c = cap & 0x3fffffff; if (c < m) {',r2).replace('void rs(','int gc() const { return cap & 0x3fffffff; } void rs(')
  C['00d95c70']+=[(str(k)+ty,t.replace('u32 f =',ty+' f =')) for ty in ('u32','bool')]
s=PV['00d34bb8'][0][1].replace('struct Nd {','static inline vf mk(float x, float y, float z) { union { float f[4]; vf v; } u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.f[3] = 0; return u.v; }\nstruct Nd {')
s=s.replace('union { float f[4]; vf v; } u; u.f[0] = (float)n->a; u.f[1] = (float)n->b; u.f[2] = (float)n->c; u.f[3] = 0; vf r = ','vf q = mk((float)n->a, (float)n->b, (float)n->c); vf r = ').replace('u.v, m->s','q, m->s')
C['00d34bb8']=[('a',s),('b',s.replace('mk(float x','mk(int x').replace('float y, float z','int y, int z').replace('(float)n','n'))]
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' or a in O3E else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,60)
    except Exception as e: print(a,'EXC',str(e)[:200])
