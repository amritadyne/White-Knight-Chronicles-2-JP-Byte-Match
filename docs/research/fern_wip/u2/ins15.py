from ins13 import *
X.clear()
EO='static cache_entry* entry_of(cache_entry* base, u16 i) { return i != 0 ? &base[i - 1] : 0; }'
IX='u32 index(cache_entry* e) { return e != 0 ? ((u32)e - (u32)block->base) / sizeof(cache_entry) + 1 : 0; }'
RS='void reset(cache_entry* e) { e->value = none; e->key = 0; e->next = 0; e->at = 0; }'
F1='cache_entry* e = entry_of(base, t[mid]);'; F2='while (mid > 0 && entry_of(base, t[mid - 1])->key == key) mid--;'
E={'-':EO,'ref':EO.replace('u16 i','const u16& i'),'int':EO.replace('u16 i','int i'),'u32':EO.replace('u16 i','u32 i'),'if':EO.replace('return i != 0 ? &base[i - 1] : 0;','if (i != 0) return &base[i - 1]; return 0;'),'eq':EO.replace('return i != 0 ? &base[i - 1] : 0;','return i == 0 ? 0 : &base[i - 1];'),'var':EO.replace('return i != 0 ? &base[i - 1] : 0;','cache_entry* e = 0; if (i != 0) e = &base[i - 1]; return e;'),'pl':EO.replace('&base[i - 1]','base + (i - 1)')}
A1={'-':F1,'n':'u16 n = t[mid]; cache_entry* e = entry_of(base, n);','x':'cache_entry* e = t[mid] != 0 ? &base[t[mid] - 1] : 0;','k':'cache_entry* e = entry_of(base, t[mid]); u32 k = e->key;','kr':'const cache_entry* e = entry_of(base, t[mid]); const u32& k = e->key;'}
A2={'-':F2,'p':'while (mid > 0) { cache_entry* p = entry_of(base, t[mid - 1]); if (p->key != key) break; mid--; }','q':'for (; mid > 0; mid--) if (entry_of(base, t[mid - 1])->key != key) break;','x':'while (mid > 0 && (t[mid - 1] != 0 ? &base[t[mid - 1] - 1] : 0)->key == key) mid--;'}
IN={'-':IX,'if':IX.replace('return e != 0 ? ','if (e == 0) return 0; return ').replace(' : 0;',';'),'p':IX.replace('((u32)e - (u32)block->base) / sizeof(cache_entry)','(u32)(e - block->base)'),'v':IX.replace('return e','u32 r = e').replace(': 0;',': 0; return r;'),'u16':IX.replace('u32 index','u16 index')}
RR={'-':RS,'none':'void reset(cache_entry* e) { e->reset(none); }','q':'void reset(cache_entry* e) { e->set(0, none); e->next = 0; e->at = 0; }'}
def mk(a,b_,c_,d,e): return rp(s6,(EO,E[a]),(F1,A1[b_]),(F2,A2[c_]),(IX,IN[d]),(RS,RR[e]))
for a in E: X['E',a]=mk(a,'-','-','-','-')
for a in A1:
    for z in A2: X['A',a,z]=mk('-',a,z,'-','-')
for a in IN: X['I',a]=mk('-','-','-',a,'-')
for a in RR: X['R',a]=mk('-','-','-','-',a)
def vecs(s):  # state of the two compares/adds
    r=compf('00bd4e7c',hash(s)%1000000,s,['-O2']); T=bat.target('00bd4e7c')
    return bat.sc(T,r[1]) if r!='x' else 9999, r[1] if r!='x' else []
def st(k):
    v,t=vecs(X[k]); a=''
    for i,x in enumerate(t):
        if x=='rlwinm r0,r0,31,1,31': a+='A' if t[i+1]=='add r8,r6,r0' else 'a'
        if i and re.match('cmpw cr7,r5,r9',x) and t[i-1]=='addi r9,r9,-1': a+='I'
    return v,k,len(t),a
if __name__=='__main__':
    with ThreadPoolExecutor(4) as ex:
        for z in sorted(ex.map(st,X),key=lambda z:z[0]): print(*z)
