import ins11; from ins11 import *
R0='const u16& n() const { return used.count; }'
X.clear(); Y=X
Y['b']=b0
IF='if (n() > pos && key >= entry(t[pos])->key) pos++;'; assert b0.count(IF)==1
Y['nest']=rp(b0,(IF,'if (n() > pos) if (key >= entry(t[pos])->key) pos++;'))
Y['cl']=rp(b0,(HD,'u32 m = n();'))
Y['cl2']=rp(b0,(HD,'u16 count = n(); u32 m = count;'))
Y['cl3']=rp(b0,(HD,'const u32 m = used.count;'))
Y['nn']=rp(b0,('u32 pos = 0; if (m != 0)','u32 pos = 0; if (n() != 0)'))
Y['posl']=rp(b0,('u32 pos = 0; if (m != 0)','u32 pos; pos = 0; if (m != 0)'))
Y['key']=rp(b0,('u32 key = e->key; '+HD,HD+' u32 key = e->key;'))
Y['mlt']=rp(b0,(IF,'if (pos < n() && entry(t[pos])->key <= key) pos++;'))
Y['cr']=rp(b0,(R0,'const u16& n() const { return used.n(); }'),('struct cache_list {','struct cache_list { const u16& n() const { return count; }'))
Y['cr2']=rp(b0,('n() > pos','used.n() > pos'),('struct cache_list {','struct cache_list { const u16& n() const { return count; }'))
Y['nc']=rp(b0,(R0,'u16& n() { return used.count; }'))
Y['v2']=rp(b0,(R0,'const u16 n() const { const u16& r = used.count; return r; }'))
Y['pp']=rp(b0,(R0,'const u16* n() const { return &used.count; }'),('n() > pos','*n() > pos'))
Y['pt']=rp(b0,(c if 0 else 'n() > pos','*pc > pos'),(HD,HD+' const u16* pc = &used.count;'))
Y['th']=rp(b0,('n() > pos','((const cache*)this)->n() > pos'))
Y['c2']=rp(b0,('upper(block->base, t, m, key)','upper(block->base, t, count, key)'))
Y['c3']=rp(b0,('upper(block->base, t, m, key)','upper(block->base, t, n(), key)'))
Y['h']=rp(b0,('{ u32 half = (hi - lo) >> 1; mid = lo + half; }','mid = lo + (hi - lo) / 2;'))
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex:
        for z in ex.map(det,X): print(*z)
    sweep('00bd4e7c',{'b':b0},'struct mem_group',range(0,1021,12),S+'/bd4e.cpp',top=4)
