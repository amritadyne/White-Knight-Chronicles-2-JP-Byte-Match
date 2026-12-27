import os,re,itertools,subprocess
S=os.environ['S']
t=open(S+'/u2/h6.py').read(); exec(t[:t.index("H='''typedef long")])
t3=open(S+'/u2/h2.py').read()
FI='static inline Rc* fi() { int t = fn_00aacba8(); Rc* a = 0; int i; for (i = 0; i < g_0153abd0_.m_8; i++) if (g_0153abd0_.m_4[i].id == t) break; if (i < g_0153abd0_.m_8) return &g_0153abd0_.m_4[i]; return &g_0153abd0_.m_4[g_0153abd0_.m_12]; }'
import sys; sys.path.insert(0,'/home/user/land/tools')
from check import load_functions
F=load_functions()
for a in sorted(F):
    if not (0xaaa1b4<=a<0xaab868) or F[a] not in (168,172,180,228): continue
    A='%08x'%a
    if os.path.exists(S+'/gm/u2_%s.cpp'%A): continue
    d=subprocess.run(['python3',S+'/hd.py',A],capture_output=True,text=True).stdout
    if '0153abd0' not in d: print('no',A); continue
    k={168:r'lwz r3,(\d+)\(r9\); \w+ blr',172:r'lwz r3,(\d+)\(r9\); \w+ extsw r3,r3',180:r'stw r31,(\d+)\(r9\)',228:r'stw r31,(\d+)\(r9\)'}[F[a]]
    m=re.search(k,d)
    if not m: print('?',A,d[-300:]); continue
    o=int(m.group(1)); ty='int' if F[a] in (172,180) else 'void*'
    fn=re.search(r'fnptr (\w+)',d)
    H='struct Dv { char z[%d]; %s m; char y[%d]; }; struct Rc { int id; Dv* m_4; u32 m_8; int m_12; }; struct Gr { u32 a; Rc* m_4; int m_8, m_12; }; extern Gr g_0153abd0_; extern "C" int fn_00aacba8(); '%(o,ty,312-o)+('extern "C" void fn_%s();'%fn.group(1) if fn else '')+'\n'+FI+'\nstatic inline Dv* dv() { Rc* r = fi(); return &r->m_4[r->m_12]; }\n'
    if F[a] in (168,172): E(A,'','v',['return dv()->m;'],ty)
    elif F[a]==180: E(A,'int x','i',['dv()->m = x;'])
    else: E(A,'void* x','Pv',['Dv* d = dv(); void* o = d->m; if (x == 0) x = (void*)fn_%s; d->m = x; return o;'%fn.group(1)],'void*')
