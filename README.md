<div align="center">

# Awesome Craft Ethereum [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source Ethereum execution and consensus clients, developer frameworks, libraries, smart-contract tooling, security tools, layer-2 stacks, wallets and indexers.

<img src="assets/craft-ethereum.svg" alt="Pixel-art evening workshop with a window, two generic client cabinets and a work table with a page and a grid, labelled CRAFT ETHEREUM" width="100%">

![Tools](https://img.shields.io/badge/tools-39-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-10-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-235.3k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Ethereum?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Ethereum?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum/commits/main)

</div>

Running a validator, deploying contracts or using experimental tooling can put real funds at risk. This list is not investment or yield advice, and it does not predict prices. Public code is not an audit. Descriptions come from each project's own README. AMM and DEX protocol source lives mainly in Awesome Craft Web3; Foundry, Hardhat, Solidity, Vyper, Safe, Blockscout, Otterscan and The Graph Node are cross-referenced rather than given a second full write-up. Post-quantum cryptography tools belong in Awesome Craft QuantumComputing. Every GitHub entry below was checked on 2026-11-22.

## Contents

- [Dashboard](#dashboard)
- [Execution clients](#execution-clients)
- [Consensus clients](#consensus-clients)
- [Dev frameworks](#dev-frameworks)
- [Libraries](#libraries)
- [Smart-contract libraries](#smart-contract-libraries)
- [Compilers and languages](#compilers-and-languages)
- [Security and audit tools](#security-and-audit-tools)
- [Layer-2 stacks](#layer-2-stacks)
- [Wallets and accounts](#wallets-and-accounts)
- [Indexers and explorers](#indexers-and-explorers)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">39</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">10</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">235.3k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">86.3k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">30/39</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">12</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-22. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-22. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-22. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">235.3k</span>) and combined forks (<span class="ev-est">86.3k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (39 of 39 entries for stars, 39 of 39 for forks).
- Pushed in the last 30 days (<span class="ev-est">30/39</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-23. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>go-ethereum</b></td><td>Execution clients</td><td align="right"><span class="ev-fact">51.5k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>OpenZeppelin Contracts</b></td><td>Smart-contract libraries</td><td align="right"><span class="ev-fact">27.4k</span></td><td><code>███████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>Solidity</b></td><td>Compilers and languages</td><td align="right"><span class="ev-fact">25.8k</span></td><td><code>██████████</code></td></tr>
<tr><td align="center">4</td><td><b>MetaMask</b></td><td>Wallets and accounts</td><td align="right"><span class="ev-fact">13.3k</span></td><td><code>█████</code></td></tr>
<tr><td align="center">5</td><td><b>Foundry</b></td><td>Dev frameworks</td><td align="right"><span class="ev-fact">10.8k</span></td><td><code>████</code></td></tr>
<tr><td align="center">6</td><td><b>ethers.js</b></td><td>Libraries</td><td align="right"><span class="ev-fact">8.7k</span></td><td><code>███</code></td></tr>
<tr><td align="center">7</td><td><b>Hardhat</b></td><td>Dev frameworks</td><td align="right"><span class="ev-fact">8.5k</span></td><td><code>███</code></td></tr>
<tr><td align="center">8</td><td><b>Optimism</b></td><td>Layer-2 stacks</td><td align="right"><span class="ev-fact">6.5k</span></td><td><code>███</code></td></tr>
<tr><td align="center">9</td><td><b>Slither</b></td><td>Security and audit tools</td><td align="right"><span class="ev-fact">6.4k</span></td><td><code>██</code></td></tr>
<tr><td align="center">10</td><td><b>Reth</b></td><td>Execution clients</td><td align="right"><span class="ev-fact">5.9k</span></td><td><code>██</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Execution clients" : 64472
    "Consensus clients" : 10184
    "Dev frameworks" : 20343
    "Libraries" : 19252
    "Smart-contract libraries" : 35057
    "Compilers and languages" : 30964
    "Security and audit tools" : 14401
    "Layer-2 stacks" : 11499
    "Wallets and accounts" : 18611
    "Indexers and explorers" : 10531
```

### Licences

![Apache-2.0](https://img.shields.io/badge/Apache--2.0-10-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-9-64748b?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-9-64748b?style=flat-square) ![LGPL-3.0](https://img.shields.io/badge/LGPL--3.0-4-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-4-64748b?style=flat-square) ![AGPL-3.0](https://img.shields.io/badge/AGPL--3.0-3-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you run a client or deploy contracts. Mixed-licence repositories, non-OSI licences (including Business Source License and custom non-commercial licences), additional terms, archived projects and stale projects are flagged in the entry text.

## Execution clients

Ethereum execution-layer clients. Running a node can put funds and operational time at risk; this is not a hosted node service.


- [Besu](https://github.com/besu-eth/besu) - An enterprise-grade Java Ethereum execution client, under the Hyperledger project and licensed Apache-2.0. ![Stars](https://img.shields.io/github/stars/besu-eth/besu?style=flat-square&label=%E2%AD%90)
- [Erigon](https://github.com/erigontech/erigon) - An efficiency-oriented Ethereum execution client, formerly ledgerwatch/erigon. ![Stars](https://img.shields.io/github/stars/erigontech/erigon?style=flat-square&label=%E2%AD%90)
- [go-ethereum](https://github.com/ethereum/go-ethereum) - The Go execution-layer implementation of the Ethereum protocol, commonly called Geth. The README licenses library code outside cmd as LGPL-3.0 and binaries inside cmd as GPL-3.0. ![Stars](https://img.shields.io/github/stars/ethereum/go-ethereum?style=flat-square&label=%E2%AD%90)
- [Nethermind](https://github.com/NethermindEth/nethermind) - A high-performance Ethereum execution client built on .NET, with fast sync, high-throughput JSON-RPC and a plugin system. The README licenses the project under LGPL-3.0 and also points to additional terms. ![Stars](https://img.shields.io/github/stars/NethermindEth/nethermind?style=flat-square&label=%E2%AD%90)
- [Reth](https://github.com/paradigmxyz/reth) - A modular Ethereum execution-layer implementation written in Rust, dual-licensed MIT or Apache-2.0. ![Stars](https://img.shields.io/github/stars/paradigmxyz/reth?style=flat-square&label=%E2%AD%90)

## Consensus clients

Ethereum consensus-layer (proof-of-stake) clients. Running a validator can put real funds at risk.


- [Lighthouse](https://github.com/sigp/lighthouse) - An Ethereum consensus client written in Rust. ![Stars](https://img.shields.io/github/stars/sigp/lighthouse?style=flat-square&label=%E2%AD%90)
- [Lodestar](https://github.com/ChainSafe/lodestar) - An Ethereum consensus client for the Zig and TypeScript ecosystem, maintained by ChainSafe. ![Stars](https://img.shields.io/github/stars/ChainSafe/lodestar?style=flat-square&label=%E2%AD%90)
- [Nimbus](https://github.com/status-im/nimbus-eth2) - An efficient Ethereum consensus-layer client, optimised for embedded and resource-restricted devices as well as servers and desktops. Dual-licensed MIT or Apache-2.0. ![Stars](https://img.shields.io/github/stars/status-im/nimbus-eth2?style=flat-square&label=%E2%AD%90)
- [Prysm](https://github.com/OffchainLabs/prysm) - A Go implementation of the Ethereum consensus specification, developed by Offchain Labs (formerly prysmaticlabs/prysm). The repository is under GPL-3.0; the README also points to terms of use. ![Stars](https://img.shields.io/github/stars/OffchainLabs/prysm?style=flat-square&label=%E2%AD%90)
- [Teku](https://github.com/Consensys-Incorporated/teku) - An open-source Ethereum consensus client written in Java. ![Stars](https://img.shields.io/github/stars/Consensys-Incorporated/teku?style=flat-square&label=%E2%AD%90)

## Dev frameworks

Toolchains for compiling, testing, scripting and deploying contracts. Foundry and Hardhat are also listed in Awesome Craft Web3.


- [Ape](https://github.com/ApeWorX/ape) - A Python Web3 development tool for compiling, testing and interacting with smart contracts in one command-line session, with a modular plugin system. ![Stars](https://img.shields.io/github/stars/ApeWorX/ape?style=flat-square&label=%E2%AD%90)
- [Foundry](https://github.com/foundry-rs/foundry) - A Rust-based toolchain for compiling, testing, scripting and deploying Ethereum contracts, including forge, cast, anvil and chisel, dual-licensed MIT or Apache-2.0. Also listed in Awesome Craft Web3. ![Stars](https://img.shields.io/github/stars/foundry-rs/foundry?style=flat-square&label=%E2%AD%90)
- [Hardhat](https://github.com/NomicFoundation/hardhat) - A JavaScript and TypeScript development environment to compile, deploy, test and debug Ethereum software. The monorepo says to see each package licence file; the hardhat package is MIT. Also listed in Awesome Craft Web3. ![Stars](https://img.shields.io/github/stars/NomicFoundation/hardhat?style=flat-square&label=%E2%AD%90)

## Libraries

Client libraries for talking to Ethereum nodes and contracts from Rust, JavaScript, TypeScript and Python.


- [Alloy](https://github.com/alloy-rs/alloy) - A Rust library for connecting applications to blockchains, written as a ground-up rewrite of ethers-rs. Dual-licensed MIT or Apache-2.0. ![Stars](https://img.shields.io/github/stars/alloy-rs/alloy?style=flat-square&label=%E2%AD%90)
- [ethers.js](https://github.com/ethers-io/ethers.js) - A complete Ethereum library and wallet implementation in JavaScript. ![Stars](https://img.shields.io/github/stars/ethers-io/ethers.js?style=flat-square&label=%E2%AD%90)
- [viem](https://github.com/wevm/viem) - A TypeScript interface for Ethereum. The package licence file is MIT. ![Stars](https://img.shields.io/github/stars/wevm/viem?style=flat-square&label=%E2%AD%90)
- [web3.py](https://github.com/ApeWorX/web3.py) - A Python interface for interacting with the Ethereum network and ecosystem. ![Stars](https://img.shields.io/github/stars/ApeWorX/web3.py?style=flat-square&label=%E2%AD%90)

## Smart-contract libraries

Reusable contract libraries. They are not a substitute for an audit of your own system. Solmate licences vary by file.


- [OpenZeppelin Contracts](https://github.com/OpenZeppelin/openzeppelin-contracts) - A library for secure smart-contract development, including reusable contracts for tokens, access control and related patterns. This is library code, not a substitute for an audit of your own system. ![Stars](https://img.shields.io/github/stars/OpenZeppelin/openzeppelin-contracts?style=flat-square&label=%E2%AD%90)
- [Solady](https://github.com/Vectorized/solady) - Gas-optimised Solidity snippets. ![Stars](https://img.shields.io/github/stars/Vectorized/solady?style=flat-square&label=%E2%AD%90)
- [Solmate](https://github.com/transmissions11/solmate) - Modern, opinionated and gas-optimised building blocks for smart-contract development. The repository licence depends on the file; contracts checked in this snapshot use AGPL-3.0-only. This snapshot last saw a push on 2025-07-21. Stale: last push 2025-07-21, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/transmissions11/solmate?style=flat-square&label=%E2%AD%90)

## Compilers and languages

The Solidity and Vyper compilers. Both are also listed in Awesome Craft Web3.


- [Solidity](https://github.com/argotorg/solidity) - The Solidity smart-contract programming language and its compiler, solc. Also listed in Awesome Craft Web3. ![Stars](https://img.shields.io/github/stars/argotorg/solidity?style=flat-square&label=%E2%AD%90)
- [Vyper](https://github.com/vyperlang/vyper) - A Python-like smart-contract language and compiler for the EVM. Also listed in Awesome Craft Web3. ![Stars](https://img.shields.io/github/stars/vyperlang/vyper?style=flat-square&label=%E2%AD%90)

## Security and audit tools

Static analysis, fuzzing and symbolic-execution tools for reviewing contracts. They are not a complete audit and are not an exploit kit.


- [Echidna](https://github.com/crytic/echidna) - An Ethereum smart-contract fuzzer from Trail of Bits, used to find assertion failures and property violations. Fuzzing is not a complete audit. ![Stars](https://img.shields.io/github/stars/crytic/echidna?style=flat-square&label=%E2%AD%90)
- [Medusa](https://github.com/crytic/medusa) - A parallelized, coverage-guided, mutational Solidity smart-contract fuzzer from Trail of Bits. Fuzzing is not a complete audit. ![Stars](https://img.shields.io/github/stars/crytic/medusa?style=flat-square&label=%E2%AD%90)
- [Mythril](https://github.com/ConsenSysDiligence/mythril) - A symbolic-execution-based security analysis tool for EVM bytecode, used to detect vulnerabilities in contracts for Ethereum and other EVM-compatible chains. Analysis is not a complete audit. This snapshot last saw a push on 2025-01-31. ![Stars](https://img.shields.io/github/stars/ConsenSysDiligence/mythril?style=flat-square&label=%E2%AD%90)
- [Slither](https://github.com/crytic/slither) - A static analysis framework for Solidity and Vyper, from Trail of Bits. Static analysis is not a complete audit. ![Stars](https://img.shields.io/github/stars/crytic/slither?style=flat-square&label=%E2%AD%90)

## Layer-2 stacks

Open or source-available software for Ethereum layer-2 systems. Business Source and other non-OSI licences are flagged. The archived Polygon CDK node repository is not listed; cdk-erigon is the current zkEVM-oriented client in this snapshot.


- [Arbitrum Nitro](https://github.com/OffchainLabs/nitro) - The current Arbitrum technology, a fully integrated optimistic Rollup system including fraud proofs, the sequencer and token bridges. The repository is under Business Source License 1.1, which is not an OSI licence: production use is limited by an Additional Use Grant for covered Arbitrum chains and Expansion Program deployments, and the licence converts to Apache-2.0 on 31 December 2030 or the fourth anniversary of a given version, whichever is earlier. ![Stars](https://img.shields.io/github/stars/OffchainLabs/nitro?style=flat-square&label=%E2%AD%90)
- [Optimism](https://github.com/ethereum-optimism/optimism) - The monorepo for Optimism and the OP Stack, software for scaling Ethereum. Files are licensed under MIT unless a path says otherwise. ![Stars](https://img.shields.io/github/stars/ethereum-optimism/optimism?style=flat-square&label=%E2%AD%90)
- [Polygon cdk-erigon](https://github.com/0xPolygon/cdk-erigon) - A fork of Erigon optimised for syncing with the Polygon Hermez zkEVM network. The older 0xPolygon/cdk node repository is archived and its README says that stack is deprecated. ![Stars](https://img.shields.io/github/stars/0xPolygon/cdk-erigon?style=flat-square&label=%E2%AD%90)
- [Scroll](https://github.com/scroll-tech/scroll) - The Scroll monorepo, including Rollup services, a prover client, a prover coordinator and a bridge-history service. ![Stars](https://img.shields.io/github/stars/scroll-tech/scroll?style=flat-square&label=%E2%AD%90)
- [ZKsync Era](https://github.com/matter-labs/zksync-era) - A layer-2 Rollup that uses zero-knowledge proofs to scale Ethereum, with EVM compatibility for Solidity and Vyper. Dual-licensed MIT or Apache-2.0. ![Stars](https://img.shields.io/github/stars/matter-labs/zksync-era?style=flat-square&label=%E2%AD%90)

## Wallets and accounts

Browser, desktop and smart-contract account software. MetaMask uses a custom non-commercial licence, flagged below. Safe Smart Account is also listed in Awesome Craft Web3.


- [Frame](https://github.com/floating/frame) - A Web3 platform that creates a system-wide interface to your chains and accounts on macOS, Windows and Linux. This repository has been archived. This snapshot last saw a push on 2025-02-01. ![Stars](https://img.shields.io/github/stars/floating/frame?style=flat-square&label=%E2%AD%90)
- [MetaMask](https://github.com/MetaMask/metamask-extension) - The MetaMask browser extension, a wallet for Firefox, Google Chrome and other Chromium-based browsers. The repository licence is a custom ConsenSys licence that reserves all rights and only grants Non-Commercial Use, and is not an OSI licence. ![Stars](https://img.shields.io/github/stars/MetaMask/metamask-extension?style=flat-square&label=%E2%AD%90)
- [Rabby](https://github.com/RabbyHub/Rabby) - An open-source browser-plugin wallet for Ethereum and other EVM chains. The repository licence file is MIT. ![Stars](https://img.shields.io/github/stars/RabbyHub/Rabby?style=flat-square&label=%E2%AD%90)
- [Safe Smart Account](https://github.com/safe-fndn/safe-smart-account) - The Safe smart-contract account (formerly Gnosis Safe) for multi-signature self-custody. UI products and modules may have additional terms. Also listed in Awesome Craft Web3. ![Stars](https://img.shields.io/github/stars/safe-fndn/safe-smart-account?style=flat-square&label=%E2%AD%90)

## Indexers and explorers

Self-hostable indexers and explorers. Blockscout, Otterscan and The Graph Node are also listed in Awesome Craft Web3. Hosted explorer or indexing services are separate products with their own terms.


- [Blockscout](https://github.com/blockscout/blockscout) - A block explorer for Ethereum-based networks that you can self-host. Current versions use a source-available licence (LicenseRef-Blockscout) with commercial-hosting restrictions; older tags were GPL-3.0. Also listed in Awesome Craft Web3. ![Stars](https://img.shields.io/github/stars/blockscout/blockscout?style=flat-square&label=%E2%AD%90)
- [Otterscan](https://github.com/otterscan/otterscan) - An open-source, local Ethereum block explorer designed to run with an Erigon archive node. Also listed in Awesome Craft Web3. This snapshot last saw a push on 2025-11-05. ![Stars](https://img.shields.io/github/stars/otterscan/otterscan?style=flat-square&label=%E2%AD%90)
- [Ponder](https://github.com/ponder-sh/ponder) - An open-source TypeScript framework for EVM data indexing. ![Stars](https://img.shields.io/github/stars/ponder-sh/ponder?style=flat-square&label=%E2%AD%90)
- [The Graph Node](https://github.com/graphprotocol/graph-node) - A node that indexes chain data, including Ethereum, into subgraphs you can query. Hosted Graph network services are separate products with their own terms. Also listed in Awesome Craft Web3. ![Stars](https://img.shields.io/github/stars/graphprotocol/graph-node?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source tools for Microsoft Azure, including official SDKs and CLIs, Bicep and ARM tooling, Terraform and Pulumi providers, AKS and container tools, Functions and local emulators, cost and security tooling and learning material.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Office add-in tooling, Entra and Exchange admin utilities, and security-assessment projects.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers and post-quantum cryptography libraries.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Ethereum&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Ethereum&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
