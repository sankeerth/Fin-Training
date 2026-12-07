"""Package committed project files, excluding Git metadata and nested archives."""
import argparse
from datetime import date
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile

ROOT=Path(__file__).resolve().parent.parent


def git(*args):
    return subprocess.check_output(['git',*args],cwd=ROOT)


def build(snapshot_date):
    date.fromisoformat(snapshot_date)
    # Snapshot artifacts may be dirty; research must already be committed.
    for entry in git('status','--porcelain','--untracked-files=all').decode().splitlines():
        name=entry[3:].strip('"')
        if not name.endswith(('.zip','.zip.sha256')):
            raise ValueError('Commit research changes before packaging: '+name)
    revision=git('rev-parse','HEAD').decode().strip()
    names=[n for n in git('ls-files','-z').decode().split('\0') if n]
    selected=[n for n in names if not n.endswith(('.zip','.zip.sha256'))
              and '__pycache__' not in Path(n).parts
              and (not Path(n).name.startswith('.env') or Path(n).name=='.env.example')]
    path=ROOT/f'Fin-Training-research-review-{snapshot_date}.zip'
    temporary=path.with_suffix('.zip.tmp')
    with zipfile.ZipFile(temporary,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
        for name in selected:
            data=git('show',f'{revision}:{name}')
            if (ROOT/name).read_bytes()!=data:
                raise ValueError('Working copy differs from source commit: '+name)
            archive.writestr('Fin-Training/'+name,data)
        archive.writestr('Fin-Training/SNAPSHOT_INFO.json',json.dumps(
            dict(source_commit=revision,project_files=len(selected),
                 excluded='Git metadata, archives/checksums, environment secrets and caches'),indent=2)+'\n')
    with zipfile.ZipFile(temporary) as archive:
        if archive.testzip() is not None or len(archive.namelist())!=len(selected)+1:
            raise ValueError('Archive integrity failure')
        for name in selected:
            if archive.read('Fin-Training/'+name)!=(ROOT/name).read_bytes():
                raise ValueError('Archive content mismatch: '+name)
    temporary.replace(path)
    checksum=hashlib.sha256(path.read_bytes()).hexdigest()
    Path(str(path)+'.sha256').write_text(f'{checksum}  {path.name}\n# Source commit: {revision}\n')
    for old in ROOT.glob('Fin-Training-research-review-*.zip'):
        if old!=path:
            old.unlink()
            Path(str(old)+'.sha256').unlink(missing_ok=True)
    print(json.dumps(dict(archive=str(path),source_commit=revision,project_files=len(selected),
                          bytes=path.stat().st_size,sha256=checksum),indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--date',required=True,help='Snapshot date, YYYY-MM-DD')
    build(parser.parse_args().date)
