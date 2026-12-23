import p6d; from p6d import *
P9=dict(C); C.clear()
SW='static inline void sw(char& a, char& b) { char t = a; a = b; b = t; }\n'
F('00c9bab0',SW+'struct St { '+vt(5,'int rd(void*, int)')+' };\nstruct T { int a, b; St* s; u8 sw; };\n','void @(T* t, void* d, int sz, int n)',*[
 't->s->rd(d, sz * n); if (t->sw) { char* p = (char*)d; switch (sz) { case 2: for (int i = 0; i < n; i++) { %s p += 2; } break; case 4: for (int i = 0; i < n; i++) { %s p += 4; } break; case 8: for (int i = 0; i < n; i++) { %s p += 8; } break; } }'%tuple(' '.join(f'sw(p[{i}], p[{k-1-i}]);' for i in range(k//2)) for k in (2,4,8)),
 't->s->rd(d, sz * n); if (t->sw) { char* p = (char*)d; if (sz == 4) { for (int i = 0; i < n; i++) { %s p += 4; } } else if (sz == 8) { for (int i = 0; i < n; i++) { %s p += 8; } } else if (sz == 2) { for (int i = 0; i < n; i++) { %s p += 2; } } }'%tuple(' '.join(f'sw(p[{i}], p[{k-1-i}]);' for i in range(k//2)) for k in (4,8,2))])
HKA='extern "C" void fn_00c86700(void*, int, int);\ntemplate <class T> struct Hk { T* d; int n; int cap; T& operator[](int i) { return d[i]; } T* ex(int k) { int o = n; int m = o + k; int c = cap & 0x3fffffff; if (m > c) { int c2 = c * 2; fn_00c86700(this, m < c2 ? c2 : m, sizeof(T)); } n = m; return d + o; } };\n'
F('00d75d60',HKA+'extern "C" void* fn_00bc8580(void*, const void*, u32);\nenum Ty { A0, A1, A2, A3, A4 };\n','void @(Ty k, const int* s, int n, int b, Hk<int>* o)',*[
 'switch (k) { case A3: { int* d = o->ex(n); if (b == 0) fn_00bc8580(d, s, n * 4); else for (int i = 0; i < n; i++) d[i] = s[i] + b; break; } case A4: { int* d = o->ex((n - 2) * 3); for (int i = 2; i < n; i++) { if (i & 1) { *d++ = s[i - 2] + b; *d++ = s[i] + b; *d++ = s[i - 1] + b; } else { *d++ = s[i - 2] + b; *d++ = s[i - 1] + b; *d++ = s[i] + b; } } break; } }',
 'switch (k) { case A3: { int* d = o->ex(n); if (b == 0) fn_00bc8580(d, s, n * 4); else for (int i = 0; i < n; i++) d[i] = s[i] + b; break; } case A4: { int* d = o->ex((n - 2) * 3); for (int i = 2; i < n; i++) { *d++ = s[i - 2] + b; if (i & 1) { *d++ = s[i] + b; *d++ = s[i - 1] + b; } else { *d++ = s[i - 1] + b; *d++ = s[i] + b; } } break; } }'])
HK2='template <class T> struct Hk { T* d; int n; int cap; T& operator[](int i) { return d[i]; } int ix(const T& x) { for (int i = n - 1; i >= 0; i--) if (d[i] == x) return i; return -1; } void rm(int i) { n--; d[i] = d[n]; } };\n'
F('00e03ef8',HK2+'struct Cn { int k; };\nstruct Ev { void* w; Cn* c; u8 a; };\nstruct Ls { virtual void a0(Ev&); virtual void a1(Ev&); };\nstruct Wd { char z[136]; Hk<Ls*> l; char y[188]; Hk<Cn*> c; u8 d; };\nstatic inline void fire(Wd* w, Cn* c, bool on) { Ev e; e.w = w; e.c = c; e.a = on; Hk<Ls*>& l = w->l; for (int i = l.n - 1; i >= 0; i--) { Ls* p = l[i]; if (p) p->a1(e); } }\n','void @(Wd* w, Cn* c)',
 'if (c->k == 0) return; Hk<Cn*>& a = w->c; int i = a.ix(c); if (i == -1) { fire(w, c, false); } else { fire(w, c, true); a.rm(i); w->d = 1; }',
 'if (c->k == 0) return; Hk<Cn*>& a = w->c; int i = a.ix(c); if (i >= 0) { fire(w, c, true); a.rm(i); w->d = 1; } else { fire(w, c, false); }')
F('00e2df98','struct En { int a; struct Bd* b; };\n'.replace('struct En','struct Bd { char z[20]; int p; };\nstruct Lk { int z; char c; s8 o; };\nstruct En')+'extern "C" bool fn_00e2b5c8(const void*, const void*);\n','void @(void* t)','return;')
C['00e2df98']=[]
F('00de5b18',VV+'struct Aabb { vf a, b; void inc(const Aabb& o) { a = vec_min(a, o.a); b = vec_max(b, o.b); } };\nstruct M4 { vf c[4]; };\nstruct Sh { '+vt(8,'void ab(const M4&, float, Aabb&)')+' };\nstruct T { int z[4]; float r; int y[3]; vf he, ce; u8 on; int x; };\n'.replace('u8 on; int x; };','u8 on; Sh** d; int n; };'),'void @(T* t, const M4& m, float tol, Aabb* o)','return;')
C['00de5b18']=[]
if __name__=='__main__':
  for a,it in C.items():
    if not it: continue
    flags(['-O3'] if a<'00b8b000' or a in O3E else HK)
    if len(sys.argv)>1 and a not in sys.argv[1:]: continue
    try: go(a,it,3,45)
    except Exception as e: print(a,'EXC',str(e)[:200])
