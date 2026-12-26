import os
from ob7 import HD,OPN,OK,fl,z
WH=os.environ.get('OPW','3a70')
def gen(g):
    rc=g.rc; sh=g.sh
    vo=['a = o.a; ','b = o.b; ','c = o.c; ','d = o.d; ','e = o.e; ']
    vk=rc([0,1,2,3])
    V='struct V { u32 a, b, c; u64 d; u32 e; };'
    asg=''.join(sh(vo))
    hd=HD
    if vk==0: vd='struct V { u32 a, b, c; u64 d; u32 e; V& operator=(const V& o) { %sreturn *this; } };'%asg; vs='o->v = nv; '
    elif vk==1: vd='struct V { u32 a, b, c; u64 d; u32 e; void set(const V& o) { %s} };'%asg; vs='o->v.set(nv); '
    elif vk==2: vd='struct V { u32 a, b, c; u64 d; u32 e; void set(const V* p) { const V& o = *p; %s} };'%asg; vs='o->v.set(&nv); '
    else: vd='struct V { u32 a, b, c; u64 d; u32 e; V& operator=(const V& o) { if (this != &o) { %s} return *this; } };'%asg; vs='o->v = nv; '
    hd=hd.replace(V,vd).replace('extern const V nv',rc(['extern const V nv','extern V nv','V nv']))
    nk=rc([0,0,1,2,3,4])
    old=hd[hd.index('static inline void sn('):]; old=old[:old.index('\n')+1]
    nn=['static inline void sn(Nm* n, const char* s) { n->s = s; n->h = fn_00aceee0(s); }\n','static inline void sn(Nm* n, const char* s) { n->s = s; u32 h = fn_00aceee0(s); n->h = h; }\n','static inline Nm& sn(Nm* n, const char* s) { n->s = s; n->h = fn_00aceee0(n->s); return *n; }\n','static inline void sn(Nm* n, const char* s) { Nm x; n->s = s; x.h = fn_00aceee0(s); n->h = x.h; }\n','static inline void sn(Nm* n, const char* const& s) { n->s = s; n->h = fn_00aceee0(s); }\n'][nk]
    hd=hd.replace(old,nn)
    ini=[]
    dd=rc([['o->a192 = d; o->a144 = d; '],['o->a144 = d; o->a192 = d; '],['o->a192 = d; ','o->a144 = d; '],['o->a192 = o->a144 = d; '],['o->a144 = o->a192 = d; ']])
    A=rc([['o->a128 = b; o->a168 = b; '],['o->a168 = o->a128 = b; '],['o->a168 = b; o->a128 = b; '],['o->a128 = b; ','o->a168 = b; ']]); B=rc([['o->a112 = a; o->a184 = a; '],['o->a184 = o->a112 = a; '],['o->a184 = a; o->a112 = a; '],['o->a112 = a; ','o->a184 = a; ']])
    ty={'3a70':10,'3880':11,'2f1c':5}[WH]
    if WH=='2f1c': A=[x.replace('= b','= 288') for x in A]; vs=''
    st=['o->ty = %d; '%ty,'o->st = 1; ']+dd+A+B
    st=sh(st)
    pos=rc([0,0,1,2]); st.insert(max(0,len(st)-pos),'sn(&o->nm, path); ')
    p=rc(['path','o->nm.s','p2']); pre=''
    if p=='p2': pre='const char* p2 = path; '
    ep=rc(['unlikely(unlikely(%s == 0) || unlikely(*%s == 0))','unlikely(unlikely(%s == 0) || unlikely(%s[0] == 0))','!(likely(%s != 0) && likely(*%s != 0))'])%(p,p)
    f7=fl('707'); w=rc([0,1])
    def F7(c): return 'if (%s) '%c+(f7 if w==0 else 'goto bad; ')
    if WH=='3a70':
        fr=rc(['if (%s) return false; ','if (unlikely(%s)) return false; '])
        okk='static inline bool okk(At* at, Op* o) { if ((at->fl & 0x3000) == 0) return true; if (fn_00acf180(at->fl & 0x3000) > 1) return false; if ((at->fl & 0x1000) && at->cb == 0) return false; o->fl |= 14; return true; }\n'
        hd+=okk
        gg=rc(['if (at) { if (at->fl & 0x3000) { if (fn_00acf180(at->fl & 0x3000) > 1) %sif ((at->fl & 0x1000) && at->cb == 0) %so->fl |= 14; } } ','if (at && (at->fl & 0x3000)) { if (fn_00acf180(at->fl & 0x3000) > 1 || ((at->fl & 0x1000) && !at->cb)) %so->fl |= 14; } ','if (at && !okk(at, o)) %s'])
        gg=gg.replace('%s',f7 if w==0 else 'goto bad; ')
        ck=rc([F7(ep)+F7('unlikely(b < 0)')+F7('unlikely(a < 0)'),F7(ep+' || unlikely(b < 0) || unlikely(a < 0)')])
        body=ck+gg+OK
    elif WH=='3880':
        at=rc(['at && (at->fl & 0x3000)','at && (at->fl & 0x3000) != 0','badat(at, 0x3000)'])
        ck=rc([F7('unlikely(b < 0)')+F7('unlikely(a < 0)')+F7(at),F7('unlikely(b < 0) || unlikely(a < 0)')+F7(at)])
        body=ck+OK
    else:
        body='if (%s) '%ep+fl('705')+'if (unlikely(a < 0)) '+fl('70b')+'if (at && unlikely((at->fl & ~0x880) != 0)) '+f7+OK
    if w and 'goto bad' in body: body+='bad: '+f7
    ps={'3a70':'const char* path, void* d, s64 a, s64 b','3880':'const char* path, void* d, s64 a, s64 b','2f1c':'const char* path, s64 a, void* d'}[WH]
    return hd+'Op* f(T* t, At* at, %s) { %s%s%s%s%s }'%(ps,OPN,''.join(st),vs,pre,body)
