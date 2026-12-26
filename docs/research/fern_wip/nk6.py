import re,os,itertools
from alt import alt
S=os.environ['S']
t=open(S+'/hkok/00b89d40.cpp').read(); t=t[:t.index('Bk* f(Hp* h')].split('stub_any();\n',1)[1]
if t.startswith('extern "C" void stub_any'): pass
ST=['h->n--;','h->used -= p->size;','h->cnt[h->cat]--;','h->sz[h->cat] -= p->size;','p->prev->hi = p->hi;','p->prev->next = p->next;','if (p->next) p->next->prev = p->prev;','h->cur = p->prev;']
ords=[list(range(8))]
for q in itertools.permutations(range(4)):
  for r in ((4,5,6,7),(5,6,7,4),(5,6,4,7),(4,7,5,6),(7,4,5,6)):
    ords.append(list(q)+list(r)); ords.append(list(r)+list(q))
    for k in range(1,4): ords.append(list(q)[:k]+list(r)+list(q)[k:]) 
O={'o':[' '.join(ST[i] for i in x) for x in ords],
'st':['h->used -= p->size;','{ u32 z = p->size; h->used -= z; }','h->used = h->used - p->size;'],
'pv':['','Bk* pv = p->prev;','Bk* nx = p->next;','Bk* pv = p->prev; Bk* nx = p->next;','Bk* nx = p->next; Bk* pv = p->prev;','Bk& q_ = *p;','const Bk& q_ = *p;'],
'h':['','Hp& hr = *h;','inl','inlr'],
'gd':['if (!p) return;','if (p) {'],
'hc':['h->cat','ct'],
'sz':['h->used -= p->size; h->cnt','h->used -= sz_; h->cnt'],
'del':['delete p;','{ Bk* d = p; delete d; }']}
def build(o):
  b=o['o'].replace('h->used -= p->size;',o['st'])
  pre=''
  if 'pv =' in o['pv']: b=b.replace('p->prev','pv')
  if 'nx =' in o['pv']: b=b.replace('p->next','nx')
  if 'q_' in o['pv']: b=re.sub(r'\bp->(?!prev->|next->)',r'q_.',b).replace('p->prev->','q_.prev->').replace('p->next->','q_.next->')
  if o['hc']=='ct': pre+='u32 ct = h->cat; '; b=b.replace('h->cat','ct')
  b=pre+o['pv']+' '+b
  if o['h'].startswith('Hp&'): b='Hp& hr = *h; '+b.replace('h->','hr.')
  b=o['gd']+' '+b+' '+o['del']+(' }' if '{' in o['gd'] else '')
  if o['h']=='inl': return t+'static inline void go(Hp* h, Bk* p) { %s }\nvoid f(Hp* h, Bk* p) { go(h, p); }'%b
  if o['h']=='inlr': return t+'static inline void go(Hp& h, Bk* p) { %s }\nvoid f(Hp* h, Bk* p) { go(*h, p); }'%b.replace('h->','h.')
  return t+'void f(Hp* h, Bk* p) { %s }'%b
if __name__=='__main__': alt('00b89b98','P2HpP2Bk',build,O,rounds=6,pairs=120)
