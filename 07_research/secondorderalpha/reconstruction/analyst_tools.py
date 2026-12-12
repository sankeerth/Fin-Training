"""Tiny deterministic tool contract for original integration development cases.

JSON request on stdin; JSON result on stdout. No prices, network or model access.
Not a broker or general options pricer. This specified expiry payoff omits early
exercise/assignment and is not a mark-to-market or forecast tool.
"""
import json
import sys
from input_contract import check,N


def call(request):
    check(request,dict(tool=str,arguments=dict(long_put=N,short_put=N,debit=N,multiplier=N,settlement=N)))
    if request['tool']!='cash_settled_put_spread_expiry':raise ValueError('Unknown tool')
    a=request['arguments']
    if not a['long_put']>a['short_put']>=0 or not 0<=a['debit']<=a['long_put']-a['short_put'] or a['multiplier']<=0 or a['settlement']<0:
        raise ValueError('Invalid spread contract')
    gross=max(a['long_put']-a['settlement'],0)-max(a['short_put']-a['settlement'],0)
    return dict(gross_points=gross,net_dollars=(gross-a['debit'])*a['multiplier'],max_loss_dollars=a['debit']*a['multiplier'],max_profit_dollars=(a['long_put']-a['short_put']-a['debit'])*a['multiplier'],scope='Supplied European cash-settled expiry payoff only; costs omitted')

if __name__=='__main__':
    from execute_baseline import strict
    try:print(json.dumps(dict(status='ok',result=call(strict(sys.stdin.read()))),allow_nan=False))
    except (ValueError,TypeError,KeyError) as exc:print(json.dumps(dict(status='error',error=str(exc))))
