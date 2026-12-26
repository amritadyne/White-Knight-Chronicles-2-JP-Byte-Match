import pi4
from pi4 import *
b=list(dict.fromkeys(pi4.F['00accbb4']))[0]; F.clear(); L=[]
print(b[b.index('void shrink'):][:420])
# full if/else-if on n, min style
m=b[b.index('void shrink'):b.index('} } };')]
body=['B* b = hd; while (b != 0 && n != 0) { B* p = b->nx; u32 u = used; if (likely(n < b->sz)) { used = u - n; b->sz -= n; n = 0; } else { @k p } b = p; }']
els='u32 s = b->sz; used = u - s; n -= s; b->sz = 0; if (b != &b0) { p->pv = 0; cap -= b->cap; al->v1(b, tag, 0, 0); hd = p; }'
W=['B* b = hd; while (b != 0 && n != 0) { B* p = b->nx; u32 u = used; if (likely(n < b->sz)) { used = u - n; b->sz -= n; n = 0; } else { '+els+' } b = p; }',
'B* b = hd; while (b != 0 && n != 0) { u32 u = used; B* p = b->nx; u32 k = n; u32 s = b->sz; if (likely(k < s)) { used = u - k; b->sz -= k; n = 0; } else { '+els.replace('u32 s = b->sz; ','')+' } b = p; }',
'B* b = hd; while (b != 0 && n != 0) { b = one(b, n); }','B* b = hd; while (b != 0 && n != 0) { u32 k = n; n = one2(b, k); b = b->nx; }']
one='B* one(B* b, u32& n) { B* p = b->nx; u32 s = b->sz; u32 u = used; if (likely(@c)) { used = u - n; b->sz -= n; n = 0; } else { '+els.replace('u32 s = b->sz; ','')+' } return p; }\n'
for w in W[:3]:
  for h in ('void shrink(u32) { u32 n = used; if (unlikely(n == 0)) return; ','void shrink(u32 n) { if (unlikely(n == 0)) return; ','void shrink(u32) { u32 n = used; if (likely(n != 0)) { ','void shrink(u32 m) { if (m > used) m = used; u32 n = m; if (unlikely(n == 0)) return; '):
    for c in ('n < s','s > n'):
      x=b.replace(m+'} } };',(one.replace('@c',c) if 'one(' in w else '')+h+w+(' }' if h.endswith('{ ') else '')+' } };')
      L+=[x]
add('00accbb4',L)
if __name__=='__main__': run(900)
