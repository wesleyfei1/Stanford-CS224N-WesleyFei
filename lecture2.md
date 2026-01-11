# Lecture 2

look deeper into word2vec

more on word 2 vec

can we capture the essence of word meaning more effectively by counting

word senses



be able to read and understand word embeddings papers by the end of class



optimization: gradient descent

![image-20251017213713642](D:\WesleyFei\25Fall\cs224-self-learning\lecture2.assets\image-20251017213713642.png)

stochastic,mini-batch gradient descent



bag of word model: don't count in  possition



## more details:

why two vectors?  easier optimization



loss function: naive softmax? more optimized variants: hierarchical softmax, negative sampling

 **nagative sampling**

![image-20251017214638831](D:\WesleyFei\25Fall\cs224-self-learning\lecture2.assets\image-20251017214638831.png)

train some logistic regression:

![image-20251017214714136](D:\WesleyFei\25Fall\cs224-self-learning\lecture2.assets\image-20251017214714136.png)

![image-20251017214813894](D:\WesleyFei\25Fall\cs224-self-learning\lecture2.assets\image-20251017214813894.png)

we can interpret them as **use k logistic regression to distinguish the most possible stuff, and use the loss of logistic regression instead of using softmax**





## Co-occurrence counts???

accomplish in ass1

big matrix: PCA?? SVD x=U\Sigma V^T

set the elent in sigma  to be zero

![image-20251017215410050](D:\WesleyFei\25Fall\cs224-self-learning\lecture2.assets\image-20251017215410050.png)

take log to frequency: ramping, Pearson relevance

interesting patterns:linear patterns

![image-20251017215702457](D:\WesleyFei\25Fall\cs224-self-learning\lecture2.assets\image-20251017215702457.png)

draw inspiration from

## Glove

insight: ratios of co-occurrence probabilities into something linear in the vector space

encode meaning components



capture them as linear meaning components in word-vector



ratio

P(x|ice)/P(x|steam)

![image-20251017220416614](D:\WesleyFei\25Fall\cs224-self-learning\lecture2.assets\image-20251017220416614.png)



start from co-occurance, turn $\dfrac{P(x|ice)}{P(x|steam)}$into a linear function



log in,

log-bilinear model: wiwj=log(p（i|j))

wx(wa-wb)=log(P(x|a)/P(x|b))



J



"linear" important 





## Evaluate???

intrinsic & extrinsic(internal or external)

intrinsic: help understand the system,some human made, simple task

extrinsic: the real problems in the real word



intrinsic:

- word-vector analogy,(king, queen, man,woman),

- use human-judge similarity to be the dataset(mean similarity, tiger,cat 7.45...)

down-stream task: named-entity recognition

Chris manning lives in Changzhou: identify references to a person/ organization/ location





## Words have lots of meanings

pike: road, fish, a sword, do a pike( olympic jumping),



cluster them to learn word vectors



linear algebraic structure of word senses



pike=a1 pike1+a2 pike2+..... 



use sparse coding to get the element(use sparse coding we can separate out the individual senses)



supervised learning: use (xi,yi),neural classifier,

![image-20251017223040500](D:\WesleyFei\25Fall\cs224-self-learning\lecture2.assets\image-20251017223040500.png)

running several logistic regressions

## In summary

- more details about word2vec
- about GLove: draw inspiration from co-occurance, and use a different loss function
- at last about sparse coding.

