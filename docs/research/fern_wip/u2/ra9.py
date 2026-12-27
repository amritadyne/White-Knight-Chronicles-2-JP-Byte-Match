from rf1 import *
import tryd,re
s=open(S+'/u2/efd8b.cpp').read(); V=[s]
G='struct Gm { u32 rw; Sb b[31]; u64 m[3]; };'
V.append(s.replace(G,'struct Gm { u32 rw; Sb b[31]; u64 m[3]; ~Gm() {} };'))
V.append(s.replace(G,'struct Gm { u32 rw; Sb b[31]; u64 m[3]; Gm() {} ~Gm() {} };'))
V.append(s.replace('struct Gm {','struct Bs { Sb b[31]; Bs() {} ~Bs() {} };\nstruct Gm {').replace(G,'struct Gm { u32 rw; Bs a; u64 m[3]; };').replace('_.b +','_.a.b +'))
V.append(s.replace('Sb() {','~Sb() {} Sb() {'))
V.append(s.replace('Sb() {','~Sb() { h.kk(); } Sb() {').replace('~Hp() { fn_00b31fa8(this); }','void kk() { fn_00b31fa8(this); }'))
V.append(s.replace('~Hp() { fn_00b31fa8(this); }','~Hp(); ').replace('struct Sb {','inline Hp::~Hp() { fn_00b31fa8(this); }\nstruct Sb {'))
V.append(s.replace('struct Al {','struct Mt { u64 m[3]; Mt() {} ~Mt() {} };\nstruct Al {').replace('u64 m[3]; };\nSb*','Mt m; };\nSb*').replace(G,'struct Gm { u32 rw; Sb b[31]; Mt m; };'))
V.append(s.replace('fn_00bc8070(void*);','fn_00bc8070(void*) throw();').replace('fn_00bc8080(void*);','fn_00bc8080(void*) throw();'))
V.append(s.replace('fn_00b31fa8(void*);','fn_00b31fa8(void*) throw();').replace('fn_00bc8070(void*);','fn_00bc8070(void*) throw();').replace('fn_00bc8080(void*);','fn_00bc8080(void*) throw();'))
V.append(s.replace('fn_00b31fa8(void*);','fn_00b31fa8(void*) __attribute__((cold));'))
V.append(s.replace('Al ga; Al2 gb;\nGm g_01550498_;','static Al ga; static Al2 gb;\nGm g_01550498_;'))
r=tryd.score('00b2efd8',V); print([x[0] for x in r])
