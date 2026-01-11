as to this assignment:

a.:play_char.ipynb

tell us how to build up a dataset(x,y supervised learning)

and how to use the stuff in GPT model  and train it

how to predict something



b.:how to feed in some text and feed out something

the data that looks like after being processed



c.finetune stages, evaluation code

python src/run.py finetune vanilla wiki.txt 

--writing_params_path vanilla.model.params 

--finetune_corpus_path birth_places_train.tsv

![image-20251105155939940](D:\WesleyFei\25Fall\cs224-self-learning\lab4.assets\image-20251105155939940.png)

we have to solve the dataset problem

GPT rep provide the frame to define**model's parameters**, and we can define a model by transfer them into a true model



however, the dataset is very important, pay **great attention to dataset.py** and we can find the how to use everything



**how to use google colab**

```shell
%load_ext tensorboard
%tensorboard --logdir expt/
```

and

```
!python src/run.py finetune vanilla wiki.txt --writing_params_path vanilla.model.params --finetune_corpus_path birth_places_train.tsv
```

run them one by one



we find out that if we don't have any pretrain, it is even worse than "London baseline"



because the task is very difficult, while the model don't have too much data



why does the baseline of London is better

![image-20251105161958833](D:\WesleyFei\25Fall\cs224-self-learning\lab4.assets\image-20251105161958833.png)

which means that we predict the right stuff, and we learn the stuff**happened most frequently**,





# e

as to this part of the assignment, just follow the instructions

- use which kind of method











my improvement:

improve the hyperparams from uniform to Gaussian



we rent something on autodl

on autodl,

- upload a package , we need to install

```shell
apt-get update && apt-get install -y unzip # install unzip

# 更新包管理器（如果还没做）
apt-get update

# 安装 unrar
apt-get install -y unrar

#unzip usage
unzip student.zip -d ./student

scp -r /path/to/your/folder username@your-server-ip:/path/to/destination
```

linux operation system, with no special stuff.

we can use our stuff stored on cloud/install everything, include pytorch and other stuff.



5090 train everything about 3times faster than T4

- dataset has a lot to do with the performance, the distribution of different **total length,  masked length** is very important
- use rope can significantly improve the performance

![image-20251107005739922](D:\WesleyFei\25Fall\cs224-self-learning\lab4.assets\image-20251107005739922.png)

![image-20251107005803387](D:\WesleyFei\25Fall\cs224-self-learning\lab4.assets\image-20251107005803387.png)
