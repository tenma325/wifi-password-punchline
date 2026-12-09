# Wi-Fi Password Punchline Sprint

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/tenma325/wifi-password-punchline/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/tenma325/wifi-password-punchline/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)

This repository holds my entry for the make.fun bounty [Wi-Fi Password Punchline Sprint](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078).

A one-line joke about a Wi-Fi password that is literally the word 'incorrect', so the router's own error message tricks every guest into apologising for a mistake they never made.

**Entry:** I set our Wi-Fi password to 'incorrect' so the router does my parenting: every guest types it, gets told 'your password is incorrect,' and apologises to the router instead of asking me.

## Running it

```bash
python3 main.py
```

Running the program writes the entry, followed by a newline, to `/output/entry.txt` and prints the same line to standard output. Before writing, it checks the password trap is armed, that the router's rejection is quoted verbatim, and that the guest's apology closes the line.

## License

MIT — see `LICENSE`.
