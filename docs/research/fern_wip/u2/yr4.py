exec(open(__import__('os').environ['S']+'/u2/f1.py').read())
O=[]
h='struct Lc { u32 a, b; }; struct Mx { char z[16]; char m_16[24]; }; struct Cn { int m_0; u32 m_4; const char* m_8; const char* m_12; Lc m_16; }; extern "C" { extern const Lc g_011be250_; int fn_0105b1e8(Lc*, void*, char*); void fn_00adea8c(const char*, ...); const char* fn_00bcdd90(int); }\n'
LG='fn_00adea8c("sys_lwcond_create failed for cond \'%s\': %d (%s)\\n", p->m_8, r, fn_00bcdd90(r));'
for a in ('stub','fn'):
 for c in ('fn','stub'):
  hh=h+(stub('void','stub_00ab6c68','Cn*')+stub('void','stub_00ac7a50','char*, const char*, int') if a=='stub' else 'extern "C" { void fn_00ab6c68(Cn*); void fn_00ac7a50(char*, const char*, int); }\n')+(stub('void','stub_00c5f384','Cn*') if c=='stub' else 'extern "C" void fn_00c5f384(Cn*);\n')
  for r in ('if (__builtin_expect(r != 0, 0))','if (__builtin_expect(r, 0))'):
   for o in ('p->m_4 = 0x636f6e64; char b[8]; b[0] = 0;','char b[8]; b[0] = 0; p->m_4 = 0x636f6e64;'):
    O.append((hh,'%s_00ab6c68(p); p->m_8 = n; p->m_12 = f; %s_00c5f384(p); %s %s_00ac7a50(b, n, 8); p->m_16 = g_011be250_; int r = fn_0105b1e8(&p->m_16, l->m_16, b); %s { %s p->m_16 = g_011be250_; }'%(a,c,o,a,r,LG)))
A('00adf134','Cn* p, const char* n, const char* f, Mx* l','P2CnPKcS2_P2Mx',O,'void',900)
A('00adffac','Cn* p, const char* n, const char* f, Mx* l','P2CnPKcS2_P2Mx',O,'void',200)
O=[]
h='struct Tm { int a[8]; int b; }; extern "C" { const Tm* fn_00bcdcc0(const s64*); }\n'
Zz='o->b = o->a[0] = o->a[1] = o->a[2] = o->a[3] = o->a[4] = o->a[5] = o->a[6] = o->a[7] = 0;'
Zz='o->a[7] = o->a[6] = o->a[5] = o->a[4] = o->a[3] = o->a[2] = o->a[1] = o->a[0] = o->b = 0;'
Zy='o->b = 0; o->a[0] = 0; o->a[1] = 0; o->a[2] = 0; o->a[3] = 0; o->a[4] = 0; o->a[5] = 0; o->a[6] = 0; o->a[7] = 0;'
for z in (Zz,Zy):
 for rt in ('bool','int'):
  O.append((h+'static inline bool cv(s64 t, Tm* o) { if (t < 0 || t / 1000000000 == 0) return false; return true; }\n','if (__builtin_expect(t < 0, 0) || __builtin_expect(t / 1000000000 == 0, 0)) { %s return 0; } s64 s = (u64)t / 1000000000; const Tm* m = fn_00bcdcc0(&s); if (__builtin_expect(m == 0, 0)) { %s return 0; } o->a[0] = m->a[0]; o->a[1] = m->a[1]; o->a[2] = m->a[2]; o->a[3] = m->a[3]; o->a[4] = m->a[4]; o->a[5] = m->a[5]; o->a[6] = m->a[6]; o->a[7] = m->a[7]; o->b = m->b; return 1;'%(z,z)))
A('00adfa50','s64 t, Tm* o','xP2Tm',O,'int',900)
O=[]
h='extern "C" { int fn_0105aa08(); int fn_01057a08(u16); extern const u16 g_0141c664_[]; void fn_00adea8c(const char*, ...); }\n'
for lp in ('for (const u16* q = g_0141c664_; *q != 0xffff; q++) { int e = fn_01057a08(*q); if (e != 0 && e != (int)0x80012001) fn_00adea8c("FIOS: cellSysmoduleLoadModule(0x%04X) failed: 0x%08X\\n", *q, e); }','const u16* q = g_0141c664_; u16 k; while ((k = *q++) != 0xffff) { int e = fn_01057a08(k); if (e != 0 && e != (int)0x80012001) fn_00adea8c("FIOS: cellSysmoduleLoadModule(0x%04X) failed: 0x%08X\\n", k, e); }','for (int i = 0; g_0141c664_[i] != 0xffff; i++) { u16 k = g_0141c664_[i]; int e = fn_01057a08(k); if (e != 0 && e != (int)0x80012001) fn_00adea8c("FIOS: cellSysmoduleLoadModule(0x%04X) failed: 0x%08X\\n", k, e); }'):
 for g in ('g_0141c664_[]','* g_0141c664_'):
  O.append((h.replace('g_0141c664_[]',g),'int r = fn_0105aa08(); if (r != 0 && r != (int)0x80012001) { fn_00adea8c("FIOS: cellSysmoduleInitialize() failed: 0x%08X\\n", r); return; } '+lp))
A('00ae07d8','','v',O,'void',900)
