import re,subprocess,sys
for a in sys.argv[1:]:
    fs=subprocess.run(f"grep -rl '{a}' src --include=*.cpp",shell=True,capture_output=True,text=True).stdout.split()
    fs.sort(key=lambda f:('game' not in f,'perm' not in f,a not in f))
    if not fs: print('#####',a,'none'); continue
    f=fs[0]; t=open(f).read()
    if len(t)>5000:
        # keep blocks that mention the address, plus its body
        blocks=re.split(r'\n(?=\S)',t); t='\n'.join(b for b in blocks if a in b or b.startswith('}') and 0)
    t=re.sub(r'( ?virtual void v\d+\(\);)+',lambda m:' /*%d slots*/'%m.group(0).count('virtual'),t)
    t='\n'.join(l for l in t.split('\n') if l.strip() and not l.startswith('//'))
    t=re.sub(r'^    ( +)?',' ',t,flags=re.M); t=re.sub(r'(struct v[34] \{).*','\\1..};',t)
    print('#####',a,f); print(t[:3500])
