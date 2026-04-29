import streamlit as st
import numpy as np
import cv2
from tensorflow.keras.models import load_model
from PIL import Image

# Load the trained model
model = load_model("cnn_mnist.h5")

st.set_page_config(page_title="MNIST Digit Classifier")
st.title("🧠 MNIST Digit Predictor")

st.write("Upload a 28x28 image or draw a digit for prediction.")

# Upload image
uploaded_file = st.file_uploader("Upload a digit image (28x28 px, grayscale):", type=["png", "jpg", "jpeg"])

def preprocess_image(image):
    image = image.convert("L")  # convert to grayscale
    image = image.resize((28, 28))  # resize to 28x28
    img_array = np.array(image)
    img_array = 255 - img_array  # invert (optional)
    img_array = img_array / 255.0  # normalize
    img_array = img_array.reshape(1, 28, 28, 1)
    return img_array

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Digit", width=150)
    
    processed = preprocess_image(image)
    
    prediction = model.predict(processed)
    predicted_label = np.argmax(prediction)

    st.success(f"✅ Predicted Digit: **{predicted_label}**")

# Optional: Drawing Pad (requires extra setup using streamlit-drawable-canvas)
try:
    from streamlit_drawable_canvas import st_canvas

    st.write("Or draw a digit below (draw in white on black):")
    canvas_result = st_canvas(
        fill_color="#000000",
        stroke_width=10,
        stroke_color="#FFFFFF",
        background_color="#000000",
        height=280,
        width=280,
        drawing_mode="freedraw",
        key="canvas"
    )

    if canvas_result.image_data is not None:
        
        img = canvas_result.image_data
        img = cv2.cvtColor(img.astype(np.uint8), cv2.COLOR_RGBA2GRAY)
        img = cv2.resize(img, (28, 28))
        img = 255 - img  # invert
        img = img / 255.0
        img = img.reshape(1, 28, 28, 1)
        pred = model.predict(img)
        label = np.argmax(pred)
        st.success(f"✍️ Predicted from drawing: **{label}**")

except:
    st.warning("To enable drawing, run: `pip install streamlit-drawable-canvas`")

