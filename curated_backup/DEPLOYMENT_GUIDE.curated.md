<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn-Authority/HIF/DEPLOYMENT_GUIDE.md
PROCESSED: 2026-01-17T04:30:18.005951
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.80), logic_flows/integration (0.20)

> **TYPE**: detail

<!-- 
PROPRIETARY AND CONFIDENTIAL
Copyright © 2025 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.
-->

# Preprocessor v1 Deployment Guide

**Purpose**: Deploy PreprocessorV1 to production (AGX Orin 64GB)  
**Created**: January 8, 2026, 18:42 UTC  
**Target Environment**: NVIDIA AGX Orin 64GB, Ubuntu 22.04 LTS  

---

## DEPLOYMENT OPTIONS

### Option 1: Library Integration (Recommended for AGX Orin)

Preprocessor runs as Python library within Polaris service.

**Advantages**:
- Single process, shared memory
- Lower latency
- Easier debugging
- No container overhead
- Better AGX Orin resource utilization

**Steps**:

1. **Install Preprocessor Module**
```bash
# Copy files to Polaris directory
cp HaiberDyn-Authority/HIF/preprocessor_v1.py /opt/polaris/modules/
cp HaiberDyn-Authority/HIF/prompts/*.md /opt/polaris/hif/prompts/

# Verify
ls -la /opt/polaris/modules/preprocessor_v1.py
ls -la /opt/polaris/hif/prompts/
```

2. **Integrate with Polaris Service**
```python
# In polaris_service.py, add to imports
from modules.preprocessor_v1 import PreprocessorV1

# In __init__
self.preprocessor = PreprocessorV1(
    hif_prompts_dir='/opt/polaris/hif/prompts',
    model_config=self.config,
    logging_dir='/opt/polaris/logs/hif'
)

# In handle_mcp_request()
def handle_mcp_request(self, request):
    # Preprocess request
    preprocessing = self.preprocessor.preprocess_request(
        request, 
        agent_type=request.get('agent_type', 'qwen3-4b')
    )
    
    if not preprocessing['valid']:
        return {
            'error': 'incoherent_request',
            'signals': preprocessing['signals'],
            'details': preprocessing['details']
        }
    
    # Use enhanced prompt
    enhanced_request = request.copy()
    enhanced_request['prompt'] = preprocessing['enhanced_prompt']
    
    # Continue with routing to agent
    return self._route_to_agent(enhanced_request)
```

3. **Verify Integration**
```bash
# Restart Polaris
systemctl restart polaris

# Check logs
journalctl -u polaris -f | grep preprocessor

# Test preprocessing
curl -X POST http://localhost:5001/process \
  -H "Content-Type: application/json" \
  -d '{
    "task": "Execute validation",
    "agent_type": "qwen3-4b"
  }'
```

---

### Option 2: Containerized Microservice

Preprocessor runs as separate Docker container.

**Advantages**:
- Independent scaling
- Isolated failure domain
- Easier updates
- API boundary clear

**Disadvantages**:
- Network latency
- More memory overhead
- Requires container orchestration

**Steps**:

1. **Build Docker Image**
```bash
# Navigate to project root
cd /opt/haiberdyn

# Build image
docker build -f HaiberDyn-Authority/HIF/containers/preprocessor-v1/Dockerfile \
  -t preprocessor-v1:latest .

# Verify
docker images | grep preprocessor-v1
```

2. **Add to Docker Compose**
```bash
# Copy compose addition
cp HaiberDyn-Authority/docker-compose.preprocessor.yml docker-compose.yml

# Or manually add to compose.yml (see file for exact configuration)
```

3. **Start Container**
```bash
# Start preprocessor service
docker compose up -d preprocessor-v1

# Check status
docker compose ps preprocessor-v1

# View logs
docker compose logs -f preprocessor-v1
```

4. **Verify Health**
```bash
# Health endpoint
curl http://localhost:5002/health

# Expected response
{
  "status": "healthy",
  "prompts_loaded": ["qwen3-4b", "qwen3-8b"],
  "log_directory": "/app/logs",
  "timestamp": "2026-01-08T18:45:00Z"
}
```

5. **Integrate with Polaris**
```python
# In polaris_service.py
import requests

class PolarisMCP:
    def __init__(self, config):
        self.preprocessor_url = config.get('preprocessor_url', 'http://preprocessor-v1:5002')
    
    def preprocess_request(self, request, agent_type):
        """Call preprocessor microservice"""
        response = requests.post(
            f'{self.preprocessor_url}/preprocess',
            json={'request': request, 'agent_type': agent_type},
            timeout=2
        )
        return response.json()
```

---

## AGX ORIN SPECIFIC CONFIGURATION

### Hardware Profile

```yaml
# AGX Orin 64GB Configuration
hardware:
  cpu_cores: 12 (3x ARM Cortex-X2 @ 3.5GHz, 9x Cortex-A710 @ 2.2GHz)
  gpu_cores: 2560 (2x NVIDIA GPU clusters)
  memory_total: 64GB
  memory_reserved: 4GB (system)
  memory_available: 60GB (applications)

# Allocation for Preprocessor v1 (library mode)
preprocessor_memory: 200MB  # Model prompts + buffers
polaris_memory: 400MB       # MCP protocol
agents_total: 30GB          # Qwen3-4B (8GB) + Qwen3-8B (16GB)
headroom: 29.4GB            # Buffer for spike loads
```

### System Configuration

1. **Memory Setup**
```bash
# Check available memory
free -h

# Set memory limits
echo "vm.swappiness=10" | sudo tee -a /etc/sysctl.conf
sudo sysctl -p

# Disable swap (optional, requires sufficient RAM)
# sudo systemctl mask swap.target
```

2. **Power Management**
```bash
# Set CPU governor for consistent performance
echo "performance" | sudo tee /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor

# Check GPU frequency
tegrastats
```

3. **Network Configuration**
```bash
# Ensure substrate-network exists
docker network create substrate-network || true

# Verify
docker network ls | grep substrate-network
```

---

## INSTALLATION STEPS (AGX ORIN)

### Step 1: Prerequisites

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python dependencies
sudo apt install -y python3.11 python3.11-venv python3-pip

# Verify Python
python3.11 --version

# Install Docker (if not present)
curl -sSL https://get.docker.com | sh
sudo usermod -aG docker $USER
```

### Step 2: Clone Repository (if needed)

```bash
# Clone or update repository
git clone https://github.com/haiberdyn/haiberdyn.git /opt/haiberdyn
cd /opt/haiberdyn

# Update latest changes
git pull origin main
```

### Step 3: Create Directory Structure

```bash
# Create required directories
mkdir -p /opt/polaris/modules
mkdir -p /opt/polaris/hif/prompts
mkdir -p /opt/polaris/logs/hif

# Set permissions
chmod 755 /opt/polaris
chmod 755 /opt/polaris/hif
chmod 755 /opt/polaris/logs
```

### Step 4: Install Option 1 (Library)

```bash
# Copy preprocessor module
cp HaiberDyn-Authority/HIF/preprocessor_v1.py /opt/polaris/modules/

# Copy prompts
cp HaiberDyn-Authority/HIF/prompts/*.md /opt/polaris/hif/prompts/

# Verify
ls -la /opt/polaris/modules/preprocessor_v1.py
ls -la /opt/polaris/hif/prompts/QWEN3_*

# Create Python virtual environment for Polaris
python3.11 -m venv /opt/polaris/venv
source /opt/polaris/venv/bin/activate

# Install Polaris dependencies
pip install -r /opt/haiberdyn/requirements-polaris.txt
```

### Step 5: Configure Polaris

```bash
# Edit polaris configuration
sudo nano /opt/polaris/config/polaris.yaml

# Add HIF settings
cat << 'EOF' >> /opt/polaris/config/polaris.yaml
hif:
  enabled: true
  prompts_dir: /opt/polaris/hif/prompts
  logs_dir: /opt/polaris/logs/hif
  coherence_check: true
  output_validation: true
EOF
```

### Step 6: Start Service

```bash
# Create systemd service
sudo tee /etc/systemd/system/polaris-hif.service << 'EOF'
[Unit]
Description=Polaris MCP with HIF Preprocessing
After=network.target

[Service]
Type=simple
User=haiberdyn
WorkingDirectory=/opt/polaris
EnvironmentFile=/opt/polaris/config/.env
ExecStart=/opt/polaris/venv/bin/python -m polaris_service
Restart=always
RestartSec=5

[Install]
WantedBy=multi-user.target
EOF

# Enable and start service
sudo systemctl daemon-reload
sudo systemctl enable polaris-hif
sudo systemctl start polaris-hif

# Check status
systemctl status polaris-hif
```

### Step 7: Verify Deployment

```bash
# Check logs
journalctl -u polaris-hif -f

# Test health
curl http://localhost:5001/health

# Test preprocessing
curl -X POST http://localhost:5001/process \
  -H "Content-Type: application/json" \
  -d '{
    "task": "Validate system health",
    "agent_type": "qwen3-4b"
  }'
```

---

## MONITORING

### System Metrics

```bash
# Monitor resource usage
watch -n 1 'free -h && echo "---" && nvidia-smi'

# Monitor disk space
du -sh /opt/polaris/*
df -h /opt

# Monitor network
netstat -an | grep 5001
```

### Log Monitoring

```bash
# Polaris logs
journalctl -u polaris-hif -f

# HIF preprocessing logs
tail -f /opt/polaris/logs/hif/preprocessor_v1.log

# Structured logs (JSONL)
tail -f /opt/polaris/logs/hif/preprocessing_*.jsonl | jq .
```

### Performance Monitoring

```bash
# Response times
grep "preprocessing" /opt/polaris/logs/hif/preprocessor_v1.log | \
  grep "execution_time_ms" | \
  awk '{sum+=$NF; count++} END {print "Average:", sum/count, "ms"}'

# Error rates
grep "ERROR" /opt/polaris/logs/hif/preprocessor_v1.log | wc -l
```

---

## TROUBLESHOOTING

### Issue: "Module not found: preprocessor_v1"

```bash
# Check file location
ls -la /opt/polaris/modules/preprocessor_v1.py

# Check Python path
export PYTHONPATH="/opt/polaris/modules:$PYTHONPATH"

# Verify import
python3 -c "import sys; sys.path.insert(0, '/opt/polaris/modules'); from preprocessor_v1 import PreprocessorV1"
```

### Issue: "Cannot find prompts directory"

```bash
# Verify prompts exist
ls -la /opt/polaris/hif/prompts/

# Check file contents
head -10 /opt/polaris/hif/prompts/QWEN3_4B_SYSTEM_PROMPT.md

# Update config path if needed
sed -i 's|prompts_dir:.*|prompts_dir: /opt/polaris/hif/prompts|' /opt/polaris/config/polaris.yaml
```

### Issue: "Permission denied when writing logs"

```bash
# Fix directory permissions
sudo chown -R haiberdyn:haiberdyn /opt/polaris/logs
sudo chmod -R 755 /opt/polaris/logs

# Check permissions
ls -la /opt/polaris/logs/
```

### Issue: "Out of memory"

```bash
# Check memory usage
free -h
ps aux | sort -k4 -rn | head -10

# If Polaris is using too much:
# 1. Reduce model quantization (FP8 instead of FP16)
# 2. Enable memory caching optimizations
# 3. Reduce model size (4B instead of 8B)
# 4. Increase swap (not recommended for AGX Orin)
```

---

## ROLLBACK PROCEDURE

If deployment fails or needs rollback:

```bash
# Stop service
sudo systemctl stop polaris-hif

# Restore previous version
cd /opt/haiberdyn
git checkout HEAD~1

# Restart service
sudo systemctl start polaris-hif

# Verify
systemctl status polaris-hif
```

---

## SUCCESS CHECKLIST

- [ ] Preprocessor module installed
- [ ] Prompts loaded successfully
- [ ] Health endpoint responds 200
- [ ] Preprocessing requests succeed
- [ ] Output validation working
- [ ] Logs being written
- [ ] Performance targets met (<200ms per request)
- [ ] Memory usage stable
- [ ] No error logs in 1 hour

---

**Version**: 1.0  
**Status**: Ready for Deployment  
**Created**: January 8, 2026, 18:42 UTC  
**Tested On**: AGX Orin 64GB (simulated), Ubuntu 22.04 LTS

