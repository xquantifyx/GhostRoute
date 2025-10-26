#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Process Management Module

Handles process operations including starting, stopping, and monitoring.

Author: Gh0st
"""

import os
import signal
import subprocess
from pathlib import Path
from typing import Optional, List, Dict


class ProcessManager:
    """Manages system processes"""

    def __init__(self, pid_dir: Optional[Path] = None):
        """
        Initialize process manager

        Args:
            pid_dir: Directory to store PID files
        """
        self.pid_dir = pid_dir or Path.home() / ".ghostroute"
        self.pid_dir.mkdir(parents=True, exist_ok=True)

    def start_process(self, command: List[str], pid_name: str,
                     background: bool = True) -> Optional[int]:
        """
        Start a new process

        Args:
            command: Command and arguments to execute
            pid_name: Name for PID file
            background: Whether to run in background

        Returns:
            Process ID or None on error
        """
        try:
            if background:
                process = subprocess.Popen(
                    command,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    start_new_session=True
                )
            else:
                process = subprocess.Popen(command)

            # Save PID
            pid_file = self.pid_dir / f"{pid_name}.pid"
            with open(pid_file, 'w') as f:
                f.write(str(process.pid))

            return process.pid
        except Exception as e:
            print(f"Failed to start process: {e}")
            return None

    def stop_process(self, pid_name: str) -> bool:
        """
        Stop a process by PID name

        Args:
            pid_name: Name of PID file

        Returns:
            True if successful, False otherwise
        """
        pid = self.get_pid(pid_name)
        if not pid:
            return False

        try:
            os.kill(pid, signal.SIGTERM)
            # Remove PID file
            pid_file = self.pid_dir / f"{pid_name}.pid"
            if pid_file.exists():
                pid_file.unlink()
            return True
        except Exception as e:
            print(f"Failed to stop process: {e}")
            return False

    def get_pid(self, pid_name: str) -> Optional[int]:
        """
        Get PID from PID file

        Args:
            pid_name: Name of PID file

        Returns:
            Process ID or None
        """
        pid_file = self.pid_dir / f"{pid_name}.pid"
        if not pid_file.exists():
            return None

        try:
            with open(pid_file, 'r') as f:
                return int(f.read().strip())
        except Exception:
            return None

    def is_running(self, pid_name: str) -> bool:
        """
        Check if process is running

        Args:
            pid_name: Name of PID file

        Returns:
            True if running, False otherwise
        """
        pid = self.get_pid(pid_name)
        if not pid:
            return False

        try:
            os.kill(pid, 0)
            return True
        except OSError:
            return False

    def get_process_list(self, name_filter: Optional[str] = None) -> List[Dict]:
        """
        Get list of running processes

        Args:
            name_filter: Filter by process name

        Returns:
            List of process information dictionaries
        """
        processes = []
        try:
            result = subprocess.run(['ps', 'aux'], capture_output=True, text=True)
            for line in result.stdout.split('\n')[1:]:
                if name_filter and name_filter not in line:
                    continue
                parts = line.split(None, 10)
                if len(parts) >= 11:
                    processes.append({
                        'pid': int(parts[1]),
                        'cpu': parts[2],
                        'mem': parts[3],
                        'command': parts[10]
                    })
        except Exception as e:
            print(f"Failed to get process list: {e}")

        return processes
