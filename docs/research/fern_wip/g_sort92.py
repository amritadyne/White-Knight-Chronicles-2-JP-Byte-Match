def gen(R):
    lt=R(['M->list','list','M->list','l','at']); 
    def L(x): return f'&at({x})' if lt=='at' else f'&{lt}[{x}]' if R([1,1,0]) else (f'{lt} + {x}' )
    sw=R(['u8','bool','int','u8'])
    s1=R(['int s = lo;','int s = lo;','']); s='s' if s1 else 'lo'
    up=R(['for (int i = %s + 1; i <= hi; i++)'%s,'for (int i = %s + 1; hi >= i; i++)'%s,'int i = %s + 1; while (i <= hi)'%s,'for (int i = %s; ++i <= hi; )'%s])
    e1=R(['','','int e = lo;','int e = lo, k = hi;','int k = hi;']); e='e' if ' e ' in e1 else 'lo'; k='k' if ' k ' in e1 else 'hi'
    dn=R([f'for (int j = {k} - 1; j >= {e}; j--)',f'for (int j = {k} - 1; {e} <= j; j--)',f'int j = {k} - 1; while (j >= {e})',f'int j = {k}; while (--j >= {e})',f'for (int j = {k}; --j >= {e}; )',f'for (int j = {k}; j > {e}; j--)',f'int j = {k} - 1; for (; j >= {e}; --j)',f'for (int j = {k} - 1; j > {e} - 1; j--)'])
    def sg(t,a,b):
        return R([f'__builtin_memcpy(&{t}, {a}, sizeof(R)); __builtin_memcpy({a}, {b}, sizeof(R)); __builtin_memcpy({b}, &{t}, sizeof(R));',f'swap({a}, {b});',f'swapr(*{a}, *{b});'])
    sg1=sg('t','p','q'); sg2=sg('t2','q','p')
    if 'swap' in sg1 or 'swap' in sg2: sg1=sg1 if 'swap' in sg1 else 'swap(p, q);'; sg2=sg2 if 'swap' in sg2 else 'swap(q, p);'
    c1=R(['p->key >= q->key','q->key <= p->key']); c2=R(['q->key >= p->key','p->key <= q->key'])
    st=R(['p = q; q@;','p@; q@;','p = q@;'])
    def loop(h,c,g,o,inc):
        x=f'{{ if ({c}) {{ {g} sw = true; }} '+st.replace('@',o)+(inc if h.split(';')[-1].strip().startswith('while') and '--j' not in h else '')+' }'
        return h+' '+x
    lu=loop(up,c1,sg1,'++',' i++;'); ld=loop(dn,c2,sg2,'--',' j--;')
    A=f'{{ {s1} R* p = {L(s)}; R* q = p + 1; {lu} }}'; B=f'{{ {e1} R* p = {L(k)}; R* q = p - 1; {ld} }}'
    mode=R(['in','in','fn','fnl'])
    lt0='R* l = M->list; ' if lt=='l' else 'R* list = M->list; ' if lt=='list' else ''
    A='{ '+lt0+A[1:]; B='{ '+lt0+B[1:]
    pre=''; t='' if 'swap' in sg1 else 'R t, t2; '
    mv=R(['hi--;','hi = hi - 1;','--hi;']); ml=R(['lo++;','lo += 1;'])
    if mode=='in':
        body=R([f'do {{ sw = false; {A} if (!sw) break; {mv} sw = false; {B} {ml} }} while (sw);',f'for (;;) {{ sw = false; {A} if (!sw) break; {mv} sw = false; {B} {ml} if (!sw) break; }}',f'sw = true; while (sw) {{ sw = false; {A} if (!sw) break; {mv} sw = false; {B} {ml} }}'])
        dcl=R([f'{t}int lo = 0; int hi = m->n - 1; {sw} sw; ',f'{t}int hi = m->n - 1; int lo = 0; {sw} sw; ',f'{sw} sw; {t}int lo = 0; int hi = m->n - 1; ',f'{t}int lo, hi; {sw} sw; lo = 0; hi = m->n - 1; ',f'{t}int hi, lo; hi = m->n - 1; lo = 0; {sw} sw; '])
    else:
        pa,ar=R([('int lo, int hi','lo, hi'),('int hi, int lo','hi, lo')])
        rt=R(['bool',sw]); 
        pre=f'static inline {rt} up({pa}) {{ {t}{sw} sw = false; {A} return sw; }}\nstatic inline {rt} down({pa}) {{ {t}{sw} sw = false; {B} return sw; }}\n'
        body=R([f'for (;;) {{ if (!up({ar})) break; {mv} if (!down({ar})) break; {ml} }}',f'bool r; do {{ r = up({ar}); if (!r) break; {mv} r = down({ar}); {ml} }} while (r);'])
        dcl=R(['int lo = 0; int hi = m->n - 1; ','int hi = m->n - 1; int lo = 0; '])
    g=R(['if (!stub_0045e48c(m)) return 0; ','int ret = 0; if (stub_0045e48c(m)) { ','if (stub_0045e48c(m)) { ','bool ok = stub_0045e48c(m); if (!ok) return 0; '])
    end=' return 1;' if '{' not in g else ' ret = 1; } return ret;' if 'ret' in g else ' return 1; } return 0;'
    rty=R(['int','bool'])
    wrap=R([0,0,1])
    core='G* m = M; '+g+dcl+body+end
    if wrap:
        fn=f'static inline {rty} sort_it() {{ {core} }}\nint fn_00462968() {{ return sort_it(); }}'
    else: fn=f'int fn_00462968() {{ {core} }}'
    return '#include "wkc2.h"\nstruct R { u32 a; u32 key; char c[84]; };\nstruct G { char p0[244]; R* list; char pf8[4]; int n; };\nextern G* M;\nstatic inline R& at(int i) { return M->list[i]; }\nstatic inline void swap(R* a, R* b) { R t; __builtin_memcpy(&t, a, sizeof(R)); __builtin_memcpy(a, b, sizeof(R)); __builtin_memcpy(b, &t, sizeof(R)); }\nstatic inline void swapr(R& a, R& b) { R t = a; a = b; b = t; }\n'+pre+'extern "C" { static __attribute__((noinline)) bool stub_0045e48c(G* m) { bool r; __asm__ volatile ("" : "=r"(r) : "r"(m)); return r; }\n'+fn+' }\n'
