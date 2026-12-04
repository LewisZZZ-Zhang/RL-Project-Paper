"""Shared linear axes for all final-report and presentation metric panels."""
X_LIMITS = (0., 800.)  # thousands of environment steps
X_TICKS = (0, 200, 400, 600, 800)
Y_LIMITS = {'return': (-1., 1.5), 'approx_kl': (-20., 60.), 'clip_fraction': (0., 100.), 'success': (0., 100.)}
Y_TICKS = {'return': (-1, -.5, 0, .5, 1, 1.5), 'approx_kl': (-20, 0, 20, 40, 60), 'clip_fraction': (0, 25, 50, 75, 100), 'success': (0, 20, 40, 60, 80, 100)}
AXIS_RECORDS = []

def apply_scale(ax, metric, *, time_axis=True, tag=None):
    """Apply identical linear units, bounds, and ticks; never extrapolate data."""
    if metric == 'reward': metric = 'return'
    ax.set_yscale('linear')
    ax.set_ylim(*Y_LIMITS[metric]); ax.set_yticks(Y_TICKS[metric])
    if time_axis:
        ax.set_xscale('linear'); ax.set_xlim(*X_LIMITS); ax.set_xticks(X_TICKS)
    if tag:
        AXIS_RECORDS.append({'panel':tag,'metric':metric,'xlim':list(ax.get_xlim()),'ylim':list(ax.get_ylim()),'xticks':list(map(float,ax.get_xticks())),'yticks':list(map(float,ax.get_yticks())),'xscale':ax.get_xscale(),'yscale':ax.get_yscale(),'time_axis':time_axis})
