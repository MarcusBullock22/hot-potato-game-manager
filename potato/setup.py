from __future__ import annotations

from decimal import Decimal

import streamlit as st

from potato.rules import (
    create_game,
    validate_setup,
)


def render_setup():
    st.subheader("Game setup")
    left, right = st.columns([1, 1])

    with left:
        player_count = st.number_input(
            "Number of players",
            min_value=2,
            max_value=25,
            value=int(st.session_state.player_count),
            step=1,
        )
        player_count = int(player_count)
        st.session_state.player_count = player_count

        names = list(st.session_state.setup_names)
        if len(names) < player_count:
            names.extend(f"Player {i}" for i in range(len(names) + 1, player_count + 1))
        names = names[:player_count]

        st.markdown("**Player names**")
        updated_names = []
        columns = st.columns(2)
        for index in range(player_count):
            with columns[index % 2]:
                updated_names.append(
                    st.text_input(
                        f"Player {index + 1}",
                        value=names[index],
                        key=f"setup_player_{index}",
                    )
                )
        st.session_state.setup_names = updated_names

    with right:
        max_number = st.number_input(
            "Roll range maximum",
            min_value=1,
            max_value=999,
            value=300,
            step=1,
            help="Players roll from 1 through this number.",
        )
        initial_count = st.number_input(
            "Initial hot-potato numbers",
            min_value=1,
            max_value=int(max_number),
            value=min(25, int(max_number)),
            step=1,
        )
        add_count = st.number_input(
            "New numbers after each elimination",
            min_value=1,
            max_value=999,
            value=5,
            step=1,
        )
        entry_fee = st.number_input(
            "Fixed entry fee per player",
            min_value=0.01,
            value=10.00,
            step=1.00,
            format="%.2f",
        )
        pct_col1, pct_col2 = st.columns(2)
        with pct_col1:
            player_percentage = st.number_input(
                "Player percentage",
                min_value=0.0,
                max_value=100.0,
                value=70.0,
                step=1.0,
            )
        with pct_col2:
            house_percentage = st.number_input(
                "House percentage", min_value=0.0, max_value=100.0, value=30.0, step=1.0
            )

        preview_total = Decimal(str(entry_fee)) * player_count
        preview_player = (
            preview_total * Decimal(str(player_percentage)) / Decimal("100")
        )
        preview_house = preview_total * Decimal(str(house_percentage)) / Decimal("100")
        st.info(
            f"Starting pot: **{preview_total:.2f}**  \n"
            f"Player payout: **{preview_player:.2f}**  \n"
            f"House payout: **{preview_house:.2f}**"
        )
        if round(player_percentage + house_percentage, 2) != 100.0:
            st.warning("Player and house percentages must total 100%.")

        if st.button("Start game", type="primary", use_container_width=True):
            errors = validate_setup(
                updated_names,
                int(max_number),
                int(initial_count),
                int(add_count),
                entry_fee,
                player_percentage,
                house_percentage,
            )
            if errors:
                for error in errors:
                    st.error(error)
            else:
                st.session_state.game = create_game(
                    updated_names,
                    int(max_number),
                    int(initial_count),
                    int(add_count),
                    entry_fee,
                    player_percentage,
                    house_percentage,
                )
                st.rerun()
