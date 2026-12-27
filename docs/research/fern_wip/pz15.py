import sys
_x=sys.argv
exec(open('/tmp/claude-0/s/551377546439/scratchpad/pz14.py').read().split('r,O=')[0])
base=L[122]; L=[]
W0="if (d == (void*)p) return false;"
for dt in ('void*','u8*','const u8*','u32','s8*','const void*'):
  for z in ('d == (@)p','(@)p == d'):
    for w in ('d == (@)p','(@)p == d','(u32)d == (u32)p','(char*)d == p','d >= (@)p','(@)p <= d','(u32)d - (u32)p == 0','!(d != (@)p)','p - (char*)d == 0','(char*)d - p == 0','(int)d == (int)p'):
      for f in ('if (%s) return false;','if (!(%s)) { } else return false;'):
        x=base.replace(W0,'if (@@) return false;' if 0 else f%('@@')).replace('unlikely(d == (void*)p)','unlikely('+z+')').replace('(void*)--p','(@)--p').replace('@@',w).replace('@)',dt+')').replace('void* d)',dt+' d)',1)
        L.append(x)
F.clear(); add(a,L); run(600)
