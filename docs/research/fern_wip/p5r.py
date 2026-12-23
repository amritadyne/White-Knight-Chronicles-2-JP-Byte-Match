import p5q; from p5q import *
PQ=dict(C); C.clear()
s=PQ['00d17860'][0][1]
C['00d17860']=[(str(k),s.replace('fn_00cb92e4(m, d, 0); FR(e.a); } } }',x)) for k,x in enumerate(('fn_00cb92e4(m, d, 0); } } FR(e.a); }',))]
C['00d17860'].append(('1',C['00d17860'][0][1].replace('if (fn_00cb8954(m, d) <= m->n && fn_00cb88d8(m, d, 0))','if (!(fn_00cb8954(m, d) > m->n) && fn_00cb88d8(m, d, 0))')))
C['00d17860'].append(('2',C['00d17860'][0][1].replace('if (fn_00cb8954(m, d) <= m->n && fn_00cb88d8(m, d, 0))','int q = fn_00cb8954(m, d); if (q <= m->n && fn_00cb88d8(m, d, 0))').replace('D* d = e.d; if (d)','if (e.d)').replace('int q =','D* d = e.d; int q =')))
s=PQ['00d522b0'][0][1]
i=s.index('if (s->st == 16)'); j=s.index('}\n// as')
B='Hk<vf> v; char* p = s->d; v.ss(s->n); for (int i = 0; i < s->n; i++) { float* f = (float*)p; v[i] = mk(f[0], f[1], f[2]); p += s->st; } vf* q = v.b(); *t->c = *c; r = fn_00d45638(t->c, q, v.n, 0, 0);'
C['00d522b0']=[(str(k),s[:i]+x+s[j:]) for k,x in enumerate(('int r; if (s->st != 16) { '+B+' } else { *t->c = *c; r = fn_00d45638(t->c, s->d, s->n, 0, 0); } return r; ','int r; if (s->st == 16) { *t->c = *c; r = fn_00d45638(t->c, s->d, s->n, 0, 0); } else { '+B+' } return r; ','int r; if (s->st != 16) { '+B.replace('char* p = s->d; v.ss(s->n);','v.ss(s->n); char* p = s->d;').replace('v[i] = mk(f[0], f[1], f[2]);','sv(v[i], f);')+' } else { *t->c = *c; r = fn_00d45638(t->c, s->d, s->n, 0, 0); } return r; ','int r; if (s->st != 16) { '+B.replace('v[i] = mk(f[0], f[1], f[2]);','sv(v[i], f);')+' } else { *t->c = *c; r = fn_00d45638(t->c, s->d, s->n, 0, 0); } return r; '))]
C['00d522b0']=[(l,t.replace('extern "C" int fn_00d522b0','static inline void sv(vf& d, const float* p) { union { float f[4]; vf v; } u; u.f[0] = p[0]; u.f[1] = p[1]; u.f[2] = p[2]; u.f[3] = 0; d = u.v; }\nextern "C" int fn_00d522b0')) for l,t in C['00d522b0']]
if __name__=='__main__':
  for a,it in C.items():
    flags(['-O3'] if a<'00b8b000' else HK)
    try: go(a,it,2,60)
    except Exception as e: print(a,'EXC',str(e)[:200])
