import p5x; from p5x import *
PX=dict(C); C.clear()
s=PW['00b0f168'][0][1].replace('void fn_00b0ea00(void*, int); ','').replace('static inline void ind','extern "C" { static __attribute__((noinline)) void stub_00b0ea00(void* p, int n) { __asm__ volatile ("" : : "r"(p), "r"(n) : "memory"); } }\nstatic inline void ind').replace('{ fn_00b0ea00','{ stub_00b0ea00').replace('fn_00b0ea00(a','stub_00b0ea00(a')
C['00b0f168']=[('a',s)]
s=PX['00cca938'][1][1]
C['00cca938']=[('a',s.replace('rel(ND* p, int k, int s)','rel(int k, void* p, int s)').replace('q->put(p)','q->put((ND*)p)').replace('rel((ND*)p, 5, 28)','rel(5, p, 28)')),
('b',s.replace('void rel(ND* p, int k, int s) { if (f[k].n < lim) { FL* q = &f[k];','void rel(ND* p, int k, int s) { FL* q = &f[k]; if (q->n < lim) {')),
('c',s.replace('fn_00c8e590(this, k, p, s)','fn_00c8e590(this, k, (void*)p, s)').replace('struct K { ~K()','struct K { int z[7]; ~K()')),
('d',s.replace('void rel(ND* p, int k, int s) { if (f[k].n < lim)','void rel(ND* p, int k, int s) { if (lim > f[k].n)'))]
s=PX['00d522b0'][0][1]
P='char* p = s->d; v.ss(s->n); for (int i = 0; i < s->n; i++, p += s->st) { float* f = (float*)p; v[i] = mk(f[0], f[1], f[2]); }'
assert P in s
C['00d522b0']=[(str(k),s.replace(P,x)) for k,x in enumerate((
 'const float* f = (const float*)s->d; v.ss(s->n); for (int i = 0; i < s->n; i++) { v[i] = mk(f[0], f[1], f[2]); f = (const float*)((const char*)f + s->st); }',
 'const float* f = (const float*)s->d; v.ss(s->n); for (int i = 0; i < s->n; i++) { v[i] = mk(f[0], f[1], f[2]); f = (const float*)((u32)f + s->st); }',
 'const float* g = (const float*)s->d; v.ss(s->n); { const float* f = g; for (int i = 0; i < s->n; i++) { v[i] = mk(f[0], f[1], f[2]); f = (const float*)((const char*)f + s->st); } }',
 'const void* p = s->d; v.ss(s->n); for (int i = 0; i < s->n; i++) { const float* f = (const float*)p; v[i] = mk(f[0], f[1], f[2]); p = (const char*)p + s->st; }'))]
s=PX['00dd0268'][0][1].replace('extern "C" void* fn_00c8f588(void*, int, int);\n','')
C['00dd0268']=[('a',s)]
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' or a in O3E else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,2,200)
    except Exception as e: print(a,'EXC',str(e)[:200])
