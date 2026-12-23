import sys,re,subprocess
S='/tmp/claude-0/s/551377546439/scratchpad/'
for a in sys.argv[1:]:
    r=subprocess.run(['bash',S+'el.sh',a],capture_output=True,text=True,env={**__import__('os').environ,'S':S[:-1]}).stdout.split('\n')
    L=[x.strip() for x in r[1].split(' ; ')]
    tg={m[1][-4:] for x in L for m in [re.match(r'\S+ b\S* (?:cr\d,)?(?:0x)?([0-9a-f]{5,8})$',x)] if m}
    out=[]
    for x in L:
        if x.startswith('['): out.append(x); continue
        ad,ins=x.split(' ',1)
        if re.match(r'(std|ld) r\d+,\d+\(r1\)|nop|mflr|mtlr|blr|stdu r1|addi r1,r1|(stfd|lfd) f(3|2)\d,\d+\(r1\)|li r[78],0$|extsw r3,r3',ins) and ad not in tg: continue
        ins=re.sub(r'^(b\S* (?:cr\d,)?)(?:0x)?[0-9a-f]*([0-9a-f]{4})$',r'\1\2',ins) if not ins.startswith('bl ') else ins
        ins=ins.replace('cr7,','')
        out.append((ad+': ' if ad in tg else '')+ins)
    t='; '.join(out)
    t=re.sub(r'rlwinm r0,r9,4,0,27; rlwinm r9,r9,2,0,29.*?lhz r0,0\(r9\); cmpwi r0,0; ','[LK] ',t,count=1,flags=re.S)
    t=re.sub(r'lwz r9,1024\(r2\); clrldi r4,r3,32; lwz r3,1232\(r2\); li r5,0; li r6,-1; lwz r29,0\(r9\); addi r29,r29,(\d+); bl 769b4; clrldi r29,r29,32; lhz r9,0\(r29\); cmpwi r9,0; ',r'[HASH set+\1] ',t)
    t=re.sub(r'rlwinm r9,r0,4,0,27; rlwinm r0,r0,2,0,29; subf r9,r0,r9; add r9,r9,r\d+; addi r0,r9,-12; cmpwi r0,0; ','[E] ',t)
    t=re.sub(r'lwz r9,1024\(r2\); (?:mr r30,r3; |fmr f31,f1; )?lwz r3,1232\(r2\); (?:fmr f31,f1; |mr r\d+,r3; )?clrldi r4,r(\d+),32; (?:mr r\d+,r3; )?li r5,0; (?:li r6,-1; )?lwz r29,0\(r9\); (?:li r6,-1; )?addi r29,r29,(\d+); (?:clrldi r29,r29,32; )?bl 769b4; (?:clrldi r29,r29,32; )?lhz r9,0\(r29\); cmpwi r9,0; ',r'[HASHs \1 set+\2] ',t)
    t=t.replace('lwz r4,1036(r2); lwz r5,1040(r2);','lwz r5,1040(r2); lwz r4,1036(r2);').replace('clrldi r9,r0,32; lwz r0,0(r9); cmpwi r0,0; ','[VAL] ').replace('clrldi r3,r0,32; lwz r5,1040(r2); lwz r4,1036(r2); li r6,0; bl bc3e60; ','[ACTOR] ').replace('clrldi r3,r0,32; lwz r5,1528(r2); lwz r4,1036(r2); li r6,0; bl bc3e60; ','[EFFECT] ')
    print('==',a,t)
