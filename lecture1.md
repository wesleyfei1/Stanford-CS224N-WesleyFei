## Lectue1



course

human language and word meaning

word2vec



## Couese logistics

what do we hope to teach?



- foundation of the effective methods to use deep learning on NLP

  include word vectors, NN,transformers, encoder&decoder models

  pretraining,post training,efficient adaptation, model interpretation,

- understanding of human languages, something in human language

- ability to build a systems



assignment

- ass 1: easy in Jupyter Notebook
- ass 2: do some calculus, understand the basics& learn pytorch, build a feed forward
- ass 3& ass4: Google cloud
- ass 5: build a bert



## human language

human beings && neighbors: we have language, and they don't(we are the same in other perspectives)



language: allows communication

allow deeper thoughts(doing higher level)



think in language&& thought better and deeper



writing is a great cognitive tools



**language**:can speak with lots of meanings, dynamic, (human constructed)

> the common misconception is that language use has primarily to do with words and what they mean. it doesn't , it has primarily to do with people and what they mean



## history

use NN in machine translation: very important milestone

(understand stuff)



free-text question answering: next gen search



answer engine（NN)



LLM: GPT-2, exciting in NLP, generate fluent text(very good)

multi-model, foundation model（information across multiple types

generating ai: get much fancy stuff



## Meaning

a paire between sgnifirer(symbol)&&signified(idea or thing)

denotation stuff(symbols like if, while)



wordnet: containing lists of synonym && hypernyms

construct everything artificially



（can't present very tiny relashionship)

meaning loss



## Word vectors

traditional NLP: one hot vectors

(can't find similarity between vectors),query exoand



alternative thoughts: you shall know a word by the company it keeps



meaning based on the context（context around the word=> meaning of it)

learn a new representation

- a dense short vector, words similary , dot product will be big(embedding, word representation)

how to learn this(embedding in a high dimensional space)



2-dimensional space(high dimensional behaves very )

visualization skills(relative stuff are close to each other)

## How to train a word vectors?

learn one word vector from a string: don't capture meaning on context（later on)



t-sne: non-liinear better than PCA

how do we know the dimensions? depends on the data and worked out empirically



300-dimensions? 1000-2000 dimensional vectors



direction&& distance



we can bound stuff: not getting huge



each word only one embedding? an average of multiple stuff



word2vec:Mikolov 2013(simple and fast)

- large list word(corpus, body in latin),
- test: each word is represented by a vector: each position

P(wti|wt) using similarity to compute this



we want a word vector model that can predict the possibilty efficiently



![image-20251017211314692](D:\WesleyFei\25Fall\cs224-self-learning\lecture1.assets\image-20251017211314692.png)

each word type: use formula of word vectors to do this



all parameters: the word vector

![image-20251017211520529](D:\WesleyFei\25Fall\cs224-self-learning\lecture1.assets\image-20251017211520529.png)

use a softmax to get the "possibilty of word o appers here, using similarity as disipline"



softmax(Rn into  possibilty distribution)



dirivative: find the direction







## In summary

- introduce the class

- about human language introduction: multiple meanings

- word vectors: come from where and what do we need to do 

  the meaning of word vectors,and some **interesting problems**

- how to train a good word vectors(make some additions), introduction on something **after the hidden layer**

