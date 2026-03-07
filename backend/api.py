import eel
import os
import threading
import locale
import winreg
import time
import subprocess

from .image_ops import (
    run_conversion,
    run_rename,
    run_dupes,
    apply_dupes_deletion_impl,
    log_msg,
    update_progress,
)
import backend.image_ops as image_ops


@eel.expose
def stop_operation():
    image_ops.cancel_flag = True


@eel.expose
def open_file(filepath):
    try:
        if os.path.exists(filepath):
            os.startfile(filepath)
    except Exception as e:
        print(f"Error opening file: {e}")


@eel.expose
def open_folder(filepath):
    try:
        if os.path.exists(filepath):
            subprocess.run(["explorer", "/select,", os.path.normpath(filepath)])
    except Exception as e:
        print(f"Error opening folder: {e}")


@eel.expose
def select_folder():
    import tkinter as tk
    from tkinter import filedialog

    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    folder = filedialog.askdirectory(title="Seleccionar Carpeta")
    root.destroy()
    return folder or ""


@eel.expose
def get_init_config():
    # Detect system language
    lang = "en"
    try:
        loc = locale.getdefaultlocale()[0]
        if loc and loc.lower().startswith("es"):
            lang = "es"
    except:
        pass

    # Detect Windows dark mode
    theme = "dark"
    try:
        registry = winreg.ConnectRegistry(None, winreg.HKEY_CURRENT_USER)
        key = winreg.OpenKey(
            registry, r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize"
        )
        value, _ = winreg.QueryValueEx(key, "AppsUseLightTheme")
        theme = "light" if value == 1 else "dark"
    except Exception:
        pass

    import sys

    is_production = hasattr(sys, "frozen") or hasattr(sys, "_MEIPASS")
    return {"lang": lang, "theme": theme, "is_production": is_production}


# Wrapper for async operations
def _run_async(func, args):
    start_time = time.time()
    eel.clearStatusPanel()()
    log_msg(
        {"en": "Starting operation...", "es": "Iniciando operación..."}, "text-color"
    )
    eel.setOperationState(True)()
    update_progress(0)
    image_ops.cancel_flag = False

    def task():
        try:
            stats = func(args)
            if not image_ops.cancel_flag:
                end_time = time.time()
                elapsed = end_time - start_time
                if elapsed >= 60:
                    mins, secs = divmod(int(elapsed), 60)
                    time_str_en = f"{mins}m {secs}s"
                    time_str_es = f"{mins}m {secs}s"
                elif elapsed >= 1:
                    time_str_en = f"{elapsed:.1f}s"
                    time_str_es = f"{elapsed:.1f}s"
                else:
                    ms = int(elapsed * 1000)
                    time_str_en = f"{ms}ms"
                    time_str_es = f"{ms}ms"

                log_msg(
                    {
                        "en": f"Operation finished in {time_str_en}",
                        "es": f"Operación finalizada en {time_str_es}",
                    },
                    "normal",
                )

                time_addon = {
                    "en": f"<br><br><b>Time taken:</b> {time_str_en}",
                    "es": f"<br><br><b>Tiempo en ejecución:</b> {time_str_es}",
                }

                if stats:
                    if isinstance(stats, dict) and "en" in stats and "es" in stats:
                        stats["en"] += time_addon["en"]
                        stats["es"] += time_addon["es"]
                    elif isinstance(stats, str):
                        stats += time_addon["en"]

                    eel.showCompletion(stats)()
                else:
                    eel.showCompletion(
                        {
                            "en": f"Operation complete!{time_addon['en']}",
                            "es": f"¡Operación completada!{time_addon['es']}",
                        }
                    )()
        except Exception as e:
            log_msg(f"Operation failed: {e}", "error")
        finally:
            if not image_ops.cancel_flag:
                update_progress(100)
            eel.setOperationState(False)()

    t = threading.Thread(target=task)
    t.start()
    return "Started"


@eel.expose
def start_convert(args):
    return _run_async(run_conversion, args)


@eel.expose
def start_rename(args):
    return _run_async(run_rename, args)


@eel.expose
def start_dupes(args):
    return _run_async(run_dupes, args)


@eel.expose
def apply_dupes_deletion(to_delete):
    return _run_async(apply_dupes_deletion_impl, to_delete)
