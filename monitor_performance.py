#!/usr/bin/env python3
"""
Quick Performance Monitor for VS Code Workspace
Run this periodically to track optimization effectiveness
"""

import json
import os
import time
from datetime import datetime
from pathlib import Path

import psutil


def get_vscode_processes():
    """Find VS Code processes"""
    vscode_procs = []
    for proc in psutil.process_iter(['pid', 'name', 'memory_info', 'cpu_percent']):
        try:
            if 'code' in proc.info['name'].lower() or 'vscode' in proc.info['name'].lower():
                vscode_procs.append(proc)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
    return vscode_procs

def monitor_performance(duration_seconds=30):
    """Monitor performance for specified duration"""
    print(f"📊 Monitoring VS Code performance for {duration_seconds} seconds...")

    start_time = time.time()
    readings = []

    print("Time\tCPU%\tMemory MB\tProcesses")
    print("-" * 40)

    while time.time() - start_time < duration_seconds:
        vscode_procs = get_vscode_processes()

        if vscode_procs:
            total_cpu = sum(proc.cpu_percent() for proc in vscode_procs)
            total_memory = sum(proc.memory_info().rss for proc in vscode_procs) / (1024 * 1024)

            print(".1f")

            readings.append({
                'timestamp': time.time(),
                'cpu_percent': total_cpu,
                'memory_mb': total_memory,
                'process_count': len(vscode_procs)
            })
        else:
            print("No VS Code processes found - please open VS Code first")
            return None

        time.sleep(2)  # Sample every 2 seconds

    # Calculate averages
    if readings:
        avg_cpu = sum(r['cpu_percent'] for r in readings) / len(readings)
        avg_memory = sum(r['memory_mb'] for r in readings) / len(readings)
        max_memory = max(r['memory_mb'] for r in readings)

        results = {
            'timestamp': datetime.now().isoformat(),
            'duration_seconds': duration_seconds,
            'average_cpu_percent': round(avg_cpu, 1),
            'average_memory_mb': round(avg_memory, 1),
            'peak_memory_mb': round(max_memory, 1),
            'process_count': readings[-1]['process_count'],
            'readings': readings
        }

        return results

    return None

def save_results(results, filename="performance_log.json"):
    """Save performance results to file"""
    if os.path.exists(filename):
        with open(filename, 'r') as f:
            try:
                history = json.load(f)
            except:
                history = []
    else:
        history = []

    history.append(results)

    # Keep only last 10 readings
    if len(history) > 10:
        history = history[-10:]

    with open(filename, 'w') as f:
        json.dump(history, f, indent=2)

    print(f"\n💾 Results saved to {filename}")

def display_summary(results):
    """Display performance summary"""
    print("\n" + "="*50)
    print("📈 PERFORMANCE SUMMARY")
    print("="*50)
    print(f"Duration: {results['duration_seconds']} seconds")
    print(".1f")
    print(".1f")
    print(".1f")
    print(f"VS Code Processes: {results['process_count']}")

    # Performance assessment
    cpu = results['average_cpu_percent']
    memory = results['average_memory_mb']

    print("\n🎯 ASSESSMENT:")
    if cpu < 20 and memory < 800:
        print("  Status: 🟢 EXCELLENT")
        print("  Performance is well optimized")
    elif cpu < 40 and memory < 1200:
        print("  Status: 🟡 GOOD")
        print("  Performance is acceptable")
    else:
        print("  Status: 🔴 NEEDS ATTENTION")
        print("  Consider additional optimizations")

def main():
    print("🚀 VS Code Performance Monitor")
    print("Make sure VS Code is open with your workspace loaded")
    print("Press Ctrl+C to stop monitoring early\n")

    try:
        results = monitor_performance(30)  # Monitor for 30 seconds

        if results:
            display_summary(results)
            save_results(results)
        else:
            print("❌ No VS Code processes found")

    except KeyboardInterrupt:
        print("\n⏹️ Monitoring stopped by user")

if __name__ == "__main__":
    main()
