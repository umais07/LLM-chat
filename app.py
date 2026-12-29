import streamlit as st

from llm import MODEL, ask, cost
from prompts import ROLES

st.set_page_config(page_title="Role chat")
role = st.sidebar.selectbox("Role", list(ROLES))
temperature = st.sidebar.slider("Temperature", 0.0, 1.5, 0.7, 0.1)

# Each role keeps its own conversation
chats = st.session_state.setdefault("chats", {})
history = chats.setdefault(role, [])
st.session_state.setdefault("total", 0.0)

if st.sidebar.button("Clear this chat"):
    history.clear()

st.title(role)
st.caption(MODEL)
for m in history:
    st.chat_message(m["role"]).markdown(m["content"])

if text := st.chat_input("Type a message"):
    st.chat_message("user").markdown(text)
    message = {"role": "user", "content": text}
    try:
        with st.spinner("Thinking..."):
            reply, usage = ask(ROLES[role], history + [message], temperature)
    except Exception as e:
        st.error(f"Request failed: {e}")
    else:
        history += [message, {"role": "assistant", "content": reply}]
        st.chat_message("assistant").markdown(reply)
        spent = cost(usage.prompt_tokens, usage.completion_tokens)
        st.session_state.total += spent
        st.caption(f"{usage.prompt_tokens} in, {usage.completion_tokens} out, ${spent:.6f}")

st.sidebar.metric("Session cost (USD)", f"{st.session_state.total:.6f}")
