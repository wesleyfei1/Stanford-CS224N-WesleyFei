# Lecture11: evaluation

reasons for measuring performance

text classification/close-ended, text generation/open ended

current evaluations of LLMs, issues and challenges



standard benchmarks



train: super fast, super cheap, differentiable, no shortcut

develop: we don't need to differentiable

deploy: trustworthy, task-specific and absolute

metric:指标

we want the benchmarking to be reproducable

(standardized, reproducible, easy to word, braod, fast)

we need to be(cheap, crude metrics（not so fine is ok)



benchmark should't be  too complicated

but baseline shouldn't be too easy



MMLU(most standard benchmark)(in 10 years, the result is progressing)

**close-ended evaluations**: classification IMDB datasets



limited number of potential answers, often one or few correct answers.(automatic evaluation as in ML)

- sentiment analysis： emotion analysis(SST,IMDB,...)stanford
- entailment:  if one sentence entail with others(SNLI)(stanford)
- name-entity: recognition: 
- part-of-speech
- coreference resolution:which pronoun refers to which pronoun
- question answering: question and answer based on the text we give

superGLUE(a large testset):attempt to measure general abilities（ the emphasize is transfering, because the model has already had a good grasp on learning the language)

(readtexts, entailment, cause and effect, QA+reasoning, meaning of words, coreference)

**open ended evaluations**:[chris piech's lecture](https://github.com/cgpotts/cs224u/blob/main/evaluation_metrics.ipynb)



depend on different type

aggregate:总计

**where do the labels come from**

**are they corelate with each other**(spurious corelation)

**spurious correlation**: hypothesis && premise

guruangan, 2019

**the result shows:**

if we only based on the hypothesis, we can also work very well(write something with a negation) and we don't need the promise



### open-ended evaluation

can't use standard metrics

we have different degree of (right&& wrong)

- summerization(cnn-dm/gaigaword)
- translation(WMT)
- instruction-following: chat-box , ask them about any types of instructions（very very difficult to evaluate)

common evaluation mathods:

(1)content overlap metrics: very like BLEU in traditional machine translation progress

(2) model-based metrics(train a model to do the evaluation)

(3)human evaluations(RLHF)

#### content overlap metrics

key: use different disipline to compare the similarity between generated&& gold-standard text

some disipline:BLEU(precision),ROUGE(recall)



translation: we use BLEU penalty we want to be same



why  not ideal: don't take into semantic relatedness

![image-20251022153402412](D:\WesleyFei\25Fall\cs224-self-learning\lecture11.assets\image-20251022153402412.png)





we can use learned representations of words??=>**model-based metrics to capture something more**

embeddings pretrained, and distance are fixed

**word distance functions**

**add some llm to get the word embeddings**

take a bert model, and get some embeddings out, and do some comparison.[BERTScore](https://arxiv.org/abs/1904.09675)(still used currently)

word matching

**Model-based metrices**

BLEURT(BLEU&&BLET)

**they fine tune the pretrained model to do the evaluation**

real-pretraining, and continuous-ptretraining



metric itself is not great&&**the anser are usually not great**

![image-20251023144933601](D:\WesleyFei\25Fall\cs224-self-learning\lecture11.assets\image-20251023144933601.png)



can we directly abandon human-written reference??



## Reference free evaluation

AlpacaEval, MT-Bench



human evaluation:(gold standard)

- ask human to evaluate the quality of generated text
- on different dimension:fluency, consistency, commonsense, formality???
- **Don't compare human scores across differently conducted studies**

problem

- slow,expensive,inter-annotator disagreement,disagreement across time
- discriptions of the tasks, how to show it,metric, choose **what kind of annotators**, and we need to monitor them

we have to achieve some statistics data

- no prihibitive

metric&& labels come from



### reference-free eval: chatbots

side by side ratings:

have people play a side-to-side voting: get whether they are 

Elo ratings: as a tournament, Elos scores

- typing random questions may not be representative
- cost: huge community effort, new models take lots of time to benchmark,only notable models get benchmark

### ask a large language model to do these stuff

![image-20251023150553959](D:\WesleyFei\25Fall\cs224-self-learning\lecture11.assets\image-20251023150553959.png)

**higher agreement** && 100 cheaper && 100 cheaper

![image-20251023150659501](D:\WesleyFei\25Fall\cs224-self-learning\lecture11.assets\image-20251023150659501.png)



model&& human>human&human(high variance)



RLHF(RLAIF)

**spurious corelation**: 

length, position, self-bias



**AlpacaEval**: internal benchmark for developing alpaca

- use gpt to give the probability
-  reweighting based on the length of the outputs

**AlpacaEval length controlled**: 

originally , when we changed the prompt, the ranking will vary greatly which is bad

**Self-bias**: annotatios is biased to its outputs, but not by too much



## current evaluation

perplexity( training loss), averaging anything, and arena-like(comparison between models)

fine-tune: area-like&&everything， fine-tuned model

HELM&&Huggingface open LLM leaderboard

GSM8K(grade)

MMLU(math,history)

- **MMLU**, a multiple choice questions on 57 tasks

- coding ability: coding well-> reasoning well



F1 score,(exact matching) to do  answering 

## Perplexity

extrimely corelated with

Agents: called api

sandbox environments



LMArena: just this website, vote for the better model

**we need to write sandbox for all applications that we hope the LLM can use**



**perplexity**:whether the model is confident about itself

perplexity lower: the model is more confident about itself

![image-20251023152839502](D:\WesleyFei\25Fall\cs224-self-learning\lecture11.assets\image-20251023152839502.png)

perplexity  better, better performance other tasks

but tokenizer is also important(size of vocabulary changes, 1word&&10000000word)



arena-model, elo result

## some issues and challenges with evaluation

se [website](https://www.ruder.io/nlp-benchmarking/)

![image-20251023153353734](D:\WesleyFei\25Fall\cs224-self-learning\lecture11.assets\image-20251023153353734.png)



GPT-4 pre-2021 10, 0 post-21

quicker and quicker, (overfitting)



GSM1K

- private dataset, dynamic
- look at whether it is trained: if model is very very sure: definitely
- looking at the order of test set,

if  we swap the order of the choices, and the accuracy varied greatly, it is definitely pretrained

- multi-lingual benchmarking: not motivation
- other stuff: computational efficiency, baises....

MLPerf, I want to achieve that performance in the ??? time

- discrimeval:



no  motivation for lots of metrices

![image-20251023154454560](D:\WesleyFei\25Fall\cs224-self-learning\lecture11.assets\image-20251023154454560.png)



👋🏻 USTC SGY大二ai学生，项目经历较薄弱，但理论相对扎实
🎨 熟悉基本的python,ai框架，linux等操作，想法比较多，可以为项目做出力所能及的贡献
🧑🏻‍🚀 intj,比较内向，但待人真诚，欢迎大家和我交流