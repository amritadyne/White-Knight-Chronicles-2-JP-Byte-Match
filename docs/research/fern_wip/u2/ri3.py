from rf1 import *
s=open(S+'/gm/o3_00b31514.cpp').read(); base=s[:s.index('struct T { u32 h;')]
A='00b31afc'; V=[]
for ap,ar in (('u32 at[128];','at'),('struct { u32 z[128]; } at;','&at'),('u64 at[64];','at')):
 for a11 in ('1','(u32)1'):
  for od in ('h = fn_00bcdf30(128, 272); b20 = false; b21 = false; a[0].rs(16); a[1].rs(16); m24 = 0; ',):
   for hh in ('u32','void*'):
    for dc in ('T() ','T() : m24(0) '):
     for th in (' throw()',''):
      V.append(base.replace('void fn_00bcdc40(u32) throw();','')+'extern "C" { HH fn_00bcdf30(u32, u32) throw(); int fn_01059228(int, u32, void*, void*, u32, int, const void*, int, u64, u64, u64, u64, u64, u64)TT; int fn_01059208(void*, HH, void*)TT; extern void* g_01550c28; extern const u8 lbl_011be358[]; }\nstruct T { HH h; Pn<Q8> a[2]; bool b20, b21; u32 m24; T(); };\nT::T() { '.replace('HH',hh).replace('TT',th)+od+ap+(' if (fn_01059208(g_01550c28, h, %s) == 0) b20 = true; }\n'%ar).replace(' if (',' fn_01059228(3, 0x310000, %s, a[0].p, 128, 2, lbl_011be358, 5, %s, 0, %s, 0, 256, 0); if ('%(ar,a11,a11),1)+'// as ._ZN1TC1Ev %s\n'%A)
g3(A,V,1500)
print('----'); import re
v0=open(S+'/keep/qz_00b31afc.cpp').read(); m=re.search(r'void rs\(u8 m\) \{.*?n = 0; \}',v0).group(0); W=[]
for rs in ('void rs(u32 m) { if (n == m) return; if (p) fn_00b2e380(p, n * sizeof(T)); n = 0; p = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } }','void rs(u32 m) { if (n != m) { if (p) fn_00b2e380(p, n * sizeof(T)); n = 0; p = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } }','void rs(u32 m) { if (n == m) return; clr(); if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } }'):
 for ct in ('T::T() {','T::T() : a() {','T::T() : h(0), a() {'):
  for od in (0,1):
   for r in V[:4]:
    x=re.sub(r'void rs\(u8 m\) \{.*?n = 0; \}',lambda k:rs,r).replace('T::T() {',ct)
    if od: x=x.replace('Pn() : p(0), n(0) {}','Pn() { p = 0; n = 0; }')
    W.append(x)
    W.append(x.replace('Pn<Q8> a[2];','Pn<Q8> a, a1;').replace('a[0]','a').replace('a[1]','a1').replace('T::T() : a() {','T::T() : a(), a1() {'))
g3(A,W,1500)
