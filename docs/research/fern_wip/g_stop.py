def gen(R):
    ty=R(['u32','u32','int']); 
    neg=R(['H == -1','H != -1 ? 0 : 1','!valid()','valid() == false','H + 1 == 0','!(H != -1)','isNone(H)','H == kNone','!h2.ok()'])
    pos=R(['H != -1','valid()','!(H == -1)','!isNone(H)','H != kNone','h2.ok()'])
    H=R(['h','h','get()'])
    f=lambda x:x.replace('H',H)
    st=R(['int s = ST; if (s == 5) return 1; s = ST; return s == 6;','return ST == 5 || ST == 6;','if (ST == 5) return 1; if (ST == 6) return 1; return 0;','if (ST == 5 || ST == 6) return 1; return 0;','return is5() || is6();'])
    ST=R(['fn_00035700(h)','state()','((int)fn_00035700(h))'])
    st=st.replace('ST',ST)
    b=R(['bool','int','bool'])
    p=R([f'if ({f(neg)}) return 0; {st}',f'if ({f(pos)}) {{ {st} }} return 0;',f'{b} r = 0; if ({f(pos)}) r = ({ST} == 5 || {ST} == 6); return r;',f'return {f(pos)} && ({ST} == 5 || {ST} == 6);',f'if (({f(pos)}) == 0) return 0; {st}'])
    s=R([f'if ({f(neg)}) return; fn_00035ad4(h); h = -1;',f'if ({f(pos)}) {{ fn_00035ad4(h); h = -1; }}'])
    if R([0,0,1]): s=s.replace('h = -1','clear()')
    m=R(['if (P) Q;','if (!P) return; Q;','if (P) { Q; }','a->h.end();','a->h.end2();','if (valid) Q;'])
    if 'valid)' in m: m='bool valid = P; if (valid) Q;'
    m=m.replace('P','a->h.playing()').replace('Q','a->h.stop()')
    g=R(['',f'if ({f(pos).replace("H","a->h.h")}) ',f'if ({f(neg)}) return; '])
    if 'valid' in g or 'ok' in g or 'get()' in g: g=''
    g=__import__('re').sub(r'\bh\b','a->h.h',g).replace('a->a->','a->') if g else g
    return ('#include "wkc2.h"\nextern "C" { int fn_00035700(u32); int fn_00035ad4(u32); }\nenum { kNone = -1 };\nstatic inline bool isNone('+ty+' x) { return x == -1; }\nstruct B { char p[24]; '+ty+' h; inline bool ok() { return h != -1; } };\nstruct H { union { struct { char p[24]; '+ty+' h; }; B h2; }; inline bool valid() { return h != -1; } inline '+ty+' get() { return h; } inline int state() { return fn_00035700(h); } inline bool is5() { return fn_00035700(h) == 5; } inline bool is6() { return fn_00035700(h) == 6; } inline void clear() { h = -1; } inline '+b+' playing() { '+p+' } inline void stop() { '+s+' } inline void end() { if (playing()) stop(); } inline void end2() { if (!playing()) return; stop(); } };\nstruct A { char p[16136]; H h; };\nextern "C" void fn_006cee94(A* a) { '+g+m+' }\n')
