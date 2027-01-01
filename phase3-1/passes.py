"""Meteor-M N2-4 が頭の上を通る時刻を、1週間分計算する。

使い方:  .venv/bin/python phase3-1/passes.py
軌道データ(TLE)は data/meteor_m2-4.tle。1〜2週間たったら取り直す:
  mkdir -p data
  curl -o data/meteor_m2-4.tle "https://celestrak.org/NORAD/elements/gp.php?CATNR=59051&FORMAT=TLE"
"""
from datetime import datetime, timedelta, timezone
from pathlib import Path
from skyfield.api import EarthSatellite, load, wgs84

PLACE = ("東京駅", 35.681, 139.767)   # 名前、北緯、東経
DAYS = 7
MIN_PEAK = 30                         # 一番高いときの仰角がこれ以上の通過だけ出す(度)

JST = timezone(timedelta(hours=9))
TLE = Path(__file__).parent.parent / "data" / "meteor_m2-4.tle"
DIRS = "北 北東 東 南東 南 南西 西 北西".split()
ts = load.timescale(builtin=True)


def load_satellite():
    name, line1, line2 = TLE.read_text().strip().splitlines()
    return EarthSatellite(line1, line2, name.strip(), ts)


def find_passes(sat, lat, lon, start, days, horizon=10):
    """仰角が horizon 度を超えている間を1回の通過として、始まり・一番高い時・終わりを返す"""
    place = wgs84.latlon(lat, lon)
    times, events = sat.find_events(place, ts.from_datetime(start),
                                    ts.from_datetime(start + timedelta(days=days)), horizon)
    passes, now = [], {}
    for t, e in zip(times, events):       # e: 0=上がってくる 1=一番高い 2=沈む
        alt, az, dist = (sat - place).at(t).altaz()
        if e == 0:
            now = {}
        now[e] = (t.utc_datetime(), alt.degrees, az.degrees, dist.km)
        if e == 2 and {0, 1} <= now.keys():
            passes.append(now)
    return passes


def direction(az):
    return DIRS[round(az / 45) % 8]


if __name__ == "__main__":
    sat = load_satellite()
    name, lat, lon = PLACE
    print(f"{sat.name} / {name} / 軌道データ {sat.epoch.utc_datetime():%Y-%m-%d}")
    for p in find_passes(sat, lat, lon, datetime.now(timezone.utc), DAYS):
        (t0, _, az0, _), (t1, peak, _, km), (t2, _, az2, _) = p[0], p[1], p[2]
        if peak >= MIN_PEAK:
            a, b, c = (t.astimezone(JST) for t in (t0, t1, t2))
            print(f"{a:%m/%d(%a) %H:%M}〜{c:%H:%M}  一番高い時 {b:%H:%M} {peak:3.0f}°  "
                  f"{direction(az0)}→{direction(az2)}  {km:5.0f}km")
