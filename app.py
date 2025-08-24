import cv2
import numpy as np
from PIL import Image
import streamlit as st
import base64
import os

def cartoonify_image(img_path):
    # Read the image
    img = cv2.imread(img_path)
    
    # Resize image for faster processing
    img = cv2.resize(img, (640, 480))
    
    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Apply median blur
    gray = cv2.medianBlur(gray, 7)
    
    # Detect edges in the image
    edges = cv2.adaptiveThreshold(gray, 255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY, 9, 10)
    
    # Apply bilateral filter to smooth the image
    color = cv2.bilateralFilter(img, d=9, sigmaColor=75, sigmaSpace=75)
    
    # Combine the edges and the color image
    cartoon = cv2.bitwise_and(color, color, mask=edges)
    
    # Convert back to PIL image
    cartoon = cv2.cvtColor(cartoon, cv2.COLOR_BGR2RGB)
    cartoon = Image.fromarray(cartoon)
    return cartoon

def get_binary_file_downloader_html(bin_file, file_label='File'):
    with open(bin_file, 'rb') as f:
        data = f.read()
    bin_str = base64.b64encode(data).decode()
    href = f'<a href="data:application/octet-stream;base64,{bin_str}" download="{os.path.basename(bin_file)}">[ Download Cartoonified Image ]</a>'
    return href

def main():
    st.title("Cartoonify Your Image")
    st.text("Upload an image and get a cartoonified version!")

    image_file = st.file_uploader("Upload Image", type=['jpg', 'png', 'jpeg'])

    if image_file is not None:
        # Save the uploaded image
        img_path = "uploaded_image.jpg"
        with open(img_path, "wb") as f:
            f.write(image_file.getvalue())
        
        st.image(image_file, caption='Uploaded Image', use_column_width=True)

        if st.button("Cartoonify"):
            st.warning("Processing...")
            cartoon_image = cartoonify_image(img_path)
            st.image(cartoon_image, caption='Cartoonified Image', use_column_width=True)
            cartoon_image.save('cartoonified_image.jpg')
            st.markdown(get_binary_file_downloader_html('cartoonified_image.jpg', 'Download Cartoonified Image'), unsafe_allow_html=True)

if __name__ == "__main__":
    main()
