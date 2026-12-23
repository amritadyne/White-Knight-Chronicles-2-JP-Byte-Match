from h69 import *
b=open('build/try/ke/00473158.cpp').read(); T={}
i=b.index('bool sw; do {'); j=b.index('} while (sw); return 1;')
core=b[i+len('bool sw; do {'):j]
k=core.index('if (!sw) break; hi--; sw = false;'); A=core[:k].replace('sw = false; ','',1).strip(); B=core[k+len('if (!sw) break; hi--; sw = false;'):].replace('lo++;','').strip()
O={'a':'BT sw; do { sw = false; A if (!sw) break; hi--; sw = false; B lo++; } while (sw);','b':'for (;;) { BT sw = false; A if (!sw) break; hi--; sw = false; B lo++; if (!sw) break; }','c':'for (;;) { BT sw = false; A if (!sw) break; hi--; sw = false; B if (!sw) break; lo++; }','d':'BT sw = true; while (sw) { sw = false; A if (!sw) break; hi--; sw = false; B lo++; }','e':'BT sw; do { sw = false; A if (!sw) return 1; hi--; sw = false; B lo++; } while (sw);','f':'for (;; lo++) { BT sw = false; A if (!sw) break; hi--; sw = false; B if (!sw) break; }','g':'BT sw; do { sw = false; A if (sw) { hi--; sw = false; B lo++; } } while (sw);','h':'BT sw = false; for (;;) { sw = false; A if (!sw) return 1; hi--; sw = false; B if (!sw) return 1; lo++; }','i':'BT sw; do { sw = false; A hi--; if (!sw) break; sw = false; B lo++; } while (sw);','j':'for (;;) { BT sw = false; A if (!sw) break; hi--; BT s2 = false; B2 if (!s2) break; lo++; }','k':'BT s2; do { BT sw = false; A if (!sw) break; hi--; s2 = false; B2 lo++; } while (s2);','l':'for (int k = 0; ; k++) { BT sw = false; A if (!sw) break; hi--; sw = false; B lo++; if (!sw) break; }'}
D={'0':'int lo = 0; int hi = M->n - 1;','1':'int hi = M->n - 1; int lo = 0;','2':'int n = M->n; int lo = 0; int hi = n - 1;'}
for (o,t),bt,(d,dc),pr in itertools.product(O.items(),('bool','int','u8'),D.items(),(0,1,2)):
  x=t.replace('BT',bt).replace('B2',B.replace('sw =','s2 =')).replace('B ',B+' ').replace('A ',A+' ')
  t2=b[:i]+x+' return 1;'+b[j+len('} while (sw); return 1;'):]
  t2=t2.replace(D['0'],dc)
  if pr==1: t2=t2.replace('R* q = p + 1; for (int i = lo + 1;','R* q = &M->list[lo + 1]; for (int i = lo + 1;')
  if pr==2: t2=t2.replace('int fn_00473158','bool fn_00473158')
  T[f'{o}{bt}{d}{pr}']=t2
r=sorted(E3(0x473158,T)); print(len(r),[x[2][-300:] for x in r if x[0]>1e8][:1])
seen=set()
for x in r:
    k=x[1][0]
    if k not in seen and x[0]<1e8: seen.add(k); print(x[0],x[1],end=' | ')
sv(0x473158,T,1)
