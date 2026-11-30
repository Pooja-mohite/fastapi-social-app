
import streamlit as st
import requests
import base64
import urllib.parse


# --------------------------------
# CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Simple Social",
    page_icon="🚀",
    layout="wide"
)

import os
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("API_URL", "http://localhost:8000")


# --------------------------------
# SESSION STATE
# --------------------------------

if "token" not in st.session_state:
    st.session_state.token = None

if "user" not in st.session_state:
    st.session_state.user = None

if "auth_page" not in st.session_state:
    st.session_state.auth_page = "login"

if "signup_email" not in st.session_state:
    st.session_state.signup_email = ""


# --------------------------------
# API HEADERS
# --------------------------------

def get_headers():
    if st.session_state.token:
        return {
            "Authorization": f"Bearer {st.session_state.token}"
        }
    return {}


# --------------------------------
# ERROR HANDLER
# --------------------------------

def get_error_message(response):
    try:
        detail = response.json().get("detail", response.text)
        if isinstance(detail, list):
            return "; ".join(
                str(item.get("msg", item)) if isinstance(item, dict)
                else str(item)
                for item in detail
            )
        return str(detail)
    except Exception:
        return response.text or "Something went wrong"


# --------------------------------
# LOGIN / SIGNUP PAGE
# --------------------------------

def login_page():

    st.title("🚀 Welcome to Simple Social")
    st.write("Connect, Share and Explore!")

    st.markdown("---")

    # Both options are visible immediately
    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "🔐 Login",
            use_container_width=True,
            type="primary" if st.session_state.auth_page == "login" else "secondary"
        ):
            st.session_state.auth_page = "login"
            st.rerun()

    with col2:
        if st.button(
            "📝 Sign Up",
            use_container_width=True,
            type="primary" if st.session_state.auth_page == "signup" else "secondary"
        ):
            st.session_state.auth_page = "signup"
            st.rerun()

    st.markdown("---")

    # --------------------------------
    # LOGIN FORM
    # --------------------------------

    if st.session_state.auth_page == "login":

        st.subheader("🔐 Login to your account")

        with st.form("login_form"):

            email = st.text_input(
                "Email",
                value=st.session_state.signup_email,
                placeholder="Enter your email"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password"
            )

            login_submit = st.form_submit_button(
                "Login",
                use_container_width=True,
                type="primary"
            )

        if login_submit:

            if not email or not password:
                st.warning("Please enter email and password.")

            else:
                login_data = {
                    "username": email,
                    "password": password
                }

                try:
                    response = requests.post(
                        f"{API_URL}/auth/jwt/login",
                        data=login_data,
                        timeout=15
                    )

                    if response.status_code == 200:

                        token_data = response.json()

                        st.session_state.token = token_data["access_token"]

                        # Fetch logged-in user details
                        user_response = requests.get(
                            f"{API_URL}/users/jwt/me",
                            headers=get_headers(),
                            timeout=15
                        )

                        if user_response.status_code == 200:

                            st.session_state.user = user_response.json()
                            st.success("Login successful!")
                            st.rerun()

                        else:
                            st.session_state.token = None
                            st.error(
                                "Unable to fetch user details: "
                                + get_error_message(user_response)
                            )

                    else:
                        st.error(
                            "Login failed: "
                            + get_error_message(response)
                        )

                except requests.exceptions.RequestException as e:
                    st.error(f"Backend connection error: {e}")

        st.info("Don't have an account? Click Sign Up above.")


    # --------------------------------
    # SIGNUP / REGISTRATION FORM
    # --------------------------------

    elif st.session_state.auth_page == "signup":

        st.subheader("📝 Create a New Account")

        with st.form("signup_form"):

            new_email = st.text_input(
                "Email",
                placeholder="Enter your email"
            )

            new_password = st.text_input(
                "Password",
                type="password",
                placeholder="Create a password"
            )

            confirm_password = st.text_input(
                "Confirm Password",
                type="password",
                placeholder="Re-enter your password"
            )

            signup_submit = st.form_submit_button(
                "Create Account",
                use_container_width=True,
                type="primary"
            )

        if signup_submit:

            if not new_email or not new_password or not confirm_password:
                st.warning("Please fill all the fields.")

            elif new_password != confirm_password:
                st.error("Passwords do not match!")

            else:

                signup_data = {
                    "email": new_email,
                    "password": new_password
                }

                try:
                    response = requests.post(
                        f"{API_URL}/auth/jwt/register",
                        json=signup_data,
                        timeout=15
                    )

                    if response.status_code in (200, 201):

                        st.success(
                            "Account created successfully! "
                            "Please login with your credentials."
                        )

                        st.session_state.signup_email = new_email
                        st.session_state.auth_page = "login"
                        st.rerun()

                    else:
                        st.error(
                            "Registration failed: "
                            + get_error_message(response)
                        )

                except requests.exceptions.RequestException as e:
                    st.error(f"Backend connection error: {e}")

        st.info("Already have an account? Click Login above.")


# --------------------------------
# IMAGEKIT TEXT OVERLAY
# --------------------------------

def encode_text_for_overlay(text):

    if not text:
        return ""

    base64_text = base64.b64encode(
        text.encode("utf-8")
    ).decode("utf-8")

    return urllib.parse.quote(base64_text)


def create_transformed_url(original_url, transformation_params, caption=None):

    if caption:
        encoded_caption = encode_text_for_overlay(caption)

        text_overlay = (
            f"l-text,ie-{encoded_caption},ly-N20,lx-20,"
            f"fs-100,co-white,bg-000000A0,l-end"
        )

        transformation_params = text_overlay

    if not transformation_params:
        return original_url

    parts = original_url.split("/")

    base_url = "/".join(parts[:4])
    file_path = "/".join(parts[4:])

    return (
        f"{base_url}/tr:{transformation_params}/{file_path}"
    )


# --------------------------------
# UPLOAD PAGE
# --------------------------------

def upload_page():

    st.title("📸 Share Something")

    uploaded_file = st.file_uploader(
        "Choose media",
        type=[
            "png", "jpg", "jpeg",
            "mp4", "avi", "mov", "mkv", "webm"
        ]
    )

    caption = st.text_area(
        "Caption:",
        placeholder="What's on your mind?"
    )

    if uploaded_file and st.button("Share", type="primary"):

        with st.spinner("Uploading..."):

            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    uploaded_file.type
                )
            }

            data = {
                "caption": caption
            }

            try:
                response = requests.post(
                    f"{API_URL}/upload",
                    files=files,
                    data=data,
                    headers=get_headers(),
                    timeout=120
                )

                if response.status_code in (200, 201):
                    st.success("Post uploaded successfully!")
                    st.rerun()

                else:
                    st.error(
                        "Upload failed: " + get_error_message(response)
                    )

            except requests.exceptions.RequestException as e:
                st.error(f"Upload error: {e}")


# --------------------------------
# FEED PAGE
# --------------------------------

def feed_page():

    st.title("🏠 Social Feed")

    try:
        response = requests.get(
            f"{API_URL}/feed",
            headers=get_headers(),
            timeout=30
        )

        if response.status_code == 200:

            posts = response.json().get("Post", [])

            if not posts:
                st.info("No posts yet! Be the first to share something.")
                return

            for post in posts:

                st.markdown("---")

                col1, col2 = st.columns([4, 1])

                with col1:
                    st.markdown(
                        f"**{post['email']}** • "
                        f"{post['created_at'][:10]}"
                    )

                with col2:

                    if post.get("is_owner", False):

                        if st.button(
                            "🗑️",
                            key=f"delete_{post['id']}",
                            help="Delete post"
                        ):

                            delete_response = requests.delete(
                                f"{API_URL}/posts/{post['id']}",
                                headers=get_headers(),
                                timeout=15
                            )

                            if delete_response.status_code == 200:
                                st.success("Post deleted successfully!")
                                st.rerun()

                            else:
                                st.error(
                                    "Delete failed: "
                                    + get_error_message(delete_response)
                                )

                caption = post.get("caption", "")

                if post["file_type"] == "image":

                    image_url = create_transformed_url(
                        post["url"],
                        "",
                        caption
                    )

                    st.image(image_url, width=400)

                else:

                    video_url = create_transformed_url(
                        post["url"],
                        "w-400,h-200,cm-pad_resize,bg-blurred"
                    )

                    st.video(video_url, width=400)
                    st.caption(caption)

                st.markdown("")

        else:
            st.error(
                "Failed to load feed: " + get_error_message(response)
            )

    except requests.exceptions.RequestException as e:
        st.error(f"Feed connection error: {e}")


# --------------------------------
# MAIN APP
# --------------------------------

if st.session_state.user is None:

    login_page()

else:

    st.sidebar.title(
        f"👋 Hi {st.session_state.user['email']}!"
    )

    st.sidebar.markdown("---")

    page = st.sidebar.radio(
        "Navigate:",
        ["🏠 Feed", "📸 Upload"]
    )

    st.sidebar.markdown("---")

    if st.sidebar.button("Logout", use_container_width=True):

        st.session_state.user = None
        st.session_state.token = None
        st.session_state.auth_page = "login"
        st.session_state.signup_email = ""

        st.rerun()

    if page == "🏠 Feed":
        feed_page()

    elif page == "📸 Upload":
        upload_page()
