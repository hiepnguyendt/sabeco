import streamlit as st
import check_in_lib as glib
import sys
sys.path.append("../Libs")
import Libs as lib 

def check_in():

 st.title("Verify the check-in area")
 st.subheader("Select an Image") 
 uploaded_file = st.file_uploader("Select an image", type=['png', 'jpg'], label_visibility="collapsed")
 
 if uploaded_file:
    uploaded_image_preview = lib.get_bytesio_from_bytes(uploaded_file.getvalue())
    st.image(uploaded_image_preview)
 else:
    st.write("Please upload an image to get started.")

 go_button = st.button("Go", type="primary")
 st.subheader("Result")
 if go_button:
    with st.spinner("Processing..."):
        image_bytes = uploaded_file.getvalue()
        response = glib.get_response_from_model(
            prompt_content="Đây có phải là quán nhậu, nhà hàng tiệc cưới hoặc cửa hàng, tiệm tạp hóa bán bia không? Trả lời có hoặc không? Giải thích tại sao không?",
            image_bytes=image_bytes
        )
        st.write(response)
