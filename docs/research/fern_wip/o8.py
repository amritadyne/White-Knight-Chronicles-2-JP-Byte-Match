import fam; from fam import *
F.clear()
s=open(os.environ['S']+'/hkok/00b27f08.cpp').read()
hd=s[s.index('extern "C" { void fn_00b2decc'):s.index('void f(Pl** h')]
hd=hd.replace('extern "C" void fn_00b2ac1c(void*, u32);','extern "C" { void fn_00b2ac1c(void*, u32); void fn_00b2a538(void*); void fn_00bc8190(void*); void* fn_00bc8b30(u32); u32 fn_00b308b8(); u32 fn_00b308c4(); void fn_00b2a5f0(void*, u32, u32, u32, u64*, u32, u32); } extern u64 gv_nm;')
RSV='void rsv(u32 m) { if (cap > m) return; T* q = (T*)fn_00b2e4dc(m * sizeof(T), 16); fn_00bc8580(q, d, n * sizeof(T)); if (d) fn_00b2e380(d, cap * sizeof(T)); d = q; cap = m; }'
hd=hd.replace('T& operator[](int i) { return d[i]; } };',RSV+' T& operator[](int i) { return d[i]; } };',1)
hd=hd.replace('d = 0; cap = 0; n = 0;','n = 0; d = 0; cap = 0;',1)
NC={'0':'Nd() : st(0), p(0), n(0), id(-1) { a.rsv(6); }','1':'Nd() { st = 0; p = 0; n = 0; id = -1; a.rsv(6); }','2':'Nd() : st(0), id(-1) { p = 0; n = 0; a.rsv(6); }','3':'Nd() : st(0) { p = 0; n = 0; id = -1; a.rsv(6); }'}
AR={'0':'Ar() : cap(0), n(0), d(0) {}','1':'Ar() { cap = 0; n = 0; d = 0; }'}
IN={'0':'Pl() { a = fn_00b308b8(); u64 nm = gv_nm; fn_00b2a5f0(x, a, 32, 3, &nm, fn_00b308c4(), 16); c = 0; for (u32 i = 0; i < 128; i++) fl[i] = i; z = 0; }',
'1':'Pl() { a = fn_00b308b8(); u64 nm = gv_nm; u32 q = fn_00b308c4(); fn_00b2a5f0(x, a, 32, 3, &nm, q, 16); c = 0; for (int i = 0; i < 128; i++) fl[i] = i; z = 0; }',
'2':'Pl() : a(fn_00b308b8()), c(0), z(0) { u64 nm = gv_nm; fn_00b2a5f0(x, a, 32, 3, &nm, fn_00b308c4(), 16); for (u16 i = 0; i < 128; i++) fl[i] = i; }',
'3':'Pl() { a = fn_00b308b8(); struct Nm { u64 q; Nm() : q(gv_nm) {} } nm; fn_00b2a5f0(x, a, 32, 3, &nm.q, fn_00b308c4(), 16); c = 0; for (int i = 0; i < 128; i++) fl[i] = i; z = 0; }'}
for n in NC:
  for a in AR:
    for i in IN:
      t=hd.replace('struct Pl {','struct Pl { void* operator new(unsigned int n) { return fn_00bc8b30(n); } void operator delete(void* p) { fn_00bc8190(p); } '+IN[i]).replace('Ar() : cap(0), n(0), d(0) {}',AR[a],1)
      t=re.sub(r'struct Nd \{',lambda m:'struct Nd { '+NC[n],t)
      F.setdefault('00b28360',[]).append((n+a+i,W+t+'void f(Pl** h) { *h = new Pl; }\nvoid stub_end() {}\n// as ._Z1fPP2Pl 00b28360\n'))
      F.setdefault('00b287e4',[]).append((n+a+i,W+t+'struct Hh { Pl* p; Hh(); };\nHh::Hh() { p = new Pl; }\nvoid stub_end() {}\n// as ._ZN2HhC1Ev 00b287e4\n'))
if __name__=='__main__': main()
