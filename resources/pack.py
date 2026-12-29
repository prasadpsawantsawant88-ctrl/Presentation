"""Bundle a Studio deck and adjacent images offline using Python 3.9+."""
import argparse, base64, json, pathlib, re
Path = pathlib.Path
p = argparse.ArgumentParser(description=__doc__)
p.add_argument('deck',type=Path)
p.add_argument('output',type=Path)
args = p.parse_args()
if args.output.suffix.lower()!='.html':p.error('Choose a new .html filename')
if args.output.exists():p.error('Destination exists. Choose another name.')
template = (Path(__file__).resolve().parents[1]/'Studio.html').read_text(encoding='utf-8')
deck=json.loads(args.deck.read_text(encoding='utf-8-sig'))
if not deck.get('title') or not deck.get('slides'):p.error('Missing title or slides')
assets={}
for i,s in enumerate(deck['slides'],1):
    seen=set()
    if not s.get('layers'):p.error(f'No layers on slide {i}')
    for layer in s['layers']:
        key=layer.get('id')
        if not key or key in seen:p.error(f'Missing or repeated ID on slide {i}')
        seen.add(key)
        name=layer.get('image')
        if not name or name in assets:continue
        f=args.deck.parent/name
        if f.name!=name or f.is_symlink() or not f.is_file():p.error(f'Need a local image beside the JSON: {name}')
        kind={'.jpg':'jpeg','.jpeg':'jpeg','.png':'png','.webp':'webp'}.get(f.suffix.lower())
        if not kind:p.error('Use JPG, PNG or WebP')
        raw=f.read_bytes()
        if not {'jpeg':raw.startswith(b'\xff\xd8\xff'),'png':raw.startswith(b'\x89PNG\r\n\x1a\n'),'webp':raw.startswith(b'RIFF') and raw[8:12]==b'WEBP'}[kind]:p.error(f'Check the file type of {name}')
        assets[name]='data:image/'+kind+';base64,'+base64.b64encode(raw).decode('ascii')
for key,value in [('deck',deck),('assets',assets)]:
    payload=json.dumps(value,ensure_ascii=False,allow_nan=False,separators=(',',':')).replace('<',r'\u003c')
    pattern=r'(<script type="application/json" id="'+key+r'">).*?(</script>)'
    template,count=re.subn(pattern,lambda m:m[1]+payload+m[2],template,flags=re.S)
    if count!=1:p.error('Use the original Studio.html')
with args.output.open('x',encoding='utf-8') as out:out.write(template)
print(args.output)
