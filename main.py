#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun entry.

Candidates considered:
  1. "SockCoin ($SOCK) is a deflationary coin where every wash removes
     one sock from circulation and nobody can find the matching pair."
  2. "NapCoin ($NAP) pays holders to do nothing, with rewards slashed
     for anyone caught being productive."
  3. "GroupChat ($GC) has 4,000 holders, nobody remembers joining, and
     the sell button has been muted since 2019."
  4. "FridgeLight ($FRIDGE) only pumps when nobody is watching, the
     first asset with verified off-chain inactivity."

Why the final won: the missing-sock premise is universal and lands on
first read, and "deflationary by design" gives it a straight-faced,
real-pitch claim that belongs entirely to the name. NapCoin's
do-nothing angle is well-worn, GroupChat needs a beat to parse, and
FridgeLight's joke is cleverer than it is quotable. The final name,
SingleSock, is the one people would still be saying tomorrow.
"""

import os

PITCH = (
    "SingleSock ($SOCK) is deflationary by design: every wash permanently "
    "removes one unit from circulation, and no holder has ever recovered "
    "the matching pair."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
