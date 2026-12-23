import q3; from q3 import *
o={k:dict(v) for k,v in F.items()}; F.clear()
SE=['void set(char* q, u32 m) { if (p && n) fn_00b2e380(p, n); n = m; p = q; }','void set(char* q, u32 m) { char* z = p; u32 y = n; if (z && y) fn_00b2e380(z, y); n = m; p = q; }','void set(char* q, u32 m) { rl(p, n); n = m; p = q; } static void rl(char* z, u32 y) { if (z && y) fn_00b2e380(z, y); }','void set(char* q, u32 m) { char* z = p; u32 y = n; if (z && y) fn_00b2e380(z, y); p = q; n = m; }']
AS=['void asg(const char* s) { if (s) { u32 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s); set(q, m); } } }','void asg(const char* s) { if (!s) return; u32 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return; char* c = q; fn_00bc87a0(q, s); set(c, m); }','bool asg(const char* s) { if (!s) return false; u32 m = fn_00bc8710(s) + 1; void* q = fn_00b2e4dc(m, 8); if (!q) return false; fn_00bc87a0((char*)q, s); set((char*)q, m); return true; }']
for x in o:
  s=o[x]['s1'].replace('struct stub_C { stub_C();','struct stub_C { int rc; stub_C();',1)
  assert SE[0] in s and AS[0] in s
  for i,a in enumerate(SE):
    for j,b in enumerate(AS): F.setdefault(x,[]).append(('%d%d'%(i,j),s.replace(SE[0],a).replace(AS[0],b)))
if __name__=='__main__': main()
