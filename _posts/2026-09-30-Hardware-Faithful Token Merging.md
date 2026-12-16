---
layout: post
title: "Hardware-Faithful Token Merging for Diffusion Transformers on Mobile Devices"
speaker: hyunkyung-han
---

<h5>
    Hyunkyung Han - MICV, AI, Yonsei University
</h5>

This talk is about hardware-aware token merging for efficient deployment of Diffusion Transformers (DiTs) on mobile devices. Although existing token reduction methods effectively reduce theoretical computational costs (FLOPs), their reliance on irregular operations, such as similarity-based matching, sorting, and index-based token rearrangement, often limits actual inference speedup on mobile hardware.

To address this challenge, we introduce HaFa (Hardware-Faithful Token Merging), an amortized learning-based framework that replaces runtime token selection with a lightweight, learnable assignment predictor. By formulating token merging and unmerging as fixed-shape dense matrix operations and learning a compression schedule that accounts for block-wise sensitivity, HaFa achieves practical acceleration while preserving image generation quality.

Experimental results across three DiT architectures and two mobile platforms demonstrate the effectiveness of the proposed approach. We also explore its extension to image-to-image generation tasks. This talk highlights the importance of considering hardware execution characteristics beyond theoretical FLOPs reduction when designing efficient on-device generative AI models.

<i>The slides are not publicly available. Please contact Hyunkyung Han directly to request them.</i>

[CV](https://hyunkyunghan.github.io/)

<i>
    Catering Courtesy of <a href="https://www.ciplab.kr/">CIP Lab</a>
</i>
