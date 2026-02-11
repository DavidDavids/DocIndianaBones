<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/ToolShed/profiler_results/cprofile_approval.py.txt
PROCESSED: 2026-01-17T04:30:17.498000
NOTE: Original source file may no longer exist at this location.
-->

> **TAGS**: operations/implementation (1.00), memory/testing (0.60), security/documentation (0.40)

> **TYPE**: detail

         1867917 function calls (1867871 primitive calls) in 2.748 seconds

   Ordered by: cumulative time
   List reduced from 300 to 20 due to restriction <20>

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
    35855    0.157    0.000    2.442    0.000 /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/ToolShed/profiler.py:86(take_memory_snapshot)
71712/71711    0.123    0.000    2.088    0.000 /home/ddavids/.local/lib/python3.12/site-packages/psutil/_common.py:451(wrapper)
    71710    0.019    0.000    1.965    0.000 /home/ddavids/.local/lib/python3.12/site-packages/psutil/__init__.py:1128(memory_info)
71712/71711    0.075    0.000    1.946    0.000 /home/ddavids/.local/lib/python3.12/site-packages/psutil/_pslinux.py:1628(wrapper)
    71710    0.388    0.000    1.871    0.000 /home/ddavids/.local/lib/python3.12/site-packages/psutil/_pslinux.py:1902(memory_info)
    35855    0.143    0.000    1.206    0.000 /home/ddavids/.local/lib/python3.12/site-packages/psutil/__init__.py:1155(memory_percent)
    71711    0.013    0.000    0.544    0.000 /home/ddavids/.local/lib/python3.12/site-packages/psutil/_common.py:763(open_binary)
    71711    0.531    0.000    0.531    0.000 {built-in method _io.open}
   573680    0.332    0.000    0.332    0.000 /home/ddavids/.local/lib/python3.12/site-packages/psutil/_pslinux.py:1916(<genexpr>)
    71710    0.255    0.000    0.255    0.000 {method 'readline' of '_io.BufferedReader' objects}
    35854    0.054    0.000    0.224    0.000 /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/ToolShed/profiler.py:277(operation)
    35854    0.062    0.000    0.170    0.000 /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/ToolShed/approval.py:436(__init__)
    71714    0.166    0.000    0.166    0.000 {method '__exit__' of '_io._IOBase' objects}
    71711    0.129    0.000    0.129    0.000 {method 'split' of 'bytes' objects}
   107562    0.063    0.000    0.063    0.000 /usr/lib/python3.12/threading.py:124(RLock)
    35861    0.050    0.000    0.050    0.000 {built-in method builtins.max}
    71713    0.043    0.000    0.043    0.000 {built-in method time.time}
    35854    0.015    0.000    0.037    0.000 /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/ToolShed/approval.py:152(__init__)
    35854    0.014    0.000    0.035    0.000 /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/ToolShed/approval.py:254(__init__)
71732/71723    0.035    0.000    0.035    0.000 {built-in method __new__ of type object at 0xa43b40}



