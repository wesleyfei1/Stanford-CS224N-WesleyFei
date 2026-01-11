language model  at scale can be effective to downstream tasks



GPT2: same archichitecture but bigger

and in GPT 2, examples of zero-shot learning emerges

 beats sota on language modeling benchmarks on **zero-shot learning test set**



GPT3:175Bin size, and 600GB training sets

**emerge the ability of few-shot learning**

![image-20251022095539413](C:\Users\wesle\AppData\Roaming\Typora\typora-user-images\image-20251022095539413.png)

this is the difference between fine-tuning and prompting



when evaluation, we will not use the problem directly, too boost the model's ability, we will use some more interesting prompt

**Chain-of-thought prompting**is very important

[llm zero-shot reasoners](https://arxiv.org/abs/2205.11916)

[prompt evaluation](https://arxiv.org/abs/2211.01910)

prompt的不一致性会导致模型输出的[不一致](https://arxiv.org/abs/2407.02996)

即使时随机的方法也比没有仍[和的prompt好](https://arxiv.org/pdf/2202.12837)

new dark art of prompt engineering

**downside of prompt-based learning**

- indfficiency: the prompt needs to be brocessed every time to give out a prediction
- poor performance: prompting generally performs [worse than fine-tuning](https://arxiv.org/abs/2005.14165)
- sensitvity to **prompt** and **the order of the examples**



Parameter efficiewnt fine-tuning: **update only a small subset of the whole model parameters**

we need to train our AI modell efficiently



however, there is a trend of emphasizing more on accuracy over efficiency

ai development becomes concentrated in well-funded organizations

[modular deep learning](https://www.modulardeeplearning.com/)单纯的刷到了这个 东西，想要

this tutorial is a blog about PEFT

- sparse subnetworks: common networks have too many parameters
  - use pruning(剪枝) to reduce the num of parameters
  - pruning: select to keeps/removes each connection in the model
  - [weight magnitude](https://arxiv.org/abs/1607.04381)

![image-20251022105704303](C:\Users\wesle\AppData\Roaming\Typora\typora-user-images\image-20251022105704303.png)



$\theta'=\theta b+\phi$

- lottery ticket hypothesis: winning tickets  pypothesis, we can get a subnetworks after pruning that have equal performance compared to the original network
- Bert,RL,NLP has found similar structure

pruning doesn't consider how weights change during fine-tuning.

we might accidentally delete those important for the fine-tuning tasks

**to each fine-tuning tasks**:

- magnitude pruning(幅度剪枝）：look at the those weights with the biggest norm
- movement pruning（[运动剪枝](https://arxiv.org/abs/2005.07683）) delete those changed very little during the fine-tuning process



**Lora**

![image-20251022111226496](C:\Users\wesle\AppData\Roaming\Typora\typora-user-images\image-20251022111226496.png)

this is the example

**to-do: some papers about lora's performance**

- lora's r

  adapt both Wq and Wv is very helpful

- lora is competitively with a small r

**[QLora](https://arxiv.org/abs/2305.14314)**：使用4-bit量化技术将transformer的权重压缩到4-bit精度，而使用分页优化器将部分参数存储在cpu中，take them in when needed



**[prefix-tuning](https://arxiv.org/abs/2101.00190)**

![image-20251022144517275](C:\Users\wesle\AppData\Roaming\Typora\typora-user-images\image-20251022144517275.png)

however, prompt tuning only works well at scale



**techniques called adapter**: add some layer of LR  that learn about the specific tasks while freeze other stuff

![image-20251022145301159](C:\Users\wesle\AppData\Roaming\Typora\typora-user-images\image-20251022145301159.png)

common adapter[adapter](https://arxiv.org/pdf/1902.00751)6269 cited



it turned out to perform as well as out fine-tune layers



there are also other variants of efficient adaptation



- prompting
- PEFT:pruning,LORA,prompt tuning, adapters and the sum up of them



the above are the main model-tuning methods.











非线性的等式约束一般而言时凸的

对于凸集分离定理时凸集最为本质的特征





[brickgpt](https://arxiv.org/abs/2505.05469) 2025 best article award