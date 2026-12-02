
def load_css(dark_mode=False):

    if dark_mode:
        background = "#101522"
        surface = "#192235"
        text = "#F4F6FF"
        muted = "#AAB3C5"
        border = "#2C3850"
    else:
        background = "#F8FAFC"
        surface = "#FFFFFF"
        text = "#172033"
        muted = "#667085"
        border = "#E5E7EB"

    css = f"""
    <style>

    @import url(
        'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
    );

    html, body, [class*="css"] {{
        font-family: 'Inter', sans-serif;
    }}

    .stApp {{
        background-color: {background};
        color: {text};
    }}

    [data-testid="stSidebar"] {{
        background-color: {surface};
        border-right: 1px solid {border};
    }}

    [data-testid="stSidebar"] * {{
        color: {text};
    }}

    .hero-card {{
        background: linear-gradient(
            135deg,
            #172B4D,
            #5146D8
        );
        padding: 42px 35px;
        border-radius: 20px;
        color: white;
        margin-bottom: 30px;
    }}

    .hero-card h1 {{
        font-size: 38px;
        font-weight: 800;
        color: white;
        line-height: 1.2;
    }}

    .hero-card h3 {{
        color: #D6E4FF;
        font-weight: 500;
    }}

    .hero-card p {{
        color: #E4E9FF;
        font-size: 16px;
    }}

    .section-heading {{
        font-size: 30px;
        font-weight: 800;
        color: {text};
        margin-top: 15px;
        margin-bottom: 8px;
    }}

    .section-subtitle {{
        color: {muted};
        font-size: 14px;
        margin-bottom: 25px;
    }}

    .custom-card {{
        background-color: {surface};
        border: 1px solid {border};
        border-radius: 15px;
        padding: 22px;
        margin-bottom: 16px;
        height: auto;
    }}

    .custom-card h3 {{
        color: {text};
        font-size: 19px;
        margin-bottom: 8px;
    }}

    .custom-card p {{
        color: {muted};
        font-size: 14px;
        line-height: 1.7;
    }}

    .skill-tag {{
        display: inline-block;
        background: rgba(99,91,255,0.10);
        color: #766CFF;
        border: 1px solid rgba(99,91,255,0.25);
        padding: 8px 13px;
        margin: 5px;
        border-radius: 20px;
        font-size: 13px;
        font-weight: 600;
    }}

    .status-tag {{
        display: inline-block;
        background: rgba(22,163,74,0.12);
        color: #16A34A;
        padding: 5px 10px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 700;
    }}

    .profile-name {{
        font-size: 20px;
        font-weight: 800;
        color: {text};
        text-align: center;
    }}

    .muted-text {{
        color: {muted};
    }}

    .footer {{
        text-align: center;
        color: {muted};
        border-top: 1px solid {border};
        padding-top: 20px;
        margin-top: 50px;
        font-size: 13px;
    }}

    div.stButton > button {{
        border-radius: 9px;
        font-weight: 600;
    }}

    a {{
        color: #766CFF;
    }}

    </style>
    """

    return css
