[![make.fun competition](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![make.fun rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/ningchangrun-arch/makefun-wifi-router-20261217/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![make.fun reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/ningchangrun-arch/makefun-wifi-router-20261217/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

# Your Wi-Fi Router Finally Confesses

Everyone knows the moment: the film is finally paying off, the room goes
quiet, and the little blinking box chooses exactly then to die. This entry
imagines the router getting one sentence to explain itself — not a technical
fault, not overheating, but a long-held grudge from years of being yanked
out of the wall mid-sentence and thanked for it.

The program is intentionally tiny. It holds the confession as a single
string, validates that it really is one printable line well under the
280-character limit, writes it to the output file, and echoes it with a
character count so a human can verify the result at a glance. No network,
no dependencies, no randomness: the router says the same thing every time,
which is more than it ever did for your movie nights.

## Run

```bash
python3 main.py
```

That writes the line to `/output/entry.txt`. For a local check somewhere
writable, redirect it:

```bash
ENTRY_OUTPUT=/tmp/wifi-entry.txt python3 main.py
cat /tmp/wifi-entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
