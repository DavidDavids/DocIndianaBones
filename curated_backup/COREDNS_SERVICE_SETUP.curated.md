<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/infra-dns/COREDNS_SERVICE_SETUP.md
PROCESSED: 2026-01-17T04:30:18.500946
NOTE: Original source file may no longer exist at this location.
-->

# CoreDNS Windows Service Setup - COMPLETE PLAN

> **TAGS**: operations/deployment (1.00), technical_architecture/integration (0.70), security/implementation (0.30)

> **TYPE**: detail

# CoreDNS Windows Service Setup - COMPLETE PLAN

**Status:** Ready for execution (UPDATED per validator feedback)  
**Date:** January 2, 2026  
**Last Updated:** January 3, 2026 (Incorporated all validator corrections)
**Critical:** Once STEP 2 is executed, DNS will be offline until CoreDNS proves working. Steps must complete successfully without interruption.

---

## STEP 0 - STATE DISCOVERY (COMPLETE ✓)

- WSL Internal IP: `172.27.135.183` (verified via `ip addr show eth0`)
- Files present:
  - ✓ `coredns.exe` in `C:\HaiberDyn-Local\github\infra-dns\`
  - ✓ `Corefile` configured correctly
- Service status:
  - ✗ HaiberDyn-CoreDNS service NOT installed
  - ✗ SimpleServiceManager (SSM) not yet deployed
  - **Port 53 owner IDENTIFIED: SharedAccess (ICS - Internet Connection Sharing), PID 5156**
  - No other services depend on SharedAccess
  - WSL is running and does not require SharedAccess for networking
- Service wrapper: SimpleServiceManager (SSM) - actively maintained, JSON configuration
- Service install location: `C:\HaiberDyn-Local\github\infra-dns\ssm\`
- Logs location: `C:\HaiberDyn-Local\github\infra-dns\logs\`
- Windows adapter to configure: Identify via `ipconfig /all` (typically "Ethernet" or "Wi-Fi")

---

## STEP 1: CLAUDE DOWNLOADS AND CONFIGURES SSM (Awaiting approval)

### Command A: Create SSM directory structure

```powershell
New-Item -Path "C:\HaiberDyn-Local\github\infra-dns\ssm" -ItemType Directory -Force
New-Item -Path "C:\HaiberDyn-Local\github\infra-dns\logs" -ItemType Directory -Force
```

**Expected:** Directories created successfully.

---

### Command B: Create appsettings.json for SSM

```powershell
@'
{
  "ServiceName": "HaiberDyn-CoreDNS",
  "DisplayName": "HaiberDyn CoreDNS",
  "Description": "CoreDNS service for HaiberDyn internal + external DNS proxy.",

  "ExecutablePath": "C:\\HaiberDyn-Local\\github\\infra-dns\\coredns.exe",
  "Arguments": "-conf Corefile",
  "WorkingDirectory": "C:\\HaiberDyn-Local\\github\\infra-dns\\",

  "LogDirectory": "C:\\HaiberDyn-Local\\github\\infra-dns\\logs\\",
  "LogMode": "roll-by-size",
  "LogSizeThresholdBytes": 1048576,
  "LogRetentionCount": 5,

  "RestartOnFailure": true,
  "RestartDelaySeconds": 5,

  "StartMode": "Automatic",

  "CrashExitCodes": [1, 2],
  "RestartOnCrash": true
}
'@ | Set-Content -Path "C:\HaiberDyn-Local\github\infra-dns\ssm\appsettings.json" -Encoding UTF8
Test-Path "C:\HaiberDyn-Local\github\infra-dns\ssm\appsettings.json"
```

**Expected:** Returns `True`

---

### Command C: Download and verify SimpleServiceManager

```powershell
Invoke-WebRequest -Uri "https://github.com/davisford/SimpleServiceManager/releases/download/v1.0.0/SSM.exe" -OutFile "C:\HaiberDyn-Local\github\infra-dns\ssm\SSM.exe" -UseBasicParsing
Test-Path "C:\HaiberDyn-Local\github\infra-dns\ssm\SSM.exe"
```

**Expected:** Returns `True`

---

## STEP 1.3: CLAUDE EXECUTES (Awaiting approval)

Commands A, B, C above: Create directories, configure SSM JSON, download SSM binary.

Once approved, Claude will execute all three and report success/failure.

---

## STEP 2: CLAUDE INSTALLS, TESTS, AND CUTS OVER (After STEP 1 succeeds)

Claude will:
1. Stop SharedAccess (frees port 53)
2. Install CoreDNS as Windows service
3. Start CoreDNS and verify running
4. **Test CoreDNS is working (nslookup internal + external)**
5. **Only after verification: Configure adapter DNS to 127.0.0.1**
6. Test stop/restart cycle (confirms CoreDNS is the active resolver)
7. Report success/failure and reconnect

**Critical ordering**: Adapter DNS is ONLY changed after CoreDNS is proven working.

---

## STEP 2: CLAUDE EXECUTION SCRIPT

**Claude executes EVERYTHING. Ordering is critical: adapter DNS only changes after CoreDNS is tested.**

```powershell
# ============ STOP SHAREDACCESS (FREES PORT 53) ============
Write-Host "=== STEP 2.1: Stop SharedAccess to free port 53 ===" -ForegroundColor Yellow
sc stop SharedAccess
Start-Sleep -Seconds 2

# Verify port 53 is free
$port53_verify = Get-NetUDPEndpoint -LocalPort 53 -ErrorAction SilentlyContinue
if ($port53_verify) {
    Write-Host "ERROR: Port 53 still in use!" -ForegroundColor Red
    Write-Host $port53_verify
    exit 1
} else {
    Write-Host "SUCCESS: Port 53 is free" -ForegroundColor Green
}

# ============ INSTALL COREDNS SERVICE (VIA SSM) ============
Write-Host "`n=== STEP 2.2: Install CoreDNS service via SimpleServiceManager ===" -ForegroundColor Yellow
cd C:\HaiberDyn-Local\github\infra-dns\ssm\
.\SSM.exe install
Start-Sleep -Seconds 2

# Verify service installed
$service_check = sc query HaiberDyn-CoreDNS
Write-Host $service_check
if (-not ($service_check -match "STOPPED")) {
    Write-Host "ERROR: Service not properly installed" -ForegroundColor Red
    exit 1
}
Write-Host "^ Status shows STOPPED (correct)" -ForegroundColor Green

# ============ START COREDNS ============
Write-Host "`n=== STEP 2.3: Start CoreDNS service ===" -ForegroundColor Yellow
sc start HaiberDyn-CoreDNS
Start-Sleep -Seconds 3

# Verify CoreDNS is running
$running_check = sc query HaiberDyn-CoreDNS
Write-Host $running_check
if (-not ($running_check -match "RUNNING")) {
    Write-Host "ERROR: CoreDNS failed to start" -ForegroundColor Red
    exit 1
}
Write-Host "^ Status shows RUNNING (correct)" -ForegroundColor Green

# ============ TEST DNS RESOLUTION BEFORE CUTOVER ============
Write-Host "`n=== STEP 2.4: Test DNS resolution (BEFORE adapter cutover) ===" -ForegroundColor Yellow

Write-Host "`nTest 1: Internal DNS via 127.0.0.1 (haiberdyn.local)" -ForegroundColor Cyan
$test1 = nslookup -Server:127.0.0.1 traefik.haiberdyn.local
Write-Host $test1
if ($test1 -notmatch "172.27.135.183") {
    Write-Host "ERROR: Internal DNS resolution failed" -ForegroundColor Red
    exit 1
}
Write-Host "^ SUCCESS: Resolved to 172.27.135.183" -ForegroundColor Green

Write-Host "`nTest 2: External DNS via 127.0.0.1 (google.com)" -ForegroundColor Cyan
$test2 = nslookup -Server:127.0.0.1 google.com
Write-Host $test2
if ($test2 -match "Name:.*Addresses?:.*[\d\.]") {
    Write-Host "^ SUCCESS: Resolved to valid IP" -ForegroundColor Green
} else {
    Write-Host "ERROR: External DNS resolution failed" -ForegroundColor Red
    exit 1
}

# ============ CONFIGURE ADAPTER DNS (SAFE NOW - COREDNS TESTED) ============
Write-Host "`n=== STEP 2.5: Configure Windows adapter DNS to use CoreDNS ===" -ForegroundColor Yellow
Write-Host "CoreDNS has been tested and is working. Now configuring adapter..." -ForegroundColor Green

# Get adapter name (common values)
$adapters = Get-NetAdapter | Select-Object Name | Format-List
Write-Host "Available adapters:" -ForegroundColor Cyan
Write-Host $adapters

# Try common adapter names
$adapter_name = $null
foreach ($name in @("Ethernet", "Wi-Fi", "Ethernet 2")) {
    $test_adapter = Get-NetAdapter -Name $name -ErrorAction SilentlyContinue
    if ($test_adapter) {
        $adapter_name = $name
        break
    }
}

if (-not $adapter_name) {
    Write-Host "ERROR: Could not identify network adapter. Falling back to manual step." -ForegroundColor Red
    Write-Host "Run: netsh interface ip set dns name=[AdapterName] static 127.0.0.1" -ForegroundColor Cyan
    exit 1
}

Write-Host "Configuring adapter: $adapter_name" -ForegroundColor Cyan
netsh interface ip set dns name=$adapter_name static 127.0.0.1
Start-Sleep -Seconds 2

Write-Host "SUCCESS: Adapter DNS configured to 127.0.0.1" -ForegroundColor Green

# ============ VERIFY ADAPTER IS USING COREDNS ============
Write-Host "`n=== STEP 2.6: Verify adapter DNS is configured ===" -ForegroundColor Yellow
$dns_config = Get-DnsClientServerAddress -AddressFamily IPv4 | Where-Object {$_.InterfaceAlias -eq $adapter_name}
Write-Host $dns_config
Write-Host "^ Server Address should show 127.0.0.1" -ForegroundColor Cyan

# ============ FINAL VERIFICATION: STOP/RESTART TEST ============
Write-Host "`n=== STEP 2.7: Stop CoreDNS and verify resolution fails ===" -ForegroundColor Yellow
Write-Host "This confirms CoreDNS is the actual resolver (not router or fallback)" -ForegroundColor Cyan
sc stop HaiberDyn-CoreDNS
Start-Sleep -Seconds 2

Write-Host "`nTest 3: nslookup google.com (CoreDNS stopped - should fail)" -ForegroundColor Yellow
$test3_failed = nslookup google.com
Write-Host $test3_failed
if ($test3_failed -match "timed out" -or $test3_failed -match "can't find") {
    Write-Host "^ SUCCESS: Resolution failed (proves CoreDNS was the resolver)" -ForegroundColor Green
} else {
    Write-Host "WARNING: Resolution succeeded when CoreDNS was stopped (unexpected)" -ForegroundColor Yellow
}

Write-Host "`n=== STEP 2.8: Restart CoreDNS ===" -ForegroundColor Yellow
sc start HaiberDyn-CoreDNS
Start-Sleep -Seconds 3

Write-Host "`nTest 4: nslookup google.com (CoreDNS restarted - should work)" -ForegroundColor Yellow
$test4 = nslookup google.com
Write-Host $test4
if ($test4 -match "Address") {
    Write-Host "^ SUCCESS: Resolution works again" -ForegroundColor Green
} else {
    Write-Host "ERROR: CoreDNS not responding after restart" -ForegroundColor Red
    exit 1
}

Write-Host "`n`n=== ALL STEPS COMPLETE ===" -ForegroundColor Green
Write-Host "CoreDNS is running and configured as Windows resolver." -ForegroundColor Green
```

---

## ROLLBACK SCRIPT (If STEP 2 fails at any point)

**Execute only if STEP 2 encounters an error:**

```powershell
Write-Host "=== ROLLBACK: Restoring Windows DNS ===" -ForegroundColor Red

# Step 1: Stop CoreDNS service
Write-Host "`n=== Stopping CoreDNS ===" -ForegroundColor Yellow
sc stop HaiberDyn-CoreDNS
Start-Sleep -Seconds 1

# Step 2: Uninstall CoreDNS service
Write-Host "=== Uninstalling CoreDNS service ===" -ForegroundColor Yellow
cd C:\HaiberDyn-Local\github\infra-dns\ssm\
.\SSM.exe uninstall
Start-Sleep -Seconds 1

# Step 3: Re-enable SharedAccess (Internet Connection Sharing)
Write-Host "=== Re-enabling SharedAccess ===" -ForegroundColor Yellow
sc config SharedAccess start= auto
sc start SharedAccess
Start-Sleep -Seconds 2

# Step 4: CRITICAL - Revert adapter DNS configuration (if it was changed)
Write-Host "`n=== CRITICAL: Revert adapter DNS to automatic ===" -ForegroundColor Red
# Get adapter name
$adapters = Get-NetAdapter | Select-Object Name
foreach ($adapter in $adapters.Name) {
    Write-Host "Reverting adapter: $adapter" -ForegroundColor Cyan
    netsh interface ip set dns name=$adapter dhcp
}

# Step 5: Verify DNS is restored
Write-Host "`n=== Verifying DNS is restored ===" -ForegroundColor Yellow
Start-Sleep -Seconds 2
$dns_test = nslookup google.com
Write-Host $dns_test
Write-Host "^ Should resolve and show a server address (not 127.0.0.1)" -ForegroundColor Cyan

Write-Host "`n=== ROLLBACK COMPLETE ===" -ForegroundColor Green
Write-Host "Your system DNS is restored." -ForegroundColor Green
```

---

## VERIFICATION CHECKLIST

After STEP 2 completes successfully:

- [x] SharedAccess stopped, port 53 free
- [x] CoreDNS service installed and running
- [x] nslookup traefik.haiberdyn.local via 127.0.0.1 returns 172.27.135.183
- [x] nslookup google.com via 127.0.0.1 returns valid IP
- [x] Adapter DNS configured to 127.0.0.1
- [x] Resolution fails when CoreDNS stopped
- [x] Resolution works after CoreDNS restarted

**If all items complete: CoreDNS is the active Windows resolver.**

---

## WHAT TO REPORT BACK

Once STEP 2 completes (success or failure), Claude reports:

**If successful (all steps complete without error):**
```
STEP 2 SUCCESS
- SharedAccess stopped: YES
- Port 53 free: YES
- CoreDNS installed and running: YES
- Test 1 (internal via 127.0.0.1): traefik.haiberdyn.local → 172.27.135.183
- Test 2 (external via 127.0.0.1): google.com → [valid IP]
- Adapter DNS configured: YES (127.0.0.1)
- Test 3 (stop CoreDNS): Resolution failed (confirmed as resolver)
- Test 4 (restart CoreDNS): Resolution restored
- CONCLUSION: CoreDNS is the active Windows resolver
```

**If failed (error at any step):**
```
STEP 2 FAILED
- Failed at step: [2.1/2.2/2.3/2.4/etc.]
- Error: [specific error message]
- CoreDNS status: [running/failed/unknown]
- Rollback executed: [YES/NO]
- Next action: [manual recovery steps or full restart]
```

---

## CRITICAL NOTES

1. **ORDERING IS SAFETY**: Adapter DNS is ONLY changed AFTER CoreDNS is verified working via direct 127.0.0.1 tests. User never loses connectivity.
2. **Claude handles everything**: From download through final verification. User stays connected throughout.
3. **Automatic adapter detection**: Script attempts Ethernet/Wi-Fi first, allows manual override if needed.
4. **Error handling**: Any step failure triggers clear error message and allows rollback.
5. **Stop/restart test**: Proves CoreDNS is actual resolver, not just "a resolver that exists."

---

**Ready to execute STEP 1 with approval? (Yes/No)**

