import sys; J7=sys.argv[1:]; sys.argv=['x','1']
import re,swd,bat,os
S=os.environ['S']
def ub(s,mode=0):
    s=s.replace('struct cache_block { cache_entry* base; u32 f_4; };','struct cache_block { u32 base_; u32 f_4; };')
    s=re.sub(r'block->base = \(cache_entry\*\)m;','block->base_ = (u32)m;',s)
    return re.sub(r'(?<![\w>])((?:\w+->)?block)->base\b(?!_)',r'((cache_entry*)\1->base_)',s)
if __name__=='__main__':
    for x in J7:
        a,f,fn=x.split(':'); s=open(S+'/'+f).read()
        for t in (s,ub(s)):
            r=swd.compf(fn,1,t,['-O2']); print(a,f,(bat.sc(bat.target(a),r[1]),len(r[1])) if not isinstance(r,str) else swd.ERR[-1][-300:])
