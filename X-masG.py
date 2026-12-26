import datetime
import streamlit as st
# python -m streamlit run X-masG.py 
# for local testing
from PIL import Image, ImageDraw, ImageFont
import base64
import time
import streamlit.components.v1 as components

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent



#if datetime.datetime.now().month == 12 and datetime.datetime.now().day >= 25:
if True:
    if "clicks" not in st.session_state:
        st.session_state.clicks = 0

    if "stage_time" not in st.session_state:
        st.session_state.stage_time = None

    if "sound_click" not in st.session_state:
        st.session_state.sound_click = -1

    st.title("Merry Christmas")
    st.divider()

    if st.session_state.clicks < 3:
        st.subheader("Seems like this gift is for you!", text_alignment="center",)


    #def play_sound(BASE_DIR, file_name):
        #file_path = BASE_DIR / file_name
       # with open(file_path, "rb") as f:
           # data = base64.b64encode(f.read()).decode()
    def play_sound(file_name):
        file_path = BASE_DIR / file_name
        with open(file_path, "rb") as f:
            data = base64.b64encode(f.read()).decode()
            components.html(
            f"""
            <audio id="gift_sound" autoplay preload="auto">
                <source src="data:audio/wav;base64,{data}" type="audio/wav">
            </audio>

            <script>
                const audio = document.getElementById("gift_sound");
                audio.play().catch(() => {{
                    // Browser may block automatic playback.
                }});
            </script>
            """,
            height=0,
            width=0,
        )


    # Timer runs separately so the gift image is not constantly redrawn
    @st.fragment(run_every="1s")
    def check_timer():

        if st.session_state.clicks == 3:

            if st.session_state.stage_time is None:
                st.session_state.stage_time = time.monotonic()

            if time.monotonic() - st.session_state.stage_time >= 5:
                st.session_state.clicks = 4
                st.session_state.stage_time = time.monotonic()
                st.rerun()

        elif st.session_state.clicks == 4:

            if st.session_state.stage_time is None:
                st.session_state.stage_time = time.monotonic()

            if time.monotonic() - st.session_state.stage_time >= 20:
                st.session_state.clicks = 5
                st.session_state.stage_time = None
                st.rerun()


    col1, col2, col3 = st.columns(3)

    with col2:

        if st.session_state.clicks == 0:###edit stuff here ##Full BOX
            gift = Image.open(BASE_DIR / "gift.png").convert("RGBA")
            # Turn any near-white pixel transparent
            new_data = [(255, 255, 255, 0) if r > 240 and g > 240 and b > 240 else (r, g, b, a) for r, g, b, a in gift.getdata()]
            gift.putdata(new_data)
            st.image(gift, width='stretch')

        elif st.session_state.clicks == 1: #it sparkles
            gift_sparkle = Image.open(BASE_DIR / "gift_sparkle.png").convert("RGBA")
            new_data = [(255, 255, 255, 0) if r > 240 and g > 240 and b > 240 else (r, g, b, a) for r, g, b, a in gift_sparkle.getdata()]
            gift_sparkle.putdata(new_data)
            st.image(gift_sparkle, width='stretch')

        elif st.session_state.clicks == 2: #open halfway
            gift_half = Image.open(BASE_DIR / "gift_half.png").convert("RGBA")
            new_data = [(255, 255, 255, 0) if r > 240 and g > 240 and b > 240 else (r, g, b, a) for r, g, b, a in gift_half.getdata()]
            gift_half.putdata(new_data)
            st.image(gift_half, width='stretch')

        elif st.session_state.clicks == 3: #open fully
            gift_open = Image.open(BASE_DIR / "gift_open.png").convert("RGBA")
            new_data = [(255, 255, 255, 0) if r > 240 and g > 240 and b > 240 else (r, g, b, a) for r, g, b, a in gift_open.getdata()]
            gift_open.putdata(new_data)
            st.image(gift_open, width='stretch')

            wait_time = 5  # seconds
            st.write(f"🎁 The gift is open! Enjoy your surprise! 🎁 (Wait for {wait_time} seconds...)")

            # Increment clicks to prevent further interaction
            # Rerun the app to update the state and show the next message

        elif st.session_state.clicks == 4:

            st.write("A little note from me to you: Merry Christmas my love! I hope this gift brings a smile to your face. You mean the world to me. Enjoy your surprise!")

            scroll = Image.open(BASE_DIR / "meli-scroll-2026.png").convert("RGBA")
            new_data = [(255, 255, 255, 0) if r > 240 and g > 240 and b > 240 else (r, g, b, a) for r, g, b, a in scroll.getdata()]
            scroll.putdata(new_data)
            st.image(scroll, width='stretch')

            st.write("I love you so much! ❤️ one more announcment in 20 seconds!")

            wait_time = 20  # seconds

            # Increment clicks to prevent further interaction
            # Rerun the app to update the state and show the next message

        elif st.session_state.clicks == 5:

            st.subheader("🎉 Surprise! 🎉 Melissas Little christmas book will be available for you to read very soon!")

            Meli_2026_book = Image.open(BASE_DIR / "Meli-book-2026.png").convert("RGBA")
            new_data = [(255, 255, 255, 0) if r > 240 and g > 240 and b > 240 else (r, g, b, a) for r, g, b, a in Meli_2026_book.getdata()]
            Meli_2026_book.putdata(new_data)
            st.image(Meli_2026_book, width='stretch')


    if st.session_state.clicks <= 2: #hides the button after 3 clicks
        st.write("Click the button to shake the gift open!")

        if st.button("click to shake gift open", width='stretch'):

            st.session_state.clicks += 1

            if st.session_state.clicks == 3:
                st.session_state.stage_time = time.monotonic()

            st.rerun()


    if 0 < st.session_state.clicks <= 3:

        if st.session_state.sound_click != st.session_state.clicks:
            st.session_state.sound_click = st.session_state.clicks
            play_sound("unwrap.wav")


    if 0 < st.session_state.clicks <= 3:
        st.markdown(
            f"""
            <style>
                @keyframes wobble_{st.session_state.clicks} {{
                    0%, 100% {{ transform: rotate(0deg); }}
                    25% {{ transform: rotate(-6deg); }}
                    75% {{ transform: rotate(6deg); }}
                }}

                [data-testid="stImage"] img {{
                    animation: wobble_{st.session_state.clicks} 0.5s ease-in-out;
                }}
            </style>
            """,
            unsafe_allow_html=True
        )


    if st.session_state.clicks in (3, 4):
        check_timer()


else:
    st.title("It's not quite Christmas yet! come back tomarrow my love")

    gift = Image.open((BASE_DIR / "gift.png").convert("RGBA"))
    # Turn any near-white pixel transparent
    new_data = [(255, 255, 255, 0) if r > 240 and g > 240 and b > 240 else (r, g, b, a) for r, g, b, a in gift.getdata()]
    gift.putdata(new_data)
    st.image(gift, width='stretch')