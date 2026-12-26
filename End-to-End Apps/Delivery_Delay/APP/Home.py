def home():
    import streamlit as st
    from pathlib import Path
    import graphviz

    path = Path(__file__).resolve().parent.parent
    with st.container():
        col1,col2 = st.columns([4.5,5.5])
        with col1:
            st.write('\n')
            col1.title('Late Delivery :blue[**Risk Prediction**]')
            col1.write('An intelligent ML solution to predict the risk of late delivery in e-commerce orders,'
                   'helping businesses optimize logistics and improve customer satisfaction.')
            col1.write('By providing early risk predictions, the system supports proactive decision-making and better'
                   'delivery planning.')
        with col2:
            cover = path / 'images' / 'cover_image.png'
            st.image(str(cover))
    with st.container():
        st.subheader(':blue[⚙] &nbsp;Project Workflow')
        dot = graphviz.Digraph(graph_attr={'rankdir':'LR','bgcolor':'transparent'})
        dot.node('A', 'Data Collection', shape='box', style='filled', color='light blue', textsize='20',
                 fillcolor="#CFFDFF",
                 fontname="Helvetica-Bold")
        dot.node('B', 'EDA & Cleaning', shape='box', style='filled', color='light green', fillcolor='#CFFFD1',
                 fontname="Helvetica-Bold")
        dot.node('C', 'Feature Engineering', shape='box', style='filled', color='light purple', fillcolor='#BA7DE3',
                 fontname="Helvetica-Bold")
        dot.node('D', 'Feature Selection', shape='box', style='filled', color='light orange', fillcolor='#E0A667',
                 fontname="Helvetica-Bold")
        dot.node('E', 'Model Training', shape='box', style='filled', color='light blue', fillcolor='#E0DE67',
                 fontname="Helvetica-Bold")
        dot.node('F', 'Evaluation & Deployment', shape='box', style='filled', color='light blue',
                 fillcolor='#C9556F',fontname="Helvetica-Bold")
        dot.edge("A", "B", color="grey", penwidth="2", minlen="2")
        dot.edge("B", "C", color="grey", penwidth="2", minlen="2")
        dot.edge("C", "D", color="grey", penwidth="2", minlen="2")
        dot.edge("D", "E", color="grey", penwidth="2", minlen="2")
        dot.edge("E", "F", color="grey", penwidth="2", minlen="2")
        st.graphviz_chart(dot)
        st.divider()
    with st.container():
        col3,col4,col5,col6 = st.columns(4)
        col3.metric(label=':yellow[🏆] Best Model',value=':yellow[Stacking Model]',border=True)
        col4.metric(label=':blue[★] F1-Sccore', value=':blue[0.70]', border=True)
        col5.metric(label=':violet[◎] Recall Score', value=':violet[0.60]', border=True)
        col6.metric(label=':green[◈] Precision Score', value=':green[0.60]', border=True)
    st.divider()
    with st.container():
        st.subheader('💻 &nbsp; Technologies Used')
        col31,col32,col33,col34,col35,col36,col37 = st.columns(7)
        python = path / "images" / "python.png"
        col31.image(str(python),width=100,caption="Python")
        pandas = path / "images" / "pandas.png"
        col32.image(str(pandas),width=100,caption="Pandas")
        sklearn = path / "images" / "sklearn.png"
        col33.image(str(sklearn),width=100,caption='Scikit-learn')
        lgbm = path / "images" / "lgbm.png"
        col34.image(str(lgbm),width=100,caption="Lightgbm")
        xgb = path / "images" / "xgb.png"
        col35.image(str(xgb),width=100,caption='Xgboost')
        fastapi = path / "images" / "fastapi.png"
        col36.image(str(fastapi),width=100,caption="Fastapi")
        streamlit = path / "images" / "streamlit.png"
        col37.image(str(streamlit),width=100,caption="Streamlit")
