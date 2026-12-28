# swp.py SECS SEED ADDR...: walks over the used list that remove entries
import sys; H7=sys.argv[1:]; sys.argv=['x','1']
from ini3 import *
rc=open('/home/user/land/src/game/resource_caches.cpp').read()
A0=rc[rc.index('struct cache_entry {'):rc.index('    __attribute__((always_inline)) int init(')]+'};\n'
PRE='''#include "wkc2.h"
struct cache;
%s
extern "C" {
struct mem_pool;
void fn_0002b48c(mem_pool* p, int id);
void* fn_00bc2ef0(void* d, const void* s, u32 n);
}
struct mem_pool { u32 a, b, c; mem_pool(int id) { fn_0002b48c(this, id); } };
extern "C" void fn_0002b8ec(mem_pool p, void* at, u32 size);
'''
A0=A0.replace('resource_cache','cache')
R1=fr.REF; R2=fr.REF.replace('typedef Ref<1>','typedef Ref<2>')
RES='struct res_ { u32 f_0; int id; }; typedef res_* resource_ref;\nstruct own_ { char p[193]; u8 group; };'
VTS={'00bfdee4':R1,'00bff4b8':R1,'00c01fcc':R1,'00bfed78':R2}
CAL={'00c05e94':'00c05a54','00c06258':'00c059ac','00c06d4c':'00c05904'}
for a in CAL: VTS[a]=RES
AXS=dict(
 an=['s->entry(s->used.first)','s->first()'],
 cond=['e->value.p == 0 || e->value.p->n <= 1','!(e->value.p != 0 && e->value.p->n > 1)','e->value.p == 0 || ref_get(&e->value.p->n) <= 1','!e->value.p || e->value.p->n < 2','e->value.idle()','is_idle(e->value)','e->value.idle2()','e->value.idle3()','e->value.idle4()','e->value.cnt() <= 1','e->value.cnt2() <= 1','e->value.cnt3() <= 1','!e->value.busy()','!e->value.busy2()','!(e->value.cnt() > 1)','e->idle()','e->value.idle5()','e->value.idle6()','e->value.cnt() < 2','!e->value.p || e->value.p->only()','e->value.p == 0 || e->value.p->only()'],
 tk=['e->value.free(); s->drop_index(e->at); s->take(prev, e);','e->value.free(); s->remove(prev, e);','s->drop_index(e->at); s->take(prev, e);','s->remove(prev, e);','resource_ref v = s->remove(prev, e);'],
 nx=['cache_entry* next = s->entry(e->next);','cache_entry* next = e->next != 0 ? &s->block->base[e->next - 1] : 0;'],
 lp=['while (e != 0) { NX if (CD) { TK } else { prev = e; } e = next; }','while (e != 0) { NX if (CD) { TK e = next; } else { prev = e; e = next; } }','for (; e != 0; ) { NX if (!(CD)) prev = e; else { TK } e = next; }','while (e != 0) { NX if (!(CD)) { prev = e; } else { TK } e = next; }',
 'cache_entry* next; while (e != 0) { NZ if (CD) { TK } else { prev = e; } e = next; }','cache_entry* next; for (; e != 0; e = next) { NZ if (CD) { TK } else { prev = e; } }','while (e != 0) { NX cache_entry* q = prev; prev = e; if (CD) { prev = q; TK } e = next; }','while (e != 0) { NX cache_entry* c = e; if (CD) { TK } else { prev = c; } e = next; }',
 'while (e != 0) { cache_entry* c = e; cache_entry* next = s->entry(c->next); if (CD) { TK } else { prev = c; } e = next; }','while (e != 0) { cache_entry* c = e; e = s->entry(e->next); if (CC) { TC } else { prev = c; } }','do { NX if (CD) { TK } else { prev = e; } e = next; } while (e != 0);','while (e != 0) { NX if (CD) { TK } else { prev = e; } if (next == 0) break; e = next; }','while (true) { if (e == 0) break; NX if (CD) { TK } else { prev = e; } e = next; }','while (e != 0) { NX bool z = CD; if (z) { TK } else { prev = e; } e = next; }','while (e != 0) { NX if (CD) { TK } else prev = step(e); e = next; }'],
 pf=[0,1,2,3],ix=[0,1,2,3],en=[0,1,2,3],rs=[0,1,2],un=[0,1],tkf=['resource_ref v(e->value);','resource_ref v = e->value;'],
 sh=list(range(8)),fre=list(range(6)),
 us=['u32','u16'],di=['u32 at','u16 at'],dc=[0,1,2])
KS=list(AXS)
def lay(s,name,n):   # n pass-through layers on every call of a member
    return s if n==0 else re.sub(r'(?<![\w>])%s\('%name,'%s_%d('%(name,n),s)
def mkS(a):
    def f(k_):
        s=f0(k_); return s.replace('s->entry(s->used.first)',AXS['an'][k_[0]]).replace('entry(used.first)',AXS['an'][k_[0]].replace('s->','')).replace('    void sweep() {','    cache_entry* first() { return entry(used.first); }\n    void sweep() {') if s and k_[0] else s
    def f0(k):
        d={n:AXS[n][i] for n,i in zip(KS,k)}; b=A0
        L=''
        for nm,ty,ar in (('index','u32','cache_entry* e'),('entry','cache_entry*','u16 i')):
            for i in range(1,4): L+='    %s %s_%d(%s) { return %s(%s); }\n'%(ty,nm,i,ar,nm+('_%d'%(i-1) if i>1 else ''),ar.split()[-1])
        L+='    void push_free_1(cache_entry* e) { push_free(e); }\n    void push_free_2(cache_entry* e) { push_free_1(e); }\n    void push_free_3(cache_entry* e) { push_free_2(e); }\n    void reset_1(cache_entry* e) { reset(e); }\n    void reset_2(cache_entry* e) { reset_1(e); }\n    void unlink_1(cache_entry* p, cache_entry* e) { unlink(p, e); }\n    resource_ref remove(cache_entry* prev, cache_entry* e) { drop_index(e->at); return take(prev, e); }\n'
        i=b.index('    void push_free('); h,t=b[:i],b[i:]
        def bod(t,nm,n): return re.sub(r'(?<![\w])%s\('%nm,'%s_%d('%(nm,n),t) if n else t
        t=bod(bod(t,'entry',d['en']),'index',d['ix'])
        j=t.index('    resource_ref take('); u,v=t[:j],t[j:]; v=v.replace('push_free(','push_free%s('%(['','_1','_2','_3'][d['pf']])).replace('reset(','reset%s('%(['','_1','_2'][d['rs']])).replace('unlink(','unlink%s('%(['','_1'][d['un']])).replace('resource_ref v(e->value);',d['tkf'])
        u=u.replace('u32 i = index','%s i = index'%d['us']).replace('drop_index(u32 at)','drop_index(%s)'%d['di'])
        if d['dc']==1: u=u.replace('int n = count - at - 1;','u32 n = count - at - 1;')
        if d['dc']==2: u=u.replace('int n = count - at - 1;','u32 n = count - at; n--;')
        b=h+L+u+v; vt=VTS[a]
        if a in CAL:
            cd='e->value->id == id'; tk=d['tk']; tk='resource_ref r = e->value; '+tk+' fn_%s(r, mem_pool(o->group), r);'%CAL[a]
            if 'v = ' in d['tk']: tk=d['tk']+' fn_%s(v, mem_pool(o->group), v);'%CAL[a]
            sg='extern "C" void fn_%s(res_* p, mem_pool m, void* q);\nextern "C" void fn_%s(own_* o, int id, cache* s, cache_entry* e) {\n    cache_entry* prev = 0;'%(CAL[a],a)
        else:
            cd=d['cond']; tk=d['tk']; vt=vt.replace('    void free() {','    bool idle() const { return p == 0 || p->n <= 1; }\n    bool idle2() const { if (p == 0) return true; return p->n <= 1; }\n    bool idle3() const { if (p != 0) return p->n <= 1; return true; }\n    bool idle4() const { if (p != 0 && p->n > 1) return false; return true; }\n    int cnt() const { return p != 0 ? p->n : 0; }\n    int cnt2() const { if (p == 0) return 0; return p->n; }\n    int cnt3() const { return p ? p->get() : 0; }\n    bool busy() const { return p != 0 && p->n > 1; }\n    bool busy2() const { if (p == 0) return false; return p->n > 1; }\n    bool idle5() const { return p ? p->n <= 1 : true; }\n    bool idle6() const { if (p) { if (p->n > 1) return false; } return true; }\n    void free() {',1)+'\nstatic inline bool is_idle(const resource_ref& r) { return r.p == 0 || r.p->n <= 1; }'
            vt=vt.replace('    void addref()','    int get() { return n; }\n    bool only() { return n <= 1; }\n    void addref()',1)
            sg='extern "C" void fn_%s(cache* s) {\n    cache_entry* e = s->entry(s->used.first);\n    cache_entry* prev = 0;'%a
        c_=lambda x: re.sub(r'\be\b','c',x)
        body=d['lp'].replace('NX',d['nx']).replace('NZ',d['nx'].replace('cache_entry* next','next',1)).replace('CC',c_(cd)).replace('TC',c_(tk)).replace('CD',cd).replace('TK',tk).replace('step(e)','e')
        fre=['e->value.free();','e->drop();','clear_ref(&e->value);','clear_ref(e->value);','{ resource_ref* r = &e->value; r->free(); }','s->drop_value(e);'][d['fre']]
        body=body.replace('c->value.free();',c_(fre))
        body=body.replace('e->value.free();',fre)
        b=b.replace('struct cache_entry {\n','struct cache_entry {\n    void drop() { value.free(); }\n',1).replace('struct cache_entry {','static inline void clear_ref(resource_ref* r) { r->free(); }\nstatic inline void clear_ref(resource_ref& r) { r.free(); }\nstruct cache_entry {',1) if a not in CAL else b
        if a not in CAL:
            b=b.replace('};\n#','};\n'); i=b.rindex('};'); M=[('    void drop_value(cache_entry* e) { e->value.free(); }\n')]
            st={0:'cache_entry* e = s->entry(s->used.first); cache_entry* prev = 0;',1:'cache_entry* prev = 0; cache_entry* e = s->entry(s->used.first);'}
            q=d['sh']; ini=st[q&1]
            if q>>1:
                mb=(ini+' '+body).replace('s->',''); M.append('    void sweep() { %s }\n'%mb); M.append('    void sweep1() { sweep(); }\n    void sweep2() { sweep1(); }\n')
                run={1:'s->sweep();',2:'s->sweep1();',3:'s->sweep2();'}[q>>1]
            else: run=ini+' '+body
            b=b[:i]+''.join(M)+b[i:]
            return PRE%vt+b+'extern "C" void fn_%s(cache* s) { %s }\n'%(a,run)
        return PRE%vt+b+sg+'\n    '+d['lp'].replace('NX',d['nx']).replace('CD',cd).replace('TK',tk)+'\n}\n'
    return f
def runS(a,secs,seed,st): return climb5(a,'fn_'+a,mkS(a),[list(range(len(AXS[n]))) for n in KS],st+[tuple([0]*len(KS))],secs,seed)
if __name__=='__main__':
    p=S+'/b5_swp.txt'; st=[ast.literal_eval(l) for l in open(p)] if os.path.exists(p) else []
    for a in H7[2:]:
        B=runS(a,float(H7[0]),int(H7[1]),st[:40]); st=[b[2] for b in B[:6]]+st; st=list(dict.fromkeys(st)); open(p,'w').write('\n'.join(map(repr,st[:60])))
