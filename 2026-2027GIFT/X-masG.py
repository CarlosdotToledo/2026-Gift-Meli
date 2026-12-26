import datetime

import streamlit as st
# python -m streamlit run X-masG.py 
# for local testing
from PIL import Image, ImageDraw, ImageFont
import base64



if datetime.datetime.now().month == 12 and datetime.datetime.now().day == 25:
    st.subheader("Seems like this gift is for you!", text_alignment = "center",)

    st.title("Merry Christmas")
    st.divider()


    if "clicks" not in st.session_state:
        st.session_state.clicks=0

    col1,col2,col3=st.columns(3)
    with col2:
        if st.session_state.clicks == 0:###edit stuff here ##Full BOX
    
            gift = Image.open("gift.png").convert("RGBA")
        # Turn any near-white pixel transparent
            new_data = [(255, 255, 255, 0) if r > 240 and g > 240 and b > 240 else (r, g, b, a) for r, g, b, a in gift.getdata()]
            gift.putdata(new_data)
            st.image(gift, width='stretch')
 

        elif st.session_state.clicks == 1: #it sparkles 
            gift_sparkle = Image.open("gift_sparkle.png").convert("RGBA")
            new_data = [(255, 255, 255, 0) if r > 240 and g > 240 and b > 240 else (r, g, b, a) for r, g, b, a in gift_sparkle.getdata()]
            gift_sparkle.putdata(new_data)
            st.image(gift_sparkle, width='stretch')

        elif st.session_state.clicks == 2: #open halfway
            gift_half = Image.open("gift_half.png").convert("RGBA")
            new_data = [(255, 255, 255, 0) if r > 240 and g > 240 and b > 240 else (r, g, b, a) for r, g, b, a in gift_half.getdata()]
            gift_half.putdata(new_data)
            st.image(gift_half, width='stretch')
        elif st.session_state.clicks == 3: #open fully
            gift_open = Image.open("gift_open.png").convert("RGBA")
            new_data = [(255, 255, 255, 0) if r > 240 and g > 240 and b > 240 else (r, g, b, a) for r, g, b, a in gift_open.getdata()]
            gift_open.putdata(new_data)
            st.image(gift_open, width='stretch')
            wait_time = 5  # seconds
            st.write(f"🎁 The gift is open! Enjoy your surprise! 🎁 (Wait for {wait_time} seconds...)")
            



    def play_sound(file_path):
        with open(file_path, "rb") as f:
            data = base64.b64encode(f.read()).decode()
        st.markdown(
            f"""
            <div id="sound_{st.session_state.clicks}">
                <audio autoplay style="display:none;">
                    <source src="data:audio/wav;base64,{data}" type="audio/wav">
                </audio>
            </div>
            """,
            unsafe_allow_html=True,)

    if st.session_state.clicks <= 2: #hides the button after 3 clicks
        st.write("Click the button to shake the gift open!")

        if st.button("click to shake gift open", width= 'stretch'):

            st.session_state.clicks +=1
            play_sound("unwrap.wav")
    if st.session_state.clicks > 0: 
        st.markdown(
            f"""
                 <style> 
                  @keyframes wobble_{st.session_state.clicks} {{ 
                 0%, 100% {{ transform: rotate(0deg); }} 
                 25% {{ transform: rotate(-6deg); }} 
                 75% {{ transform: rotate(6deg); }}
                    }} 
                   img {{
                        animation: wobble_{st.session_state.clicks} 0.5s ease-in-out; 
                       }} 
                      </style>
                        """,
                          
        )
else:
    st.title("It's not quite Christmas yet! come back tomarrow my love")
    gift = Image.open("gift.png").convert("RGBA")
            # Turn any near-white pixel transparent
    new_data = [(255, 255, 255, 0) if r > 240 and g > 240 and b > 240 else (r, g, b, a) for r, g, b, a in gift.getdata()]
    gift.putdata(new_data)
    st.image(gift, width='stretch')
     


unsafe_allow_html=True