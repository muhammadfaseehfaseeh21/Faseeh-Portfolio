    )

    st.markdown("### Contact Information")

    st.write(f"📍 {PERSONAL_INFO['location']}")

    if (
        PERSONAL_INFO["email"]
        and "YOUR_EMAIL" not in PERSONAL_INFO["email"]
        and "@" in PERSONAL_INFO["email"]
    ):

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
