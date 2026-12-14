import argparse, pathlib, os, shutil, subprocess, datetime, json, hashlib, sys
P=pathlib.Path
repo=P(__file__).resolve().parents[2]; shared=repo/'zed'
local=P(os.environ.get('ZED_CONFIG_DIR',str(P(os.environ.get('XDG_CONFIG_HOME',str(P.home()/'.config')))/'zed'))).expanduser()
backups=P(os.environ.get('ZED_BACKUP_DIR',str(P.home()/'.local/state/zed-config-backups'))).expanduser()
files=('settings.json','keymap.json','tasks.json'); dirs=('themes','snippets')
p=argparse.ArgumentParser(); p.add_argument('action',choices=['install','backup','restore','sync','status','doctor','rollback']); p.add_argument('--dry-run',action='store_true'); p.add_argument('--force',action='store_true'); p.add_argument('--push',action='store_true'); p.add_argument('--pull',action='store_true'); p.add_argument('--snapshot'); a=p.parse_args()
def git(*args): return subprocess.check_output(['git','-C',str(repo),*args],text=True).strip()
def inventory(root):
    if root.is_symlink(): raise ValueError(f'Symlink root not supported: {root}; migrate manually first')
    out={}
    for name in files+dirs:
        q=root/name
        if q.is_symlink(): raise ValueError(f'Symlink not supported: {q}')
        if name in files and q.is_file(): out[name]=q
        elif name in dirs and q.is_dir():
            for f in q.rglob('*'):
                if f.is_symlink(): raise ValueError(f'Symlink not supported: {f}')
                if f.is_file() and f.suffix=='.json' and not any(x.startswith('.') for x in f.relative_to(q).parts): out[str(f.relative_to(root))]=f
    return out
def hashes(root): return {k:hashlib.sha256(v.read_bytes()).hexdigest() for k,v in inventory(root).items()}
def snapshot(root):
    dest=backups/(datetime.datetime.now().strftime('%Y%m%d-%H%M%S-%f')+'-'+('local' if root==local else 'repo'))
    dest.mkdir(parents=True,mode=0o700)
    for k,v in inventory(root).items():
        t=dest/k;t.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(v,t)
    print('Backup:',dest);return dest
def transfer(src,dst,delete=False):
    s=inventory(src); d=inventory(dst)
    if not s and not delete: raise ValueError(f'No managed files in {src}')
    changed=[k for k,v in s.items() if k not in d or v.read_bytes()!=d[k].read_bytes()]; removed=sorted(d.keys()-s.keys()) if delete else []
    print(f'{src} -> {dst}: {len(changed)} copy, {len(removed)} remove')
    for k in changed: print(' COPY',k)
    for k in removed: print(' REMOVE',k)
    if a.dry_run or not (changed or removed): return
    snapshot(dst)
    for k in changed:
        t=dst/k;t.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(s[k],t)
    for k in removed: d[k].unlink()
def clean_git():
    if git('status','--porcelain'): raise ValueError('Repository has changes; commit or resolve them before pulling.')
def pull():
    clean_git(); print('Pull --ff-only');
    if not a.dry_run: print(git('pull','--ff-only'))
def push():
    if a.dry_run: print('Would push existing commits');return
    if git('status','--porcelain'): raise ValueError('Review and commit repository changes manually before pushing.')
    print(git('push'))
try:
    if local.resolve()==shared.resolve(): raise ValueError('Local and repository directories must be independent.')
    if a.action in ('install','restore','sync','backup','status','doctor'): inventory(local);inventory(shared)
    if a.action in ('install','restore'):
        if a.pull: pull()
        transfer(shared,local)
    elif a.action=='backup':
        if a.pull: raise ValueError('Pull separately before backup; review differences first.')
        transfer(local,shared)
        print('Review git diff before committing. No automatic staging or commits.')
    elif a.action=='sync':
        if hashes(local)!=hashes(shared) and not a.force: raise ValueError('Local and repository differ. Choose backup or restore explicitly, or --force to restore repository over local.')
        pull();transfer(shared,local)
    elif a.action=='status':
        l,r=hashes(local),hashes(shared)
        for k in sorted(l.keys()|r.keys()): print('same' if l.get(k)==r.get(k) else 'different' if k in l and k in r else 'local only' if k in l else 'repo only',k)
    elif a.action=='doctor':
        for root in (local,shared):
            for k,v in inventory(root).items():
                try: json.loads(v.read_text());print('JSON OK',v)
                except ValueError: print('Not strict JSON (may be valid JSONC):',v)
        print('Zed schema/runtime validation not performed.')
    elif a.action=='rollback':
        if not a.snapshot: raise ValueError('Provide --snapshot PATH from the backup directory.')
        s=P(a.snapshot).expanduser().resolve()
        if s.parent!=backups.resolve() or not s.is_dir(): raise ValueError('Invalid snapshot directory')
        transfer(s,local,delete=True)
    if a.push: push()
except (ValueError,OSError,subprocess.CalledProcessError) as e: sys.exit(str(e))
