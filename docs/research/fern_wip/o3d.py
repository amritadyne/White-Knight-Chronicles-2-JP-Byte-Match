from o3b import *
if __name__=='__main__':
  flags(HK)
  a='00ced938'; it=[]
  for k,b in enumerate(('b += *p; int n = 0; while (b[n]) n++; n++; while (n & 3) n++; *p += n;','b += *p; int n = len(b) + 1; while (n & 3) n++; *p += n;','int o = *p; b += o; int n = 0; while (b[n]) n++; n++; while (n & 3) n++; *p = o + n;')):
    it.append((str(k),W+'static inline int len(const char* s) { int n = 0; while (s[n]) n++; return n; }\nextern "C" void fn_'+a+'(char* b, int* p) { '+b+' }\n'+A%(a,a)))
  go(a,it)
  a='00f590f0'; it=[]
  VV=''.join(f'virtual void v{i}(); ' for i in range(14))
  for k,b in enumerate(('int n = t->cnt(); O* m = 0; for (int i = 0; i < n; i++) { if (e[i].p) { O* o = e[i].o; if (!m || m->k > o->k) m = o; } } return (u32)m;','int n = t->cnt(); O* m = 0; for (int i = 0; i < n; i++) { if (e[i].p) { O* o = e[i].o; if (!m || o->k < m->k) m = o; } } return (u32)m;')):
    it.append((str(k),W+'struct O { int z[7]; float k; };\nstruct E { int z[12]; O* o; int y; void* p; int x[5]; };\nstruct T { '+VV+'virtual int cnt(); };\nextern "C" u32 fn_'+a+'(T* t, int, E* e) { '+b+' }\n'+A%(a,a)))
  it.append(('ref',W+'struct O { int z[7]; float k; };\nstruct E { int z[12]; O* o; int y; void* p; int x[5]; };\nstruct T { '+VV+'virtual int cnt(); };\nstruct H { O* p; H(O* q) : p(q) {} };\nextern "C" H fn_'+a+'(T* t, int, E* e) { int n = t->cnt(); O* m = 0; for (int i = 0; i < n; i++) { if (e[i].p) { O* o = e[i].o; if (!m || o->k < m->k) m = o; } } return m; }\n'+A%(a,a)))
  go(a,it)
  a='00d7d720'; it=[]
  for a2,b in (('00d7d720','| x'),('00d7d810','& ~x')):
   it=[]
   for k,f in enumerate(('for (int i = 0; i < 32; i++) { int m = 1 << i; if (b & m) p->a[i] OPb; if (a & m) p->a[i] OPa; }','for (int i = 0; i < 32; i++) { if (a & (1 << i)) p->a[i] OPa; if (b & (1 << i)) p->a[i] OPb; }','for (int i = 0; i < 32; i++) { bool x = a & (1 << i); bool y = b & (1 << i); if (y) p->a[i] OPb; if (x) p->a[i] OPa; }','for (int i = 0; i < 32; i++) { u32 m = 1 << i; bool y = (b & m) != 0; bool x = (a & m) != 0; if (x) p->a[i] OPb; if (y) p->a[i] OPa; }','for (int i = 0; i < 32; i++) { u32 m = 1 << i; if (a & m) p->a[i] OPb; if (b & m) p->a[i] OPa; }')):
    op='|= ' if '|' in b else '&= ~'
    it.append((str(k),W+'struct T { int z[13]; u32 a[32]; };\nextern "C" void fn_'+a2+'(T* p, u32 a, u32 b) { '+f.replace('OP',op)+' }\n'+A%(a2,a2)))
   go(a2,it)
  a='00a29208'; it=[]
  for k,b in enumerate(('for (int i = 128; i > 0; ) { i--; if (a[i] < b[i]) return 1; if (a[i] > b[i]) return 0; } return 0;','for (int i = 127; i >= 0; i--) { if (a[i] < b[i]) return 1; if (a[i] > b[i]) return 0; } return 0;')):
   for rt in ('int','bool','u32'):
    for op in (0,1): it.append((str(k)+rt+str(op),W+'extern "C" '+rt+' fn_'+a+'(u32* a, u32* b) { '+(b if op else b.replace('return 0; }','break; }'))+' }\n'+A%(a,a)))
  go(a,it)
  a='00b6ba78'; it=[]
  Q='struct N { int a, b; };\nstruct H { int z[4]; int n; N* p; };\nstruct M { int z[4]; char* lo; int z2[5]; char* cur; char* al(int s) { if (!cur) cur = lo; char* r = (char*)(((u32)cur + 7) & ~7); cur = r + s; return r; } };\n'
  for k,b in enumerate(('if (!n) return; h->n = n; h->p = (N*)m->al(n * 8); for (u32 i = 0; i < n; i++) { h->p[i].a = 0; h->p[i].b = 0; }','if (!n) return; h->n = n; N* p = (N*)m->al(n * 8); h->p = p; for (u32 i = 0; i < n; i++) { p[i].a = 0; p[i].b = 0; }','if (!n) return; h->n = n; N* p = (N*)m->al(n * 8); h->p = p; do { p->a = 0; p->b = 0; p++; } while (--n);')):
   it.append((str(k),W+Q+'extern "C" void fn_'+a+'(M* m, H* h, u32 n) { '+b+' }\n'+A%(a,a)))
  go(a,it)
