<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/16_HAIBERDYN_SUBSTRATE_ANALYSIS.md
PROCESSED: 2026-01-17T04:30:17.107020
NOTE: Original source file may no longer exist at this location.
-->

# ANALYSIS: HaiberDyn_Substrate/

> **TAGS**: agent/operations (1.00), memory/architecture (0.50), technical_architecture/implementation (0.20), operations/deployment (0.30)

> **TYPE**: ambiguous

# ANALYSIS: HaiberDyn_Substrate/
**Folder Path:** /mnt/c/HaiberDyn-Local/github/HaiberDyn_Substrate/
**Scan Date:** December 19, 2025
**Status:** In Progress

---

## FILES FOUND

### Root Directory
- `.dockerignore`: Docker ignore file.
- `.gitignore`: Git ignore file.
- `__init__.py`: Initialization file for the module.

### Subfolder: agent_task_system/
- Contains the task system for agents, including observation, storage, task management, and tests.

#### Subfolder: observation/
- `__init__.py`: Initialization file for the observation module.
- `structlog_backend.py`: Backend for structured logging.

#### Subfolder: storage/
- `__init__.py`: Initialization file for the storage module.
- `base.py`: Base storage implementation.
- `memory.py`: Memory storage implementation.
- `yaml_backend.py`: YAML-based storage backend.

#### Subfolder: tests/
- `__init__.py`: Initialization file for the tests module.
- `test_task_system.py`: Tests for the task system.

#### Subfolder: task_system/
- `create-task-batch.py`: Script to create a batch of tasks.
- `execute_task.py`: Script to execute a task.
- `task-creator.py`: Script to create tasks.
- `task_cli.py`: Command-line interface for task management.

### Subfolder: deployments/
- `README.md`: Documentation for deployments.
- `docker-compose.dev.yml`: Docker Compose file for development.
- `docker-compose.preprod.yml`: Docker Compose file for pre-production.
- `docker-compose.prod.yml`: Docker Compose file for production.
- `docker-compose.yml`: General Docker Compose file.
- `echo-scheduler.service`: Systemd service file for the Echo scheduler.
- `echo_admin.Dockerfile`: Dockerfile for the Echo admin service.
- `echo_agent.Dockerfile`: Dockerfile for the Echo agent service.
- `echo_memory.Dockerfile`: Dockerfile for the Echo memory service.
- `k8s-echo_memory.yaml`: Kubernetes deployment file for Echo memory.

### Subfolder: echo_admin/
- `Dockerfile`: Dockerfile for the Echo admin service.
- `README.md`: Documentation for the Echo admin service.
- `app.py`: Main application file for the Echo admin service.
- `requirements.txt`: Python dependencies for the Echo admin service.
- `stack_config.py`: Configuration file for the Echo admin stack.
- `stack_controller.py`: Controller for managing the Echo admin stack.

#### Subfolder: static/
- Contains static assets for the Echo admin service.

##### Subfolder: css/
- `admin.css`: CSS for the admin interface.
- `messages.css`: CSS for messages.
- `selector.css`: CSS for selectors.

##### Subfolder: js/
- `agents.js`: JavaScript for agents.
- `backup.js`: JavaScript for backups.
- `common.js`: Common JavaScript utilities.
- `dashboard.js`: JavaScript for the dashboard.
- `memories.js`: JavaScript for memories.
- `messages.js`: JavaScript for messages.
- `selector.js`: JavaScript for selectors.

#### Subfolder: templates/
- `agents.html`: HTML template for agents.
- `backup.html`: HTML template for backups.
- `index.html`: HTML template for the index page.
- `login.html`: HTML template for the login page.
- `memories.html`: HTML template for memories.
- `operations.html`: HTML template for operations.
- `profile.html`: HTML template for profiles.
- `tasks.html`: HTML template for tasks.
- `users.html`: HTML template for users.

### Subfolder: echo_agent/
- `Dockerfile`: Dockerfile for the Echo agent service.
- `MODEL_SELECTION_SYSTEM.md`: Documentation for the model selection system.
- `README.md`: Documentation for the Echo agent service.
- `api_server.py`: API server for the Echo agent service.
- `context_health.py`: Context health checker for the Echo agent service.
- `demo_tool_shed_integration.py`: Demo integration with the tool shed.
- `echo.py`: Main Echo agent script.
- `memory_config.json`: Configuration file for memory.
- `memory_http_client.py`: HTTP client for memory operations.
- `model_selector.py`: Model selector for the Echo agent service.
- `ollama_client.py`: Client for Ollama integration.
- `psychologist_agent.py`: Psychologist agent implementation.
- `requirements.txt`: Python dependencies for the Echo agent service.
- `resource_manager.py`: Resource manager for the Echo agent service.
- `run_local.py`: Script to run the Echo agent locally.
- `task_agent.py`: Task agent implementation.
- `test_task_agent.py`: Unit tests for the task agent.
- `test_task_agent_integration.py`: Integration tests for the task agent.

#### Subfolder: tests/
- `__init__.py`: Initialization file for the tests module.
- `test_cli.py`: Tests for the CLI.
- `test_ollama_integration.py`: Tests for Ollama integration.

### Subfolder: echo_memory/
- `Dockerfile`: Dockerfile for the Echo memory service.
- `GROUNDING_MEMORIES_DESIGN.md`: Design documentation for grounding memories.
- `K8S_DEPLOYMENT.md`: Kubernetes deployment documentation.
- `README.md`: Documentation for the Echo memory service.
- `api_server.py`: API server for the Echo memory service.

#### Subfolder: data/
- `memory.json`: Memory data file.
- `uploads/`: Empty folder for uploads.

#### Subfolder: docs/
- `LOGGING_IMPLEMENTATION.md`: Documentation for logging implementation.
- `OPENAPI_SUMMARY.md`: Summary of the OpenAPI specification.
- `README.md`: Documentation for the docs folder.
- `openapi.json`: OpenAPI specification in JSON format.
- `openapi.yaml`: OpenAPI specification in YAML format.

#### Subfolder: memory/
- `__init__.py`: Initialization file for the memory module.
- `admin_auth.py`: Admin authentication module.
- `client.py`: Client module for memory operations.
- `config.py`: Configuration module for memory.
- `indexer.py`: Indexer module for memory.
- `lexical.py`: Lexical module for memory.
- `license.py`: License module for memory.
- `logger.py`: Logger module for memory.
- `organizational_context.py`: Organizational context module.
- `selector.py`: Selector module for memory.
- `store.py`: Store module for memory.
- `summarizer.py`: Summarizer module for memory.

#### Subfolder: scripts/
- `DEPLOY_AND_TEST.sh`: Script to deploy and test the system.
- `backup-memory.sh`: Script to back up memory.
- `deploy-pipes.sh`: Script to deploy pipes.
- `monitor-memory.sh`: Script to monitor memory.
- `monitor_memory.sh`: Alternate script to monitor memory.
- `run-echo-autonomy.sh`: Script to run Echo autonomy.
- `setup-echo-master.sh`: Script to set up the Echo master.
- `setup-webui.sh`: Script to set up the WebUI.
- `start-echo-threading.sh`: Script to start Echo threading.
- `test_memory_multi_fact.sh`: Script to test memory with multiple facts.
- `test_persistence.sh`: Script to test persistence.

#### Subfolder: tests/
- `__init__.py`: Initialization file for the tests module.
- `conftest.py`: Test configuration file.
- `test_api.py`: Tests for the API.
- `test_client.py`: Tests for the client module.
- `test_config.py`: Tests for the configuration module.
- `test_indexer.py`: Tests for the indexer module.
- `test_selector.py`: Tests for the selector module.
- `test_store.py`: Tests for the store module.
- `test-memory-multi-fact.sh`: Shell script to test memory with multiple facts.
- `test_admin_backup_curl.py`: Python test for admin backup using curl.
- `test_admin_ui_backup.py`: Python test for admin UI backup.
- `test_backup_api.py`: Python test for backup API.
- `test_backup_ui_final.py`: Final Python test for backup UI.
- `test_backup_ui_headless.py`: Headless Python test for backup UI.
- `test_comprehensive_backup.py`: Comprehensive Python test for backup functionality.

### Subfolder: pipes/
- `COMMUNITY_SHARING.md`: Documentation for community sharing.
- `GITHUB_README_TEMPLATE.md`: Template for GitHub README files.
- `PIPELINE_RULES.md`: Documentation for pipeline rules.
- `README.md`: Documentation for the pipes folder.
- `deploy.sh`: Deployment script for pipes.
- `echo_memory_filter.py`: Filter script for Echo memory.
- `echo_memory_function.json`: JSON configuration for Echo memory function.
- `echo_memory_function.py`: Python implementation of Echo memory function.
- `echo_memory_pipe.py`: Python implementation of Echo memory pipe.
- `manifest.json`: Manifest file for pipes.

---

## CRITICAL FINDINGS

⭐ None so far

---

## UNFINISHED WORK IN THIS FOLDER

🚨 None so far

---

## FOLDER SUMMARY

The `HaiberDyn_Substrate/agent_task_system/` folder contains the implementation of the agent task system, including modules for observation, storage, task management, and associated tests. The `HaiberDyn_Substrate/deployments/` folder contains deployment configurations and documentation. The `HaiberDyn_Substrate/echo_admin/` folder contains the implementation of the Echo admin service, including the main application file, static assets, and templates. The `HaiberDyn_Substrate/echo_agent/` folder contains the implementation of the Echo agent service, including the main script, API server, and integration with other components. The `HaiberDyn_Substrate/echo_memory/` folder contains the implementation of the Echo memory service, including the main script, API server, and integration with other components. The `HaiberDyn_Substrate/pipes/` folder contains scripts and documentation for community sharing, pipeline rules, and deployment. No unfinished work or critical findings were identified.
