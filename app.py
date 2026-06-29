import streamlit as st
from api_calling import note_generator, audio_transcription, quiz_generator
from PIL import Image


st.title("Note summary and quiz generator")
st.markdown("Upload upto 3 images to generate note summary and quiz questions")
st.divider()

with st.sidebar:
    st.header("Controls")

    # File uploader for images
    images = st.file_uploader(
        "Upload the photos of your note:",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True
    )

    

    if images:
        if len(images) > 3:
            st.error("Upload at max 3 images")
        else:
            pil_images = []

            for img in images:
                pil_image = Image.open(img)
                pil_images.append(pil_image)

            st.subheader("Uploaded images:")

            col = st.columns(len(pil_images))
            
            for i, img in enumerate(pil_images):
                with col[i]:
                    st.image(img)

    # Options for difficulty level
    st.subheader("Quiz difficulty level: ")
    selected_option = st.selectbox(
        "Select the difficulty level for quiz questions",
        ("Easy", "Medium", "Hard"),
        index=None # index=None means no default selection, user has to select one
    )



    pressed = st.button("Submit", type="primary")  #type="primary" makes the button more prominent
    
if pressed:
    if not pil_images:
        st.error("Please upload at least one image to generate note summary and quiz questions")
    if not selected_option:
        st.error("Please select a difficulty level for quiz questions")
    if pil_images and selected_option:

        
        
        # container for note summary

        with st.container(border=True):
            st.subheader("Your note:")

            #the portion below will be replaced by API Call

            with st.spinner("AI is Generating note summary..."):
                generated_notes = note_generator(pil_images) # generating note summary through the api call
                st.markdown(generated_notes)

        
        
         
        
        # audio transcript
        with st.container(border=True):
            st.subheader("Your Audio Transcript:")



            # portion will be replaced by the generated note summary based on the uploaded images
            with st.spinner("AI is Generating Audio Transcript..."):

                # Clearing the markdowns

                generated_notes = generated_notes.replace("#", "")
                generated_notes = generated_notes.replace("*", "")
                generated_notes = generated_notes.replace("-", "")
                generated_notes = generated_notes.replace("`", "")


                audio_transcription = audio_transcription(generated_notes)
                st.audio(audio_transcription)

        
        # quiz questions

        with st.container(border=True):
            st.subheader(f"Quiz questions (Difficulty level: {selected_option}):")

            # portion will be replaced by the generated note summary based on the uploaded images
            with st.spinner("AI is Generating Quiz..."):
                quizzes = quiz_generator(pil_images, selected_option)
                st.markdown(quizzes)