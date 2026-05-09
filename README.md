# VisiDiff

VisiDiff is a command-line utility designed for visually comparing two plain text files line by line. It provides an enhanced, human-readable output by displaying the content of both files side-by-side directly in the terminal, intelligently highlighting differences (additions, deletions, and modifications) using distinct colors. This tool aims to offer a more intuitive and aesthetically pleasing alternative to standard command-line `diff` tools, particularly for quick inspections of configuration files, simple code snippets, log files, or any text-based documents where spotting discrepancies at a glance is crucial. It leverages common Python libraries like `difflib` for robust comparison logic and `rich` (or `colorama`) for beautiful and consistent terminal output, making it easy to integrate into a developer's or system administrator's workflow for rapid change identification and auditing.

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Modules](#modules)
- [Future Work](#future-work)
- [License](#license)

## Installation

```bash
git clone <repo-url>
cd visidiff
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Run the main entry point to start VisiDiff.

## Project Structure

```
├── cli.py
├── comparator.py
├── renderer.py
├── utils.py
├── config.py
├── preprocessor.py
├── input_handler.py
├── filter.py
├── requirements.txt
└── README.md
```

## Modules

- **cli**: Core module for cli functionality.
- **core**: Core module for core functionality.
- **display**: Core module for display functionality.
- **utils**: Core module for utils functionality.

## Future Work

- [ ] Add comprehensive test suite
- [ ] Implement CI/CD pipeline
- [ ] Add Docker support
- [ ] Improve error handling and edge cases
- [ ] Add configuration documentation
- [ ] Performance optimization

## License

This project is licensed under the MIT License.
