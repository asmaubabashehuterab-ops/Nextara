import streamlit as st
import importlib.util

st.set_page_config(
    page_title="NEXARA",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 NEXARA")
st.subheader("Creativity. Innovation. Possibility.")

st.markdown("""
Welcome to **NEXARA** — a space for creativity, ambition,
technology and turning ideas into reality.
""")

st.divider()

st.header("System Status")

if importlib.util.find_spec("supabase"):
    st.success("Supabase package installed")
else:
    st.error("Supabase package missing. Check requirements.txt.")

st.success("Streamlit is running!")

st.divider()

st.header("Connect your NEXARA backend")

supabase_url = st.secrets.get("SUPABASE_URL", "")
supabase_key = st.secrets.get("SUPABASE_KEY", "")

if supabase_url and supabase_key:
    from supabase import create_client

    try:
        client = create_client(supabase_url, supabase_key)
        st.success("Supabase connection configured!")
    except Exception as error:
        st.error(f"Connection error: {error}")
else:
    st.warning("Add your Supabase credentials in Streamlit Secrets.")

st.caption("NEXARA | Built for ideas without limits.")
