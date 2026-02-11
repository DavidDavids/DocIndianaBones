# DocIndianaBones Deployment Guide (HaiberDyn Context)

## Architecture
The deployment uses a base configuration for the open-source community and an override for the production HaiberDyn environment.

- **Base**: `compose.docindianabones.yml`
- **Override**: `compose.haiberdyn.yml` (Handles Traefik, Substrate networks, and production volume mounts)

## Commands

### Start Pipeline (HaiberDyn)
Always use both files. The `DIB_WORK_PATH` must be set.
```bash
DIB_WORK_PATH=/home/ddavids/.dib_work docker compose -f compose.docindianabones.yml -f compose.haiberdyn.yml --profile ui up -d --build
```

### Stop Pipeline
```bash
docker compose -f compose.docindianabones.yml -f compose.haiberdyn.yml down
```

### Force Clean & Restart
If exclusions or state are inconsistent:
1. Stop the stack.
2. Run the start command with `--build` to ensure code changes (especially in `PipelineRunner.py` which is in the UI container) are picked up.
3. Use the "Force Clean" button in the Dashboard.

## Troubleshooting
- **Missing Variable Warnings**: Warnings like `The "i" variable is not set` in logs are expected from the health-check shell loops in the compose files and do not prevent deployment in this specific configuration.
- **Networking**: Ensure `substrate-network` (external) exists before starting.
