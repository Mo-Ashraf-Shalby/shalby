# shalby

A fast, multi-threaded web directory fuzzer written in Python.

> **Legal notice:** Use this tool only on targets you own or have explicit written permission to test. Unauthorized scanning may be illegal. The author is not responsible for misuse.

## Features
* Multi-threaded scanning
* Built-in wordlist, or use your own with `-w`
* Color-coded HTTP status codes
* Custom delay between requests
* Custom User-Agent

## Installation

Using `pipx` (recommended on Kali):
sudo apt install pipx
pipx ensurepath
pipx install git+https://github.com/Mo-Ashraf-Shalby/shalby.git

Or with `pip` inside a virtual environment:
python3 -m venv venv
source venv/bin/activate
pip install git+https://github.com/Mo-Ashraf-Shalby/shalby.git

## Usage
shalby -u http://target.com
shalby -u http://target.com -w /usr/share/wordlists/dirb/common.txt -t 20 --delay 0.5 --user-agent "Mozilla/5.0"

## Options

| Option | Description | Default |
| :--- | :--- | :--- |
| `-u`, `--url` | Target URL | (required) |
| `-w`, `--wordlist` | Path to wordlist file | built-in |
| `-t`, `--threads` | Number of threads | `10` |
| `--delay` | Delay in seconds between requests | `0` |
| `--user-agent` | Custom User-Agent | `Mozilla/5.0` |

## Status colors

| Color | Meaning |
| :--- | :--- |
| Green | `200` (found) |
| Yellow | `301`, `302` (redirect) |
| Blue | `401`, `403` |
| Red | `404` |
