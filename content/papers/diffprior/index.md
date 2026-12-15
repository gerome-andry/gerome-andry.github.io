---
title: "Learning Diffusion Priors from Observations by Expectation Maximization"
date: 2024-05-22
url: /papers/diffusion_prior
tags: ["diffusion models", "inverse problems", "expectation maximization"]
author: ["François Rozet", "Gérôme Andry", "François Lanusse", "Gilles Louppe"]
description: "Training diffusion models from incomplete and noisy observations only, with expectation-maximization and an improved posterior sampling scheme."
summary: "No clean data? Train a diffusion model from noisy, incomplete observations only, by alternating posterior sampling and retraining (EM)."
cover:
    image: "banner.png"
    alt: "Samples from a diffusion prior learned on corrupted CIFAR-10"
    hiddenInSingle: false
venue: "NeurIPS 2024"
arxiv: "2405.13712"
links:
  - {name: Paper, url: "https://arxiv.org/abs/2405.13712"}
  - {name: Code, url: "https://github.com/francois-rozet/diem"}
  - {name: Proceedings, url: "https://proceedings.neurips.cc/paper_files/paper/2024/hash/9f94298bac4668db4dc77ddb0a244301-Abstract-Conference.html"}
bibtex: |
  @inproceedings{rozet2024learning,
    title     = {Learning Diffusion Priors from Observations by Expectation Maximization},
    author    = {Rozet, Fran{\c{c}}ois and Andry, G{\'e}r{\^o}me and Lanusse, Fran{\c{c}}ois and Louppe, Gilles},
    booktitle = {Advances in Neural Information Processing Systems},
    volume    = {37},
    year      = {2024}
  }
showToc: false
---

## TL;DR

Diffusion models make excellent priors for inverse problems, but training one needs lots of *clean* data, which scientists rarely have. We train them from the corrupted, incomplete observations alone.

## How it works

- **Expectation-maximization.** Start from a crude prior. *E-step:* use it to sample plausible clean signals behind every observation. *M-step:* train a new diffusion model on those samples. Repeat: the prior gets sharper at each round.
- **Better posterior sampling.** The E-step is only as good as the sampler. We propose *moment matching posterior sampling* (MMPS), which also uses the covariance of the denoiser's estimate to make guidance more accurate and stable.
- **A proper diffusion model at the end.** Unlike previous approaches, the result is a standard diffusion model, usable as-is as a prior for downstream tasks.

## Abstract

Diffusion models recently proved to be remarkable priors for Bayesian inverse problems. However, training these models typically requires access to large amounts of clean data, which could prove difficult in some settings. In this work, we present a novel method based on the expectation-maximization algorithm for training diffusion models from incomplete and noisy observations only. Unlike previous works, our method leads to proper diffusion models, which is crucial for downstream tasks. As part of our method, we propose and motivate an improved posterior sampling scheme for unconditional diffusion models. We present empirical evidence supporting the effectiveness of our method.
