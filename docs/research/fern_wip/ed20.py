p='tools/forms.py'; s=open(p).read()
new=r'''def count_params(decls, code):
    """[code]: a `void*` parameter that is only counted with, compared or
    returned (`(char*)a2 + -1`) declared int, the result as well; and one
    used only as `a2 + K` moved on at the top, a2 += K (fn_0028121c)."""
    head, _, body = code.partition('\n')
    if any(re.search(r'\(\*\)', x) for x in (head,)):
        return []
    names = [v for v in re.findall(r'\bvoid\* (a\d+)(?=[,)])', head)
             if not re.search(rf'FIELD\([\w ]+\*?, (?:\(char\*\)\(?)?{v}\b|\b{v}->|\*\)\(?{v}\)?\)(?:->|\[)', body)]
    ret = re.match(r'void\* (?=fn_)', head) is not None
    texts = []

    def ints(h, b, ty):
        for v in names:
            h = re.sub(rf'\bvoid\* {v}\b', f'{ty} {v}', h)
            b = re.sub(rf'\(char\*\){v}\b', v, b)
            b = re.sub(rf'\(void\*\)\({v} ([+-])', rf'({ty})({v} \1', b)
        return h, b
    kinds = [(t, r) for t in ('int', 'u32') for r in ((None, 'int', 'u32') if ret else (None,))]
    if not names:
        kinds = [k for k in kinds if k[1] and k[0] == 'int']
    for ty, r in kinds:
        h, b = ints(head, body, ty) if names else (head, body)
        if r:
            h = re.sub(r'^void\* ', r + ' ', h)
            b = re.sub(r'(?m)^( +return )\((?:void\*|int|u32)\)', rf'\1({r})', b)
            b = re.sub(rf'(?m)^( +return \({r}\)\()\(char\*\)', r'\1(int)', b)
        texts.append((h, b))
    out = []
    for h, b in texts + [(head, body)]:
        if (h, b) != (head, body):
            out.append(h + '\n' + b)
        for v, ty in re.findall(r'\b(?:int|u32|void\*) (a\d+)(?=[,)])', h) and [(v, t) for t, v in re.findall(r'\b(int|u32) (a\d+)(?=[,)])', h)]:
            uses = re.findall(rf'\b{v}\b\)?(?: \+ (-?\d+))?', b)
            if len(uses) < 2 or len(set(uses)) != 1 or not uses[0]:
                continue
            c = re.sub(rf'\((?:int|u32)\)\({v}\) \+ {re.escape(uses[0])}\b|\b{v} \+ {re.escape(uses[0])}\b', v, b)
            if len(re.findall(rf'\b{v}\b', c)) == len(uses) and f'{v} + {uses[0]}' not in c:
                out.append(h + '\n' + f'    {v} += {uses[0]};\n' + c)
    return out[:24]


'''
s=s.replace("def aligned_locals(code):",new+"def aligned_locals(code):",1).replace("'aligned_locals',","'aligned_locals', 'count_params',",1)
open(p,'w').write(s)
p='tools/beam.py'; s=open(p).read(); s=s.replace(" aligned_locals"," aligned_locals count_params",1); open(p,'w').write(s)
