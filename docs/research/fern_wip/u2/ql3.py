from qt import *
a='00e00a60'; p,_=build(a,1,'do','pl'); V=[];N=[]
def add(n,pp,q,pre=PRE): V.append(pre+pp+q); N.append(n)
OO='struct O { inline hkBool operator()(D a, D b) { return a->k < b->k; } };'; assert OO in p
hb={'vb':PRE,'int':PRE.replace('hkBool(bool b) : v(b) {}','hkBool(int b) : v(b) {}'),'asg':PRE.replace('hkBool(bool b) : v(b) {}','hkBool(bool b) { v = (char)b; }'),'neq':PRE.replace('return v != 0;','return v;'),'boolmem':PRE.replace('char v;','bool v;').replace('return v != 0;','return v;')}
fs={'gt':OO.replace('a->k < b->k','b->k > a->k'),'const':OO.replace('D a, D b','const C5* a, const C5* b'),'static':'struct O { static hkBool operator_(D a, D b) { return a->k < b->k; } };','ptrc':OO.replace('D a, D b','C5* const a, C5* const b'),'refptr':OO.replace('D a, D b','const C5& a, const C5& b').replace('->','.'),'loc':OO.replace('return a->k < b->k;','const u32 x = a->k; const u32 y = b->k; return x < y;'),'orig':OO}
for h in hb:
  for f in fs:
    for sw in ('pl','x'):
      q=frm('do',sw)+Q; pp=p.replace(OO,fs[f])
      if f=='static': q=q.replace('less(','L::operator_(')
      if f=='refptr': q=q.replace('less(a[j], m)','less(*a[j], *m)').replace('less(m, a[i])','less(*m, *a[i])')
      if f=='static': pp=pp.replace('operator_','lt'); q=q.replace('operator_','lt')
      add((h,f,sw),pp,q,hb[h])
with contextlib.redirect_stdout(io.StringIO()): r,R=go(a,V,N,0)
for i in sorted(range(len(r)),key=lambda i:r[i])[:14]: print(r[i],N[i],len(R[i][1]) if not isinstance(R[i],str) else R[i][:100])
