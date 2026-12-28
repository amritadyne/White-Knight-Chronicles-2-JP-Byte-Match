import c60; from c60 import *
RET=UOLD.replace('static void upper(','static u32 upper(').replace(', u32& out)',')').replace('{ out = r.pos; return; }','return r.pos;')
UR={'sp':RET,
'sp1':RET.replace('span r; r.pos = 0;','span r; r.pos = 0; r.at = 0;'),
'spw':RET.replace('for (;;) { if (!(count > r.pos) || entry_of(base, t[r.pos])->key != key) break; r.at++; r.pos++; }','while (count > r.pos && entry_of(base, t[r.pos])->key == key) { r.at++; r.pos++; }'),
'spx':RET.replace('r.at++; r.pos++;','r.pos = ++r.at + 1;'),
'spy':RET.replace('r.at++; r.pos++;','r.at = r.pos++;'),
'pl':RET.replace('span r; r.pos = 0;','u32 at, pos; pos = 0;').replace('r.pos','pos').replace('r.at','at'),
'ple':RET.replace('span r; r.pos = 0;','u32 at, pos; pos = 0;').replace('r.pos','pos').replace('r.at','at').replace('for (;;) { if (!(count > pos) || entry_of(base, t[pos])->key != key) break; at++; pos++; }','while (count > pos && entry_of(base, t[pos])->key == key) { at++; pos++; }')}
IBN={'a':'{ u32 key = e->key; cache_entry* base = block->base; u16 count = used.count; u16* t = indices(); u32 pos = upper(base, key, t, count);','b':'{ u32 key = e->key; cache_entry* base = block->base; u32 m = n(); u16* t = indices(); u32 pos = upper(base, key, t, m);','c':'{ u16* t = indices(); u32 key = e->key; u32 m = n(); u32 pos = upper(block->base, key, t, m);','d':'{ u32 key = e->key; u16 count = used.count; u16* t = indices(); u32 pos = 0; if (count != 0) pos = upper(block->base, key, t, count);','e':'{ u32 key = e->key; u16* t = indices(); u32 m = n(); u32 pos = 0; if (m != 0) pos = upper(block->base, key, t, m);','f':'{ u32 key = e->key; u16* t = indices(); u32 m = used.count; u32 pos = upper(block->base, key, t, m);'}
FIN={'ge':' if (!(m >= pos)) return; ','lt':' if (m < pos) return; ','gt':' if (pos > m) return; '}
TA={'p':'t = t + pos;','u':'t = (u16*)((u32)t + pos * 2);','pe':'t += pos;'}
REST=IOLD[IOLD.index(TAIL)+len(TAIL):]
SGN={'v':'u32 count)','r':'const u32& count)','16':'u16 count)','r16':'const u16& count)'}
def srcr(k):
    u,b_,f_,ta,sg_,gf,fd,fe,fc=k
    ib=IBN[b_]; m='' if 'u32 m =' in ib else ' u32 m = count;'
    s=n5.replace(UOLD,UR[u].replace('u32 count)',SGN[sg_]),1).replace(IOLD,'void insert_index(cache_entry* e) '+ib+m+FIN[f_]+TA[ta]+REST,1)
    try: return rp(s,(FQ,FD[fd]),(FE['-'],FE[fe]),(FC['-'],FC[fc]),('u32 count, u32 key, u32& at',GF[gf]))
    except AssertionError: return None
AXR=[UR,IBN,FIN,TA,SGN,GF,FD,FE,FC]
if __name__=='__main__':
    G=list(itertools.product(UR,IBN,('ge',),('p',),SGN,GF,('hlm',),('-',),('-',)))
    climb5('00bf5754','00bf5754',srcr,AXR,G,85)
