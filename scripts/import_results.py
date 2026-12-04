"""Import the pinned experiment evidence without following a moving Git branch."""
import argparse
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    """Copy exact Git blobs and record their source and content hash."""
    parser = argparse.ArgumentParser()
    parser.add_argument('--experiment-repo', type=Path, default=ROOT.parent / 'ppo-report-clean')
    args = parser.parse_args()
    source = json.loads((ROOT / 'EXPERIMENT_SOURCE.json').read_text())
    commit = source['commit']
    paths = subprocess.check_output(['git', 'ls-tree', '-r', '--name-only', commit], cwd=args.experiment_repo, text=True).splitlines()
    imported = []
    for path in paths:
        destination = None
        prefix = 'doc/final_report/evidence/eightclip/figures/'
        if path.startswith(prefix):
            tail = path[len(prefix):]
            if path.endswith(('.pdf', '.png')):
                destination = 'evidence/original_individual/' + tail
            else:
                destination = 'data/curves/' + tail
        elif path in ['doc/final_report/evidence/eightclip/final_groups.csv', 'doc/final_report/evidence/eightclip/final_per_seed.csv',
                      'doc/final_report/evidence/eightclip/campaign_audit.json', 'doc/final_report/evidence/eightclip/demo_selection.csv']:
            destination = 'data/' + Path(path).name
        elif path.startswith('doc/final_report/evidence/eightclip/audits/'):
            destination = 'data/audits/' + Path(path).name
        elif path.startswith('configs/formal_lowmid/'):
            destination = 'data/protocol_lowmid/' + Path(path).name
        elif path.startswith('configs/formal_midclip/'):
            destination = 'data/protocol_midclip/' + Path(path).name
        elif path.startswith('configs/formal_extreme/'):
            destination = 'data/protocol_extreme/' + Path(path).name
        elif path.startswith('configs/formal/'):
            destination = 'data/protocol/' + Path(path).name
        elif path in ['doc/RL_Fall_2026_Final_Project_Instructions.md', 'doc/FinalProject-20260103.md',
                      'doc/course_requirements/manifest.json', 'doc/course_requirements/FORMAL_INSTRUCTIONS.zh-CN.md',
                      'doc/course_requirements/CLASS_NOTES.zh-CN.md']:
            destination = 'data/course_requirements/' + Path(path).name
        if destination is None:
            continue
        content = subprocess.check_output(['git', 'show', f'{commit}:{path}'], cwd=args.experiment_repo)
        target = ROOT / destination
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
        imported.append(dict(source_path=path, destination=destination, sha256=hashlib.sha256(content).hexdigest()))
    assert len(list((ROOT / 'data/audits').glob('*.json'))) == 80
    assert len(list((ROOT / 'evidence/original_individual').rglob('*.pdf'))) == 48
    manifest = dict(repository=source['repository'], commit=commit, files=imported)
    (ROOT / 'evidence/import_manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
    source['artifacts_imported'] = True
    source['import_manifest'] = 'evidence/import_manifest.json'
    (ROOT / 'EXPERIMENT_SOURCE.json').write_text(json.dumps(source, indent=2) + '\n')
    print(f'Imported {len(imported)} files from {commit}.')


if __name__ == '__main__':
    main()
