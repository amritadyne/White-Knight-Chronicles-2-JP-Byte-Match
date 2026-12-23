import c1; from c1 import *
o=dict(F['00b18cac']); F.clear()
import re
for k,t in o.items():
  t=t.replace(' '+df+' }',' }'); assert 'ae4e2c(r' not in t.split('void* f(')[1],t
  A_('00b18cac',k,t)
  a=re.search(r'case 28: \{.*?break; \}',t).group(0); b=re.search(r'case 30: \{.*?break; \}',t).group(0)
  A_('00b18cac',k+'r',t.replace(a,'@').replace(b,a).replace('@',b))
  A_('00b18cac',k+'i',t.replace('switch (k) { '+a+' '+b+'  }','if (k == 28) '+a[9:].replace('break; ','')+' else if (k == 30) '+b[9:].replace('break; ','')))
  A_('00b18cac',k+'v',t.replace('{ int v; if','{ if').replace(';',';',1).replace(D3[int(k[0])],D3[int(k[0])]+' int v;'))
if __name__=='__main__': main()
