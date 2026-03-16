import streamlit as st
if 'patients' not in st.session_state:
    st.session_state.patients = []
if 'doctors' not in st.session_state:
    st.session_state.doctors = []
if 'appointments' not in st.session_state:
    st.session_state.appointments = []
st.title("🏥 Hospital Management System")
menu = ["Add Patient", "Add Doctor", "Book Appointment", "View Records"]
choice = st.sidebar.selectbox("Menu", menu)
if choice == "Add Patient":
    st.subheader("Patient Registration")
    with st.form("p_form"):
        name = st.text_input("Name")
        age = st.number_input("Age", min_value=0, max_value=120)
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        illness = st.text_input("Illness")
        if st.form_submit_button("Submit"):
            if name:
                st.session_state.patients.append({"Name": name, "Age": age, "Gender": gender, "Illness": illness})
                st.success(f"Added {name}")
elif choice == "Add Doctor":
    st.subheader("Doctor Registration")
    with st.form("d_form"):
        name = st.text_input("Doctor Name")
        spec = st.text_input("Specialization")
        if st.form_submit_button("Submit"):
            if name:
                st.session_state.doctors.append({"Name": name, "Specialization": spec})
                st.success(f"Dr. {name} Added")
elif choice == "Book Appointment":
    st.subheader("Booking")
    if not st.session_state.patients or not st.session_state.doctors:
        st.error("Missing Patient or Doctor data.")
    else:
        with st.form("a_form"):
            p_list = [p['Name'] for p in st.session_state.patients]
            d_list = [d['Name'] for d in st.session_state.doctors]
            sel_p = st.selectbox("Patient", p_list)
            sel_d = st.selectbox("Doctor", d_list)
            if st.form_submit_button("Book"):
                st.session_state.appointments.append({"Patient": sel_p, "Doctor": sel_d})
                st.success("Appointment Booked")
elif choice == "View Records":
    st.subheader("Hospital Database")
    st.write("### Patients")
    st.table(st.session_state.patients)
    st.write("### Doctors")
    st.table(st.session_state.doctors)
    st.write("### Appointments")
    st.table(st.session_state.appointments)