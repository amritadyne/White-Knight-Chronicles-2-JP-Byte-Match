exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
import itertools
def GD(t,n,ini='{1}'): return ('extern "C" { extern %s %s; }\n'%(t,n),'%s %s = %s;\n'%(t,n,ini))
def go(a,sg,m,O,ret,w=500):
    try: G(a,sg,m,O,ret,w=w)
    except Exception as e: print(a,'ERR',e)
def sf(ret,n,args): return (('fn_'+n,'extern "C" %s fn_%s(%s);\n'%(ret,n,args)),('stub_'+n,stub(ret,'stub_'+n,args)))
PR_='struct Pp { int a, b; };\n'
BS='struct Bs { void* m_0; int m_4; int z[%d]; int m_64, m_68; };\n'
PV='struct Pv { void* p; int n; };\n'
