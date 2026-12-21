import streamlit as st


def reset_all() -> None:
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.rerun()


def initialize_setup() -> None:
    st.session_state.setdefault("game", None)
    st.session_state.setdefault("player_count", 8)
    st.session_state.setdefault("setup_names", [f"Player {i}" for i in range(1, 9)])
    st.session_state.setdefault("confirm_edit", False)
    st.session_state.setdefault("confirm_reset", False)
    st.session_state.setdefault("selected_player", None)
    st.session_state.setdefault("last_roll_result", None)
