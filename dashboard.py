import streamlit as st

TARGET_WORDS = [
    "balanogloss",
    "taxidermist",
    "parrallelepipede",
    "sasageyo",
    "gentleman",
    "nicola",
    "lily",
    "stephanie",
    "regina",
    "jojo",
]

# --- Init session state ---
if "MODE" not in st.session_state:
    st.session_state.MODE = "Remembering"
if "GUESSES" not in st.session_state:
    st.session_state.GUESSES = []
if "INPUT" not in st.session_state:
    st.session_state.INPUT = ""


st.title("Memory Game")

if st.session_state.MODE == "Remembering":
    st.markdown("**Remember the following words...**")
    for word in TARGET_WORDS:
        st.badge(word, color="blue")

    if st.button("I am ready"):
        st.session_state.MODE = "Guessing"
        st.rerun()

else:
    st.markdown("**Enter the words you remember...**")

    # Text input tied to st.session_state["INPUT"]
    new_word = st.text_input(
        "Type a word and press Enter:", key="INPUT", on_change=lambda: add_guess()
    )

    # Show guesses so far
    if st.session_state.GUESSES:
        st.write("Your guesses so far:")
        st.write(", ".join(st.session_state.GUESSES))

    # Submit button
    if st.button("Check my answers"):
        correct = [w for w in st.session_state.GUESSES if w in TARGET_WORDS]
        wrong = [w for w in st.session_state.GUESSES if w not in TARGET_WORDS]
        missing = [w for w in TARGET_WORDS if w not in st.session_state.GUESSES]

        st.info(f"Correct: {', '.join(correct)}")
        if wrong:
            st.info(f"Wrong: {', '.join(wrong)}")
        if missing:
            st.info(f"Missing: {', '.join(missing)}")

        st.markdown("---")

        if len(correct) == len(TARGET_WORDS):
            st.success("You have a sufficient brain capacity!")
        else:
            st.error("Your brain size is tiny so you have bad memory!")

    st.markdown("---")
    # Reset button
    if st.button("Play again"):
        st.session_state.MODE = "Remembering"
        st.session_state.GUESSES.clear()
        st.rerun()


def add_guess():
    """Add the current input to guesses and clear the input box."""
    word = st.session_state.INPUT.strip().lower()
    if word and word not in st.session_state.GUESSES:
        st.session_state.GUESSES.append(word)
    st.session_state.INPUT = ""  # clear input box
