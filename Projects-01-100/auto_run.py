import os
import subprocess
import sys
import threading
import time

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from colorama import just_fix_windows_console, Fore, Style

# Enable colours in Windows PowerShell
just_fix_windows_console()

# Folder containing this watcher
WATCH_FOLDER = os.path.dirname(os.path.abspath(__file__))

timer = None
timer_lock = threading.Lock()
pending_file = None


class MyHandler(FileSystemEventHandler):

    def on_modified(self, event):
        self.check_file(event)

    def on_created(self, event):
        self.check_file(event)

    def check_file(self, event):
        global timer, pending_file

        if event.is_directory:
            return

        file_path = os.path.abspath(event.src_path)

        # Only watch Python files
        if not file_path.lower().endswith(".py"):
            return

        # Ignore auto_run.py itself
        if os.path.basename(file_path).lower() == "auto_run.py":
            return

        with timer_lock:

            if timer is not None:
                timer.cancel()

            pending_file = file_path

            timer = threading.Timer(1.0, self.run_file)
            timer.daemon = True
            timer.start()

    def run_file(self):
        global pending_file

        with timer_lock:
            file_to_run = pending_file

        if file_to_run is None:
            return

        file_name = os.path.basename(file_to_run)

        print(Fore.YELLOW + "\nFile changed: " + file_name + Style.RESET_ALL)
        print(Fore.GREEN + "Running program...\n" + Style.RESET_ALL)

        try:
            print(Fore.CYAN, end="")

            subprocess.run(
                [sys.executable, file_to_run],
                cwd=WATCH_FOLDER
            )

        finally:
            print(Style.RESET_ALL)

        print(Fore.MAGENTA + "\nProgram finished!" + Style.RESET_ALL)
        print("\n" * 2)


# Start file watcher
observer = Observer()
observer.schedule(MyHandler(), WATCH_FOLDER, recursive=False)
observer.start()

print(
    Fore.CYAN
    + "Watching all Python files... Save your file to run it."
    + Style.RESET_ALL
)

try:
    while True:
        time.sleep(1)

except KeyboardInterrupt:

    with timer_lock:
        if timer is not None:
            timer.cancel()

    observer.stop()

observer.join()

print(Fore.RED + "\nWatcher stopped." + Style.RESET_ALL)