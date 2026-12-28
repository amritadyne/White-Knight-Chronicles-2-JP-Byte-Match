import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n873 import *
def spl(m):
  def f(t):
    i=t.index('  u32 z;\n'); a,b=t[:i],t[i:]
    b=re.sub(r'\bp\b','s',b)
    if m==0: a=a.replace('    p = (char*)gs.cstr();','    s = gs.cstr();').replace("  pt[0] = ","  const char* s = p;\n  pt[0] = ",1)
    elif m==1: a=a.replace('    p = (char*)gs.cstr();','    p = (char*)gs.cstr();')+'  const char* s = p;\n'
    elif m==2: a=a.replace('    p = (char*)gs.cstr();','    s = gs.cstr();').rstrip('\n'); assert a.endswith('}'); a=a.replace('    s = gs.cstr();','    s = gs.cstr();')+' else s = p;\n'; a=a.replace("  pt[0] = ","  const char* s;\n  pt[0] = ",1)
    elif m==3: a=re.sub(r'\bp\b','s',a[a.index('{'):]).join(['','']) if 0 else a.replace("  bool sg","  const char* s = p;\n  bool sg",1).replace("  u32 sg","  const char* s = p;\n  u32 sg",1); k=a.index('sg ='); a=a[:k]+re.sub(r'\bp\b','s',a[k:]).replace('(char*)','')
    return a+b
  return f
if __name__=='__main__':
  J=[(fp(OA,31,lambda t:X[x](spl(m)(V[s](t)))),'%d%s/%s'%(m,s,x)) for m in range(4) for s in ('0','psg') for x in ('0','lab')]
  r=run(AP,YP,J,['-O2']); print([x[:2] for x in r]);open(S+'/ng_%s.cpp'%AP,'w').write(J[r[0][2]][0])
