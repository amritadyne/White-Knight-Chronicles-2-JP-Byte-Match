import mw5; from mw5 import *
E7=list(F['00b7e100'])
F.clear()
from mam import main
F['00b7e100']=[(k,s.replace('extern "C" void* stub_any();\n','extern "C" int stub_any();\n').replace('int f(T* t','__attribute__((unused)) static int dummy_;\nint f(T* t')) for k,s in E7]
BD='N* n = *i; ++i; const char* q = n->s; '
C2=['if (s) { if (q && !fn_00bc97a0(q, s)) RR } else if (!q) RR','if (q) { if (s && !fn_00bc97a0(q, s)) RR } else if (!s) RR','if (!q) { if (!s) RR } else if (s && !fn_00bc97a0(q, s)) RR','if (!s) { if (!q) RR } else { if (q) { if (!fn_00bc97a0(q, s)) RR } }']
SH=['N** i = v->d; N** e = v->d + v->n; N* n; if (i == e) return 0; while (1) { n = *i; ++i; const char* q = n->s; C if (i == e) { n = 0; break; } } out: return n;','N** i = v->d; N** e = v->d + v->n; N* n = 0; while (i != e) { n = *i; ++i; const char* q = n->s; C n = 0; } out: return n;','N** i = v->d; N** e = v->d + v->n; N* n; for (; i != e; ) { n = *i; ++i; const char* q = n->s; C } n = 0; out: return n;','N** i = v->d; N** e = v->d + v->n; if (i != e) { do { N* n = *i; ++i; const char* q = n->s; C } while (i != e); return 0; } return 0;','N** e = v->d + v->n; N** i = v->d; if (i != e) { do { N* n = *i; ++i; const char* q = n->s; C } while (i != e); } return 0;','N** i = v->d; N** e = i + v->n; if (i != e) { do { N* n = *i; ++i; const char* q = n->s; C } while (i != e); } return 0;','u32 k = v->n; N** i = v->d; N** e = i + k; if (i != e) { do { N* n = *i; ++i; const char* q = n->s; C } while (i != e); } return 0;']
for a,o in (('00b20f0c',10),('00b212f8',7)):
 C(a,'P1TPKc',*['extern "C" int fn_00bc97a0(const char*, const char*);\nstruct N { int x[3]; const char* s; }; struct V { int x; u32 n; N** d; }; struct T { int x[%d]; V v; };\nN* f(T* t, const char* s) { V* v = &t->v; %s }'%(o,sh.replace('C',c).replace('RR','goto out;' if 'out:' in sh else 'return n;')) for sh in SH for c in C2])
if __name__=='__main__': main()
