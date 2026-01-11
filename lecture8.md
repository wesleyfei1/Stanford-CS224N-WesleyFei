# Lecture 8: transformer

before 2016: encode sentences with a bi-LSTM

define out output and use an LSTM to generate it



use attention to allow flexible access to memory(memory can boost out modle)



now we use building blocks that we can replace LSTM!!!



**RNN problem**: 

- unrolled left-to-right,

nearby word often affect ecah other's meanings

however, **they use sequence length steps to know related words**

O(n), we want more direct connection between words

-  lack of parallelizability:

unparallelizable operations. but GPU can perform a bunch of independent computations at once

![image-20251019203545418](D:\WesleyFei\25Fall\cs224-self-learning\lecture8.assets\image-20251019203545418.png)



attention: each words as a query to access and get from a set of values

all words attend to all words in previous layer.

![image-20251019203803327](D:\WesleyFei\25Fall\cs224-self-learning\lecture8.assets\image-20251019203803327.png)

lookup table: keys values, query

![image-20251019203846695](D:\WesleyFei\25Fall\cs224-self-learning\lecture8.assets\image-20251019203846695.png) 

attention:

![image-20251019203931674](D:\WesleyFei\25Fall\cs224-self-learning\lecture8.assets\image-20251019203931674.png)

![image-20251019204117444](D:\WesleyFei\25Fall\cs224-self-learning\lecture8.assets\image-20251019204117444.png)

x=xi+pi,pi is the position representations

![image-20251019204402087](D:\WesleyFei\25Fall\cs224-self-learning\lecture8.assets\image-20251019204402087.png)

mask the future in self-attention



self-attention, add&norm, ffn, add-norm

- pretraining, be able to do
-  transformer as benchmark

transformer:

- quadratic compute in self-attention: QK^T

- positional



do transformer modifications transfer??
