# fg.py SECS ADDR...: the cache's reserve(n), with the insert inlined in its loop
import sys; AV2=sys.argv[1:]; sys.argv=['x','1']
import fv; from fv import *
V84B=V84['ptr']
VTG={'00c07110':'typedef u32 resource_ref;','00c079f4':'typedef u32 resource_ref;','00c082d8':'typedef u32 resource_ref;','00bf0320':V84B,'00bef9a0':'struct resource_ref { u32 a, b, c; u8 d; };','00bef0f0':'typedef u32 resource_ref;'}
def cut(s,a,b): i=s.index(a); return i,s.index(b,i)+len(b)
V13='struct resource_ref { u32 a; void* b; u32 c; %s d; resource_ref(const resource_ref& o) : a(o.a), b(o.b), c(o.c), d(o.d) {} resource_ref& operator=(const resource_ref& o) { a = o.a; b = o.b; c = o.c; d = o.d; return *this; } };'
VTG['00bef9a0']=V13.replace('u32 c;','void* c;')%'u8'
Q4='struct q4 { u8 r, g, b, a; };'
VTG['00bef0f0']='struct resource_ref { u32 a, b; } __attribute__((packed));'
import fv as fv_
for _k,_m in (('00bf1610',['u32 a','u32 b','u32 c','u16 d','u16 e','u8 f','u32 g','u32 h']),('00bf1610b',['void* a','void* b','void* c','u16 d','u16 e','bool f','u32 g','u32 h']),('00bf1610c',['u32 a','u32 b','u32 c','u16 d','u16 e','bool f','u32 g','u32 h'])):
    VTG[_k]=fv_.vs_(_m); VTG[_k+'o']=fv_.vo_(_m)
VTG['00bf1610p']='struct resource_ref { u32 a, b, c; u16 d, e; u8 f; u32 g, h; };'
E8={'a8':'struct resource_ref { u8 a[8]; };','q':Q4+' struct resource_ref { q4 x, y; };','a44':'struct resource_ref { u8 a[4], b[4]; };','m8':'struct resource_ref { u8 a, b, c, d, e, f, g, h; };',
'qc':Q4+' struct resource_ref { q4 x, y; resource_ref(const resource_ref& o) : x(o.x), y(o.y) {} resource_ref& operator=(const resource_ref& o) { x = o.x; y = o.y; return *this; } };',
'pk':'struct resource_ref { u32 a, b; } __attribute__((packed));','qcc':'struct q4 { u8 r, g, b, a; q4(const q4& o) : r(o.r), g(o.g), b(o.b), a(o.a) {} q4& operator=(const q4& o) { r = o.r; g = o.g; b = o.b; a = o.a; return *this; } }; struct resource_ref { q4 x, y; };'}
GX={'v':0,'r':1}      # insert's value by value or by reference
GR={'-':[],'t':[('return 1; //E','return 1; //E')]}
RS={'1':'if (n == 0) return 1;','-':'if (n == 0) return 0;','x':''}
OL_='u16 old = size;\n'; CN_='if (n < used.count) n = used.count;\n'
MXN={'w3':'return s->grow(max_(s->used.count, n)); }','w':'u32 c = s->used.count; if (c < n) c = n; return s->grow(c); }','w3m':'n = max_(s->used.count, n); return s->grow(n); }','g':'u32 c = max_(s->used.count, n); return s->grow(c); }'}
CL={'d':'fn_00bd4e7c(this, size + 1)','m':'reserve(size + 1)'}
SR={'v':'u32 key, resource_ref v','r':'u32 key, const resource_ref& v'}
SK={'v':'u32 key','r':'const u32& key'}
def grow_src(k):
    s=src3(k[:10],lambda s:s)
    if s is None: return None
    try:
        s=rp(s,('typedef u32 resource_ref;',VTG[CUR[0]]),*IP[k[10]],*SV[k[11]],*SO[k[12]],*SL[k[13]])
        i=s.index('int fn_00bd4e7c('); j=s.index(';',i)+1; s=s[:i]+'int fn_00bd4e7c(cache* s, u32 n);'+s[j:]
        i=s.index('extern "C" int fn_00bd4e7c('); b=s[i:]; s=s[:i]
        b=b[b.index('{'):].rstrip()
        b=b.replace('s->grow(s->size + 1)','fn_00bd4e7c(this, size + 1)').replace('s->','').replace('*v','v').replace('(s)','(this)')
        assert 'fn_00bd4e7c' in b
        i,j=meth(s,'grow'); g=s[i:j]
        
        assert OL_ in g and CN_ in g; g=g.replace(CN_,'')
        g=g.replace('void grow','int grow').replace('return;','return 0;',1) if g.count('return;')==2 else None
        g=g.replace('return;','return 1;' if k[15]=='1' else 'return 0;')
        g=re.sub(r'fn_00bd4e7c\(this, e->key, &e->value\)','insert(e->key, e->value)',g); g=g[:-1]+'    return 1;\n    }'
        s=s[:i]+'int insert('+SR[k[14]]+') '+b+'\n    '+g.strip()+s[j:]
        s=s.replace('struct cache_entry','static inline u32 max_(u32 a, u32 b) { return a < b ? b : a; }\nstruct cache_entry',1); s=s.replace('struct cache_entry','static inline void clear_all(struct cache_entry* p, const u16& n, const resource_ref& none);\nstatic inline void clear_all2(struct cache_entry* p, const u16& n, const resource_ref& none);\nstatic inline void free_entries(struct cache* s);\nstruct cache_entry',1) if ('clear_all' in s[:s.index('static inline void clear_all')] or 'free_entries' in s[:s.index('static inline void clear_all')]) else s
        return s+'extern "C" int fn_00bd4e7c(cache* s, u32 n) { '+MXN[k[16]]+'\n'
    except (AssertionError,ValueError): return None
CUR=['']
AXG=AXV+[SR,{'1':0,'0':0},MXN]
if __name__=='__main__':
    SG=[k+(x,y,m_) for k in SVS[:40:2]+SVS[:3] for x in 'vr' for y in '1' for m_ in ('w3',)]
    SG=[k+(x,'1',m) for k in SVS[:3]+[('A','r','nn','A',('y','yy','-'),'-','a','-','-',ac,'v',v_,'gnr','-') for ac in ACC for v_ in ('-','l','rr')] for x in 'vr' for m in ('w3','g')]+SG
    for a in AV2[1:]: CUR[0]=a; climb5(a,'00bd4e7c',grow_src,AXG,SG,float(AV2[0]))
