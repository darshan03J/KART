import os
import subprocess


# --------------------------------------------------
# FRIDAY FILE MANAGER v1.0
# --------------------------------------------------

DESKTOP = os.path.expanduser("~/Desktop")


# --------------------------------------------------
# CREATE FOLDER
# --------------------------------------------------

def create_folder(folder_name):

    folder_name = folder_name.strip()

    if not folder_name:
        return "Please tell me the folder name."

    path = os.path.join(DESKTOP, folder_name)

    try:
        os.makedirs(path, exist_ok=True)
        return f"Folder {folder_name} created on your Desktop."

    except Exception as e:
        print("FILE ERROR:", e)
        return "I couldn't create the folder."


# --------------------------------------------------
# CREATE FILE
# --------------------------------------------------

def create_file(file_name):

    file_name = file_name.strip()

    if not file_name:
        return "Please tell me the file name."

    path = os.path.join(DESKTOP, file_name)

    try:
        open(path, "a").close()
        return f"File {file_name} created on your Desktop."

    except Exception as e:
        print("FILE ERROR:", e)
        return "I couldn't create the file."


# --------------------------------------------------
# OPEN FILE OR FOLDER
# --------------------------------------------------

def open_item(name):

    name = name.strip()

    if not name:
        return "Please tell me what to open."

    path = os.path.join(DESKTOP, name)

    if not os.path.exists(path):
        return f"I couldn't find {name} on your Desktop."

    try:
        subprocess.run(["open", path])
        return f"Opening {name}."

    except Exception as e:
        print("FILE ERROR:", e)
        return "I couldn't open that."


# --------------------------------------------------
# SEARCH DESKTOP
# --------------------------------------------------

def search_desktop(keyword):

    keyword = keyword.lower().strip()

    if not keyword:
        return "Please tell me what to search for."

    results = []

    try:

        for item in os.listdir(DESKTOP):

            if keyword in item.lower():
                results.append(item)

    except Exception as e:

        print("FILE ERROR:", e)
        return "I couldn't search your Desktop."

    if not results:
        return f"I couldn't find anything matching {keyword}."

    return "I found: " + ", ".join(results[:10])