# 🧠 MNIST Digit Classifier

A web-based handwritten digit recognition application built with Streamlit and TensorFlow. Upload an image or draw a digit to get instant predictions using a trained CNN model.

## 🌟 Features

- **Image Upload**: Upload 28x28 pixel grayscale images for digit prediction
- **Interactive Drawing**: Draw digits directly on a canvas for real-time recognition
- **CNN Model**: Powered by a Convolutional Neural Network trained on the MNIST dataset
- **User-Friendly Interface**: Clean and intuitive Streamlit web interface

## 🚀 Demo

Simply upload a handwritten digit image or draw one on the canvas, and the model will predict which digit (0-9) it represents.

## 📋 Requirements

- Python 3.7+
- TensorFlow
- Streamlit
- OpenCV
- NumPy
- Pillow
- streamlit-drawable-canvas (optional, for drawing feature)

## 🔧 Installation

1. Clone the repository:
```bash
git clone https://github.com/MuhamadTalha12/Mnist-Digit-Classifier.git
cd Mnist-Digit-Classifier
```

2. Install required dependencies:
```bash
pip install tensorflow streamlit opencv-python numpy pillow
```

3. (Optional) Install drawing canvas support:
```bash
pip install streamlit-drawable-canvas
```

## 💻 Usage

Run the Streamlit application:
```bash
streamlit run app.py
```

The app will open in your default web browser. You can then:
- Upload a 28x28 pixel grayscale image of a handwritten digit
- Or draw a digit on the interactive canvas

## 📁 Project Structure

```
mnist-digit-classifier/
│
├── app.py              # Main Streamlit application
├── cnn_mnist.h5        # Trained CNN model
├── cnn_mnist_n.h5      # Alternative trained model
└── README.md           # Project documentation
```

## 🤖 Model Information

The application uses a Convolutional Neural Network (CNN) trained on the MNIST dataset, which contains 70,000 images of handwritten digits (0-9). The model is pre-trained and saved as `cnn_mnist.h5`.

## 🎯 How It Works

1. **Image Preprocessing**: Uploaded images are converted to grayscale, resized to 28x28 pixels, normalized, and inverted if necessary
2. **Prediction**: The preprocessed image is fed into the CNN model
3. **Output**: The model returns the predicted digit with confidence scores

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## 👤 Author

**MuhamadTalha**
- GitHub: [@MuhamadTalha12](https://github.com/MuhamadTalha12)

## 🙏 Acknowledgments

- MNIST dataset by Yann LeCun
- Streamlit for the amazing web framework
- TensorFlow team for the deep learning framework
