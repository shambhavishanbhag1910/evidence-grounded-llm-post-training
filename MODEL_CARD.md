# Model Card

## Intended use

This repository provides a reproducible post-training and evaluation framework for
answers constrained by user-supplied evidence. The shipped API is a deterministic
retrieval baseline, not a trained language model.

## Limitations

Lexical overlap is not factual verification. Any fine-tuned model must be evaluated
for hallucination, source quality, bias, privacy, and domain-specific safety before deployment.

## Reproducibility

Record immutable source snapshots, dataset splits, model revisions, prompts, seeds,
hardware, and evaluation results in experiment tracking for every trained artifact.
