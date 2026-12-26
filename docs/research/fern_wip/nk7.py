import nk6; from nk6 import *
D=[]
for i in range(9):
  for j in range(9): D+= [(i,j,0),(i,j,1)]
O2=dict(o=[x for x in ords],loc=D,h=O['h'],gd=O['gd'],nt=['p->next','nx'],up=['a','b','c'],cst=['Bk* ','Bk* const '],wh=['n','inline','ref'])
def build(o):
  i,j,w=o['loc']; L=[]
  up={'a':'h->used -= p->size;','b':'h->used = h->used - p->size;','c':'h->used += -p->size;'}[o['up']]
  st=[ST[k] for k in o['o']]; st=[up if s==ST[1] else s for s in st]
  pd=nd=False
  for k in range(9):
    e=[]
    if k==i: e.append(o['cst']+'pv = p->prev;')
    if k==j: e.append(o['cst']+'nx = p->next;')
    if w: e.reverse()
    L+=e
    if k==i: pd=True
    if k==j: nd=True
    if k<8:
      s=st[k]
      if pd: s=s.replace('p->prev','pv')
      if nd: s=s.replace('p->next','nx') if not s.startswith('if') or 1 else s
      L.append(s)
  b=' '.join(L); r=T=None
  b=o['gd']+' '+b+' delete p;'+(' }' if '{' in o['gd'] else '')
  if o['h'].startswith('Hp&'): b='Hp& hr = *h; '+b.replace('h->','hr.')
  if o['h']=='inl': return t+'static inline void go(Hp* h, Bk* p) { %s }\nvoid f(Hp* h, Bk* p) { go(h, p); }'%b
  if o['h']=='inlr': return t+'static inline void go(Hp& h, Bk* p) { %s }\nvoid f(Hp* h, Bk* p) { go(*h, p); }'%b.replace('h->','h.')
  return t+'void f(Hp* h, Bk* p) { %s }'%b
if __name__=='__main__': alt('00b89b98','P2HpP2Bk',build,O2,rounds=6,pairs=200)
