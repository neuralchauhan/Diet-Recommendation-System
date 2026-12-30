import streamlit as st

st.set_page_config(page_title="Workout Recommendation", page_icon="🏋️")

st.title("🏋️ Workout Recommendation")
st.markdown("Personalized workouts tailored to your goal, level, and equipment access — plus YouTube demos!")

# ---------------- USER INPUTS ---------------- #
goal = st.selectbox("What's your fitness goal?", ["Fat Loss", "Muscle Gain", "General Fitness"])
level = st.selectbox("Your current fitness level:", ["Beginner", "Intermediate", "Advanced"])
equipment = st.radio("Do you have access to equipment?", ["Yes", "No"])

st.markdown("---")

# ------------- GENERATE WORKOUT ---------------- #
if st.button("💪 Generate My Workout Plan"):
    st.subheader("✅ Your Personalized Workout Plan")

    # Summary
    st.write(f"**Goal:** {goal}")
    st.write(f"**Level:** {level}")
    st.write(f"**Equipment:** {equipment}")

    st.markdown("---")

    # General tips
    if goal == "Fat Loss":
        st.write("Focus on high-intensity workouts and full-body circuits.")
    elif goal == "Muscle Gain":
        st.write("Prioritize strength training with progressive overload.")
    else:
        st.write("Incorporate balance: strength + cardio + mobility.")

    st.markdown("### 🎥 Workout Video Demo")

    # --- VIDEO RECOMMENDATIONS --- #
    video_links = {
        "Fat Loss": {
            "Beginner": {
                "Yes": "https://www.youtube.com/watch?v=ml6cT4AZdqI",   # 20-min fat burn
                "No":  "https://www.youtube.com/watch?v=UBMk30rjy0o"    # 30-min HIIT no equipment
            },
            "Intermediate": {
                "Yes": "https://www.youtube.com/watch?v=50kH47ZztHs",   # Intense fat loss
                "No":  "https://www.youtube.com/watch?v=2pLT-olgUJs"    # Home cardio
            },
            "Advanced": {
                "Yes": "https://www.youtube.com/watch?v=4sUGg9mcMGU",   # Insane HIIT with equipment
                "No":  "https://www.youtube.com/watch?v=q20pLhdoEoY"    # Intense bodyweight HIIT
            }
        },
        "Muscle Gain": {
            "Beginner": {
                "Yes": "https://www.youtube.com/watch?v=U0bhE67HuDY",   # Dumbbell full body
                "No":  "https://www.youtube.com/watch?v=05aLjPViVCs"    # Beginner bodyweight
            },
            "Intermediate": {
                "Yes": "https://www.youtube.com/watch?v=B12MXF0bSFo",   # Push pull split with equipment
                "No":  "https://www.youtube.com/watch?v=-MRNjTr6xrE"    # Muscle gain bodyweight
            },
            "Advanced": {
                "Yes": "https://www.youtube.com/watch?v=9zt6Hc84rjg",   # Full gym workout
                "No":  "https://www.youtube.com/watch?v=Jh884aDUXMg"    # Advanced bodyweight routine
            }
        },
        "General Fitness": {
            "Beginner": {
                "Yes": "https://www.youtube.com/watch?v=uzS7SHntqMo",   # Total body intro
                "No":  "https://www.youtube.com/watch?v=wIynl3at0Rs"    # Home beginner full body
            },
            "Intermediate": {
                "Yes": "https://www.youtube.com/watch?v=l0gDqsSUtWo",   # Dumbbell total body
                "No":  "https://www.youtube.com/watch?v=R0mMyV5OtcM"    # Intermediate bodyweight
            },
            "Advanced": {
                "Yes": "https://www.youtube.com/watch?v=XxuRSjER3Qk",   # Elite full body dumbbell
                "No":  "https://www.youtube.com/watch?v=UIPvIYsjfpo"    # No equipment intense full body
            }
        }
    }

    # Get the correct video
    selected_video = video_links[goal][level][equipment]
    st.video(selected_video)

    st.success("You're all set! Stay consistent and come back tomorrow 🔁")
