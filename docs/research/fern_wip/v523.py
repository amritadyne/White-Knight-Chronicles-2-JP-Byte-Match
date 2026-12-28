import sys; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); from n520 import *; from dual_c import comp; from ft import feat; from v522 import pad
from concurrent.futures import ThreadPoolExecutor
ZZ.update({'E':('int k = n.cnt;','int j_ = '+M+'; for (int i = 0; i < k; i++) { const u16* z = &(p + j_)->kh + i * 8; '),
'F':('int k = n.cnt;','int j_ = '+M+'; for (int i = 0; i < k; i++) { const Pr* r = p + j_; const u16* z = &r->kh + i * 8; '),
'G':('int k = n.cnt;','int j_ = '+M+'; for (int i = 0; i < k; i++) { const u16* z = (const u16*)(p + j_) + (i * 8 + 3); '),
'H':('int k = n.cnt;','int j_ = '+M+'; for (int i = 0; i < k; i++) { const u16* z = (const u16*)((const char*)(p + j_ + i) + 6); '),
'I':('int k = n.cnt;','int j_ = '+M+'; for (int i = 0; i < k; i++) { const u16* z = &p[j_].lo[i * 8 + 3]; '),
'K':('int k = n.cnt;','int j_ = '+M+'; for (int i = 0; i < k; i++) { const u16* z = &p[j_ + i].lo[3]; '),
'L':('int k = n.cnt;','u32 j_ = '+M+'; for (u32 i = 0; i < (u32)k; i++) { const u16* z = &p[j_ + i].kh; '),
})
if __name__=='__main__':
 its=[(lp,e,zz) for lp in 'dam' for e in 'a' for zz in 'EFGHIKLj']
 for it,f in zip(its,ThreadPoolExecutor(1).map(lambda k:[feat(comp(SY3,pad(base(*k),n),HK)) for n in (0,)],its)): print(''.join(it),f)
