# wrl.py: wrapper layers around the inline helpers, as extra axes
import re
SG={'find':('static u32','cache_entry* base, u16* t, const u32& count, u32 key, u32* at','base, t, count, key, at',1),
'insert_index':('void','cache_entry* e','e',0),'push_used':('void','cache_entry* e','e',0),'pop':('cache_entry*','','',1),'index':(None,)*4,'entry':(None,)*4}
def layer(s,name,d):
    if d==0: return s
    m=re.search(r'\n( +)((?:static )?[\w\*]+(?: \w+)*[ \*]+)%s\(([^)]*)\)( const)? \{'%name,s)
    if not m: return None
    ret,par,cst=m[2],m[3],m[4] or ''; args=', '.join(re.search(r'(\w+)$',p.strip())[1] for p in par.split(',') if p.strip()); rv='' if ret.strip()=='void' else 'return '
    new=''.join('\n    %s%s_%d(%s)%s { %s%s(%s); }'%(ret,name,i,par,cst,rv,name if i==1 else '%s_%d'%(name,i-1),args) for i in range(1,d+1))
    s2=re.sub(r'(?<![\w])%s\((?=[^)]*\))'%name,'%s_%d('%(name,d),s[m.end():]); head=re.sub(r'(?<![\w ])%s\('%name,'%s_%d('%(name,d),s[:m.start()])
    return head+new+m[0]+s2
AXW={'find':(0,1,2,3,4,6),'insert_index':(0,1,2,3,5,8),'push_used':(0,1,2,4),'pop':(0,1,2,3),'index':(0,1,2),'entry':(0,1,2)}
def wrap(f):
    n=len(AXW)
    def h(k):
        s=f(k[:-n])
        for nm,d in zip(AXW,k[-n:]):
            if s is None: return None
            s=layer(s,nm,d)
        return s
    return h
