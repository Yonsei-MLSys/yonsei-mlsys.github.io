---
layout: post
title: "Bridging CPU and GPU I/O with a Device-Resident File System (HotStorage ’26)"
speaker: minjun-kim
---

<h5>
    Minjun Kim - S3 Lab, CS, Yonsei University
</h5>

DevMeta proposes a device-resident file system that stores authoritative file metadata on an SSD or DPU. This design aims to eliminate frequent CPU–GPU metadata synchronization by making both processors stateless clients. To handle GPU-scale concurrency, DevMeta caches selected read-only metadata in GPU memory and coalesces small I/O requests. The paper also discusses open challenges, including limited device resources, crash consistency, and deployment.

[PPT](https://drive.google.com/file/d/129AVOwRdOR4qA4UvUlsEzQQoJQS71QWo/view?usp=sharing)
[CV](https://minjun1204.github.io/)

<i>
    Catering Courtesy of <a href="https://www.ciplab.kr/">CIP Lab</a>
</i>
