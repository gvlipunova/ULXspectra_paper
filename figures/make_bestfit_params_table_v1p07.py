#!/usr/bin/env python3
"""Rows of tab:bestfit_params (sections_v2/10_results.tex) from the v1p07 round (decision 93, 2026-12-16).

Read-only inputs (absolute paths; nothing is written outside this repository):
  P07* final table        ULXspectra-p07s/docs/v1p07/results.md (ULXspectra origin/p07-star 6f4309c (= local 7553b9d), branch p07-star; decisions 69-81 applied)
  best points (dec. 67)  ULXspectra-p07s/docs/v1p07/best_eval/<run>.json
  capped runs (dec. 79)  ULXspectra-p07s/docs/v1p07/capped_half_burn_79a1.json (verdicts; 95% ranges)
  posteriors             <results>/mcmc_<run>/posterior_summary.txt (as-run burn, 68%), chain.npy or posterior.npz
                         (half-chain burn 7500, every 10th step, all walkers: same draw as capped_half_burn_79a1.json,
                         whose 95% ranges this script reproduces exactly; here 16/50/84%)

Row best = lowest best_eval among the six presets of a row; 2nd best = next lowest.
chi2 is best_eval (decision 67), sigma = 0.08 dex; n from posterior_summary (n = chi2 * 0.08^2 / rms^2).
NS: r_in_factor is fixed at 4.5, so log(r_m/r_g) = log x_w,in + log 4.5 (checked per run in its log).

Usage: python3 figures/make_bestfit_params_table_v1p07.py > /tmp/rows.tex   (also writes figures/v1p07_rows.json)
"""
import json, math, os, re, sys
import numpy as np

P07 = '/aux/muses01b/glipunova/rabota/ULX_spectra/mcmcfit/ULXspectra-p07s/docs/v1p07'
RES = {'v1p07': '/aux/muses01b/glipunova/rabota/ULX_spectra/mcmcfit/ULXspectra-v1p07/results',
       'c44': '/aux/muses01b/glipunova/rabota/ULX_spectra/mcmcfit/ULXspectra-c43b/results'}
HERE = os.path.dirname(os.path.abspath(__file__))
SIG = 0.08
# Row order: tab:sources (sections/09_fitting.tex), NGC247SS twice
ORDER = [('HolmII', '10'), ('HolmIX', '10'), ('M101ULS', '10'), ('M51ULS', '10'), ('M81ULS', '10'),
         ('NGC1313B', '10'), ('NGC1313H', '10'), ('NGC247S', '10'), ('NGC247SS', '10'), ('NGC247SS', '1p7'),
         ('NGC300', '10'), ('NGC5408', '10'), ('NGC55', '10'), ('NGC6946', '10'), ('NGC7793', '10')]
LABEL = {'NGC247SS': {'10': 'NGC247SS (0.3--10)', '1p7': 'NGC247SS (0.3--1.7)'}}


def table_rows():
    out = []
    for l in open(P07 + '/results.md'):
        if not l.startswith('| ') or l.startswith('| run'):
            continue
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        run = c[0]
        src, pre, tag = run.split('.', 2)
        out.append(dict(run=run, src=src, pre=pre, tag=tag, band='1p7' if '1p7' in tag else '10',
                        chi2=float(c[3].strip('*')), steps=c[2], status=c[7]))
    return out


def run_dir(run):
    tag = run.split('.', 2)[2]
    d = RES['v1p07' if tag.startswith('v1p07') else 'c44'] + '/mcmc_' + run
    assert os.path.isdir(d), d
    return d


def post_summary(d):
    s, fq, sec = {}, {}, None
    for l in open(d + '/posterior_summary.txt'):
        if l.startswith('# Fit quality'):
            sec = 'q'
        elif l.startswith('# Posterior summary for sampled'):
            sec = 's'
        elif l.startswith('# Posterior summary for physical'):
            sec = 'p'
        elif l.strip() and not l.startswith('#'):
            w = l.split()
            if sec == 'q':
                fq[w[0]] = float(w[1])
            elif sec == 's':
                med, lo, hi = map(float, w[1:4])
                s[w[0]] = (med, med - lo, med + hi)   # median, 16%, 84%
    return s, fq


def half_burn(d, burn=7500):
    names = [l.strip() for l in open(d + '/free_params.txt') if l.strip()] if os.path.exists(d + '/free_params.txt') else None
    if os.path.exists(d + '/chain.npy'):
        c = np.load(d + '/chain.npy', mmap_mode='r')
        x = np.asarray(c[burn::10])
    else:   # archived run: all walkers every 10th step, with the step numbers in trace_steps
        z = np.load(d + '/posterior.npz')
        c, st = z['trace_chain'], z['trace_steps']
        x = c[st >= burn]
    x = x.reshape(-1, c.shape[-1])
    q = np.percentile(x, [16, 50, 84], axis=0)
    return names, {i: (q[1, i], q[0, i], q[2, i]) for i in range(x.shape[1])}


def ns_rin_factor(run):
    log = run_dir(run) + '.log'
    v = re.findall(r'r_in_factor\s*=\s*([0-9.]+)', open(log, errors='replace').read())
    return float(v[0]) if v else None


def g3(x):
    return ('%#.3g' % x).rstrip('.')


def fmt(m, lo, hi, nd):
    f = '{:.%df}' % nd
    return '$' + f.format(m) + '^{+' + f.format(hi - m) + '}_{-' + f.format(m - lo) + '}$'


def main():
    T = table_rows()
    cap = json.load(open(P07 + '/capped_half_burn_79a1.json'))
    rows, lines = [], []
    for src, band in ORDER:
        g = sorted([r for r in T if r['src'] == src and r['band'] == band], key=lambda r: r['chi2'])
        assert len(g) == 6, (src, band, len(g))
        b, s2 = g[0], g[1]
        d = run_dir(b['run'])
        ps, fq = post_summary(d)
        n = round(fq['chi2'] * SIG ** 2 / fq['rms_log_dev'] ** 2)
        be = json.load(open(P07 + '/best_eval/' + b['run'] + '.json'))
        assert abs(be['best_eval'] - b['chi2']) < 0.01 * max(1, b['chi2']), b['run']
        rng, asrun, verdict = ps, None, None
        if b['run'] in cap:
            names, q = half_burn(d)
            names = names or list(ps.keys())
            rng = {names[i]: q[i] for i in q}
            asrun = ps
            verdict = cap[b['run']].get('verdict')
        ns = b['pre'].startswith('NS')
        rinf = ns_rin_factor(b['run']) if ns else None
        if ns:
            assert rinf == 4.5, (b['run'], rinf)
        caveat = 'μ < 0.14' in b['status'] or 'μ < 0.14' in s2['status']
        rec = dict(src=src, band=band, run=b['run'], preset=b['pre'], chi2=be['best_eval'], n=n,
                   chi2_source=be['best_eval_source'], rms=SIG * math.sqrt(be['best_eval'] / n),
                   second=(s2['pre'], s2['chi2'], s2['run']), verdict=verdict, status=b['status'],
                   ranges={k: list(v) for k, v in rng.items()},
                   asrun={k: list(v) for k, v in asrun.items()} if asrun else None,
                   best_params=be['best_eval_params'], mu_caveat_second='μ < 0.14' in s2['status'],
                   mu_caveat_best='μ < 0.14' in b['status'])
        rows.append(rec)
        name = LABEL.get(src, {}).get(band, src)
        bp = be['best_eval_params']
        edge = ('omega_frac' in bp and abs(bp['incl_deg'] - math.degrees(math.acos(bp['omega_frac']))) < 4.0)
        rec['funnel_edge_deg'] = (bp['incl_deg'] - math.degrees(math.acos(bp['omega_frac']))) if 'omega_frac' in bp else None
        lines.append(render(name, b, rec, rng, ns, rinf, edge, s2, main=True))
        if asrun:
            lines.append(render('', b, rec, asrun, ns, rinf, False, s2, main=False))
    json.dump(rows, open(HERE + '/v1p07_rows.json', 'w'), indent=1, ensure_ascii=False)
    print('\n'.join(lines))


def render(name, b, rec, R, ns, rinf, edge, s2, main):
    if True:
        logm = fmt(*R['log_m_bh'], 2) if 'log_m_bh' in R else '$1.4$'
        mdot = fmt(*R['log_mdot0'], 2)
        inc = fmt(*R['incl_deg'], 0) + ('$^\\S$' if edge else '')
        epsw = fmt(*R['eps_w'], 2) if 'eps_w' in R else '--'
        if ns:
            lx = R['log_wind_inner_launch_x']
            sh = math.log10(rinf)
            rin = fmt(lx[0] + sh, lx[1] + sh, lx[2] + sh, 2) + '${}^\\dagger$'
            other = '$\\log\\eta_{\\rm magn}{=}' + fmt(*R['log_magn_eta'], 2)[1:]
        else:
            rin = fmt(*R['r_in_factor'], 1)
            other = '--'
            if 'beta_w' in R:
                other = '$\\beta_{\\rm w}{=}' + fmt(*R['beta_w'], 2)[1:] + ', $\\Omega_{\\rm w}/4\\pi{=}' + fmt(*R['omega_frac'], 2)[1:]
        verdict = rec['verdict']
        mark = {'capped, stationary': '$^{\\rm c}$', 'capped, non-stationary': '$^{\\rm u}$',
                'converged': '$^{\\rm h}$'}.get(verdict, '')
        sec = '%s (%s)' % (s2['pre'], g3(s2['chi2'])) + ('$^\\mu$' if rec['mu_caveat_second'] else '')
        if not main:
            return ' & '.join(['', '\\quad as run', '', '', logm, mdot, inc, epsw, rin, other, '']) + ' \\\\'
        return ' & '.join([name, b['pre'] + mark, '%s/%d' % (g3(rec['chi2']), rec['n']), '%.3f' % rec['rms'],
                           logm, mdot, inc, epsw, rin, other, sec]) + ' \\\\'


if __name__ == '__main__':
    main()
