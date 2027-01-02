---
name: science-academic-and-clinical-research
description: "Conducts rigorous academic, scientific, and clinical research: experimental design, systematic literature reviews (PRISMA/CONSORT/STROBE), OpenAlex/arXiv/PubMed/ClinicalTrials/openFDA synthesis, citation verification, bioinformatics/cheminformatics routing, and peer-review manuscript preparation. Use for academic research, thesis/paper writing, lab protocols, or scientific analysis."
---

# Scientific, Academic, and Clinical Research Mastery

Applies PhD-grade experimental rigor, reproducible data provenance, and zero-hallucination citation standards across natural sciences, medicine/clinical trials, social sciences, humanities, and engineering academics.

## 1. Hypothesis, Study Design & Reporting Standards

1. **Falsifiable Research Question**: Frame clear frameworks (`PICO`: Population, Intervention, Comparator, Outcome for clinical/empirical studies; explicit null $H_0$ and alternative $H_1$ hypotheses with pre-specified primary endpoints).
2. **Bias & Confounder Controls**: Audit selection bias, survivorship bias, multiple-hypothesis p-hacking (apply Bonferroni or Benjamini-Hochberg FDR control), statistical power/sample-size adequacy, blinding, and negative controls.
3. **EQUATOR Reporting Alignment**: Structure manuscripts and systematic reviews against canonical reporting checklists—**PRISMA** (systematic reviews), **CONSORT** (randomized trials), **STROBE** (observational studies), **TRIPOD+AI** (clinical/ML prediction models).

## 2. Literature Retrieval & Zero-Hallucination Citation Audit

- **Never generate bibliography entries from memory.** Query primary scholarly indices directly (via available Antigravity **Scientific Literature** / **Chemistry** skills `literature-search-openalex`, `literature-search-arxiv`, `literature-search-biorxiv`, `literature-search-europepmc`, `pubmed-database`, `clinical-trials-database`, `openfda-database`, or web search on `crossref.org` / `doi.org`).
- **Claim-to-Source Verification**: Confirm not only that a paper *exists*, but that its methods/results actually support the specific quantitative claim cited (run `citation-checker` / `Deep Review` when available). Flag preprints (`arXiv`, `bioRxiv`, `medRxiv`) distinctly from peer-reviewed journal articles.

## 3. Domain Science Plugins & Interactive Sidecar Priority

When operating in Google Antigravity on domain science workloads:
- Verify availability and access before using any of these example skills: **Structural Biology** (`alphafold-database-fetch-and-analyze`, `pdb-database`, `biomolecular-structure-viewer` Mol* 3D sidecar—always surface its `sidecar://` pill link!), **Genomics** (`alphagenome-model`, `clinvar-database`, `gnomad-database`, `ensembl-database`), **Chemistry** (`rdkit-general`, `chembl-database`, `pubchem-database`, `cheminformatics-ml/physics/reactions`), and **Dataset Curation** (`dataset-curator` + `curated-dataset-viewer`).

## 4. Reproducible Computational Notebooks & Peer-Review Prep

- Pin exact package versions, random seeds, dataset checksums/DOIs (`Zenodo` / `Figshare`), and unit conversions (`SI` units).
- Run an **Adversarial Reviewer #2 Pass** before submission: challenge internal validity, alternative explanations, limitations section honesty, figure axis clarity, and ethical/IRB/consent disclosures.

- **Practitioner Trap & Fix (`Case 31`)**: For 20 independent tests at α = 0.05 with all null hypotheses true, the chance of at least one false positive is 1 − 0.95²⁰ ≈ 64.15%. Dependence changes this probability. LLM-remembered DOIs risk desk rejection—pre-specify endpoints, apply Benjamini-Hochberg FDR + confidence intervals, resolve 100% of DOIs live, and practice `#62` in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md).

## 5. Verification Checklist

- [ ] Every DOI, PMID, NCT ID, and arXiv identifier resolved and verified against primary records
- [ ] Statistical tests match distribution assumptions, report effect sizes + confidence intervals (not p-values alone), and control multiple comparisons
- [ ] Limitations, ethics/clinical disclaimers, and reproducibility artifacts documented transparently
