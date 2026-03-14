import streamlit as st

st.set_page_config(page_title='Very Simple App', layout='centered')

st.title('Very Simple App')

name = st.text_input('Enter your name')
if st.button('Greet'):
    st.success(f'Hello, {name or "there"}!')

st.write('---')
num = st.slider('Pick a number', 0, 100, 10)
st.write('Square:', num * num)
