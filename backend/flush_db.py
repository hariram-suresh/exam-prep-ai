import shutil
import os
import stat
import time


DB_PATH = "chroma_db"


def remove_readonly(func, path, _):

    os.chmod(path, stat.S_IWRITE)

    func(path)


try:

    if os.path.exists(DB_PATH):

        # Wait briefly for locks to release
        time.sleep(2)

        shutil.rmtree(
            DB_PATH,
            onerror=remove_readonly
        )

        print(
            "ChromaDB flushed successfully."
        )

    else:

        print("No ChromaDB found.")

except Exception as e:

    print(
        f"Failed to flush DB: {e}"
    )