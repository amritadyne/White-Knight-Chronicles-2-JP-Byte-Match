import p6j; from p6j import *
PF=dict(C); C.clear()
C['00e72b78']=[]
for l,t in PF['00e72b78']:
  for k,x in enumerate(('d[n++] = x;','int k = n; d[k] = x; n = k + 1;')): C['00e72b78'].append((l+str(k),t.replace('d[n] = x; n++;',x)))
s0=PF['00ca0220'][0][1]; s1=PF['00ca0220'][1][1]
sws=' '.join(f'sw(q[{i}], q[{7-i}]);' for i in range(4))
C['00ca0220']=[]
for l,s in (('0',s0),('1',s1)):
  o='char* q = bf; for (int i = 0; i < k; i++) { %s q += 8; }'%sws
  assert o in s
  C['00ca0220']+=[(l+'x',s.replace(o,'for (int i = 0; i < k; i++) { %s }'%sws.replace('q[','bf[i * 8 + '))),
   (l+'y',s.replace(o,'for (int i = 0; i < k; i++) { char* q = bf + i * 8; %s }'%sws)),
   (l+'z',s.replace(o,'sw8(bf, k);').replace('extern "C" void fn_00ca','static inline void sw8(void* d, int n) { char* q = (char*)d; for (int i = 0; i < n; i++) { %s q += 8; } }\nextern "C" void fn_00ca'%sws)),
   (l+'w',s.replace(o,'long long* e = (long long*)bf; for (int i = 0; i < k; i++) { char* q = (char*)&e[i]; %s }'%sws))]
if __name__=='__main__':
  for a,it in C.items():
    flags(HK)
    try: go(a,it,4,90)
    except Exception as e: print(a,'EXC',str(e)[:200])
