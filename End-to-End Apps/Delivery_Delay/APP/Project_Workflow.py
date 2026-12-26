def workflow():
    import streamlit as st
    import pandas as pd
    import plotly.graph_objects as go
    from pathlib import Path

    data = pd.read_csv('https://raw.githubusercontent.com/MohammedAyanSyed/projects/refs/heads/main/End-to-End%20Apps/'
                       'Delivery_Delay/data/processed/Cleaned.csv')
    path = Path(__file__).resolve().parent.parent
    with st.divider():
        col1, col2 = st.columns([4, 1], vertical_alignment="center")
        with col1:
            col1.title("Project Development Workflow")
        wf = path / "images" / "workflow.png"
        with col2:
            col2.image(wf, width=140)
    with st.divider():
        col3,col4,col5,col6,col7 = st.columns([3,2,2,2,2])
        with col3:
            col3.subheader(':violet[ 🗐 Dataset Overview]')
        with col4:
            col4.markdown("""
                                <style>
                                [data-testid="stMetricValue"] {
                                    font-size: 20px !important;
                                }
                                </style>
                                """, unsafe_allow_html=True)
            col4.metric(label=':blue[🛢️] Dataset',value=':blue[Smart Supply Chain]')
        with col5:
            col5.markdown("""
                                            <style>
                                            [data-testid="stMetricValue"] {
                                                font-size: 20px !important;
                                            }
                                            </style>
                                            """, unsafe_allow_html=True)
            col5.metric(label=':blue[🗐] Records',value=':blue[180k]')
        with col6:
            col6.markdown("""
                                            <style>
                                            [data-testid="stMetricValue"] {
                                                font-size: 20px !important;
                                            }
                                            </style>
                                            """, unsafe_allow_html=True)
            col6.metric(label=':violet[𝄜] Original Features',value=':violet[53]')

        with col7:
            col7.markdown("""
                                                        <style>
                                                        [data-testid="stMetricValue"] {
                                                            font-size: 20px !important;
                                                        }
                                                        </style>
                                                        """, unsafe_allow_html=True)
            col7.metric(label=':red[𖣠] Target Variable',value=':red[Late Delivery Risk]')

    col8,col9 = st.columns([2,8],gap="medium")
    with col8:
        col8.subheader(':blue[ 📶 Exploratory Data Analysis]')
        with col9:
            row1 = st.columns(3)
            row2 = st.columns(3)
            with row1[0]:
                @st.cache_data
                def tvd(x):
                    fig = go.Figure()
                    fig.update_layout(
                        autosize=True,
                        height=200,
                        margin=dict(l=40, r=20, t=30, b=40),
                    )
                    fig.add_trace(
                        go.Bar(
                        x=x.index,y=x.values,
                        hovertemplate='Late Delivery Risk: %{x}<br>Count: %{y}<extra></extra>',
                        marker_color=['#27BBF5','#F52742']
                    ),
                )
                    fig.update_xaxes(
                        tickvals= [0,1],
                        ticktext = ['Not Delayed','Delayed']
                    )
                    fig.update_layout(
                        title=dict(text='Target Distribution',x=0.5,xanchor='center'),
                        barmode='group',
                        template='plotly_white',
                        xaxis=dict(showline=True, mirror=False),
                        yaxis=dict(showline=True, mirror=False)
                    )
                    return fig

                td = data.groupby('late_delivery_risk')['late_delivery_risk'].count()
                fig = tvd(td)
                st.plotly_chart(fig, use_container_width=True,config={'displayModeBar': False})
            with row1[1]:
                @st.cache_data
                def ship_mode(x,y):
                    fig = go.Figure()
                    fig.update_layout(
                        title = dict(text='Late Delivery by Shipping Mode',
                                     x=0.5,xanchor='center'),
                        autosize=True,
                        height=200,
                        margin=dict(l=40, r=20, t=30, b=40),
                    )
                    fig.add_trace(
                        go.Bar(x=y,y=x,orientation='h',
                           hovertemplate='shipping mode: %{x}<br>count: %{y}<extra></extra>',
                               marker_color='violet'
                           ),
                    )
                    fig.update_yaxes(
                        showticklabels=False,
                        ticks='',
                    )
                    fig.update_layout(
                        barmode='group',
                        template='plotly_white',
                        xaxis=dict(showline=True, mirror=False),
                        yaxis=dict(showline=True, mirror=False),
                        showlegend=False
                    )
                    return fig
                sm = data.groupby('shipping_mode')['late_delivery_risk'].count().reset_index()
                sorty = sorted(zip(sm['shipping_mode'],sm['late_delivery_risk']),key=lambda x:x[1],reverse=False)
                sl,sv = zip(*sorty)
                fig2 = ship_mode(sl,sv)
                st.plotly_chart(fig2, use_container_width=True,config={'displayModeBar': False})

            with row1[2]:
                @st.cache_data
                def payment(d):
                    fig = go.Figure()
                    fig.update_layout(
                        title=dict(text='Late Delivery by Payment Type',
                                   x=0.5, xanchor='center'),
                        autosize=True,
                        height=200,
                        margin=dict(l=40, r=20, t=30, b=40),
                    )
                    fig.add_trace(
                        go.Bar(
                            x=d.index,y=d.values,marker_color="#27F561",
                            hovertemplate='Payment: %{x}<br>count: %{y}<extra></extra>'
                        ),
                    )
                    fig.update_layout(
                        barmode='group',
                        template='plotly_white',
                        xaxis=dict(showline=True, mirror=False),
                        yaxis=dict(showline=True, mirror=False),
                        showlegend=False
                    )
                    return fig
                late = data.groupby('type')['late_delivery_risk'].count()
                fig3 = payment(late)
                st.plotly_chart(fig3, use_container_width=True,config={'displayModeBar': False})

            with row2[0]:
                @st.cache_data
                def region(x):
                    fig = go.Figure()
                    fig.update_layout(
                        title=dict(text='Late Delivery by Order Region',
                                   x=0.5, xanchor='center'),
                        autosize=True,
                        height=200,
                        margin=dict(l=40, r=20, t=30, b=40),
                    )
                    fig.add_trace(
                        go.Bar(
                            x=x.index,y=x.values,
                            hovertemplate='Region: %{x}<br>count: %{y}<extra></extra>',
                            marker_color='gold'
                        ),
                    )
                    fig.update_layout(
                        barmode='group',
                        template='plotly_white',
                        xaxis=dict(showline=True, mirror=False),
                        yaxis=dict(showline=True, mirror=False),
                        showlegend=False,
                        bargap = 0.2
                    )
                    return fig
                region_late = data.groupby('order_region')['late_delivery_risk'].count()[5:12]
                fig4 = region(region_late)
                st.plotly_chart(fig4, use_container_width=True,config={'displayModeBar': False})
            with row2[1]:
                @st.cache_data
                def month(x):
                    fig = go.Figure()
                    fig.update_layout(
                        title=dict(text='Monthly Late Delivery Trends',
                                   x=0.5, xanchor='center'),
                        autosize=True,
                        height=200,
                        margin=dict(l=40, r=20, t=30, b=40),
                    )
                    fig.add_trace(
                        go.Scatter(
                            x=x.index,y=x.values,
                            mode='lines+markers',
                            fill = 'tozeroy',
                            fillcolor='rgba(65,105,225,0.2)',
                            hovertemplate='month: %{x}<br>value: %{y}<extra></extra>'
                        ),
                    )
                    return fig
                data["order_date__dateorders"] = pd.to_datetime(data["order_date__dateorders"],format='mixed')
                data["month"] = data["order_date__dateorders"].dt.month
                daily = (data.groupby("month")['late_delivery_risk'].count())
                fig5 = month(daily)
                st.plotly_chart(fig5, use_container_width=True,config={'displayModeBar': False})
            with row2[2]:
                @st.cache_data
                def price(x):
                    fig = go.Figure()
                    fig.update_layout(
                        title=dict(text='Product Price Distribution',
                                   x=0.5, xanchor='center'),
                        autosize=True,
                        height=200,
                        margin=dict(l=40, r=20, t=30, b=40),
                        bargap = 0.3
                    )
                    fig.add_trace(
                        go.Histogram(
                            x=x,
                            nbinsx=5,
                            marker=dict(
                                color='#76498F'
                            ),
                            hovertemplate='Count: %{y}<extra></extra>'
                        ),
                    )
                    return fig
                fig6 = price(data['product_price'])
                st.plotly_chart(fig6, use_container_width=True,config={'displayModeBar': False})

    with st.container():
        col10,col11 = st.columns([1,4],vertical_alignment="center")
        with col10:
            col10.subheader(':green[ ⛏ Data Cleaning]')
        with col11:
            s1,s2,s3,s4 = st.columns(4)
            s1.write('✅️ Missing Value Handled')
            s2.write('✅️ Duplicate Removal')
            s3.write('✅️ Standardizing Columns and data')
            s4.write('✅️ Preventing Data Leakage')

    with st.container():
        col12,col13 = st.columns([1,4],vertical_alignment="center")
        with col12:
            col12.subheader(':orange[ 🌣 Feature Engineering]')
        with col13:
            p1,p2,p3,p4 = st.columns(4)
            with p1:
                p1.markdown('**:blue[𝄜] Order Month** \n\n Orders by month')
            with p2:
                p2.markdown('**:violet[𝄜] Weekend** \n\n Order placed on weekend')
            with p3:
                p3.markdown('**:red[𝄜] Day** \n\n Order Day')
            with p4:
                p4.markdown('**:yellow[𝄜] Hour** \n\n Order placed hour')

    with st.container():
        col14,col15 = st.columns([2,8])
        with col14:
            col14.subheader(':red[ ☰ Feature Selection]')
        with col15:
            a1,a2,a3,a4,a5,a6,a7 = st.columns(7)
            with a1:
                a1.write(':violet[𝄜] Order Item Discount Rate')
            with a2:
                a2.write(':violet[𝄜] Order Weekend')
            with a3:
                a3.write(':violet[𝄜] Shipping Mode')
            with a4:
                a4.write(':violet[𝄜] Order Weekday')
            with a5:
                a5.write(':violet[𝄜] Shipment Scheduled')
            with a6:
                a6.write(':violet[𝄜] Payment Type')
            with a7:
                a7.write(':violet[𝄜] Order Hour')

    with st.container():
        col16,col17 = st.columns([2,8])
        with col16:
            col16.subheader(':blue[𖡎 Model Training]')
        with col17:
            d1,d2,d3,d4 = st.columns(4)
            with d1:
                path = Path(__file__).resolve().parent.parent
                lgbm = path / "images" / "lgbm.png"
                d1.image(str(lgbm),caption='LightGBM',width=80)
            with d2:
                svc = path / "images" / "svm.png"
                d2.image(str(svc), caption='LinearSVC', width=80)
            with d3:
                xgb = path / "images" / "xgb.png"
                d3.image(str(xgb),caption='XGBoost',width=100)
            with d4:
                stack = path / "images" / "stack.png"
                d4.image(str(stack), caption='Stacking Classifier', width=80)