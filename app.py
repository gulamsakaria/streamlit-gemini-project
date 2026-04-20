import re
import streamlit as st
from api_calling import note_genarator, audio_transcription, quiz_generator


def quiz_data_parser(quizzes):
    quiz_list = []
    blocks = re.split(r"\n\s*\n", quizzes.strip())

    for block in blocks:
        lines = [line.strip() for line in block.splitlines() if line.strip()]
        if not lines:
            continue

        title = lines[0]
        question = ""
        options = []
        correct_answer = ""

        for line in lines[1:]:
            if line.startswith("Question:"):
                question = line.replace("Question:", "").strip()
            elif re.match(r"^[A-D]\)", line):
                options.append(line)
            elif line.startswith("Correct Answer:"):
                correct_answer = line.replace("Correct Answer:", "").strip()

        quiz_list.append({
            "title": title,
            "question": question,
            "options": options,
            "correct_answer": correct_answer
        })

    return quiz_list

st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate Note Summary and Quizzes")
st.divider()

with st.sidebar:
    st.header("Controls")

    images = st.file_uploader(
        "Upload the photos of your note",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True
    )

    if images:
        if len(images) > 3:
            st.error("Upload max 3 images")
        else:
            st.subheader("Preview")
            cols = st.columns(len(images))

            for i, img in enumerate(images):
                with cols[i]:
                    st.image(img, use_container_width=True)
    
    #difficulty 
    selected_options =st.selectbox(
        "Enter the difficulty of  your quizz",
        ("Easy","Medium","Hard"),
        index=None

    )
    
   


    

    st.button("Click for Submit",type ="primary")

pressed = st.button("Generate")


if pressed: 
    if not images:
        st.error("You Must upload 1 image")
    elif not selected_options:
        st.error("You Must select a difficulty")


    if images and selected_options:
     
     
     

        #note
        with st.container(border=True):

            st.subheader("Your note")
            with st.spinner("AI is writing notes for you"):
                 genarated_notes = note_genarator(images)
                  #the portion below will be replaced bt api call 
                 st.markdown(genarated_notes)



        #audio 
        with st.container(border=True):
            st.subheader("Audio")
            with st.spinner("AI is creating Audio for you"):
                audio_transcript = audio_transcription(genarated_notes )
                  #the portion below will be replaced bt api call 
                st.audio(audio_transcript)




        #quiz
        with st.container(border=True):
            st.subheader(f"Quiz {selected_options} Difficulty")
            with st.spinner("AI is creating quiz for you"):     #the portion below will be replaced bt api call 
                quizzes = quiz_generator(genarated_notes, selected_options)
                all_quizzes = quiz_data_parser(quizzes)

                for i, quiz in enumerate(all_quizzes):
                    st.write(quiz["title"])
                    st.write(quiz["question"])
                    st.radio(
                        f"Select your answer for quiz {i+1}",
                        quiz["options"],
                        index=None,
                        key=f"quiz_{i}"
                    )

                    show_answer = st.checkbox(
                        f"Show correct answer for quiz {i+1}",
                        key=f"answer_{i}"
                    )

                    if show_answer:
                        st.success(f"Correct Answer: {quiz['correct_answer']}")


         


