import streamlit as st

st.title("Our First Streamlit App")
st.header("Exploring different Text Elements")
st.subheader("A closer look at streamlit's text functions")
st.subheader("Even more examples...")
st.text("this app demostrates different ways to display text")
st.write("Hello there, world!")

st.markdown(
    """
        We could use markdown to create:

        - **Bold** and *italic* text
        - lists
        - links like [Streamlit docs](https://docs.streamlit.io)
        - code blocks:

        ```python
        import streamlit as st

        st.write("Hey there")
        ```
    """
)