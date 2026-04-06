import streamlit as st

st.title("🍽️ Food Ordering System")

menu = {
    "Nasi Lemak": 5,
    "Chicken Chop": 12,
    "Burger": 8
}


name = st.text_input("Customer Name")
food = st.selectbox("Food Selection", list(menu.keys()))
qty = st.number_input("Quantity", min_value=0, step=1)


if st.button("Order"):
    try:
        # Validation
        if name == "":
            st.error("Customer name cannot be empty!")
        elif qty <= 0:
            st.error("Quantity must be greater than 0!")
        else:
            total = menu[food] * qty

            st.success("Order Successful!")

            st.write("### Order Details")
            st.write("Name:", name)
            st.write("Food:", food)
            st.write("Quantity:", qty)
            st.write("Total Price: RM", total)

    except Exception:
        st.error("Something went wrong!")