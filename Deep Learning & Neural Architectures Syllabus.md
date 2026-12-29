Deep Learning & Neural Architectures Syllabus

**Type:** Major | **Focus:** Employability

### Course Objectives

- To understand deep learning fundamentals and architectures
- To implement neural networks for real-world problems
- To explore advanced architectures like CNN, RNN, Transformers
- To optimize and evaluate deep learning models

### Unit I — Deep Learning Fundamentals

- **Introduction to Deep Learning:** evolution from ML to DL; applications of deep learning
- **Neural Network Basics:** perceptron model; multi-layer perceptron (MLP)
- **Activation Functions:** sigmoid, ReLU, tanh; softmax
- **Loss Functions:** MSE; cross-entropy
- **Training Neural Networks:** forward propagation; backpropagation

### Unit II — Convolutional Neural Networks (CNN)

- **CNN Architecture:** convolution layers; pooling layers; fully connected layers
- **Image Feature Extraction:** filters and kernels; feature maps
- **CNN Architectures:** LeNet; AlexNet; VGG
- **Transfer Learning:** pretrained models; fine-tuning

### Unit III — Recurrent Neural Networks (RNN)

- **Sequence Modeling:** sequential data
- **RNN Architecture:** vanilla RNN; limitations
- **Advanced RNN:** LSTM; GRU
- **Applications:** time-series; NLP

### Unit IV — Advanced Neural Architectures

- **Attention Mechanism:** concept and importance
- **Transformers:** encoder-decoder; self-attention
- **GANs (Intro):** generator and discriminator
- **Autoencoders:** encoding and decoding; applications

### Unit V — Model Optimization & Deployment

- **Regularization Techniques:** dropout; batch normalization
- **Optimization Algorithms:** Adam, RMSProp
- **Hyperparameter Tuning:** grid search
- **Model Deployment (Intro):** saving models; inference pipelines

### Reference Books

1. Goodfellow, I., Bengio, Y., & Courville, A. _Deep Learning_. MIT Press.
2. Chollet, F. _Deep Learning with Python_. Manning.
3. Géron, A. _Hands-On Machine Learning_. O'Reilly.


### List of Practicals

1. Implement MLP for classification
2. Activation function comparison
3. CNN for image classification
4. Transfer learning using pretrained models
5. RNN for sequence prediction
6. LSTM implementation
7. Attention mechanism demo
8. Transformer model demo
9. Autoencoder implementation
10. GAN basic implementation
11. Hyperparameter tuning
12. Model evaluation experiment
13. Save and load model
14. DL mini project

---

### Upgraded Learning for Modern DL (Extra Topics to Learn)

1. **Unit II (CNNs):** Add **ResNet / residual connections**, **data augmentation**, **Batch Normalization**, and **modern transfer learning** (ConvNeXt / ViT).
2. **Unit III (RNNs):** Trim time spent on vanilla RNNs; focus on sequence-to-sequence limitations that directly motivate Attention mechanisms.
3. **Unit IV (Advanced Architectures):** Add **positional encoding**, **multi-head self-attention**, **Layer Normalization**, **VAEs**, **Diffusion models (intro)**, and **fine-tuning pretrained Transformers (LoRA / Hugging Face)**.
4. **Unit V (Optimization & Deployment):** Add **SGD + Momentum**, **AdamW**, **learning-rate schedulers**, **weight decay**, **mixed precision (AMP)**, **early stopping**, **random / Bayesian hyperparameter search (e.g., Optuna)**, **ONNX export**, **quantization**, and **basic API serving (e.g., FastAPI)**.
5. **Practicals & Rigor:** Replace *"grid search"* with random/Bayesian search, deepen *"demo"* practicals (Attention, Transformer) into full from-scratch implementations, and explicitly cover **Xavier/He initialization**, **vanishing/exploding gradients**, **tokenization**, and **GAN/VAE loss functions**.

