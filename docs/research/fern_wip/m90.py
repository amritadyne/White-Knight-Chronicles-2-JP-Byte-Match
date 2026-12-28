from k3 import *
import os
S=os.environ['S']
print('-----')
L='static inline bool lt(const E& x, const E& y) { return x.k < y.k; }\n'
M='static inline void sw(E& x, E& y) { E t; __builtin_memcpy(&t, &x, sizeof(E)); __builtin_memcpy(&x, &y, sizeof(E)); __builtin_memcpy(&y, &t, sizeof(E)); }\n'
I=lambda x,y:'if (!lt(%s, %s)) { sw(%s, %s); s = 1; }'%(x,y,x,y)
FW=['for (int j = i; j < n; ++j) '+I('a[j]','a[j + 1]'),'for (int j = i + 1; j <= n; ++j) '+I('a[j - 1]','a[j]'),'for (int j = i + 1; j <= n; ++j) { E& y = a[j]; E& x = a[j - 1]; '+I('x','y')+' }','E* p = &a[i]; for (int j = i + 1; j <= n; ++j) { E* q = &a[j]; '+I('*p','*q')+' p = q; }','E* p = &a[i]; for (int j = i + 1; j <= n; ++j) { E* q = &a[j]; '+I('*p','*q')+' p = &a[j]; }','for (int j = i; j + 1 <= n; ++j) '+I('a[j]','a[j + 1]'),'E* p = a + i; for (int j = i + 1; j <= n; ++j, ++p) '+I('p[0]','p[1]')]
FW=['E* p = &a[i]; E* q = %s; for (int j = i + 1; j <= n; %s) { %s%s }'%(q,x,I('*p','*q'),y) for q in ('&a[i + 1]','p + 1') for x,y in (('++j',' p = q; ++q;'),('++j, p = q, ++q',''),('++j',' p = q++;'),('++j, ++q',' p = q;'))]
BW=['E* p = &a[%s]; E* q = %s; for (int j = %s - 1; j >= i; %s) { %s%s }'%(n,q,n,x,I('*q','*p'),y) for n in ('n',) for q in ('&a[n - 1]','p - 1') for x,y in (('--j',' p = q; --q;'),('--j, p = q, --q',''),('--j',' p = q--;'),('--j, --q',' p = q;'))]
FW=FW[:2]
BW=[]
for c in ('j >= i','i <= j','!(j < i)','DO'):
  for t in ('--j) { %s p = q; --q; }','--j, p = q, --q) { %s }','--j) { %s p = q--; }'):
    for st in ('E* p = &a[n]; E* q = p - 1; for (int j = n - 1; C; ','E* p = &a[n]; E* q = &p[-1]; for (int j = n - 1; C; ','E* p = a + n; E* q = p; --q; for (int j = n - 1; C; ','E* p = e; E* q = --e; for (int j = n - 1; C; ','E* p = e--; E* q = e; for (int j = n - 1; C; ','E* p = e; E* q = e - 1; e = q; for (int j = n - 1; C; ','--e; E* p = e; E* q = e - 1; for (int j = n - 1; C; '):
      
      x=(st+t)%I('*q','*p')
      if c=='DO':
          u=x.split('for (')[1]; y=x.split('for (')[0]; ini,rest=u.split('; C; ',1); inc,body=rest.split(') {',1)
          BW.append(y+ini+'; if (j >= i) do {'+body.rsplit('}',1)[0]+inc+'; } while (j >= i);')
          BW.append(y+ini+'; if (j < i) break; do {'+body.rsplit('}',1)[0]+inc+'; } while (j >= i);')
          BW.append(ini+'; if (j < i) break; '+y+'do {'+body.rsplit('}',1)[0]+inc+'; } while (j >= i);')
      else: BW.append(x.replace('C;',c+';'))

BX=['for (int j = n; j > i; --j) '+I('a[j - 1]','a[j]'),'for (int j = n - 1; j >= i; --j) '+I('a[j]','a[j + 1]'),'for (int j = n - 1; j >= i; --j) { E& y = a[j + 1]; E& x = a[j]; '+I('x','y')+' }','E* p = &a[n]; for (int j = n - 1; j >= i; --j) { E* q = &a[j]; '+I('*q','*p')+' p = q; }','E* p = &a[n]; for (int j = n - 1; j >= i; --j) { E* q = &a[j]; '+I('*q','*p')+' p = &a[j]; }','for (int j = n; j - 1 >= i; --j) '+I('a[j - 1]','a[j]'),'E* p = a + n; for (int j = n - 1; j >= i; --j, --p) '+I('p[-1]','p[0]')]
OUT=['--n; for (int i = 0; ; ++i) { bool s = 0; { FW } if (!s) break; --n; bool z = 0; { BW } if (!z) break; }','int i = 0; --n; bool z; do { bool s = 0; { FW } if (!s) break; --n; z = 0; { BW } ++i; } while (z);','int i = 0; --n; bool z = 1; while (z) { bool s = 0; { FW } if (!s) break; --n; z = 0; { BW } ++i; }','--n; int i = 0; bool z = 1; for (; z; ++i) { bool s = 0; { FW } if (!s) return R; --n; z = 0; { BW } }','int i = 0; --n; while (1) { bool s = 0; { FW } if (!s) break; --n; bool z = 0; { BW } ++i; if (!z) break; }','int i = 0; --n; bool z; do { bool s = 0; { FW } --n; if (!s) break; z = 0; { BW } ++i; } while (z);']
def go_(wh,E,ex=lambda x:x):
    fs=[];nm=[]
    for f,b,o in itertools.product(range(len(FW)),range(len(BW)),range(len(OUT))):
        bd=OUT[o].replace('FW',FW[f]).replace('BW',BW[b].replace('s = 1','z = 1'))
        if 'e;' in bd or 'e--;' in bd: bd=bd.replace('--n;','E* e = a + n - '+('2' if '--e; E* p' not in bd else '1')+'; --n;',1)
        if 0: bd=bd.replace('< n','< b').replace('<= n','<= b').replace('= n;','= b;').replace('= n - 1; j','= b - 1; j').replace('a[n]','a[b]').replace('a + n','a + b')
        if wh=='00c236ac': s='extern "C" void @(void*, E* a, int n) { %s }\n'%bd.replace('return R','return')
        else: s='extern "C" int @(void*, E* a, int n) { if (a == 0) return 0; if (n == 0) return 0; %s return 1; }\n'%bd.replace('return R','return 1')
        fs.append(E+L+M+s); nm.append((f,b,o))
    r=G(wh,fs,D=70,th=3); print(nm[r[1]]); print(r[3])
    if r[0]==0: open(S+'/q3/sg_%s.cpp'%wh,'w').write('// Cocktail sort, smallest key first.\n'+r[3])
if __name__=='__main__':
    go_('00c238b0','struct E { u32 k; u32 v; };\n')
