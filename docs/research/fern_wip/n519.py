import sys,itertools,re; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n518; from n518 import *
i=head.index('struct V4 {'); print(head[i:i+200])
j=head.index('struct Bx {'); print(head[j:j+100])
ZZ.update({'A':('int k = n.cnt;','for (int i = 0; i < k; i++) { const u16* z = (const u16*)(p + '+M+') + 3 + i * 8; '),
 'B':('int k = n.cnt;','for (int i = 0; i < k; i++) { const u16* z = (const u16*)&p['+M+'] + (i * 8 + 3); '),
 'C':('int k = n.cnt; const u16* z;','for (int i = 0; i < k; i++) { z = &p['+M+' + i].kh; '),
 'D':('int k = n.cnt;','const Pr* r = p + '+M+'; for (int i = 0; i < k; i++) { const u16* z = &r->kh + i * 8; ')})
BC={'0':[],'c1':[('struct Bx { V4 lo, hi; };','struct Bx { V4 lo, hi; Bx() {} Bx(const Bx& a) : lo(a.lo), hi(a.hi) {} };')],'c2':[('struct Bx { V4 lo, hi; };','struct Bx { V4 lo, hi; Bx() {} Bx(const Bx& a) { lo = a.lo; hi = a.hi; } };')],'c3':[('Bx c = b;','Bx c; c.lo.q = b.lo.q; c.hi.q = b.hi.q;')],'c4':[('Bx c = b;','Bx c; { const Bx* bb = &b; c.lo.q = bb->lo.q; c.hi.q = bb->hi.q; }')]}
def base(lp,e,zz): return ap(mk3(lp,e,'6',zz,'w'),MX['x'])
if __name__=='__main__':
  J=[]
  for lp,e,zz,bc in itertools.product('da','a','yABCDpt',BC):
    t=ap(base(lp,e,zz),BC[bc])
    if t: J.append((t,'_'.join((lp,e,zz,bc))))
    else: print('no',bc)
  r=run('01023548',SY3,J,HK); print([(z_[0],J[z_[2]][1],z_[1][:900] if z_[0]>9000 else '') for z_ in r][:30]); open(S+'/w101.cpp','w').write(J[r[0][2]][0])
