# Processed Data

Cleaned datasets and the member/non-member splits used in the paper, for `credit_default`, `covertype`, `adult_income`, `bank_marketing`, and `diabetes_readmission`.

Each dataset folder has:

- `cleaned_dataset.npz`: feature matrix and labels after cleaning;
- `member_nonmember_split.npz`: the stratified 50/50 split (seed 20260602);
- `metadata.json`: sizes, feature counts, and preprocessing settings;
- `data_dictionary.md`: feature descriptions.

`preprocessing_log.md` records the cleaning steps. These files are derived from public third-party datasets and remain subject to the upstream terms; see `../data_sources/data_sources.md`.
