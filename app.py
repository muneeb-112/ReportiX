import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt
from PIL import Image

try:
    tab_logo = Image.open("reportix.png") # Aap apna koi bhi logo yahan de sakti hain
except FileNotFoundError:
    tab_logo = "📊"

st.set_page_config(
    page_title="ReportiX", # Tab ka naam
    page_icon=tab_logo,               # Tab ka naya logo
    layout="wide"                    # Dashboard ka full layout screen (Optional)
)

st.set_page_config(layout="wide")
st.image("reportix.png", width=300)
st.markdown("<h1 style='text-align: center; font-weight: bold; color:#0CA1FD;'> READ INSTRUCTIONS BEFORE UPLOADING A FILE </h1>", unsafe_allow_html=True)
if st.toggle("Show Instructions"):
    st.write("1. Your File have Columns Names")
    st.write("> Date")
    st.write("> Products")
    st.write("> Quantity")
    st.write("> Price per Unit")
    st.write("> Total Amount")
    st.write(
    "Example: If Your Column Name is 'Product Category', Renamed it to 'Products' "
    "<br><br><b>OR</b><br><br> "
    "If Your Column Name is 'Amount', Renamed it to 'Total Amount' and so on.. "
    "<br><br><b>BEFORE UPLOADING YOUR FILE</b>", 
    unsafe_allow_html=True
)
user_sheet = st.file_uploader("Please Upload 'CSV' or 'EXCEL' File", type=["csv", "xlsx"])
if user_sheet is not None:
    file_name = user_sheet.name

    try:
        if file_name.endswith('.csv'):
            df = pd.read_csv(user_sheet)
        elif file_name.endswith('.xlsx'):
            df = pd.read_excel(user_sheet)
        st.success(f"Your {file_name} File is Uploaded Successfully")

        total_sale = df['Total Amount'].sum()
        currency_option = st.selectbox(
            "Select Currency Symbol:",
            ["$", "₨", "€", "£", "AED", "SAR", "¥", "¥", "₩", "₹", "Rp", "C$"]
        )
        st.subheader(f"Your Total Sale Amount is {currency_option} {total_sale:,.2f}")
        st.write('\n\n')
        st.space()
        st.write("")

        df['Date'] = pd.to_datetime(df['Date'])
        df['Month'] = df['Date'].dt.month
        df['Weekday'] = df['Date'].dt.day_name()
        df['Year'] = df['Date'].dt.year

# DAY wise chart
        st.markdown("<h1 style='text-align: center; font-weight: bold;'> DAY WISE SALE </h1>", unsafe_allow_html=True)
        plt.figure(figsize=(6, 2.5))
        #custom_colors = ["#0CA1FD", "#04C5E2", '#72EFDD']
        plt.hist(df['Weekday'], bins=35, color="#0267DB", edgecolor= 'black')
        plt.xlabel('DAYS', fontweight='bold')
        plt.ylabel('NO OF SALES', fontweight='bold')
        #plt.grid(True, which='both', linestyle='--', linewidth=1, color='black')
        st.pyplot(plt, use_container_width=False)
        st.write('\n\n')
        st.space()
        st.write("")

# Products and Total Amount wise chart
        st.markdown("<h1 style='text-align: center; font-weight: bold;'> PRODUCT WISE SALE </h1>", unsafe_allow_html=True)
        plt.figure(figsize=(6, 2.5))
        product_sales = df.groupby('Products')['Total Amount'].sum().reset_index()
        plt.bar(product_sales['Products'], product_sales['Total Amount'], color="#0267DB", edgecolor= 'black')
        plt.xlabel('Products', fontweight='bold')
        plt.ylabel('SALES', fontweight='bold')
        plt.gca().yaxis.get_major_locator().set_params(integer=True)
        st.pyplot(plt, use_container_width=False)
        st.write('\n\n')
        st.space()
        st.write("")

# Month wise Scatter Plot
        st.markdown("<h1 style='text-align: center; font-weight: bold;'> MONTH WISE SALE </h1>", unsafe_allow_html=True)
        monthly_sales = df.groupby('Month')['Total Amount'].sum().reset_index()
# 2. Canvas Frame ka size set krein
        plt.figure(figsize=(6, 2.5))
# 3. Line Chart banayein (Grouped data use krein aur marker='o' lagayein)
        plt.plot(monthly_sales['Month'], monthly_sales['Total Amount'], color="#086FE6", marker='o', linestyle='-')
# 4. Labels aur Grid lagayein
        plt.xlabel('MONTHS', fontweight='bold')
        plt.ylabel('SALES', fontweight='bold')
        #plt.grid(True, linestyle='--', alpha=0.5)
        st.pyplot(plt, use_container_width=False)
        st.write('\n\n')
        st.space()
        st.write("")

# Month wise quantity sales
        st.markdown("<h1 style='text-align: center; font-weight: bold;'> QUANTITY SALE, MONTH WISE </h1>", unsafe_allow_html=True)
        monthly_qty = df.groupby('Month')['Quantity'].sum().reset_index()
        plt.figure(figsize=(6, 2.7))
        plt.bar(monthly_qty['Month'], monthly_qty['Quantity'], color="#0267DB", edgecolor= 'black')
        plt.xlabel('MONTHS', fontweight='bold')
        plt.ylabel('QUANTITY', fontweight='bold')
        plt.gca().yaxis.get_major_locator().set_params(integer=True)
        st.pyplot(plt, use_container_width=False)
        st.write('\n\n')
        st.space()
        st.write("")

# Sales Years wise
        st.markdown("<h1 style='text-align: center; font-weight: bold;'> YEARLY SALE </h1>", unsafe_allow_html=True)
        year_qty = df.groupby('Year')['Total Amount'].sum().reset_index()
        plt.figure(figsize=(6, 2.7))
        plt.bar(year_qty['Year'], year_qty['Total Amount'], color="#0267DB", edgecolor= 'black')
        plt.xlabel('YEARS', fontweight='bold')
        plt.ylabel('SALES', fontweight='bold')
        plt.gca().yaxis.get_major_locator().set_params(integer=True)
        st.pyplot(plt, use_container_width=False)

    except Exception as e:
        st.error(f"Error reading file: {e}")

#LOGOS FOR CONTACT


try:
    # 1. Dono laptop mein saved images ko load krein
    linkedin_img = Image.open("image_2f5171bc.png")
    whatsapp_img = Image.open("whatsapplogo.png")
    
    st.markdown("<br><br><hr>", unsafe_allow_html=True) # Divider line
    st.markdown("<h4 style='text-align: center; color: white; font-weight: bold;'>Let's Connect!</h4>", unsafe_allow_html=True)
    
  
    st.markdown("<br><br><hr>", unsafe_allow_html=True) # Divider line
    
    # 1. Sirf 3 columns banayein ge. Darmiyan wale column ko bara size (5) dein ge khali space ke liye
    col_left, col_middle_space, col_right = st.columns([1, 5, 1])
    
    # 2. Left corner mein LinkedIn lagane ke liye
    with col_left:
        st.image(linkedin_img, width=45)
        st.markdown("[**LinkedIn** 🔗](https://www.linkedin.com/in/muneeb-ullah-253898298?utm_source=share_via&utm_content=profile&utm_medium=member_android)")
        
    # 3. Right corner mein WhatsApp lagane ke liye
    with col_right:
        st.image(whatsapp_img, width=45)
        st.markdown("[**WhatsApp** 💬](https://wa.me/923180387132)")

except FileNotFoundError:
    st.error("Error")



