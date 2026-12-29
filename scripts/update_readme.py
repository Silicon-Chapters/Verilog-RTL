"""Refresh the repository index. Only the marked block is generated."""
from pathlib import Path
import argparse, json, re, os, tempfile
import yaml

ROOT = Path(__file__).resolve().parents[1]
RUNS = Path('/workspaces/.vlsi-scratch/runs')
START, END = '<!-- catalog:start -->', '<!-- catalog:end -->'
STAGES = 'lint simulation regression cdc rdc synthesis sta lec formal gls dft atpg low_power power physical_design'.split()

def catalog():
    rows = []
    for base, dirs, files in os.walk(ROOT):
        path = Path(base)
        dirs[:] = sorted(x for x in dirs if re.fullmatch('[A-Za-z0-9_]+',x)
                         and not (path/x).is_symlink() and not (path == ROOT and x == 'scripts'))
        if path.name != 'config' or 'design.yaml' not in files:
            continue
        design = path.parent
        if design == ROOT:
            continue
        rel = design.relative_to(ROOT).as_posix()
        config = path/'design.yaml'
        if config.is_symlink():
            continue
        cfg = yaml.safe_load(config.read_text())
        top = cfg['top']
        if not isinstance(top,str) or not re.fullmatch(r'[a-zA-Z_]\w*',top):
            raise ValueError(f'Invalid top: {rel}')
        kind = cfg.get('design_type')
        if kind not in ('sequential','combinational'):
            kind = 'other'
        lang = cfg.get('language')
        if lang not in ('Verilog','SystemVerilog'):
            lang = 'SystemVerilog' if (design/'rtl'/f'{top}.sv').is_file() else ('Verilog' if (design/'rtl'/f'{top}.v').is_file() else 'unspecified')
        count = sum(cfg.get('checks',{}).get(s) is True for s in STAGES)
        links = ' · '.join(f'[{label}](./{rel}/{p})' for label,p in
            [('RTL','rtl'),('TB','tb'),('Spec','docs/specification.md'),('Config','config/design.yaml')]
            if (design/p).exists())
        rows.append((rel,f'| [\x60{rel}\x60](./{rel}/) | \x60{top}\x60 | {lang} | {kind} | {count}/15 | {links} |'))
    return sorted(rows)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--local', action='store_true',help='Print latest completed summaries without editing README')
    args = parser.parse_args()
    rows = catalog()
    if args.local:
        for rel,_ in rows:
            files = sorted((RUNS/rel).glob('*/summary.json'),reverse=True)
            if not files:
                print(rel, '— no summary')
                continue
            data = json.loads(files[0].read_text())
            print(rel,files[0])
            for stage,result in data['results'].items():
                print('  ',stage,result['status'],result.get('message',''))
        return
    md = ROOT/'README.md'
    if md.is_symlink():
        raise ValueError('Refusing linked README')
    old = md.read_text()
    if old.count(START)!=1 or old.count(END)!=1 or old.index(START)>old.index(END):
        raise ValueError('Expected one ordered pair of catalog markers')
    body = [f'**{len(rows)} design folders** · Enabled counts are configuration, not pass rates.','',
        '| Design | Top module | Language | Type | Enabled | Open |',
        '|:--|:--|:--|:--|--:|:--|'] + [r for _,r in rows]
    new = old.split(START)[0]+START+'\n\n'+'\n'.join(body)+'\n\n'+END+old.split(END)[1]
    if old!=new:
        with tempfile.NamedTemporaryFile('w',dir=ROOT,delete=False) as f:
            f.write(new)
        os.chmod(f.name,md.stat().st_mode & 0o777)
        os.replace(f.name,md)
    print('Catalog:',len(rows),'designs')
if __name__ == '__main__':
    main()
