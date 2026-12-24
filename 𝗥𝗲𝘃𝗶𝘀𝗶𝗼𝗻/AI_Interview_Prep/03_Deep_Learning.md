# Deep Learning

**1. What is a neural network?**
"It's made of layers of small units called neurons. Each one takes a weighted sum of its inputs, adds a bias and applies an activation function. By stacking layers, the network can learn complex patterns."

**2. Explain forward and backpropagation.**
"In the forward pass, the input goes through the network and we get a prediction and a loss. In backpropagation, we use the chain rule to find how much each weight contributed to that loss. Then the optimizer updates the weights."

**3. Why do we need activation functions?**
"Without them, the whole network behaves like one linear model, however many layers it has. ReLU is the usual choice for hidden layers, sigmoid for binary output and softmax for multi-class output."

**4. What are vanishing and exploding gradients?**
"As gradients travel back through many layers, they can become very small or very large. Then training either stops improving or becomes unstable. ReLU, good initialization, normalization and residual connections help, and gradient clipping handles exploding gradients."

**5. Which loss function would you use?**
"For regression, MSE, MAE or Huber. For binary classification, binary cross-entropy. For multi-class classification, cross-entropy."

**6. SGD vs Adam?**
"SGD updates weights using the gradient with one learning rate. Adam adapts the step size for each parameter and uses momentum, so it usually converges faster. I'd start with Adam, though well-tuned SGD can sometimes generalise better."

**7. What are epoch, batch size and learning rate?**
"An epoch is one full pass over the data. Batch size is how many samples we use for one update. Learning rate is the step size. Too high and training may diverge, too low and it's very slow."

**8. How do you regularize a deep learning model?**
"I'd use dropout, weight decay, early stopping and data augmentation."

**9. Batch norm vs dropout?**
"Batch normalization normalizes activations, which makes training faster and more stable. Dropout randomly switches off neurons during training, so the network doesn't depend too much on any one of them."

**10. How does a CNN work?**
"A CNN slides small filters over an image to detect local features. Early layers find edges, and deeper layers find shapes and objects. Pooling reduces the size, and the final layers do the classification. Because filters are shared, it needs far fewer parameters."

**11. What is transfer learning?**
"We take a model already trained on a large dataset, like ResNet or EfficientNet, and adapt it to our task. Usually I freeze the early layers, train a new head, and then fine-tune some later layers. It works well when data is limited."

**12. What problem do LSTM and GRU solve?**
"Simple RNNs struggle to remember things from far back because of vanishing gradients. LSTM uses a cell state and three gates to decide what to keep and forget. GRU is a simpler version with two gates."

**13. Why did Transformers replace RNNs?**
"RNNs process one token at a time. Transformers process the sequence in parallel during training, and attention lets any token look at any other directly. So they handle long-range context better and scale much better."

**14. Explain self-attention in simple words.**
"Each word looks at the other words and decides which ones matter for understanding it. In 'the animal didn't cross the road because it was tired', attention helps connect 'it' with 'animal'. Technically, we create query, key and value vectors, compare queries with keys, apply softmax and take a weighted sum of values."

**15. Encoder vs decoder?**
"The encoder reads and understands the input, like in BERT. The decoder generates output one token at a time, like in GPT. Models like T5 and BART use both, which suits translation and summarization."

**16. What is positional encoding? (new)**
"Attention on its own doesn't know word order. Positional information tells the model where each token is, so 'dog bites man' and 'man bites dog' are treated differently."

**17. Your training loss goes down but validation loss goes up. What do you do? (new)**
"That's a sign of overfitting. I'd use early stopping, add more data or augmentation, increase regularization or reduce the model size."
