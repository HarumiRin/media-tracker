# Media Tracker

A Python command-line tool for tracking manga reading progress from the terminal. Entries are automatically stored in a JSON file, allowing them to persist between executions.

## Key Features

* Add new manga entries.
* Remove entries.
* Edit existing manga entries.
* Update reading status.
* List saved entries.
* Automatically creates the storage file on first use.
* Stores data in JSON format.

## Built With

* Python

## Requirements

* Python 3.10 or newer

## Installation

Clone the repository:

```bash
git clone https://github.com/HarumiRin/media-tracker.git
cd media-tracker
```

Create and activate a virtual environment (recommended):

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux / macOS
python3 -m venv .venv
source .venv/bin/activate
```

No additional dependencies are required.

## Usage

Add a manga:

```bash
python media_tracker.py add "One Piece"
```

Remove a manga:

```bash
python media_tracker.py remove 2
```

Edit a manga:

```bash
python media_tracker.py edit 2
```

Update a manga's status:

```bash
python media_tracker.py status 2 reading
```

List all manga:

```bash
python media_tracker.py list
```

### Commands

| Command                    | Description                                                           |
| -------------------------- | --------------------------------------------------------------------- |
| `add "title"`              | Adds a new manga.                                                     |
| `remove <number>`          | Removes a manga by its number.                                        |
| `edit <number>`            | Updates the information of a manga.                                   |
| `status <number> <status>` | Changes the manga status (`plan_to_read`, `reading`, or `completed`). |
| `list`                     | Lists all saved manga.                                                |

## Storage

Manga entries are automatically stored in a `media_tracker.json` file created in the project directory when needed.

## Future Improvements

* Anime support.
* Better command-line interface with `argparse`.
* Web interface.

## License

This project is licensed under the MIT License.
