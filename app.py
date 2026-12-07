import streamlit as st

st.title("College FAQ Chatbot 🎓")
st.write("College pathi ethavathu kelunga!")

question = st.text_input("Un question-a inga type pannu:")

faqs = {
    "timing": "College timing 9 AM to 4 PM.",
    "fees": "Fees details-ku office la contact pannunga.",
    "holiday": "Next holiday Sunday. Holiday list notice board la irukku.",
    "hostel": "Hostel irukku. Boys & Girls hostel separate-a irukku.",
    "bus": "College bus ellam route kum irukku.",
    "exam": "Exam timetable exam cell la kedaikkum.",
    "admission": "Admission open irukku. Office la form edukalam.",
    "library": "Library timing 9 AM to 5 PM. Saturday half day."
}

if st.button("Ask"):
    q = question.lower()
    found = False
    for key, ans in faqs.items():
        if key in q:
            st.success(ans)
            found = True
            break
    if not found:
        st.warning("Itha pathi enakku theriyala, office la kekkuriya?")