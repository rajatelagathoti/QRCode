import streamlit as st
import qrcode
from io import BytesIO

st.set_page_config(
    page_title="QR Code Generator",
    page_icon="🔳",
    layout="centered"
)

st.title("🔳 QR Code Generator")
st.write("Enter text, a URL, or any data and generate a QR code.")

data = st.text_area(
    "Enter the data:",
    placeholder="https://example.com"
)

if st.button("Generate QR Code"):
    if data.strip():
        qr = qrcode.make(data)

        # Save QR code to memory
        buffer = BytesIO()
        qr.save(buffer, format="PNG")
        buffer.seek(0)

        st.success("QR Code generated successfully!")

        st.image(buffer, caption="Your QR Code", width=300)

        st.download_button(
            label="⬇️ Download QR Code",
            data=buffer.getvalue(),
            file_name="QRCode.png",
            mime="image/png"
        )
    else:
        st.warning("Please enter some data first.")
