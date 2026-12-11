import requests
import streamlit as st


st.set_page_config(page_title="Quest Lab", page_icon="❤️", layout="centered")
st.title("Quest Lab")
st.caption("Create a quest, then look it up by ID using the Day 4 API.")

with st.sidebar:
    st.header("API connection")
    api_url = st.text_input("Backend URL", value="http://127.0.0.1:8001").rstrip("/")
    st.caption("Start the FastAPI backend before using the experiment.")


def show_api_error(response: requests.Response) -> None:
    if response.status_code == 404:
        st.error("Quest not found. Check the ID or create a quest first.")
    else:
        st.error(f"API returned {response.status_code}: {response.text}")


create_tab, lookup_tab = st.tabs(["Create a quest", "Look up a quest"])

with create_tab:
    st.subheader("Start a new quest")
    with st.form("create_quest"):
        hearts = st.radio("Choose hearts", options=[1, 2], horizontal=True)
        create_submitted = st.form_submit_button("Create quest", type="primary")

    if create_submitted:
        try:
            response = requests.post(
                f"{api_url}/quest",
                json={"hearts": hearts},
                timeout=5,
            )
        except requests.RequestException as error:
            st.error(f"Could not connect to the API: {error}")
        else:
            if response.ok:
                quest = response.json()
                st.success("Quest created successfully!")
                st.json(quest)
                st.caption("Copy the quest_id above and paste it into the lookup form.")
            else:
                show_api_error(response)

with lookup_tab:
    st.subheader("Find an existing quest")
    with st.form("lookup_quest"):
        quest_id = st.text_input("Quest ID", key="quest_lookup_id")
        lookup_submitted = st.form_submit_button("Look up quest")

    if lookup_submitted:
        if not quest_id.strip():
            st.warning("Enter a quest ID to look it up.")
        else:
            try:
                response = requests.get(
                    f"{api_url}/quest/{quest_id.strip()}",
                    timeout=5,
                )
            except requests.RequestException as error:
                st.error(f"Could not connect to the API: {error}")
            else:
                if response.ok:
                    st.success("Quest found!")
                    st.json(response.json())
                else:
                    show_api_error(response)
