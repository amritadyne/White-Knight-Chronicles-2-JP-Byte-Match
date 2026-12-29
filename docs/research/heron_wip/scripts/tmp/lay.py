def LAY(name, fields, extra=''):
    o=0; out=[]
    for off,decl,size in fields:
        if off<o: raise Exception('overlap at %d %s (at %d)'%(off,decl,o))
        if off>o: out.append('char pad%d[%d];'%(o,off-o))
        out.append(decl+';'); o=off+size
    last=[ (f[0],f[1]) for f in fields]
    import re
    ck=' '.join('char ck%s%d[__builtin_offsetof(%s, %s) == %d ? 1 : -1];'%(name,a,name,(re.search(r'\(\*(\w+)\)',d) or re.search(r'(\w+)(\[\d+\])*$',d.replace(' : ',':'))).group(1),a) for a,d in last if ':' not in d and '@@B' not in d and '{' not in d)
    return 'struct %s { %s %s }; %s\n'%(name,' '.join(out),extra,ck)
