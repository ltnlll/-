

import streamlit as st
import itertools
import random

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Neucha&display=swap');
h1 {
    color: #DCC9A9 !important
}

h2, h3, .stSubheader {
    color: #DCC9A9 !important
}

.stApp {
    background-color: #4E6851 !important;
}

* {
    font-family: 'Neucha', cursive;
}

.stButton {
    display: flex;
    justify-content: center;
}

.stButton > button {
    background-color: #DCC9A9 !important;
    color: #1A1A1A;
    border: 2px solid #DCC9A9 !important;
    border-radius: 30px;
    font-weight: bold;
    font-size: 22px;
}

.stButton > button:hover {
    background-color: #DCC9A9 !important;
    color: #;
    border: 2px solid #DCC9A9 !important;
}
</style>
""", unsafe_allow_html=True)


st.set_page_config(page_title='киберсваха')
st.title("КИБЕРСВАХА")
st.subheader("к алтарю")

жертвы = ['зита', 'джемма', 'рене', 'маргарита', 'доминикино', 'мартини', 'галли', 'филька']
пары = list(itertools.combinations(жертвы, 2))
тройки = list(itertools.combinations(жертвы, 3))
давай_поженимся = пары + тройки
давай_поженимся = [
    союз for союз in давай_поженимся 
    if not ({'рене', 'маргарита'} <= set(союз))
]

алтарь = {
    ('рене', 'филька'): 'рители',
    ('филька', 'джемма'): 'риолла',
    ('джемма', 'мартини'): 'чезахуйня',
    ('мартини', 'филька'): 'алкомуха',
    ('маргарита', 'филька'): 'феличита',
    ('зита', 'филька'): 'риорита'
}
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("случайности не случайны", key="btn_random", use_container_width=True):
        союз = random.choice(давай_поженимся)
        
        if союз in алтарь:
            st.markdown(f"<div style='font-family: Neucha, cursive; color: #DCC9A9; font-size: 24px; text-align: center;'>✨ Союз заключён: {алтарь[союз]} ✨</div>", unsafe_allow_html=True)
        else:
            перевертыш = (союз[1], союз[0])
            if перевертыш in алтарь:
                st.markdown(f"<div style='font-family: Neucha, cursive; color: #DCC9A9; font-size: 24px; text-align: center;'>✨ Союз заключён: {алтарь[перевертыш]} ✨</div>", unsafe_allow_html=True)
            else:
                if len(союз) == 2:
                    st.markdown(f"<div style='font-family: Neucha, cursive; color: #1A1A1A; font-size: 24px; text-align: center;'>счастья молодым: {союз[0]} и {союз[1]}</div>", unsafe_allow_html=True)
                else:
                    st.markdown(f"<div style='font-family: Neucha, cursive; color: #1A1A1A; font-size: 24px; text-align: center;'>счастья молодым: {', '.join(союз[:-1])} и {союз[-1]}</div>", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("классический брак", key="btn_pairs", use_container_width=True):
        союз = random.choice(пары)
        
        if союз in алтарь:
            st.markdown(f"<div style='font-family: Neucha, cursive; color: #DCC9A9; font-size: 24px; text-align: center;'>союз заключён: {алтарь[союз]}</div>", unsafe_allow_html=True)
        else:
            перевертыш = (союз[1], союз[0])
            if перевертыш in алтарь:
                st.markdown(f"<div style='font-family: Neucha, cursive; color: #DCC9A9; font-size: 24px; text-align: center;'>союз заключён: {алтарь[перевертыш]}</div>", unsafe_allow_html=True)
            else:
                st.markdown(f"<div style='font-family: Neucha, cursive; color: #DCC9A9; font-size: 24px; text-align: center;'>счастья молодым: {союз[0]} и {союз[1]}</div>", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    if st.button("счастливый полиаморный брак", key="btn_triplets", use_container_width=True):
        союз = random.choice(тройки)
        
        if союз in алтарь:
            st.markdown(f"<div style='font-family: Neucha, cursive; color: #DCC9A9; font-size: 24px; text-align: center;'>союз заключён: {алтарь[союз]} </div>", unsafe_allow_html=True)
        else:
            перевертыш = (союз[1], союз[0])
            if перевертыш in алтарь:
                st.markdown(f"<div style='font-family: Neucha, cursive; color: #DCC9A9; font-size: 24px; text-align: center;'>союз заключён: {алтарь[перевертыш]}</div>", unsafe_allow_html=True)
            else:
                st.markdown(f"<div style='font-family: Neucha, cursive; color: #DCC9A9; font-size: 24px; text-align: center;'>счастья молодым: {', '.join(союз[:-1])} и {союз[-1]}</div>", unsafe_allow_html=True)