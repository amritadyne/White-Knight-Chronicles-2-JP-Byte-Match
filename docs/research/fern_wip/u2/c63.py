import c60; from c60 import *
LOO='u32 lo = 0; u32 hi = count - 1; int mid = 0;'
LX={'lhm':LOO,'hlm':'u32 hi = count - 1; u32 lo = 0; int mid = 0;','hml':'u32 hi = count - 1; int mid = 0; u32 lo = 0;','mhl':'int mid = 0; u32 hi = count - 1; u32 lo = 0;'}
KQ={'-':[],'r':[('if (e->key == key) {','if (key == e->key) {')],'k':[('if (e->key == key) {','u32 k = e->key; if (k == key) {'),('if (e->key > key) {','if (k > key) {')]}
CQ={'-':'if (n() > pos','m':'if (m > pos','um':'if ((u16)m > pos','l':'if (pos < m','ul':'if (pos < (u16)m'}
KY={'-':'key >= entry(t[pos])->key','l':'entry(t[pos])->key <= key','b':'entry_of(block->base, t[pos])->key <= key'}
MQ={'-':'if (m >= pos) {','l':'if (pos <= m) {','n':'if (n() >= pos) {','nn':'if (!(m < pos)) {'}
INS2['-']=T1
AXs=[LX,KQ,CQ,KY,MQ,UPF,INS2,KA,A1,A2]
def srcs(k):
    l,q,c_,y,m,u,i,o,a,z=k
    if (i=='A')!=(o=='A') or (a=='-' and z=='yy'): return None
    try: return rp(s57,(LOO,LX[l]),*KQ[q],(CQ['-']+' && '+KY['-'],CQ[c_]+' && '+KY[y]),(MQ['-'],MQ[m]),*UPF[u],(HD0,KA[o]),(T1,INS2[i]),(F1,A1[a]),(F2,A2[z]))
    except AssertionError: return None
if __name__=='__main__':
    rnd=random.Random(2); G=[('hlm',q,c_,y,'-','-',i,'-','-','-') for q in KQ for c_ in CQ for y in KY for i in ('-','l')]
    G+=[k for k in (tuple(rnd.choice(list(x)) for x in AXs) for _ in range(300)) if k not in G][:200]
    climb5('00bf5754','00bf5754',srcs,AXs,G,70)
