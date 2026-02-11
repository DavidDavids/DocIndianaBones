<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/ToolShed/profiler_results/cprofile_tools.py.txt
PROCESSED: 2026-01-17T04:30:17.498711
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: technical_architecture/implementation (1.00), memory/architecture (0.40), operations/deployment (0.30)

> **TYPE**: detail

         1167829 function calls (1167815 primitive calls) in 1.842 seconds

   Ordered by: cumulative time
   List reduced from 210 to 20 due to restriction <20>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
    25933    0.108    0.000    1.759    0.000 /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/ToolShed/profiler.py:86(take_memory_snapshot)
51868/51867    0.085    0.000    1.511    0.000 /home/ddavids/.local/lib/python3.12/site-packages/psutil/_common.py:451(wrapper)
    51866    0.012    0.000    1.425    0.000 /home/ddavids/.local/lib/python3.12/site-packages/psutil/__init__.py:1128(memory_info)
51868/51867    0.054    0.000    1.413    0.000 /home/ddavids/.local/lib/python3.12/site-packages/psutil/_pslinux.py:1628(wrapper)
    51866    0.273    0.000    1.359    0.000 /home/ddavids/.local/lib/python3.12/site-packages/psutil/_pslinux.py:1902(memory_info)
    25933    0.101    0.000    0.877    0.000 /home/ddavids/.local/lib/python3.12/site-packages/psutil/__init__.py:1155(memory_percent)
    51867    0.009    0.000    0.400    0.000 /home/ddavids/.local/lib/python3.12/site-packages/psutil/_common.py:763(open_binary)
    51867    0.391    0.000    0.391    0.000 {built-in method _io.open}
   414928    0.244    0.000    0.244    0.000 /home/ddavids/.local/lib/python3.12/site-packages/psutil/_pslinux.py:1916(<genexpr>)
    51866    0.183    0.000    0.183    0.000 {method 'readline' of '_io.BufferedReader' objects}
    51870    0.124    0.000    0.124    0.000 {method '__exit__' of '_io._IOBase' objects}
    51867    0.095    0.000    0.095    0.000 {method 'split' of 'bytes' objects}
    25938    0.042    0.000    0.042    0.000 {built-in method builtins.max}
    51869    0.031    0.000    0.031    0.000 {built-in method time.time}
        1    0.000    0.000    0.030    0.030 /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/ToolShed/profiler.py:270(<lambda>)
        1    0.000    0.000    0.029    0.029 /usr/lib/python3.12/importlib/__init__.py:73(import_module)
        1    0.000    0.000    0.029    0.029 <frozen importlib._bootstrap>:1375(_gcd_import)
      2/1    0.000    0.000    0.029    0.029 <frozen importlib._bootstrap>:1349(_find_and_load)
      2/1    0.000    0.000    0.029    0.029 <frozen importlib._bootstrap>:1304(_find_and_load_unlocked)
    51869    0.027    0.000    0.027    0.000 {built-in method __new__ of type object at 0xa43b40}



