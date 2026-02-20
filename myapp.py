import streamlit as st
# import numpy as np
# import pandas as pd

# st.title("My First App")
# name = st.text_input("Enter your name")

# if st.button("Submit"):
#     st.success(f"Hello",{name})

# df = pd.DataFrame(np.random.randn(10,2), columns=['A','B'])
# st.line_chart(df)
# st.bar_chart(df)

# # media layout
# st.sidebar.title("Navbar")
# st.image("https://photographylife.com/wp-content/uploads/2014/09/Nikon-D750-Image-Samples-2.jpg",caption="sample image")
# st.video("https://youtu.be/KNThhd4lwwc")

# #File uploading and caching
# upload_file = st.file_uploader("upload a csv", type="csv")
# if upload_file:
#     df = pd.read_csv(upload_file)
#     st.dataframe(df)


st.header("This is a header")
st.subheader("This a subheader")
st.markdown("**Bold**, *Italic*, `Code`, [Link](https://streamlit.io)")
st.code("for i in range(5): print(i)", language="python")
st.text_input("What's your name?")
st.text_area("Write something...")
st.number_input("Pick a number", min_value=0, max_value=100)
st.slider("Choose a range",0, 100)
st.selectbox("Select a fruit", ["Apple","Banana","Mango"])
st.multiselect("Choose toppings",["Cheese","Tomato","Olives"])
st.radio("Pick one", ["Option A", "Option B"])
st.checkbox("I agree to the terms")

with st.form("login_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Login")

    if submitted:
        st.success(f"Welcome,{username}!")