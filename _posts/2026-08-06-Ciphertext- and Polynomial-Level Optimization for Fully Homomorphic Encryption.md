---
layout: post
title: "Ciphertext- and Polynomial-Level Optimization for Fully Homomorphic Encryption"
speaker: seongho-kim
---

<h5>
    Seongho Kim - CoreLab, EEE, Yonsei University
</h5>

Fully homomorphic encryption (FHE) schemes such as RNS-CKKS enable privacy-preserving services through direct computation on encrypted data. While recent FHE compilers optimize FHE programs, they operate at the coarse-grained ciphertext level, where each ciphertext operation comprises a sequence of polynomial operations. At this granularity, the compilers miss polynomial-level optimization opportunities across ciphertext operations. This work presents Recifhe, a multi-level compiler that supports ciphertext-level and polynomial-level optimization. At the ciphertext level, Recifhe transforms an input program into an FHE program by inserting ciphertext management operations and applies global optimizations. At the polynomial level, Recifhe eliminates redundant polynomial computations across ciphertext operations, applying each optimization only when the benefit exceeds the overhead. Recifhe achieves a 1.30× speedup over ciphertext-level-only optimization.

[PPT](https://drive.google.com/file/d/1Zw7dheEUp9OHkQJIgArlYHwCQNAjTa0q/view?usp=sharing)
[CV](https://seongho-git.github.io/)

<i>
    Catering Courtesy of <a href="https://micv.yonsei.ac.kr/">MICV Lab</a>
</i>
