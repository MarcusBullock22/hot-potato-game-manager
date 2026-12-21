# Hot Potato Game Manager

[Open the Streamlit app](https://hot-potato-game-manager.streamlit.app/)

A Streamlit app for managing a cumulative hot-potato elimination game.

The host tracks a fixed order of 2–25 players. Each elimination adds unique danger numbers without clearing earlier rounds. A matching roll eliminates the player. The final active player wins.

## Local run

From the repository root in a Python 3.10+ virtual environment:

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Game state and settlement

The roll range is configurable from 1 to 999. A round announcement lists only newly added numbers. The complete game log exports as JSON.

Eliminated players retain their contribution to the pot. Disconnects and disqualifications remove that contribution. The displayed winner payout is 70% of the remaining pot.

## Code organization

The Streamlit entry point selects [setup](potato/setup.py) or the [active round](potato/rounds.py). [Rules](potato/rules.py) have no UI dependency. Run `python -m unittest discover` for the [rules tests](tests/test_rules.py).
