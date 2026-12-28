from bv import *
s=g('00de1b38')
i=s.index('struct St : Sh {')
mk=lambda lv,ct:''.join('struct L%d : %s { L%d(int) %s {} %s };'%(k,'Sh' if k==0 else 'L%d'%(k-1),k,': Sh(0)' if k==0 else ': L%d(0)'%(k-1),ct) for k in range(lv))
V=[]
for lv in (1,2):
    for ct in ('','virtual void b5() const;'):
        V.append((s[:i]+mk(lv,ct)+s[i:]).replace('struct St : Sh {','struct St : L%d {'%(lv-1)).replace(': Sh(0) { m_16 = h->m_16',': L%d(0) { m_16 = h->m_16'%(lv-1)))
# shape chain extra levels
for a,b in (('struct Hs : Sp { Hs() : Sp(13) {} virtual void a4(); };','struct Hs : Sp { Hs() : Sp(13) {} virtual void a4(); }; struct Ht : Hs { };'),):
    x=s.replace(a,b).replace('struct Sh : Hs','struct Sh : Ht'); V.append(x)
    V.append((x[:x.index('struct St : Sh {')]+mk(1,'')+x[x.index('struct St : Sh {'):]).replace('struct St : Sh {','struct St : L0 {').replace(': Sh(0) { m_16 = h->m_16',': L0(0) { m_16 = h->m_16'))
go('00de1b38',V)
s=g('00e61da4'); V=[]
for lv in (1,2,3):
    c='virtual void c0(); };'
    b=s.index('struct GD : CB'); L=''.join('struct L%d : %s { L%d(hkFinishLoadedObjectFlag f) : %s(f) {} };'%(k,'CB' if k==0 else 'L%d'%(k-1),k,'CB' if k==0 else 'L%d'%(k-1)) for k in range(lv))
    V.append((s[:b]+L+s[b:]).replace('struct GD : CB','struct GD : L%d'%(lv-1)).replace(') : CB(f), m_12',') : L%d(f), m_12'%(lv-1)))
go('00e61da4',V)
