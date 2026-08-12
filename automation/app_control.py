import subprocess
import datetime
import os
import shutil
import urllib.parse
import urllib.request
import re
import html


# ============================================================
# FRIDAY AUTOMATION v4.1
# ============================================================


# ============================================================
# BASIC PROCESS
# ============================================================

def run_process(command, capture=False):
    try:
        return subprocess.run(
            command,
            capture_output=capture,
            text=True,
            check=False
        )
    except Exception as e:
        print("PROCESS ERROR:", e)
        return None


# ============================================================
# OPEN APP
# ============================================================

def open_app(app_name):

    result = run_process([
        "open",
        "-a",
        app_name
    ])

    return (
        result is not None
        and result.returncode == 0
    )


# ============================================================
# OPEN URL
# ============================================================

def open_url(url):

    result = run_process([
        "open",
        url
    ])

    return (
        result is not None
        and result.returncode == 0
    )


# ============================================================
# YOUTUBE SEARCH URL
# ============================================================

def youtube_search_url(song):

    encoded = urllib.parse.quote_plus(song)

    return (
        "https://www.youtube.com/results?search_query="
        + encoded
    )


# ============================================================
# FIND YOUTUBE VIDEO
#
# Uses Google search as a fallback source instead of directly
# relying on YouTube's page HTML.
# ============================================================

def find_youtube_video(song):

    try:

        query = (
            "site:youtube.com/watch "
            + song
        )

        encoded_query = urllib.parse.quote_plus(query)

        search_url = (
            "https://www.google.com/search?q="
            + encoded_query
        )

        request = urllib.request.Request(
            search_url,
            headers={
                "User-Agent":
                "Mozilla/5.0 "
                "(Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 "
                "(KHTML, like Gecko) "
                "Chrome/131 Safari/537.36"
            }
        )

        with urllib.request.urlopen(
            request,
            timeout=8
        ) as response:

            page = response.read().decode(
                "utf-8",
                errors="ignore"
            )

        page = html.unescape(page)

        # ----------------------------------------------------
        # Find YouTube watch URLs
        # ----------------------------------------------------

        patterns = [
            r"https?://www\.youtube\.com/watch\?v=[A-Za-z0-9_-]{11}",
            r"https?://youtube\.com/watch\?v=[A-Za-z0-9_-]{11}",
            r"https?://m\.youtube\.com/watch\?v=[A-Za-z0-9_-]{11}"
        ]

        for pattern in patterns:

            matches = re.findall(
                pattern,
                page
            )

            for match in matches:

                # Remove escaped characters
                match = match.replace(
                    "\\u0026",
                    "&"
                )

                if "youtube.com/watch?v=" in match:

                    return match

    except Exception as e:

        print(
            "DIRECT YOUTUBE SEARCH ERROR:",
            e
        )

    return None


# ============================================================
# PLAY SONG
# ============================================================

def play_song(command):

    song = command.lower().strip()

    # --------------------------------------------------------
    # Remove command words
    # --------------------------------------------------------

    prefixes = [
        "play the song ",
        "play song ",
        "play a song ",
        "play ",
        "put on ",
        "start playing ",
        "listen to "
    ]

    for prefix in prefixes:

        if song.startswith(prefix):

            song = song[
                len(prefix):
            ].strip()

            break

    # --------------------------------------------------------
    # Remove YouTube suffix
    # --------------------------------------------------------

    suffixes = [
        " on youtube",
        " in youtube",
        " from youtube",
        " youtube"
    ]

    for suffix in suffixes:

        if song.endswith(suffix):

            song = song[
                :-len(suffix)
            ].strip()

            break

    # --------------------------------------------------------
    # Remove "song" at end
    # --------------------------------------------------------

    if song.endswith(" song"):

        song = song[:-5].strip()

    # --------------------------------------------------------
    # Empty
    # --------------------------------------------------------

    if not song:

        return "Which song should I play?"

    print(
        "FRIDAY MUSIC REQUEST:",
        song
    )

    # --------------------------------------------------------
    # First try to find exact YouTube video
    # --------------------------------------------------------

    video_url = find_youtube_video(song)

    if video_url:

        print(
            "YouTube video found:",
            video_url
        )

        if open_url(video_url):

            return (
                "Playing "
                + song
                + " on YouTube."
            )

    # --------------------------------------------------------
    # FALLBACK
    #
    # This ALWAYS opens the YouTube search page.
    # --------------------------------------------------------

    search_url = youtube_search_url(song)

    print(
        "YouTube fallback:",
        search_url
    )

    if open_url(search_url):

        return (
            "I searched YouTube for "
            + song
            + "."
        )

    return "I couldn't open YouTube."


# ============================================================
# MAIN AUTOMATION
# ============================================================

def run_command(command):

    command = command.lower().strip()

    if not command:
        return None


    # ========================================================
    # PLAY MUSIC
    #
    # MUST BE BEFORE GENERIC YOUTUBE COMMAND
    # ========================================================

    play_triggers = [
        "play ",
        "play the song ",
        "play song ",
        "play a song ",
        "put on ",
        "start playing ",
        "listen to "
    ]

    for trigger in play_triggers:

        if command.startswith(trigger):

            return play_song(command)


    # ========================================================
    # APPLICATIONS
    # ========================================================

    if "finder" in command:

        if open_app("Finder"):
            return "Opening Finder."

        return "I couldn't open Finder."


    elif "safari" in command:

        if open_app("Safari"):
            return "Opening Safari."

        return "I couldn't open Safari."


    elif "chrome" in command:

        if open_app("Google Chrome"):
            return "Opening Google Chrome."

        return "I couldn't open Google Chrome."


    elif (
        "vs code" in command
        or "visual studio code" in command
    ):

        if open_app("Visual Studio Code"):
            return "Opening Visual Studio Code."

        return "I couldn't open Visual Studio Code."


    elif (
        command == "code"
        or command.startswith("open code")
    ):

        if open_app("Visual Studio Code"):
            return "Opening Visual Studio Code."

        return "I couldn't open Visual Studio Code."


    elif "terminal" in command:

        if open_app("Terminal"):
            return "Opening Terminal."

        return "I couldn't open Terminal."


    elif "calculator" in command:

        if open_app("Calculator"):
            return "Opening Calculator."

        return "I couldn't open Calculator."


    elif "notes" in command:

        if open_app("Notes"):
            return "Opening Notes."

        return "I couldn't open Notes."


    elif (
        "settings" in command
        or "system settings" in command
    ):

        if open_app("System Settings"):
            return "Opening System Settings."

        return "I couldn't open System Settings."


    # ========================================================
    # WEBSITES
    # ========================================================

    elif (
        command == "youtube"
        or command == "open youtube"
        or command == "open youtube website"
    ):

        if open_url(
            "https://www.youtube.com"
        ):
            return "Opening YouTube."

        return "I couldn't open YouTube."


    elif (
        command == "google"
        or command == "open google"
    ):

        if open_url(
            "https://www.google.com"
        ):
            return "Opening Google."

        return "I couldn't open Google."


    elif (
        command == "github"
        or command == "open github"
    ):

        if open_url(
            "https://github.com"
        ):
            return "Opening GitHub."

        return "I couldn't open GitHub."


    elif (
        command == "chatgpt"
        or command == "open chatgpt"
    ):

        if open_url(
            "https://chatgpt.com"
        ):
            return "Opening ChatGPT."

        return "I couldn't open ChatGPT."


    # ========================================================
    # VOLUME UP
    # ========================================================

    elif (
        "volume up" in command
        or "increase volume" in command
        or "raise volume" in command
        or "make volume louder" in command
    ):

        result = run_process([
            "osascript",
            "-e",
            """
            set currentVolume to output volume of (get volume settings)
            set newVolume to currentVolume + 10

            if newVolume > 100 then
                set newVolume to 100
            end if

            set volume output volume newVolume
            """
        ])

        if result and result.returncode == 0:
            return "Volume increased."

        return "I couldn't increase the volume."


    # ========================================================
    # VOLUME DOWN
    # ========================================================

    elif (
        "volume down" in command
        or "decrease volume" in command
        or "lower volume" in command
        or "make volume lower" in command
    ):

        result = run_process([
            "osascript",
            "-e",
            """
            set currentVolume to output volume of (get volume settings)
            set newVolume to currentVolume - 10

            if newVolume < 0 then
                set newVolume to 0
            end if

            set volume output volume newVolume
            """
        ])

        if result and result.returncode == 0:
            return "Volume decreased."

        return "I couldn't decrease the volume."


    # ========================================================
    # CURRENT VOLUME
    # ========================================================

    elif (
        "current volume" in command
        or "volume level" in command
        or "what is the volume" in command
        or "check volume" in command
    ):

        result = run_process(
            [
                "osascript",
                "-e",
                "output volume of (get volume settings)"
            ],
            capture=True
        )

        if result and result.returncode == 0:

            volume = result.stdout.strip()

            return (
                f"Volume is at {volume} percent."
            )

        return "I couldn't read the volume."


    # ========================================================
    # MUTE
    # ========================================================

    elif (
        "mute" in command
        and "unmute" not in command
    ):

        result = run_process([
            "osascript",
            "-e",
            "set volume with output muted"
        ])

        if result and result.returncode == 0:
            return "Mac muted."

        return "I couldn't mute the Mac."


    # ========================================================
    # UNMUTE
    # ========================================================

    elif (
        "unmute" in command
        or "turn sound on" in command
    ):

        result = run_process([
            "osascript",
            "-e",
            "set volume without output muted"
        ])

        if result and result.returncode == 0:
            return "Mac unmuted."

        return "I couldn't unmute the Mac."


    # ========================================================
    # BRIGHTNESS UP
    # ========================================================

    elif (
        "brightness up" in command
        or "increase brightness" in command
        or "raise brightness" in command
    ):

        result = run_process([
            "osascript",
            "-e",
            'tell application "System Events" to key code 144'
        ])

        if result and result.returncode == 0:
            return "Brightness increased."

        return (
            "I couldn't change brightness. "
            "Check Accessibility permission."
        )


    # ========================================================
    # BRIGHTNESS DOWN
    # ========================================================

    elif (
        "brightness down" in command
        or "decrease brightness" in command
        or "lower brightness" in command
    ):

        result = run_process([
            "osascript",
            "-e",
            'tell application "System Events" to key code 145'
        ])

        if result and result.returncode == 0:
            return "Brightness decreased."

        return (
            "I couldn't change brightness. "
            "Check Accessibility permission."
        )


    # ========================================================
    # BATTERY
    # ========================================================

    elif (
        "battery" in command
        or "battery percentage" in command
        or "battery level" in command
    ):

        result = run_process(
            [
                "pmset",
                "-g",
                "batt"
            ],
            capture=True
        )

        if result and result.stdout:

            for word in result.stdout.split():

                if "%" in word:

                    return (
                        f"Battery is at {word}"
                    )

        return "Unable to read battery."


    # ========================================================
    # SCREENSHOT
    # ========================================================

    elif (
        "screenshot" in command
        or "screen shot" in command
        or "take a screenshot" in command
    ):

        filename = (
            "Screenshot_"
            + datetime.datetime.now().strftime(
                "%Y%m%d_%H%M%S"
            )
            + ".png"
        )

        desktop = os.path.expanduser(
            "~/Desktop"
        )

        path = os.path.join(
            desktop,
            filename
        )

        result = run_process([
            "screencapture",
            path
        ])

        if result and result.returncode == 0:

            return (
                "Screenshot captured and saved "
                "to your Desktop."
            )

        return "I couldn't take the screenshot."


    # ========================================================
    # TIME
    # ========================================================

    elif (
        command == "time"
        or "what time" in command
        or "current time" in command
        or "tell me the time" in command
    ):

        now = datetime.datetime.now()

        return (
            f"The time is "
            f"{now.strftime('%I:%M %p')}."
        )


    # ========================================================
    # DATE
    # ========================================================

    elif (
        command == "date"
        or "today's date" in command
        or "todays date" in command
        or "what is today's date" in command
        or "what is the date" in command
        or "what day is it" in command
    ):

        today = datetime.datetime.now()

        return (
            f"Today is "
            f"{today.strftime('%d %B %Y')}."
        )


    # ========================================================
    # LOCK
    # ========================================================

    elif (
        "lock my mac" in command
        or "lock mac" in command
        or "lock the mac" in command
        or "lock computer" in command
        or "lock my computer" in command
        or command == "lock"
    ):

        result = run_process([
            "pmset",
            "displaysleepnow"
        ])

        if result and result.returncode == 0:
            return "Locking your Mac."

        return "I couldn't lock the Mac."


    # ========================================================
    # WIFI STATUS
    # ========================================================

    elif (
        "wifi status" in command
        or "wi-fi status" in command
        or "is wifi on" in command
        or "is wi-fi on" in command
        or "check wifi" in command
        or "check wi-fi" in command
    ):

        result = run_process(
            [
                "networksetup",
                "-getairportpower",
                "en0"
            ],
            capture=True
        )

        if result and result.stdout:

            output = result.stdout.strip()

            if "On" in output:
                return "Wi-Fi is on."

            if "Off" in output:
                return "Wi-Fi is off."

        return "I couldn't check Wi-Fi."


    # ========================================================
    # WIFI ON
    # ========================================================

    elif (
        "turn wifi on" in command
        or "turn wi-fi on" in command
        or "enable wifi" in command
        or "enable wi-fi" in command
    ):

        result = run_process([
            "networksetup",
            "-setairportpower",
            "en0",
            "on"
        ])

        if result and result.returncode == 0:
            return "Wi-Fi turned on."

        return "I couldn't turn Wi-Fi on."


    # ========================================================
    # WIFI OFF
    # ========================================================

    elif (
        "turn wifi off" in command
        or "turn wi-fi off" in command
        or "disable wifi" in command
        or "disable wi-fi" in command
    ):

        result = run_process([
            "networksetup",
            "-setairportpower",
            "en0",
            "off"
        ])

        if result and result.returncode == 0:
            return "Wi-Fi turned off."

        return "I couldn't turn Wi-Fi off."


    # ========================================================
    # BLUETOOTH STATUS
    # ========================================================

    elif (
        "bluetooth status" in command
        or "check bluetooth" in command
        or "is bluetooth on" in command
    ):

        blueutil = shutil.which(
            "blueutil"
        )

        if not blueutil:

            return (
                "Bluetooth control needs blueutil. "
                "Install it with brew install blueutil."
            )

        result = run_process(
            [
                blueutil,
                "--power"
            ],
            capture=True
        )

        if result:

            if result.stdout.strip() == "1":
                return "Bluetooth is on."

            if result.stdout.strip() == "0":
                return "Bluetooth is off."

        return "I couldn't check Bluetooth."


    # ========================================================
    # BLUETOOTH ON
    # ========================================================

    elif (
        "turn bluetooth on" in command
        or "enable bluetooth" in command
    ):

        blueutil = shutil.which(
            "blueutil"
        )

        if not blueutil:

            return (
                "Bluetooth control needs blueutil. "
                "Install it with brew install blueutil."
            )

        result = run_process([
            blueutil,
            "--power",
            "1"
        ])

        if result and result.returncode == 0:
            return "Bluetooth turned on."

        return "I couldn't turn Bluetooth on."


    # ========================================================
    # BLUETOOTH OFF
    # ========================================================

    elif (
        "turn bluetooth off" in command
        or "disable bluetooth" in command
    ):

        blueutil = shutil.which(
            "blueutil"
        )

        if not blueutil:

            return (
                "Bluetooth control needs blueutil. "
                "Install it with brew install blueutil."
            )

        result = run_process([
            blueutil,
            "--power",
            "0"
        ])

        if result and result.returncode == 0:
            return "Bluetooth turned off."

        return "I couldn't turn Bluetooth off."


    # ========================================================
    # DARK MODE ON
    # ========================================================

    elif (
        "dark mode on" in command
        or "turn on dark mode" in command
        or "enable dark mode" in command
    ):

        result = run_process([
            "osascript",
            "-e",
            'tell application "System Events" to tell appearance preferences to set dark mode to true'
        ])

        if result and result.returncode == 0:
            return "Dark Mode turned on."

        return "I couldn't turn Dark Mode on."


    # ========================================================
    # DARK MODE OFF
    # ========================================================

    elif (
        "dark mode off" in command
        or "turn off dark mode" in command
        or "disable dark mode" in command
        or "light mode" in command
    ):

        result = run_process([
            "osascript",
            "-e",
            'tell application "System Events" to tell appearance preferences to set dark mode to false'
        ])

        if result and result.returncode == 0:
            return "Dark Mode turned off."

        return "I couldn't turn Dark Mode off."


    # ========================================================
    # EMPTY TRASH
    # ========================================================

    elif (
        "empty trash" in command
        or "empty the trash" in command
        or "clear trash" in command
    ):

        result = run_process([
            "osascript",
            "-e",
            'tell application "Finder" to empty trash'
        ])

        if result and result.returncode == 0:
            return "Trash emptied."

        return "I couldn't empty the Trash."


    # ========================================================
    # OPEN DESKTOP
    # ========================================================

    elif (
        "open desktop" in command
        or "show desktop folder" in command
    ):

        desktop = os.path.expanduser(
            "~/Desktop"
        )

        if open_url(desktop):
            return "Opening your Desktop."

        return "I couldn't open the Desktop."


    # ========================================================
    # OPEN DOWNLOADS
    # ========================================================

    elif (
        "open downloads" in command
        or "show downloads" in command
    ):

        downloads = os.path.expanduser(
            "~/Downloads"
        )

        if open_url(downloads):
            return "Opening Downloads."

        return "I couldn't open Downloads."


    # ========================================================
    # OPEN DOCUMENTS
    # ========================================================

    elif (
        "open documents" in command
        or "show documents" in command
    ):

        documents = os.path.expanduser(
            "~/Documents"
        )

        if open_url(documents):
            return "Opening Documents."

        return "I couldn't open Documents."


    # ========================================================
    # OPEN HOME
    # ========================================================

    elif (
        "open home folder" in command
        or "open home directory" in command
    ):

        home = os.path.expanduser("~")

        if open_url(home):
            return "Opening your Home folder."

        return "I couldn't open your Home folder."


    # ========================================================
    # SEARCH FILES
    # ========================================================

    elif (
        command.startswith("search for ")
        or command.startswith("find file ")
        or command.startswith("find files ")
        or command.startswith("search files for ")
    ):

        search_text = command

        prefixes = [
            "search for ",
            "find file ",
            "find files ",
            "search files for "
        ]

        for prefix in prefixes:

            if search_text.startswith(prefix):

                search_text = (
                    search_text[len(prefix):]
                    .strip()
                )

                break

        if not search_text:

            return (
                "Tell me what file "
                "you want me to search for."
            )

        result = run_process(
            [
                "mdfind",
                search_text
            ],
            capture=True
        )

        if (
            not result
            or not result.stdout.strip()
        ):

            return (
                f"I couldn't find any files "
                f"matching {search_text}."
            )

        results = (
            result.stdout
            .strip()
            .splitlines()
        )

        results = results[:5]

        names = []

        for path in results:

            name = os.path.basename(path)

            if name:
                names.append(name)

        if not names:

            return (
                "I found files, but couldn't "
                "read their names."
            )

        return (
            f"I found {len(names)} matching result"
            + (
                ""
                if len(names) == 1
                else "s"
            )
            + ": "
            + ", ".join(names)
        )


    # ========================================================
    # SLEEP
    # ========================================================

    elif (
        "put mac to sleep" in command
        or "sleep mac" in command
        or "make mac sleep" in command
        or "sleep the mac" in command
    ):

        result = run_process([
            "pmset",
            "sleepnow"
        ])

        if result and result.returncode == 0:
            return "Putting your Mac to sleep."

        return "I couldn't put the Mac to sleep."


    # ========================================================
    # RESTART
    # ========================================================

    elif (
        "restart mac" in command
        or "restart my mac" in command
        or "restart computer" in command
        or "reboot mac" in command
    ):

        result = run_process([
            "osascript",
            "-e",
            'tell application "System Events" to restart'
        ])

        if result and result.returncode == 0:
            return "Restarting your Mac now."

        return "I couldn't restart the Mac."


    # ========================================================
    # SHUTDOWN
    # ========================================================

    elif (
        "shutdown mac" in command
        or "shut down mac" in command
        or "shutdown my mac" in command
        or "shut down my mac" in command
        or "turn off mac" in command
    ):

        result = run_process([
            "osascript",
            "-e",
            'tell application "System Events" to shut down'
        ])

        if result and result.returncode == 0:
            return "Shutting down your Mac now."

        return "I couldn't shut down the Mac."


    # ========================================================
    # CREATE FOLDER
    # ========================================================

    elif command.startswith("create folder"):

        folder = command.replace(
            "create folder",
            "",
            1
        ).strip()

        if not folder:
            return "Please tell me the folder name."

        desktop = os.path.expanduser(
            "~/Desktop"
        )

        folder_path = os.path.join(
            desktop,
            folder
        )

        try:

            os.makedirs(
                folder_path,
                exist_ok=True
            )

            return (
                f"Folder {folder} created "
                f"on your Desktop."
            )

        except Exception as e:

            print(
                "FOLDER ERROR:",
                e
            )

            return (
                "I couldn't create that folder."
            )


    # ========================================================
    # CREATE FILE
    # ========================================================

    elif command.startswith("create file"):

        filename = command.replace(
            "create file",
            "",
            1
        ).strip()

        if not filename:
            return "Please tell me the file name."

        desktop = os.path.expanduser(
            "~/Desktop"
        )

        filepath = os.path.join(
            desktop,
            filename
        )

        try:

            open(
                filepath,
                "w"
            ).close()

            return (
                f"File {filename} created "
                f"on your Desktop."
            )

        except Exception as e:

            print(
                "FILE ERROR:",
                e
            )

            return (
                "I couldn't create that file."
            )


    # ========================================================
    # NOTHING FOUND
    # ========================================================

    return None