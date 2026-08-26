import os
import shutil


def delete_session(session_path):
    """Delete a session folder (and all photos in it), if it exists."""
    if session_path and os.path.exists(session_path):
        shutil.rmtree(session_path)
        print("Deleted:", session_path)
        return True
    return False
