import random
import streamlit as st

# 1. PAGE CONFIGURATION
st.set_page_config(page_title="Cartoon Tic Tac Toe", page_icon="🎮", layout="centered")

# Custom Cartoonish UI Styling
st.markdown("""
    <style>
    .stApp { 
        background-color: #FFDEE9; 
        background-image: linear-gradient(0deg, #FFDEE9 0%, #B5FFFC 100%); 
    }
    
    .stApp, p, div, label, span, h1, h2, h3, h4, h5, h6 {
        font-family: 'Comic Sans MS', sans-serif !important;
        color: #2C3E50 !important;
    }

    .title-text { 
        font-family: 'Comic Sans MS', sans-serif !important; 
        text-align: center; 
        color: #2C3E50 !important; 
        font-size: 3rem; 
        text-shadow: 2px 2px 0px #FFF, 4px 4px 0px #2C3E50; 
        margin-bottom: 30px; 
    }

    .lobby-box {
        background: rgba(255, 255, 255, 0.9);
        padding: 35px;
        border-radius: 25px;
        border: 4px solid #2C3E50;
        box-shadow: 6px 6px 0px #2C3E50;
        margin-top: 10px;
    }

    div[data-testid="stRadio"] label {
        font-size: 1.2rem !important;
        font-weight: bold !important;
        padding-top: 5px !important;
        padding-bottom: 5px !important;
        color: #2C3E50 !important;
    }
    div[data-testid="stRadio"] div[role="radiogroup"] {
        gap: 10px !important;
    }

    div[data-baseweb="input"] {
        background-color: #FFFFFF !important;
        border: 3px solid #2C3E50 !important;
        border-radius: 12px !important;
    }
    div[data-baseweb="input"] input {
        color: #2C3E50 !important;
        font-family: 'Comic Sans MS', sans-serif !important;
        font-weight: bold !important;
        font-size: 1.1rem !important;
        background-color: #FFFFFF !important;
    }

    .scoreboard {
        display: flex;
        justify-content: space-around;
        background: #FFFFFF;
        border: 4px solid #2C3E50;
        border-radius: 15px;
        padding: 10px;
        margin-bottom: 20px;
        box-shadow: 4px 4px 0px #2C3E50;
    }
    .score-box {
        text-align: center;
        font-weight: bold;
        font-size: 1.1rem;
        color: #2C3E50 !important;
    }
    .score-num {
        font-size: 1.8rem;
        color: #EF476F !important;
    }

    .status-bubble { 
        text-align: center; 
        font-size: 1.5rem; 
        font-weight: bold; 
        background: white; 
        padding: 10px; 
        border-radius: 20px; 
        border: 4px solid #2C3E50; 
        box-shadow: 4px 4px 0px #2C3E50; 
        margin-bottom: 25px; 
        color: #2C3E50 !important; 
    }

    div.stButton > button { 
        width: 100px !important; 
        height: 100px !important; 
        margin: 0 auto !important;
        display: block !important;
        font-family: 'Comic Sans MS', sans-serif !important;
        font-size: 2.8rem !important; 
        font-weight: bold !important;
        background-color: #FFFFFF !important; 
        border: 4px solid #2C3E50 !important; 
        border-radius: 18px !important; 
        box-shadow: 0px 6px 0px #BDC3C7 !important; 
        transition: all 0.1s ease; 
    }
    div.stButton > button:active { 
        transform: translateY(4px) !important; 
        box-shadow: 0px 2px 0px #BDC3C7 !important; 
    }

    div.action-btn-container div.stButton > button { 
        width: 140px !important;  
        height: 55px !important; 
        font-size: 1.1rem !important; 
        background-color: #06D6A0 !important; 
        color: #2C3E50 !important; 
        box-shadow: 4px 4px 0px #2C3E50 !important; 
        border-radius: 14px !important;
        margin: 0 auto !important;
    }
    div.action-btn-container div.stButton > button:active {
        transform: translateY(2px) !important; 
        box-shadow: 2px 2px 0px #2C3E50 !important;
    }
    </style>
""", unsafe_allow_html=True)

# 2. YOUR ORIGINAL EVALUATION LOGIC
def evaluate(b):
    for row in range(0, 3):
        if b[row][0] == b[row][1] and b[row][1] == b[row][2]:
            if b[row][0] == 'x': return 10
            elif b[row][0] == 'o': return -10
    for col in range(0, 3):
        if b[0][col] == b[1][col] and b[1][col] == b[2][col]:
            if b[0][col] == 'x': return 10
            elif b[0][col] == 'o': return -10
    if b[0][0] == b[1][1] and b[1][1] == b[2][2]:
        if b[0][0] == 'x': return 10
        elif b[0][0] == 'o': return -10
    if b[0][2] == b[1][1] and b[1][1] == b[2][0]:
        if b[0][2] == 'x': return 10
        elif b[0][2] == 'o': return -10
    return 0

# 3. INITIALIZE STATE MANAGEMENT VARIABLES
if 'page' not in st.session_state:
    st.session_state.page = "lobby"
    st.session_state.game_mode = "PvP"
    st.session_state.bot_difficulty = "Easy"
    st.session_state.player_x_name = "Player X"
    st.session_state.player_o_name = "Player O"
    
    st.session_state.board = [['_' for _ in range(3)] for _ in range(3)]
    st.session_state.turn = 'x'
    st.session_state.game_over = False
    st.session_state.score_updated = False
    
    st.session_state.wins_x = 0
    st.session_state.wins_o = 0
    st.session_state.draws = 0

def start_new_round():
    st.session_state.board = [['_' for _ in range(3)] for _ in range(3)]
    st.session_state.turn = 'x'
    st.session_state.game_over = False
    st.session_state.score_updated = False

def exit_to_lobby():
    st.session_state.page = "lobby"
    st.session_state.wins_x = 0
    st.session_state.wins_o = 0
    st.session_state.draws = 0
    start_new_round()

# --- ADAPTIVE MULTI-LEVEL BOT ALGORITHM ---
def bot_make_move():
    b = st.session_state.board
    level = st.session_state.bot_difficulty
    
    empty_cells = []
    for r in range(3):
        for c in range(3):
            if b[r][c] == '_':
                empty_cells.append((r, c))
                
    if not empty_cells:
        return

    # --- LEVEL CONFIGURATION PASSES ---
    
    # 1. Immediate Win Check (Checked by Moderate, Hard, Very Hard)
    if level in ["Moderate", "Hard", "Very Hard"]:
        for r, c in empty_cells:
            b[r][c] = 'o'
            if evaluate(b) == -10:
                return
            b[r][c] = '_'

    # 2. Immediate Block Check
    if level == "Moderate":
        # Moderate blocks randomly with a 50% probability rate
        if random.random() < 0.5:
            for r, c in empty_cells:
                b[r][c] = 'x'
                if evaluate(b) == 10:
                    b[r][c] = 'o'
                    return
                b[r][c] = '_'
    elif level in ["Hard", "Very Hard"]:
        # Hard and Very Hard never miss a blocking opportunity
        for r, c in empty_cells:
            b[r][c] = 'x'
            if evaluate(b) == 10:
                b[r][c] = 'o'
                return
            b[r][c] = '_'

    # 3. Strategic Position Analysis (Center Square Check)
    if level in ["Hard", "Very Hard"]:
        if (1, 1) in empty_cells:
            b[1][1] = 'o'
            return

    # 4. Corner Priority Lock (Exclusive to Very Hard layer)
    if level == "Very Hard":
        corners = [(0, 0), (0, 2), (2, 0), (2, 2)]
        available_corners = [pos for pos in corners if pos in empty_cells]
        if available_corners:
            r, c = random.choice(available_corners)
            b[r][c] = 'o'
            return

    # 5. Default Fallback Move (Purely Random selection)
    r, c = random.choice(empty_cells)
    b[r][c] = 'o'

# --- PAGE 1: LOBBY SELECTOR ---
if st.session_state.page == "lobby":
    st.markdown('<div class="title-text">Tic Tac Toe! 🎮</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="lobby-box">', unsafe_allow_html=True)
    st.markdown("<h2 style='margin-top:0; font-size:1.6rem;'>Select Game Mode:</h2>", unsafe_allow_html=True)
    
    mode = st.radio("Choose who to play against:", ["Pass & Play (Player vs Player)", "Vs Computer (Player vs Bot)"], label_visibility="collapsed")
    
    # Render difficulty selector only if playing against the bot
    if mode == "Vs Computer (Player vs Bot)":
        st.markdown("<br><h2 style='margin-top:0; font-size:1.6rem;'>Select Bot Difficulty:</h2>", unsafe_allow_html=True)
        bot_diff = st.radio("Choose difficulty:", ["Easy", "Moderate", "Hard", "Very Hard"], horizontal=True, label_visibility="collapsed")
        st.session_state.bot_difficulty = bot_diff
    
    st.markdown("<hr style='border:2px dashed #2C3E50;'>", unsafe_allow_html=True)
    st.markdown("<h2 style='font-size:1.6rem;'>Enter Player Details:</h2>", unsafe_allow_html=True)
    
    if mode == "Pass & Play (Player vs Player)":
        st.session_state.game_mode = "PvP"
        name_x = st.text_input("Player 1 Name (❌):", value="Player X")
        name_o = st.text_input("Player 2 Name (⭕):", value="Player O")
        st.session_state.player_x_name = name_x if name_x.strip() else "Player X"
        st.session_state.player_o_name = name_o if name_o.strip() else "Player O"
    else:
        st.session_state.game_mode = "PvB"
        name_x = st.text_input("Your Name (❌):", value="Player X")
        st.session_state.player_x_name = name_x if name_x.strip() else "Player X"
        st.session_state.player_o_name = f"🤖 Bot ({st.session_state.bot_difficulty})"

    st.write("")
    st.markdown('<div class="action-btn-container">', unsafe_allow_html=True)
    if st.button("Start Match! 🚀"):
        st.session_state.page = "game"
        st.rerun()
    st.markdown('</div></div>', unsafe_allow_html=True)

# --- PAGE 2: MAIN GAME BOARD ---
elif st.session_state.page == "game":
    st.markdown('<div class="title-text">Tic Tac Toe!</div>', unsafe_allow_html=True)

    st.markdown(f"""
        <div class="scoreboard">
            <div class="score-box">❌ {st.session_state.player_x_name}<br><span class="score-num">{st.session_state.wins_x}</span></div>
            <div class="score-box">🤝 Draws<br><span class="score-num">{st.session_state.draws}</span></div>
            <div class="score-box">⭕ {st.session_state.player_o_name}<br><span class="score-num">{st.session_state.wins_o}</span></div>
        </div>
    """, unsafe_allow_html=True)

    score = evaluate(st.session_state.board)
    has_moves_left = any('_' in row for row in st.session_state.board)

    if score == 10:
        status_msg = f"🎉 {st.session_state.player_x_name} Wins This Round!! 🎉"
        st.session_state.game_over = True
        if not st.session_state.score_updated:
            st.session_state.wins_x += 1
            st.session_state.score_updated = True
    elif score == -10:
        status_msg = f"🎉 {st.session_state.player_o_name} Wins This Round!! 🎉"
        st.session_state.game_over = True
        if not st.session_state.score_updated:
            st.session_state.wins_o += 1
            st.session_state.score_updated = True
    elif not has_moves_left:
        status_msg = "🤝 It's a Friendly Draw! 🤝"
        st.session_state.game_over = True
        if not st.session_state.score_updated:
            st.session_state.draws += 1
            st.session_state.score_updated = True
    else:
        current_name = st.session_state.player_x_name if st.session_state.turn == 'x' else st.session_state.player_o_name
        icon = "❌" if st.session_state.turn == 'x' else "⭕"
        status_msg = f"{icon} {current_name}'s Turn"

    st.markdown(f'<div class="status-bubble">{status_msg}</div>', unsafe_allow_html=True)

    outer_cols = st.columns([1, 2.5, 1])
    with outer_cols[1]:
        for i in range(3):
            row_cols = st.columns(3)
            for j in range(3):
                cell_val = st.session_state.board[i][j]
                
                if cell_val == 'x':
                    label = "❌"
                elif cell_val == 'o':
                    label = "⭕"
                else:
                    label = " "
                
                if row_cols[j].button(label, key=f"grid_btn_{i}_{j}", disabled=(cell_val != '_' or st.session_state.game_over)):
                    st.session_state.board[i][j] = st.session_state.turn
                    
                    if st.session_state.game_mode == "PvB":
                        if evaluate(st.session_state.board) == 0 and any('_' in r for r in st.session_state.board):
                            bot_make_move()
                    else:
                        st.session_state.turn = 'o' if st.session_state.turn == 'x' else 'x'
                        
                    st.rerun()

        st.write("") 
        st.markdown('<div class="action-btn-container">', unsafe_allow_html=True)
        control_cols = st.columns(2)
        with control_cols[0]:
            st.button("Next Round 🔄", on_click=start_new_round, key="next_round_act")
        with control_cols[1]:
            st.button("Main Menu 🏠", on_click=exit_to_lobby, key="exit_lobby_act")
        st.markdown('</div>', unsafe_allow_html=True)