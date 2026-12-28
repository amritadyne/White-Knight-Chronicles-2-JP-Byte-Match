import sys,re,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from kp import run
S='/tmp/claude-0/s/551377546439/scratchpad'; b=open(S+'/z_s_ini.cpp').read()
o='static inline char* mk(const char* p, char*, const Cv& c) { u32 n = fn_00b93984(p) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++p) *k = *p; return q; }'; assert o in b
V={'0':o}
def mk(sig,body): return 'static inline char* mk(%s, char*, const Cv& c) { %s }'%(sig,body)
B1='u32 n = fn_00b93984(p) + 1; char* q = new char[n]; char* k = q; for (; 0 < n; --n, ++k, ++p) *k = *p; return q;'
V['a']=mk('const char* p',B1); V['b']=mk('const char* p',B1.replace('*k = *p','*k = (char)(u8)*p')); V['c']=mk('const char* p',B1.replace('u32 n = fn','u32 n; n = fn'))
V['d']=mk('const char* p','sz n = fn_00b93984(p) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++p) *k = *p; return q;').replace('sz n','__SIZE_TYPE__ n')
V['e']=mk('const char* p',B1.replace('++k, ++p)','++p, ++k)')); V['f']=mk('const char* p',B1.replace('for (; 0 < n; --n, ++k, ++p) *k = *p;','while (0 < n) { *k = *p; --n; ++k; ++p; }')); V['g']=mk('const char* p',B1.replace('for (; 0 < n; --n, ++k, ++p) *k = *p;','for (; 0 < n; --n) *k++ = *p++;')); V['h']=mk('const char* p','u32 n = fn_00b93984((const char*)p) + 1; char* q = new char[n]; for (char* k = q; 0 < n; --n, ++k, ++p) *k = *p; return q;')
C={'0':[],'li':[('init() {\n  Li l;','init() {\n  Li l; Lc* pp = fn_00b90cf0();')],}
decl=re.search(r'.*fn_00b93984\(.*?;',b); print(b.count('fn_00b93984'), re.findall(r'[^\n;]*fn_00b93984[^\n;]*throw[^\n;]*;',open('include/wkc2_xstring.h').read())[:2])
i=b.index('  Li l;'); print(b[i-60:i+420])
E={'0':('',''),'gp':('m_8 = mk(p->b','m_8 = mk((const char*)p->b'),'gr':('m_8 = mk(p->b','m_8 = mk(l.gr(p)'),'st':('m_8 = mk(p->b','const char* s1 = p->b; m_8 = mk(s1'),'df':('const Lc* p = fn_00b90cf0();','const Lc* p; p = fn_00b90cf0();'),'nc':('const Lc* p','Lc* p'),'dd':('const bool df = false;','')}
J=[]
for (v,x),(e,(a,c)) in itertools.product(V.items(),E.items()):
  if a and a not in b: print('no',e); continue
  J.append((b.replace(o,x).replace(a,c) if a else b.replace(o,x),v+e))
r=run('01042f04','_ZN11Np_01042f044initEv',J,['-O2']); print([(z[0],J[z[2]][1]) for z in r][:20])
