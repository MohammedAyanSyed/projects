import streamlit as st
import streamlit_option_menu as menu
from Home import home
from Project_Workflow import workflow
from Prediction import prediction

pages = ['Home','Project Workflow','Prediction']

st.set_page_config(layout='wide')
st.markdown("""<style>.block-container { 
        padding-top: 2rem;
        padding-left: 1rem}
        </style>""",unsafe_allow_html=True)
st.markdown("""<style>[data-testid="stSidebar"] h1 {
        font-size: 2rem;
        margin-top: 0;     
    }</style>""",unsafe_allow_html=True)

with st.sidebar :
    st.title('Late Delivery Risk Prediction 🚚️')
    selected = menu.option_menu(
        menu_title='',
        options = pages,
        icons=["house","graph-up","gear","speedometer2"],
        menu_icon="cast",
    )
if selected == 'Home':
    home()
    for i in range(10):
        st.write('\n')
elif selected == 'Project Workflow':
    workflow()
    for i in range(10):
        st.write('\n')

elif selected == 'Prediction':
        prediction()
st.sidebar.divider()
st.sidebar.markdown('***Predict, Prevent, Delivery On Time***')
st.sidebar.markdown("""
        <svg width="200" height="100" viewBox="0 0 24 24"
             fill="none" stroke="currentColor"
             stroke-width="1.5">
          <path d="M3 7L12 3L21 7L12 11L3 7Z"/>
          <path d="M3 7V17L12 21L21 17V7"/>
          <path d="M12 11V21"/>
        </svg>
        """, unsafe_allow_html=True)
