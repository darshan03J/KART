"""
KART / FRIDAY
MEMORY MANAGER
Stable compatibility version

Supported functions:
    remember()
    recall()
    get_all_memories()
    get_memories()
    search_memory()
    search_memories()
    forget_memory()
    clear_memory()
    set_user_info()
    get_user_info()
    set_preference()
    get_preference()
    add_note()
    get_notes()
    create_file()
    read_file()
    write_file()
    open_website()
    memory_command()
    run_command()
"""

import json
import os
import re
import subprocess
import datetime
from pathlib import Path


# ============================================================
# PATHS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
MEMORY_FILE = BASE_DIR / "memory.json"


# ============================================================
# DEFAULT MEMORY
# ============================================================

def default_memory():
    return {
        "memories": [],
        "user": {},
        "preferences": {},
        "notes": [],
        "created_at": datetime.datetime.now().isoformat()
    }


# ============================================================
# ENSURE MEMORY FILE
# ============================================================

def ensure_memory_file():
    try:
        BASE_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        if not MEMORY_FILE.exists():
            with open(
                MEMORY_FILE,
                "w",
                encoding="utf-8"
            ) as file:
                json.dump(
                    default_memory(),
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            return True

        try:
            with open(
                MEMORY_FILE,
                "r",
                encoding="utf-8"
            ) as file:
                data = json.load(file)

            if not isinstance(data, dict):
                raise ValueError(
                    "Invalid memory format"
                )

        except Exception:

            backup_file = MEMORY_FILE.with_suffix(
                ".json.backup"
            )

            try:
                if backup_file.exists():
                    backup_file.unlink()

                MEMORY_FILE.rename(
                    backup_file
                )
            except Exception:
                pass

            with open(
                MEMORY_FILE,
                "w",
                encoding="utf-8"
            ) as file:
                json.dump(
                    default_memory(),
                    file,
                    indent=4,
                    ensure_ascii=False
                )

        return True

    except Exception as error:
        print(
            f"[MEMORY INIT ERROR] {error}"
        )
        return False


# ============================================================
# LOAD MEMORY
# ============================================================

def load_memory():

    try:
        ensure_memory_file()

        with open(
            MEMORY_FILE,
            "r",
            encoding="utf-8"
        ) as file:
            data = json.load(file)

        if not isinstance(data, dict):
            data = default_memory()

        data.setdefault(
            "memories",
            []
        )

        data.setdefault(
            "user",
            {}
        )

        data.setdefault(
            "preferences",
            {}
        )

        data.setdefault(
            "notes",
            []
        )

        return data

    except Exception as error:

        print(
            f"[MEMORY LOAD ERROR] {error}"
        )

        return default_memory()


# ============================================================
# SAVE MEMORY
# ============================================================

def save_memory(data):

    try:

        if not isinstance(data, dict):
            return False

        data.setdefault(
            "memories",
            []
        )

        data.setdefault(
            "user",
            {}
        )

        data.setdefault(
            "preferences",
            {}
        )

        data.setdefault(
            "notes",
            []
        )

        temporary_file = MEMORY_FILE.with_suffix(
            ".tmp"
        )

        with open(
            temporary_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4,
                ensure_ascii=False
            )

        os.replace(
            temporary_file,
            MEMORY_FILE
        )

        return True

    except Exception as error:

        print(
            f"[MEMORY SAVE ERROR] {error}"
        )

        return False


# ============================================================
# REMEMBER
# ============================================================

def remember(text):

    if text is None:
        return False

    text = str(text).strip()

    if not text:
        return False

    try:

        data = load_memory()

        memories = data.setdefault(
            "memories",
            []
        )

        for memory in memories:

            if isinstance(
                memory,
                dict
            ):
                existing_text = str(
                    memory.get(
                        "text",
                        ""
                    )
                )
            else:
                existing_text = str(
                    memory
                )

            if (
                existing_text.lower()
                == text.lower()
            ):
                return True

        memories.append(
            {
                "text": text,
                "timestamp":
                    datetime.datetime.now().isoformat()
            }
        )

        return save_memory(
            data
        )

    except Exception as error:

        print(
            f"[MEMORY ERROR] {error}"
        )

        return False


# ============================================================
# RECALL
# ============================================================

def recall(query=None):

    try:

        data = load_memory()

        memories = data.get(
            "memories",
            []
        )

        if query is None:
            return memories

        query = str(
            query
        ).strip().lower()

        if not query:
            return memories

        results = []

        for memory in memories:

            if isinstance(
                memory,
                dict
            ):
                text = str(
                    memory.get(
                        "text",
                        ""
                    )
                )
            else:
                text = str(
                    memory
                )

            if query in text.lower():
                results.append(
                    memory
                )

        return results

    except Exception as error:

        print(
            f"[MEMORY RECALL ERROR] {error}"
        )

        return []


# ============================================================
# GET ALL MEMORIES
# ============================================================

def get_all_memories():

    try:

        data = load_memory()

        return data.get(
            "memories",
            []
        )

    except Exception as error:

        print(
            f"[GET ALL MEMORIES ERROR] {error}"
        )

        return []


# ============================================================
# GET MEMORIES
# ============================================================

def get_memories():

    return get_all_memories()


# ============================================================
# SEARCH MEMORY - SINGULAR
# ============================================================

def search_memory(query):

    if not query:
        return []

    return recall(
        query
    )


# ============================================================
# SEARCH MEMORIES - PLURAL
# ============================================================

def search_memories(query):

    """
    Compatibility function for kart.py.

    Example:
        search_memories("robotics")
    """

    if not query:
        return []

    return recall(
        query
    )


# ============================================================
# FORGET MEMORY
# ============================================================

def forget_memory(query):

    if not query:
        return False

    query = str(
        query
    ).strip().lower()

    if not query:
        return False

    try:

        data = load_memory()

        memories = data.get(
            "memories",
            []
        )

        remaining = []
        removed = False

        for memory in memories:

            if isinstance(
                memory,
                dict
            ):
                text = str(
                    memory.get(
                        "text",
                        ""
                    )
                )
            else:
                text = str(
                    memory
                )

            if query in text.lower():
                removed = True
            else:
                remaining.append(
                    memory
                )

        data["memories"] = remaining

        save_memory(
            data
        )

        return removed

    except Exception as error:

        print(
            f"[FORGET ERROR] {error}"
        )

        return False


# ============================================================
# CLEAR MEMORY
# ============================================================

def clear_memory():

    try:

        data = load_memory()

        data["memories"] = []

        return save_memory(
            data
        )

    except Exception as error:

        print(
            f"[CLEAR MEMORY ERROR] {error}"
        )

        return False


# ============================================================
# USER INFORMATION
# ============================================================

def set_user_info(
    key,
    value
):

    if not key:
        return False

    try:

        data = load_memory()

        data.setdefault(
            "user",
            {}
        )

        data["user"][
            str(key)
        ] = value

        return save_memory(
            data
        )

    except Exception as error:

        print(
            f"[USER INFO ERROR] {error}"
        )

        return False


def get_user_info(
    key=None
):

    try:

        data = load_memory()

        user = data.get(
            "user",
            {}
        )

        if key is None:
            return user

        return user.get(
            str(key)
        )

    except Exception as error:

        print(
            f"[USER INFO ERROR] {error}"
        )

        return None


# ============================================================
# PREFERENCES
# ============================================================

def set_preference(
    key,
    value
):

    if not key:
        return False

    try:

        data = load_memory()

        data.setdefault(
            "preferences",
            {}
        )

        data["preferences"][
            str(key)
        ] = value

        return save_memory(
            data
        )

    except Exception as error:

        print(
            f"[PREFERENCE ERROR] {error}"
        )

        return False


def get_preference(
    key=None
):

    try:

        data = load_memory()

        preferences = data.get(
            "preferences",
            {}
        )

        if key is None:
            return preferences

        return preferences.get(
            str(key)
        )

    except Exception as error:

        print(
            f"[PREFERENCE ERROR] {error}"
        )

        return None


# ============================================================
# NOTES
# ============================================================

def add_note(text):

    if not text:
        return False

    try:

        data = load_memory()

        notes = data.setdefault(
            "notes",
            []
        )

        notes.append(
            {
                "text": str(
                    text
                ).strip(),

                "timestamp":
                    datetime.datetime.now().isoformat()
            }
        )

        return save_memory(
            data
        )

    except Exception as error:

        print(
            f"[NOTE ERROR] {error}"
        )

        return False


def get_notes():

    try:

        data = load_memory()

        return data.get(
            "notes",
            []
        )

    except Exception:
        return []


# ============================================================
# CREATE FILE
# ============================================================

def create_file(command):

    if not command:
        return None

    command = str(
        command
    ).strip()

    patterns = [
        r"(?:create|make)"
        r"\s+(?:a\s+)?file"
        r"\s+(?:called\s+|named\s+)?"
        r"[\"']?(.+?)[\"']?$"
    ]

    filename = None

    for pattern in patterns:

        match = re.search(
            pattern,
            command,
            re.IGNORECASE
        )

        if match:

            filename = (
                match.group(1)
                .strip()
            )

            break

    if not filename:
        return "Please tell me the file name."

    filename = filename.rstrip(
        "."
    )

    filename = Path(
        filename
    ).name

    if not filename:
        return "Invalid file name."

    file_path = (
        PROJECT_DIR /
        filename
    )

    try:

        if file_path.exists():

            return (
                f"File already exists: "
                f"{filename}"
            )

        file_path.touch()

        return (
            f"Created file: "
            f"{filename}"
        )

    except Exception as error:

        return (
            f"Could not create file: "
            f"{error}"
        )


# ============================================================
# READ FILE
# ============================================================

def read_file(filename):

    if not filename:
        return None

    filename = Path(
        str(filename)
    ).name

    file_path = (
        PROJECT_DIR /
        filename
    )

    if not file_path.exists():
        return None

    try:

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:

            return file.read()

    except Exception as error:

        return (
            f"Error reading file: "
            f"{error}"
        )


# ============================================================
# WRITE FILE
# ============================================================

def write_file(
    filename,
    content
):

    if not filename:
        return False

    filename = Path(
        str(filename)
    ).name

    file_path = (
        PROJECT_DIR /
        filename
    )

    try:

        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                str(content)
            )

        return True

    except Exception as error:

        print(
            f"[WRITE FILE ERROR] {error}"
        )

        return False


# ============================================================
# OPEN WEBSITE
# ============================================================

def open_website(url):

    if not url:
        return False

    try:

        if not url.startswith(
            (
                "http://",
                "https://"
            )
        ):

            url = (
                "https://" +
                url
            )

        subprocess.Popen(
            [
                "open",
                url
            ],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        return True

    except Exception as error:

        print(
            f"[WEBSITE ERROR] {error}"
        )

        return False


# ============================================================
# MEMORY COMMAND
# ============================================================

def memory_command(command):

    if not command:
        return None

    command = str(
        command
    ).strip()

    lower = command.lower()

    # --------------------------------------------------------
    # REMEMBER
    # --------------------------------------------------------

    remember_patterns = [
        r"^remember\s+that\s+(.+)",
        r"^remember\s+(.+)",
        r"^memorize\s+(.+)",
        r"^save\s+to\s+memory\s+(.+)"
    ]

    for pattern in remember_patterns:

        match = re.match(
            pattern,
            command,
            re.IGNORECASE
        )

        if match:

            text = (
                match.group(1)
                .strip()
            )

            if remember(text):

                return (
                    "I'll remember that: "
                    f"{text}"
                )

            return (
                "I couldn't save "
                "that memory."
            )

    # --------------------------------------------------------
    # RECALL
    # --------------------------------------------------------

    if (
        "what do you remember"
        in lower
        or "show memories"
        in lower
        or lower == "memory"
        or lower == "recall"
    ):

        memories = (
            get_all_memories()
        )

        if not memories:

            return (
                "I don't have "
                "any memories yet."
            )

        output = [
            "Here's what I remember:"
        ]

        for index, memory in enumerate(
            memories,
            start=1
        ):

            if isinstance(
                memory,
                dict
            ):
                text = memory.get(
                    "text",
                    ""
                )
            else:
                text = str(
                    memory
                )

            output.append(
                f"{index}. {text}"
            )

        return "\n".join(
            output
        )

    # --------------------------------------------------------
    # FORGET
    # --------------------------------------------------------

    forget_patterns = [
        r"^forget\s+that\s+(.+)",
        r"^forget\s+(.+)",
        r"^delete\s+memory\s+(.+)"
    ]

    for pattern in forget_patterns:

        match = re.match(
            pattern,
            command,
            re.IGNORECASE
        )

        if match:

            query = (
                match.group(1)
                .strip()
            )

            if forget_memory(
                query
            ):

                return (
                    "I forgot the "
                    f"memory matching {query}."
                )

            return (
                "I couldn't find "
                "that memory."
            )

    # --------------------------------------------------------
    # CLEAR
    # --------------------------------------------------------

    if (
        "clear all memory"
        in lower
        or "delete all memory"
        in lower
    ):

        if clear_memory():

            return (
                "All memories "
                "have been cleared."
            )

        return (
            "I couldn't clear "
            "the memories."
        )

    return None


# ============================================================
# MAIN COMMAND ROUTER
# ============================================================

def run_command(command):

    if command is None:
        return None

    command = str(
        command
    ).strip()

    if not command:
        return None

    lower = command.lower()

    # MEMORY
    result = memory_command(
        command
    )

    if result is not None:
        return result

    # CREATE FILE
    if (
        "create file"
        in lower
        or "create a file"
        in lower
        or "make file"
        in lower
        or "make a file"
        in lower
    ):

        return create_file(
            command
        )

    # READ FILE
    if lower.startswith(
        "read file "
    ):

        filename = command[
            len("read file "):
        ].strip()

        content = read_file(
            filename
        )

        if content is None:

            return (
                f"I couldn't find "
                f"{filename}"
            )

        return content

    # OPEN WEBSITE
    website_match = re.search(
        r"(?:open|go to)"
        r"\s+(https?://\S+)",
        command,
        re.IGNORECASE
    )

    if website_match:

        url = website_match.group(
            1
        )

        if open_website(
            url
        ):

            return (
                f"Opening {url}"
            )

        return (
            "I couldn't open "
            "that website."
        )

    return None


# ============================================================
# MEMORY SYSTEM TEST
# ============================================================

def test_memory_system():

    print(
        "=" * 60
    )

    print(
        "KART MEMORY SYSTEM TEST"
    )

    print(
        "=" * 60
    )

    print(
        f"Memory file: {MEMORY_FILE}"
    )

    if not ensure_memory_file():

        print(
            "[ERROR] Memory initialization failed"
        )

        return

    print(
        "[OK] Memory file"
    )

    data = load_memory()

    print(
        "[OK] Memory loaded"
    )

    print(
        "[OK] Existing memories:",
        len(
            data.get(
                "memories",
                []
            )
        )
    )

    test_text = (
        "KART internal memory test"
    )

    # Remember
    if remember(
        test_text
    ):

        print(
            "[OK] remember()"
        )

    else:

        print(
            "[ERROR] remember()"
        )

    # Recall
    if recall(
        test_text
    ):

        print(
            "[OK] recall()"
        )

    else:

        print(
            "[ERROR] recall()"
        )

    # Get all
    if isinstance(
        get_all_memories(),
        list
    ):

        print(
            "[OK] get_all_memories()"
        )

    else:

        print(
            "[ERROR] get_all_memories()"
        )

    # Search singular
    if search_memory(
        test_text
    ):

        print(
            "[OK] search_memory()"
        )

    else:

        print(
            "[ERROR] search_memory()"
        )

    # Search plural
    if search_memories(
        test_text
    ):

        print(
            "[OK] search_memories()"
        )

    else:

        print(
            "[ERROR] search_memories()"
        )

    # Compatibility
    if isinstance(
        get_memories(),
        list
    ):

        print(
            "[OK] get_memories()"
        )

    else:

        print(
            "[ERROR] get_memories()"
        )

    # Cleanup
    forget_memory(
        test_text
    )

    print(
        "[OK] Test cleanup"
    )

    print(
        "=" * 60
    )

    print(
        "MEMORY SYSTEM READY"
    )

    print(
        "=" * 60
    )


# ============================================================
# INITIALIZATION
# ============================================================

ensure_memory_file()


# ============================================================
# DIRECT EXECUTION
# ============================================================

if __name__ == "__main__":

    test_memory_system()