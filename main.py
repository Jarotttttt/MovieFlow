import ctypes
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed

import customtkinter as ctk

from config import APP_ID, APP_NAME, APP_VERSION
from core import AccountCreator, DriverManager
from ui import AppUI

# Set AppUserModelID so Windows taskbar displays custom icon properly
try:
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(APP_ID)
except Exception:
    pass


class MovieFlowApp:
    """Main application controller for Movie Flow AI."""

    def __init__(self):
        self.window = ctk.CTk()
        self.driver_manager = DriverManager()
        self.account_creator = AccountCreator(self.driver_manager)

        self.running = False
        self.ui = AppUI(
            self.window,
            APP_NAME,
            APP_VERSION,
            on_start=self._start,
            on_stop=self._stop,
        )

        # Handle window close event cleanly
        self.window.protocol("WM_DELETE_WINDOW", self._on_close)

    def _start(self):
        """Start parallel account creation process."""
        if self.running:
            return

        try:
            target_count = int(self.ui.count_var.get().strip())
            if target_count < 1:
                target_count = 1
        except Exception:
            target_count = 3
            self.ui.count_var.set("3")

        self.running = True
        self.ui.start_btn.configure(state="disabled")
        self.ui.stop_btn.configure(state="normal")
        self.ui.status_text.set("BERJALAN")
        self.ui.status_badge.configure(text_color="#06B6D4")

        self.ui.stat_target.configure(text=str(target_count))
        self.ui.stat_ok.configure(text="0")
        self.ui.stat_fail.configure(text="0")

        self.ui.log(f"Memulai pembuatan {target_count} akun secara paralel...")

        worker_thread = threading.Thread(
            target=self._run_parallel,
            args=(target_count,),
            daemon=True,
        )
        worker_thread.start()

    def _stop(self):
        """Request immediate stop and cleanup active browsers."""
        if not self.running:
            return

        self.running = False
        self.ui.status_text.set("MENGHENTIKAN...")
        self.ui.status_badge.configure(text_color="#EF4444")
        self.ui.stop_btn.configure(state="disabled")
        self.ui.log("Menghentikan seluruh proses & menutup browser aktif...")

        # Run close in a separate thread so UI does not freeze
        threading.Thread(target=self._cleanup_and_reset, daemon=True).start()

    def _cleanup_and_reset(self):
        """Close drivers and restore UI state."""
        self.driver_manager.close_all()
        self.window.after(0, lambda: self._reset_ui("DIHENTIKAN"))
        self.window.after(0, lambda: self.ui.log("Seluruh browser aktif berhasil ditutup."))

    def _reset_ui(self, status: str):
        """Reset buttons and status badge in main thread."""
        self.ui.start_btn.configure(state="normal")
        self.ui.stop_btn.configure(state="disabled")
        self.ui.status_text.set(status)
        self.ui.status_badge.configure(text_color="#FAFAFA")

    def _run_parallel(self, target_count: int):
        """Execute account creation workers inside thread pool."""
        success_count = 0
        fail_count = 0
        stats_lock = threading.Lock()

        def safe_log(message: str):
            self.window.after(0, self.ui.log, message)

        def stop_checker() -> bool:
            return not self.running

        with ThreadPoolExecutor(max_workers=target_count) as executor:
            futures = {}
            for i in range(1, target_count + 1):
                if stop_checker():
                    break
                task = executor.submit(
                    self.account_creator.create,
                    index=i,
                    log=safe_log,
                    stop_check=stop_checker,
                )
                futures[task] = i

            for future in as_completed(futures):
                idx = futures[future]
                try:
                    is_success = bool(future.result())
                except Exception as err:
                    safe_log(f"[{idx}] Exception: {err}")
                    is_success = False

                with stats_lock:
                    if is_success:
                        success_count += 1
                    else:
                        fail_count += 1

                    cur_ok = success_count
                    cur_fail = fail_count

                    self.window.after(
                        0,
                        lambda ok=cur_ok, fl=cur_fail: (
                            self.ui.stat_ok.configure(text=str(ok)),
                            self.ui.stat_fail.configure(text=str(fl)),
                        ),
                    )

        self.running = False
        final_status = "SELESAI" if not stop_checker() else "DIHENTIKAN"
        self.window.after(0, lambda: self._reset_ui(final_status))
        self.window.after(
            0,
            lambda: self.ui.log(
                f"Batch selesai. Berhasil: {success_count} | Gagal: {fail_count}"
            ),
        )

    def _on_close(self):
        """Handle application exit gracefully."""
        self.running = False
        try:
            self.driver_manager.close_all()
        except Exception:
            pass
        self.window.destroy()

    def run(self):
        """Start CustomTkinter main event loop."""
        self.window.mainloop()


if __name__ == "__main__":
    app = MovieFlowApp()
    app.run()
