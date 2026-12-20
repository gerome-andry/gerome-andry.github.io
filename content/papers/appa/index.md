---
title: "Appa: Bending Weather Dynamics with Latent Diffusion Models for Global Data Assimilation"
date: 2025-04-25
url: /papers/appa
tags: ["diffusion models", "data assimilation", "weather"]
author: ["Gérôme Andry", "Sacha Lewin", "François Rozet", "Omer Rochman", "Victor Mangeleer", "Matthias Pirlet", "Elise Faulx", "Marilaure Grégoire", "Gilles Louppe"]
description: "Appa is a latent diffusion model that reconstructs and forecasts the global atmosphere from arbitrary observations, without retraining."
summary: "One generative model of the global atmosphere (0.25°, hourly) that can be conditioned on any observations to do reanalysis, filtering and forecasting, with uncertainty."
cover:
    image: "banner.webp"
    video: "banner.mp4"
    thumb: "thumb.png"     # still image for the publications list
    alt: "Appa forecast samples compared to the ground truth"
    caption: "Ground truth (left) and three forecasts sampled by Appa."
    hiddenInSingle: false
venue: "NeurIPS 2025 · ML4PS workshop"
arxiv: "2504.18720"
links:
  - {name: Paper, url: "https://arxiv.org/abs/2504.18720"}
  - {name: Poster, url: "https://neurips.cc/virtual/2025/loc/san-diego/122972"}
  - {name: OpenReview, url: "https://openreview.net/forum?id=Xj996slUu7"}
  # - {name: Code, url: "https://github.com/..."}
bibtex: |
  @article{andry2025appa,
    title   = {Appa: Bending Weather Dynamics with Latent Diffusion Models for Global Data Assimilation},
    author  = {Andry, G{\'e}r{\^o}me and Lewin, Sacha and Rozet, Fran{\c{c}}ois and Rochman, Omer and Mangeleer, Victor and Pirlet, Matthias and Faulx, Elise and Gr{\'e}goire, Marilaure and Louppe, Gilles},
    journal = {arXiv preprint arXiv:2504.18720},
    year    = {2025}
  }
showToc: false
---

## TL;DR

To forecast the weather, you first need to know the current state of the atmosphere, but we only ever observe a small part of it. **Appa** learns what plausible atmospheric trajectories look like, then fills in everything we don't see from the few things we do.

## How it works

- **Learn the prior once.** An autoencoder compresses hourly global ERA5 states (0.25°) into a latent space. A diffusion model then learns the distribution of short *trajectories* in that space (565M parameters in total).
- **Condition on anything.** At inference, the model is guided by whatever observations are available (weather stations, satellite tracks, partial fields) through posterior sampling. Nothing is retrained when the observations change.
- **One model, many tasks.** The difference between *reanalysis* (past and future observations), *filtering* (past observations only) and *forecasting* (no observations ahead) is just which observations you condition on.
- **Ensembles for free.** Each sample is a physically consistent trajectory, so drawing several gives a spread of plausible states and a measure of uncertainty.

## Abstract

Deep learning has advanced weather forecasting, but accurate predictions first require identifying the current state of the atmosphere from observational data. We introduce Appa, a score-based data assimilation model generating global atmospheric trajectories at 0.25° resolution and 1-hour intervals. Powered by a 565M-parameter latent diffusion model trained on ERA5, Appa can be conditioned on arbitrary observations to infer posterior distributions of plausible states without retraining. Our probabilistic framework handles reanalysis, filtering, and forecasting within a single model, producing physically consistent reconstructions from various inputs. Results establish latent score-based data assimilation as a promising foundation for future global atmospheric modeling systems.
