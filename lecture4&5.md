syntactic structure: consistency and dependency

dependency grammar and treebanks

transition-based dependency parsing

neural dependency parsing



explicit linguistic structure and how a neural net can decide it（how a NN can represent a linguistic structure



## Linguistic structue

- phrase structure,context-free structure（not main)
- dependency grammars

**phrase structure**: words, few basic types(nouns) have different classes（parts of speech)

- starting units->words combine into phrases-> phrases can combine into bigger phrases



organize words into nested constituents



noun phrases(det adj??? noun )

np(pp),pp??![image-20251018015943582](D:\WesleyFei\25Fall\cs224-self-learning\lecture4&5.assets\image-20251018015943582.png)



vp=v+pp

build grammar of English language, context free grammar



look in the large crate in the kitchen by the door

![image-20251018020200892](D:\WesleyFei\25Fall\cs224-self-learning\lecture4&5.assets\image-20251018020200892.png)



**dependency structure**: words that are main words&& modifier

looking in a crate()



![image-20251018020317810](D:\WesleyFei\25Fall\cs224-self-learning\lecture4&5.assets\image-20251018020317810.png)

find the head word&& which modify the head word



**why structure?**: because linear stream->need to work out what modify to know 

so model need to know the dependency structure to understand the language better



they are recognizing similar structure even in a transformer



knowing **which modify which is very very important**



sequence of word are ambiguous

scientists count whales from space（prepositioal phrase attachment ambiguity, know which it is modify on)

![image-20251018020938667](D:\WesleyFei\25Fall\cs224-self-learning\lecture4&5.assets\image-20251018020938667.png)

global ambiguity. local ambiguity can be resolved based on the language rule(no global ambiguity in c，python)



pp attachment ambiguity, Catalan numbers.

np np conj np（同位语的现象）

，coordination(no heart, cognitive issues)

verb phrase attachment ambiguity





dependency paths: helps us do such thing（protein-protein interaction)



human: active intepreters



dependency syntax: use arrows to construct the dependency

![image-20251018022419342](D:\WesleyFei\25Fall\cs224-self-learning\lecture4&5.assets\image-20251018022419342.png)

arrows are typed(subject,....)

![image-20251018022531891](D:\WesleyFei\25Fall\cs224-self-learning\lecture4&5.assets\image-20251018022531891.png)

form a tree,

dependency are longer

context free: very soon





CS103,hiarachy(formal language theory)



**add a fake root might be easier**



add of annotated data:

early NLP: all language have structure, we should add some rules,dependency structure rules, 

work badly, hard to cover everything（creatively use language)

build annotated data(take in and use dependency structure),build a dependency parsar. 

![image-20251018023511145](D:\WesleyFei\25Fall\cs224-self-learning\lecture4&5.assets\image-20251018023511145.png)

dependency parser works less important in today's LLM,but it is also very important



**some elements to take into consideration**

![image-20251018023932299](D:\WesleyFei\25Fall\cs224-self-learning\lecture4&5.assets\image-20251018023932299.png)

**projectivity**: no crossing dependency arcs 



dynamic programming, graph algorithm



trainsition-based parsing



greedy transition-based parsing:

buffer: words 

stack:

actions: shift: 



arc-standard transition-based parser

![image-20251018024602689](D:\WesleyFei\25Fall\cs224-self-learning\lecture4&5.assets\image-20251018024602689.png)

![image-20251018024615858](D:\WesleyFei\25Fall\cs224-self-learning\lecture4&5.assets\image-20251018024615858.png)

we can use this three actions: build any kind of parser



linear classifier:(predict the next transition), we can use the machine earning

machine learning is enough to get a good parsar



we will define some principles, and use them to predict the parse

**Evaluate**:

$acc=\dfrac{\# correctdeps}{\#deps}$





indicators feature: sparse, incomplete, expensive to compute.

95% if the time is consumed by frature computation

（putting into the feature)



**a neural dependency parser**: 

word imbedding（similar words)

distributed representation:

2 buffer && 2 stack, taking the representation of them concat them, and feed them into the networdk





**Graph dependency parser**: what am i dependent on



this is more accurate than the trainsition



neural parsing method: 



syntactic structure, constituency and  dependency parsing 



## Lecture 5

introduce rnn, the problem that we might counter when we are training the rnn models:

n-gram-> fixed window neural language model->rnn

introduce how to train/backpropagation, and the problem we might encounter()