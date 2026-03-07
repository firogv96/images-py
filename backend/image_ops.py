import os
import time
import hashlib
from datetime import datetime
from collections import defaultdict
import threading

import piexif
from PIL import Image
from pillow_heif import register_heif_opener
import imagehash
from send2trash import send2trash

register_heif_opener()

VALID_EXTENSIONS = {".jpg", ".jpeg", ".png", ".heic", ".webp", ".bmp", ".tiff", ".gif"}


def walk_directory(base_path, include_sub):
    if include_sub:
        for root, _, files in os.walk(base_path):
            for file in files:
                yield os.path.join(root, file)
    else:
        for f in os.listdir(base_path):
            full_path = os.path.join(base_path, f)
            if os.path.isfile(full_path):
                yield full_path


import re
import eel

cancel_flag = False


def check_cancel():
    if cancel_flag:
        log_msg(
            {
                "en": "Operation cancelled by user.",
                "es": "Operación detenida por el usuario.",
            },
            "warning",
        )
        return True
    return False


def log_msg(msg, level="info"):
    eel.addLog(msg, level)()


def update_progress(percent):
    eel.updateProgress(percent)()


def get_date_from_exif(path, date_format="%Y_%m_%d"):
    try:
        exif_dict = piexif.load(path)
        date_bytes = exif_dict["Exif"].get(piexif.ExifIFD.DateTimeOriginal)
        if date_bytes:
            dt = datetime.strptime(date_bytes.decode("utf-8"), "%Y:%m:%d %H:%M:%S")
            return dt.strftime(date_format)
    except Exception:
        pass
    return None


def has_valid_date_prefix(filename):
    name = os.path.basename(filename)
    m = re.match(r"^(\d{4})([-._])(\d{2})\2(\d{2})(?!\d)", name)
    if m:
        try:
            datetime.strptime(f"{m.group(1)}{m.group(3)}{m.group(4)}", "%Y%m%d")
            return True
        except ValueError:
            return False
    m2 = re.match(r"^(\d{8})", name)
    if m2:
        try:
            datetime.strptime(m2.group(1), "%Y%m%d")
            return True
        except ValueError:
            return False
    return False


# ----------------------------
# LOGIC
# ----------------------------


def run_conversion(args):
    folder = args.get("folder")
    subfolders = args.get("subfolders")
    del_orig = args.get("delOriginal", False)
    do_rename = args.get("rename", False)
    date_format = args.get("dateFormat", "%Y_%m_%d")

    files_to_process = [
        f for f in walk_directory(folder, subfolders) if f.lower().endswith(".heic")
    ]
    total = len(files_to_process)

    if total == 0:
        msg = {
            "en": "No HEIC files found in the selected folder.",
            "es": "No se encontraron archivos HEIC en la carpeta seleccionada.",
        }
        log_msg(msg, "warning")
        return msg

    log_msg(
        {
            "en": f"Processing {total} HEIC files...",
            "es": f"Procesando {total} archivos HEIC...",
        },
        "text-color",
    )
    count = 0

    for idx, path in enumerate(files_to_process):
        if check_cancel():
            break
        try:
            name = os.path.basename(path)
            with Image.open(path) as img:
                exif_data = img.info.get("exif")
                base, _ = os.path.splitext(path)

                # Default target filename
                target_filename = base + ".jpg"

                if do_rename:
                    if has_valid_date_prefix(name):
                        log_msg(
                            {
                                "en": f"Converting only (already has date): <span style='color: var(--text-color)'>{name}</span>",
                                "es": f"Solo convirtiendo (ya tiene fecha): <span style='color: var(--text-color)'>{name}</span>",
                            },
                            "info",
                        )
                        target_filename = os.path.join(
                            os.path.dirname(path),
                            f"{os.path.basename(base)}.jpg",
                        )
                    else:
                        date_prefix = get_date_from_exif(path, date_format)
                        if date_prefix:
                            log_msg(
                                {
                                    "en": f"Converting and renaming (using EXIF): <span style='color: var(--text-color)'>{name}</span>",
                                    "es": f"Convirtiendo y renombrando (usando datos EXIF): <span style='color: var(--text-color)'>{name}</span>",
                                },
                                "info",
                            )
                        else:
                            ts = os.path.getctime(path)
                            date_prefix = datetime.fromtimestamp(ts).strftime(
                                date_format
                            )
                            log_msg(
                                {
                                    "en": f"Converting and renaming (using creation date): <span style='color: var(--text-color)'>{name}</span>",
                                    "es": f"Convirtiendo y renombrando (usando fecha de creación): <span style='color: var(--text-color)'>{name}</span>",
                                },
                                "info",
                            )

                        target_filename = os.path.join(
                            os.path.dirname(path),
                            f"{date_prefix}_{os.path.basename(base)}.jpg",
                        )
                else:
                    log_msg(
                        {
                            "en": f"Converting: <span style='color: var(--text-color)'>{name}</span>",
                            "es": f"Convirtiendo: <span style='color: var(--text-color)'>{name}</span>",
                        },
                        "info",
                    )

                if exif_data:
                    img.save(target_filename, "JPEG", exif=exif_data)
                else:
                    img.save(target_filename, "JPEG")

                count += 1
                log_msg(
                    {
                        "en": f"Saved: {os.path.basename(target_filename)}",
                        "es": f"Guardado: {os.path.basename(target_filename)}",
                    },
                    "success",
                )

                if del_orig:
                    try:
                        send2trash(os.path.abspath(path))
                        name = os.path.basename(path)
                        log_msg(
                            {
                                "en": f"Moved to Trash: {name}",
                                "es": f"Movido a la Papelera: {name}",
                            },
                            "warning",
                        )
                    except Exception as e:
                        log_msg(f"Error moving to Trash: {e}", "error")

        except Exception as e:
            log_msg(f"Error converting {path}: {e}", "error")

        update_progress(((idx + 1) / total) * 100)

    log_msg(
        {
            "en": f"Conversion complete! Processed {count} files.",
            "es": f"¡Conversión completada! Se procesaron {count} archivos.",
        },
        "success",
    )
    msg = {
        "en": f"<b>Conversion complete!</b><br>Processed {count} files.",
        "es": f"<b>¡Conversión completada!</b><br>Se procesaron {count} archivos.",
    }
    return msg


def run_rename(args):
    folder = args.get("folder")
    subfolders = args.get("subfolders")
    date_format = args.get("dateFormat", "%Y_%m_%d")

    files_to_process = [
        f
        for f in walk_directory(folder, subfolders)
        if os.path.splitext(f)[1].lower() in VALID_EXTENSIONS
    ]
    total = len(files_to_process)

    if total == 0:
        msg = {
            "en": "No valid images found for renaming.",
            "es": "No se encontraron imágenes válidas para renombrar.",
        }
        log_msg(msg, "warning")
        return msg

    count = 0
    for idx, path in enumerate(files_to_process):
        if check_cancel():
            break
        try:
            filename = os.path.basename(path)
            if has_valid_date_prefix(filename):
                log_msg(
                    {
                        "en": f"Skipping (already valid): <span style='color: var(--text-muted)'>{filename}</span>",
                        "es": f"Saltando (ya tiene fecha): <span style='color: var(--text-muted)'>{filename}</span>",
                    },
                    "muted",
                )
            else:
                date_prefix = get_date_from_exif(path, date_format)
                if date_prefix:
                    log_msg(
                        {
                            "en": f"Renaming (using EXIF): <span style='color: var(--text-color)'>{filename}</span>",
                            "es": f"Renombrando (usando datos EXIF): <span style='color: var(--text-color)'>{filename}</span>",
                        },
                        "info",
                    )
                else:
                    ts = os.path.getctime(path)
                    date_prefix = datetime.fromtimestamp(ts).strftime(date_format)
                    log_msg(
                        {
                            "en": f"Renaming (using creation date): <span style='color: var(--text-color)'>{filename}</span>",
                            "es": f"Renombrando (usando fecha de creación): <span style='color: var(--text-color)'>{filename}</span>",
                        },
                        "info",
                    )

                new_path = os.path.join(
                    os.path.dirname(path), f"{date_prefix}_{filename}"
                )
                os.rename(path, new_path)
                count += 1
                log_msg(
                    {
                        "en": f"Renamed to: {os.path.basename(new_path)}",
                        "es": f"Renombrado a: {os.path.basename(new_path)}",
                    },
                    "success",
                )

        except Exception as e:
            log_msg(f"Error renaming {path}: {e}", "error")

        update_progress(((idx + 1) / total) * 100)

    log_msg(
        {
            "en": f"Rename complete! Total verified: {total} | Renamed: {count}",
            "es": f"¡Renombrado completado! Total verificados: {total} | Renombrados: {count}",
        },
        "success",
    )
    msg = {
        "en": f"<b>Rename complete!</b><br>Total verified: {total}<br>Renamed: {count}",
        "es": f"<b>¡Renombrado completado!</b><br>Total verificados: {total}<br>Renombrados: {count}",
    }
    return msg


def get_file_stats(path):
    st = os.stat(path)
    res = "Unknown"
    thumb_b64 = ""
    try:
        with Image.open(path) as img:
            res = f"{img.width}x{img.height}"
            img.thumbnail((150, 150))
            if img.mode not in ("RGB", "RGBA"):
                img = img.convert("RGB")
            import io
            import base64

            stream = io.BytesIO()
            img.save(stream, format="JPEG", quality=75)
            thumb_b64 = "data:image/jpeg;base64," + base64.b64encode(
                stream.getvalue()
            ).decode("utf-8")
    except:
        pass

    return {
        "path": path,
        "name": os.path.basename(path),
        "size": st.st_size,
        "created": datetime.fromtimestamp(st.st_ctime).strftime("%Y-%m-%d %H:%M:%S"),
        "mtime": st.st_mtime,
        "resolution": res,
        "mark_delete": False,
        "thumb_b64": thumb_b64,
    }


def run_dupes(args):
    folder = args.get("folder")
    subfolders = args.get("subfolders")
    method = args.get("method", "visual")
    threshold = args.get("threshold", 10)
    action = args.get("action", "manual")

    files = [
        f
        for f in walk_directory(folder, subfolders)
        if os.path.splitext(f)[1].lower() in VALID_EXTENSIONS
    ]
    total = len(files)

    if total == 0:
        msg = {
            "en": "No image files found in the selected folder.",
            "es": "No se encontraron archivos de imagen en la carpeta.",
        }
        log_msg(msg, "warning")
        return msg

    log_msg(
        {
            "en": f"Scanning {total} files using '{method}'...",
            "es": f"Escaneando {total} archivos usando el método '{method}'...",
        },
        "text-color",
    )

    groups = defaultdict(list)
    for idx, path in enumerate(files):
        if check_cancel():
            break
        try:
            if method == "exact":
                h = hashlib.sha256()
                with open(path, "rb") as f:
                    for chunk in iter(lambda: f.read(8192), b""):
                        h.update(chunk)
                val = h.hexdigest()
                groups[val].append(path)
            elif method == "visual":
                try:
                    with Image.open(path) as img:
                        ph = imagehash.phash(img)

                    found = False
                    for ex_hash in groups.keys():
                        if ph - ex_hash <= threshold:
                            groups[ex_hash].append(path)
                            found = True
                            break
                    if not found:
                        groups[ph].append(path)
                except Exception as eval_e:
                    # Could not open image or compute hash, ignore
                    pass
            elif method == "name":
                groups[os.path.basename(path)].append(path)

        except Exception as e:
            log_msg(f"Error reading {path}: {e}", "error")

        update_progress(((idx + 1) / total) * 100)

    # Filter out singles
    dupe_groups = {k: v for k, v in groups.items() if len(v) > 1}

    if not dupe_groups or cancel_flag:
        if not cancel_flag:
            msg = {
                "en": "<b>No duplicates found.</b>",
                "es": "<b>No se encontraron duplicados.</b>",
            }
            log_msg(
                {"en": "No duplicates found.", "es": "No se encontraron duplicados."},
                "success",
            )
            eel.showDupesResults([], msg)()
            return msg
        eel.showDupesResults([])()
        return None

    log_msg(
        {
            "en": f"Found {len(dupe_groups)} duplicate groups.",
            "es": f"Se encontraron {len(dupe_groups)} grupos de duplicados.",
        },
        "info",
    )

    result_groups = []

    for key, paths in dupe_groups.items():
        stats = [get_file_stats(p) for p in paths]

        # Determine which to keep based on 'action'
        if action != "manual":
            if action == "keep_largest":
                keeper = max(stats, key=lambda x: x["size"])
            elif action == "keep_newest":
                keeper = max(stats, key=lambda x: x["mtime"])
            elif action == "keep_oldest":
                keeper = min(stats, key=lambda x: x["mtime"])
            elif action == "keep_highest_res":

                def res_val(r):
                    if r == "Unknown":
                        return 0
                    p = r.split("x")
                    return int(p[0]) * int(p[1]) if len(p) == 2 else 0

                keeper = max(stats, key=lambda x: res_val(x["resolution"]))
            else:
                keeper = None

            if keeper:
                for s in stats:
                    if s["path"] != keeper["path"]:
                        s["mark_delete"] = True

        result_groups.append({"key": str(key), "items": stats})

    # We don't need json.dumps, Eel handles serialisation
    eel.showDupesResults(result_groups)()

    msg = {
        "en": f"<b>Scan complete!</b><br>Found {len(dupe_groups)} duplicate groups.",
        "es": f"<b>¡Escaneo completado!</b><br>Se encontraron {len(dupe_groups)} grupos de duplicados.",
    }
    return msg


def apply_dupes_deletion_impl(to_delete):
    total = len(to_delete)
    if total == 0:
        msg = {
            "en": "No files selected to delete.",
            "es": "No se seleccionaron archivos para eliminar.",
        }
        log_msg(msg, "warning")
        return msg

    count = 0
    for idx, path in enumerate(to_delete):
        try:
            send2trash(os.path.abspath(path))
            log_msg(f"Moved to Trash: {os.path.basename(path)}", "warning")
            count += 1
        except Exception as e:
            log_msg(f"Error moving to Trash: {e}", "error")
        update_progress(((idx + 1) / total) * 100)

    log_msg(
        {
            "en": f"Deletion complete! Deleted {count}/{total} files.",
            "es": f"¡Eliminación completada! Se eliminaron {count}/{total} archivos.",
        },
        "success",
    )
    msg = {
        "en": f"<b>Deletion complete!</b><div id='dup-stats'><div class='dup-stats-badge'>🖼️ Duplicates processed: <b id='info'>{total}</b></div><div class='dup-stats-badge'>🗑️ Deleted successfully: <b id='warning'>{count}</b></div><div class='dup-stats-badge'>⛔ Errors: <b id='error'>{total - count}</b></div></div>",
        "es": f"<b>¡Eliminación completada!</b><div id='dup-stats'><div class='dup-stats-badge'>🖼️ Duplicados procesados: <b id='info'>{total}</b></div><div class='dup-stats-badge'>🗑️ Eliminados correctamente: <b id='warning'>{count}</b></div><div class='dup-stats-badge'>⛔ Errores: <b id='error'>{total - count}</b></div></div>",
    }
    eel.showDupesResults([], msg)()  # clears the list and shows stats
    return msg
