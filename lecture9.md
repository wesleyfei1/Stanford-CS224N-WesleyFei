# Lecture9:  pre-training

plan:

- note on subword modelling
- motivate model-pretraining from word embedding
- pretraining in three ways: decoders, encoders,



## subword models:

taaaaaaaaaasty->UNK???

laern: UNK???(fixed vocab )



all novel words seen to be new-> single UNK

- many language: many words have lots of variations, but lots part of them are common, and we don't need to make up a new word to represent it.



sub-word:  each word is split into a sequence of known subwords

**byte-pair encoding**:

- start with a vocabulary using only characters:
- find the most common characters, and "a"+"b"=>"ab"



so we can do something like taa## aaaa##sty

- in practical, we will do less pre-processing (like human's )

people will tends to split them into larger subwords( less tokens)

[word-preprocess](https://medium.com/%40atharv6f_47401/wordpiece-tokenization-a-bpe-variant-73cc48865cbf)



## Motivating

you should know a word by the company by it keeps

- pretrained word embeddings

 all modern NLP parameters are initialized via pretraining: hide parts of the input from the model, and train model to reconstruct those parts;



pre training params: **turns out to be near the final results**



- representations of language;
- param initializations for strong NLP
- probability distributions we can sample from



- **by reconstructing the input**:

step1: pretrain(learn a lot of knowledge)

step2: finetune: not many labels, adapt to the task

> common tricks
>
> # 简短确认
>
> 微调就是基于预训练模型的**初始化**，然后 **固定（freeze）** 一部分参数/模块，**只训练** 其余未冻结的参数或新加的模块（head、adapters、LoRA、soft-prompt 等）。不同策略在性能、成本、风险（如灾难性遗忘）上有不同权衡。
>
> # 常见的“冻结/解冻”策略（快速列举）
>
> - **Head-only（只训练输出层）**：最省资源，适合小数据与快速试验。
> - **Last-N layers（只微调后几层）**：比 head 更灵活，能调整高级表示。
> - **Full fine-tune（全量微调）**：最高性能上限，但成本/风险最大。
> - **Adapters / LoRA（注入小模块或低秩矩阵）**：主体权重冻结，只训练少量参数，参数高效且易于为不同任务保存多个适配器。
> - **Prefix / Prompt tuning（软提示）**：不改主权重，仅训练输入端的连续向量或模板，适合资源受限的场景。
> - **Instruction tuning + RLHF**：在对话/指令场景常见，通常还包括额外的奖励模型与策略优化步骤。
>
> # 实务注意点（训练技巧）
>
> - **学习率差异**：若同时训练预训练权重与新模块，通常给新模块更大学习率，给预训练权重用很小的 lr（或冻结它们）。
> - **正则与防忘**：使用低 lr、权重衰减、早停，或对原分布施加 KL 惩罚（减少偏离）来降低灾难性遗忘。
> - **数据量影响选择**：数据少 → 偏向 head/adapter/LoRA/prompt；数据多 → 可以考虑更大范围微调。
> - **保存策略**：用 adapter/LoRA 可把不同任务的参数单独保存，不会覆盖底座模型；全量微调则要保存完整 checkpoint。
> - **Tokenizer/Embedding**：通常不改 tokenizer；若加新特殊 token，需要扩展 embedding（init 可用平均或随机小值）。
> - **评估与验证**：在微调过程中用独立验证集监控性能与过拟合，并保存最佳 checkpoint。
> - **计算/内存**：参数高效方法（LoRA、adapters、冻结大部分层）能大幅降低显存与训练时间。



**Why fine-tuning??**

not many labels: adapt to the task(get a lot of text)

lots of text: learn general things



encodr: bidirectional context

decoder: language model

**encoder pretraining**:

![image-20251019214708225](D:\WesleyFei\25Fall\cs224-self-learning\lecture9.assets\image-20251019214708225.png)

for example: to predicting "masked" words class, we only need to add a masked layer in the encoder



**Bert**(create a new way to train model)

- predict a random 15% of wor tokens
  - replace input with "mask"80%
  - replace input with random token 10%
  - leave the word unchanged and still predict it

we are trying to come up with some hard questions, and the model will be improved by studying these problems

segement:0000000011111111to represent different sentences（**longer the input and make it clear for the roles each word is playing**）



they might think that some predictions of a word is not a nessasry task.**just train how to fill the mixed words and  fine-tune it????!!!!!!!!!!!:open_mouth:**



Bert large: 340million params;

Trained on : books corpus: 800 million words

64 TPU for 4 days

finetuing is practical and common on a single GPU





Span Bert: mask long sequence: to learn long relations

**Roberta**:this is helpful,  tell out that training on a whole test is not useful



ful finetuning: adapt all params

prefix-tuning: add some pre-params in each layer( Q,K,V) and train our dataset ont them

![image-20251019221859011](D:\WesleyFei\25Fall\cs224-self-learning\lecture9.assets\image-20251019221859011.png)

**prompt tuning**: add some prompt at the begining: add some learnable params in the input and add them 

**Lora**: 

![image-20251019222027472](D:\WesleyFei\25Fall\cs224-self-learning\lecture9.assets\image-20251019222027472.png)

very useful techniques: learning fewer parameters



span corruption: **T5**span masking



mask out something and try to decode them





open-domain questions



**decoder model**

GPT 1: 117 million, 768 hidden states, trained on BooksCorpus



**task**:start sentence1, pause, sentence 2 extract

determine whether sentence 1 is next to sentence 2(fine tuning on gpt)



gpt2: 1.5B prompt: can generate long text

9 billion generating text

 

gpt3: 175 billion params,300 billions



in-context learning

![image-20251019223316824](D:\WesleyFei\25Fall\cs224-self-learning\lecture9.assets\image-20251019223316824.png)

tasks like this

new abilities to  perform something like learning new stuff

**howerver Chinchilla 70b on 1.4T tokens**: perform better on the others

（compute& training tokens)

chain of thoughts

- tasks: put in a the chains of thought , and the result turns out to be very good!!!

**pretraining**

pretrining teach the models lots and lots and lots of things!!!!!!!**programming tasks**



Don't stop pretraininig







> suddenly, I have an interesting ideas:**as to those questions that have lots of outputs, like Who is Harden, we can tell out multiple choices, can we come up with a model+model, so that we can determine whether it is true??
>
> use a model as a determine stuff to save our load to data process&&other stuff