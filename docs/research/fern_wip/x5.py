import x4; from x4 import *
F.clear()
CS='const char* cs() const { return p; } bool nul() const { return p == 0; } void emp() {'
y=z.replace('void emp() {',CS)
for k,v in IN.items():
  v2=v.replace('b.','o->b.')
  A_('00b18790',k+'1',y.replace(E0,'if (o->nm() == 0) { %s }'%v2).replace('Ar<Op> a80, a92; };','Ar<Op> a80, a92; const char* nm() const { return b.cs(); } };'))
  A_('00b18790',k+'2',y.replace(E0,'if (o->b.cs() == 0) { %s }'%v2))
  A_('00b18790',k+'3',y.replace(E0,'const char* s = o->b.cs(); if (!s) { %s }'%v2))
  A_('00b18790',k+'4',y.replace(E0,'if (o->nm() == 0) o->chk();').replace('Ar<Op> a80, a92; };','Ar<Op> a80, a92; const char* nm() const { return b.cs(); } void chk() { %s } };'%v))
  A_('00b18790',k+'5',y.replace(E0,'if (o->nm() == 0) o->chk("");').replace('Ar<Op> a80, a92; };','Ar<Op> a80, a92; const char* nm() const { return b.cs(); } void chk(const char* s) { if (s) { u32 m = strlen(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (q) { strcpy(q, s); b.set(q, m); } } } };').replace('struct Oo {','extern "C" { u32 strlen(const char*) throw(); char* strcpy(char*, const char*) throw(); }\nstruct Oo {'))
if __name__=='__main__': main()
