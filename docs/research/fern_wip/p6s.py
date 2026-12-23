import p6r; from p6r import *
PR=dict(C); C.clear()
s=[t for l,t in PR['00fc8ce0'] if l=='0l'][0].replace('if ((cap & 0x3fffffff) < o.n)','if (o.n > (cap & 0x3fffffff))')
C['00fc8ce0']=[('a',s)]
C['00fc9030']=[('a',s.replace('00fc8ce0','00fc9030'))]
s=PO['00e04148'][0][1]
base=PP['00e04148'][1][1].replace('if ((cap & 0x3fffffff) < o.n)','if (o.n > (cap & 0x3fffffff))')
C['00e04148']=[('a',base),('b',base.replace('n->a = a; n->b = b; n->p = p;','Ha<void*>& xa = n->a; xa = a; Ha<void*>& xb = n->b; xb = b; Ha<E16>& xp = n->p; xp = p;')),
 ('c',base.replace('G* n = new G(c.s, mo);','G0* t = this; G* n = new G(c.s, t->mo);').replace('n->b = b;','n->b = t->b;'))]
if __name__=='__main__':
  for a,it in C.items():
    flags(HK)
    try: go(a,it,3,90)
    except Exception as e: print(a,'EXC',str(e)[:200])
