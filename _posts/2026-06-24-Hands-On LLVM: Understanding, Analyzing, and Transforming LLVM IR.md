---
layout: post
title: "Hands-On LLVM: Understanding, Analyzing, and Transforming LLVM IR"
speaker: heelim-choi
---
<h5>
    Heelim Choi - Core Lab, EE, Yonsei University
</h5>

This tutorial gives a working command of LLVM IR—the target- and source-independent representation at the core of the LLVM compiler infrastructure—through several practices built on LLVM framework. It proceeds in three stages. The first establishes IR fundamentals: the clang/opt/llc compilation pipeline, IR structure, the SSA form and PHI nodes, the type system, and control-flow graphs. The second covers IR analysis through the LLVM pass framework, covering Module and Function passes under the new pass manager, traversal of the IR class hierarchy with iterators, instruction discrimination, inter-pass dependencies, and loop analysis. The third covers IR transformation: constructing instructions, functions, basic blocks, and constants with IRBuilder, rewriting control flow, and instrumenting code with runtime function calls.

**Takeaway:** LLVM IR is not just compiler output to read—it's a programmable data structure you can analyze and rewrite, and the pass framework is how you do it.

[PPT](https://drive.google.com/file/d/1trpaR5DOgo81_9Cemgn9T5cdFvg0MdH1/view?usp=sharing)
[CV](https://sites.google.com/yonsei.ac.kr/heelim/profile)

<i>
    Catering Courtesy of <a href="http://corelab.or.kr/index.php">CoreLab</a>
</i>
