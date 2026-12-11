
import time
import streamlit as st
from streamlit_local_storage import LocalStorage

from game_engine import GameEngine
from card_manager import CardManager


APP_NAME = "It's Camping!"
APP_VERSION = "V1.0"

st.set_page_config(
    page_title=APP_NAME,
    page_icon="⛺",
    layout="centered",
    initial_sidebar_state="collapsed"
)
st.markdown("""
<style>

    .block-container {
        max-width: 600px;
        padding-top: 1.5rem;
        padding-bottom: 1rem;
    }

    .stButton > button {
        min-height: 54px;
        border-radius: 12px;
        font-size: 18px;
        font-weight: 600;
    }

    h1 {
        text-align: center;
        font-weight: 800;
    }

    h2, h3 {
        text-align: center;
    }

    [data-testid="stMetricValue"] {
        font-size: 32px;
    }

    hr {
        margin: 12px 0;
    }

    @media (max-width: 600px) {

        .block-container {
            padding-left: 16px;
            padding-right: 16px;
        }

        h1 {
            font-size: 30px;
        }

        h2 {
            font-size: 24px;
        }

        h3 {
            font-size: 20px;
        }

    }
.st-key-select_easy button {
    background-color: #254B38 !important;
    color: #F7E9CB !important;
    border: none !important;
    min-height: 76px;
    font-size: 20px;
}

.st-key-select_medium button {
    background-color: #E9BC70 !important;
    color: #254B38 !important;
    border: none !important;
    min-height: 76px;
    font-size: 20px;
}

.st-key-select_hard button {
    background-color: #B97543 !important;
    color: #FFFFFF !important;
    border: none !important;
    min-height: 76px;
    font-size: 20px;
}

[data-testid="stMetric"] {
    background-color: #E8D9B9;
    border-radius: 12px;
    padding: 10px;
    text-align: center;
}

[data-testid="stMetricLabel"] {
    justify-content: center;
}

[data-testid="stVerticalBlock"] {
    gap: 0.75rem;
}
.st-key-select_easy button,
.st-key-select_medium button,
.st-key-select_hard button {
    min-height: 100px !important;
    padding: 16px !important;
    border-radius: 14px !important;
}

.st-key-select_easy button p,
.st-key-select_medium button p,
.st-key-select_hard button p {
    font-size: 28px !important;
    font-weight: 800 !important;
    line-height: 1.2 !important;
}
/* Homepage artwork */
[data-testid="stImage"] {
    width: 100% !important;
}

[data-testid="stImage"] img {
    width: 100% !important;
    max-width: none !important;
}

/* PLAY NOW button */
.st-key-play_now button {
    min-height: 85px !important;
    background-color: #254B38 !important;
    color: #F7E9CB !important;
    border-radius: 16px !important;
    border: 3px solid #B97543 !important;
}

.st-key-play_now button p {
    font-size: 32px !important;
    font-weight: 900 !important;
    letter-spacing: 3px;
}

/* Reduce homepage margins on phones */
@media (max-width: 600px) {
    .block-container:has(.st-key-play_now) {
        padding-left: 6px !important;
        padding-right: 6px !important;
        padding-top: 0.5rem !important;
    }
}
/* Full-screen homepage */
.block-container:has(.st-key-play_now) {
    min-height: 100dvh;
    display: flex;
    flex-direction: column;
    justify-content: center;
    box-sizing: border-box;
    padding-top: 2rem !important;
    padding-bottom: 4rem !important;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# SESSION STATE
# ==========================================

if "screen" not in st.session_state:
    st.session_state.screen = "home"

local_storage = LocalStorage()

if "card_manager" not in st.session_state:

    st.session_state.card_manager = CardManager()

    saved_history = local_storage.getItem(
        "its_camping_used_prompts"
    )

    if isinstance(saved_history, list):
        st.session_state.card_manager.used_prompts = set(
            saved_history
        )

if "current_card" not in st.session_state:
    st.session_state.current_card = None

if "selected_difficulty" not in st.session_state:
    st.session_state.selected_difficulty = None

if "turn_started" not in st.session_state:
    st.session_state.turn_started = False

if "turn_start_time" not in st.session_state:
    st.session_state.turn_start_time = None


# ==========================================
# HELPER FUNCTIONS
# ==========================================
def save_card_history():

    local_storage.setItem(
        "its_camping_used_prompts",
        sorted(st.session_state.card_manager.used_prompts)
    )
def reset_turn():
    st.session_state.current_card = None
    st.session_state.selected_difficulty = None
    st.session_state.turn_started = False
    st.session_state.turn_start_time = None


def finish_turn(correct=False):

    game = st.session_state.game

    if correct:
        game.correct_answer(
            st.session_state.selected_difficulty
        )
    else:
        game.incorrect_answer()

    reset_turn()

    if game.game_over:
        st.session_state.screen = "results"

    st.rerun()


def end_game():

    st.session_state.game.end_game()
    st.session_state.screen = "results"
    st.rerun()


# ==========================================
# APP HEADER
# ==========================================

if st.session_state.screen != "home":
    st.title("⛺ It's Camping!")


# ==========================================
# GAME SETUP
# ==========================================


if st.session_state.screen == "home":

    st.image(
        "assets/camping_homepage.png",
        width="stretch"
    )

    if st.button(
        "PLAY NOW",
        key="play_now",
        type="primary",
        width="stretch"
    ):
        st.session_state.screen = "setup"
        st.rerun()

    st.markdown(
        "<p style='text-align:center;'>"
        "2–6 teams · 1,500 prompts · All ages"
        "</p>",
        unsafe_allow_html=True
    )



elif st.session_state.screen == "setup":

    st.header("Set Up Camp")

    num_teams = st.selectbox(
        "Number of teams",
        options=[2, 3, 4, 5, 6],
        index=0
    )

    if st.button("← Home"):
        st.session_state.screen = "home"
        st.rerun()

    team_names = []

    for i in range(num_teams):

        name = st.text_input(
            f"Team {i + 1} name",
            value=f"Team {i + 1}",
            key=f"team_name_{i}"
        )

        team_names.append(
            name.strip() or f"Team {i + 1}"
        )

    time_options = {
        "30 seconds": 30,
        "60 seconds": 60,
        "90 seconds": 90,
        "120 seconds": 120,
        "No time limit": None
    }

    selected_time = st.selectbox(
        "Time limit per turn",
        options=list(time_options.keys()),
        index=4
    )

    allow_skips = st.toggle(
        "Allow penalty-free skips",
        value=True
    )

    game_mode = st.selectbox(
        "Game mode",
        options=[
            "Free play",
            "Fixed rounds",
            "Target score"
        ],
        index=0
    )

    rounds = None
    target_score = None

    if game_mode == "Fixed rounds":

        rounds = st.number_input(
            "Number of rounds",
            min_value=1,
            max_value=100,
            value=10
        )

    elif game_mode == "Target score":

        target_score = st.number_input(
            "Target score",
            min_value=1,
            max_value=500,
            value=20
        )

    st.divider()

    if st.button(
        "Start Game",
        type="primary",
        width="stretch"
    ):

        st.session_state.game = GameEngine(
            team_names=team_names,
            time_limit=time_options[selected_time],
            allow_skips=allow_skips,
            game_mode=game_mode,
            max_rounds=rounds,
            target_score=target_score
        )

        reset_turn()

        st.session_state.screen = "game"
        st.rerun()


# ==========================================
# GAMEPLAY SCREEN
# ==========================================

elif st.session_state.screen == "game":

    game = st.session_state.game
    manager = st.session_state.card_manager

    st.markdown(
        f"""
        <div style="
            display:flex;
            align-items:baseline;
            justify-content:center;
            flex-wrap:wrap;
            gap:12px;
            margin:8px 0;
        ">
            <span style="font-size:28px; font-weight:700;">
                {game.current_team()}'s Turn
            </span>
            <span style="font-size:14px; opacity:0.65;">
                Round {game.current_round}
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )

    # --------------------------------------
    # REVEAL CARD
    # --------------------------------------

    if st.session_state.current_card is None:

        st.info(
            "Pass the device to the person acting. "
            "Everyone else, no peeking!"
        )

        if st.button(
            "Reveal Card",
            type="primary",
            width="stretch"
        ):

            card = manager.generate_card()

            if card is None:
                st.warning("No unused cards remaining.")
            else:
                st.session_state.current_card = card
                save_card_history()
                st.rerun()

    # --------------------------------------
    # DISPLAY CARD
    # --------------------------------------

    else:

        card = st.session_state.current_card

        @st.fragment(
            run_every=1.0 if st.session_state.turn_started else None
        )            
        def turn_controls():

            game = st.session_state.game

            # Countdown timer
            if st.session_state.turn_started:

                if game.time_limit is not None:

                    elapsed = (
                        time.monotonic()
                        - st.session_state.turn_start_time
                    )

                    remaining = max(
                        0,
                        game.time_limit - elapsed
                    )

                    if remaining <= 0:

                        st.session_state.turn_started = False

                        game.incorrect_answer()
                        reset_turn()

                        st.session_state.timer_expired = True

                        if game.game_over:
                            st.session_state.screen = "results"

                        st.rerun()

                    st.metric(
                        "Time Remaining",
                        f"{int(remaining + 0.999)} seconds"
                    )

                    st.progress(
                        remaining / game.time_limit
                    )

                else:
                    st.info("No time limit")

            # Display all three difficulties
            difficulties = [
                ("easy", "Easy", 1),
                ("medium", "Medium", 2),
                ("hard", "Hard", 3)
            ]

            if not st.session_state.turn_started:

                st.caption("Choose your challenge")

                for difficulty, label, points in difficulties:

                    if st.button(
                        f"{label.upper()} · {points} PT  \n**{card[difficulty]}**",
                        key=f"select_{difficulty}",
                        width="stretch"
                    ):

                        st.session_state.selected_difficulty = difficulty
                        st.session_state.turn_started = True
                        st.session_state.turn_start_time = time.monotonic()

                        st.rerun()


            # Active turn
            else:

                selected = (
                    st.session_state.selected_difficulty
                )

                points = game.POINTS[selected]

                st.subheader(f"{selected.title()} — {points} points")
                st.title(card[selected])

                correct_col, incorrect_col = st.columns(2)

                if correct_col.button(
                    f"Correct (+{points})",
                    type="primary",
                    width="stretch"
                ):
                    finish_turn(correct=True)

                if incorrect_col.button(
                    "End Turn (0 points)",
                    width="stretch"
                ):
                    finish_turn(correct=False)

            # Penalty-free skip
            if game.allow_skips:

                if st.button(
                    "Skip Card",
                    width="stretch"
                ):

                    new_card = manager.generate_card()

                    if new_card is None:

                        st.warning(
                            "No unused cards remaining."
                        )

                    else:

                        game.skip_card()

                        st.session_state.current_card = new_card
                        save_card_history()
                        # Keep the existing timer and
                        # selected difficulty if active.

                        st.rerun()

        turn_controls()

    if st.session_state.pop("timer_expired", False):
        st.warning("Time's up! Next team's turn.")
    if game.total_turns > 0:
        st.divider()

        st.markdown(
            "<p style='text-align:center; font-size:12px; "
            "font-weight:700; letter-spacing:1px; "
            "margin-bottom:0;'>CAMP SCOREBOARD</p>",
            unsafe_allow_html=True
        )

        columns = st.columns(min(len(game.team_names), 3))

        for i, team in enumerate(game.team_names):
            with columns[i % len(columns)]:
                st.markdown(
                    f"""
                    <div style="
                        background-color:#E8D9B9;
                        border-radius:8px;
                        padding:6px;
                        text-align:center;
                        margin-bottom:4px;
                        overflow-wrap:anywhere;
                    ">
                        <div style="font-size:13px;">
                            {team}
                        </div>
                        <div style="font-size:22px;
                                    font-weight:800;">
                            {game.scores[i]}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.divider()

    st.caption(
        f"Unique cards remaining: "
        f"{manager.remaining_cards()}"
    )

    if st.button(
        "End Game",
        width="stretch"
    ):
        end_game()


# ==========================================
# RESULTS SCREEN
# ==========================================

elif st.session_state.screen == "results":

    game = st.session_state.game

    st.header("Pack Up Camp")

    winners = game.get_winners()

    if len(winners) == 1:

        st.success(
            f"🏆 {winners[0]} wins!"
        )

        st.balloons()

    else:

        st.success(
            f"It's a tie! {', '.join(winners)}"
        )

    st.subheader("Final Scoreboard")

    scoreboard = sorted(
        game.get_scoreboard(),
        key=lambda team: team["score"],
        reverse=True
    )

    for position, team in enumerate(scoreboard, start=1):

        st.write(
            f"**{position}. {team['team']}**"
            f" — {team['score']} points"
        )

    st.divider()

    st.write(
        f"Total turns: {game.total_turns}"
    )

    st.write(
        f"Cards skipped: {game.total_skips}"
    )

    if st.button(
        "Play Again",
        type="primary",
        width="stretch"
    ):

        reset_turn()

        st.session_state.screen = "setup"
        st.rerun()

    if st.button(
        "Reset Card History",
        width="stretch"
    ):

        st.session_state.card_manager.reset_history()
        save_card_history()
        st.success("Card history reset.")


# ==========================================
# FOOTER
# ==========================================

if st.session_state.screen == "home":
    st.markdown(
        f"""
        <div style="
            position: fixed;
            bottom: 20px;
            left: 0;
            width: 100%;
            text-align: center;
            font-size: 12px;
            opacity: 0.5;
        ">
            {APP_VERSION}
        </div>
        """,
        unsafe_allow_html=True
    )
else:
    st.divider()
    st.caption(f"{APP_NAME} | {APP_VERSION}")
