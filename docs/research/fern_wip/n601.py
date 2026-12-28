import os,sys; S=os.environ['S']; sys.path.insert(0,S); from n600 import *
BB.clear()
ORS={'0':'*st |= getint(@);','1':'*st = getint(@) | *st;','2':'{ int r = getint(@); *st |= r; }','3':'*st = *st | getint(@);'}
CO={'0':'*st != 0 || *f != \':\'','1':'*st == 0 && *f == \':\'','2':'*st != 0 || *f != \':\''}
def bod(o,o3,c,inc):
  A=lambda oo,x: ORS[oo].replace('@',x)
  if inc=='0': p='++f; ';q='f, l'
  else: p='';q='++f, l'
  def st(x,oo): 
    e=p+A(oo,q+x)
    return "if (%s) { %s } else *st |= 2;"%(CO['1'],e) if c=='1' else "if (%s) *st |= 2; else { %s }"%(CO['0'],e)
  return A(o,'f, l, 0, 23, t[2]')+'\n  '+st(', 0, 59, t[1]',o)+'\n  '+st(', 0, 59, t[0]',o3)+'\n  return f;'
for o in ORS:
  for o3 in ORS:
    for c in '01':
      for i in '01': BB[o+o3+c+i]=bod(o,o3,c,i)
J=[(mk(p,g,b),p+g+b) for p in PN for g in '12' for b in BB]
if __name__=='__main__':
  r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:12]); print(run(a,sy,[J[x[2]] for x in r[:40]],['-O2'])[:3]); open(S+'/tg0.cpp','w').write(J[r[0][2]][0])
