import streamlit as st
import pandas as pd
import pybase64
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import pydeck as pdk
# import Chat_bot as cb
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'login_register')))
import register_login_page
from streamlit_option_menu import option_menu
# from streamlit_lottie import st_lottie
# import requests
# from streamlit_option_menu import option_menu
# import register_login_page

if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False
    st.session_state['user_email'] = None

    
df = pd.read_csv("Health_Care_dataset_f.csv")  # data set access 

st.set_page_config(layout="centered", page_title="Global Health Care Analysis", page_icon="🌐")

class visual:    # Charts visualization class

    def conintent_gernal(self,coti):
        Df= df[df["Continent"]==conti]
        disease_cols = [col for col in df.columns if col not in ['Country Name_x', "Country code", 'Continent', 'Population', 'Year']]
        disease_sums = Df[disease_cols].sum().sort_values(ascending=False)
        self.Top_5 = disease_sums.head(5).reset_index()
        self.Top_5.columns = ["Disease","Total_Deaths"]

    def continent_bar_chart(self):
        fig1 = px.bar(self.Top_5, x="Disease", y="Total_Deaths")
        design_fun(fig1)
        st.plotly_chart(fig1)

    def continent_pie_chart(self):
        fig2 = px.pie(self.Top_5, values='Total_Deaths', names='Disease')
        design_fun(fig2)
        st.plotly_chart(fig2)
    
    # Scatterplot.....
    def continent_scatterplot_chart(self):
        fig3 = px.scatter(self.Top_5,x="Disease", y="Total_Deaths",color='Disease',size="Total_Deaths",template="plotly_dark")
        design_fun(fig3)
        st.plotly_chart(fig3)

    def continent_map_chart(self,conti):

        btn = st.selectbox("Select Disease",self.Top_5["Disease"].tolist())  # button for disease selection for below map

        #Map 
        df_continent = df[df["Continent"] == conti ]
        total_population = df_continent.groupby(["Country code", "latitude", "longitude"])["Population"].sum()
        country_death = df_continent.groupby(["Country code", "latitude", "longitude"])[btn].sum()
        death_rate = ((country_death / total_population) * 100).sort_values(ascending=False)  #death rate 
        Top_20 = death_rate.head(20).reset_index()
        Top_20.columns=["Country code","latitude","longitude","Deaths_rate"]
        Top_20["Deaths_rate"] = Top_20["Deaths_rate"]*1000000

        st.map(Top_20, latitude="latitude", longitude="longitude", size="Deaths_rate",zoom=2)
    
    
def design_fun(fig):
    fig.update_layout(
        paper_bgcolor='rgba(0, 0, 0, 0.07)',  # Paper background thoda transparent
        plot_bgcolor='rgba(0,0,0,0)',               # Plot area ka background transparent
        width=800,                                  # Width
        height=600, 
    )
    

st.markdown("""
    <style>
    .custom-box ,.glass-card , .column_row , .overview{
        margin: 20px;
        background: rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 25px;
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
        color: white;
        font-size: 17px;
    }
    </style>
""", unsafe_allow_html=True)



def img_to_base64(img):
    with open(img,"rb") as f:
        return pybase64.b64encode(f.read()).decode("utf-8")
    
imgg=img_to_base64("image_back.png")

bg_img=f'''
    <style>
    .stApp {{
        background-image: url("data:image/png;base64,{imgg}");
        background-size: cover;
    }}
    </style>
'''
st.markdown(bg_img,unsafe_allow_html=True)

# Background color using custom CSS
st.markdown(
    """
    <style>
    # .stApp {
    #     background-color: #edf0fd;
    # }
    [data-testid="stSidebar"] {
        background-color: #2D003D;
        color: white;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown("""
    <style>
    div.stButton > button {
        width: 100% !important;
        display: block;
        text-align: left !important;
    }
    </style>
""", unsafe_allow_html=True)

# rg = register_login_page.reg_log()
# if rg:

with st.sidebar:
    # st.title("Global Health Care Analysis 🌍")
    
    #Regester Login
    st.sidebar.image("logo.png", width=200)
    opt_men = option_menu("Account", ["Login", "Register"], icons=["box-arrow-in-right", "person-add"])
    bt_over=st.button("Overview")


# if bt_over:
def overview():
    st.markdown(
    """
    <div class='overview'>
        <h>A Global Healthcare Analysis</h>
        <p>In today's interconnected world, understanding the history of disease is more critical than ever.\nHealth crises and epidemics have a profound impact on societies, yet the data needed to understand their full story is often scattered and difficult to analyze.\nOur project, A Healthcare Disease Data Analysis System, is designed to solve this very problem.</p>
        <p>This platform is a data science initiative built to systematically explore and reveal hidden patterns within historical health data. We collect information on various diseases, focusing on key metrics like mortality rates, geographical spread across continents, and the true duration of outbreaks. By bringing this data together and making it clean and organized, we provide a unified and clear picture of past health challenges.</p>
        <p>Through powerful data analysis and intuitive visualizations, we transform raw numbers into meaningful insights. Our work helps to answer crucial questions: Which diseases have had the longest lasting impact? How do disease patterns differ across continents? By providing a clear view of these trends, our system aims to empower public health officials, researchers, and policymakers. It offers a solid foundation for making smarter, data-driven decisions that support proactive planning, guide resource allocation, and ultimately, build a more resilient healthcare system for the future.</p>
    </div>
    """,
    unsafe_allow_html=True
    )

with st.sidebar:                         # Continent vise analysis  
    conti=st.selectbox("Select Continent",["Asia","African","American","Ocean","Europe"],
    index=None,                  # Default mein kuch bhi select nahi karega
    placeholder="Select a Continent...")

def continents():
    
    st.markdown(
    "<h1 style='text-align: center; color: white;'>Content Vise Analysis</h1>",
    unsafe_allow_html=True
    )

    st.set_page_config(layout="wide")

    col1, col2 = st.columns([1,1])
    v1 = visual()
    v1.conintent_gernal(conti)
    with col1:

        st.markdown(
        """
        <div class='bar_chart'>
            <h3>Bar chart of TOP 5 Diseases</h3>
                </div>
        """,
        unsafe_allow_html=True
        )
        
        v1.continent_bar_chart()
    with col2:
        st.markdown(
        """
        <div class='pie_chart'>
            <h3>Pie chart of TOP 5 Diseases</h3>
                </div>
        """,
        unsafe_allow_html=True
        )
        v1.continent_pie_chart()

    col1, col2 = st.columns([1,1])

    with col1:
        st.markdown(
        """
        <div class='scatter_plot'>
            <h3>Scatter Plot of TOP 5 Diseases</h3>
                </div>
        """,
        unsafe_allow_html=True
        )
        v1.continent_scatterplot_chart()
    with col2:
        st.markdown(
        """
        <div class='map'>
            <h3>Geo Map of Top 20 Countries on Selected Disease</h3>
                </div>
        """,
        unsafe_allow_html=True
        )
        v1.continent_map_chart(conti)

    
with st.sidebar:                                        # Disease wise comparison

    disease_compe = st.multiselect(
    "Select Disease(s)",
    [
    'Cognitive Disorders',
        'Heart Disease',
        'Diabetes',
        'Liver Disease',
        'Covid-19',
        'Maternal_Disorder',
        'Neonatal_Disorders',
        'Nutritional_Deficiencies',
        'Protein-Energy-Malnutrition',
        'Kidney-Disease',
        'Digestive Diseases',
        'Lung Infection',
        "Parkinson's Disease",
        'HIV/AIDS',
        'Meningitis',
        'Drowning',
        'Diarrheal',
        'Neoplasms',
        'Malaria',
        'Respiratory Diseases',
        'Tuberculosis'
    ]

)
def disease_comperison():
    st.set_page_config(layout="wide")
    st.markdown(
    "<h1 style='text-align: center; color: white;'>Disease Comparison</h1>",
    unsafe_allow_html=True
    )
    
    if disease_compe:

    # 1. Comparison of Total Deaths (Bar Chart)
    
        #Calculate total deaths for each selected disease
        total_deaths = df[disease_compe].sum().reset_index()
        total_deaths.columns = ['Disease', 'Total Deaths (in Thousands)']
        
        col1, col2 = st.columns([1,1])
        with col1:
            st.markdown(
        """
        <div class='bar_chart'>
            <h3>Total Deaths Comparison</h3>
                </div>
        """,
        unsafe_allow_html=True
        )
            
            # Create a bar chart
            fig_bar = px.bar(total_deaths,
                            x='Disease',
                            y='Total Deaths (in Thousands)',
                            title='Total Deaths by Selected Diseases',
                            color='Disease')
            design_fun(fig_bar)
            st.plotly_chart(fig_bar)

        with col2:

            # 2. Proportion of Deaths (Pie Chart) 

            # st.header("Proportion of Deaths Among Selected Diseases")
            st.markdown(
        """
        <div class='Pie_chart'>
            <h3>Proportion of Deaths Among Selected Diseases</h3>
                </div>
        """,
        unsafe_allow_html=True
        )
            fig_pie = px.pie(total_deaths,
                            names='Disease',
                            values='Total Deaths (in Thousands)',
                            title='Contribution to Total Deaths')
            design_fun(fig_pie)
            st.plotly_chart(fig_pie)

        col2, col3 = st.columns([1,1])
        with col2:
            # 3. Trend of Deaths Over Years (Line Chart) 📈
            st.markdown(
        """
        <div class='line_chart'>
            <h3>Deaths Trend Over the Years</h3>
                </div>
        """,
        unsafe_allow_html=True
        )
            # Group data by year and sum the deaths for selected diseases
            yearly_deaths = df.groupby('Year')[disease_compe].sum().reset_index()
            
            fig_line = px.line(yearly_deaths,
                            x='Year',
                            y=disease_compe,
                            title='Yearly Death Count for Selected Diseases')
            design_fun(fig_line)
            st.plotly_chart(fig_line)
        with col3:
            st.markdown(
        """
        <div class='heat_map'>
            <h3>Disease Correlation Heatmap</h3>
                </div>
        """,
        unsafe_allow_html=True
        )
            correlation_matrix = df[disease_compe].corr()
            fig_plotly = px.imshow(correlation_matrix,
                       text_auto=True, # Show correlation values on the map
                       aspect="auto",
                       labels=dict(color="Correlation"),
                       title="Disease Correlation Matrix")
            design_fun(fig_plotly)
            st.plotly_chart(fig_plotly)
        
with st.sidebar:
    countries = [
    "Afghanistan", "Albania", "Algeria", "Andorra", "Angola", "Antigua and Barbuda",
    "Argentina", "Armenia", "Australia", "Austria", "Azerbaijan", "Bahamas", "Bahrain",
    "Bangladesh", "Barbados", "Belarus", "Belgium", "Belize", "Benin", "Bhutan",
    "Bolivia", "Bosnia and Herzegovina", "Botswana", "Brazil", "Brunei", "Bulgaria",
    "Burkina Faso", "Burundi", "Cabo Verde", "Cambodia", "Cameroon", "Canada",
    "Central African Republic", "Chad", "Chile", "China", "Colombia", "Comoros",
    "Congo (Congo-Brazzaville)", "Costa Rica", "Croatia", "Cuba", "Cyprus",
    "Czech Republic (Czechia)", "Democratic Republic of the Congo", "Denmark", "Djibouti",
    "Dominica", "Dominican Republic", "Ecuador", "Egypt", "El Salvador", "Equatorial Guinea",
    "Eritrea", "Estonia", "Eswatini (Swaziland)", "Ethiopia", "Fiji", "Finland", "France",
    "Gabon", "Gambia", "Georgia", "Germany", "Ghana", "Greece", "Grenada", "Guatemala", "Guinea",
    "Guinea-Bissau", "Guyana", "Haiti", "Honduras", "Hungary", "Iceland", "India", "Indonesia",
    "Iran", "Iraq", "Ireland", "Israel", "Italy", "Ivory Coast", "Jamaica", "Japan", "Jordan",
    "Kazakhstan", "Kenya", "Kiribati", "Kuwait", "Kyrgyzstan", "Laos", "Latvia", "Lebanon",
    "Lesotho", "Liberia", "Libya", "Liechtenstein", "Lithuania", "Luxembourg", "Madagascar",
    "Malawi", "Malaysia", "Maldives", "Mali", "Malta", "Marshall Islands", "Mauritania",
    "Mauritius", "Mexico", "Micronesia", "Moldova", "Monaco", "Mongolia", "Montenegro",
    "Morocco", "Mozambique", "Myanmar (formerly Burma)", "Namibia", "Nauru", "Nepal",
    "Netherlands", "New Zealand", "Nicaragua", "Niger", "Nigeria", "North Korea",
    "North Macedonia", "Norway", "Oman", "Pakistan", "Palau", "Palestine State", "Panama",
    "Papua New Guinea", "Paraguay", "Peru", "Philippines", "Poland", "Portugal", "Qatar",
    "Romania", "Russia", "Rwanda", "Saint Kitts and Nevis", "Saint Lucia",
    "Saint Vincent and the Grenadines", "Samoa", "San Marino", "Sao Tome and Principe",
    "Saudi Arabia", "Senegal", "Serbia", "Seychelles", "Sierra Leone", "Singapore",
    "Slovakia", "Slovenia", "Solomon Islands", "Somalia", "South Africa", "South Korea",
    "South Sudan", "Spain", "Sri Lanka", "Sudan", "Suriname", "Sweden", "Switzerland",
    "Syria", "Taiwan", "Tajikistan", "Tanzania", "Thailand", "Timor-Leste", "Togo",
    "Tonga", "Trinidad and Tobago", "Tunisia", "Turkey", "Turkmenistan", "Tuvalu",
    "Uganda", "Ukraine", "United Arab Emirates", "United Kingdom", "United States of America",
    "Uruguay", "Uzbekistan", "Vanuatu", "Vatican City", "Venezuela", "Vietnam", "Yemen",
    "Zambia", "Zimbabwe"
    ]

    country = st.selectbox("Select Country",countries, index=None, placeholder="Select a Country...")

def countries_():
    def filter():
        country_data = df[df["Country Name_x"]==country]
        disease_cols = [col for col in country_data.columns if col not in ['Country Name_x', 'Country code', 'Continent', 'Population', 'Year',"latitude","longitude"]]
        total_deaths_by_disease = country_data[disease_cols].sum()
        total_population = country_data['Population'].sum()
        death_rate = ((total_deaths_by_disease / total_population) * 100).sort_values(ascending=False)
        death_rate = death_rate.head(5).reset_index()
        death_rate.columns = ["Diseases","Death_rate"]
        return death_rate


    # fig = px.bar(filter(), x="Diseases", y="Death_rate", title=f"Top 5 Diseases in {country} by Death Rate")                    # Bar chart
    # design_fun(fig)
    # st.plotly_chart(fig)

    st.markdown(
    "<h1 style='text-align: center; color: white;'>Country Vise Analysis</h1>",
    unsafe_allow_html=True
    )

    st.set_page_config(layout="wide")

    col1, col2 = st.columns([1,1])

    with col1:

        st.markdown(
        """
        <div class='bar_chart'>
            <h3>Bar chart of TOP 5 Diseases</h3>
                </div>
        """,
        unsafe_allow_html=True
        )

        fig = px.bar(filter(), x="Diseases", y="Death_rate", title=f"Top 5 Diseases in {country} by Death Rate")                    # Bar chart
        design_fun(fig)
        st.plotly_chart(fig)

    with col2:
        st.markdown(
        """
        <div class='pie_chart'>
            <h3>Pie chart of TOP 5 Diseases</h3>
                </div>
        """,
        unsafe_allow_html=True
        )
        fig2 = px.pie(filter(), values='Death_rate', names='Diseases')
        design_fun(fig2)
        st.plotly_chart(fig2)

    col1, col2 = st.columns([1,1])

    with col1:
        st.markdown(
        """
        <div class='scatter_plot'>
            <h3>Scatter Plot of TOP 5 Diseases</h3>
                </div>
        """,
        unsafe_allow_html=True
        )
        fig3 = px.line(filter(), x="Diseases", y="Death_rate", title=f"Top 5 Diseases in {country} by Death Rate", markers=True)
        design_fun(fig3)
        st.plotly_chart(fig3)
        
    with col2:
        st.markdown(
        """
        <div class='map'>
                </div>
        """,
        unsafe_allow_html=True
        )
        
    

with st.sidebar:                                                                                # Year wise analysis
    # year_wise = st.slider("Select year 1990 to 2021",min_value=1990,max_value=2021)
    year_btn = ["-->"] + list(range(1990, 2022))

    # st.select_slider ka istemaal karein
    year_wise = st.select_slider(
    'Select a year',
    options=year_btn
    )
def year_wise_ana():
    st.set_page_config(layout="wide")
    st.markdown(
    "<h1 style='text-align: center; color: white;'>Year Vise Analysis</h1>",
    unsafe_allow_html=True
    )

    # year_data = df[df["Year"]==year_wise]
    # disease_column = [col for col in year_data.columns if col not in ['Country Name_x', 'Country code', 'Continent', 'Population', 'Year',"latitude","longitude"]]   
    # disease_total = year_data[disease_column].sum()
    # Top_disease = disease_total.sort_values(ascending=False).reset_index().head(5)
    # Top_disease.columns = ["Disease","Deaths"]

    def filter2():
        year_data = df[df["Year"]==year_wise]
        disease_cols = [col for col in year_data.columns if col not in ['Country Name_x', 'Country code', 'Continent', 'Population', 'Year',"latitude","longitude"]]
        total_deaths_by_disease = year_data[disease_cols].sum()
        total_population = year_data['Population'].sum()
        death_rate = ((total_deaths_by_disease / total_population) * 100).sort_values(ascending=False)
        death_rate = death_rate.head(10).reset_index()
        death_rate.columns = ["Disease","Deaths"]
        return death_rate
    
    col1, col2 = st.columns([1,1])
    with col1:

        st.markdown(
        """
        <div class='bar_chart'>
            <h3>Bar chart of TOP 5 Diseases</h3>
                </div>
        """,
        unsafe_allow_html=True
        )
        fig = px.bar(filter2(), x="Disease", y="Deaths", title=f"Top 5 Diseases in {year_wise}")                    # Bar chart
        design_fun(fig)
        st.plotly_chart(fig)

    with col2:
        st.markdown(
        """
        <div class='pie_chart'>
            <h3>Pie chart of TOP 5 Diseases</h3>
                </div>
        """,
        unsafe_allow_html=True
        )
        fig2 = px.scatter(filter2(), x="Disease", y="Deaths", color='Disease', size="Deaths", template="plotly_dark")
        design_fun(fig2)
        st.plotly_chart(fig2)
    col3, col4 = st.columns([1,1])
    with col3:
        st.markdown(
        """
        <div class='Geo_map'>
            <h3>Total Deaths by Disease for Selected Year</h3>
                </div>
        """,
        unsafe_allow_html=True
        )

        # Donut chart ke liye, bas 'hole' parameter add karo
        fig = px.pie(
            filter2(),
            names="Disease",
            values="Deaths",
            hole=0.4  # Yeh isse Donut chart bana dega
        )


# Streamlit mein show karna
        design_fun(fig)
        st.plotly_chart(fig, use_container_width=True)

    with col4:
        st.header(" ")
        
with st.sidebar:

    bt_raw_data = st.button("Raw Data View")     # Button for raw data view
# if bt_raw_data:
def raw_data():
    # st.set_page_config(layout="wide")
    # st.subheader("First 5 rows of dataset⬇️")
    st.markdown(
    """
    <div class='first_head'>
        <h2>First 5 rows of dataset⬇️</h2>
    </div>
    """,
    unsafe_allow_html=True

    )
    st.dataframe(df.head())
    # st.subheader("Last 5 rows of dataset⬇️")
    st.markdown(
    """
    <div class='second_head'>
        <h2>Last 5 rows of dataset⬇️</h2>
    </div>
    """,
    unsafe_allow_html=True

    )
    st.dataframe(df.tail())
    # st.subheader("Columns⬇️")
    columns_list = df.columns.tolist()

    styled_columns = [f"⦿ {col}" for col in columns_list]

    st.markdown(
    """
    <div class='column_head'>
        <h2>Columns⬇️</h2>
    </div>
    """,
    unsafe_allow_html=True

    )

    st.markdown(
        f"""
        <div class='custom-box'>
        
        {"<br>".join(styled_columns)}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
    """
    <div class='column_row'>
        <h4>Number of columns: 28 </h4>
        <h4>Number of rows: 6080 </h4>
    </div>
    """,
    unsafe_allow_html=True
    )

    st.markdown(
    """
    <div class='glass-card'>
        <h4>From where this dataset is download? 🤔</h4>
        <p>This dataset is combination of multipule dataset from <b>Kaggle's Global Health Statistics</b> repository.</p>
    </div>
    """,
    unsafe_allow_html=True
    )


with st.sidebar:
    bt_chatbot = st.button("Open Chatbot ")
def chat():
    st.switch_page("pages/Chat_bot.py")
    
    

# with st.sidebar:
    # chat_btn = st.button("Chat with Bot")
    # def chat():
    #     cb.chat_bot_interface()
if st.session_state['logged_in']:
    
    # Button Functionality
    if bt_over:
        overview()

    if conti:
        continents()

    if disease_compe:
        disease_comperison()

    if country:
        countries_()

    if bt_raw_data:
        raw_data()


    if year_wise != "-->":
        year_wise_ana()
    
    if bt_chatbot:
        chat()
        
            

    # if chat_btn:
    #     chat()

else:
    # Agar NAHI (False), toh login page dikhaao
    register_login_page.reg_log(opt_men)