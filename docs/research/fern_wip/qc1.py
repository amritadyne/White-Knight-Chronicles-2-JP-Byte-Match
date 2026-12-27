import re,os,itertools
from pk8 import desc
from pw1 import F,add,run,S
F.clear(); a='00acabd8'
s=re.sub(r'\n// as.*','',open(S+'/keep/tw_00acabd8.cpp').read()); i=s.rindex('int f(Op* a')
H=s[:i]+'''static inline bool ing(s64 v, s64 l, s64 h) { return v > l && v < h; }
static inline s64 mm(const s64& a, const s64& b) { return a < b ? a : b; }
'''
h=H+'''int f(Op* a, Op* b) { if (@E0) return 0; Op_tw* a1 = (Op_tw*)a; Op_tw* b1 = (Op_tw*)b; const P* p = &@Pa->p; if (!isP(p) || @La->a128 == 0) return 0; const P* q = &@Pb->p; if (!isP(q) || !(vq(@Va, @Vb) || nmq(p->nm, q->nm))) return 0;
@B return @R; }'''
VA=['a1->p.v','a->p.v','p->v','((const P_tw*)p)->v']; VB=['q->v','b->p.v','b1->p.v','((const P_tw*)q)->v']
bods=[]
for lo in ('b->a184',):
  for y in ('s64 y = a->a112; s64 l = a->a128; s64 lo = b->a184; char* s = b->a192; s64 e = @SUM; char* d = a->a144;','s64 y = a->a112; s64 lo = b->a184; s64 l = a->a128; s64 e = @SUM; char* s = b->a192; char* d = a->a144;','s64 lo = b->a184; s64 y = a->a112; s64 e = @SUM; char* s = b->a192; char* d = a->a144; s64 l = a->a128;','s64 x = b->a184; s64 lo = b->a184; s64 y = a->a112; s64 l = a->a128; char* s = b->a192; char* d = a->a144; s64 e = @SUM;'):
      bods.append(y+' if (y >= lo && y < e) { s64 o = y - lo; s64 n = @MN; mc(d, @SO, n); @U1 } else @T2 { s64 o = lo - y; s64 n = l - o; mc(@DO, s, n); @U2 }')
o1=dict(E0=['b == a','a == b'],Pa=['a','a1'],Pb=['b1','b'],La=['a','a1'],Va=VA,Vb=VB,B=bods,R=['0 == a->a128','a->a128 == 0'],
 SUM=['b->a168 + b->a184','b->a184 + b->a168','lo + b->a168','b->a168 + lo'],MN=['mn(b->a168 - o, l)','mn(l, b->a168 - o)','mm(b->a168 - o, l)','mn(e - y, l)'],SO=['s + o','o + s'],DO=['d + o','o + d'],
 T2=['if (in2(y + l, lo, e))','if (in2(l + y, lo, e))','if (s64 z = y + l; 0)','{ s64 z = y + l; if (z > lo && z < e)','{ s64 z = l + y; if (z > lo && z < e)','if (y + l > lo && y + l < e)','if (lo < y + l && y + l < e)','if (ing(y + l, lo, e))'],
 U1=['a->a128 -= n; a->a112 += n; a->a144 = n + d; a->a176 += n;','a->a128 -= n; a->a112 += n; a->a144 = d + n; a->a176 += n;','a->a128 -= n; a->a112 += n; a->a144 += n; a->a176 += n;','a->a128 = a->a128 - n; a->a112 = a->a112 + n; a->a144 = d + n; a->a176 = a->a176 + n;','a->a112 += n; a->a176 += n; a->a144 += n; a->a128 -= n;','a->a176 += n; a->a112 += n; a->a128 -= n; a->a144 += n;'],
 U2=['a->a128 -= n; a->a176 += n;','a->a176 += n; a->a128 -= n;','a->a176 = n + a->a176; a->a128 -= n;'])
o1['T2'].pop(2)
def g(c):
    x=h.replace('@B',c['B'])
    for k in ('E0','Pa','Pb','La','Va','Vb','R','SUM','MN','SO','DO','U1','U2'): x=x.replace('@'+k,c[k])
    t=c['T2']; 
    if t[0]=='{': 
        i=x.index('@T2'); x=x[:i]+t+x[i+3:]; j=x.rindex(' return '); x=x[:j]+' }'+x[j:]
    else: x=x.replace('@T2',t)
    return x
if __name__=='__main__': desc(a,o1,g,100)
