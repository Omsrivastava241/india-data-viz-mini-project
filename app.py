import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px

st.set_page_config(layout='wide')

df=pd.read_csv(r"C:\Users\gudiy\Downloads\india.csv")

list_of_states=list(df['State'].unique())
list_of_states.insert(0,'Overall India')

st.sidebar.title('India ka Data Viz')

selected_state=st.sidebar.selectbox('Select a state',list_of_states)
primary=st.sidebar.selectbox('Select Primary parameter',sorted(df.columns[5:]))
secondry=st.sidebar.selectbox('Select Secondry parameter',sorted(df.columns[5:]))

plot=st.sidebar.button('Plot Graph')

if plot:
    
    st.text('Size represent primary parameter')
    st.text('color represent secondry parameter')
    if selected_state=='Overall India':
        #plot for india
        fig=px.scatter_map(df,lat="Latitude",lon="Longitude",size=primary,color=secondry,size_max=35,zoom=4,
                              map_style="carto-positron",width=1200,height=700,hover_name='District')
        st.plotly_chart(fig,use_container_width=True)
    else:
        #plot for state
        state_df=df[df['State']==selected_state]

        fig=px.scatter_map(state_df,lat="Latitude",lon="Longitude",size=primary,color=secondry,size_max=35,zoom=6,
                                     map_style="carto-positron",width=1200,height=700,hover_name='District')
        st.plotly_chart(fig,use_container_width=True)
       
       