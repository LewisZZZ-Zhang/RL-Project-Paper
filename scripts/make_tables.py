"""Generate paper tables directly from the pinned final per-seed and group metrics."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def write(name, text):
    """Write deterministic LaTeX, keeping derived values out of manual transcriptions."""
    headers = {
        'final_results.tex': ('llcc', r'Task & Clip (group) & Success (\%) & Episode return'),
        'initial_state_split.tex': ('lcc', r'Condition & Training pool (0--29) & Held out (30--49)'),
        'durations.tex': ('lcc', r'Condition & All-trial actions, mean $\pm$ SD & Timeout (\%), mean $\pm$ SD'),
        'seeds.tex': ('lrrrrr', 'Condition & 2201 & 2202 & 2203 & 2204 & 2205'),
    }
    spec, header = headers[name]
    columns = len(spec)
    body = r'\begin{longtable}{@{}' + spec + r'@{}}' + '\n'
    body += r'\caption{\reporttablecaption}\reporttablelabel\\' + '\n'
    body += r'\toprule' + '\n' + header + r'\\\midrule' + '\n'
    body += r'\endfirsthead' + '\n'
    body += rf'\multicolumn{{{columns}}}{{c}}{{\tablename\ \thetable\ (continued)}}\\' + '\n'
    body += r'\toprule' + '\n' + header + r'\\\midrule' + '\n'
    body += r'\endhead' + '\n'
    body += r'\midrule' + '\n'
    body += rf'\multicolumn{{{columns}}}{{r}}{{\footnotesize Continued on next page}}\\' + '\n'
    body += r'\endfoot' + '\n' + r'\bottomrule' + '\n' + r'\endlastfoot' + '\n'
    body += text + '\n' + r'\end{longtable}' + '\n'
    (ROOT / 'tables' / name).write_text(body)


def main():
    """Create final performance, initial-state split, duration, and seed-level tables."""
    groups = list(csv.DictReader((ROOT / 'data/final_groups.csv').open()))
    seeds = list(csv.DictReader((ROOT / 'data/final_per_seed.csv').open()))
    main_rows = []; split_rows = []; duration_rows = []; seed_rows = []
    for r in groups:
        name = r['condition']; task = name.split('-')[1].capitalize(); group = name[0]
        val = lambda k: float(r[k])
        main_rows.append(f"{task} & {val('clip'):g} ({group}) & ${val('success_rate_mean')*100:.1f} \\pm {val('success_rate_sample_std')*100:.1f}$ & ${val('mean_return_mean'):.3f} \\pm {val('mean_return_sample_std'):.3f}$ \\\\")
        split_rows.append(f"{task}, {val('clip'):g} ({group}) & ${val('train_success_rate_mean')*100:.1f} \\pm {val('train_success_rate_sample_std')*100:.1f}$ & ${val('heldout_success_rate_mean')*100:.1f} \\pm {val('heldout_success_rate_sample_std')*100:.1f}$ \\\\")
        duration_rows.append(f"{task}, {val('clip'):g} ({group}) & ${val('all_episode_steps_mean'):.1f} \\pm {val('all_episode_steps_sample_std'):.1f}$ & ${val('timeout_rate_mean')*100:.1f} \\pm {val('timeout_rate_sample_std')*100:.1f}$ \\\\")
        rows = sorted([x for x in seeds if x['condition'] == name], key=lambda x:int(x['seed']))
        seed_rows.append(f"{task}, {val('clip'):g} ({group})" + ' & ' + ' & '.join(x['successes'] for x in rows) + r' \\')
    write('final_results.tex', '\n'.join(main_rows))
    write('initial_state_split.tex', '\n'.join(split_rows))
    write('durations.tex', '\n'.join(duration_rows))
    write('seeds.tex', '\n'.join(seed_rows))
    print('Generated four tables from final_groups.csv and final_per_seed.csv.')


if __name__ == '__main__':
    main()
