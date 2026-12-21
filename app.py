import streamlit as st
from potato.rounds import render_round
from potato.session import initialize_setup
from potato.setup import render_setup

st.set_page_config(
    page_title="Hot Potato Game Manager",
    page_icon="🥔",
    layout="wide",
)

st.markdown(
    """
    <style>
      .stApp { max-width: 1450px; margin: 0 auto; }
      .big-winner {
        border: 2px solid #22c55e;
        border-radius: 14px;
        padding: 1.2rem;
        text-align: center;
        font-size: 1.35rem;
        font-weight: 700;
      }
      .number-box {
        border: 1px solid rgba(128,128,128,.35);
        border-radius: 10px;
        padding: .8rem;
        line-height: 1.8;
      }
    </style>
    """,
    unsafe_allow_html=True,
)


initialize_setup()
game = st.session_state.game

st.title("🥔 Hot Potato Game Manager")
st.caption(
    "Generate cumulative hot-potato numbers, track player outcomes, recalculate the pot, "
    "and automatically declare the winner."
)

if game is None:
    render_setup()
else:
    render_round(game)
