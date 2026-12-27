import os,bat,itertools,re
exec(open(os.environ['S']+'/u2/b1.py').read().split("W='if (n &&")[0])
D='''struct Ls { Ls* a; Ls* b; int c; int d; }; struct Gi { u32 m_0; Ls l4; Ls l20; u32 m_36; int m_40; }; Gi g_01534a84_;
extern "C" { void fn_00aa5bb0(long, const char*, int*, int); void* fn_00aa6780(int, int); void fn_00aa4abc(Ls*, void*, int, int); }
'''
D=D.replace('void fn_00aa5bb0(long, const char*, int*, int);','void fn_00aa5bb0(long, const char*, int*, int);')
O=[]
z1='g->m_0 = 0; g->l4.a = 0; g->l4.b = 0; g->l4.c = 0; g->l4.d = 0; g->l20.a = 0; g->l20.b = 0; g->l20.c = 0; g->l20.d = 0; g->m_36 = 0; g->m_40 = 0;'
for z,i1,rt in itertools.product([z1,z1.replace('g->','g_01534a84_.')],['l->b = l->a = l; l->c = -1; l->d = 0;','l->b = l; l->a = l; l->c = -1; l->d = 0;','l->b = l; l->c = -1; l->d = 0; l->a = l;','l->a = l; l->b = l; l->c = -1; l->d = 0;','l->a = l->b = l; l->c = -1; l->d = 0;'],[0,1]):
    i2=i1.replace('l','k')
    b='Ls* l = &g->l4; '+i1+' Ls* k = &g->l20; '+i2+' fn_00aa4abc(k, (void*)g->m_36, g->m_40 * 1, 88); g->m_0 = 1; '
    O.append(('Gi* g = &g_01534a84_; ')+z+' fn_00aa5bb0(0, "sgx-bmg-nslot", &g->m_40, 32); void* m = fn_00aa6780(g->m_40 * 88, 1); g->m_36 = (u32)m; '+('if (m) { '+b.replace('(void*)g->m_36','m')+'return 1; } return 0;' if rt==0 else 'if (m == 0) return 0; '+b.replace('(void*)g->m_36','m')+' return 1;'))
G('00a7b020',D,'int f()','_Z1fv',O+[o.replace('fn_00aa5bb0(0, ','fn_00aa5bb0(z, ').replace('Gi* g','long z; Gi* g') for o in O])
