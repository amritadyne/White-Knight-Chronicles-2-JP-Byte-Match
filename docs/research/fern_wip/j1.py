import i9; from i9 import *
s=[s for l,s in F['00b147d4'] if l=='32102'][0]
F.clear()
V=F.setdefault('00b147d4',[])
V.append(('push',s.replace('E e = v; out->push(e);','out->push(v);')))
for n in ('a','r'):
  V.append(('arr'+n,s.replace('E v;','float v[4];').replace('E e = v; out->push(e);','out->push(E(v[0], v[1], v[2], v[3]));').replace('E() {}','E(float x, float y, float z, float w) : a(x), b(y), c(z), d(w) {}').replace('&v, 4','v, 4')))
  V.append(('arrb'+n,V[-1][1].replace(': a(x), b(y), c(z), d(w) {}','{ d = w; c = z; b = y; a = x; }')))
  V.append(('arrc'+n,V[-2][1].replace(': a(x), b(y), c(z), d(w) {}',': a(x), b(y), c(z), d(w) {} E(const float* p) { a = p[0]; b = p[1]; c = p[2]; d = p[3]; }').replace('E(v[0], v[1], v[2], v[3])','E(v)')))
  V.append(('arrd'+n,V[-3][1].replace('out->push(E(v[0], v[1], v[2], v[3]));','float x = v[0], y = v[1], z = v[2], w = v[3]; out->push(E(x, y, z, w));')))
for o in itertools.permutations('abcd'):
    V.append((''.join(o),s.replace('E e = v; out->push(e);','E e; '+' '.join('e.%s = v.%s;'%(c,c) for c in o)+' out->push(e);')))
if __name__=='__main__': main()
