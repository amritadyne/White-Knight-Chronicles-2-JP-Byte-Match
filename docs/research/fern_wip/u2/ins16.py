import ins15; from ins15 import *
X.clear()
A1={'-':F1,
'y':'u16 n = t[mid]; cache_entry* e = 0; if (n != 0) e = &base[n - 1];',
'z':'u16 n = t[mid]; cache_entry* e = n != 0 ? &base[n - 1] : 0;',
'zi':'int n = t[mid]; cache_entry* e = n != 0 ? &base[n - 1] : 0;',
'w':'u16 n = t[mid]; cache_entry* e; if (n != 0) e = &base[n - 1]; else e = 0;'}
A2={'-':F2,
'y':'while (mid > 0) { u16 n = t[mid - 1]; cache_entry* p = n != 0 ? &base[n - 1] : 0; if (p->key != key) break; mid--; }',
'yy':'while (mid > 0) { n = t[mid - 1]; if ((n != 0 ? &base[n - 1] : 0)->key != key) break; mid--; }',
'g':'while (mid > 0 && ({ u16 n = t[mid - 1]; n != 0 ? &base[n - 1] : 0; })->key == key) mid--;',
'ge':'while (mid > 0 && (e = entry_of(base, t[mid - 1]))->key == key) mid--;',
'gm':'while (mid > 0 && entry_of(base, t[mid + -1])->key == key) --mid;',
'gk':'for (; mid > 0 && entry_of(base, t[mid - 1])->key == key; ) mid--;',
'gu':'while (mid > 0) { if (entry_of(base, t[mid - 1])->key == key) mid--; else break; }'}
OR={'-':('if (e->key == key) {','if (e->key > key) {'),'k':('u32 k = e->key; if (k == key) {','if (k > key) {'),'r':('if (key == e->key) {','if (key < e->key) {')}
HX={'-':H,'n':'mid = lo + ((hi - lo) >> 1);'}
for a in A1:
    for z in A2:
        for o in ('-','k'):
            if z=='yy' and a=='-': continue
            X[a,z,o]=rp(s6,(F1,A1[a]),(F2,A2[z]),('if (e->key == key) {',OR[o][0]),('if (e->key > key) {',OR[o][1]))
def st(k):
    v,t=vecs(X[k]); a=''
    for i,x in enumerate(t):
        if re.match(r'rlwinm r\d+,r\d+,31,1,31',x): a+='A' if re.match(r'add r\d+,r[67],r0',t[i+1]) else 'a'
        if i and re.match('cmpw cr7,r5,r9',x) and t[i-1]=='addi r9,r9,-1': a+='I'
    return v,k,len(t),a
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex:
        for z in sorted(ex.map(st,X),key=lambda z:(z[3]=='a',z[0]))[:40]: print(*z)
