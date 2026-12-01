import argparse, hashlib, json, re, urllib.request
from pathlib import Path

def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'aipa-loader','Accept':'application/vnd.github+json'}),timeout=20) as response:
        data=response.read(5_000_001)
    if len(data)>5_000_000: raise ValueError('response too large')
    return data

def load(repo,fetcher=fetch):
    if not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+',repo): raise ValueError('expected OWNER/REPO')
    api='https://api.github.com/repos/'+repo
    release=json.loads(fetcher(api+'/releases/latest'))
    if release.get('draft') or release.get('prerelease'): raise ValueError('not stable')
    tag=release['tag_name']
    from urllib.parse import quote
    commit=json.loads(fetcher(api+'/commits/'+quote(tag,safe='')))['sha']
    if not re.fullmatch(r'[0-9a-f]{40}',commit): raise ValueError('invalid commit')
    base=f'https://raw.githubusercontent.com/{repo}/{commit}/'
    manifest=json.loads(fetcher(base+'manifest.json'))
    if manifest.get('channel')!='stable' or tag!='v'+manifest['version'] or manifest.get('entrypoint')!='AUDITOR.md': raise ValueError('release/manifest mismatch')
    data=fetcher(base+'AUDITOR.md')
    if hashlib.sha256(data).hexdigest()!=manifest['sha256']: raise ValueError('bundle digest mismatch')
    return data,commit,manifest
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('repo'); p.add_argument('--out',required=True); a=p.parse_args()
    data,commit,manifest=load(a.repo)
    with Path(a.out).open('xb') as f: f.write(data)
    print(json.dumps({'commit':commit,'version':manifest['version'],'output':a.out}))
