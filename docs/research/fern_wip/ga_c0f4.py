from nu6 import *
import re
def gen(g):
    rc=g.rc
    J=rc(['int','u32']); I='int'; 
    lj=lambda: rc(['for (%s j = 0; j < %s; j++) '%(J,N),'for (%s j = 0; j != %s; j++) '%(J,N)])
    nl=rc(['','','u32 n = d.n; ','int n = d.n; ','u8 n = d.n; ']); N='n' if nl else 'd.n'
    inl=rc([1,1,0]); T=rc(['t[i]','t[i]','v','v']); vd=rc(['u8 v = t[i]; ','int v = t[i]; '])
    eq=rc(['d.m[j].res == %s','%s == d.m[j].res'])%T
    vdd=vd if T=='v' else ''
    aeq=rc(['d.m[j].asp == %d','%d == d.m[j].asp'])
    sg=rc(['int s','u32 s']); rt=rc(['u8','u8','int','u32']); at=rc(['u8','u8','int','u32'])
    cond=rc(['i <= 3','i < 4'])
    v=rc([0,1,2])
    if inl:
        dn=nl
        body='{ %sfor (%s i = s; %s; i++) { %s%sif (%s) return %s; } return 1; }'%(dn,I,cond,vdd,lj(),eq,T)
        ab='{ %s%sif (%s) return 2; %sif (%s) return 1; return 0; }'%(dn,lj(),aeq%2,lj(),aeq%1)
        p=rc(['Di& d','Di& d','const Di& d'])
        h='static inline %s fr(%s, const u8* t, int s) %s\nstatic inline %s fa(%s) %s\n'%(rt,p,body,at,p,ab)
        f_='%s r = fr(d, t, s); %s a = fa(d); '%(rt,at)
        both=rc([0,0,1])
        if both:
            h='static inline void fb(%s, const u8* t, int s, %s& r, %s& a) { r = 1; a = 0; %sfor (%s i = s; %s; i++) { %s%sif (%s) { r = %s; goto ok; } } ok: %sif (%s) { a = 2; return; } %sif (%s) { a = 1; return; } }\n'%(p,rt,at,dn,I,cond,vdd,lj(),eq,T,lj(),aeq%2,lj(),aeq%1)
            f_='%s r; %s a; fb(d, t, s, r, a); '%(rt,at)
    else:
        h=''
        k=rc([0,1])
        f_='%s%s r = 1; for (%s i = s; %s; i++) { %s%sif (%s) { r = %s; goto ok; } } ok: '%(nl,rt,I,cond,vdd,lj(),eq,T)
        if k: f_+='%s a = 0; %sif (%s) { a = 2; goto ok2; } %sif (%s) { a = 1; goto ok2; } ok2: '%(at,lj(),aeq%2,lj(),aeq%1)
        else: f_+='%s a; %sif (%s) { a = 2; goto ok2; } %sif (%s) { a = 1; goto ok2; } a = 0; ok2: '%(at,lj(),aeq%2,lj(),aeq%1)
        f_=f_.replace('d.n','d.n')
    t=rc(TAB+TAB[:1]); st=rc(STT+['int s = !c->b28 ? 0 : c->w0 == 4 ? 3 : c->w0 == 5 ? 2 : c->w0 == 2; ','int s = 0; if (c->b28) s = c->w0 == 4 ? 3 : c->w0 == 5 ? 2 : c->w0 == 2 ? 1 : 0; ','int s = c->b28 ? (c->w0 == 4 ? 3 : c->w0 == 5 ? 2 : c->w0 == 2 ? 1 : 0) : 0; ','int s = 0; if (c->b28) s = sz(c->w0); ','int s = c->b28 ? sz(c->w0) : 0; ','int s = 0; if (c->b28) { int k = c->w0; if (k == 4) s = 3; else if (k == 5) s = 2; else { bool q = k == 2; s = q; } } ','int s = sx(c); ','int s = sy(c->w0, c->b28); ']).replace('int s',sg)
    ci=rc(['Cf cf = {0}; ','Cf cf; memset(&cf, 0, 16); ','Cf cf = {}; ','Cf cf = {}; '])
    a_=['cf.res = r; ','cf.fmt = 0; ','cf.asp = a; ','cf.pitch = rs.w * 4; ']; g.sh(a_)
    if rc([0,1]): ci='Cf cf = { r, 0, a }; '; a_=['cf.pitch = rs.w * 4; ']
    end='Rs rs; fn_0105ae08(r, &rs); '+ci+''.join(a_)+rc(['if (__builtin_expect(fn_0105ada8(0, &cf, 0, 1) < 0, 0)) { FL} ','if (ck(fn_0105ada8(0, &cf, 0, 1))) { FL} ','if (fn_0105ada8(0, &cf, 0, 1) < 0) { FL} ','int e = fn_0105ada8(0, &cf, 0, 1); if (e < 0) { FL} ']).replace('FL',FLE)+rc(['c->w = rs.w; c->h = rs.h; ','c->h = rs.h; c->w = rs.w; '])+'St st; '
    sl=rc(['while (fn_0105ade8(0, 0, &st) == 0) { if (st.state == 0) break; sc1(300, 141); } ','while (fn_0105ade8(0, 0, &st) == 0 && st.state != 0) sc1(300, 141); '])
    l=rc([L,L.replace('c->w4 = st.dm.asp; c->w8 = st.dm.scan;','c->w8 = st.dm.scan; c->w4 = st.dm.asp;')])
    gd='fn_0105adc8(0, 0, &d); '
    pre=rc([gd+t,t+gd])
    zz=z+'static inline bool ck(int e) { return e < 0; }\n'
    if rc([0,0,1]): zz=zz.replace('fn_0105ade8(u32, u32, St*)','fn_0105ade8(u32, u32, u32)'); sl=sl.replace('&st','(u32)&st')
    zz=zz.replace('int w0;',rc(['int w0;','u32 w0;','int w0;']))
    return zz+'static inline int sz(int k) { if (k == 4) return 3; if (k == 5) return 2; if (k == 2) return 1; return 0; }\nstatic inline int sx(C* c) { if (!c->b28) return 0; if (c->w0 == 4) return 3; if (c->w0 == 5) return 2; if (c->w0 == 2) return 1; return 0; }\nstatic inline int sy(int k, bool b) { if (!b) return 0; switch (k) { case 4: return 3; case 5: return 2; case 2: return 1; } return 0; }\n'+h+'int f(C* c) { Di d; %s%s%s%s%s%s}'%(pre,st,f_,end,sl,l)
