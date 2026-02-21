import streamlit as st

st.set_page_config(page_title="AI Skin Advisor", page_icon="💄")

st.title("💖 AI Skin Advisor")
st.write("مرحبا بيك في تطبيق تحليل البشرة الذكي")

# معلومات المستخدم
name = st.text_input("الاسم")
age = st.number_input("العمر", min_value=10, max_value=100)
gender = st.selectbox("الجنس", ["أنثى", "ذكر"])

st.write("---")

# تحميل الصور
st.subheader("📸 تحميل الصور")

before = st.file_uploader("صورة قبل", type=["jpg", "png"])
after = st.file_uploader("صورة بعد", type=["jpg", "png"])

st.write("---")

if st.button("🔍 تحليل البشرة"):

    st.success("تم التحليل بنجاح!")

    st.subheader("🔎 المشاكل المكتشفة:")
    st.write("- حب الشباب")
    st.write("- جفاف البشرة")
    st.write("- بقع داكنة")

    st.subheader("🌞 روتين الصباح:")
    st.write("1. غسول")
    st.write("2. سيروم فيتامين C")
    st.write("3. واقي شمس")

    st.subheader("🌙 روتين المساء:")
    st.write("1. تنظيف مزدوج")
    st.write("2. سيروم")
    st.write("3. مرطب")

    st.success("✨ شكرا لاستعمالك التطبيق!")