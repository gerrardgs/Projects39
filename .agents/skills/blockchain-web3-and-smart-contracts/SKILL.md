---
name: blockchain-web3-and-smart-contracts
description: "Architects, tests, and audits blockchain protocols, smart contracts (EVM/Solidity, Rust/Solana), EIP-7702 Account Abstraction, L2 rollups (Fusaka PeerDAS), DeFi tokenomics/oracle safety, OWASP Smart Contract Top 10:2026, and Web3 regulatory compliance (EU MiCA, US GENIUS Act). Use for Web3 development, smart contract security audits, custody, or crypto compliance."
---

# Blockchain, Web3 Engineering, Smart Contract Security, and Crypto Compliance

Applies adversarial distributed-systems engineering, formal/fuzz invariant testing, and current late-2026 regulatory reality to smart contracts, Layer-2 rollups, wallets, custody, and tokenized financial systems. Pair with rule [`17-frontier-computing-web3-and-quantum`](../../rules/17-frontier-computing-web3-and-quantum.md).

## 1. First Question: Does This Actually Need a Blockchain?

Push back constructively before writing on-chain code: if a single trusted operator controls writes and censorship resistance, programmable self-custody, or multi-party trustless settlement is unnecessary, an append-only signed PostgreSQL ledger is far faster, cheaper, and easier to upgrade. Build on-chain only where verifiable open state and atomic composability solve a real trust bottleneck.

## 2. Smart Contract Architecture & Post-2025/2026 EVM Semantics

1. **Checks-Effects-Interactions (`CEI`) + Explicit Reentrancy Guards**: Update all internal balances/state *before* making external calls (`call`, ERC-20/721/1155 hooks), including read-only cross-contract reentrancy views!
2. **Post-Pectra (`EIP-7702`) & Post-Fusaka (`PeerDAS`) Awareness**:
   - Under **`EIP-7702`**, standard EOAs can delegate code execution—**never rely on `tx.origin == msg.sender` or `extcodesize == 0` as a "human-only / no-reentrancy" security check!**
   - Leverage **`EIP-7702` / `ERC-4337`** account abstraction for scoped session keys, batched atomic UX (eliminating lingering infinite `type(uint256).max` ERC-20 approvals!), and sponsored gas paymasters.
   - Account for **`Fusaka` (`PeerDAS`)** L2 blob-fee dynamics and L2 sequencer downtime/grace-period checks (`Chainlink` L2 sequencer uptime feed) before liquidating positions.
3. **Decimal, Rounding & Share-Inflation Math**: Always multiply before dividing; round **against the caller / in favor of the vault** (`ERC-4626` virtual shares/assets offset to defeat first-depositor inflation attacks!).

## 3. Security Audit Against OWASP Smart Contract Top 10:2026

Verify every contract with static analyzers (`Slither`, `Aderyn`), stateless fuzzing, and **stateful invariant tests (`Foundry` / `Echidna`)** across all 10 top threat classes:
- `SC01` Access Control (`Ownable2Step` / timelocked multisig roles; zero unprotected initializers on proxies)
- `SC02` Business Logic Vulnerabilities (assert accounting invariants such as `sum(userBalances) <= totalVaultAssets`)
- `SC03` Price Oracle Manipulation (never use instantaneous DEX spot reserves as a price oracle; use manipulation-resistant TWAPs / multi-source decentralized oracles with staleness + circuit-breaker bounds)
- `SC04` Flash Loan–Facilitated Attacks (governance and collateral), `SC05` Lack of Input Validation, `SC06` Unchecked External Calls (`SafeERC20`), `SC07` Arithmetic Errors (rounding and precision), `SC08` Reentrancy, `SC09` Integer Overflow and Underflow (`unchecked` blocks, casts), `SC10` Proxy & Upgradeability Vulnerabilities (initializers, storage layout, upgrade authority)
- **Also check two classes that left the list after 2025**: insecure on-chain randomness (`block.timestamp`/`prevrandao` -> use verifiable `VRF`) and unbounded-loop or griefing DoS (pull-over-push withdrawals)

## 4. Custody, Key Management & 2026 Regulatory Baseline

- **Key Safety**: Hardware/MPC multisig + timelock for treasury and upgrade admin keys; zero private keys or mnemonics in `.env` on developer laptops without hardware signing (`Foundry` encrypted keystores / Ledger).
- **Regulatory scope.** [MiCA Arts. 59–60 and 143](https://eur-lex.europa.eu/eli/reg/2023/1114/oj/eng) set the latest grandfathering endpoint at 1 July 2026, with earlier cutoffs possible. Check CASP authorization or eligibility and notification under Art. 60 for an already regulated institution. Check token issuance obligations separately. See [US effective dates and EU context](../../../docs/WORLD-STATE-2026-BASELINE.md). Have qualified counsel check payments, custody, sanctions and reporting obligations.

- **Practitioner Trap & Fix (`Case 32`)**: First-depositor `1 wei` donation attacks drain unoffset vaults and `EIP-7702` breaks `tx.origin == msg.sender` EOA guards—enforce `ERC-4626` virtual-share offsets, TWAP staleness checks, and `100k` Foundry stateful invariant runs (`#53` in [`docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md`](../../../docs/ROADMAP-MASTERY-PRACTICE-AND-CASEBOOK.md)).

## 5. Verification Checklist

- [ ] Stateful invariant tests prove core conservation-of-value equations hold across random call sequences
- [ ] Zero `tx.origin` auth, spot-pool price oracles, unbounded loops, or uninitialized upgrade proxies
- [ ] Deployment multisig/timelock governance, pause runbooks, and `MiCA` / `GENIUS Act` legal boundaries documented
