# Trepos

Trepos is a Python CLI tool for discovering trending GitHub repositories. It provides both a command-line interface for listing trending repos and an interactive REPL for exploring features.

---

## Features

- Fetches trending repositories from GitHub
- Filter by number of results and time window (days)
- Interactive REPL for command exploration
- Simple, modern Python codebase

---

## Installation

### Prerequisites

- Python **3.14** or newer
- [pip](https://pip.pypa.io/en/stable/)
- [uv](https://github.com/astral-sh/uv) (optional, for faster installs)

### Steps

1. **Clone the repository:**

   ```sh
   git clone https://github.com/yourusername/trepos.git
   cd trepos
   ```

2. **Install dependencies:**
   ```sh
   pip install .
   ```
   Or, for development:
   ```sh
   pip install -e .
   ```

---

## Usage

### List Trending Repositories

```sh
trepos list --limit 5 --days 3
```

- `--limit`: Number of repositories to show (default: 10)
- `--days`: Look back this many days for trending repos (default: 7)

#### Example Output

```
Listing 5 repos from the last 3 days.
repo1
Awesome project description
⭐️ 1234
Python

repo2
Another cool repo
⭐️ 987
JavaScript
...
```

### Start the Interactive REPL

```sh
trepos
```

- Use tab-completion and command history.
- All CLI commands are available in the REPL.

#### Example REPL Session

```
$ trepos repl
trepos> list --limit 3
Listing 3 repos from the last 7 days.
repo1
Description...
⭐️ 1000
Python

...
trepos>
```

---

## Caveats & Notes

- **Exiting the REPL:** For now, the only way to exit the REPL is by pressing `Ctrl+D`. Typing `exit` or `quit` will not work.
- **GitHub API Rate Limits:** Unauthenticated requests may be rate-limited by GitHub.
- **Python Version:** Requires Python 3.14+.
- **Platform:** Should work on macOS, Linux, and Windows.

---

## Contributing

Contributions are welcome! Please open issues or submit pull requests for improvements or bug fixes.

---

## License

MIT License.

---

If you have questions or suggestions, please open an issue.
