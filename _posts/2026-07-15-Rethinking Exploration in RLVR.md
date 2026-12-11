---
layout: post
title: "Rethinking Exploration in RLVR: Why the First Token Matters"
speaker: soeun-kim
---

<h5>
    Soeun Kim - AI-ISL, AI, Yonsei University
</h5>

RLVR learns only from the reasoning trajectories sampled during training, making rollout diversity critical for effective exploration. However, existing methods mostly diversify intermediate reasoning steps or final answers, while treating the first token as an unimportant prefix.

This talk shows that the first semantic token carries little task-specific information but can strongly influence the entire subsequent trajectory. RLVR may therefore amplify weak first-token preferences and repeatedly sample a narrow set of reasoning paths. We introduce REFT, a lightweight method that generates rollouts from multiple plausible first-token candidates. Experiments with GRPO and DAPO show that this simple intervention broadens reasoning and outcome coverage, reduces uninformative rollout groups, and improves both single-sample accuracy and finite-budget solution discovery.

[PPT](https://drive.google.com/file/d/1Z2bWA75Zcu66zPUlB-g42NIZO0aOsHUq/view?usp=sharing)
[CV](https://www.linkedin.com/in/soeun-kim-9902432a1/)

<i>
    Catering Courtesy of <a href="https://sites.google.com/view/asolabysu/home">ASO Lab</a>
</i>
