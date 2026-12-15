---
title: "Chromatic Gibbs Sampling for Long-Range Data Assimilation"
date: 2026-12-04
tags: ["diffusion models", "data assimilation", "Gibbs sampling"]
author: ["Fanny Bodart", "Gérôme Andry", "François Rozet", "Gilles Louppe"]
venue: "arXiv preprint"
arxiv: "2612.07667"
description: "GiBBS composes short-horizon generative models into long-range data assimilation, and provably samples the right distribution."
summary: "Long trajectories are too expensive to generate in one go, and stitching short-window models together gets the distribution wrong. GiBBS stitches them by Gibbs sampling and provably converges to the right posterior."
cover:
  image: "banner.png"
  thumb: "thumb.png"      # crop for the publications list
  alt: "Kuramoto-Sivashinsky trajectory reconstructed by GiBBS, AR and AAO from sparse observations"
  caption: "A Kuramoto–Sivashinsky trajectory reconstructed from 1 frame out of 16. The autoregressive (AR) and all-at-once (AAO) baselines leave seams; GiBBS, started from the AR guess, removes them."
  hiddenInSingle: false
links:
  - {name: Paper, url: "https://arxiv.org/abs/2612.07667"}
  # - {name: Code, url: "https://github.com/..."}
  # - {name: Slides, url: "slides.pdf"}  # file in this folder
bibtex: |
  @article{bodart2026chromatic,
    title   = {Chromatic Gibbs Sampling for Long-Range Data Assimilation},
    author  = {Bodart, Fanny and Andry, Gérôme and Rozet, François and Louppe, Gilles},
    journal = {arXiv preprint arXiv:2612.07667},
    year    = {2026}
  }
showToc: false
---

## TL;DR

To reconstruct the atmosphere or the ocean over long periods, generating the whole trajectory at once is too expensive, so in practice we combine models trained on short time windows. Existing ways of combining them don't sample the right distribution. **GiBBS** combines them with Gibbs sampling and provably converges to it.

## How it works

- **Short models, long trajectories.** Each generative model only sees a short time window. GiBBS composes these "Markov-local" models into a sampler for the full trajectory, drawing on the Gibbs sampling and graphical model literature.
- **Refine, don't restart.** Start from a cheap guess (an autoregressive rollout or an all-at-once pass), then resample windows given their neighbours. Under reasonable assumptions, this converges to the target assimilation distribution.
- **Few cycles are enough.** From the Ornstein–Uhlenbeck process to Kuramoto–Sivashinsky and turbulent Navier–Stokes, GiBBS substantially improves on its initial guess in 1 to 16 cycles.

![Kolmogorov flow reconstructed by GiBBS, AAO and AR from coarse observations](kolmogorov.png)
*Turbulent Kolmogorov flow observed through 8×8 block means, 1 frame out of 4. AAO gets the large scales right but is too smooth; GiBBS restores the fine details.*

## Abstract

Estimating the state of an evolving system from intermittent, noisy observations is a central scientific problem known as data assimilation (DA). For long-range DA, such as atmosphere or ocean state estimation, training generative models directly can be prohibitively expensive. The standard alternative is to compose models with short time horizons at inference. Existing composition methods, however, fail to sample from the target assimilation distribution, either due to approximations or intrinsic flaws. Drawing from the Gibbs sampling and graphical model literature, we introduce GiBBS, an iterative method for composing Markov-local generative models that provably converges to the target distribution under reasonable assumptions. We validate and ablate our method on the classical Ornstein-Uhlenbeck system, before scaling it to high-dimensional Kuramoto-Sivashinsky and turbulent Navier-Stokes systems. Across these experiments, GiBBS consistently and substantially improves upon its initial guess in few (1-16) cycles, highlighting its potential for operational assimilation.
