import f9; from f9 import *; import fam
o=dict(F); F.clear()
for x in ('00b24904','00b24d64'):
  F[x]=[]
  for l,s in o[x]:
    if l[2:]!='00': continue
    for k,f in enumerate((lambda s:s.replace('int m = fn_00bc8710(s) + 1;','u32 m = fn_00bc8710(s) + 1;'),lambda s:s.replace('int m = fn_00bc8710(s) + 1;','int m = fn_00bc8710(s); m++;'),lambda s:s.replace('int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8);','u32 m; char* q = (char*)fn_00b2e4dc(m = fn_00bc8710(s) + 1, 8);'),
      lambda s:s.replace('int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8);','int m = fn_00bc8710(s) + 1; char* q = al(m);').replace('struct Al {','static inline char* al(u32 m) { return (char*)fn_00b2e4dc(m, 8); }\nstruct Al {'),
      lambda s:s.replace('int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8);','int m = ln(s); char* q = al(m);').replace('struct Al {','static inline char* al(u32 m) { return (char*)fn_00b2e4dc(m, 8); }\nstatic inline int ln(const char* s) { return fn_00bc8710(s) + 1; }\nstruct Al {'),
      lambda s:s.replace('n = m;','n = (u32)m;').replace('struct Al { u32 n; Al() : n(0) {}','struct Al { u32 n; Al() { n = 0; }'))):
      F[x].append((l+str(k),f(s)))
if __name__=='__main__': main()
