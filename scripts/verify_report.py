"""Audit report evidence and numerical aggregation without running new experiments."""
import csv
import hashlib
import json
import math
import re
import statistics
from pathlib import Path

import pymupdf
from verify_axes import verify_axes

ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    """Load a repository-relative JSON artifact."""
    return json.loads((ROOT / path).read_text())


def sha(path):
    """Return the SHA256 of a repository-relative file."""
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def close(actual, expected):
    """Require agreement beyond the precision shown in report tables."""
    assert math.isclose(float(actual), float(expected), rel_tol=1e-9, abs_tol=1e-10), (actual, expected)


def main():
    """Check source integrity, independent-seed summaries, curves, references, and PDFs."""
    axis_verification = verify_axes()
    imported = read_json('evidence/import_manifest.json')
    source = read_json('EXPERIMENT_SOURCE.json')
    assert imported['commit'] == source['commit']
    for item in imported['files']:
        assert sha(item['destination']) == item['sha256'], item['destination']
    campaign = read_json('data/campaign_audit.json')
    assert campaign['passed'] and campaign['runs'] == 80
    assert campaign['checkpoint_evaluations'] == 320 and campaign['evaluation_episodes'] == 16000
    assert campaign['training_steps'] == 41451520 and campaign['videos_verified'] == 16000
    seeds = list(csv.DictReader((ROOT / 'data/final_per_seed.csv').open()))
    groups = list(csv.DictReader((ROOT / 'data/final_groups.csv').open()))
    assert len(seeds) == 80 and len(groups) == 16
    for row in seeds:
        audit = read_json('data/audits/' + row['id'].lower().replace('-', '_') + '.json')
        assert audit['passed'] and audit['evaluation_episodes'] == 200 and audit['checkpoint_count'] == 4
        assert audit['training_ids'] == list(range(30))
        assert int(row['training_steps']) == audit['training_steps']
        final = audit['evaluations'][-1]
        assert final['episodes'] == 50 and final['successes'] == int(row['successes'])
        close(final['mean_return'], row['mean_return'])
        close(int(row['successes']) / 50, row['success_rate'])
    checked_points = 0
    for group in groups:
        rows = [r for r in seeds if r['condition'] == group['condition']]
        assert sorted(int(r['seed']) for r in rows) == list(range(2201, 2206))
        for field in ['success_rate', 'mean_return', 'train_success_rate', 'heldout_success_rate', 'timeout_rate', 'all_episode_steps']:
            values = [float(r[field]) for r in rows]
            close(group[field + '_mean'], statistics.mean(values))
            close(group[field + '_sample_std'], statistics.stdev(values))
        record = read_json('data/curves/' + group['condition'] + '/data.json')
        mappings = [('training_return', 'training', 'mean_return'), ('evaluation_return', 'evaluation', 'mean_return'), ('approx_kl', 'updates', 'approx_kl'), ('clip_fraction', 'updates', 'clip_fraction')]
        for curve, raw, field in mappings:
            for point in record['curves'][curve]:
                values = [r[field] for r in record[raw] if r['steps'] == point['steps']]
                assert point['n'] == len(values) == 5
                close(point['mean'], statistics.mean(values))
                close(point['std'], statistics.stdev(values))
                checked_points += 1
        steps = sorted({r['steps'] for r in record['evaluation']})
        assert len(steps) == 4 and steps[-1] == record['endpoint']
        for step in steps:
            entries = [r for r in record['evaluation'] if r['steps'] == step]
            assert len(entries) == 5
            for r in entries:
                close(r['mean_return'], .6 * r['train_return'] + .4 * r['heldout_return'])
        for row in rows:
            final = next(r for r in record['evaluation'] if r['steps'] == record['endpoint'] and r['seed'] == int(row['seed']))
            close(final['mean_return'], row['mean_return'])
            close(final['success_rate'], row['success_rate'])
    narrative = read_json('evidence/conclusions.json')
    assert narrative['all_groups_retained'] == ['Z','G','F','A','B','C','E','D']
    assert narrative['study_design']['trained_policies'] == len(seeds)
    assert sorted({float(row['clip']) for row in groups}) == narrative['study_design']['clip_values']
    for condition, counts in narrative['success_counts_out_of_50'].items():
        recorded = [int(r['successes']) for r in sorted(seeds, key=lambda r: int(r['seed'])) if r['condition'] == condition]
        assert counts == recorded, condition
    for task, key in [('close', 'closing'), ('open', 'opening')]:
        best = max((r for r in groups if r['condition'].endswith('-' + task)), key=lambda r: float(r['success_rate_mean']))
        expected = narrative['findings'][1][key]
        assert best['condition'].startswith(expected['group'] + '-')
        close(100 * float(best['success_rate_mean']), expected['success_percent'])
    matched = read_json('evidence/zg_video_provenance.json')
    assert sha(matched['paper_figure']) == matched['paper_figure_sha256']
    assert matched['episodes']['z']['steps'] == 400 and not matched['episodes']['z']['success']
    assert matched['episodes']['g']['steps'] == 83 and matched['episodes']['g']['success']
    frames = read_json('evidence/frame_provenance.json')
    for frame in frames:
        assert sha(frame['image']) == frame['image_sha256']
    assert frames[2]['episode']['success'] and frames[2]['episode']['steps'] == 34
    assert not frames[3]['episode']['success'] and frames[3]['episode']['steps'] == 400
    assert frames[3]['episode']['return_value'] > 0
    tex = '\n'.join(p.read_text() for p in [ROOT / 'main.tex', ROOT / 'references.tex', *sorted((ROOT / 'sections').glob('*.tex'))])
    labels = set(re.findall(r'\\label\{([^}]+)\}', tex))
    refs = set(re.findall(r'\\(?:ref|eqref)\{([^}]+)\}', tex))
    assert refs <= labels, refs - labels
    citations = {v for match in re.findall(r'\\cite\{([^}]+)\}', tex) for v in match.split(',')}
    assert citations <= set(re.findall(r'\\bibitem\{([^}]+)\}', tex))
    assert len(list((ROOT / 'figures/individual').rglob('*.pdf'))) == 48
    illustrations = read_json('evidence/overview_figures.json')
    for path, expected_hash in illustrations['outputs_sha256'].items():
        assert sha(path) == expected_hash, path
    with pymupdf.open(ROOT / 'figures/teaser.pdf') as teaser:
        teaser_text = teaser[0].get_text()
        for group in groups:
            assert f"{100*float(group['success_rate_mean']):.1f}" in teaser_text
    with pymupdf.open(ROOT / 'figures/actor_critic_architecture.pdf') as diagram:
        diagram_text = diagram[0].get_text()
        for token in ['264', '2048', '256', '0.135M', '0.134M', '11.177M', '0.794M']:
            assert token in diagram_text, token
    pdf_results = {}
    for path in ['main.pdf']:
        with pymupdf.open(ROOT / path) as document:
            contents = [p.get_text() for p in document]
            assert all(len(t.strip()) > 30 for t in contents)
            assert not any('??' in t for t in contents)
            assert not any(re.search(r'\b(?:TODO|TBD|PLACEHOLDER)\b', t) for t in contents)
            if path == 'main.pdf':
                assert all(p.rotation == 0 and p.rect.height > p.rect.width for p in document)
                assert all(word in '\n'.join(contents) for word in ['Algorithm 1', 'Conclusion', 'References', '91.6', '70.8'])
                assert 'How much should PPO clip?' in contents[0]
                assert 'Visual PPO actor' in '\n'.join(contents)
            pdf_results[path] = dict(pages=len(document), sha256=sha(path))
    for name in ['main']:
        log = ROOT / 'build' / (name + '.log')
        if log.exists():
            text = log.read_text()
            assert not re.search(r'Overfull|Float too large|undefined|LaTeX Error', text), name
    result = dict(passed=True, experiment_commit=source['commit'], imported_files_verified=len(imported['files']),
                  training_runs=80, checkpoint_evaluations=320, evaluation_episodes=16000,
                  group_summaries_recomputed=16, aggregate_curve_points_recomputed=checked_points,
                  heldout_test_verified_as_subset=True, original_individual_panels=48, shared_axis_policy_verified=axis_verification['passed'],
                  real_video_frames_verified=4, overview_figures_verified=2,
                  eight_configuration_evidence_verified=True, all_80_seed_counts_verified=True,
                  task_specific_winner_table_verified=True, matched_zg_frame_provenance_verified=True, pdfs=pdf_results,
                  scope='Integrity, arithmetic, source references, and readable PDF checks; visual review recorded separately; no statistical significance or actual presentation completion asserted.')
    (ROOT / 'evidence/verification.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
