import q9; from q9 import *
b={'00b1a2b0':dict(F['00b1a2b0'])['2'],'00b19e2c':dict(F['00b19e2c'])['2'],'00b1c454':dict(F['00b1c454'])['50']}
F.clear()
SS=SE+['void set(char* q, u32 m) { char* z = p; u32 y = n; if (z && y) fn_00b2e380(z, y); *(u32*)this = m; p = q; }','void set(char* q, u32 m) { char* z = p; u32 y = n; if (z) { if (y) fn_00b2e380(z, y); } p = q; n = m; }','void set(char* q, u32 m) { clr(); p = q; n = m; } void clr() { char* z = p; u32 y = n; if (z && y) fn_00b2e380(z, y); }']
AA=AS+['void asg(const char* s) { u32 m; char* q = dup(s, m); if (q) set(q, m); }','void asg(const char* s) { u32 m = 0; char* q = dup(s, m); if (q) set(q, m); }','void asg(const char* s) { if (s) { u32 l = fn_00bc8710(s); char* q = (char*)fn_00b2e4dc(l + 1, 8); if (q) { fn_00bc87a0(q, s); set(q, l + 1); } } }',
'void asg(const char* s) { if (s) { int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (q) { set2(q, s, m); } } } void set2(char* q, const char* s, u32 m) { fn_00bc87a0(q, s); set(q, m); }','void asg(const char* s) { if (s) { u32 m = fn_00bc8710(s) + 1; void* v = fn_00b2e4dc(m, 8); if (v) { char* q = (char*)v; fn_00bc87a0(q, s); set(q, m); } } }','void asg(const char* s) { char* q = 0; u32 m = 0; if (s) { m = fn_00bc8710(s) + 1; q = (char*)fn_00b2e4dc(m, 8); if (q) fn_00bc87a0(q, s); } if (q) set(q, m); }']
for x,s in b.items():
  for i,a in enumerate(SS):
    for j,c in enumerate(AA): F.setdefault(x,[]).append(('%d%d'%(i,j),s.replace(SE[3],a).replace(AS[0],c)))
if __name__=='__main__': main()
