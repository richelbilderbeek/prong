# Prong

Prong is a cooperative Pong game for two teams of one or two players.
It is one of [Richèl Bilderbeek's games](https://richelbilderbeek.github.io/games).

![Prong, version 1.3](screenshots/prong_1_3.png)

- [Play it in your browser](play.md)
  or at [itch.io](https://richelbilderbeek.itch.io/prong)
- [Download the Windows version](https://richelbilderbeek.github.io/prong/prong_windows.zip): unzip it and run `prong.exe`
- [Download the Debian package](https://richelbilderbeek.github.io/prong/prong.deb), for Debian 13 and Ubuntu 24.04 or newer:
  see [how to install it](#install-on-debian-and-ubuntu)

Prong is written in Processing.

## How to play

The goal is to never let the ball pass the paddle of your team,
and to get the ball past the paddle of the other team.

Team|Player|Left|Right
----|------|----|-----
Red (top)|1|`A`|`S`
Red (top)|3|`'`|`\`
Blue (bottom)|2|`H`|`J`
Blue (bottom)|4|Left arrow key|Right arrow key

Holding a key changes the speed of the paddle.
When teammates hold the same direction, their paddle speeds up faster.

## Install on Debian and Ubuntu

Download and install the package:

```bash
wget https://richelbilderbeek.github.io/prong/prong.deb
sudo apt install ./prong.deb
```

Then start Prong from the menu, or run `prong`.
Press Escape to quit.
To remove it again, run `sudo apt remove prong`.
