import ast, json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
files = []
paths = subprocess.check_output(['git','ls-files'], cwd=ROOT, text=True).splitlines()
for name in paths:
    p=ROOT/name
    if not p.is_file() or any(x in p.parts for x in ('node_modules','venv','dist','__pycache__','.pytest_cache','artifacts')):
        continue
    if p.suffix not in ('.py','.ts','.tsx','.mjs','.js','.ps1','.css'):
        continue
    if not name.startswith(('aether-backend/','aether-frontend/','aether-web/','scripts/')):
        continue
    source=p.read_text(encoding='utf-8-sig',errors='replace')
    symbols=[]; doc=''; tests=[]; routes=[]
    if p.suffix=='.py':
        try:
            tree=ast.parse(source);doc=ast.get_docstring(tree) or ''
            def walk(items,parent=''):
                for n in items:
                    if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)):
                        nm=parent+n.name
                        symbols.append(dict(name=nm,line=n.lineno,end=n.end_lineno,kind=type(n).__name__,doc=ast.get_docstring(n) or ''))
                        if n.name.startswith('test_'):tests.append(n.name)
                        for d in n.decorator_list:
                            if isinstance(d,ast.Call) and isinstance(d.func,ast.Attribute) and d.func.attr in ('get','post','patch','delete','put'):
                                routes.append(dict(method=d.func.attr.upper(),path=ast.literal_eval(d.args[0]) if d.args else '',line=n.lineno))
                        walk(n.body,nm+'.')
            walk(tree.body)
        except SyntaxError:pass
    else:
        for i,line in enumerate(source.splitlines(),1):
            m=re.match(r'^\s*(?:export\s+)?(?:default\s+)?(?:async\s+)?(?:class|function)\s+(\w+)',line)
            if m:symbols.append(dict(name=m[1],line=i,kind='JS symbol'))
            m=re.search(r"test\(['\"](.+?)['\"],",line)
            if m:tests.append(m[1])
    files.append(dict(path=name,lines=len(source.splitlines()),nonempty=sum(bool(x.strip()) for x in source.splitlines()),doc=doc,symbols=symbols,tests=tests,routes=routes))
out=ROOT/'tmp/defense/source_inventory.json'
out.write_text(json.dumps(files,indent=2),encoding='utf-8')
print(json.dumps({'files':len(files),'lines':sum(f['lines'] for f in files),'backend_app_files':sum(f['path'].startswith('aether-backend/') and '/tests/' not in f['path'] and '/scripts/' not in f['path'] for f in files),'frontend_src_files':sum(f['path'].startswith('aether-frontend/src/') for f in files)},indent=2))
