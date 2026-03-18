
import streamlit as st
import google.generativeai as genai
import pandas as pd
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_experimental.agents import create_pandas_dataframe_agent
import time
from langchain.agents.agent_types import AgentType # Yeh import zaroor check karein

if 'logged_in' not in st.session_state or st.session_state['logged_in'] == False:
    st.error("🔒 Please Login First to access the Chatbot!")
    st.stop()
    
# --- 1. API Key ko Secrets se Load Karna ---
GOOGLE_API_KEY = "paste_your_API"

try:
    # Hum LangChain wale version ka istemaal karenge
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite", google_api_key=GOOGLE_API_KEY,
                             convert_system_message_to_human=True,
                             temperature=0.0) # <-- Yeh line add karein ya badlein
except Exception as e:
    st.error(f"Error initializing the LangChain model: {e}")
    st.stop()

# --- 3. Apna Health Data Load Karna ---

DATA_FILE = "Health/Health_Care_dataset_f.csv"  

try:
    df = pd.read_csv(DATA_FILE)
    st.write(f"Loaded data from `{DATA_FILE}` successfully!")
    # Data ka chhota sample dikhayein (optional)
    st.dataframe(df.head(3)) 
except FileNotFoundError:
    st.error(f"Data file '{DATA_FILE}' not found. Please make sure it's in the same folder as app.py.")
    st.stop()
except Exception as e:
    st.error(f"Error loading data: {e}")
    st.stop()

# --- 4. LangChain Agent ---
try:

    agent = create_pandas_dataframe_agent(
    llm,
    df,
    verbose=True,
    allow_dangerous_code=True,
    
    
    agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    
   
    agent_executor_kwargs={"handle_parsing_errors": True} 
    )

except Exception as e:
    st.error(f"Error creating the agent: {e}")
    st.stop()


# --- 5. Streamlit Chat Interface ---
st.title("🤖 Dashboard Chatbot (Data-Aware)")
st.write("You can ask me any query related to this data set")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask about your data (e.g., 'What is the total number of cases?')"):
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        with st.spinner("Data Analysis.."):
            try:
                # --- YEH HAI LOGIC: Agent ko call karna ---
                
                response = agent.invoke(prompt)
                
                
                response_text = response.get("output", "Sorry, I couldn't find an answer.")

                st.markdown(response_text)
                st.session_state.messages.append({"role": "assistant", "content": response_text})
                
            except Exception as e:
                error_message = f"somthing wrong {e}"
                st.error(error_message)
                st.session_state.messages.append({"role": "assistant", "content": error_message})



