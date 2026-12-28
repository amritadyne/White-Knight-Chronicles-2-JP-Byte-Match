import c68; from c68 import *
IBN.clear(); H_='{ u32 key = e->key; '
D1={'1':'cache_entry* base = block->base; u16 count = used.count; u16* t = indices(); ','2':'u16* t = indices(); u16 count = used.count; cache_entry* base = block->base; ','3':'u16* t = indices(); u32 count = n(); cache_entry* base = block->base; ','4':'u16* t = indices(); u32 count = used.count; cache_entry* base = block->base; ','5':'cache_entry* base = block->base; u16 count = used.count; u32 m = count; u16* t = indices(); '}
E1={'a':'u32 pos = 0; if (count != 0) { pos = upper(base, key, t, count); if (pos > count) return; }',
'b':'u32 pos = 0; if (count != 0) { pos = upper(base, key, t, count); if (count < pos) return; }',
'c':'u32 pos; if (count == 0) pos = 0; else { pos = upper(base, key, t, count); if (pos > count) return; }',
'd':'u32 pos = 0; if (count > 0) { pos = upper(base, key, t, count); if (!(pos <= count)) return; }',
'e':'u32 pos = upper(base, key, t, count); if (count != 0 && pos > count) return;'}
for a in D1:
    for b in E1: IBN[a+b]=H_+D1[a]+E1[b]
FIN.clear(); FIN['']=' '
# the count test inside upper is removed in half of the forms
for k,v in list(UR.items()):
    x=v.replace('if (count != 0) { r.at','{ r.at').replace('if (count != 0) { at','{ at')
    assert x!=v; UR[k+'0']=x
if __name__=='__main__':
    G=list(itertools.product(UR,IBN,('',),('p',),('v',),('v',),('hlm',),('-',),('-',)))
    climb5('00bf5754','00bf5754',srcr,AXR,G,85)
