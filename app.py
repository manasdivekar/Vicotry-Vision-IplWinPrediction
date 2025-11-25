import streamlit as st
import pickle
import pandas as pd
import numpy as np

# Load models
pipe_rf = pickle.load(open('pipe.pkl', 'rb'))          # Win probability model
linear_regressor = pickle.load(open('model.pkl', 'rb'))   # First innings score predictor

teams = ['Sunrisers Hyderabad', 'Mumbai Indians', 'Royal Challengers Bangalore',
         'Kolkata Knight Riders', 'Kings XI Punjab', 'Chennai Super Kings',
         'Rajasthan Royals', 'Delhi Capitals']

team_images = {
    'Sunrisers Hyderabad': 'https://media.crictracker.com/media/attachments/1669546081953_Sunrisers-Hyderabad.jpeg',
    'Mumbai Indians': 'https://media.crictracker.com/media/attachments/1680698558309_Mumbai-Indians-new-logo.jpeg',
    'Royal Challengers Bangalore': 'https://media.crictracker.com/media/attachments/1674557817477_Royal-Challengers-Bangalore.jpeg',
    'Kolkata Knight Riders': 'https://media.crictracker.com/media/attachments/1671612736819_KKR-logo.jpeg',
    'Kings XI Punjab': 'https://media.crictracker.com/media/attachments/1671443590572_Punjab-Kings.jpeg',
    'Chennai Super Kings': 'https://media.crictracker.com/media/attachments/1674543242945_CSK-Logo.jpeg',
    'Rajasthan Royals': 'https://media.crictracker.com/media/attachments/1674647344276_Rajasthan-Royals-Logo.jpeg',
    'Delhi Capitals': 'https://media.crictracker.com/media/featureimage/Delhi-Capitals-logo-1.jpg'
}

cities = ['Hyderabad', 'Bangalore', 'Mumbai', 'Indore', 'Kolkata', 'Delhi',
          'Chandigarh', 'Jaipur', 'Chennai', 'Cape Town', 'Port Elizabeth',
          'Durban', 'Centurion', 'East London', 'Johannesburg', 'Kimberley',
          'Bloemfontein', 'Ahmedabad', 'Cuttack', 'Nagpur', 'Dharamsala',
          'Visakhapatnam', 'Pune', 'Raipur', 'Ranchi', 'Abu Dhabi',
          'Sharjah', 'Mohali', 'Bengaluru']

st.set_page_config(page_title="Victory Vision", layout="centered")
st.title('Victory Vision - IPL Win Predictor')

# ====================== Innings Selection ======================
innings = st.radio("Select Current Innings", ["1st Innings", "2nd Innings"], horizontal=True)

# ====================== Team Selection ======================
col1, col2 = st.columns(2)
with col1:
    batting_team = st.selectbox('Batting Team', sorted(teams))
    st.image(team_images.get(batting_team, ""), width=130, caption=batting_team)
with col2:
    bowling_team = st.selectbox('Bowling Team', sorted(teams))
    st.image(team_images.get(bowling_team, ""), width=130, caption=bowling_team)

selected_city = st.selectbox('Host City', sorted(cities))

# ====================== Current Match State ======================
col3, col4, col5 = st.columns(3)
with col3:
    overs = st.number_input('Overs Completed', min_value=0.0, max_value=20.0, value=5.0, step=0.1)
with col4:
    score = st.number_input(f'Current Score ({batting_team})', min_value=0, value=40, step=1)
with col5:
    wickets = st.number_input('Wickets Fallen', min_value=0, max_value=10, value=2, step=1)

# ====================== Conditional Inputs ======================

# Only show Last 5 Overs stats in 1st innings
if innings == "1st Innings":
    st.subheader("Last 5 Overs Performance (Required for Score Prediction)")
    col6, col7 = st.columns(2)
    with col6:
        runs_last_5 = st.number_input('Runs Scored in Last 5 Overs', min_value=0, max_value=180, value=45, step=1)
    with col7:
        wickets_last_5 = st.number_input('Wickets Lost in Last 5 Overs', min_value=0, max_value=10, value=1, step=1)
else:
    runs_last_5 = None
    wickets_last_5 = None

# Only show Target in 2nd innings
target = None
if innings == "2nd Innings":
    target = st.number_input('Target Set by First Innings Team', min_value=1, value=170, step=5)
else:
    st.info("First Innings Mode: We will predict the final score and both teams' win chances!")

# ====================== Prediction Logic ======================
def predict_first_innings_total():
    # Mapping modern → old team names (required for model.pkl)
    team_mapping = {
        'Delhi Capitals': 'Delhi Daredevils',
        'Punjab Kings': 'Kings XI Punjab',  # future-proof
    }
    bat_old = team_mapping.get(batting_team, batting_team)
    bowl_old = team_mapping.get(bowling_team, bowling_team)
    
    team_order = ['Chennai Super Kings','Delhi Daredevils','Kings XI Punjab','Kolkata Knight Riders',
                  'Mumbai Indians','Rajasthan Royals','Royal Challengers Bangalore','Sunrisers Hyderabad']
    
    if bat_old not in team_order or bowl_old not in team_order:
        st.error(f"Team name issue: '{batting_team}' or '{bowling_team}' not supported by first innings model.")
        return 170

    temp_array = []
    temp_array += [1 if bat_old == t else 0 for t in team_order]   # batting one-hot
    temp_array += [1 if bowl_old == t else 0 for t in team_order]  # bowling one-hot
    temp_array += [overs, score, wickets, runs_last_5, wickets_last_5]

    input_array = np.array([temp_array])
    predicted = int(linear_regressor.predict(input_array)[0])
    return max(100, min(predicted, 300))  # realistic clamp

def get_win_probability_2nd_innings():
    runs_left = target - score
    balls_left = max(0, 120 - int(overs * 6))
    wickets_left = 10 - wickets
    crr = score / overs if overs > 0 else 0
    rrr = (runs_left * 6) / balls_left if balls_left > 0 else 0

    input_df = pd.DataFrame({
        'batting_team': [batting_team],
        'bowling_team': [bowling_team],
        'city': [selected_city],
        'runs_left': [runs_left],
        'balls_left': [balls_left],
        'wickets': [wickets_left],
        'total_runs_x': [target],
        'crr': [crr],
        'rrr': [rrr]
    })

    result = pipe_rf.predict_proba(input_df)[0]
    win_prob = result[1] * 100
    loss_prob = result[0] * 100
    return round(win_prob, 2), round(loss_prob, 2)

def simulate_first_innings_win_probs(predicted_total):
    simulated_targets = np.clip(np.random.normal(predicted_total, 15.85, 1000), 100, 280)
    chase_probs = []
    for t in simulated_targets:
        runs_left = t - 0
        balls_left = 120
        wickets_left = 10
        crr = 0
        rrr = (t * 6) / 120

        df = pd.DataFrame({
            'batting_team': [bowling_team],
            'bowling_team': [batting_team],
            'city': [selected_city],
            'runs_left': [runs_left],
            'balls_left': [balls_left],
            'wickets': [wickets_left],
            'total_runs_x': [int(t)],
            'crr': [crr],
            'rrr': [rrr]
        })
        prob = pipe_rf.predict_proba(df)[0][1] * 100
        chase_probs.append(prob)
    
    return np.mean(chase_probs), np.percentile(chase_probs, [5, 95])

# ====================== Predict Button ======================
if st.button('Predict Win Probability', type="primary"):
    if batting_team == bowling_team:
        st.error("Batting and Bowling teams cannot be the same!")
    elif innings == "1st Innings" and overs < 5:
        st.warning("For accurate first innings prediction, enter stats after at least 5 overs.")
    else:
        # Input validation for last 5 overs (only in 1st innings)
        if innings == "1st Innings":
            if runs_last_5 > score or wickets_last_5 > wickets:
                st.error("Last 5 overs runs/wickets cannot exceed current total!")
                st.stop()  # Stop execution if invalid
        with st.spinner("Predicting..."):
            if innings == "1st Innings":
                predicted_total = predict_first_innings_total()
                avg_chase_win_prob, (ci_low, ci_high) = simulate_first_innings_win_probs(predicted_total)

                st.success(f"**Predicted Final Score: {batting_team} → {predicted_total}/?**")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.metric(f"{batting_team} Win Probability", f"{100 - avg_chase_win_prob:.1f}%")
                with col2:
                    st.metric(f"{bowling_team} Win Probability (Chasing)", f"{avg_chase_win_prob:.1f}%")
                
                st.info(f"95% Confidence Interval for {bowling_team} win: {ci_low:.0f}% – {ci_high:.0f}%")

            else:  # 2nd Innings
                win_prob_bat, win_prob_bowl = get_win_probability_2nd_innings()
                required_rr = ((target - score) * 6) / max(1, (120 - overs*6))

                st.success("**2nd Innings Live Prediction**")
                col1, col2 = st.columns(2)
                with col1:
                    st.metric(f"{batting_team} (Chasing)", f"{win_prob_bat}%")
                with col2:
                    st.metric(f"{bowling_team} (Defending)", f"{win_prob_bowl}%")
                
                st.info(f"Required Run Rate: **{required_rr:.2f}** | Balls Remaining: {max(0, 120 - int(overs*6))}")

        st.balloons()