import streamlit as st
from pathlib import Path
import base64


from data import (
    PERSONAL_INFO,
    SKILLS,
    PROJECTS,
    EDUCATION,
    CERTIFICATES,
    EXPERIENCE
)

from styles import load_css


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Mohammed Faseeh Ahmed | AI Developer",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================
# LOAD THEME
# =====================================

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = False

st.markdown(
    load_css(st.session_state.dark_mode),
    unsafe_allow_html=True
)


# =====================================
# HELPER FUNCTIONS
# =====================================

def section_heading(title, subtitle=""):

    st.markdown(
        f"""
        <div class="section-heading">{title}</div>
        <div class="section-subtitle">{subtitle}</div>
        """,
        unsafe_allow_html=True
    )


def show_image(image_path, caption=None):

    path = Path(image_path)

    if path.exists():
        st.image(
            str(path),
            caption=caption,
            use_container_width=True
        )


def valid_link(url):

    return (
        isinstance(url, str)
        and url.startswith(("https://", "http://"))
        and "YOUR_" not in url
        and "YOUR-" not in url
    )


# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.markdown(
        '<div class="profile-name">Mohammed Faseeh Ahmed</div>',
        unsafe_allow_html=True
    )

    show_image("assets/picture.png")

    st.caption("AI Developer | BS CS Student")

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Go to",
        [
            "Home",
            "About Me",
            "Skills",
            "Projects",
            "Certificates",
            "Experience",
            "Contact"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### Appearance")

    dark_mode = st.toggle(
        "Dark Mode",
        value=st.session_state.dark_mode
    )

    if dark_mode != st.session_state.dark_mode:

        st.session_state.dark_mode = dark_mode

        st.rerun()

    st.divider()

    st.caption("Portfolio Version 1.0")

    if valid_link(PERSONAL_INFO["github"]):
        st.link_button(
            "Visit GitHub",
            PERSONAL_INFO["github"],
            use_container_width=True
        )


# =====================================
# HOME PAGE
# =====================================

if page == "Home":

    st.markdown(
        f"""
        <div class="hero-card">
            <p>WELCOME TO MY PORTFOLIO</p>

            <h1>
                Hi, I'm {PERSONAL_INFO["name"]}
            </h1>

            <h3>
                AI Developer & BS Computer Science Student
            </h3>

            <p>
                {PERSONAL_INFO["tagline"]}
            </p>

            <p>
                📍 {PERSONAL_INFO["location"]}
            </p>

            <span class="status-tag">
                Open to Internship Opportunities
            </span>
        </div>
        """,
        unsafe_allow_html=True
    )

    section_heading(
        "What I Do",
        "Exploring AI and building practical applications."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="custom-card">
                <h3>🤖 Generative AI</h3>
                <p>Building applications powered by AI language models.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class="custom-card">
                <h3>⚙️ Agentic AI</h3>
                <p>Exploring intelligent agents and automated workflows.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            """
            <div class="custom-card">
                <h3>💻 AI Development</h3>
                <p>Developing and deploying AI-powered web applications.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.divider()

    section_heading(
        "Featured Projects",
        "Some of my AI application projects."
    )

    for project in PROJECTS[:3]:

        with st.container(border=True):

            st.subheader(project["name"])
            st.caption(project["category"])
            st.write(project["description"])

            if valid_link(project["demo"]):
                st.link_button(
                    "Live Demo",
                    project["demo"]
                )

    st.divider()

    if valid_link(PERSONAL_INFO["github"]):
        st.link_button(
            "Explore My GitHub",
            PERSONAL_INFO["github"]
        )


# =====================================
# ABOUT ME PAGE
# =====================================

elif page == "About Me":

    section_heading(
        "About Me",
        "Get to know more about my background."
    )

    st.markdown(PERSONAL_INFO["about"])

    st.divider()

    section_heading("Education")

    for education in EDUCATION:

        with st.container(border=True):

            st.subheader(education["degree"])
            st.write(education["institute"])
            st.write(education["description"])

    section_heading("Professional Certification")

    for certificate in CERTIFICATES:

        with st.container(border=True):

            st.subheader(certificate["name"])
            st.write(certificate["organization"])
            st.write(certificate["description"])


# =====================================
# SKILLS PAGE
# =====================================

elif page == "Skills":

    section_heading(
        "Technical Skills",
        "Technologies and areas I am learning and working with."
    )

    categories = sorted(set(
        skill["category"] for skill in SKILLS
    ))

    selected_category = st.selectbox(
        "Filter Skills",
        ["All Skills"] + categories
    )

    filtered_skills = [
        skill for skill in SKILLS
        if selected_category == "All Skills"
        or skill["category"] == selected_category
    ]

    cols = st.columns(3)

    for index, skill in enumerate(filtered_skills):

        with cols[index % 3]:

            st.markdown(
                f"""
                <div class="custom-card">
                    <h3>💡 {skill["name"]}</h3>
                    <p>{skill["category"]}</p>
                </div>
                """,
                unsafe_allow_html=True
            )


# =====================================
# PROJECTS PAGE
# =====================================

elif page == "Projects":

    section_heading(
        "My Projects",
        "AI-powered applications and development work."
    )

    search = st.text_input(
        "Search Projects",
        placeholder="Search by project name..."
    )

    for project in PROJECTS:

        if search.lower() not in (
            project["name"] + project["category"]
        ).lower():
            continue

        with st.container(border=True):

            st.subheader(project["name"])

            st.caption(project["category"])

            st.write(project["description"])

            st.caption(
                f'Status: {project["status"]}'
            )

            col1, col2 = st.columns(2)

            with col1:

                if valid_link(project["github"]):

                    st.link_button(
                        "GitHub Code",
                        project["github"],
                        use_container_width=True
                    )

            with col2:

                if valid_link(project["demo"]):

                    st.link_button(
                        "Live Demo",
                        project["demo"],
                        use_container_width=True
                    )



# =====================================
# CERTIFICATES PAGE
# =====================================

elif page == "Certificates":

    section_heading(
        "My Certificates",
        "Professional learning and achievements."
    )

    for certificate in CERTIFICATES:

        with st.container(border=True):

            st.subheader(certificate["name"])

            st.write(
                f'Issued by: {certificate["organization"]}'
            )

            st.write(certificate["description"])

            file_path = Path(certificate["image"])

            if file_path.exists():

                if file_path.suffix.lower() == ".pdf":

                    pdf_data = base64.b64encode(
                        file_path.read_bytes()
                    ).decode("utf-8")

                    st.markdown(
                        f"""
                        <iframe
                            src="data:application/pdf;base64,{pdf_data}"
                            width="100%"
                            height="600"
                            type="application/pdf">
                        </iframe>
                        """,
                        unsafe_allow_html=True
                    )

                    st.download_button(
                        "Download Certificate",
                        data=file_path.read_bytes(),
                        file_name=file_path.name,
                        mime="application/pdf"
                    )

                else:
                    show_image(str(file_path))

            else:
                st.warning("Certificate file not found.")


# =====================================
# EXPERIENCE PAGE
# =====================================

elif page == "Experience":

    section_heading(
        "Experience & Opportunities",
        "My development journey and career goals."
    )

    for experience in EXPERIENCE:

    

                
            


# =====================================
# EXPERIENCE PAGE
# =====================================

elif page == "Experience":

    section_heading(
        "Experience & Opportunities",
        "My development journey and career goals."
    )

    for experience in EXPERIENCE:

        with st.container(border=True):

            st.subheader(experience["role"])

            st.caption(experience["organization"])

            st.write(experience["description"])

    st.divider()

    st.subheader("Career Interests")

    st.write(
        "- AI Developer Intern\n"
        "- Generative AI Intern\n"
        "- Agentic AI Intern\n"
        "- Python Developer Intern"
    )

    st.success(
        "Interested in learning and contributing "
        "to real-world software projects."
    )


# =====================================
# CONTACT PAGE
# =====================================

elif page == "Contact":

    section_heading(
        "Contact Me",
        "Let's connect and discuss opportunities."
    )

    st.write(
        "I am interested in AI projects, "
        "internships and professional collaboration."
    )

    st.markdown("### Contact Information")

    st.write(f"📍 {PERSONAL_INFO['location']}")

    if PERSONAL_INFO["email"]:

    st.link_button(
        "Send Me an Email",
        "mailto:" + PERSONAL_INFO["email"]
    )

    if valid_link(PERSONAL_INFO["github"]):

        st.link_button(
            "GitHub Profile",
            PERSONAL_INFO["github"]
        )

    if valid_link(PERSONAL_INFO["linkedin"]):

        st.link_button(
            "LinkedIn Profile",
            PERSONAL_INFO["linkedin"]
        )

    st.divider()

    st.subheader("Send an Email")

    with st.form("contact_form"):

        visitor_name = st.text_input("Your Name")

        visitor_email = st.text_input("Your Email")

        message = st.text_area("Your Message")

        submitted = st.form_submit_button(
            "Prepare Email",
            use_container_width=True
        )

        if submitted:

            if (
                visitor_name.strip()
                and visitor_email.strip()
                and message.strip()
            ):

                from urllib.parse import quote

                subject = quote(
                    f"Portfolio Contact from {visitor_name}"
                )

                body = quote(
                    f"Name: {visitor_name}\n"
                    f"Email: {visitor_email}\n\n"
                    f"Message:\n{message}"
                )

                email = PERSONAL_INFO["email"]

                st.markdown(
                    f"[Open Email App](mailto:{email}"
                    f"?subject={subject}&body={body})"
                )

                st.success(
                    "Your email draft is ready. "
                    "Open the link to send it."
                )

            else:

                st.warning(
                    "Please fill in all fields."
                )


# =====================================
# FOOTER
# =====================================

st.divider()

st.markdown(
    f"""
    <div class="footer">
        <p>
            © 2026 {PERSONAL_INFO["name"]}.
            All Rights Reserved.
        </p>
        <p>
            Built with Python and Streamlit.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
