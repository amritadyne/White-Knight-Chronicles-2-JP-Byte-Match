# rawt.py: the lifter's own draft as a template (fallback when the converter's does not compile or is farther off)
import re
def raw(a):
    t=open('build/try/f_%s.cpp'%a).read(); t=re.sub(r'//[^\n]*|/\*.*?\*/','',t,flags=re.S)
    P=[l for l in t.split('\n') if l.startswith('#') and 'wkc2.h' not in l]
    t='\n'.join(l for l in t.split('\n') if not l.startswith('#'))
    m=re.search(r'(?m)^(?:extern "C" )?([\w ]+?\**) ?fn_%s\((?=[^;{]*\{)'%a,t)
    if not m: raise ValueError('no body')
    h,b=t[:m.start()],t[m.start():]; f=lambda x:re.sub(r'\s+',' ',x).strip()
    b=f(b).replace('fn_%s('%a,'fn_@A(',1)
    h=re.sub(r'\bfn_%s\('%a,'fn_@A(',f(h)); b=re.sub(r'\bfn_%s\('%a,'fn_@A(',b)
    return '// for: %s\n// flags: -O2\n//BODY\n// game\n#include "wkc2.h"\n%s\n%s\n%s\n'%(a,'\n'.join(P),h,b)
