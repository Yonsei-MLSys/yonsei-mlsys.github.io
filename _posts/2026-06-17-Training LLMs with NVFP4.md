---
layout: post
title: "Training LLMs with NVFP4: Formats, Techniques, and Challenges"
speaker: yoonjun-cho
---

<h5>
    Yoonjun Cho - AI-ISL, CS, Yonsei University
</h5>

Low-precision training has emerged as a promising approach to improving the computational and memory efficiency of large language models (LLMs). This talk explores the transition from BF16 and FP8 to FP4 training, with a particular focus on NVIDIA’s NVFP4 format and its two-level block-wise scaling mechanism. We discuss the fundamental challenges of 4-bit training, including quantization errors, outliers, gradient bias, and training instability. We then introduce key techniques for addressing these challenges, such as adaptive block scaling, random Hadamard transforms, stochastic rounding, and selective mixed-precision training. Finally, we examine recent advances in large-scale NVFP4 pretraining through NVIDIA’s Nemotron models and discuss the potential of FP4 training for efficient and scalable LLM development.

[PPT](https://drive.google.com/file/d/1Ctr0na3bh-yvia02x9meh8jl4MLLTZyQ/view?usp=sharing)
[CV](https://cyoonjun.github.io/)

<i>
    Catering Courtesy of <a href="https://cslab.yonsei.ac.kr/home">S3 Lab</a>
</i>
