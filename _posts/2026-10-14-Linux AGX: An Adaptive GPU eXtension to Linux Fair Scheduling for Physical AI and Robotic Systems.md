---
layout: post
title: "Linux AGX: An Adaptive GPU eXtension to Linux Fair Scheduling for Physical AI and Robotic Systems"
speaker: seungwon-ha
---

<h5>
    Seungwon Ha - S3 Lab, AI, Yonsei University
</h5>

In SoC-based robotic pipelines, each GPU kernel often has to wait for a short CPU “feeder” task that prepares it. Linux’s default EEVDF scheduler cannot tell these feeders apart from other short tasks such as timers and logging, so it fragments their execution, which delays GPU kernel launches and leaves the GPU idle. Linux AGX addresses this by periodically profiling each task’s GPU share, CPU-to-GPU transition rate, and dependency criticality to adjust its EEVDF weight. It also adds a gating boost that briefly raises a feeder’s weight only while GPU work is pending, and the authors show analytically that this preserves fairness and keeps launch delay bounded. On an RTX 3060 desktop and Jetson Orin boards, AGX shortens makespan by 6.0–20.0% and raises GPU utilization by 7.6–22.1% compared with EEVDF. On a physical TurtleBot, the navigation mission completes 14.3% faster, and the overhead stays under 2% of one CPU core.

[PPT](https://drive.google.com/file/d/1vY6w_C2E0_qIGwmR7G5KW93U9EooZ5Io/view?usp=sharing)

<i>
    Catering Courtesy of <a href="https://sites.google.com/view/asolabysu/home">ASO Lab</a>
</i>
