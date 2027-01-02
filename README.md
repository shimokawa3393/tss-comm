# tss-comm

Learning space communication by doing: receive weather-satellite signals, then work out what a distant probe should send home.
衛星の電波を自分で受けるところから始めて、遠くの探査機が「何を送るべきか」を調べる。

## Plan / 進め方

| Phase | Goal | 中身 | Status / 状態 |
|---|---|---|---|
| 3-1 | Receive satellite signals | 衛星の電波を受ける | In progress: pass prediction and decoding practice done, no reception of my own yet / 進行中。通過時刻の計算と、録音を写真に戻す練習は済。自分ではまだ受けていない |
| 3-2 | Decide what to send over a very slow link | 細い通信で何を送るかを決める | Not started / これから |
| 3-3 | Match link calculations with measurements | 計算と実測を突き合わせる | Not started / これから |

## 3-1: Pass prediction / 通過時刻の計算

`phase3-1/passes.py` lists when Meteor-M N2-4 passes over a place (default: Tokyo Station) during the next 7 days.
気象衛星 Meteor-M N2-4 が頭の上を通る時刻を、1週間分出す(初期設定は東京駅)。

```
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
mkdir -p data
curl -o data/meteor_m2-4.tle "https://celestrak.org/NORAD/elements/gp.php?CATNR=59051&FORMAT=TLE"
.venv/bin/python phase3-1/passes.py
```

Check: for the pass recorded in Greece on 2026-12-19 (see below), the computed peak is within about 2 s and 0.1° of the published values.
検算: 下のギリシャでの受信記録と比べて、一番高くなる時刻の差は約2秒、仰角の差は約0.1°。

## 3-1: Decoding practice / 録音を写真に戻す練習

![Mediterranean seen by Meteor-M N2-4](figures/3-1_m2-4_2026-12-19.png)

Decoded with SatDump 1.2.2 from data **received by someone else**, not by me: [Chrishack13/meteor-m2-4-coastal-lrpt-capture](https://github.com/Chrishack13/meteor-m2-4-coastal-lrpt-capture) (MIT License). South is up because the satellite was flying from south to north.
自分で受けた電波ではなく、上のリポジトリで公開されている受信データ(MIT License)を SatDump 1.2.2 で写真に戻したもの。衛星が南から北へ飛んでいたので、南が上になっている。

## Use of AI / AIの利用

Parts of this repository are written with AI assistance (Claude). Each use is recorded in [`AI_USAGE.md`](AI_USAGE.md).

## License

MIT
