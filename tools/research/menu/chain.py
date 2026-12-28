# chain.py: `t = f(); if (t != 0) return t;` repeated: the ways to write a chain of tries
import re
from loops import bal
def forms(s):
    i=s.index('fn_@A('); b=s.index('{',i); 
    X=re.compile(r'\s*(t\d+) = (?:\([\w* ]+\))?\(')
    C=[]; p=b+1; q0=None
    m=re.search(r'(t\d+) = ',s[p:])
    if not m: return []
    k=p+m.start(); st=k
    while True:
        m=re.match(r'\s*(t\d+) = (.*?); if \(\1 != 0\) \{ return (?:\(void\*\)|\(int\))?\(?\1\)?; \}',s[k:])
        if not m or ';' in m[2]: break
        C.append(m[2]); k+=m.end()
    m=re.match(r'\s*return ([^;]*); \}',s[k:])
    if len(C)<1 or not m: return []
    L=m[1]; e=k+m.end()-1; pre=s[:st]; post=s[e:]; ty='void*'
    c=lambda x:'(void*)(%s)'%x; R=[]
    def add(n,t): R.append((n,pre+'void* r; '+t+' '+post))
    allc=C+[L]
    add('ch_nest','r = '+c(allc[0])+'; '+''.join('if (!r) { r = %s; '%c(x) for x in allc[1:])+'} '*len(C)+'return r;')
    add('ch_flat','r = '+c(allc[0])+'; '+''.join('if (!r) r = %s; '%c(x) for x in allc[1:])+'return r;')
    add('ch_and','if ('+' && '.join('!(r = %s)'%c(x) for x in C)+') r = %s; return r;'%c(L))
    add('ch_andr','if ('+' && '.join('!(r = %s)'%c(x) for x in C)+') return %s; return r;'%c(L))
    add('ch_or','if ('+' || '.join('(r = %s)'%c(x) for x in C)+') return r; return %s;'%c(L))
    add('ch_ret',''.join('r = %s; if (r) return r; '%c(x) for x in C)+'r = %s; return r;'%c(L))
    add('ch_ret0',''.join('if ((r = %s)) return r; '%c(x) for x in C)+'return %s;'%c(L))
    add('ch_last',''.join('r = %s; if (r) return r; '%c(x) for x in allc)+'return 0;')
    add('ch_lastr',''.join('r = %s; if (r) return r; '%c(x) for x in allc)+'return r;')
    add('ch_goto',''.join('r = %s; if (r) goto out; '%c(x) for x in C)+'r = %s; out: return r;'%c(L))
    add('ch_do','do { '+''.join('r = %s; if (r) break; '%c(x) for x in C)+'r = %s; } while (0); return r;'%c(L))
    P=re.sub(r'\b(?:void|char)\* (fn_@A\()',r'S* \1',pre); Q=lambda x: re.sub(r'^(?:\((?:void|char)\*\)\()+','((',x) if 0 else x
    if P!=pre:
        d=lambda x:'(S*)(%s)'%x
        R.append(('ch_Sif',P+''.join('if (S* r = %s) return r; '%d(x) for x in allc)+'return 0; '+post))
        R.append(('ch_Sif2',P+''.join('if (S* r = %s) return r; '%d(x) for x in C)+'return %s; '%d(L)+post))
        R.append(('ch_Sflat',P+'S* r = '+d(allc[0])+'; '+''.join('if (!r) r = %s; '%d(x) for x in allc[1:])+'return r; '+post))
    for n,t in list(R):
        if n.startswith('ch_S'): continue
        R.append((n+'_i',t.replace('void* r;','int r;').replace('(void*)(stub','(int)(stub').replace('(void*)(fn_','(int)(fn_').replace('void* fn_@A(','int fn_@A(',1)))
    return R
