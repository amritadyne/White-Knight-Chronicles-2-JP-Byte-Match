import os
S0=os.environ['S']; s=open(S0+'/u2/ys8.py').read()
s=s.replace('exec(s)','pass'); exec(s); s=s[:s.index('O=[]')]
exec(s)
O=[]
h0=AT+GG+stub('void','stub_00ac8030','')+stub('void','stub_00ac7fc0','Md*, u32*, const char***')+'extern "C" int fn_00ac7e60(const char*, const char*);\n'
for od in ('u32 n = 0; const char** v = 0;','const char** v = 0; u32 n = 0;'):
 for ty in ('u32 i','int i'):
  for ch in ('if (v[i] && !fn_00ac7e60(v[i], s)) return true;','if (v[i] == 0) continue; if (fn_00ac7e60(v[i], s) == 0) return true;'):
   ih='static inline bool has(Md* m, const char* s) { %s stub_00ac7fc0(m, &n, &v); for (%s = 0; i < n; i++) { %s } return false; }\n'%(od,ty,ch)
   for b in ('for (r = g_0153d208_.m_40; r; r = r->m_56) if (has(r, s)) break;','r = g_0153d208_.m_40; while (r && !has(r, s)) r = r->m_56;','for (Md* m = g_0153d208_.m_40; m; m = m->m_56) if (has(m, s)) { r = m; break; }'):
    O.append((h0+ih,'Md* r = 0; if (s) { stub_00ac8030(); void* l = (void*)ld(&g_0153d208_.m_0); fn_00adfe40(l); %s fn_00adfd88(l); } return r;'%b))
A('00ac8bac','const char* s','PKc',O,'Md*',900)
O=[]
MX='struct Mx { char z[40]; Mx(const char* n) { fn_00adf308(this, n); } ~Mx() { fn_00adfefc(this); } static void* operator new(__SIZE_TYPE__ n) { return fn_00ab6da8(n, 0x10420000, 3); } static void operator delete(void* p) { fn_00ab6ca0(p, 0x10420000, 3); } };\n'
MY='struct Mx { char z[40]; }; static inline Mx* mk(void* q) { fn_00adf308(q, "s_mediaListLock"); return (Mx*)q; } static inline void dl(Mx* m) { if (m) { fn_00adfefc(m); fn_00ab6ca0(m, 0x10420000, 3); } }\n'
X=[]
for c in ('if (cas(&g_0153d208_.m_0, 0, (u32)m)) return;','if (casr(&g_0153d208_.m_0, 0, (u32)m) == 0) return;','if (casi(&g_0153d208_.m_0, 0, (u32)m) == 0) return;'):
 for hh,n,d in ((MX,'Mx* m = new Mx("s_mediaListLock");','delete m;'),(MX,'Mx* k = new Mx("s_mediaListLock"); Mx* m = k;','delete k;'),(MY,'Mx* m = mk(fn_00ab6da8(40, 0x10420000, 3));','dl(m);'),(MY,'void* q = fn_00ab6da8(40, 0x10420000, 3); Mx* m = mk(q);','dl(m);')):
  O.append((AT+GG+hh,'if (ld(&g_0153d208_.m_0)) return; %s %s %s'%(n,c,d)))
  O.append((AT+GG+hh,'if (!ld(&g_0153d208_.m_0)) { %s %s %s }'%(n,c.replace(') return;',' == 0) ').replace('if (cas(','if (cas(') if 0 else c,d)))
A('00ac8030','','v',O,'void',900)
