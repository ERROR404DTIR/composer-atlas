#!/usr/bin/env python3
"""Offline Composer lockfile inventory and comparison."""
import argparse,json,sys
from pathlib import Path

def load(path):
    data=json.loads(Path(path).read_text(encoding='utf-8'))
    if not isinstance(data,dict): raise ValueError('lockfile root must be an object')
    rows=[]
    for section in ('packages','packages-dev'):
        for p in data.get(section,[]):
            if not isinstance(p,dict) or not p.get('name') or not p.get('version'): raise ValueError(f'invalid entry in {section}')
            rows.append({'name':p['name'],'version':p['version'],'section':section,
              'type':p.get('type','library'),'license':p.get('license') or [],
              'source':(p.get('source') or {}).get('type',''),'dist':bool(p.get('dist'))})
    return rows

def audit(rows):
    return {'total':len(rows),'production':sum(r['section']=='packages' for r in rows),
      'development':sum(r['section']=='packages-dev' for r in rows),
      'missing_license':[r['name'] for r in rows if not r['license']],
      'missing_dist':[r['name'] for r in rows if not r['dist']],
      'licenses':dict(sorted({lic:sum(lic in r['license'] for r in rows) for r in rows for lic in r['license']}.items())),
      'packages':rows}

def compare(old,new):
    a={r['name']:r['version'] for r in load(old)}; b={r['name']:r['version'] for r in load(new)}
    return {'added':sorted(set(b)-set(a)),'removed':sorted(set(a)-set(b)),
      'changed':{k:{'from':a[k],'to':b[k]} for k in sorted(set(a)&set(b)) if a[k]!=b[k]}}

def main(argv=None):
    p=argparse.ArgumentParser(description='Inspect composer.lock without network access.')
    p.add_argument('lockfile'); p.add_argument('--compare',metavar='OTHER_LOCK'); p.add_argument('--json',action='store_true')
    a=p.parse_args(argv)
    try: result=compare(a.lockfile,a.compare) if a.compare else audit(load(a.lockfile))
    except (OSError,ValueError,json.JSONDecodeError) as e: print(f'error: {e}',file=sys.stderr); return 2
    if a.json: print(json.dumps(result,indent=2))
    else:
      if a.compare: print(f"Added: {len(result['added'])}  Removed: {len(result['removed'])}  Version changes: {len(result['changed'])}")
      else: print(f"Packages: {result['total']} (prod {result['production']}, dev {result['development']})\nMissing license: {len(result['missing_license'])}\nMissing dist: {len(result['missing_dist'])}")
    return 0
if __name__=='__main__': raise SystemExit(main())
