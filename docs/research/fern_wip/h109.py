from h69 import *
W='#include "wkc2.h"\n'
T={}
PL=['if (h == -1) return false; return fn_00035700(h) == 5 || fn_00035700(h) == 6;','if (h == -1) return false; if (fn_00035700(h) == 5) return true; if (fn_00035700(h) == 6) return true; return false;','if (h == -1) return false; if (fn_00035700(h) != 5 && fn_00035700(h) != 6) return false; return true;','if (h == -1) return 0; int s = fn_00035700(h); if (s == 5) return 1; s = fn_00035700(h); return s == 6;']
for (i,b),(j,st),(k,pl),(ty,neg),rt in itertools.product(enumerate(['if (a->h.playing()) a->h.stop();','H* h = &a->h; if (!h->playing()) return; h->stop();','if (a->h.playing() == false) return; a->h.stop();','a->h.end();','H* p = &a->h; if (p->h == -1) return; if (fn_00035700(p->h) != 5 && fn_00035700(p->h) != 6) return; p->stop();','H* p = &a->h; if (p->h == -1) return; if (fn_00035700(p->h) == 5 || fn_00035700(p->h) == 6) p->stop();']),enumerate(['if (h == -1) return; fn_00035ad4(h); h = NEG;','if (h != -1) { fn_00035ad4(h); h = NEG; }']),enumerate(PL),(('u32','-1'),('void*','(void*)-1')),('bool','int')):
   s='inline '+rt+' playing() { '+pl+' } inline void stop() { '+st.replace('NEG',neg)+' } inline void end() { if (playing()) stop(); }'
   t=W+'extern "C" { int fn_00035700(HT); int fn_00035ad4(HT); }\nstruct H { '.replace('HT',ty)+f'char p[24]; {ty} h; '+s+' };\nstruct A { char p[16136]; H h; };\nextern "C" void fn_006cee94(A* a) { '+b+' }\n'
   if ty=='void*': t=t.replace('== -1','== (void*)-1').replace('!= -1','!= (void*)-1')
   T[f'{i}{j}{k}{ty[0]}{rt[0]}']=t
sv(0x6cee94,T,4)
