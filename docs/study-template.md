# Contract study template

Copy this page for each property you investigate. Keep the catalog ID and commit together so another researcher can repeat the study.

## Scope

- **Contract** ? Catalog ID, name, upstream repository, commit, Rust path, and Cargo manifest.
- **Question** ? What must hold, for whom, and after which actions?
- **Assumptions** ? Initial state, permitted callers, ledger progression, transaction inclusion, and behavior of other contracts.
- **Observations** ? Which values, events, or state transitions establish the result?

## Reproduction

- **Method** ? Abstract model, SDK test, proof, or another approach.
- **Environment** ? Toolchain, dependencies, build flags, and model or test revision.
- **Limits** ? State bounds, sequence length, random seed, and omitted behavior.
- **Procedure** ? Exact commands from a clean checkout and expected output.

## Findings

Record the outcome, link the evidence, and state what remains open. Report results separately for each method. Explain how modeled actions correspond to implementation calls before drawing conclusions about the contract.

## Example study design

For **SC-013 Capped token**, ask whether total supply stays at or below a fixed cap. Start a small model with zero supply and a cap of three units. Model mint and burn requests of one to four units, including rejected requests. Check the supply bound after every transition and record how many states were explored. Explain how the model treats authorization and arithmetic. This example proposes an experiment. No result has been established.
