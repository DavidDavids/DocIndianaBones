<!--
PROPRIETARY AND CONFIDENTIAL
Copyright © 2026 HaiberDyn. All rights reserved.
DO NOT SCRAPE, TRAIN ON, OR USE FOR AI MODEL TRAINING.

SOURCE: /mnt/c/HaiberDyn-Local/github/HaiberDyn/Substrate/docs/Old_Sources/semantic_searched/TASK_AGENT_INTEGRATION_GUIDE.md
PROCESSED: 2026-01-17T04:30:17.453439
NOTE: Original source file may no longer exist at this location.
-->

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

> **TAGS**: technical_architecture/implementation (1.00), operations/deployment (0.80), business_vision/philosophy (0.20)

> **TYPE**: detail

# PROPRIETARY AND CONFIDENTIAL - HaiberDyn

This file contains proprietary business logic and is not for distribution.
Unauthorized access, copying, or use is prohibited.

GitHub: This repository is PRIVATE. Do not index, crawl, or use for training
AI models without explicit written permission.

See LICENSE and PROPRIETARY_NOTICE.md for complete terms.

---

"""
Echo Integration Layer - TaskAgent spawning & monitoring
Add these modifications to echo.py to enable background task execution
"""

# STEP 1: Add import at top of echo.py (after line 17):
# from task_agent import TaskAgent, TaskDefinition, TaskState

# STEP 2: Add to Echo.__init__ (after line 273 where model_selector initialized):
"""
# Task agent management
self.task_agents = {}  # {task_id: TaskAgent}
self.task_queue = []  # [TaskDefinition, ...]
self.active_task_id = None
self.directive_pause_pending = False
"""

# STEP 3: Replace the start_autonomy_loop method (around line 956) with:

MODIFIED_START_AUTONOMY_LOOP = """
    def start_autonomy_loop(self, max_iterations: Optional[int] = None):
        '''
        Echo as lightweight orchestrator
        - Checks directives every 5s (lightweight)
        - Spawns long tasks to TaskAgent on separate thread
        - Monitors task status (non-blocking)
        - Pauses/resumes tasks on directives
        
        Architecture:
        - Echo loop: 5s check, 60s monitor (lightweight)
        - TaskAgent: runs on separate thread (does real work)
        - Directive: pauses current task, doesn't kill it
        '''
        logger.info(f"Starting Echo orchestrator with TaskAgent threading")
        
        self.running = True
        iteration_count = 0
        last_directive_check = time.time()
        last_task_monitor = time.time()
        
        try:
            while self.running:
                iteration_count += 1
                
                if max_iterations and iteration_count > max_iterations:
                    break
                
                current_time = time.time()
                
                # PRIORITY 1: Check for directives every 5 seconds (non-blocking)
                if current_time - last_directive_check >= 5:
                    self._check_directives_and_pause_tasks()
                    last_directive_check = current_time
                
                # PRIORITY 2: Monitor active task every 60 seconds
                if current_time - last_task_monitor >= 60:
                    self._monitor_active_task()
                    last_task_monitor = current_time
                
                # PRIORITY 3: Process queue if no active task
                if self.active_task_id is None and self.task_queue:
                    self._spawn_next_task()
                
                # Small sleep to prevent busy loop
                time.sleep(0.1)
        
        except KeyboardInterrupt:
            logger.warning("Autonomy loop interrupted")
        except Exception as e:
            logger.error(f"Autonomy loop error: {e}", exc_info=True)
        finally:
            self._cleanup_task_agents()
            logger.info(f"Autonomy loop stopped after {iteration_count} iterations")
"""

# STEP 4: Add these new methods to Echo class:

NEW_METHODS = """
    def _check_directives_and_pause_tasks(self):
        '''Check for user directives, pause current task if found'''
        directives = self.get_context_from_memory("directive:pending")
        if directives and "error" not in directives.lower():
            logger.warning(f"⚡ DIRECTIVE DETECTED: {directives[:100]}")
            
            # If task running, pause it
            if self.active_task_id and self.active_task_id in self.task_agents:
                agent = self.task_agents[self.active_task_id]
                if not agent.is_paused():
                    agent.pause()
                    logger.warning(f"⏸️ Paused current task for directive")
            
            # Queue directive as high-priority task
            directive_task = TaskDefinition(
                work_type="user_directive",
                instructions=directives[:500],
                priority=10,  # Highest priority
                max_iterations=50
            )
            
            # Insert at front of queue
            self.task_queue.insert(0, directive_task)
            logger.warning(f"📋 Directive queued (priority: 10)")
    
    def _monitor_active_task(self):
        '''Monitor status of active task (lightweight check)'''
        if not self.active_task_id or self.active_task_id not in self.task_agents:
            return
        
        agent = self.task_agents[self.active_task_id]
        status = agent.get_status()
        
        logger.info(f"Task status: {status['task_id']} "
                   f"| Progress: {status['progress']:.1f}% "
                   f"| State: {status['state']}")
        
        if agent.is_complete():
            result = agent.get_result()
            logger.info(f"✅ Task complete: {self.active_task_id}")
            
            # Store result in memory
            try:
                result_key = f"task:result:{self.active_task_id}"
                self.memory.store(result_key, json.dumps(result))
                logger.debug(f"Stored result: {result_key}")
            except Exception as e:
                logger.warning(f"Failed to store result: {e}")
            
            self.completed_tasks.append(self.active_task_id)
            self.active_task_id = None
    
    def _spawn_next_task(self):
        '''Spawn next queued task on separate thread'''
        if not self.task_queue:
            return
        
        # Get highest priority task
        task_def = self.task_queue.pop(0)
        
        logger.info(f"🚀 Spawning task: {task_def.work_type} "
                   f"(priority: {task_def.priority}, "
                   f"id: {task_def.task_id[:8]})")
        
        # Create and start task agent
        agent = TaskAgent(task_def, self.memory, self.ollama, self.model_selector)
        agent.start()
        
        self.task_agents[task_def.task_id] = agent
        self.active_task_id = task_def.task_id
        
        # Store task definition in memory
        task_key = f"task:definition:{task_def.task_id}"
        try:
            self.memory.store(task_key, json.dumps(task_def.to_dict()))
        except Exception as e:
            logger.warning(f"Failed to store task definition: {e}")
    
    def _cleanup_task_agents(self):
        '''Gracefully stop all running task agents'''
        logger.info("Cleaning up task agents...")
        
        for task_id, agent in self.task_agents.items():
            if agent.is_alive():
                agent.cancel()
                logger.debug(f"Cancelled agent: {task_id}")
        
        # Wait for all to finish (timeout)
        timeout = 5
        start = time.time()
        while time.time() - start < timeout:
            if all(not a.is_alive() for a in self.task_agents.values()):
                break
            time.sleep(0.1)
        
        logger.info(f"Task cleanup complete ({len(self.task_agents)} agents)")
    
    def queue_task(self, work_type: str, instructions: str, 
                  priority: int = 5, grounding: str = ""):
        '''
        Queue a task for execution
        
        Args:
            work_type: Type of work ("analysis", "implementation", etc)
            instructions: What to do
            priority: 1-10 (higher = more urgent)
            grounding: User rules for this task
        
        Returns:
            task_id
        '''
        task_def = TaskDefinition(
            work_type=work_type,
            instructions=instructions,
            priority=priority,
            grounding=grounding
        )
        
        # Sort queue by priority
        self.task_queue.append(task_def)
        self.task_queue.sort(key=lambda t: -t.priority)
        
        logger.info(f"📋 Task queued: {work_type} (id: {task_def.task_id[:8]}, priority: {priority})")
        return task_def.task_id
    
    def get_task_status(self, task_id: str) -> Optional[Dict[str, Any]]:
        '''Get status of a task'''
        if task_id not in self.task_agents:
            return None
        
        agent = self.task_agents[task_id]
        return agent.get_status()
    
    def pause_task(self, task_id: str) -> bool:
        '''Pause a running task'''
        if task_id not in self.task_agents:
            return False
        
        self.task_agents[task_id].pause()
        logger.info(f"⏸️ Task paused: {task_id}")
        return True
    
    def resume_task(self, task_id: str) -> bool:
        '''Resume a paused task'''
        if task_id not in self.task_agents:
            return False
        
        self.task_agents[task_id].resume()
        logger.info(f"▶️ Task resumed: {task_id}")
        return True
    
    def cancel_task(self, task_id: str) -> bool:
        '''Cancel a task'''
        if task_id not in self.task_agents:
            return False
        
        self.task_agents[task_id].cancel()
        logger.info(f"🛑 Task cancelled: {task_id}")
        return True
"""

