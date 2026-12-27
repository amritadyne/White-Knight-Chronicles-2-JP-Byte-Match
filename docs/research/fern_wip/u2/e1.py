import os,re,itertools
exec(open(os.environ['S']+'/u2/i.py').read().split('# record writers')[0])
H='''struct Gl { u32 z[10]; int m_40; }; extern Gl g_01538b14_;
extern "C" { void fn_00a92520(); void fn_00a91634(); int fn_00a9c218(int*, int); int fn_00a9c294(int*, int, int); int fn_00a9c3ac(int); void fn_00a9e26c(int*, int, int, float); void fn_00aa28c4(int*, int, int); void fn_00aa2f84(int*, int, int, float); }
'''
def E(a,sig,m,bodies): go(a,[H+'void f(%s) { %s }\n// as ._Z1f%s %s\n'%(sig,b,m,a) for b in bodies])
def al(get,use,pre='',post=''):
    O=[]
    for n in ['g_01538b14_.m_40 * 4','sizeof(int) * g_01538b14_.m_40']:
        for lock in [0,1]:
            for cst in ['int* b = (int*)__builtin_alloca(%s);'%n]:
                O.append(pre+('fn_00a92520(); '+cst if lock==0 else cst+' fn_00a92520();')+' int n = %s; fn_00a91634(); %s'%(get,use)+post)
    return O
E('00aa2938','int x','i',al('fn_00a9c218(b, 0)','fn_00aa28c4(b, n, x);'))
E('00aa335c','int k, int x, float v','iif',al('fn_00a9c294(b, k, 1)','fn_00aa2f84(b, n, x, v);'))
E('00a9e2f4','float x, float y','ff',al('fn_00a9c218(b, 0)','int v; if (x >= 1.0f) v = 4096; else if (x < -1.0f) v = -4096; else v = (int)(x * 4096.0f); fn_00a9e26c(b, n, v, y);')+al('fn_00a9c218(b, 0)','fn_00a9e26c(b, n, x >= 1.0f ? 4096 : x < -1.0f ? -4096 : (int)(x * 4096.0f), y);'))
E('00a9e798','int k, int x, float v','iif',al('fn_00a9c294(b, k, 0)','fn_00a9e26c(b, n, fn_00a9c3ac(x < -128 ? -128 : x > 128 ? 128 : x), v);')+al('fn_00a9c294(b, k, 0)','int q = -128; if (x > -129) { q = x; if (x > 128) q = 128; } fn_00a9e26c(b, n, fn_00a9c3ac(q), v);'))
