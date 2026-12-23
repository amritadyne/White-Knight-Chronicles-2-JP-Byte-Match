from o3b import *
V='typedef __vector float vf;\nstruct S { int z; u8 on; };\nstruct X3 { vf v[3]; };\nstruct T { int z[3]; S** a; int n; X3* x; };\n'
if __name__=='__main__':
  flags(HK)
  a='00f9d520'; it=[]
  for k,b in enumerate(('int k = 0; for (int i = 0; i < n; ) { float* p = &t->a[i]; i++; if (t->a[i] != *p) k++; } return k + 1;','int k = 0; for (int i = 0; i < n; i++) { if (t->a[i] != t->a[i + 1]) k++; } return k + 1;','int k = 0; for (int i = 1; i <= n; i++) { if (t->a[i] != t->a[i - 1]) k++; } return k + 1;','int k = 0; int i = 0; while (i < n) { float x = t->a[i]; i++; if (t->a[i] != x) k++; } return k + 1;','int k = 0; for (int i = 0; i < n; i++) { float& x = t->a[i]; float& y = t->a[i + 1]; if (y != x) k++; } return k + 1;')):
   for ad in ('struct T { float* a; };','struct T { Ar<float> a; };','struct F { float f; bool operator!=(const F& o) const { return f != o.f; } }; struct T { F* a; };'):
    if ad.startswith('struct F') and 'float x' in b: continue
    it.append((f'{k}{ad[11:20]}',W+AR+ad.replace('float* p','F* p')+'\nextern "C" int fn_'+a+'(T* t, int n) { '+(b.replace('float','F') if 'struct F' in ad else b)+' }\n'+A%(a,a)))
  go(a,it)
  a='00ced938'; it=[]
  for k,b in enumerate(('const char* s = &b[*p]; int n = 0; if (*s) { do n++; while (s[n]); } n++; while (n & 3) n++; *p += n;','int n = len(b + *p) + 1; while (n & 3) n++; *p += n;','int n = len(&b[*p]); n++; while (n & 3) n++; *p += n;','char* s = b + *p; int n = 0; for (char* q = s; *q; q = s + n) n++; n++; while (n & 3) n++; *p += n;')):
   for ln in ('int n = 0; while (s[n]) n++; return n;','int n = 0; while (*s) { s++; n++; } return n;','int n; for (n = 0; s[n]; n++) ; return n;','const char* q = s; while (*q) q++; return q - s;'):
    it.append((str(k)+ln[:12],W+'static inline int len(const char* s) { '+ln+' }\nextern "C" void fn_'+a+'(char* b, int* p) { '+b+' }\n'+A%(a,a)))
  go(a,it)
  a='00f7c3c0'; it=[]
  for k,b in enumerate(('int n = t->n; for (int i = 0; i < n; i++) if (t->a[i]->on) o[i].v[0] = x[i].v[0];','int n = t->n; for (int i = 0; i < n; i++) { X3& p = x[i]; X3& q = o[i]; if (t->a[i]->on) q.v[0] = p.v[0]; }')):
   it.append((str(k),W+V+'extern "C" void fn_'+a+'(T* t, X3* x, X3* o) { '+b+' }\n'+A%(a,a)))
  go(a,it)
  a='00f7c670'; it=[]
  for k,b in enumerate(('int n = t->n; for (int i = 0; i < n; i++) if (t->a[i]->on) o[i].v[0] = t->x[i].v[0];','int n = t->n; for (int i = 0; i < n; i++) { X3& q = o[i]; if (t->a[i]->on) q.v[0] = t->x[i].v[0]; }')):
   it.append((str(k),W+V+'extern "C" void fn_'+a+'(T* t, X3* o) { '+b+' }\n'+A%(a,a)))
  go(a,it)
  a='00f590f0'; it=[]
  VV=''.join(f'virtual void v{i}(); ' for i in range(14))
  for k,b in enumerate(('int n = t->cnt(); O* m = 0; for (int i = 0; i < n; i++) { if (e[i].p) { O* o = e[i].o; if (!m || m->k > o->k) m = o; } } return m;','int n = t->cnt(); O* m = 0; for (int i = 0; i < n; i++) { if (e[i].p) { O* o = e[i].o; if (!m || o->k < m->k) m = o; } } return m;','int n = t->cnt(); O* m = 0; for (int i = 0; i < n; i++) { if (!e[i].p) continue; O* o = e[i].o; if (m && !(o->k < m->k)) continue; m = o; } return m;')):
   for rt in ('O*','const O*'):
    it.append((str(k)+rt,W+'struct O { int z[7]; float k; };\nstruct E { int z[12]; '+rt+' o; int y; void* p; int x[5]; };\nstruct T { '+VV+'virtual int cnt(); };\nextern "C" '+rt+' fn_'+a+'(T* t, int, E* e) { '+b.replace('O*',rt)+' }\n'+A%(a,a)))
  go(a,it)
  a='00fdc618'; it=[]
  for k,b in enumerate(('for (int i = 0; i < n; i++) { V* v = t->m[p[i].a->t][p[i].b->t]; v->go(&p[i]); }','for (int i = 0; i < n; i++) { P* q = p + i; t->m[q->a->t][q->b->t]->go(q); }','for (int i = 0; i < n; i++) { t->get(p->a->t, p->b->t)->go(p); p++; }','for (int i = 0; i < n; i++) { V* v = t->m[p->a->t][p->b->t]; v->go(p); p++; }','for (int i = 0; i < n; i++, p++) { t->m[p->a->t][p->b->t]->go(p); }')):
   for tb in ('V* m[8][8]; V* get(int a, int b) { return m[a][b]; }','V* m[64]; V* get(int a, int b) { return m[a * 8 + b]; }'):
    b2=b.replace('t->m[p[i].a->t][p[i].b->t]','t->get(p[i].a->t, p[i].b->t)').replace('t->m[q->a->t][q->b->t]','t->get(q->a->t, q->b->t)').replace('t->m[p->a->t][p->b->t]','t->get(p->a->t, p->b->t)') if '64' in tb else b
    it.append((str(k)+tb[:8],W+'struct C { int z; s8 t; };\nstruct P { C* a; C* b; };\nstruct V { virtual void v0(); virtual void v1(); virtual void v2(); virtual void go(P*); };\nstruct T { '+tb+' };\nextern "C" void fn_'+a+'(T* t, P* p, int n) { '+b2+' }\n'+A%(a,a)))
  go(a,it)
