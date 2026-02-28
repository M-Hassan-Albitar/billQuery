import streamlit as st
from arabic_support import support_arabic_text

# Support Arabic text alignment in all components
support_arabic_text()

# Application Title
st.title("الفاخرة للخياطة الرجالية", text_alignment="center")

# Demonstrating different supported components
st.subheader("خدمة الاستعلام عن الثياب في المنطقة الجنوبية", text_alignment="center")

branches_list = ["فضلا اختر اسم الفرع من هنا", "أبها", "خميس مشيط", "جيزان", "نجران", "الباحة"]

bills_list = ["12345", "54321", "10", "5000"]

select_box = st.selectbox(label="", options=branches_list)

if select_box == "أبها":
    bill_box = st.text_input("", key="bill_number", placeholder="اكتب رقم الفاتورة هنا..")
    search_btn = st.button("استعلم")
    if search_btn and bill_box in bills_list:
        st.write(f"الثياب رقم {bill_box}  و صلت الفرع يا غالي😍😍 ")

        print("Abha")
    elif search_btn and bill_box not in bills_list:
        st.write(f" .. باذن الله قريبا بتصل ياغالي 🪡🪡 ")
