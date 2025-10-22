import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.set_page_config(layout="wide",page_title = "Startup Analysis")
df=pd.read_csv('cleaned.csv')
df["date"]=pd.to_datetime(df["date"],errors='coerce')
df["month"] = df["date"].dt.month
df["year"] = df["date"].dt.year
def load_overall_analysis():
    #total investment
    total= round(df["amount"].sum())
    #maximum amount infused in a startup
    max_funding=df.groupby("startup")["amount"].max().sort_values(ascending=False).head(1).values[0]
    #average amount per startup
    average_funding = df.groupby("startup")["amount"].sum().mean()
    #total funded startup
    total_funded_startup=df["startup"].nunique()
    col1,col2,col3,col4=st.columns(4)
    with col1:
        st.metric("Total", str(total) + " Cr")
    with col2:
        st.metric("Max funding", str(round(max_funding)) + " Cr")
    with col3:
        st.metric("Average funding", str(round(average_funding)) + " Cr")
    with col4:
        st.metric("Total funded startup", str(total_funded_startup))
    st.header("MoM graph")
    selected_option=st.selectbox("Select type",["Total","Count"])
    if selected_option=="Total":
        temp_df = df.groupby(["year", "month"])["amount"].sum().reset_index()
    else:
        temp_df = df.groupby(["year", "month"])["amount"].count().reset_index()
    temp_df["x"] = temp_df["month"].astype(str) + "-" + temp_df["year"].astype(str)
    fig3, ax3 = plt.subplots()
    # Create the bar plot
    ax3.plot(temp_df["x"],temp_df["amount"])
    st.pyplot(fig3)
def load_investor_details(investor):
    st.title(investor)
    #recent 5 investments
    last5_df=df[df["investors"].str.contains(investor)].head()[['date','startup','vertical','city','round','amount']]
    st.subheader("Most Recent Investors")
    st.dataframe(last5_df)
    #biggest investment
    col1, col2 = st.columns(2)
    with col1:
        big_series=df[df["investors"].str.contains(investor)].groupby("startup")["amount"].sum().sort_values(ascending=False).head()
        st.subheader("Biggest Investments")
        fig, ax = plt.subplots()
        # Create the bar plot
        ax.bar(big_series.index, big_series.values, color='skyblue')
        # Add labels and title
        ax.set_xlabel('startup')
        ax.set_ylabel('amount')
        ax.set_title('top 5 biggest investments')

        # Display the plot in Streamlit
        st.pyplot(fig)
    #pie chart
    with col2:
        vertical_series=df[df["investors"].str.contains(investor)].groupby("vertical")["amount"].sum()
        st.subheader("Sectors of Investment")
        fig1, ax1 = plt.subplots()
        # Create the pie plot
        ax1.pie(vertical_series,labels=vertical_series.index,autopct='%1.1f%%')
        # Display the plot in Streamlit
        st.pyplot(fig1)
    #YoY investment plot
    year_series=df[df["investors"].str.contains(investor)].groupby("year")["amount"].sum()
    print(df.info())
    print(year_series.head())
    st.subheader("YoY Investment")
    fig2, ax2 = plt.subplots()
    ax2.plot(year_series.index,year_series.values)
    st.pyplot(fig2)

st.sidebar.title("Startup funding analysis")
option=st.sidebar.selectbox('Select One',['Overall Analysis','StartUp','Investor'])
if option=='Overall Analysis':
    load_overall_analysis()
elif option=='StartUp':
    st.sidebar.selectbox('Select StartUp',sorted(df['startup'].unique().tolist()))
    btn1=st.sidebar.button("Find StartUp Details")
    st.title("Overall Analysis")
elif option=='Investor':
    selected_investor= st.sidebar.selectbox('Select Investor',sorted(set(df["investors"].str.split(",").sum())))
    btn2=st.sidebar.button("Find Investor Details")
    if btn2:
        load_investor_details(selected_investor)
    st.title("Investor Analysis")
