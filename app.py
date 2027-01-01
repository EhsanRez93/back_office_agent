import streamlit as st

from agent import review_email
from database import save_decision

st.title("Back office agent")

email = st.text_area("Customer email")

if st.button("Check email"):
    message, order = review_email(email)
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