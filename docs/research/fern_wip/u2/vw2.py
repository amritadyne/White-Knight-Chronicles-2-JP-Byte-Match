import os;S=os.environ['S'];src=open(S+'/u2/vw.py').read()
import sys;sys.argv=['x','1','1']
exec(src[:src.index('import time;')])
PW+=['  T* pw = w.p; const T* pc = 0;\n']; b0=mk([7,3,0,0,0,0,0,3,0,3,0,3]); D=PW[7]; assert D in b0
h0='::insert_n(It w, u32 n, const T& v) {\n'+D
V={'base':b0,
'after_tmp':b0.replace(D,'').replace('  u32 cap = capacity();','  T* pw = w.p;\n  u32 cap = capacity();'),
'after_cap':b0.replace(D,'').replace('  u32 cap = capacity();','  u32 cap = capacity();\n  T* pw = w.p;'),
'constIt':b0.replace(D,'  const It& q = w; T* pw = q.p;\n'),
'refp':b0.replace(D,'  T*& pw = w.p;\n').replace('base(w)','((T*)(u32)w.p)'),
'n0ret':b0.replace('  if (n == 0) ;','  if (n == 0) return;'),
'n0use':b0.replace('  if (n == 0) ;','  if (n == 0) pw = 0;'),
'wrap':b0.replace(h0,'::insert_n(It w_, u32 n, const T& v) {\n  It w = w_; T* pw = w.p;\n'),
'wrap2':b0.replace(h0,'::insert_n(It w_, u32 n, const T& v) {\n  It w = w_; T* pw = w_.p;\n'),
'wrap3':b0.replace(h0,'::insert_n(It w_, u32 n, const T& v) {\n  T* pw = w_.p; It w(pw);\n'),
'wrap4':b0.replace(h0,'::insert_n(It w_, u32 n, const T& v) {\n  T* const w0 = w_.p; It w(w0); T* pw = w.p;\n'),
'pwarg':b0.replace(D,'').replace('pw','w.p'),
'allbase':b0.replace(D,'').replace('pw','base(w)'),
'iter':b0.replace(D,'  It q = w;\n').replace('pw','q.p'),
}
def f(t):
    i,(n,z)=t; r=compf('8insert_nE',i,z,['-O2']); return n,z!=b0,(bat.sc(T,r[1]),len(r[1]),sum(a!=b for a,b in zip(T,r[1]))) if r!='x' else ERR[-1][-200:]
if __name__=='__main__':
    for x in ThreadPool(4).map(f,list(enumerate(V.items()))): print(x)
