## 目录

1. [一项目说明](#一项目说明)
2. [二RAG流程](#二RAG流程)
3. [三功能特性](#三功能特性)
4. [四项目结构](#四项目结构)
5. [五数据集说明](#五数据集说明)
6. [六native rag实现流程](#六native_rag实现流程)
7. [七agentic rag实现流程](#七agentic_rag实现流程)
8. [八测试问题集](#八测试问题集)

## 一、项目说明
此项目是根据github上astordu该作者的项目来搭建的，实现流程基本一致。
- [参考项目]https://github.com/astordu/rag_agent
- [作者原视频讲解链接]https://www.bilibili.com/video/BV1EfAZe8E7t/?vd_source=38bfdc0422e130e7437cc395020dbdd6

## 二、RAG流程
西游记白话文 → etl.py → split_chunk.py → native_rag.py/或者/agent_rag.py

## 三、功能特性

项目主要分为三个部分

- 文本预处理 (etl.py)
  - 文本清洗
  - 格式标准化
  - 批量处理文件

- 文本分块 (split_chunk.py) 
  - 按**语义**分块
  - 生成检索单元

- RAG 问答 (native_rag.py)
  - 基于**传统RAG**的构建方式

- RAG 问答 (agent_rag.py)
  - 基于**agentic rag**检索的问答系统
  - 智能理解西游记相关问题
  - 准确检索相关内容
  - 生成连贯答案

## 四、项目结构 

    ├── 西游记白话文/ # 原始文本数据
    ├── output/ # 处理后的文本
    ├── etl.py # 文本预处理脚本
    ├── split_chunk.py # 文本分块脚本
    ├── agent_rag.py # agentic rag
    └── native_rag.py # 传统RAG

## 五、数据集说明

本项目使用改编版《西游记》白话文作为基础数据集. 

## 六、native_rag实现流程
```
query用户问题
      ↓
将问题改写成陈述句
      ↓
   向量查询top5(vector_db)
      ↓
根据查询top5回答用户问题(LLM)
      ↓
     结束
```
## 七、agentic_rag实现流程
```
query用户问题
      ↓
将问题改写成陈述句
      ↓
   向量查询top5←←←←←←←←←←←←←←←←←←←←
      ↓                          ↑
根据查询top5回答用户问题       生成新的陈述句，不停迭代
      ↓                          ↑
查询到的top5信息是否可以回答用户问题 → 否
      ↓
      是
      ↓
根据查询结果回答用户问题 
```
## 八、测试问题集

- 1.孙悟空有两个师傅,他们分别是谁?
- 2.孙悟空的两个师傅分别是谁？两个师傅分别是什么拜的？谁先谁后？
- 3.孙悟空收降了几个妖怪,他们分别是谁?