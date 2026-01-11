# lecture10: post training

larger and larger model

trained on more and more data(22 1.4 trillion)



24 15 trillion tokens

pretraining learned what???

knowledge, syntax, coreference in sentence,...

simple loss function

 

language models may do rudimentary modeling of agents, beliefs and actions



how human works.



we can also learn math...



learn to write code, multi-task assistants

![image-20251020153412044](D:\WesleyFei\25Fall\cs224-self-learning\lecture10.assets\image-20251020153412044.png)

## zero-shot & few shot  learning

GPT->GPT2



zero-shot learning: basically no examples

GPT-3:**emergent zero-shot learning**

the ability to do many tasks with no examples and no gradient updates

- specifying the right sequence prediction problem
- comparing probabilities of sequence



**zero-shot learning**: is commonly used in the testing part, and can be used to score the model



**few-shot learning**:(all into it)

no gradient updates, Q1, Query

Q1 attention into Query



translation&& conclusion is very good

![image-20251020155131375](D:\WesleyFei\25Fall\cs224-self-learning\lecture10.assets\image-20251020155131375.png)

just giving some examples, and we GPT3 will have the ability to perform better than BERT++

## chain-thought prompting

show examples of the reasons of the task



parameters in billions increase-> chain of thoughts ability will also increased

GSM8K,MATH-CoT are some high-quality datasets

## zero-shot chain of thought prompting

answer+**let's think step by step**

(greatly improve!!!!)



![image-20251020160124193](D:\WesleyFei\25Fall\cs224-self-learning\lecture10.assets\image-20251020160124193.png)

how to induce the model!!!!!

![image-20251020160508012](D:\WesleyFei\25Fall\cs224-self-learning\lecture10.assets\image-20251020160508012.png)

LM-Designed: recursive improved the idea

## **instruction finetuning**

how can we make the models to respond to use intent(instead of predicting)

finetune: on many tasks, adapt to the tasks

- collect examples of (instruction, output) pairs across multiple tasks and finetune an LM

at last evaluate on unseen tasks

super-naturalinstructions datasets: 1.6K tasks, 3M examples

## evaluate the datasets???

MMLU: broad range of knowledge.

(90%, human-level)

a lot of models: something are leaked into the test set

how to evaluate the model?????!!!!?????



we should train on more data



use a large model to generate some data and train it on some small models.

(human/ gpt generating data)



less is better: alignment data scaling can boost model performance





> alignment: 对齐，know how to follow human being's rules



code might be very valuable

code really useful: upweight this data

**creative tasks???**:hulluciations??(幻觉)

**limitations**: expensive to collect ground-truth data

- open-ended creative generation????
- language modeling all token mistabkes equally, but some errors are worse than others

LM objective && objective of "satisfy human preferences"

**optimize for human preference directly**(final step of gpt)



RLHF: sampling from the model base, and optimizing potentially a non-differentiable objective



instruct gpt

- how can we get a reward model: that human like what kind of results???

(1) human loop: one person labels millions???

model preferences as a seperate NLP problem!!!

[tamer about humen preferences alignment](https://users.cs.utah.edu/~dsbrown/readings/tamer.pdf)

(2)typically , we start with R from a pretrained language model

R(x,y),train a RM(x,y) to predict human reward **from an annotated dataset**

human judgments are noisy and miscalibrated(not nice for training model, label varies)

- instead of asking ratings, ask for pairwiase comparisons

give a ranking:

Bradley Terry(model how humans make decisions)

![image-20251020193004093](D:\WesleyFei\25Fall\cs224-self-learning\lecture10.assets\image-20251020193004093.png)

y1,y2(wining c)



RLHF:

- we have a pretrained LM
- a reward model fine-tuned from our human-beings datasets
- we want to optimized $p_\theta^{RL}(y|x)$,and optimize E of Reward based on the p

error will be magnificated

reward model is learned from (hack)

- learned rewards are imperfect, this quantity can be imperfectly optimized

- add a penalty for drifting too far from the initialization（this is relatively good)

  ![image-20251020194436187](D:\WesleyFei\25Fall\cs224-self-learning\lecture10.assets\image-20251020194436187.png)

(add penalty on this is much more important)



RLHF is very complex???!!!!!(sensitive to Parameters)

**Directive Preference Optimization**:

all the math are targeted to get a simple algorithm

- what if there is a way to write R(x,y) using p(y|x)

![image-20251020195311808](D:\WesleyFei\25Fall\cs224-self-learning\lecture10.assets\image-20251020195311808.png)

Boltzmann distribution,

![image-20251020195940080](D:\WesleyFei\25Fall\cs224-self-learning\lecture10.assets\image-20251020195940080.png)

Z(x) is normalization

![image-20251020200108334](D:\WesleyFei\25Fall\cs224-self-learning\lecture10.assets\image-20251020200108334.png)

![image-20251020200354949](D:\WesleyFei\25Fall\cs224-self-learning\lecture10.assets\image-20251020200354949.png)

(take my LM, it can represent some kind of reward model)

![image-20251020200730674](D:\WesleyFei\25Fall\cs224-self-learning\lecture10.assets\image-20251020200730674.png)

connects the preference data and language param directly!!!!!

#### instructGPT: 30k tasks,



instruct GPT->chargpt: optimizing language models for dialogue(careful with dalogue)

same pipeline





Open-source: all open-source  dpo

(limitation of rl: human preferences are unreliable(reward hacking)

might neglect the truth,

try to cutting down the answer)



use dpo (near gpt4)

- significiantly more detailed





from pre-trained models, and they can go more from that