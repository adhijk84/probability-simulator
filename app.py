import streamlit as st
import random
import pandas as pd
import matplotlib.pyplot as plt

st.title("🎲 Probability Simulator")

# User input
experiment = st.selectbox("Choose Experiment", ["Coin Toss", "Dice Roll"])
trials = st.slider("Number of Trials", 10, 10000, 100)

# Run simulation
if st.button("Run Simulation"):

    if experiment == "Coin Toss":
        results = [random.choice(["Heads", "Tails"]) for _ in range(trials)]
        theoretical = {"Heads": 0.5, "Tails": 0.5}

    else:
        results = [random.randint(1, 6) for _ in range(trials)]
        theoretical = {i: 1/6 for i in range(1, 7)}

    # Convert to DataFrame
    df = pd.DataFrame(results, columns=["Result"])

    # Frequency
    frequency = df["Result"].value_counts().sort_index()
    st.subheader("Frequency")
    st.write(frequency)

    # Experimental Probability
    probability = frequency / trials
    st.subheader("Experimental Probability")
    st.write(probability)

    # Theoretical Probability
    st.subheader("Theoretical Probability")
    st.write(theoretical)

    # Comparison
    st.subheader("Comparison")
    comparison_df = pd.DataFrame({
        "Experimental": probability,
        "Theoretical": pd.Series(theoretical)
    })
    st.write(comparison_df)

    # Graph
    st.subheader("Distribution")
    fig, ax = plt.subplots()
    frequency.plot(kind="bar", ax=ax)
    st.pyplot(fig)

# Explanation
st.subheader("Why Simulation Converges to True Probability")
st.write("""
As the number of trials increases, experimental probability approaches 
the theoretical probability. This is due to the Law of Large Numbers.

Small trials → more randomness  
Large trials → stable results close to true probability  
""")