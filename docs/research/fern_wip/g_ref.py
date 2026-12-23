import re
def gen(R):
    idx=R(['u32 i = (u32)id >> 16;','int i = (u32)id >> 16;','u16 i = (u32)id >> 16;','u32 i = id >> 16;'])
    idt=R(['int','u32','u32']); gent=R(['u16 g = id;','u16 g = (u16)id;','int g = id & 0xffff;','','u32 g = (u16)id;'])
    g='g' if gent else R(['(u16)id','(id & 0xffff)'])
    mkey=R([0,0,1])
    if mkey: idx=R(['Id k; k.v = id; u32 i = k.i;','Id k; k.v = id; int i = k.i;']); g='k.g'; gent=''
    T_=R(['T* t = &m->s->t[i]; if (i >= 128) t = 0;','T* t = 0; if (i < 128) t = &m->s->t[i];','T* t = m->s->at(i);','T* t = i < 128 ? &m->s->t[i] : 0;','T* t = m->s->at2(i);','S* s = m->s; T* t = 0; if (i < 128) t = &s->t[i];','S* s = m->s; T* t = s->at(i);','T* t; if (i >= 128) t = 0; else t = &m->s->t[i];','T* t = m->at(i);'])
    chk=R(['t->gen != G','G != t->gen','!(t->gen == G)']).replace('G',g)
    tr='__asm__ volatile ("tw 31,1,1");'
    a=R([idx+' '+gent,gent+' '+idx])
    get=f'{a} {T_} if ({chk}) {tr} return t;'
    rt=R(['T*','T*','T&'])
    if rt=='T&': get=get.replace('return t;','return *t;')
    sg=R([0,1]) 
    pre=f'static inline {rt} get(M* m, {idt} id) {{ {get} }}\n'
    call='get(m, id)'
    t=R(['T* t = C; Ar& a = t->arr;','Ar* a = &(C)->arr;','T* t = C;','Ar& a = (C)->arr;']) if rt=='T*' else R(['T& t = C;','Ar& a = C.arr;','Ar* a = &C.arr;'])
    ar='a.' if 'Ar&' in t else 'a->' if 'Ar*' in t else ('t->arr.' if rt=='T*' else 't.arr.')
    el=R(['if (!@has(n)) return 0; E* e = @at(n);','E* e = @get(n);','E* e = @get2(n);','if (n >= @n) return 0; E* e = &@p[n];','if (n >= @n) return 0; E* e = @p + n;','E* e = @get3(n);']).replace('@',ar)
    fin=R(['if (!e || e->h) return 0; return &e->v;','if (!e) return 0; if (e->h) return 0; return &e->v;','int* r = &e->v; if (!e || e->h) return 0; return r;','if (e && !e->h) return &e->v; return 0;'])
    rt2=R(['int*','int*','u32*']); nt=R(['u32','u32','int']); 
    fin=fin if rt2=='int*' else fin.replace('&e->v','(u32*)&e->v').replace('int* r','u32* r')
    w=R([0,0,1])
    body=f'{t.replace("C",call)} {el} {fin}'
    main=f'extern "C" {rt2} fn_00b26708(M* m, {idt} id, {nt} n) {{ {body} }}\n'
    pads=R(range(3))
    return ('#include "wkc2.h"\nstruct E { char p[16]; int h; char q[16]; int v; u32 r[2]; };\nstruct Id { union { struct { u16 i; u16 g; }; u32 v; }; };\nstruct Ar { u32 c; u32 n; E* p; inline bool has(u32 i) { return i < n; } inline E* at(u32 i) { return &p[i]; } inline E* get(u32 i) { if (i >= n) return 0; return &p[i]; } inline E* get2(u32 i) { return i < n ? &p[i] : 0; } inline E* get3(u32 i) { E* r = 0; if (i < n) r = &p[i]; return r; } };\nstruct T { u16 a; u16 gen; Ar arr; char q[24]; };\nstruct S { char p[776]; T t[128]; inline T* at(u32 i) { if (i >= 128) return 0; return &t[i]; } inline T* at2(u32 i) { T* r = 0; if (i < 128) r = &t[i]; return r; } };\nstruct M { S* s; inline T* at(u32 i) { if (i >= 128) return 0; return &s->t[i]; } };\n'+pre+main)
