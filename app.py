import streamlit as st
from openai import OpenAIError

from agent import review_email
from database import create_database, delete_decisions, save_decision


@st.cache_resource
def prepare_database():
    create_database()


prepare_database()

st.title("Back-office agent")
st.write("An AI reads the email, code checks the refund rules, and you make the final decision.")
st.caption("This is a demo with fake orders. Please don't enter personal information.")

with st.expander("Emails to try"):
    st.write("- My order 1048 is broken. I want my money back.")
    st.write("- My order 1041 is broken. I want my money back.")
    st.write("- I want a refund, my cup is broken.")
    st.write("- What are your opening hours?")

email = st.text_area("Customer email", max_chars=1000)

if st.button("Check email"):
    try:
        message, order = review_email(email)
    except OpenAIError:
        message, order = "The AI is busy or has reached its free limit. Please try again later.", None
    st.session_state.message = message
    st.session_state.order = order

if "message" in st.session_state:
    st.info(st.session_state.message)

    order = st.session_state.order
    if order is not None:
        st.write(f"**{order['customer']}** wants **{order['price']} EUR** back for: {order['product']}")

        if st.button("Approve"):
            save_decision(order["order_id"], "approved", f"Refund of {order['price']} EUR approved.")
            st.session_state.message = "Refund approved."
            st.session_state.order = None
            st.rerun()

        if st.button("Reject"):
            save_decision(order["order_id"], "rejected", "Refund rejected by the boss.")
            st.session_state.message = "Refund rejected."
            st.session_state.order = None
            st.rerun()

if st.button("Reset demo"):
    delete_decisions()
    st.session_state.clear()
    st.rerun()