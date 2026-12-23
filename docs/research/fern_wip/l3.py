import l1; from l1 import *
import re
F.clear()
LT=['if (!a) return b != 0; if (!b) return false; return fn_00bc97a0(a, b) < 0;',
'if (!a) return b != 0; if (!b) return false; if (fn_00bc97a0(a, b) < 0) return true; return false;',
'if (!a) { if (b) return true; return false; } if (!b) return false; if (fn_00bc97a0(a, b) < 0) return true; return false;',
'if (a && b) return fn_00bc97a0(a, b) < 0; return !a && b;',
'if (a == 0) return b ? 1 : 0; if (b == 0) return 0; return fn_00bc97a0(a, b) < 0 ? 1 : 0;',
'return cmp(a, b) < 0;']
CMP='static inline int cmp(const char* a, const char* b) { if (!a) return b ? -1 : 0; if (!b) return 1; return fn_00bc97a0(a, b); }\n'
CMP2='static inline int cmp(const char* a, const char* b) { if (a) { if (b) return fn_00bc97a0(a, b); return 1; } return b ? -1 : 0; }\n'
LT.append(LT[-1])
FI={'a':'Nd* find(const Bf& k) { Nd* w = lb(k); return (w == h || lt(k.p, w->k.p)) ? h : w; }',
'b':'Nd* find(const Bf& k) { Nd* w = lb(k); if (w == h || lt(k.p, w->k.p)) return h; return w; }',
'c':'struct It { Nd* p; It(Nd* q) : p(q) {} bool operator==(const It& o) const { return p == o.p; } }; It find(const Bf& k) { It w(lb(k)); return (w == It(h) || lt(k.p, w.p->k.p)) ? It(h) : w; }',
'd':'struct It { Nd* p; It(Nd* q) : p(q) {} bool operator==(const It& o) const { return p == o.p; } }; It find(const Bf& k) { It w(lb(k)); if (w == It(h) || lt(k.p, w.p->k.p)) return It(h); return w; }',
'e':'Nd* find(const Bf& k) { Nd* w = lb(k); if (w == h) return h; if (lt(k.p, w->k.p)) return h; return w; }'}
BB={'0':'if (lt(n->k.p, k.p)) n = n->r; else { w = n; n = n->l; }','1':'if (!lt(n->k.p, k.p)) { w = n; n = n->l; } else n = n->r;'}
b=BFS['d'].replace('DT',DTS[0]); P0=re.sub(r'struct Bf \{.*?\n',lambda m:b,PF,1)
X='00b0c244'
def mk(x,li,fi,bi,g):
    ns='.p' if fi in 'cd' else ''
    h=W+P0+'extern "C" int fn_00bc97a0(const char*, const char*) throw();\n'+(CMP if li!=6 else CMP2)+'static inline bool lt(const char* a, const char* b) { '+LT[li]+' }\nstruct Nd { Nd *l, *p, *r; Bf k; Rx* v; char c; bool nil; };\nstruct Tr { int z; Nd* h; int n; Nd* lb(const Bf& k) { Nd* n = h->p; Nd* w = h; while (!n->nil) { '+BB[bi]+' } return w; } '+FI[fi]+' '
    ty='It' if ns else 'Nd*'
    e='It(h)' if ns else 'h'
    G={'E':'Rx* gt(const char* s) { Bf k(s); %s w = find(k); if (w == %s) return 0; return w%s->v; }','C':'Rx* gt(const char* s) { %s w = find(Bf(s)); if (w == %s) return 0; return w%s->v; }','F':'Rx* gt(const char* s) { %s w = find(s); return w == %s ? 0 : w%s->v; }'}[g]%(ty,e,ns)
    if x=='00b217a4':
        G=G.replace('Rx* gt(','Rx* gt(Rx* d, ')
        G=re.sub(r'if \(w == (.*?)\) return 0; return (\S+);',r'if (w == \1 || !\2) return d; return \2;',G); G=re.sub(r'return w == (\S+) \? 0 : (\S+);',r'if (w == \1 || !\2) return d; return \2;',G)
        return h+G+' };\nstruct T { int z[4]; Tr m; Rx* d; };\nRx* f(T* t, const char* s) { return t->m.gt(t->d, s); }\n// as ._Z1fP1TPKc '+x+'\n'
    return h+G+' };\nstruct T { int z[4]; Tr m; };\nRx* f(T* t, const char* s) { return t->m.gt(s); }\n// as ._Z1fP1TPKc '+x+'\n'
if __name__=='__main__':
    for x in (X,'00b0ca50'):
        for li in range(7):
            for fi in FI:
                for bi in BB:
                    for g in ('E','C'):
                        if x!=X and g=='C': continue
                        F.setdefault(x,[]).append(('%d%s%s%s'%(li,fi,bi,g),mk(x,li,fi,bi,g)))
    import h1
    flags(['-O3'])
    for x in F: go(x,F[x],10,40)
