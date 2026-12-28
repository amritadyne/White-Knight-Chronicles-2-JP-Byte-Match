# loc.py: the type of one local (u64 for a value read before a store and passed after it; int, u32, bool, u8, u16, s64), all locals at once; address constants by int
import re
from tailm import split
def forms(s):
    R=[]; pre,b,post,decl=split(s); V=re.findall(r'\b(int|u32|u16|u8|LT|char\*|void\*|bool) ([tv]\d+);',s)[:14]
    for t,v in V:
        for n in ('u64','int','u32','bool','u16','u8','s64'):
            if n==t or (t.endswith('*') and n not in('u32','u64')): continue
            x=re.sub(r'\b%s %s;'%(re.escape(t),v),'%s %s;'%(n,v),s)
            if n in ('u64','s64','bool','u8','u16'):
                x=re.sub(r'\b%s = \((?:u32|int)\)(?=\()'%v,'%s = '%v,x)
                y=re.sub(r'\((?:u32|int)\)\(%s\)'%v,'%s'%v,x)
                if y!=x: R.append(('ln_%s_%s'%(n,v),y))
            if t.endswith('*'): x=re.sub(r'\b%s = (?:\((?:u32|int|char\*|void\*)\))?'%v,'%s = (u32)'%v,x)
            R.append(('l_%s_%s'%(n,v),x))
    return R
