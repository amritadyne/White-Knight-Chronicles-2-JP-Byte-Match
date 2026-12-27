# ret.py N FILE...: which return type each menu API function needs: flips one prototype at a time, tallies better/worse
import sys,re,os,collections; sys.path.insert(0,'tools/research/menu'); import vary
from concurrent.futures import ThreadPoolExecutor
def g(f):
    try:
        s=vary.resolve(open(f).read()); z0=vary.score(s)[0]
        if z0>=9: return
        a=re.search(r'// for: (\w+)',s)[1]
        for m in list(re.finditer(r'(?<![\w=(] )\b(void\*|void|int|u32|s64|u16|bool|float) (fn_\w{8})\((?=[^;{]*\);)',s)):
            if '@' in m[0] or s.count(m[2]+'(')<2: continue
            r={'void':'int','int':'void'}.get(m[1])
            if m[1]!='void' and re.search(r'(=|\(|,|return|\)|\+|\?|-|:) ?%s\('%m[2],s[m.end():]): continue
            if not r: continue
            z=vary.score(s[:m.start()]+r+' '+m[2]+'('+s[m.end():])[0]
            if z!=z0: print(m[2],m[1],r,round(z-z0,4),a,z,flush=True)
    except Exception as e: print('ERR',f,repr(e)[:60],flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(int(os.environ.get('J','3'))) as ex: list(ex.map(g,sys.argv[1:]))
