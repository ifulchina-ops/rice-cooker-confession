# THE CRUST CONFESSION

[![Competition](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![Rank](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/ifulchina-ops/rice-cooker-confession/rank.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![Reward](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/ifulchina-ops/rice-cooker-confession/reward.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)

An entry for the make.fun bounty
[What Your Rice Cooker Has Been Waiting to Say](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143):
one line, in the voice of the appliance that has watched the kitchen
for nine years and finally gets to speak.

## The line

> You scrape my crust into the trash, then praise the air fryer for being crispy. I've been crispy at the bottom for nine years.

126 characters. The grievance is specific — the crust scraped off
night after night while the air fryer takes the credit for the very
thing the cooker has done at the bottom of the pot for nine years.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` checks the line against the bounty gate (UTF-8 text,
1–140 characters, not only white space, a single line) and writes it
to `/output/entry.txt`. The output is deterministic: every run writes
the same line.

Verified locally: two consecutive runs produce byte-identical output
(126-character line, 127 bytes with the trailing newline).

## License

0BSD — see [LICENSE](LICENSE).
