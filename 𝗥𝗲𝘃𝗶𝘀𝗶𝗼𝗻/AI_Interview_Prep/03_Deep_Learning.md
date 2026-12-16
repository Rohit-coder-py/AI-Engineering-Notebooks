# Deep Learning

**1. What is a neural network / perceptron?**
Neurons compute weighted sum + bias, pass through activation. Layers of them learn non-linear patterns.

**2. Forward and backpropagation?**
Forward: input -> prediction. Loss computed. Backprop: chain rule computes gradient of loss w.r.t. each weight; optimizer updates weights.

**3. Activation functions? Why needed?**
Without non-linearity, network = linear model. ReLU (hidden layers, fast, but dying ReLU), Sigmoid (binary output), Softmax (multi-class output), Tanh, LeakyReLU/GELU.

**4. Vanishing / exploding gradient?**
Gradients shrink/grow through many layers. Fix: ReLU, proper init (He/Xavier), batch norm, residual connections, gradient clipping, LSTM/GRU for RNNs.

**5. Loss functions?**
Regression: MSE/MAE/Huber. Binary classification: BCE. Multi-class: CrossEntropy. (Medical Insurance = regression; Fraud = binary.)

**6. Optimizers: SGD vs Adam?**
SGD: simple, may be slow/noisy. Momentum adds speed. Adam: adaptive learning rates + momentum, converges fast, default choice.

**7. Batch size, epoch, learning rate?**
Epoch = one full pass over data. Batch = samples per update. LR = step size: too high diverges, too low is slow.

**8. Regularization in DL?**
Dropout, weight decay, early stopping, data augmentation, batch norm.

**9. Batch norm vs dropout?**
BatchNorm normalizes layer inputs, stabilizes/speeds training. Dropout randomly disables neurons to reduce overfitting.

**10. How does CNN work?**
Convolution filters detect local features (edges -> shapes -> objects), pooling reduces size, FC layers classify. Weight sharing = fewer params. (Cats vs Dogs, Chest X-ray, Indian Food.)

**11. Transfer learning?**
Reuse a pretrained model (ResNet, MobileNet, EfficientNet), freeze early layers, fine-tune last layers. Needs less data, trains faster. (EfficientNet food classifier, Facial Emotion.)

**12. Why RNN fails and what do LSTM/GRU fix?**
RNN has vanishing gradient, poor long-term memory. LSTM adds gates (forget, input, output) and cell state. GRU is simpler with 2 gates.

**13. Why Transformers replaced RNNs?**
Parallel processing (no sequential dependency), self-attention captures long-range relationships, scales better.

**14. Explain self-attention.**
Each token creates Query, Key, Value vectors. Attention score = softmax(QK^T / sqrt(d)) applied to V. Each token decides how much to focus on other tokens. Multi-head = multiple attention views in parallel. Positional encoding adds order info.

**15. Encoder vs decoder?**
Encoder reads/understands input (BERT). Decoder generates output autoregressively with masked attention (GPT). Encoder-decoder (T5, BART) for translation/summarization. (Text Summarizer project.)
