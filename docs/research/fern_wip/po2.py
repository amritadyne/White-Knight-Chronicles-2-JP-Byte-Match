import po1,pn8
from po1 import *
o8['X']=['if (likely(t7(&g.F, n))) continue; if (o) { DT(n); sg.al->v1(n, TG, 0, 0); }','if (unlikely(!t7(&g.F, n))) { if (o) { DT(n); sg.al->v1(n, TG, 0, 0); } }']
W0=o8['W'][:]
o8['W']=W0[1:]+W0[:1]
o8['N']=['','u32','int','P']
o8['B']=['if (n == 0) continue; fn_00adf308(n, n1);','if (n) fn_00adf308(n, n1); else continue;','if (n) fn_00adf308(n, n1);','if (unlikely(n == 0)) continue; fn_00adf308(n, n1);']
def g12(c):
    s=g11(c)
    if c['N'] in('u32','int'):
        s=re.sub(r'([MC])\* n = \([MC]\*\)(sg\.al->v0\([^;]*\));',lambda k:'%s n = (%s)%s;'%(c['N'],c['N'],k[2]),s)
        for t,fs in (('M',('fn_00adf308','fn_00adfefc')),('C',('fn_00adf134','fn_00adf080'))):
            for f in fs: s=re.sub(r'(?<!void )'+f+r'\(n\b',f+'((%s*)n'%t,s)
        s=s.replace('t7(&g.m, n)','t7(&g.m, (M*)n)').replace('t7(&g.c, n)','t7(&g.c, (C*)n)').replace('t7(&h->m, n)','t7(&h->m, (M*)n)').replace('t7(&h->c, n)','t7(&h->c, (C*)n)').replace('v1(n,','v1((void*)n,')
    if c['N']=='P':
        s=re.sub(r'([MC])\* n = \([MC]\*\)(sg\.al->v0\([^;]*\));',lambda k:'void* n = %s;'%k[2],s)
        for t,fs in (('M',('fn_00adf308','fn_00adfefc')),('C',('fn_00adf134','fn_00adf080'))):
            for f in fs: s=re.sub(r'(?<!void )'+f+r'\(n\b',f+'((%s*)n'%t,s)
        s=re.sub(r't7\(&(g\.|h->)(m|c), n\)',lambda k:'t7(&%s%s, (%s*)n)'%(k[1],k[2],k[2].upper()),s)
    return s
if __name__=='__main__': desc(a6,o8,g12,95)
