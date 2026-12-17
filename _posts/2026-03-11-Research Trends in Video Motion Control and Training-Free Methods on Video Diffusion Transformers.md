---
layout: post
title: "Research Trends in Video Motion Control and Training-Free Methods on Video Diffusion Transformers"
speaker: kyobin-choo
---

<h5>
    Kyobin Choo - MICV Lab, CS, Yonsei University
</h5>

Text prompts alone cannot specify when, where, and how fast objects or the camera should move, which motivates motion-controllable video generation with spatial motion prompts such as bounding-box trajectories, point tracks, mask warping, and optical flow. This talk first reviews existing approaches in this area: fine-tuning-based methods that inject motion conditions through control branches, warped input noise, or extra tokens, as well as training-free methods for motion transfer and user-specified motion control, such as noise warping and feature-level latent optimization. It then examines why these training-free methods, developed for diffusion U-Nets, largely break down on modern video diffusion transformers (DiTs), whose temporal correspondences are encoded mainly in attention rather than in feature maps.

Building on this analysis, the talk introduces QWERTY, a training-free motion control framework built on query-warped video DiTs. QWERTY directly steers attention by warping the queries of each frame, using the clean structure of the first-frame features as a reference. To avoid disrupting the model's internal temporal encoding, Semantic-Temporal Channel Decomposition (STCD) isolates the frame-consistent semantic subspace of the queries and warps only that subspace, with spatial and temporal RoPE applied separately. The resulting query-warped prediction serves as motion guidance during sampling and can optionally drive self-guided latent optimization. QWERTY supports both object motion control through mask warping and camera control through optical flow, outperforming prior training-free methods and performing on par with or better than a fine-tuned baseline. The talk closes with practical applications and failure cases.

[PPT](https://drive.google.com/file/d/13-T21NacOrHxe7s346_ekwCkm2h9WLki/view?usp=sharing)
[CV](https://ckbling.github.io/)

<i>
    Catering Courtesy of <a href="http://corelab.or.kr/index.php">CoreLab</a>
</i>