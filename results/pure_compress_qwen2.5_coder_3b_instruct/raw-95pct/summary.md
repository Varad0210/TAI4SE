# raw-95pct: no compression, files in random order until 95 % of the window

| seed | n | hit@1 | submitted | errors | gold file read (complete / partial) | hit@1 when gold read | hit@1 when not read | median share of repo read | median files read | median prompt tokens |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 50 | 14 | 50 | 0 | 0 / 0 | 0/0 | 14/50 | 2.69% | 16 | 31129 |
| 1 | 50 | 12 | 50 | 0 | 2 / 0 | 2/2 | 10/48 | 2.61% | 13 | 31129 |
| 2 | 50 | 17 | 50 | 0 | 3 / 0 | 2/3 | 15/47 | 2.66% | 14 | 31129 |

hit@1 mean over 3 seeds: 14.3 (sd 2.5)
