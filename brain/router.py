from automation.app_control import run_command
from brain.chat import ask_kart

from tools.file_manager import (
    create_folder,
    create_file,
    open_item,
    search_desktop
)


# ==================================================
# FRIDAY ROUTER v3.3
# ==================================================

def route_command(command):

    if not command:
        return None

    command = command.lower().strip()

    if not command:
        return None


    # ==================================================
    # YOUTUBE SEARCH
    # ==================================================

    youtube_triggers = [
        "search youtube for ",
        "search youtube ",
        "search on youtube for ",
        "search on youtube ",
        "youtube search for ",
        "youtube search ",
        "find on youtube ",
        "find on youtube for "
    ]

    for trigger in youtube_triggers:

        if command.startswith(trigger):

            search_query = command[
                len(trigger):
            ].strip()

            if search_query:

                # Pass the natural command to the
                # existing automation system.
                youtube_command = (
                    "open youtube and search "
                    + search_query
                )

                automation_reply = run_command(
                    youtube_command
                )

                if automation_reply:
                    return automation_reply

                return (
                    f"Searching YouTube for "
                    f"{search_query}"
                )

            return (
                "What should I search for "
                "on YouTube?"
            )


    # ==================================================
    # OPEN YOUTUBE
    # ==================================================

    youtube_open_triggers = [
        "open youtube",
        "open youtube.com",
        "launch youtube",
        "start youtube",
        "go to youtube"
    ]

    if command in youtube_open_triggers:

        automation_reply = run_command(
            "open youtube"
        )

        if automation_reply:
            return automation_reply

        return "Opening YouTube."


    # ==================================================
    # CREATE FOLDER
    # ==================================================

    folder_triggers = [
        "create a folder called ",
        "create a folder named ",
        "create folder called ",
        "create folder named ",
        "create a folder ",
        "create folder ",
        "make a folder called ",
        "make a folder named ",
        "make a folder ",
        "make folder called ",
        "make folder named ",
        "make folder "
    ]

    for trigger in folder_triggers:

        if command.startswith(trigger):

            folder_name = command[
                len(trigger):
            ].strip()

            if folder_name:

                return create_folder(
                    folder_name
                )

            return (
                "Please tell me "
                "the folder name."
            )


    # ==================================================
    # CREATE FILE
    # ==================================================

    file_triggers = [
        "create a file called ",
        "create a file named ",
        "create file called ",
        "create file named ",
        "create a file ",
        "create file ",
        "make a file called ",
        "make a file named ",
        "make a file ",
        "make file called ",
        "make file named ",
        "make file "
    ]

    for trigger in file_triggers:

        if command.startswith(trigger):

            file_name = command[
                len(trigger):
            ].strip()

            if file_name:

                return create_file(
                    file_name
                )

            return (
                "Please tell me "
                "the file name."
            )


    # ==================================================
    # OPEN FILE / FOLDER
    # ==================================================

    open_triggers = [
        "open the file ",
        "open file ",
        "open the folder ",
        "open folder "
    ]

    for trigger in open_triggers:

        if command.startswith(trigger):

            name = command[
                len(trigger):
            ].strip()

            if name:

                return open_item(
                    name
                )

            return (
                "Please tell me "
                "what to open."
            )


    # ==================================================
    # FIND FILE
    # ==================================================

    search_triggers = [
        "find file ",
        "search file ",
        "search for ",
        "find "
    ]

    for trigger in search_triggers:

        if command.startswith(trigger):

            keyword = command[
                len(trigger):
            ].strip()

            if keyword:

                return search_desktop(
                    keyword
                )

            return (
                "Please tell me "
                "what to find."
            )


    # ==================================================
    # MAC AUTOMATION
    # ==================================================

    try:

        automation_reply = run_command(
            command
        )

        if automation_reply:

            return automation_reply

    except Exception as error:

        print(
            "AUTOMATION ERROR:",
            error
        )


    # ==================================================
    # AI BRAIN
    # ==================================================

    try:

        ai_reply = ask_kart(
            command
        )

        if ai_reply:

            return ai_reply

    except Exception as error:

        print(
            "AI BRAIN ERROR:",
            error
        )


    # ==================================================
    # FALLBACK
    # ==================================================

    return (
        "Sorry, I couldn't find "
        "an answer."
    )