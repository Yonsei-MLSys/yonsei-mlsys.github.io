---
layout: post
title: "Memory Walls in the Agentic LLM Era: Reducing Memory Demand and Redesigning Memory Supply"
speaker: hyeonsu-shin
---

<h5>
    Hyeonsu Shin - ASO Lab, CS, Yonsei University
</h5>

This presentation examines the memory walls emerging in agentic and reasoning LLM inference, where long contexts and extended generation increase off-chip data traffic and KV-cache capacity requirements. It first explains how low-batch decode shifts the primary bottleneck from peak FLOPS to memory bandwidth and capacity, while its small matrix dimension also leads to poor utilization of conventional square systolic arrays. The presentation then reviews two complementary approaches. PLENA improves compute utilization with a flattened systolic array, reduces the bandwidth and capacity demands of weights, activations, and the KV cache through asymmetric MX quantization, and limits intermediate data movement through native fused FlashAttention support. RPU takes a different approach by redesigning the memory supply and system fabric with capacity-optimized HBM, bandwidth-first chiplets, and chained distributed VMM execution that overlaps memory access, computation, and communication. Together, these works demonstrate that efficient agentic LLM inference requires both reducing the amount of data moved per token and increasing sustainable memory bandwidth. The presentation ultimately highlights the importance of full-stack co-design across precision, compute dataflow, memory organization, and interconnect.

[PPT](https://drive.google.com/file/d/1QJTc7fBpLrzXH8mRDMDfQsmEllM8CMrN/view?usp=sharing)
[CV](https://www.linkedin.com/in/%ED%98%84%EC%88%98-%EC%8B%A0-871620356/)

<i>
    Catering Courtesy of <a href="http://corelab.or.kr/index.php">CoreLab</a>
</i>
