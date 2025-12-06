import streamlit as st

from Terminal_Bot import ai_response
from db_manager import initialize_database, add_hotel_info, get_all_hotel_info, book_room
from translator_1 import translate_text

initialize_database()

if not get_all_hotel_info():
    add_hotel_info('Deluxe', 4000, 100)
    add_hotel_info('Standard', 2500, 20)
    add_hotel_info('Suite', 7000, 5)

st.set_page_config(page_title="Hotel Chatbot", layout="wide")
st.header("Hotel Booking Chatbot")

language_options= {"English":"en", "Tamil":"ta", "Hindi": "hi"}
selected_language_name= st.sidebar.selectbox("Select Language", list(language_options.keys()))
selected_language_code= language_options[selected_language_name]

st.sidebar.markdown(f"Currently conversing in: **{selected_language_name}**")

if "messages" not in st.session_state:
    st.session_state.messages=[]

if "show_booking_form" not in st.session_state:
    st.session_state.show_booking_form= False

if "booking_status" not in st.session_state:
    st.session_state.booking_status= None


col1, col2= st.columns([2, 1])

with col1:
    st.subheader(translate_text("Chat", dest_language=selected_language_code))
    
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message['content'])
    
    def generate_response(prompt_input, lang_code):
        response= ai_response(prompt=prompt_input, lang= lang_code)
        return response

    if prompt:= st.chat_input(translate_text("What can I do for you?", dest_language=selected_language_code)):
        with st.chat_message("user"):
            st.markdown(prompt)
        st.session_state.messages.append({"role":"user", "content": prompt})

        if "book" in prompt.lower() or "reservation" in prompt.lower():
            st.session_state.show_booking_form= True
            booking_message= translate_text("Great! Let's proceed with the booking. Please fill in the details on the right.", dest_language=selected_language_code)
        else:
            booking_message= None
        
        with st.chat_message("assistant"):
            with st.spinner(translate_text("Thinking....", dest_language=selected_language_code)):
                message_plcc= st.empty()
                full_response= generate_response(prompt, selected_language_code)
                if booking_message:
                    full_response= booking_message
                message_plcc.markdown(full_response)
                

        st.session_state.messages.append({"role":"assistant", "content": full_response})




with col2:
    st.subheader(translate_text("Quick Booking", dest_language=selected_language_code))

    if st.session_state.show_booking_form or st.button(translate_text("Book a Room", dest_language=selected_language_code)):
        st.session_state.show_booking_form= True
        
        with st.form("booking_form"):
            st.write(translate_text("Enter your booking details:", dest_language=selected_language_code))
            hotel_info= get_all_hotel_info()
            room_types= [room[0] for room in hotel_info]

            user_name= st.text_input(translate_text("Your Name", dest_language=selected_language_code))
            room_type= st.selectbox(
                translate_text("Room Type", dest_language=selected_language_code),
                room_types)
            num_rooms= st.number_input(
                translate_text("Number of Rooms", dest_language=selected_language_code),
                min_value=1,
                max_value=10,
                value=1
            )
            check_in_date = st.date_input(
                translate_text("Check-in Date", dest_language=selected_language_code)
            )
            check_out_date=st.date_input(
                translate_text("Check-out Date", dest_language=selected_language_code)
            )
            submit_button= st.form_submit_button(translate_text("Confirm Booking", dest_language=selected_language_code))
            if submit_button:
                if not user_name:
                    st.error(translate_text("Please enter your name", dest_language=selected_language_code))
                elif check_out_date<=check_in_date:
                    st.error(translate_text("Check-out date must be after check-in date", dest_language=selected_language_code))
                else:
                    if book_room(user_name, room_type, num_rooms, str(check_in_date), str(check_out_date)):
                        success_message=translate_text(
                            f"Booking successful! Confirmation for {user_name}, {num_rooms} {room_type} room(s) from {check_in_date} to {check_out_date}.", 
                            dest_language=selected_language_code
                        )
                        st.success(success_message)
                        st.session_state.booking_status= "success"

                        bot_message= translate_text(
                            f"Your Booking is confirmed! {num_rooms} {room_type} room(s) for {user_name} from {check_in_date} to {check_out_date}.",
                            dest_language=selected_language_code
                        )
                        st.session_state.messages.append({"role": "assistant", "content":bot_message})
                        st.session_state.show_booking_form= False
                    else:
                        error_message= translate_text(
                            "Booking failed. Please check your details and try again.",
                            dest_language=selected_language_code
                        )
                        st.error(error_message)
        

    st.subheader(translate_text("Available Rooms", dest_language=selected_language_code))
    hotel_info=get_all_hotel_info()
    if hotel_info:
        for room_type, price, availability in hotel_info:
            st.info(f"**{room_type}**: Rs.{price}/night -  {availability} available")
    else:
        st.warning(translate_text("No rooms available", dest_language=selected_language_code))
    
                
                    

                    
