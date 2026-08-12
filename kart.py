from brain.router import route_command

from voice.listen import listen
from voice.speak import speak, stop_speaking

from memory.memory_manager import (
    remember,
    recall,
    get_all_memories,
    search_memories
)


# ============================================================
# FRIDAY CORE v3.2
# ============================================================

print("=" * 55)
print("🤖 FRIDAY Core v3.2")
print("✅ Voice Loaded")
print("✅ Memory Loaded")
print("✅ AI Router Loaded")
print("✅ Automation Loaded")
print("✅ File Manager Loaded")
print("=" * 55)

print()
print("🎙️ Waiting for wake word...")
print("Say: Hey Friday")
print()


# ============================================================
# EXIT / SLEEP WORDS
# ============================================================

EXIT_WORDS = [
    "exit",
    "stop",
    "bye",
    "goodbye",
    "cancel",
    "sleep",
    "go to sleep",
    "go sleep",
    "friday sleep"
]


# ============================================================
# WAKE WORD
# ============================================================

def is_wake_word(text):

    if not text:
        return False

    text = text.lower().strip()

    # Common speech-recognition mistakes
    replacements = {
        "hay friday": "hey friday",
        "hey fridai": "hey friday",
        "hey fridy": "hey friday",
        "hey fry day": "hey friday",
        "hi friday": "hey friday",
        "hello friday": "hey friday",
        "high friday": "hey friday",
        "fridai": "friday",
        "fridy": "friday",
    }

    for wrong, correct in replacements.items():

        text = text.replace(
            wrong,
            correct
        )

    return (
        "hey friday" in text
        or text == "friday"
        or "hello friday" in text
        or "hi friday" in text
    )


# ============================================================
# CLEAN COMMAND
# ============================================================

def clean_command(text):

    if not text:
        return ""

    text = text.lower().strip()

    # Remove wake word if user says:
    # "Hey Friday open YouTube"
    wake_words = [
        "hey friday",
        "hi friday",
        "hello friday",
        "friday"
    ]

    for wake in wake_words:

        if text.startswith(wake):

            text = text[
                len(wake):
            ].strip()

            break

    return text


# ============================================================
# SPEAK SAFELY
# ============================================================

def safe_speak(text):

    if not text:
        return

    try:

        speak(
            str(text)
        )

    except Exception as error:

        print(
            "SPEAK ERROR:",
            error
        )


# ============================================================
# MEMORY DISPLAY
# ============================================================

def speak_memories():

    try:

        memories = get_all_memories()

        if not memories:

            safe_speak(
                "I don't remember anything yet."
            )

            return

        safe_speak(
            f"I have {len(memories)} "
            "memories stored."
        )

        for memory in memories:

            if isinstance(
                memory,
                dict
            ):

                value = memory.get(
                    "text",
                    ""
                )

            else:

                value = str(
                    memory
                )

            if value:

                safe_speak(
                    value
                )

    except Exception as error:

        print(
            "MEMORY DISPLAY ERROR:",
            error
        )

        safe_speak(
            "I couldn't access my memories."
        )


# ============================================================
# SEARCH MEMORY
# ============================================================

def search_memory_command(
    keyword
):

    if not keyword:

        safe_speak(
            "What should I search for?"
        )

        return

    try:

        results = search_memories(
            keyword
        )

        if not results:

            safe_speak(
                f"I don't remember anything "
                f"about {keyword}."
            )

            return

        safe_speak(
            f"I found {len(results)} "
            f"memories about {keyword}."
        )

        for memory in results:

            if isinstance(
                memory,
                dict
            ):

                value = memory.get(
                    "text",
                    ""
                )

            else:

                value = str(
                    memory
                )

            if value:

                safe_speak(
                    value
                )

    except Exception as error:

        print(
            "MEMORY SEARCH ERROR:",
            error
        )

        safe_speak(
            "I couldn't search my memories."
        )


# ============================================================
# HANDLE REMEMBER COMMAND
# ============================================================

def handle_remember(
    command
):

    memory = command[
        len("remember "):
    ].strip()

    if not memory:

        safe_speak(
            "What should I remember?"
        )

        return

    try:

        success = remember(
            memory
        )

        if success:

            safe_speak(
                "Okay. I'll remember that."
            )

            print(
                f"[MEMORY SAVED] {memory}"
            )

        else:

            safe_speak(
                "I couldn't save that memory."
            )

    except Exception as error:

        print(
            "REMEMBER ERROR:",
            error
        )

        safe_speak(
            "Something went wrong "
            "while saving that memory."
        )


# ============================================================
# HANDLE MEMORY COMMANDS
# ============================================================

def handle_memory_command(
    question
):

    command = question.lower().strip()

    # --------------------------------------------------------
    # REMEMBER
    # --------------------------------------------------------

    if command.startswith(
        "remember "
    ):

        handle_remember(
            command
        )

        return True


    # --------------------------------------------------------
    # SHOW MEMORY
    # --------------------------------------------------------

    if (
        "what do you remember"
        in command

        or "show my memories"
        in command

        or "list my memories"
        in command

        or command == "show memories"

        or command == "memory"
    ):

        speak_memories()

        return True


    # --------------------------------------------------------
    # SEARCH MEMORY
    # --------------------------------------------------------

    if command.startswith(
        "remember about "
    ):

        keyword = command.replace(
            "remember about ",
            "",
            1
        ).strip()

        search_memory_command(
            keyword
        )

        return True


    if command.startswith(
        "search memory "
    ):

        keyword = command.replace(
            "search memory ",
            "",
            1
        ).strip()

        search_memory_command(
            keyword
        )

        return True


    if command.startswith(
        "search memories "
    ):

        keyword = command.replace(
            "search memories ",
            "",
            1
        ).strip()

        search_memory_command(
            keyword
        )

        return True


    return False


# ============================================================
# HANDLE SLEEP
# ============================================================

def handle_sleep():

    try:

        stop_speaking()

    except Exception:
        pass

    safe_speak(
        "Okay. Going back to sleep."
    )

    print()
    print("💤 FRIDAY sleeping...")
    print("🎙️ Waiting for wake word...")
    print()

    return


# ============================================================
# ONLINE MESSAGE
# ============================================================

def welcome_message():

    safe_speak(
        "Hello Darshan. "
        "FRIDAY online. "
        "How can I help you?"
    )


# ============================================================
# PROCESS COMMAND
# ============================================================

def process_command(
    question
):

    if not question:
        return False

    question = clean_command(
        question
    )

    if not question:
        return False


    print(
        f"🧠 Command: {question}"
    )


    # ========================================================
    # SLEEP
    # ========================================================

    if question in EXIT_WORDS:

        handle_sleep()

        return True


    # ========================================================
    # MEMORY
    # ========================================================

    if handle_memory_command(
        question
    ):

        return False


    # ========================================================
    # ROUTER
    # ========================================================

    try:

        reply = route_command(
            question
        )

        if reply:

            safe_speak(
                reply
            )

        else:

            safe_speak(
                "Sorry, I couldn't find "
                "an answer."
            )

    except Exception as error:

        print()
        print(
            "❌ ROUTER ERROR:",
            error
        )

        safe_speak(
            "Sorry. Something went wrong "
            "while processing that command."
        )

    return False


# ============================================================
# MAIN LOOP
# ============================================================

def main():

    print(
        "🚀 FRIDAY started successfully."
    )

    print(
        "🎙️ Say 'Hey Friday' to wake me."
    )

    print()


    while True:

        try:

            # =================================================
            # SLEEP MODE
            # =================================================

            text = listen(
                timeout=None
            )

            if not text:
                continue

            print(
                f"👂 Heard: {text}"
            )


            # =================================================
            # CHECK WAKE WORD
            # =================================================

            if not is_wake_word(
                text
            ):

                continue


            # =================================================
            # WAKE UP
            # =================================================

            print()
            print(
                "🟢 FRIDAY ONLINE"
            )

            welcome_message()


            # =================================================
            # ACTIVE MODE
            # =================================================

            while True:

                try:

                    question = listen(
                        timeout=20
                    )

                except Exception as error:

                    print(
                        "LISTEN ERROR:",
                        error
                    )

                    continue


                # -------------------------------------------------
                # NO SPEECH
                # -------------------------------------------------

                if question is None:

                    print(
                        "⏳ No activity."
                    )

                    safe_speak(
                        "No activity detected. "
                        "Going back to sleep."
                    )

                    break


                question = question.strip()

                if not question:

                    continue


                print(
                    f"👂 User: {question}"
                )


                # -------------------------------------------------
                # PROCESS
                # -------------------------------------------------

                should_sleep = process_command(
                    question
                )

                if should_sleep:

                    break


        # ========================================================
        # CTRL + C
        # ========================================================

        except KeyboardInterrupt:

            print()
            print(
                "🛑 FRIDAY stopped."
            )

            try:

                stop_speaking()

            except Exception:
                pass

            break


        # ========================================================
        # GLOBAL ERROR PROTECTION
        # ========================================================

        except Exception as error:

            print()
            print(
                "❌ FRIDAY ERROR:",
                error
            )

            print(
                "Returning to wake-word mode..."
            )

            try:

                stop_speaking()

            except Exception:
                pass

            continue


# ============================================================
# START FRIDAY
# ============================================================

if __name__ == "__main__":

    main()