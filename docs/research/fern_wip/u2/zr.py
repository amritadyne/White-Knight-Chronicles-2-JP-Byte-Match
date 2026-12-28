import sys,re
# where zero constants are set and stored, per RTL pass
for f in sys.argv[2:]:
    s=open(f).read(); s=s[s.index(sys.argv[1]):]
    out=[]
    for m in re.finditer(r'\n\((insn|jump_insn|call_insn|code_label|note)[^\n]*(?:\n(?!\n|\()[^\n]*)*',s):
        b=re.sub(r'\s+',' ',m[0])
        if 'basic block' in b.lower() and m[1]=='note':
            k=re.search(r'\[bb (\d+)\]',b); out.append('|'+(k[1] if k else '?')); continue
        if m[1]=='insn':
            z=re.search(r'\(set \(reg:(\w\w)(?:/\w)* (\d+)[^()]*\) \(const_int 0 ',b)
            if z: out.append('z%s'%z[2]); continue
            z=re.search(r'\(set \(mem[^)]*?\(.*\) \(reg[^ ]* (\d+)',b)
            if z: out.append('st%s'%z[1])
        elif m[1]=='jump_insn': out.append('J')
        elif m[1]=='call_insn': out.append('C')
        elif m[1]=='code_label': out.append('L%s'%b.split()[1])
    print(f.split('.')[-1],' '.join(out)[:700]); print()
