export type Scene = { id: number; title: string; cue: string; start: number; end: number; asset: string; prompt: string; };
export const scenes: Scene[] = [
  {
    "id": 1,
    "title": "Global telecom infrastructure",
    "cue": "Modern telecommunications networks",
    "start": 0,
    "end": 6,
    "asset": "scenes/scene-01.mp4",
    "prompt": ""
  },
  {
    "id": 2,
    "title": "Subsea fiber, Open RAN and satellite links",
    "cue": "Tier-One mobile operators and subsea fiber carriers to Open RAN and LEO satellite constellations",
    "start": 6,
    "end": 12,
    "asset": "scenes/scene-02.mp4",
    "prompt": ""
  },
  {
    "id": 3,
    "title": "Two walls of automation",
    "cue": "Today, telecom automation hits two walls.",
    "start": 12,
    "end": 18,
    "asset": "scenes/scene-03.mp4",
    "prompt": ""
  },
  {
    "id": 4,
    "title": "AI hallucinations and outage risk",
    "cue": "Pure AI agents hallucinate, meaning a single unverified BGP route change or cell-tower adjustment can trigger a nationwide outage.",
    "start": 18,
    "end": 31,
    "asset": "scenes/scene-04.mp4",
    "prompt": ""
  },
  {
    "id": 5,
    "title": "Classical optimization limits",
    "cue": "Meanwhile, pure classical solvers hit exponential limits when optimizing spectrum, Massive MIMO beams, and network slices across thousands of base stations.",
    "start": 31,
    "end": 43,
    "asset": "scenes/scene-05.mp4",
    "prompt": ""
  },
  {
    "id": 6,
    "title": "ZeraOS architecture reveal",
    "cue": "ZeraOS solves both simultaneously—by placing Z3 formal mathematical verification and CEGAR self-repair in front of every autonomous action, and hybrid quantum routing underneath.",
    "start": 43,
    "end": 58,
    "asset": "scenes/scene-06.mp4",
    "prompt": ""
  },
  {
    "id": 7,
    "title": "Neuro-symbolic telecom systems",
    "cue": "ZeraOS is directly suited for the telecommunications sector because telecom networks are real-time neuro-symbolic cyber-physical systems: they require fast AI/ML pattern recognition (traffic spikes, RF interference, fault prediction), strict mathematical safety guarantees (zero SLA breaches, zero BGP/routing loops, regulatory data residency), and NP-hard combinatorial optimization (spectrum allocation, 5G/6G cell routing, fiber backbone failover).",
    "start": 58,
    "end": 83,
    "asset": "scenes/scene-07.mp4",
    "prompt": ""
  },
  {
    "id": 8,
    "title": "Live 5G/6G operations",
    "cue": "Live 5G/6G Rerouting & Quantum-Classical Control Plane. In live operations, ZeraOS intelligently splits workloads across its Hybrid Classical-Quantum Control Plane.",
    "start": 83,
    "end": 99,
    "asset": "scenes/scene-08.mp4",
    "prompt": ""
  },
  {
    "id": 9,
    "title": "Classical GPU workloads",
    "cue": "Routine billing and subscriber lookups run on classical GPUs,",
    "start": 99,
    "end": 107,
    "asset": "scenes/scene-09.mp4",
    "prompt": ""
  },
  {
    "id": 10,
    "title": "Quantum optimization workloads",
    "cue": "while NP-hard graph problems—like multi-path fiber congestion and Open RAN cell interference—route to hybrid quantum solvers using QAOA and Ising formulations.",
    "start": 107,
    "end": 121,
    "asset": "scenes/scene-10.mp4",
    "prompt": ""
  },
  {
    "id": 11,
    "title": "Z3 Proof Gate",
    "cue": "Before any reroute is dispatched, the Z3 Proof Gate mathematically verifies hardware limits, active link counts, and strict SLA latency ceilings.",
    "start": 121,
    "end": 132,
    "asset": "scenes/scene-11.mp4",
    "prompt": ""
  },
  {
    "id": 12,
    "title": "CEGAR repair and Saga rollback",
    "cue": "If a plan violates an SLA, CEGAR pinpoints the exact conflict in the unsat core, synthesizes a provably safe repair, and re-verifies SAT in milliseconds—backed by transactional Saga rollbacks.",
    "start": 132,
    "end": 146,
    "asset": "scenes/scene-12.mp4",
    "prompt": ""
  },
  {
    "id": 13,
    "title": "Sovereignty and regulation",
    "cue": "Zero-Outage Sovereignty & Post-Quantum Security. Telecom carriers operate under strict national laws like GDPR and lawful intercept mandates. ZeraOS enforces hard Z3 invariants on every workflow.",
    "start": 146,
    "end": 160,
    "asset": "scenes/scene-13.mp4",
    "prompt": ""
  },
  {
    "id": 14,
    "title": "Data residency enforcement",
    "cue": "If an automated export attempts to route European subscriber telemetry to U.S. Central, ZeraOS proves UNSAT in milliseconds, blocks egress before a single packet moves, and automatically heals the route to Europe-West-One.",
    "start": 160,
    "end": 177,
    "asset": "scenes/scene-14.mp4",
    "prompt": ""
  },
  {
    "id": 15,
    "title": "Post-quantum security",
    "cue": "At the same time, ZeraOS protects 5G cores and submarine cables against Harvest-Now, Decrypt-Later threats—running autonomous FIPS-203 ML-KEM-1024 post-quantum key rotations sealed in an immutable Ed25519 WORM Merkle ledger.",
    "start": 177,
    "end": 192,
    "asset": "scenes/scene-15.mp4",
    "prompt": ""
  },
  {
    "id": 16,
    "title": "LEO satellite handovers",
    "cue": "Non-Terrestrial Satellites, Disaster Response & Carrier Clearing. Beyond terrestrial fiber, ZeraOS ingests live orbital telemetry to compute zero-packet-loss handovers for LEO satellites moving at twenty-seven thousand kilometers per hour, using CRDTs for offline-first edge resilience.",
    "start": 192,
    "end": 207,
    "asset": "scenes/scene-16.mp4",
    "prompt": ""
  },
  {
    "id": 17,
    "title": "Disaster response",
    "cue": "When live seismic feeds detect an earthquake near coastal cable landing stations, ZeraOS autonomously shifts capacity to satellite or alternate corridors.",
    "start": 207,
    "end": 216,
    "asset": "scenes/scene-17.mp4",
    "prompt": ""
  },
  {
    "id": 18,
    "title": "Carrier settlement security",
    "cue": "Even high-value inter-carrier roaming settlements are protected—enforcing Z3 solvency checks, WebAuthn dual-director multi-sig quorums, and tamper-evident audit receipts.",
    "start": 216,
    "end": 225,
    "asset": "scenes/scene-18.mp4",
    "prompt": ""
  },
  {
    "id": 19,
    "title": "Legacy versus autonomous telecom",
    "cue": "The Future of Autonomous Telecom. Legacy telecom relies on two-A.M. maintenance windows and slow war-room recovery, while pure AI gambles with probabilistic guardrails.",
    "start": 225,
    "end": 231,
    "asset": "scenes/scene-19.mp4",
    "prompt": ""
  },
  {
    "id": 20,
    "title": "Final ZeraOS reveal",
    "cue": "ZeraOS replaces guesswork with mathematical certainty—delivering self-healing, quantum-ready, zero-outage autonomous networks in real time.",
    "start": 231,
    "end": 234.762438,
    "asset": "scenes/scene-20.mp4",
    "prompt": ""
  }
] as Scene[];
export const AUDIO_SECONDS = 234.762438;
export const FPS = 60;
