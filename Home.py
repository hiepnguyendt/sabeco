import streamlit as st
import sys

sys.path.append("./check_uniform")
sys.path.append("./check_in")
sys.path.append("./product_description")
sys.path.append("./content_moderation")



from check_uniform_app import check_uniform 
from check_in_app import check_in 
from product_description_app import product_description 
from content_moderation_app import content_moderation 

from Main import main


st.set_page_config(layout="wide", page_title="Image Background")

st.sidebar.success("Select a a tool below.")

page_names_to_funcs = {
    "Home": main,
    "Check Uniform": check_uniform,
    "Check In": check_in,
    "Product Description": product_description,
    "Content Moderation": content_moderation,
}

demo_name = st.sidebar.selectbox("Choose a demo", page_names_to_funcs.keys())
page_names_to_funcs[demo_name]()