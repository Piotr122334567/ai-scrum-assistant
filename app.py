import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

st.set_page_config(page_title="AI Scrum Assistant", layout="wide")

st.title("AI Scrum Assistant")
st.write("Prototyp AI wspierający analizę sytuacji w sprincie Scrum.")

if not api_key:
    st.error("Brak klucza API. Sprawdź plik .env i zmienną OPENAI_API_KEY.")
    st.stop()

client = OpenAI(api_key=api_key)

problem = st.text_area(
    "Opisz sytuację w projekcie/sprincie:",
    height=180,
    placeholder="Np. Sprint jest opóźniony, klient zmienił wymagania, mamy błędy krytyczne..."
)

agents = {
    "Scrum Master Agent": "Jesteś Scrum Masterem. Oceń sytuację sprintu i zaproponuj działania dla zespołu.",
    "Project Manager Agent": "Jesteś Project Managerem. Oceń ryzyka, harmonogram, zakres i komunikację z interesariuszami.",
    "QA Agent": "Jesteś QA Leadem. Oceń wpływ sytuacji na testy, jakość i ryzyko błędów.",
    "Product Owner Agent": "Jesteś Product Ownerem. Zaproponuj priorytetyzację backlogu i decyzje produktowe."
}

def ask_agent(agent_prompt, user_problem):
    response = client.responses.create(
        model="gpt-5.5",
        input=f"""
{agent_prompt}

Sytuacja projektowa:
{user_problem}

Odpowiedz po polsku, krótko i konkretnie.
Użyj struktury:
1. Diagnoza
2. Ryzyka
3. Rekomendowane działania
"""
    )
    return response.output_text

if st.button("Analizuj"):
    if not problem.strip():
        st.warning("Najpierw wpisz opis sytuacji.")
    else:
        col1, col2 = st.columns(2)

        for index, (agent_name, agent_prompt) in enumerate(agents.items()):
            with col1 if index % 2 == 0 else col2:
                st.subheader(agent_name)

                with st.spinner(f"{agent_name} analizuje..."):
                    try:
                        result = ask_agent(agent_prompt, problem)
                        st.write(result)
                    except Exception as e:
                        st.error("Wystąpił błąd podczas połączenia z API.")
                        st.code(str(e))
