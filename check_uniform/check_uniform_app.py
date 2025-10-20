import streamlit as st
import check_uniform.check_uniform_lib as glib
import sys
sys.path.append("../Libs")
import Libs as lib 

def check_uniform():

 st.title("Check uniform")
 prompt_text =""

 st.subheader("Select an Image") 
 uploaded_file = st.file_uploader("Select an image", type=['png', 'jpeg'], label_visibility="collapsed")
 if uploaded_file:
        uploaded_image_preview = lib.get_bytesio_from_bytes(uploaded_file.getvalue())
        st.image(uploaded_image_preview)
    
 go_button = st.button("Go", type="primary")
 st.subheader("Result")
 
 if go_button:
        with st.spinner("Processing..."):
            image_bytes = uploaded_file.getvalue()
            response = glib.get_response_from_model(
                prompt_content=prompt_text, 
                image_bytes=image_bytes,
            )
        
        st.write_stream(response)
