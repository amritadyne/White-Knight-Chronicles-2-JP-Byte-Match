p='tools/forms.py'; s=open(p).read()
old="    # a parameter shifted as a 64-bit value is a u8 or u16: only those can't\n"
assert s.count(old)==1
s=s.replace(old,'''    # a counted search with its first test back inside the loop
    flat = L_.unpeeled(words)
    if flat is not None:
        for ws in (flat, L_.relayout(flat)):
            try:
                r = ws and lift(address, ws, base)
            except Exception:
                r = None
            if r:
                if r[1] != first[1]:
                    out.append(('unpeeled', r))
                break
'''+old,1)
open(p,'w').write(s)
