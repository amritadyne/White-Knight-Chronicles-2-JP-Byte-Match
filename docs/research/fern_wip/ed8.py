p='tools/forms.py'; s=open(p).read()
a=s.index("def sc_clobbers("); b=s.index("def post_increments("); f=s[a:b]
f=f.replace("def sc_clobbers(code):","def _sc_clobbers(code, back):").replace("        if extra and not","        if back and extra and not")
f+='''def sc_clobbers(code):
    return list(dict.fromkeys(_sc_clobbers(code, True) + _sc_clobbers(code, False)))


'''
s=s[:a]+f+s[b:]; open(p,'w').write(s)
