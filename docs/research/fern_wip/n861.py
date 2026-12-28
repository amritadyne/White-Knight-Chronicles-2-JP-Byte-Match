import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n860 import *
J0='#define XS_FILLG 1\n#define XS_DTJ\n#define XS_TIDY_CALL\n'
def R(*p):
  def f(t):
    for a,b in p: assert a in t,a; t=t.replace(a,b)
    return t
  return f
V={'0':R(),
'psg':R(('bool sg = ','u32 sg = '),(" == '-';"," == '-' ? 1 : 0;")),
'co':R(('      gs.insert(o -= *q, 1, \',\');',"      o -= *q; gs.insert(o, 1, ',');")),
'idx':R(('p = (char*)gs.cstr();','p = &gs.at(0);')),
'zz':R(('  u32 z;\n  z = be + af + tr + n;\n  z =','  u32 z = be + af + tr + n;\n  z =')),
'zs':R(('z = be + af + tr + n;','z = n + (be + af) + tr;')),
'zt':R(('z = be + af + tr + n;','z = (be + af) + (tr + n);')),
'zu':R(('z = be + af + tr + n;','z = be + af + n + tr;')),
'e2':R(('  const char* e;\n    if ((e = mchr_@(p, \'e\', n)) == 0)','  const char* e = mchr_@(p, \'e\', n);\n    if (e == 0)')),
'ptd':R(("  char pt[3];\n  pt[0] = lcv_@()->dp[0]; pt[1] = 'e'; pt[2] = '\\0';","  char pt[3] = { lcv_@()->dp[0], 'e', '\\0' };")),
'ptd2':R(("pt[0] = lcv_@()->dp[0]; pt[1] = 'e';","pt[1] = 'e'; pt[0] = lcv_@()->dp[0];")),
'cp':R(('mchr_@(p, pt[0], n)','mchr_@(p, *pt, n)')),
'eo':R(('e - p + 1, af','(u32)(e - p) + 1, af'),('gs.insert(e - p, be','gs.insert((u32)(e - p), be')),
'en':R(('gs.insert(e - p + 1, af, \'0\'); gs.insert(e - p, be, \'0\');','u32 w = e - p; gs.insert(w + 1, af, \'0\'); gs.insert(w, be, \'0\');')),
'cw':R(('while (*q','for (; *q'),('o - sg)','o - sg; )')),
'cq':R(('    const char* q = g.cstr();\n    u32 o = cspn_@(gs.cstr(), pt);','    u32 o = cspn_@(gs.cstr(), pt);\n    const char* q = g.cstr();')),
'bz':R(('be = 0; af = 0; tr = 0;\n    n = gs.size();','n = gs.size();\n    be = 0; af = 0; tr = 0;')),
'kc':R(('const E ks','E ks')),
}
if __name__=='__main__':
  J=[(fp(J0,0,V[v]),v) for v in V]
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r]); open(S+'/ng_%s.cpp'%AP,'w').write(J[r[0][2]][0])
