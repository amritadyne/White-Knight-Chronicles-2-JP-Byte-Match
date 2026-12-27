import os,bat,itertools,re
t=open(os.environ['S']+'/u2/b7.py').read(); exec(t[:t.index('O=[]')])
D=D.replace('fn_00aa5bb0(long,','fn_00aa5bb0(long long,')
O=[]
z1='g->m_0 = 0; g->l4.a = 0; g->l4.b = 0; g->l4.c = 0; g->l4.d = 0; g->l20.a = 0; g->l20.b = 0; g->l20.c = 0; g->l20.d = 0; g->m_36 = 0; g->m_40 = 0;'
st=['X->a = X; ','X->b = X; ','X->c = -1; ','X->d = 0; ']
for p,inv,inl in itertools.product(itertools.permutations(st),[0,1],[0,1]):
    a=''.join(p)
    if inl==0: b='Ls* l = &g->l4; '+a.replace('X','l')+'Ls* k = &g->l20; '+a.replace('X','k')
    else: b='ini(&g->l4); ini(&g->l20); '
    if inv: b=b.replace('l4','lq').replace('l20','l4').replace('lq','l20')
    b+='fn_00aa4abc(&g->l20, m, g->m_40, 88); g->m_0 = 1;'
    O.append(D+'static inline void ini(Ls* l) { '+a.replace('X','l')+'}\nint f() { long long z; Gi* g = &g_01534a84_; '+z1+' fn_00aa5bb0(z, "sgx-bmg-nslot", &g->m_40, 32); void* m = fn_00aa6780(g->m_40 * 88, 1); g->m_36 = (u32)m; if (m == 0) return 0; '+b+' return 1; }\n// as ._Z1fv 00a7b020\n')
go('00a7b020',O)
