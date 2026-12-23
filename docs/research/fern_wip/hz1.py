import c3; from c3 import *
F.clear()
R5=R3.replace('virtual void v2();','virtual bool v2();').replace('virtual int v10();','virtual u32 v10();'); assert 'bool v2' in R5 and 'u32 v10' in R5
G5='struct stub_K { stub_K(); ~stub_K(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } char x[20]; int f20; int f24; int f28; char a32[8]; char a40[8]; int z[2]; };\n'
G5+='extern "C" { void fn_00b2365c(stub_K*, u32, u32); void fn_00b2322c(stub_K*, u32); void fn_00b234b8(void*, const void*, u32); void* fn_00bc8b30(u32); void fn_00bc8190(void*); }\n'+nt('void','fn_00b15e24','const char*')
W2={'a':'static inline u8* sw2(const u8* s, u32 n) { u8* d = (u8*)fn_00bc8b30(n); for (u32 i = 0; i < n / 2; i++) { d[i * 2] = s[i * 2 + 1]; d[i * 2 + 1] = s[i * 2]; } return d; }\n'}
WN={'a':'static inline u8* swn(const u8* s, u32 n, const u32* z, int c) { u8* r = (u8*)fn_00bc8b30(n); u32 t = 0; for (int i = 0; i < c; i++) t += z[i]; u32 m = n / t; u8* d = r; for (u32 j = 0; j < m; j++) { for (int i = 0; i < c; i++) { u32 l = z[i]; for (u32 k = 0; k < l; k++) d[k] = s[l - 1 - k]; s += l; d += l; } } return r; }\n',
'b':'static inline u8* swn(const u8* s, u32 n, const u32* z, int c) { u8* r = (u8*)fn_00bc8b30(n); u32 t = 0; for (int i = 0; i < c; i++) t += z[i]; u32 m = n / t; u8* d = r; for (u32 j = 0; j < m; j++) { for (int i = 0; i < c; i++) { u32 l = z[i]; const u8* e = s + l; const u8* q = e - 1; for (u32 k = 0; k < l; k++) *d++ = *q--; s = e; } } return r; }\n'}
BQ='struct Bq { u8* p; Bq() : p(0) {} ~Bq() { if (p) fn_00bc8190(p); } };\n'
VS={'a':'switch (ty) { case 0: break; case 1: { u32 z[4] = {4, 4, 4, 4}; q.p = swn(p, n, z, 4); break; } case 2: case 3: case 4: { u32 z[3] = {4, 4, 4}; q.p = swn(p, n, z, 3); break; } }',
'b':'u32 z[4]; switch (ty) { case 0: break; case 1: z[0] = 4; z[1] = 4; z[2] = 4; z[3] = 4; q.p = swn(p, n, z, 4); break; case 2: case 3: case 4: z[0] = 4; z[1] = 4; z[2] = 4; q.p = swn(p, n, z, 3); break; }',
'c':'u32 z[4]; int c = 0; switch (ty) { case 1: z[0] = 4; z[1] = 4; z[2] = 4; z[3] = 4; c = 4; break; case 2: case 3: case 4: z[0] = 4; z[1] = 4; z[2] = 4; c = 3; break; } if (c) q.p = swn(p, n, z, c);'}
for d,dp in enumerate(D3):
 if d not in (0,1): continue
 for w,wn in WN.items():
  for v,vs in VS.items():
    at='switch (k) { case 3: { u32 v; r->v16(&v, 4); ty = v; break; } case 4: { u32 v; r->v16(&v, 4); f4 = v; break; } case 5: { u32 v; r->v16(&v, 4); kt = v; break; } case 6: { u32 v; r->v16(&v, 4); f6 = v; break; } case 7: { u32 v; r->v16(&v, 4); vt = v; if (dm == 3) { if (vt < 3 || vt > 6) return 0; } else if (vt != dm) return 0; break; } %s }'%df
    A_('00b16bcc',str(d)+w+v,W+P4+R5+EX+G5+W2['a']+wn+BQ+'stub_K* f(void* t, Rd* r, u32 dm) { u32 ty = 0, f4 = 0, kt = 0, vt = 0, f6 = 0; %s %s stub_K* o = new stub_K; fn_00b2365c(o, ty, vt); o->f20 = f4; fn_00b2322c(o, kt); o->f28 = f6; r->en(); while (r->nx(0)) { u32 kd = r->kd(); u32 n = r->v10(); const u8* p = (const u8*)r->v18(n); if (!p || !n) fn_00b15e24("data is 0 at mdsBuildFCurve!!"); switch (kd) { case 27: if (r->v2()) { Bq q; if (kt == 1) q.p = sw2(p, n); fn_00b234b8(o->a32, q.p, n); } else fn_00b234b8(o->a32, p, n); break; case 28: if (r->v2()) { Bq q; if (vt == 1) { %s } fn_00b234b8(o->a40, q.p, n); } else fn_00b234b8(o->a40, p, n); break; } } r->lv(); return o; }\n// as ._Z1fPvP2Rdj 00b16bcc\n'%(dp,lpx('w',at),vs))
if __name__=='__main__': main()
