"""Basic additive (epsilon, delta) accounting for a proposed sequence of releases."""
from __future__ import annotations
import argparse
from decimal import Decimal, InvalidOperation, localcontext
import json
from pathlib import Path


def decimal(v, label):
    try: d=Decimal(str(v))
    except (InvalidOperation,ValueError): raise ValueError(f'invalid {label}') from None
    if not d.is_finite() or d < 0: raise ValueError(f'{label} must be finite and nonnegative')
    if len(d.as_tuple().digits) > 30 or not -30 <= d.as_tuple().exponent <= 30:
        raise ValueError(f'{label} exceeds supported decimal precision')
    return d


def audit(plan: dict) -> dict:
    with localcontext() as ctx:
        ctx.prec = 100
        return _audit(plan)


def _audit(plan: dict) -> dict:
    ecap=decimal(plan['epsilon_cap'],'epsilon_cap')
    dcap=decimal(plan['delta_cap'],'delta_cap')
    if dcap >= 1: raise ValueError('delta_cap must be less than 1')
    if not isinstance(plan['releases'],list) or len(plan['releases']) > 100000:
        raise ValueError('releases must be a list of at most 100000 entries')
    epsilon=Decimal(0); delta=Decimal(0); rows=[]; seen=set()
    for item in plan['releases']:
        name=item['name']
        if not isinstance(name,str) or not name or name in seen: raise ValueError('release names must be unique nonempty strings')
        seen.add(name)
        e=decimal(item['epsilon'],'epsilon'); d=decimal(item['delta'],'delta')
        if d >= 1: raise ValueError('release delta must be less than 1')
        n=item.get('count',1)
        if isinstance(n,bool) or not isinstance(n,int) or not 1 <= n <= 1000000: raise ValueError('count must be an integer from 1 to 1000000')
        epsilon += e*n; delta += d*n
        rows.append({'name':name,'count':n,'cumulative_epsilon':str(epsilon),'cumulative_delta':str(delta), 'within_cap':epsilon <= ecap and delta <= dcap})
    return {'epsilon_total':str(epsilon),'delta_total':str(delta), 'epsilon_cap':str(ecap),'delta_cap':str(dcap), 'within_cap':epsilon <= ecap and delta <= dcap, 'releases':rows}


def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('file',type=Path); a=p.parse_args()
    data=json.loads(a.file.read_text(encoding='utf-8'),parse_float=Decimal)
    print(json.dumps(audit(data),indent=2))

if __name__ == '__main__': main()
