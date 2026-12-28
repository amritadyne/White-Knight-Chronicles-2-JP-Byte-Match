# ret2.py: the function's own return type: void (what is left in r3 is an accident), bool, s8, u8, s16, u16, u32, a pointer
import re
from loops import bal
def forms(s):
    R=[]; i=s.index('fn_@A('); j=s.rindex('\n',0,i)+1; h,b=s[:j],s[j:]
    m=re.match(r'((?:static )?(?:unsigned |signed )?[\w ]*?[\w*]+) (?=fn_@A\()',b)
    if not m: return R
    T=m[1]; k=b.index('{'); g=b[:k]; c=b[k:]
    rets=list(re.finditer(r'\breturn ([^;]*);',c))
    if T!='void' and rets:
        def v(m,keep=True):
            e=m[1].strip(); q=re.sub(r'^\([\w*]+\)(?=\()','',e)
            if re.search(r'\b(?:fn|stub)_\w+\(|vf\d+\(',e): return '{ %s; return; }'%q
            return 'return;'
        x=re.sub(r'\breturn ([^;]*);',v,c); R.append(('rvoid',h+'void '+g[m.end():]+x))
        y=re.sub(r'\{ return; \} \}$','{ } }',x)
        for t in ('bool','int','u8','s8','u16','s16','u32','s64','S*','void*'):
            if t==T or (t=='S*' and 'struct S ' not in h and 'struct S{' not in h): continue
            z=re.sub(r'\breturn (?!;)(?:\((?:int|u32|void\*|char\*|u8|u16|bool|s16|s8|u64)\)(?=[\(\w]))?([^;]*);',lambda q:('return (%s)(%s);'%(t,q[1]) if t!='bool' else 'return %s;'%q[1]),c)
            R.append(('r_'+t,h+t+' '+g[m.end():]+z))
        # the returned local as well
        L={r[1] for r in rets}; L={re.sub(r'^\(\w+\)','',x).strip('()') for x in L}
        for l in L:
            if re.fullmatch(r'[tv]\d+',l) and re.search(r'\b(?:int|LT|u32) %s;'%l,c):
                for t in ('bool','u8'):
                    z=re.sub(r'\b(?:int|LT|u32) %s;'%l,'%s %s;'%(t,l),c); z=re.sub(r'\b%s = \(int\)\(([01])\);'%l,lambda q:'%s = %s;'%(l,('false','true')[int(q[1])] if t=='bool' else q[1]),z)
                    R.append(('rl%s_%s'%(t,l),h+t+' '+g[m.end():]+re.sub(r'\breturn \(int\)\(%s\);'%l,'return %s;'%l,z))); R.append(('rm%s_%s'%(t,l),h+b[:k]+z))
    return R
