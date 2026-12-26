# Black Hat Python — working environment

A single dedicated venv for working through *Black Hat Python* (2nd ed).

## First-time setup (run once, in this folder)
```bash
cd ~/Code/black-hat-python
pyenv local 3.12.13          # pins this folder to Python 3.12 (writes .python-version)
python -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install requests lxml beautifulsoup4 paramiko scapy pycryptodome github3.py
```

## Every session
```bash
source ~/Code/black-hat-python/venv/bin/activate   # prompt shows (venv)
# ...work...
deactivate
```

## Why Python 3.12 (not 3.15)
Brand-new Python releases often lack prebuilt wheels for scapy/lxml, turning
`pip install` into slow source compiles. 3.12.13 (already on your Mac via pyenv)
has wheels and just works.

## Installed libraries
requests · lxml · beautifulsoup4 · paramiko · scapy · pycryptodome · github3.py
Add more as chapters need them: `pip install <pkg>` while the venv is active.

## Per-chapter notes (macOS)
- Networking (socket), SSH (paramiko): run fine on macOS.
- Web (requests, lxml, beautifulsoup4): fine.
- GitHub trojan (github3.py, pycryptodome): fine.
- Scapy (sniffer, ARP poisoning): needs `sudo`; if libpcap errors → `brew install libpcap`.
- WINDOWS-ONLY chapters (won't execute on macOS — read-only):
  keylogger, screenshotter, and anything importing `ctypes.windll` / `pywin32` /
  `win32api`. Use a Windows VM to actually run those.
