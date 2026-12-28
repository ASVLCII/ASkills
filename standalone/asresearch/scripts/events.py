"""Count confirmed events using inclusive dates in the same timezone."""
from datetime import date
import json,sys
def count(start,end,events):
    lo,hi = map(date.fromisoformat,(start,end))
    if lo>hi:
        raise ValueError('Reversed interval')
    dates = {}
    for event in events:
        key = event['id'].strip()
        if not key:
            raise ValueError('Missing canonical event ID')
        values = dates.setdefault(key,set())
        if event.get('event_date'):
            values.add(date.fromisoformat(event['event_date']))
    return dict(confirmed=sum(len(v)==1 and lo<=min(v)<=hi for v in dates.values()),
                unresolved=sorted(k for k,v in dates.items() if len(v)!=1))
if __name__=='__main__':
    print(json.dumps(count(*sys.argv[1:],json.load(sys.stdin))))
