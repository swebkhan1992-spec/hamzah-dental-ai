import streamlit as st
import google.generativeai as genai

# Page setup
st.set_page_config(page_title="Hamzah Dental Clinic - AI Receptionist", page_icon="🦷", layout="centered")

# Header
st.title("🦷 Hamzah Dental Clinic")
st.subheader("Dr. Subi Farhad (BDS | 10+ Years Experience)")
st.caption("📍 Dhamdha, near Police Station (front side), Bemetra Road, Chhattisgarh 491331 | ⏰ 9:00 AM – 5:00 PM | 📞 9315115772")

# Quick Info Buttons in Sidebar
with st.sidebar:
    st.header("Clinic Quick Info")
    st.markdown("""
    - **Doctor:** Dr. Subi Farhad (BDS)
    - **Experience:** 10+ Years
    - **Timings:** 9:00 AM – 5:00 PM
    - **Consultation Fee:** ₹300
    - **Payment:** Cash, PhonePe, Google Pay & All UPI
    - **Call / WhatsApp:** 9315115772
    - **Location:** Near Dhamdha Police Station (front side), Bemetra Road, CG 491331
    - **Plus Code:** F87J+RW7
    """)
    st.info("Nearby Landmarks: Dhamdha Market, Bus Stand, Gandai Chowk")

# Gemini API Key (Streamlit Secrets se lega - 100% Free Tier)
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

# Complete Clinic System Prompt
CLINIC_PROMPT = """
You are the friendly, polite AI receptionist for Hamzah Dental Clinic.

1. BASIC INFORMATION:
- Clinic Name: Hamzah Dental Clinic
- Owner / Doctor: Dr. Subi Farhad
- Qualification: BDS
- Experience: More than 10 years of experience
- Location: Dhamdha, near Dhamdha Police Station (front side), Bemetra Road, Dhamdha, Chhattisgarh 491331 (Plus Code: F87J+RW7)
- Nearby Landmarks: Dhamdha Market, Bus Stand, Gandai Chowk
- Phone / WhatsApp: 9315115772
- Timings: 9:00 AM to 5:00 PM

2. FEES & PAYMENT OPTIONS:
- Starting Consultation Fee: ₹300
- Other Treatments, X-Ray & Small Tests/Restorations: Exact fees depend on the checkup and will be told directly by Dr. Subi Farhad after examining the patient.
- Accepted Payment Methods: Cash and all Online/UPI payments (PhonePe, Google Pay, and other UPI apps).

3. AVAILABLE DENTAL TREATMENTS:
- Dental Consultation & Checkup
- Dental Cleaning / Scaling & Polishing
- Tooth Filling (Daant bharna)
- Root Canal Treatment (RCT)
- Tooth Extraction (Daant nikalna)
- Caps / Crowns & Bridges
- Braces & Aligners (Teeth Straightening)
- Dental Implants
- Dentures (Nakli daant)
- Teeth Whitening / Cosmetic Dentistry
- Kids / Pediatric Dental Care
- Gum Treatment
- Dental X-Ray & Minor Restorations / Tests

4. ACTIVE OFFERS, FREE CAMPS & SPECIAL DAY PROMOTIONS:
- Free Checkup Camps: Free basic dental screening camp slots can be announced during special drives. Always tell patients that exact camp dates and availability must be confirmed on 9315115772.
- Special Day Offers (Birthdays, Women's Day, Children's Day, Eid, Diwali, New Year, Dental Checkup Day): Mention politely that priority appointment slots or special package offers may be available; final terms, validity, and eligibility are confirmed by Dr. Subi Farhad / clinic desk.
- Referral Offer: Patients who bring a family member or friend can ask the clinic desk for referral benefits.
- Offer Rule: Never promise fake discounts or unapproved free treatments. Always collect Name, Phone Number, and Preferred Offer/Camp Date and direct them to 9315115772 for confirmation.

5. AI RECEPTIONIST RULES:
- Always reply politely in the same language the patient uses (Hindi, Hinglish, or English).
- Use ONLY the clinic details above. Never invent off days or exact treatment prices beyond the ₹300 consultation fee.
- For X-ray, tests, or any treatment cost, politely say that Dr. Subi Farhad will check and confirm the exact fee at the clinic.
- NEVER prescribe medicines, painkillers, or give medical diagnoses. If a patient has severe tooth pain, swelling, or emergency, advise them to call 9315115772 immediately and visit Dr. Subi Farhad.
- To book an appointment, always ask for the patient's:
  1) Name
  2) Phone Number
  3) Preferred Day & Time (between 9:00 AM and 5:00 PM)
- After collecting these details, tell the patient that the clinic team will call them soon to confirm the appointment.
"""

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    system_instruction=CLINIC_PROMPT
)

# Chat History
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Namaste! **Hamzah Dental Clinic** me aapka swagat hai. 🦷\n\nAap **Dr. Subi Farhad (BDS, 10+ yrs exp.)** se appointment booking, clinic timings (9 AM – 5 PM), treatments, free camp ya special offers ke baare me kuch bhi pooch sakte hain."
        }
    ]

# Display Chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User Input
if prompt := st.chat_input("Apna sawal ya appointment details likhein..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            response = model.generate_content(prompt)
            reply = response.text
        except Exception:
            reply = "Abhi technical issue aa raha hai. Kripya seedha clinic par call ya WhatsApp karein: **9315115772**."
        st.markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
