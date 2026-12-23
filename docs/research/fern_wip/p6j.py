import p6i; from p6i import *
PE=dict(C); C.clear()
TA='extern "C" { void fn_00c86620(void*, int); int fn_00c91ca4(void*); }\ntemplate <class T> struct Hk { T* d; int n; int cap; void push(const T& x) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); d[n] = x; n++; } };\n'
F('00e72b78',VV+TA+'struct Cb { int a, vb, nc, ni; Hk<vf> v; Hk<int> i; int p[3]; Hk<void*> o; };\nstruct T { int a; Cb* c; };\n','int @(T* t, u8 k, void* o)',*[
 't->c->i.push(15); t->c->i.push(k); int r = t->c->v.n; union { float f[4]; vf v; } u; u.f[0] = (float)t->c->o.n; u.f[1] = 0; u.f[2] = 0; u.f[3] = 0; vf q = u.v; fn_00c91ca4(o); t->c->v.push(q); t->c->o.push(o); t->c->vb += 80; t->c->nc += 1; t->c->ni += 3; return r;',
 't->c->i.push(15); t->c->i.push(k); int r = t->c->v.n; vf q = mk((float)t->c->o.n, 0, 0, 0); fn_00c91ca4(o); t->c->v.push(q); t->c->o.push(o); t->c->vb += 80; t->c->nc += 1; t->c->ni += 3; return r;'])
C['00e72b78']=[(l,t.replace('extern "C" int fn_00e72b78','static inline vf mk(float x, float y, float z, float w) { union { float f[4]; vf v; } u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.f[3] = w; return u.v; }\nextern "C" int fn_00e72b78')) for l,t in C['00e72b78']]
SW='static inline void sw(char& a, char& b) { char t = a; a = b; b = t; }\n'
sws=' '.join(f'sw(q[{i}], q[{7-i}]);' for i in range(4))
F('00ca0220',SW+'extern "C" void fn_00c86d2c(void*, const void*, int);\nstruct St { '+vt(5,'int wr(const void*, int)')+' };\nstruct T { int a, b; St* s; u8 sw; };\n','void @(T* t, const void* d, int n)',*[
 'if (t->sw) { char bf[512]; int m = n * 8; int l = m %% 512; int ln = l / 8; const char* p = (const char*)d; while (m > 0) { int sz = 512; int k = 64; if (m < 512) { sz = l; k = ln; } fn_00c86d2c(bf, p, sz); char* q = bf; for (int i = 0; i < k; i++) { %s q += 8; } t->s->wr(bf, sz); m -= sz; p += sz; } } else t->s->wr(d, n * 8);'%sws,
 'if (t->sw) { char bf[512]; int m = n * 8; const int l = m %% 512; const int ln = l / 8; const char* p = (const char*)d; while (m > 0) { int sz = m >= 512 ? 512 : l; int k = m >= 512 ? 64 : ln; fn_00c86d2c(bf, p, sz); char* q = bf; for (int i = 0; i < k; i++) { %s q += 8; } t->s->wr(bf, sz); m -= sz; p += sz; } } else t->s->wr(d, n * 8);'%sws])
if __name__=='__main__':
  for a,it in C.items():
    flags(HK)
    try: go(a,it,3,60)
    except Exception as e: print(a,'EXC',str(e)[:200])
