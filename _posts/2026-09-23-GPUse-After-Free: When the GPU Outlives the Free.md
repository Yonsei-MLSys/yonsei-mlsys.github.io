---
layout: post
title: "GPUse-After-Free: When the GPU Outlives the Free"
speaker: jisoo-jang
---

<h5>
    Jisoo Jang - SSLab, CS, Yonsei University
</h5>

This talk examines how memory-lifetime bugs in GPU drivers escalate from a stale reference to root, motivated by a simple observation: when the driver frees memory, the GPU does not necessarily forget it. Starting from the classical definition of use-after-free—free, reuse, use—we show that on a GPU the dangling reference is no longer a CPU pointer but a physical address retained in GPU page tables, BAR mappings, and per-file mapping state, beyond Linux's page-lifetime protections. We present three such bugs in NVIDIA's driver, all reachable without root, and Frame-Role Steering, which lands a live GPU page table under a stale mapping. Building on this primitive, the talk shows how an IOMMU-confined GPU still reaches root through an object the IOMMU permits by design: the GSP message queue, whose trusted CPU consumer has an out-of-bounds bug first reported by GPUBreach. Drawing on the speaker's end-to-end exploit on a commodity NVIDIA GPU, it argues that the durable principle—*every authority over a frame must end before the frame is reused*—is what makes reuse safe.

<i>The slides are not publicly available as they contain details of vulnerabilities that have not yet been patched. Please contact Jisoo Jang directly to request them.</i>

[CV](https://drive.google.com/file/d/1gMNOP07TjItw8JkDuo29L8lV91P5gC2i/view?usp=sharing)

<i>
    Catering Courtesy of <a href="https://cslab.yonsei.ac.kr/home">S3 Lab</a>
</i>
