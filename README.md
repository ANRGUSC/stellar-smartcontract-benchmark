# Stellar Smart Contract Benchmark

This **preliminary benchmark** is a starting point for research on Stellar smart contracts written for Soroban. We plan to grow the catalog to **500 candidates** and curate **200 distinct implementations** for a reproducible benchmark for formal verification, model checking, and security analysis.

The initial catalog lists **35 candidates from nine public repositories**, including 11 official examples, 10 library examples, and 14 ecosystem components. Each entry links to a specific source revision. Build status, deployment, and proposed properties remain unverified.

[Browse the catalog](docs/seed-catalog.md) | [Open the CSV](data/seed-catalog.csv) | [View the PDF](docs/seed-catalog.pdf) | [Suggest a contract](CONTRIBUTING.md)

## Choose a first project

Each contract link opens the Rust source at the cataloged commit. The questions below are proposed research directions.

| Approach | Starting point | Question |
| --- | --- | --- |
| Formal verification | [SC-001 Atomic swap](https://github.com/stellar/soroban-examples/blob/53536cff84f45f2a436f00afd3a9e7eb208cc783/atomic_swap/src/lib.rs) | Can we prove that a swap exchanges both agreed amounts or leaves balances unchanged? |
| Model checking | [SC-013 Capped token](https://github.com/OpenZeppelin/stellar-contracts/blob/a3725b841f2209cb686e7597258b71e852c928f1/examples/fungible-capped/src/lib.rs) | Does total supply stay within the cap after every modeled sequence of mints and burns? |
| Security analysis | [SC-008 Multisig account](https://github.com/stellar/soroban-examples/blob/53536cff84f45f2a436f00afd3a9e7eb208cc783/multisig_1_of_n_account/contract/src/lib.rs) | How does the contract's authorization rule compare with the intended signer policy? |
| Accounting analysis | [SC-012 Fungible vault](https://github.com/OpenZeppelin/stellar-contracts/blob/a3725b841f2209cb686e7597258b71e852c928f1/examples/fungible-vault/src/lib.rs) | How do rounding rules affect the relationship between shares and assets after deposits and redemptions? |

## Run a study

1. Find the contract ID in the [CSV](data/seed-catalog.csv). Use the recorded repository, commit, source path, and Cargo manifest to identify the exact implementation.
2. Copy the [study template](docs/study-template.md). State one property, list your assumptions, and decide what evidence would support the claim.
3. Record the tool version, commands, bounds, and results. Distinguish evidence about an abstract model from tests or proofs about the implementation.

## Check the catalog locally

Run this from the repository root with Python 3. No package installation is needed.

```sh
python3 scripts/validate_catalog.py
```

The validator checks required fields, unique IDs and source locations, commit and URL formats, and agreement between the CSV and Markdown table. It runs offline. Source availability, builds, deployment status, and contract behavior require separate checks.

## Plans for the benchmark

The unit is a distinct contract implementation. Copies and multiple deployments of the same implementation do not count separately. Related components may qualify when their behavior differs meaningfully. Record their shared family and any dependencies on other contracts. Keep examples separate from ecosystem components and record mainnet use only when the deployment can be tied to the pinned source. Before freezing the manifest, verify redistribution terms, build instructions and dependencies, then deduplicate or group near-identical contracts.

Benchmark-ready entries require pinned source, a reproducible harness, and reviewed properties. We will use LLMs to help discover and classify candidates and draft harnesses, with researcher review. We will invite Stellar developers, maintainers, and auditors to help validate coverage. Once the 200-contract manifest is frozen, a documented random seed will assign **160 contracts (80%)** to tool development and **40 (20%)** to held-out evaluation. We will run bounded Stateright-TL checks and pursue deeper Lean proofs on a representative subset. Flag overlap between repository or implementation families and report performance on unfamiliar families separately when possible. No split has been assigned to this seed.

See the [contribution guide](CONTRIBUTING.md) to propose a contract, correct an entry, or suggest a property.

## License

Original catalog data and repository materials are released under the [BSD 3-Clause License](LICENSE). The listed contract code is not bundled or relicensed. Follow each upstream project's terms if using its code.
