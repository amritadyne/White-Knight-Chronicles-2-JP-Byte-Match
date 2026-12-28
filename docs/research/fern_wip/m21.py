from k3 import *
import os,random
S=os.environ['S']
print('-----')
CM='// Intrusive list that counts its nodes (and keeps the count\'s next power of two).\n'
D=dict(
 C=['for (No* p = first; p; p = p->next) ;','No* p = first; while (p) p = p->next;','No* p = first; if (p) do p = p->next; while (p);','if (first) { No* p = first; while (p->next) p = p->next; }'],
 S=['cnt = c; cap = 1; u16 k = 1; if (cnt > 1) { while (cnt > k) k <<= 1; cap = k; }','cnt = c; u16 k = 1; while (k < cnt) k <<= 1; cap = k;','cnt = c; cap = 1; while (cap < cnt) cap <<= 1;','cnt = c; cap = 1; while (cnt > cap) cap = cap * 2;','cnt = c; cap = 1; while (cap < c) cap <<= 1;'],
 N=['u16','int','u32'],
 L=['n->list = this; n->next = pos; n->prev = pos->prev;','n->list = this; n->prev = pos->prev; n->next = pos;','n->prev = pos->prev; n->next = pos; n->list = this;'],
 O=['last = n; cnt = 1; cap = 1;','last = n; setn(1);','cap = 1; last = n; cnt = 1;'],
 I=['setn(cnt + 1);','cnt++; setn(cnt);'],
 T=['pos->list != this','this != pos->list','pos->list != (Li*)this'],
 B=['if (n->prev) n->prev->next = n; pos->prev = n;','No* q = n->prev; if (q) q->next = n; pos->prev = n;','if (n->prev) { n->prev->next = n; pos->prev = n; } else pos->prev = n;','n->link();'],
 R=['if (%s) return false; ','if (!(%s)) { ','bool r = false; if (!(%s)) { '],
 FT=['bool','int'],
 G=['if (first == pos) first = n;','if (pos == first) first = n;','if (first == pos) setf(n);'],
 M=['if (n && t != n->list) { ','if (!n || t == n->list) return false; ','if (!n) return false; if (t == n->list) return false; ','if (!n) return false; if (n->list == t) return false; ','if (!n || n->list == t) return false; ','if (n && n->list != t) { ','if (n) { if (n->list != t) { ','if (n) if (t != n->list) { ','if (n && !n->in(t)) { '],
 W=['in','me','me2'],
 E=['t->check(); return true;','for (No* p = t->first; p; ) { p = p->next; } return true;','return t->ck();'],
 X=list('abcde'),Y=['','hk','h2'],Z=['n->list = this;','n->list = (Li*)(u32)this;','n->setl(this);'],
 V=['No* p','No* const p'],
)
K=list(D)
def mk(d,which):
    lp=d['R']
    ib={'a':'FT ib(No* pos, No* n) { ','b':'FT ib(No* pos, No* n) { Li* me = this; ','c':'FT ib(No* pos, No* n) { Li* const me = this; ','d':'FT ib(No* pos, No* n) { return ib_(this, pos, n); } FT ib_(Li* me, No* pos, No* n) { ','e':'FT ib(No* pos, No* n) { No* me = (No*)this; '}[d['X']]
    body=d['L']+' '+d['B']+' '+d['G']+' '+('incn(); check(); ')
    t=d['T']
    if d['X']!='a':
        z='(Li*)me' if d['X']=='e' else 'me'
        t=t.replace('this',z); body=body.replace('n->list = this','n->list = '+z)
    if d['Y']=='hk': body='n->hook(pos, %s); '%('this' if d['X']=='a' else 'me' if d['X']!='e' else '(Li*)me')+d['G']+' incn(); check(); '
    if d['Y']=='h2': body='pos->hk2(n); '+d['G']+' incn(); check(); '
    if lp.startswith('if (%s'): ib+=lp%t+body+'return true; }'
    elif lp.startswith('if (!('): ib+=lp%t+body+'return true; } return false; }'
    else: ib+=lp%t+body+'r = true; } return r; }'
    x='''struct Li;
struct No { No* prev; No* next; Li* list; bool in(Li* l) { return list == l; } void setl(Li* l) { list = l; } inline void hook(No* pos, Li* l) { list = l; next = pos; prev = pos->prev; if (prev) prev->next = this; pos->prev = this; } inline void hk2(No* n) { n->list = list; n->next = this; n->prev = prev; if (prev) prev->next = n; prev = n; } void link() { if (prev) prev->next = this; next->prev = this; } };
extern "C" bool fn_00bd28b8(Li*, No*, No*);
struct Li {
  void* z; No* first; No* last; u16 cnt, cap;
  void setf(No* n) { first = n; }
  void check() { @C } bool ck() { check(); return true; }
  void setn(@N c) { @S }
  void incn() { @I }
  '''+ib+'''
  void one(No* n) { '''+d['Z']+''' @O }
  FT add(No* n); FT add2(No* pos, No* n);
};
'''
    for k in 'CSNI': x=x.replace('@'+k,d[k])
    m=d['M']; e=d['E']
    if which==0:
        x=x.replace('@O',d['O'])
        b='if (t->first) { t->ib(t->first, n); t->first = n; E } t->one(n); t->first = n; E'
        if d['V']!='No* p': b='if (t->first) { t->ib(t->first, n); } else { t->one(n); } t->first = n; E'
        a='No* n'; ca='n'
    else:
        x=x.replace('@O','first = n; '+d['O'])
        b='if (pos) return t->ib(pos, n); if (t->last) { fn_00bd28b8(t, t->last, n); t->last = n; } else { t->one(n); } E'
        a='No* pos, No* n'; ca='pos, n'
    f=m+b+(' } }' if m.count('{')==2 else ' }' if m.count('{') else '')+(' return false;' if m.count('{') else '')
    f=f.replace('E',e)
    if d['W']=='in': x+='extern "C" FT @(Li* t, %s) { %s }\n'%(a,f)
    elif d['W']=='me': x+='inline FT ad(Li* t, %s) { %s }\nextern "C" FT @(Li* t, %s) { return ad(t, %s); }\n'%(a,f,a,ca)
    else: x+='inline FT Li::add%s(%s) { Li* t = this; %s }\nextern "C" FT @(Li* t, %s) { return t->add%s(%s); }\n'%('2' if which else '',a,f,a,'2' if which else '',ca)
    return x.replace('FT',d['FT'])
def climb(w,a,secs,seed,th=2,n=16,start=None):
    import time
    random.seed(seed); T=bat.target(a); best=None; t0=time.time(); seen=set()
    cur={k:random.choice(D[k]) for k in K}; cs=999
    if start: cur.update(start)
    while time.time()-t0<secs:
        ps=[]
        for _ in range(n):
            d=dict(cur)
            for k in random.sample(K,random.choice((1,1,2,3))): d[k]=random.choice(D[k])
            t=tuple(d[k] for k in K)
            if t in seen: continue
            seen.add(t); ps.append(d)
        if not ps: cur={k:random.choice(D[k]) for k in K}; continue
        r=go(a,[W+mk(d,w).replace('@','fn_'+a) for d in ps],D=0,th=th,out=S+'/tmp_%s.cpp'%a)
        if r[0]<cs: cs=r[0]; cur=ps[r[1]]; 
        if best is None or r[0]<best[0]: best=(r[0],r[3]); open(S+'/h_%s.cpp'%a,'w').write(r[3]); print('**',a,r[0],r[2],cur)
        if best[0]==0: break
    return best
if __name__=='__main__':
    import sys
    climb(int(sys.argv[1]),sys.argv[2],float(sys.argv[3]),int(sys.argv[4]))
