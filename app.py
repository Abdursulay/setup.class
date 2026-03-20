import streamlit as st
import pandas as pd
import numpy as np

def main():
    st.set_page_config(page_title="Simple Streamlit App", page_icon="🌟")
    
    st.title("🌟 Simple Streamlit App")
    st.write("Welcome to your beautifully simple Streamlit application!")
    
    st.header("Interactive Elements")
    
    # Simple text input
    name = st.text_input("What is your name?", "Guest")
    st.write(f"Hello, **{name}**!")
    
    # Slider
    age = st.slider("Select your age", 0, 100, 25)
    st.write(f"You selected: {age}")
    
    st.header("Data Visualization")
    
    # Generate random data
    chart_data = pd.DataFrame(
        np.random.randn(20, 3),
        columns=['A', 'B', 'C']
    )
    
    # Display a line chart
    st.line_chart(chart_data)
    
    # Fun button
    if st.button("Click me for a surprise!"):
        st.balloons()
        st.success("Yay! You did it!")

if __name__ == "__main__":
    main()
