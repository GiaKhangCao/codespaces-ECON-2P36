import streamlit as st
import pandas as pd

campaigns = pd.read_csv('../data/northbound_campaigns.csv')

st.title('My first app')

st. write('This is my first app which will load data, ' \
          'build some charts and do')

tab1, tab2, tab3 = st.tabs(['Raw', 'Graphs', 'Model'])

with tab1:
    st.title('Raw data')
    channel = st.selectbox('Select campaigns channel',
                           ['Search', 'Video', 'Display', 'Social'])
    st.write(channel)
    selected_campaigns = campaigns.loc[campaigns['channel'] == channel]
    describe_table = campaigns.loc[campaigns['channel'] == channel].describe()

    st.dataframe(describe_table)
    st.dataframe(selected_campaigns)

with tab2:
    st.title('Graphs')
    channel_graph = st.selectbox('Select campaigns channel to plot',
                               ['Search', 'Video', 'Display', 'Social'])
    st.write(channel_graph)
    selected_campaigns = campaigns.loc[campaigns['channel'] == channel_graph]

    st.scatter_chart(selected_campaigns, x='spend', y='conversions')
    st.bar_chart(selected_campaigns['impressions'])

with tab3:
    st.title('Model')