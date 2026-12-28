import sys; sys.argv=['x','1']
from swd import *; from concurrent.futures import ThreadPoolExecutor
import itertools
M='{ u32 half = (hi - lo) >> 1; mid = lo + half; }'; E='cache_entry* e = entry_of(base, t[mid]);'; I='u32 lo = 0; u32 hi = count - 1; int mid = 0;'; W0='int mid = 0;'
MS=[M,'mid = lo + ((hi - lo) >> 1);','mid = ((hi - lo) >> 1) + lo;','{ u32 half = (hi - lo) >> 1; mid = half + lo; }','mid = lo + (hi - lo) / 2;','{ u32 l = lo; mid = l + ((hi - l) >> 1); }','{ u32 half = (hi - lo) >> 1; mid = half; mid += lo; }','{ mid = lo; mid += (hi - lo) >> 1; }','{ mid = (hi - lo) >> 1; mid += lo; }','{ u32 m = lo + ((hi - lo) >> 1); mid = m; }','{ u32 m = ((hi - lo) >> 1) + lo; mid = m; }','{ int half = (int)((hi - lo) >> 1); mid = lo + half; }']
ES=[E]+['cache_entry* e = entry_of(base, %s);'%x for x in ('*(u16*)((u32)t + mid * 2)','*(u16*)(mid * 2 + (u32)t)','*(t + mid)','*(mid + t)','mid[t]','t[(u32)mid]')]+['u16 n = t[mid]; cache_entry* e = entry_of(base, n);','u16* p = t + mid; cache_entry* e = entry_of(base, *p);','u16* p = &t[mid]; cache_entry* e = entry_of(base, *p);','u32 o = mid * 2; cache_entry* e = entry_of(base, *(u16*)((u32)t + o));']
IS=[I]+['u32 hi = count - 1; u32 lo = 0; int mid = 0;','int mid = 0; u32 lo = 0; u32 hi = count - 1;','int mid = 0; u32 hi = count - 1; u32 lo = 0;','u32 lo = 0; int mid = 0; u32 hi = count - 1;']
J=list(itertools.product(range(len(MS)),range(len(ES)),range(len(IS))))
for a in ('00bf0320','00bee708'):
    s=open(S+'/fam_%s_002.cpp'%a).read(); assert M in s and E in s and I in s; T=bat.target(a)
    if a=='00bee708': J2=J
    def g(k):
        s2=s.replace(M,MS[k[0]]).replace(E,ES[k[1]]).replace(I,IS[k[2]]); r=compf('00bd4e7c',J.index(k),s2,['-O2'])
        if r=='x': return 9999,k
        v=bat.sc(T,r[1])
        if v==0: open(S+'/fam_%s_000.cpp'%a,'w').write(s2)
        return v,k
    with ThreadPoolExecutor(4) as ex: Z=sorted(ex.map(g,J)); print(a,Z[:6])
