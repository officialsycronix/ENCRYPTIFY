import os
import time
import logging

logger = logging.getLogger(__name__)


def get_file_info(path: str) -> dict:
    info = {
        "exists": False,
        "name": "",
        "extension": "",
        "size": 0,
        "size_readable": "",
        "last_modified": "",
    }

    if not os.path.exists(path):
        logger.warning("File not found: %s", path)
        return info

    try:
        stat = os.stat(path)
        info["exists"] = True
        info["name"] = os.path.basename(path)
        _, ext = os.path.splitext(path)
        info["extension"] = ext if ext else "(no extension)"
        info["size"] = stat.st_size
        info["size_readable"] = _format_size(stat.st_size)
        info["last_modified"] = time.ctime(stat.st_mtime)
        logger.info("File info retrieved for %s", path)
    except PermissionError:
        logger.error("Permission denied reading %s", path)
    except Exception as e:
        logger.error("Error reading file info: %s", e)

    return info


def _format_size(size: int) -> str:
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024
    return f"{size:.2f} PB"


def secure_delete(path: str, passes: int = 3) -> bool:
    if not os.path.exists(path):
        logger.error("File not found for secure delete: %s", path)
        return False

    try:
        file_size = os.path.getsize(path)

        with open(path, "r+b") as f:
            for i in range(passes):
                f.seek(0)
                f.write(os.urandom(file_size))
                f.flush()
                os.fsync(f.fileno())
                logger.debug("Pass %d/%d completed for %s", i + 1, passes, path)

        os.remove(path)
        logger.info("File securely deleted: %s", path)
        return True

    except PermissionError:
        logger.error("Permission denied: %s", path)
        return False
    except Exception as e:
        logger.error("Secure delete failed: %s", e)
        return False
