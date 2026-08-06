# Data

This directory is intended for Datalad / git-annex managed content.

Do not add `data/` to `.gitignore`. Annexed files still need Git-visible paths so
their pointer files can be versioned.

Typical workflow:

```bash
datalad create -c text2git .
datalad save -m "Add dataset"
git annex whereis data/<filename>
```

Use this directory for:

- datasets
- model checkpoints
- cached intermediate artifacts worth preserving
- large binary outputs that do not belong in regular Git history

Suggested layout:

```text
data/
  datasets/
  models/
  external/
  intermediate/
```

Track dataset origins, preprocessing steps, and missing values in the
`docs/DMP.md` Data Management Plan.
