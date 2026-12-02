# Docker (my self-learned tool)

Docker packages the app and everything it needs (Python, Flask, gunicorn) into an **image**. A running copy of
an image is a **container**. Anyone with Docker gets the same environment, so "it works on my machine"
problems (like my full C: drive and pip error) do not appear.

## Files
| File | Purpose |
|---|---|
| `Dockerfile` | Recipe for the image: Python 3.12 slim, install `requirements.txt`, copy `app/` and `wsgi.py`, start gunicorn |
| `.dockerignore` | Keeps `.git`, `.venv`, tests, docs and `*.db` out of the image |
| `docker-compose.yml` | `web` service (port 5000, a named volume for the SQLite file) and a `tests` service |
| `.github/workflows/ci.yml` | New `docker` job: builds the image, starts it, checks `/`, `/register`, `/editor` answer |

## Commands (run in the project folder, Docker Desktop must be running)
```
docker build -t vlog-publisher .          # build the image
docker run -p 5000:5000 vlog-publisher    # run one container, open http://localhost:5000
docker compose up --build                 # same, with the data volume (stop with Ctrl+C)
docker compose down                       # stop; the data volume stays
docker compose --profile test run --rm tests   # run the unit tests inside a container
docker images                             # list images
docker ps                                 # list running containers
docker logs <container>                   # see output
```

## Why these choices (good for the viva)
- **`COPY requirements.txt` before `COPY app`:** Docker caches each step; dependencies are reinstalled only
  when `requirements.txt` changes, so rebuilds after a code edit are fast.
- **Volume `publisher-data:/data` and `DATABASE_PATH=/data/publisher.db`:** a container's own files disappear
  when it is removed; the volume keeps the SQLite file, so NFR1 (persistence) still holds in Docker.
- **One gunicorn worker with threads:** the app shares one SQLite connection, so several worker processes
  would not share it safely.
- **Non-root user:** the app does not need root, so the container runs as `appuser`.
- **Docker vs virtual environment (`.venv`):** a venv isolates Python packages only. Docker isolates the
  whole runtime (OS libraries, Python version, ports). **Docker vs a virtual machine:** a container shares the
  host kernel, so it starts in seconds and uses much less disk and memory than a full VM.

## Windows notes (important for my machine)
- Docker Desktop needs WSL 2 and several GB of free disk on C:. My C: drive was full earlier, so free space
  first (Settings -> System -> Storage) or move the Docker disk image in Docker Desktop -> Settings ->
  Resources -> Advanced (Disk image location) to D:.
- Docker Desktop must be started (whale icon, "Engine running") before any `docker` command works.

## To write in the learning log (only what really happens to me)
- The first `docker build` output and how long it took; then a rebuild after a code change (cache used?).
- Any error with its exact text (for example the engine not running, or no disk space) and the fix.
- The `docker ps` output while the container runs, and the page opened at http://localhost:5000.
- The CI `docker` job result (green or red, and why).
