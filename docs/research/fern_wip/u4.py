import t8; from t8 import *
a={k:v for k,v in F['00b19ab0']}; F.clear()
EN='void stub_end() {}\n'
def en(c): i=c.index('// as'); return c[:i]+EN+c[i:]
BB=['fn_00b0b86c(void*)','fn_00b0b198(void*)']
for k in ('a0','a2','c0','c2','c3'):
  c=a[k]
  add(k,en(c)); 
  l=c.replace('void fn_00b0b86c(void*); void fn_00b0b198(void*); ','').replace('extern "C" { void fn_00c6eb6c',nt('void','fn_00b0b86c','void*')+nt('void','fn_00b0b198','void*')+'extern "C" { void fn_00c6eb6c'); assert l!=c
  add(k+'l',l); add(k+'le',en(l)); add(k+'n',c)
if __name__=='__main__': main()
