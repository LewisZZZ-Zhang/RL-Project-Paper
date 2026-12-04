"""Check plotted axis records, within-configuration KL limits and full SD envelopes, and immutable source hashes."""
import hashlib,json
from pathlib import Path
import numpy as np
from figure_scales import X_LIMITS,X_TICKS,Y_LIMITS,Y_TICKS,kl_scale
ROOT=Path(__file__).resolve().parents[1]
def verify_axes():
    paper=json.loads((ROOT/'evidence/shared_axis_panels.json').read_text())['panels']
    slides=json.loads((ROOT/'figures/slides/axis_records.json').read_text())
    assert len(paper)==98 and len(slides)==53,(len(paper),len(slides))
    for row in paper+slides:
        m=row['metric']
        limits,ticks=kl_scale(tuple(row['groups'])) if m=='approx_kl' else (Y_LIMITS[m],Y_TICKS[m])
        assert row['ylim']==list(limits) and row['yticks']==list(ticks),row
        assert row['yscale']=='linear'
        if row['time_axis']:
            assert row['xlim']==list(X_LIMITS[row['task']]) and row['xticks']==list(X_TICKS[row['task']]) and row['xscale']=='linear',row
    bounds={m:[float('inf'),float('-inf')] for m in ['return','approx_kl','clip_fraction']};hashes={}
    for p in sorted((ROOT/'data/curves').glob('*/data.json')):
        d=json.loads(p.read_text());hashes[str(p.relative_to(ROOT))]=hashlib.sha256(p.read_bytes()).hexdigest()
        assert d['endpoint']/1000<=X_LIMITS[d['id'].split('-')[1]][1]
        entries=[]
        for key,m,scale in [('training_return','return',1),('evaluation_return','return',1),('approx_kl','approx_kl',1),('clip_fraction','clip_fraction',100)]:
            entries.extend((m,(r['mean']-r['std'])*scale,(r['mean']+r['std'])*scale) for r in d['curves'][key])
        for step in {r['steps'] for r in d['evaluation']}:
            a=[r['heldout_return'] for r in d['evaluation'] if r['steps']==step]
            entries.append(('return',float(np.mean(a)-np.std(a,ddof=1)),float(np.mean(a)+np.std(a,ddof=1))))
        for metric,lo,hi in entries:
            limits=kl_scale((d['id'].split('-')[0],))[0] if metric=='approx_kl' else Y_LIMITS[metric]
            assert limits[0]<=lo<=hi<=limits[1],(p,metric,lo,hi)
            bounds[metric][0]=min(bounds[metric][0],lo);bounds[metric][1]=max(bounds[metric][1],hi)
    manifest=json.loads((ROOT/'evidence/import_manifest.json').read_text())
    for f in manifest['files']:
        assert hashlib.sha256((ROOT/f['destination']).read_bytes()).hexdigest()==f['sha256'],f['destination']
    assert len(list((ROOT/'evidence/original_individual').rglob('*.pdf')))==48
    result={'passed':True,'paper_axes_verified':len(paper),'slide_axes_verified':len(slides),'x_limits_thousands':X_LIMITS,'y_limits':Y_LIMITS,'full_mean_plus_minus_sd_bounds':bounds,'kl_scale_by_configuration':{g:kl_scale((g,))[0] for g in 'ZGFABCED'},'kl_full_sd_envelopes_visible':True,'all_imported_bytes_preserved':True,'curve_data_sha256':hashes}
    (ROOT/'evidence/shared_axes_verification.json').write_text(json.dumps(result,indent=2)+'\n')
    return result
if __name__=='__main__':
    r=verify_axes();print(json.dumps({k:v for k,v in r.items() if k!='curve_data_sha256'},indent=2))
