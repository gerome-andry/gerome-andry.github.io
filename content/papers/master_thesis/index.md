---
title: "Data Assimilation as Simulation-Based Inference (Master's thesis)" 
date: 2024-02-18
url: papers/master_thesis
tags: ["simulation-based inference","data assimilation"]
author: ["Gérôme Andry"]
description: "Master's thesis: recovering the full state of a dynamical system from partial, noisy observations with simulation-based inference." 
summary: "We only ever observe part of a dynamical system (a few weather stations, not the whole atmosphere). This thesis frames data assimilation as simulation-based inference to recover the full state from those partial observations."
cover:
    image: "DA.png"
    alt: "Data assimilation"
    relative: true
venue: "Master's thesis, University of Liège"
links:
  - {name: Thesis, url: "https://matheo.uliege.be/bitstream/2268.2/18255/4/MSc_thesis_Gerome_ANDRY_2023.pdf"}
  - {name: Code, url: "https://github.com/gerome-andry/dasbi"}
  - {name: Slides, url: "Msc_thesis_Presentation.pdf"}
showToc: false
---
## Abstract

Complex dynamical systems are found across various scientific disciplines, representing phenomena like atmospheric and oceanic behavior, brain activity, robot state
in its environment, among many others. Due to the challenges that those systems
may address, it is often impractical to observe their complete state, leading to the
collection of partial observations. For instance, weather stations can only measure a
limited number of variables like temperature and pressure, but not the entire state
of the atmosphere. However, despite the limited nature of those observations, we
can still use them to infer and deduce states that are consistent with the gathered
data. By leveraging advanced inference methods, we can make predictions about
the complete state of complex dynamical systems.

##### Figure 1:  Data assimilation setup

<img src="DA.png" alt="pipeline" width="600"/>

---

##### References

I wanted to highlight here two fantastic papers about data assimilation using score-based models. I worked with the main author ([Francois Rozet](https://francois-rozet.github.io/)) during my thesis and he helped me a lot for the SBM part.

The first paper draws the basics of **S**core-based **D**ata **A**ssimilation that infers full state trajectories by assimilating any differentiable observations in a zero-shot way. ([*link to paper*](https://doi.org/10.48550/arXiv.2306.10574))

> *Rozet, F., & Louppe, G. (2023). Score-based Data Assimilation. ArXiv, abs/2306.10574.*

The second one is a direct application of **SDA** for a large scale physical problem. It shows that the method scales consistently with clever architecture engineering. ([*link to paper*](https://doi.org/10.48550/arXiv.2310.01853))

> *Rozet, F., & Louppe, G. (2023). Score-based Data Assimilation for a Two-Layer Quasi-Geostrophic Model. ArXiv, abs/2310.01853.*
