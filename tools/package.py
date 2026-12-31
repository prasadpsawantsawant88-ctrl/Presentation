"""Build a standalone upload ZIP from the current public kit sources."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from tempfile import TemporaryDirectory
import subprocess, sys
root=Path(__file__).resolve().parents[1]
entry=['00-START-HERE.md','AGENTS.md','CLAUDE.md','SKILL.md','Master-Prompt.txt','PROMPT.md','README.md','llms.txt','Studio.html','CONTRIBUTING.md']
paths=[root/p for p in entry]
for folder in ['engine','tools','workflow','guides','templates','resources','examples']:
    paths.extend(p for p in sorted((root/folder).glob('*')) if p.is_file() and p.suffix in {'.html','.jpg','.webp','.webm','.md','.txt','.py','.js','.cjs','.json'})
target=root/'Cinematic-HTML-Kit-v8.zip'
with TemporaryDirectory() as temp:
    examples = {}
    for name, slug in [('Signed-Chart','signed-chart'), ('The-Cherry-Effect','cherry-effect'),
                       ('Ticket-42','ticket-42'), ('Five-Minutes','five-minutes'),
                       ('After-Dark','after-dark'), ('Honeycomb','honeycomb'), ('Freight','freight')]:
        sample=Path(temp)/(name+'.html')
        subprocess.run([sys.executable,str(root/'engine/build.py'),str(root/'templates'/(slug+'.json')),str(sample)],check=True)
        examples['examples/'+sample.name]=sample
    with ZipFile(target,'w',ZIP_DEFLATED) as z:
        for p in paths:z.write(p,p.relative_to(root))
        for name,sample in examples.items(): z.write(sample,name)
    with ZipFile(target) as z:
        assert z.testzip() is None
        assert all(z.read(str(p.relative_to(root).as_posix()))==p.read_bytes() for p in paths)
        assert all(z.read(name)==sample.read_bytes() for name,sample in examples.items())
        print(target.name,len(z.namelist()),'files verified')
