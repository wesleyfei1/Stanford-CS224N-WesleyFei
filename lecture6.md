# lecture 6:seq to seq 

LSTM && Machine translation

encoder& decoder model



bi-rnn, multilayer-rnn



speech recognition, object recognition, machine translation system

LSTM is very powerful, gradient, bi-LSTM: powerful, encoder & decoder system is very powerful



## Lecture 7: attention mechanism

evaluating of m-t

attention（central concept)



**how do we evaluate machine translation**:

the most common: BLEU: geometric mean of n-gram precision (more overlap, the better)（plus a penalty for too-short system translations)



have several human translation

 find pieces of Machine translation in the human translation（multiple reference translation)



- BLEU: useful but imperfect
- good translation might not get a good BLEU





Phrase-based SMT: stable: 

syntax-based SMT: worse Chinese to English

Neural MT: increase dramatically



### Attention

initial of  attention



2014 to make nn powerful



fit everything into a single hidden state might not be great（not  the way human will translate them.

human will look at the previous part of the sentence to do corresponding  translation（A,B)->(hidden C), and (D)translation will not depende **solely on C**, but also on A, B



should get attention of  them



**core idea**: use direct connection to the encoder to focus on a paticular part 

![image-20251018044320594](D:\WesleyFei\25Fall\cs224-self-learning\lecture6.assets\image-20251018044320594.png)

each time we will look at different word from the input( which will help us translate the sentence)



![image-20251018044531182](D:\WesleyFei\25Fall\cs224-self-learning\lecture6.assets\image-20251018044531182.png)

at last use the attention& hidden to get the output

（don't need to look directly ar the source)

- improve the performance, human like
- solve the bottleneck problem: one hidden 
- helps with vanishing gradient
- some interpretability



some variants to get the attention score

- basic: $e_i=s^T h_i$, but h might be very large, we need to use more general h
- multiplicative attention $e_i=s^T Wh_i$
- reduced-rank attention:$e_i=s^T (U^TV)h_i=(Us)^T(Vh_i)$

我好像在某一次的组会上面见过这个想法



- additive attention(little nn):$e_i=v^Ttanh(W_1h_i+W_2s)$use a simple NN  to calculate the attention initially



we can stick attention in many architectures: every place values, query, attention can compute a weighted sum of the values, dependent on the query



