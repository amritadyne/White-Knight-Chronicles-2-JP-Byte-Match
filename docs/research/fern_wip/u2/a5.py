exec(open(__import__('os').environ['S']+'/u2/base8.py').read())
t=open(S+'/u2/a1.py').read(); exec(t[t.index("LE='"):t.index("# GetWave")])
import itertools
O=[]
H=LE+'struct Mi { BT a; OT b, c; }; struct Mj { IT a, b, c; }; struct Rs { char z[20]; BT m_20; char z1[16]; struct Mh* m_40; int m_44; int m_48; }; struct Mh { int a, b; IT p[1]; }; extern "C" Rs* fn_00a93b0c(int, const char*);\n'
for ot,it in (('int','int'),('int','u32'),('u32','int'),('u32','u32')):
 for bt in ('char*',):
  for sw in ('le','bs'):
   for ps in itertools.permutations(('o->a = (BT)(s->m_20 + SW(m->a));','o->b = SW(m->b);','o->c = SW(m->c);')):
    for ty in (0,1):
     m='const Mj* m = (const Mj*)(s->m_20 + (u32)SW(p[i * 2 + 1])) + j;' if ty else 'const Mj* m = &((const Mj*)(s->m_20 + (u32)SW(p[i * 2 + 1])))[j];'
     b='Rs* s = fn_00a93b0c(id, "GetWaveMarkerInfo"); if (!s || !s->m_40 || i < 0 || s->m_48 - 1 < i || j < 0) return 0; const IT* p = (const IT*)(s->m_40 + 1); if ((int)SW(p[i * 2]) - 1 < j) return 0; '+m+' if (!o) return 1; '+' '.join(ps)+' return 1;'
     f=lambda x:x.replace('SW',sw).replace('OT',ot).replace('IT',it).replace('BT',bt)
     O.append((f(H),f(b))); O.append((f(H),f(b.replace('const IT* p = (const IT*)(s->m_40 + 1); ','').replace('p[i','s->m_40->p[i')))); O.append((f(H),f(b.replace('const IT* p = (const IT*)(s->m_40 + 1); ','const Mh* h = s->m_40; ').replace('p[i','h->p[i'))))
G('00a93d88','int id, int i, int j, Mi* o','iiiP2Mi',O,'int',w=1500)
