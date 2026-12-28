from ins2 import *; import itertools
def rp(s,*ab):
    for a,b in ab: assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
    return s
A='u32 hi = count - 1;\n        u32 lo = 0;\n        int mid = 0;'
W={'base':s}
D3={'l':'u32 lo = 0;','h':'u32 hi = count - 1;','m':'int mid = 0;'}
for p in itertools.permutations('lhm'): W['o'+''.join(p)]=rp(s,(A,' '.join(D3[x] for x in p)))
W['dl']=rp(s,(A,'u32 lo, hi; int mid = 0; lo = 0; hi = count - 1;'))
W['dl2']=rp(s,(A,'u32 lo, hi; int mid; hi = count - 1; lo = 0; mid = 0;'))
W['half']=rp(s,('{ u32 half = (hi - lo) >> 1; mid = lo + half; }','mid = lo + ((hi - lo) >> 1);'))
W['halfd']=rp(s,('{ u32 half = (hi - lo) >> 1; mid = lo + half; }','mid = ((hi - lo) / 2) + lo;'))
W['ge']=rp(s,('while (lo <= hi)','while (hi >= lo)'))
W['for']=rp(s,(A,'u32 hi = count - 1; int mid = 0;'),('while (lo <= hi)','for (u32 lo = 0; lo <= hi; )'))
W['hi2']=rp(s,(A,'u32 lo = 0; int mid = 0; u32 hi = count - 1;'))
C={'cc':'count > pos','ci':'(u32)(int)count > pos','cs':'(u16)(s16)count > pos','cl':'(u64)count > pos','c16':'(u16)(m & 0xffff) > pos','cm':'(m & 0xffff) > pos','cn':'!(pos >= (u16)m)','cr':'pos < (u16)m'}
for k,v in C.items(): W[k]=rp(s,(c,v))
W['u16p']=rp(s,(c,'below(pos, m)'),('    void insert_index(','    static bool below(u32 p, u16 n) { return p < n; }\n    void insert_index('))
W['u16pr']=rp(s,(c,'below(pos, count)'),('    void insert_index(','    static bool below(const u32& p, const u16& n) { return p < n; }\n    void insert_index('))
if __name__=='__main__': sweep('00bd4e7c',W,'struct mem_group',(0,300,508),S+'/bd4e.cpp',top=2)
