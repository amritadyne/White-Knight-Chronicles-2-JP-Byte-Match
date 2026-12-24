import sys,os,itertools
import ne9; from ne9 import *
from hc import hc
class Two(str):
  def replace(self,a,b):
    if a!='@@': return str.replace(self,a,b)
    st=[x.strip()+';' for x in b.split(';') if x.strip()]
    p=[x for x in st if x.startswith('b->') or x.startswith('p->') or x.startswith('if') or x.startswith('h->')]
    q=[x for x in st if x not in p]
    return str.replace(str.replace(self,'@1',' '.join(q)),'@2',' '.join(p))
I=[x.strip()+';' for x in 'w48 = 0; next = 0; prev = 0; addr = 0; off = 0; size = 0; rc = 0; lo = 0; hi = 0; w16 = 0; w20 = 0; heap = 0; w44 = 0;'.split(';') if x.strip()]
def split_init(s):
  i=s.index('inline void init() { ')+len('inline void init() { '); j=s.index('}',i); return s[:i]+'@1 '+s[j:]
if sys.argv[1]=='a':
  s=split_init(S1).replace('#include "wkc2.h"\n','')
  E1=['b->lo = a + size;','b->hi = p->hi;','p->hi = a;','b->next = p->next;','b->addr = a;','b->prev = p;']
  a=s.index('b->lo = a + size;'); e=s.index('fn_01058cc8(b->addr'); s=s[:a]+'@2 if (b->next) b->next->prev = b; p->next = b; '+s[e:]
  os.system('rm -f $S/hc_00b89d40.json')
  print(hc('00b89d40','._Z1fP2Hpjj',Two(s),I+E1,20,constraint=lambda o:o.index('b->hi = p->hi;')<o.index('p->hi = a;')))
else:
  s=split_init(S0).replace('#include "wkc2.h"\n','')
  k=s.index('b->init(); ')+len('b->init(); '); e=s.index('}',k); s=s[:k]+'@2 '+s[e:]
  os.system('rm -f $S/hc_00b89f90.json')
  print(hc('00b89f90','._Z1fP2Hpjjj',Two(s),I+['h->w4 = x;','b->lo = base;','b->hi = base + size;','h->cur = b;','h->first = b;'],20))
