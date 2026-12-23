from h69 import *
b=open('build/try/ke/bs.cpp').read(); T={}
import re
CORE=b[b.index('int m = 0; int lo'):b.rindex(' return 0; }')]
H0=b[:b.index('struct A {')]
F0='struct A { char p[60]; Q* res_; I* list; u32 x; int n; char q[27]; u8 ok; '
G={'ex':'if (!a->ok) return 0; if (!a->res_) return 0; if (!a->list) return 0; if (!a->n) return 0; if (!fn_0037a360(a->res_)) return 0; ',
'or':'if (!a->ok || !a->res_ || !a->list || !a->n || !fn_0037a360(a->res_)) return 0; ',
'ok':'if (!a->ok) return 0; if (!a->has()) return 0; ','ok2':'if (!a->ok) return 0; if (!a->res_ || !a->list || !a->n) return 0; if (!fn_0037a360(a->res_)) return 0; ',
'rd':'if (!a->ready()) return 0; ','rd2':'if (!ready(a)) return 0; ','rd3':'bool r = a->ready(); if (!r) return 0; ','rd4':'if (!a->on() || !a->has()) return 0; ','rd5':'if (!a->on()) return 0; if (!a->has()) return 0; ','and':''}
M='inline bool on() const { return ok; } inline bool has() { if (!res_) return false; if (!list) return false; if (!n) return false; return fn_0037a360(res_); } inline bool ready() { if (!ok) return false; if (!res_) return false; if (!list) return false; if (!n) return false; return fn_0037a360(res_); } '
for k,g in G.items():
  for ot in ('u8','bool','s8'):
    for sty in 'dmsv':
      for kt in ('u32','int','const u32&'):
        core=CORE; h=H0+F0.replace('u8 ok',ot+' ok')+M
        body=g+core+' return 0;' if k!='and' else 'if (a->ok && a->res_ && a->list && a->n && fn_0037a360(a->res_)) { '+core+' } return 0;'
        rd='static inline bool ready(A* a) { if (!a->ok) return false; if (!a->res_) return false; if (!a->list) return false; if (!a->n) return false; return fn_0037a360(a->res_); }\n'
        if sty=='d': t=h+'};\n'+rd+'extern "C" I* fn_00438f0c(A* a, u32 key) { '+body+' }\n'
        elif sty=='m':
          if k=='rd2': continue
          mb=re.sub(r'\ba->','this->',body); t=h+'inline I* find('+kt+' key) { '+mb+' } };\nextern "C" I* fn_00438f0c(A* a, u32 key) { return a->find(key); }\n'
        elif sty=='s': t=h+'};\n'+rd+'static inline I* find(A* a, '+kt+' key) { '+body+' }\nextern "C" I* fn_00438f0c(A* a, u32 key) { return find(a, key); }\n'
        else: t=h+'};\n'+rd+'extern "C" I* fn_00438f0c(A& r, '+kt+' key) { A* a = &r; '+body+' }\n'
        T[f'{k}/{ot}/{sty}/{kt[0:1]}']=t
print(len(T)); sv(0x438f0c,T,6)
