---
layout: post
title: "LLM-Driven Compilers"
speaker: jaemin-kim
---

<h5>
    Jaemin Kim - CoreLab, EE, Yonsei University
</h5>

Compilers optimize code with rule-based, conservative analysis, so they often give up on optimizations such as vectorization when they cannot rule out a dependency. Since compilation is essentially a translation task, LLMs can understand the broader context of the code and find optimizations that compilers miss. However, LLM output has no correctness guarantee, so it must be verified, as shown in recent work such as LLM-Vectorizer (checksum testing and SMT-based verification) and Chain-of-Verification (adding runtime verification for statically unverifiable code). Finally, the talk looks beyond vectorization to opportunities such as memory layout optimization and auto-parallelism.

[PPT](https://drive.google.com/file/d/1-9sfjklyOGbOOhMHJluvvDHQDiJlF31q/view?usp=sharing)
[CV](https://jae-min-kim.github.io/)

<i>
    Catering Courtesy of <a href="http://corelab.or.kr/index.php">CoreLab</a>
</i>
