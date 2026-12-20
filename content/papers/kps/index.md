---
title: "Kalman Posterior Sampling with Diffusion Priors and Simulation-Based Likelihoods"
date: 2026-12-04
tags: ["diffusion models", "inverse problems", "simulation-based inference"]
author: ["Gérôme Andry", "Thomas Savary", "François Rozet", "Gilles Louppe"]
venue: "ICLR 2027"
arxiv: "2612.07328"
description: "Kalman Posterior Sampling (KPS): posterior sampling with diffusion priors when the likelihood is a black-box stochastic simulator."
summary: "Diffusion posterior samplers need a likelihood and its gradients; scientific simulators rarely provide either. KPS combines the diffusion prior and the simulator in a Kalman update, using simulations alone."
cover:
  image: "banner.png"
  thumb: "thumb.png"      # crop for the publications list
  alt: "Reference fluid state, its coarse noisy observation, and posterior samples from KPS-Gradient and KPS-Hybrid"
  caption: "A reference state, its block-averaged noisy observation, and one posterior sample from each KPS variant (latent fluid dynamics)."
  hiddenInSingle: false
links:
  - {name: Paper, url: "https://arxiv.org/abs/2612.07328"}
  - {name: OpenReview, url: "https://openreview.net/forum?id=xsZZDVfGan"}
  # - {name: Code, url: "https://github.com/..."}
  # - {name: Slides, url: "slides.pdf"}  # file in this folder
bibtex: |
  @inproceedings{andry2027kalman,
    title     = {Kalman Posterior Sampling with Diffusion Priors and Simulation-Based Likelihoods},
    author    = {Andry, G{\'e}r{\^o}me and Savary, Thomas and Rozet, Fran{\c{c}}ois and Louppe, Gilles},
    booktitle = {International Conference on Learning Representations},
    year      = {2027}
  }
showToc: false
---

## TL;DR

In science, measurements often come from stochastic simulators whose likelihood and gradients are out of reach, and most diffusion posterior samplers need both. **KPS** samples the posterior of a diffusion prior using simulations alone, or gradients when the simulator is differentiable.

## How it works

- **A Kalman update at every noise level.** A cloud of particles is denoised with the diffusion prior, and the simulator is linearized *statistically* from simulations. Both enter a common Kalman update through their moments.
- **Two variants.** *KPS-Hybrid* fits one slope over the whole cloud and needs no gradients. *KPS-Gradient* averages each particle's exact slope when the simulator is differentiable.
- **An inner Gibbs loop** keeps the particles consistent with the diffusion process, so errors don't accumulate from one step to the next.
- **Results.** On latent fluid dynamics and scientific inverse problems (InverseBench), KPS is more accurate than state-of-the-art samplers with as few as 16 particles, is close to calibrated, and captures multimodal posteriors even from black-box simulators.

![One noise level of KPS on a 2D example](method.png)
*One noise level of KPS on a 2D toy problem: contours show the prior, the grey band the states consistent with the observation. Steps 1–4 repeat with less and less noise. Right: how each variant linearizes the simulator.*

## Abstract

In science, measurements are often modeled by stochastic numerical simulators whose randomness is non-Gaussian and whose likelihood and gradients are rarely available. Diffusion posterior sampling usually assumes all three, which rules these simulators out. We introduce Kalman Posterior Sampling (KPS), a sampler in which the diffusion prior and a statistical linearization of the likelihood defined by the simulator enter a common Kalman update through their moments, using simulations alone or gradients when the simulator is differentiable. An inner Gibbs loop keeps the iterates consistent with the diffusion process, preventing errors from accumulating across steps. On latent fluid dynamics and scientific inverse problem benchmarks, KPS outperforms state-of-the-art samplers in accuracy with as few as 16 particles, delivers close-to-calibrated uncertainty, and captures multimodal posteriors even from black-box simulators.
