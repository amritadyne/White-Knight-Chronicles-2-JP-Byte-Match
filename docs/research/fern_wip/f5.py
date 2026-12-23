from fam import *; import fam
i=PF.index('struct Bf {'); PB=PF[:i]
DT='~Bf() { char* q = p; u32 m = %s; if (q && m) fn_00b2e380(q, m); p = 0; %s = 0; } };\n'
VB={
'1':'struct Al { u32 n; Al() : n(0) {} char* al(u32 m) { char* q = (char*)fn_00b2e4dc(m, 8); if (q) n = m; return q; } };\nstruct Bf { Al a; char* p; static char* dup(Al& a, const char* s) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = a.al(m); if (!q) return 0; fn_00bc87a0(q, s); return q; } Bf(const char* s) { p = dup(a, s); } '+DT%('a.n','a.n'),
'2':'struct Al { u32 n; Al() : n(0) {} char* dup(const char* s) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } };\nstruct Bf : Al { char* p; Bf(const char* s) : p(dup(s)) {} '+DT%('n','n'),
'3':'struct Al { u32 n; Al() : n(0) {} };\nstruct Bf : Al { char* p; Bf(const char* s) : p(dup(*this, s)) {} static char* dup(Al& a, const char* s) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; a.n = m; fn_00bc87a0(q, s); return q; } '+DT%('n','n'),
'4':'struct Al { u32 n; Al() : n(0) {} };\nstruct Bf { Al a; char* p; Bf(const char* s) : a() { char* q = 0; if (s) { int m = fn_00bc8710(s) + 1; q = (char*)fn_00b2e4dc(m, 8); if (q) { a.n = m; fn_00bc87a0(q, s); } } p = q; } '+DT%('a.n','a.n'),
'5':'struct Al { u32 n; Al() : n(0) {} };\nstatic inline char* dup(const char* s, Al* a) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; a->n = m; fn_00bc87a0(q, s); return q; }\nstruct Bf { Al a; char* p; Bf(const char* s) : p(dup(s, &a)) {} '+DT%('a.n','a.n'),
'6':'struct Al { u32 n; };\nstruct Bz { Al a; Bz() { a.n = 0; } };\nstruct Bf : Bz { char* p; Bf(const char* s) { p = dup(s); } char* dup(const char* s) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; a.n = m; fn_00bc87a0(q, s); return q; } '+DT%('a.n','a.n'),
'7':'struct Al { char* dup(const char* s, u32& n) { n = 0; if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } };\nstruct Bf : Al { u32 n; char* p; Bf(const char* s) { p = dup(s, n); } '+DT%('n','n'),
'8':'struct Al { };\nstruct Bz : Al { u32 n; Bz() : n(0) {} char* dup(const char* s) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } };\nstruct Bf : Bz { char* p; Bf(const char* s) : p(dup(s)) {} '+DT%('n','n'),
'9':'struct Al { char* dup(const char* s, u32& n) { n = 0; if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } };\nstruct Bz { u32 n; };\nstruct Bf : Al, Bz { char* p; Bf(const char* s) { p = dup(s, n); } '+DT%('n','n'),
'a':'struct Em {};\nstruct Bz { u32 n; Bz() : n(0) {} };\nstruct Bf : Em, Bz { char* p; Bf(const char* s) { p = dup(*this, s); } static char* dup(Bz& a, const char* s) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; a.n = m; fn_00bc87a0(q, s); return q; } '+DT%('n','n'),
}
for k,v in VB.items():
  for j,t in enumerate(('struct T { Bf n; Ar<Op> c; T(const char* s); };\nT::T(const char* s) : n(s) {}','struct T : Bf { Ar<Op> c; T(const char* s); };\nT::T(const char* s) : Bf(s) {}')):
    F.setdefault('00b21c38',[]).append((k+str(j),W+PB+v+t+'\n// as ._ZN1TC1EPKc 00b21c38\n'))
if __name__=='__main__':
    flags(['-O3']); go('00b21c38',F['00b21c38'],20,30)
