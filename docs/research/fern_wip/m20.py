from k3 import *
import os
S=os.environ['S']
print('-----')
CM='// Intrusive list that counts its nodes (and keeps the count\'s next power of two).\n'
X='''struct Li;
struct No { No* prev; No* next; Li* list; };
extern "C" bool fn_00bd28b8(Li*, No*, No*);
struct Li {
  void* z; No* first; No* last; u16 cnt, cap;
  void check() { @C }
  void setn(@N c) { @S }
  void incn() { @I }
  bool ib(No* pos, No* n) {
    if (pos->list != this) return false;
    @L
    if (n->prev) n->prev->next = n;
    pos->prev = n;
    if (first == pos) first = n;
    incn(); check(); return true;
  }
  void one(No* n) { n->list = this; @O }
};
'''
C=['for (No* p = first; p; p = p->next) ;','No* p = first; while (p) p = p->next;']
SS=['cnt = c; cap = 1; u16 k = 1; if (cnt > 1) { while (cnt > k) k <<= 1; cap = k; }','cnt = c; u16 k = 1; while (k < cnt) k <<= 1; cap = k;','cnt = c; cap = 1; while (cap < cnt) cap <<= 1;','cnt = c; cap = 1; while (cap < cnt) cap *= 2;','cnt = c; cap = 1; while (cnt > cap) cap = cap << 1;']
L=['n->list = this; n->next = pos; n->prev = pos->prev;','n->list = this; n->prev = pos->prev; n->next = pos;']
O=['last = n; cnt = 1; cap = 1;','last = n; setn(1);','cap = 1; last = n; cnt = 1;']
I=['setn(cnt + 1);','cnt++; setn(cnt);']
f1=[];f2=[]
for c,s,l,o,i,n in itertools.product(C,SS,L,O,I,('u16','int')):
    x=X.replace('@C',c).replace('@S',s).replace('@L',l).replace('@I',i).replace('@N',n)
    f1.append(x.replace('@O',o)+'extern "C" bool @(Li* t, No* n) { if (!n) return false; if (n->list == t) return false; if (t->first) { t->ib(t->first, n); t->first = n; t->check(); return true; } t->one(n); t->first = n; t->check(); return true; }\n')
    f2.append(x.replace('@O','first = n; '+o)+'extern "C" bool @(Li* t, No* pos, No* n) { if (!n) return false; if (n->list == t) return false; if (pos) return t->ib(pos, n); if (t->last) { fn_00bd28b8(t, t->last, n); t->last = n; } else { t->one(n); } t->check(); return true; }\n')
if __name__=='__main__':
  for a,f in (('00bdafd8',f1),('00bdac94',f2)):
    r=G(a,f,D=40)
    if r[0]==0: open(S+'/q3/sg_%s.cpp'%a,'w').write(CM+r[3])
