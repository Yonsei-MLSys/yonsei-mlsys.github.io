---
layout: post
title: "Motion Transfer in Video Generation"
speaker: sunyoung-jung
---

<h5>
    Sunyoung Jung - MICV, AI, Yonsei University
</h5>

Text- and image-conditioned video generation models struggle to produce dynamic motions or to precisely control a motion's trajectory, which motivates motion transfer: generating a new video that follows the motion of a reference video while adhering to a target prompt. This talk presents HALO, a head-aware framework for controllable motion transfer in video diffusion transformers (DiTs). An analysis of cross-frame attention reveals that certain attention heads specialize in motion, producing displacement maps that closely align with optical flow, while low-entropy heads encode coherent spatial structure. Building on these findings, HALO guides generation with semantic-aware displacement from motion-specific heads and selectively injects features from structure-specialized heads. This training-free approach achieves high motion fidelity while preserving spatial structure and target semantics across diverse scenarios and multiple DiT-based models.

[PPT](https://drive.google.com/file/d/1AKFwkRcVZsqM3Yocp8qIUR32jF2qhfAt/view?usp=sharing)
[CV](https://sunyj-hxppy.github.io/)

<i>
    Catering Courtesy of <a href="https://www.ciplab.kr/">CIP Lab</a>
</i>
