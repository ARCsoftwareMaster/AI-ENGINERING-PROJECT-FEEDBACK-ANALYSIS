import tensorflow as tf 
from keras.datasets import mnist
from keras.models import Sequential
from keras.layers import Conv2D, Flatten, Dense, ReLU,MaxPooling2D
import matplotlib.pyplot as plt

(X_train, y_train),(X_test,y_test) = mnist.load_data()
X_train = X_train.reshape(-1,28,28,1)/ 255
X_test = X_test.reshape(-1,28,28,1) / 255

print(X_train.shape)
plt.imshow(X_train[3])

cnn_model = Sequential([
    Conv2D(32,(3,3),input_shape=(28,28,1)),
    ReLU(),
    MaxPooling2D((2,2)),
    Conv2D(64,(3,3),input_shape=(28,28,1)),
    ReLU(),
    MaxPooling2D((2,2)),
    Conv2D(128,(3,3),input_shape=(28,28,1)),
    ReLU(),
    MaxPooling2D((2,2)),
    Flatten(),
    Dense(128, activation= 'relu'),
    Dense(64, activation= 'relu'),
    Dense(32, activation= 'relu'),
    Dense(10, activation= 'softmax')
])

cnn_model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
cnn_model.fit(X_train,y_train,epochs=10, batch_size=64, validation_data=(X_test,y_test))

cnn_model.save('cnn_model_h5.keras')

loss,accuracy = cnn_model.evaluate(X_test,y_test)

print("Loss:", loss)
print("Accuracy:", accuracy)

from PIL import Image
import numpy as np
def tahmin(image_path):
    img = Image.open(image_path).convert('L')
    img = img.resize((28,28))
    img_array = np.array(img)
    img_array = img_array.reshape(-1,28,28,1)/255
    
    prediction = cnn_model.predict(img_array)
    predicted_number = np.argmax(prediction)
    print(predicted_number)
    
    plt.imshow(img, cmap='gray')
    plt.title(f"Tahmin: {predicted_number}")
    plt.axis('off')
    plt.show()

giris = input("Lütfen tahmin ettirmek istediğiniz dosya yolunu giriniz:")
tahmin(giris)

