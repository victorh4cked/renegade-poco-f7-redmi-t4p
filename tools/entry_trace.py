"""Offline current trace analysis. CSV header time_s,current_mA. No device access."""
import argparse
from bisect import bisect_left
import csv
import math
from statistics import median, mean

CHIP = 0.125
FIRST = '1111100110101'
BITS = FIRST + ''.join('1' if x == '0' else '0' for x in FIRST)
SIGNS = [1 if x == '1' else -1 for x in BITS]


def score(xs, ys):
    ax, ay = mean(xs), mean(ys)
    xx = sum((x-ax)**2 for x in xs)
    yy = sum((y-ay)**2 for y in ys)
    if not xx or not yy:
        return 0
    return sum((x-ax)*(y-ay) for x,y in zip(xs,ys)) / math.sqrt(xx*yy)


def detect(rows):
    if len(rows) < 130:
        return None
    times, values = zip(*rows)
    if not all(math.isfinite(x) for x in times+values) or any(
            x >= y for x,y in zip(times,times[1:])):
        raise ValueError('Need finite values and strictly increasing time_s')
    best = None
    # Scan at 10 ms steps. Require continuity even across chip boundaries.
    gaps = [0]
    for a,b in zip(times,times[1:]):
        gaps.append(gaps[-1] + (b-a > .02501))
    for k in range(math.floor((times[-1]-times[0]-3.22)*100)+1):
        start = times[0] + k/100
        right = min(len(times)-1, bisect_left(times,start+3.25))
        if gaps[right] != gaps[bisect_left(times,start)]:
            continue
        levels = []
        for i in range(26):
            lo = bisect_left(times, start+(i+.2)*CHIP)
            hi = bisect_left(times, start+(i+.8)*CHIP)
            if hi-lo < 3:
                break
            levels.append(median(values[lo:hi]))
        if len(levels) != 26:
            continue
        corr = score(levels,SIGNS)
        polarity = 1 if corr>0 else -1
        if abs(corr)<.90 or any(polarity*score(levels[i:i+13],SIGNS[i:i+13])<.85
                                for i in (0,13)):
            continue
        delta = median([x for x,s in zip(levels,SIGNS) if s==1]) - median(
            [x for x,s in zip(levels,SIGNS) if s==-1])
        if abs(delta)<10 or any(polarity*s*(x-y)<abs(delta)*.25
                                 for s,x,y in zip(SIGNS,levels,levels[13:])):
            continue
        if best is None or abs(corr)>abs(best[1]):
            best = (start,corr,delta)
    return best


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv')
    args = parser.parse_args()
    with open(args.csv, newline='', encoding='utf-8-sig') as f:
        match = detect([(float(r['time_s']),float(r['current_mA'])) for r in csv.DictReader(f)])
    if match:
        print('Candidate at %.3f s, correlation %.3f, contrast %.1f mA' % match)
        print('Not proof of execution or recovery.')
    else:
        print('Inconclusive. No complete candidate in this trace.')
