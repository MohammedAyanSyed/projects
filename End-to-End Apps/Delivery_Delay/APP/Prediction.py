def prediction():
    import pandas as pd
    import streamlit as st
    import requests
    from pydantic import BaseModel,Field
    from typing import Literal

    st.markdown("""
        <style>
            .block-container {
                padding-top: 0rem;
                padding-left: 1rem;
                margin-top: -60px;
            }
        </style>
    """, unsafe_allow_html=True)
    st.title('🎯 Single Order Prediction')
    st.write('&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;'
            '&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Enter Order details to predict late delivery risk')
    def values():
        with st.container(border=True):
            df = pd.DataFrame()
            st.subheader('&nbsp;&nbsp;:blue[◼ Order Details]')
            col1,col2,col3,col4 = st.columns(4)
            with col1:
                sm = ['Standard Class','Second Class','First Class','Same Day']
                ship_mode = col1.selectbox(label='Shipping Mode',options=sm,icon=':material/local_shipping:')
            with col2:
                wd = ['Yes','No']
                weekend = col2.selectbox(label='Order on Weekend',options=wd,icon=':material/event:')
            with col3:
                discount = col3.number_input(label='Order Discount',min_value=0.0,max_value=100.0,value=0.0,step=0.5,icon=':material/percent:')
            with col4:
                ship_day = col4.number_input(label='Schedule Days',min_value=0,max_value=15,value=0,step=1,icon=':material/calendar_today:')
            col5,col6,col7,col8 = st.columns(4)
            with col5:
                hour = col5.number_input(label='Order Hour',min_value=0,max_value=23,step=1,icon=':material/schedule:')
            with col6:
                days = ['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']
                day = col6.selectbox(label='Weekday Day',options=days,icon=':material/calendar_today:')
                with col7:
                    typ = ['CASH','DEBIT','PAYMENT','DEBIT']
                    payment = col7.selectbox(label='Payment Type',options=typ,icon=':material/payments:')
                countries = [
                    'Afghanistan', 'Albania', 'Algeria', 'Angola', 'Argentina', 'Armenia', 'Australia', 'Austria',
                'Azerbaijan', 'Bahrain', 'Bangladesh', 'Barbados', 'Belarus', 'Belgium', 'Belize', 'Benin', 'Bolivia',
                'Bosnia and Herzegovina', 'Botswana', 'Brazil', 'Bulgaria', 'Burkina Faso', 'Burundi', 'Bhutan',
                'Cambodia', 'Cameroon', 'Canada', 'Chad', 'Chile', 'China', 'Cyprus', 'Colombia', 'Costa Rica',
                'Croatia', 'Cuba', 'Democratic Republic of the Congo', 'Denmark', 'Dominican Republic', 'Ecuador',
                'Egypt', 'El Salvador', 'Equatorial Guinea', 'Eritrea', 'Estonia', 'Eswatini', 'Ethiopia', 'Finland',
                'France', 'Gabon', 'Gambia', 'Georgia', 'Germany', 'Ghana', 'Greece', 'Guadeloupe', 'Guatemala',
                'Guinea', 'Guinea-Bissau', 'Guyana', 'French Guiana', 'Haiti', 'Honduras', 'Hong Kong', 'Hungary',
                'India', 'Indonesia', 'Iran', 'Iraq', 'Ireland', 'Israel', 'Italy', 'Jamaica', 'Japan', 'Jordan',
                'Kazakhstan', 'Kenya', 'Kuwait', 'Kyrgyzstan', 'Laos', 'Lebanon', 'Lesotho', 'Liberia', 'Libya',
                'Lithuania', 'Luxembourg', 'Madagascar', 'Malaysia', 'Mali', 'Malta', 'Martinique', 'Mauritania',
                'Mexico', 'Moldova', 'Mongolia', 'Montenegro', 'Morocco', 'Mozambique', 'Myanmar (Burma)', 'Namibia',
                'Nepal', 'Netherlands', 'New Zealand', 'Nicaragua', 'Niger', 'Nigeria', 'North Korea',
                'North Macedonia', 'Norway', 'Oman', 'Pakistan', 'Panama', 'Papua New Guinea', 'Paraguay', 'Peru',
                'Philippines', 'Poland', 'Portugal', 'Qatar', 'Republic of the Congo', 'Romania', 'Russia', 'Rwanda',
                'Saudi Arabia', 'Senegal', 'Serbia', 'Sierra Leone', 'Singapore', 'Slovakia', 'Slovenia',
                'Solomon Islands', 'Somalia', 'South Africa', 'South Korea', 'South Sudan', 'Spain', 'Sri Lanka',
                'Sudan', 'Suriname', 'Sweden', 'Switzerland', 'Syria', 'Taiwan', 'Tajikistan', 'Tanzania', 'Thailand',
                'Togo', 'Trinidad and Tobago', 'Tunisia', 'Turkey', 'Turkmenistan', 'Uganda', 'Ukraine',
                'United Arab Emirates', 'United Kingdom', 'United States', 'Uruguay', 'Uzbekistan', 'Venezuela',
                'Vietnam', 'Western Sahara', 'Yemen', 'Zambia', 'Zimbabwe'
                        ]
                destination = col8.selectbox(label='Order Country',options=countries,icon=':material/public:')


                invalid = ((weekend == 'No' and day in ['Saturday', 'Sunday']) or (weekend == 'Yes'
                                                                                   and day in ['Monday', 'Tuesday',
                                                                                               'Wednesday', 'Thursday','Friday']))
                if invalid:
                    st.error('Invalid Input')
                else:
                    df = pd.DataFrame([{'order_item_discount_rate':(discount/100),'order_weekend':weekend,'shipping_mode':ship_mode,
                    'order_week_day':day,'days_for_shipment__scheduled':ship_day,'type':payment,'order_hour':hour}])
                    df['order_week_day'] = pd.to_datetime(df['order_week_day'],format='%A').dt.dayofweek
                    df['order_weekend'] = df['order_weekend'].map({'No':0,'Yes':1})
        return df,invalid
    user_data,answer = values()
    pred = st.button(':blue[🔍︎&nbsp; Predict Delivery Risk]', use_container_width=True)
    def validation(x,cond):
        if not cond:
            class Data(BaseModel):
                order_item_discount_rate: float = Field(ge=0)
                order_weekend: int = Field(Literal[1, 0])
                shipping_mode: str = Field(Literal['Standard Class', 'Second Class', 'First Class', 'Same Day'])
                order_week_day: int = Field(ge=0, le=6)
                days_for_shipment__scheduled: int = Field(ge=0)
                type: str = Field(Literal['DEBIT', 'TRANSFER', 'CASH', 'PAYMENT'])
                order_hour: int = Field(ge=0, le=23)
            try :
                x = x.iloc[0].to_dict()
                info = Data(**x)
                info_dict = info.model_dump()
                response = requests.post('https://delivery-delay-api-latest.onrender.com/predict',json=info_dict)
                if response.status_code == 200:
                    ans = pd.Series(response.json()['Late Delivery'])
                    ans = ans.map({0:'On Time Delivery',1:'Late Delivery'}).tolist()[0]
                    chance = pd.Series(response.json()['Chances']).to_list()[1]
                    chance = round(chance*100,1)
                    return ans, chance
            except Exception as e:
                st.write(e)
                return None,None
        return None,None

    prediction, chances = validation(user_data,answer)
    if pred and not answer:
        st.session_state["pred"] = pred
        st.session_state["chances"] = chances
        with st.container():
            if prediction == 'On Time Delivery':
                col9,col10,col11 = st.columns([1,7.8,1.1])
                st.balloons()
                with col9:
                    st.write('')
                    st.write('')
                    st.markdown("# ✅️")
                with col10:
                    st.write('**Prediction Result**')
                    st.subheader(':green[Not Delayed]')
                    st.markdown('**(On-Time Delivery)**')
                    st.write('This order is likely to be delivered on time')
                with col11:
                    with st.container(border=True):
                        st.write(f':green[**Risk :** {chances}%]')
            else:
                col9, col10, col11 = st.columns([1, 7.8, 1.1])
                st.balloons()
                with col9:
                    st.write('')
                    st.write('')
                    st.markdown("# ❌")
                with col10:
                    st.write('**Prediction Result**')
                    st.subheader(':red[Delayed]')
                    st.markdown('**(Late Delivery)**')
                    st.write('This order is expected to be delayed.')
                with col11:
                    st.write('')
                    st.write('')
                    with st.container(border=True):
                        st.write(f':red[**Risk :** {chances}%]')
            st.divider()
        st.info('💡 Note: This prediction is based on machine learning analysis of historical delivery data')