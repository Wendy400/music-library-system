# Song Class

## Description
A simple Python project that uses Object-Oriented Programming (OOP) to represent songs and keep track of song information.

## Features
- Stores a song's name, artist, and genre.
- Counts the total number of songs created.
- Tracks unique artists and genres.
- Counts songs by each artist and genre.

## Technologies
- Python 3
- Pytest

## Project Structure

```text
.
├── lib/
│   └── song.py
├── README.md
└── Pipfile
```

## Running the Project

Run Python:

```bash
python3
```

Import the Song class:

```python
from lib.song import Song

song = Song("Halo", "Beyonce", "Pop")

print(song.name)
print(Song.count)
```

## Running Tests

```bash
pipenv run pytest
```

