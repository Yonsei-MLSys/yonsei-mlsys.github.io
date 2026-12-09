---
layout: post
title: "EfficientVGen: Memory-Efficient and Bit-Exact Video Generation on Consumer GPUs via Activation Streaming"
speaker: seungwon-ha
---

<h5>
    Seungwon Ha - S3 Lab, AI, Yonsei University
</h5>

DiT-based video generation models require a large amount of GPU memory. Besides the weights, their activations grow with the resolution and length of the video and can exceed the weights. Quantization fits these models into limited GPU memory but changes the output and leaves the activations on the GPU. Most existing streaming methods preserve the output by copying only the weights from host memory to the GPU concurrently with computation, but once the weights are streamed, the activations set the peak GPU memory of long and high-resolution videos. We present EfficientVGen, an inference framework that offloads the activations as well as the weights to host memory, streams them back and uses offline profiling to schedule every transfer concurrently with computation. On an RTX 5090, it uses 65.7–70.5% less peak GPU memory than the next lowest output-preserving method with at most 0.8% more latency. For a 513-frame video and a 1088×1920 video, it needs about half the GPU memory of Diffusers, whereas SGLang and Xema run out of memory. On a 16 GiB RTX 4080 SUPER, EfficientVGen runs Wan 2.2 5B in 8.25 GiB of GPU memory.

[PPT](https://drive.google.com/file/d/1KjXasqjp_5JEpYEDKwKRd0rfmI1qN7QR/view?usp=sharing)

<i>
    Catering Courtesy of <a href="https://albert-no.github.io/">AI-ISL</a>
</i>
