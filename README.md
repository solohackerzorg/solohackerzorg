<div align="center">

# Muhammad Naseer

Founder and Chairperson of ASTRIV, application security and cryptography researcher, open source collaborator  
Islamabad, Pakistan

[Muhammad Naseer on LinkedIn](https://www.linkedin.com/in/realmuhammadnaseer) · [Muhammad Naseer portfolio website](https://solohackerzorg.github.io/) · [ASTRIV official website](https://astriv.co/) · [Muhammad Naseer on HackerRank](https://www.hackerrank.com/profile/realnaseerkhan)

[ASTRIV](#astriv) · [Expertise](#expertise) · [Tools](#tools-i-build) · [Open source](#open-source) · [Writing](#writing) · [Questions](#questions) · [Work with me](#work-with-me)

</div>

---

I'm Muhammad Naseer. I run ASTRIV in Islamabad, and most of my work sits somewhere between a classroom and a codebase. That sounds odd until you see the problem up close: students finish school with marks but very little idea of what the market will actually ask of them, while companies keep saying they cannot find people who can do the work. I spend my time on both sides of that gap.

## ASTRIV

[ASTRIV](https://astriv.co/) is the Academy of Science, Technology & Research for Innovative Vision. It works as one education and technology ecosystem, and the education side is still where I learn the most. I see every week how much difference reading habits, confidence and teaching that explains things properly can make.

Around that we have built the pieces that were missing. Software for institutions that has to keep working when the internet does not, because records and schedules cannot wait for a connection. Careers work for older students who are choosing a field, often with nobody at home who has done that job before. And an agency side where we build software and do security work for clients, which keeps us honest about what companies actually need from the people we are trying to prepare.

I lead the strategy and product direction, but I stay close to the daily work. If a system is awkward for the people who have to use it every day, I hear about it quickly, and that feedback is worth more than any plan written in isolation.

## Expertise

My technical work is senior level work: deciding how a system should be built, reviewing where it is likely to break, and carrying it through to something people can rely on. I am comfortable being the person who has to make the call and then live with the result.

**Software architecture and engineering.** I design and lead production systems in Python, TypeScript and JavaScript, with React, Next.js and Node.js on the product side and SQL underneath, across MySQL, MariaDB and Oracle. The unglamorous parts get my attention first: data models that will still make sense in two years, APIs that other developers can use without guessing, deployment on Linux, and code review standards that stop quality from depending on whoever happened to write the file. Much of this work is institutional software, built offline first because connectivity in an office is not something you can assume.

**Cybersecurity and vulnerability research.** I lead security audits and vulnerability research on web applications, APIs and the software supply chain, with hands-on depth in penetration testing, OSINT, digital forensics and threat analysis. My approach is simple to describe and slow to do: read the code, prove the flaw with a test that fails, fix it properly, and leave a regression test behind so it stays fixed. That is how my merged work in jwcrypto and gosec was done, and I am now a collaborator on jwcrypto. I also build open security tools of my own, including [NetDoctor, an open source domain health checker](https://github.com/solohackerzorg/netdoctor) with a [NetDoctor live demo](https://solohackerzorg.github.io/netdoctor/), and [JOSE Lab, a client side JWT, JWE and JWK security playground](https://github.com/solohackerzorg/jose-lab) with a [JOSE Lab live demo](https://solohackerzorg.github.io/jose-lab/). Both ship with tests and are built for a global audience. I am also a founding board member of VoiD Phantoms, and I have worked with multiple government and semi government organisations on OSINT and development projects.

**Artificial intelligence and data.** I direct machine learning work from framing the problem to evaluating whether the model deserves to be trusted, using Python with scikit-learn, Pandas and NumPy across classification, regression, clustering and model evaluation. On the data side I build reporting and business intelligence with SQL and Power BI. A dashboard nobody opens is decoration. The reports I care about are the ones that change a decision in a meeting.

**Education technology and leadership.** Running ASTRIV means setting direction across education programmes, software products, careers work and client delivery, and mentoring the students and engineers in between. I shape curriculum around reading, STEAM, coding and project based learning, and I spend a lot of time translating: what a learner is worried about, what an institution can actually run, what an employer will test in an interview. Those three conversations rarely use the same words, and getting them to meet is most of the job.

## Tools I build

Alongside client and institutional work, I build small open source tools that solve one problem properly. Each one ships with tests, documentation and a live demo, and each one came from something I kept needing myself.

- **[NetDoctor, open source domain health checker](https://github.com/solohackerzorg/netdoctor)**: DNS, SPF, DKIM, DMARC, TLS and security headers in one command, with category scores, copy-paste fixes and shareable links for any domain you check. [NetDoctor live demo](https://solohackerzorg.github.io/netdoctor/)
- **[JOSE Lab, JWT decoder and JOSE security analyzer](https://github.com/solohackerzorg/jose-lab)**: audit JWT, JWE, JWK and JWKS locally in your browser, including Ed25519 keys, plus a CLI, GitHub Action and VS Code extension. [JOSE Lab live demo](https://solohackerzorg.github.io/jose-lab/)
- **[PR Tracker, GitHub pull request tracker CLI](https://github.com/solohackerzorg/pr-tracker)**: every open pull request sorted by action priority, from changes requested and failing checks to stale and approved, with CSV export for reporting. [PR Tracker live demo](https://solohackerzorg.github.io/pr-tracker/)
- **[OrphanDNS, subdomain takeover monitor](https://github.com/solohackerzorg/orphandns)**: automatic subdomain discovery, dangling CNAME detection and claim checks against service fingerprints. [OrphanDNS live demo](https://solohackerzorg.github.io/orphandns/)
- **[LeakLynx, secret leak guard](https://github.com/solohackerzorg/leaklynx)**: a secrets scanner CLI, GitHub Action and pre-commit hook that catches leaked API keys, tokens, passwords and private keys before they ship. [LeakLynx live demo](https://solohackerzorg.github.io/leaklynx/)
- **[CertVerify, certificate verification system](https://github.com/solohackerzorg/certverify)**: issue certificates with signed tokens and QR codes, then verify by link or ID with expiry and revocation checks. [CertVerify live demo](https://solohackerzorg.github.io/certverify/)
- **[ScamCheck Pakistan, scam message checker](https://github.com/solohackerzorg/scamcheck-pakistan)**: paste a suspicious WhatsApp message, SMS, job post or internship offer and see the scam red flags explained in plain English. [ScamCheck Pakistan live demo](https://solohackerzorg.github.io/scamcheck-pakistan/)
- **[COMSATS Lost and Found](https://github.com/solohackerzorg/comsats-lost-and-found)**: a lost and found system for COMSATS University Islamabad to report, search, match and claim lost items with proof of ownership. [COMSATS Lost and Found live demo](https://solohackerzorg.github.io/comsats-lost-and-found/)

## Open source

I contribute to projects I actually use, mostly around security, cryptography, networking and Linux. The list below updates itself every day from merged work, so it stays honest without me touching it.

<!-- MERGED-PRS:START -->
**44 merged pull requests** in external projects, latest 20 shown:

| Pull request | Project | Merged |
| --- | --- | --- |
| [feat: allow fr-ca and plugin-provided language codes in interactive config](https://github.com/overhangio/tutor/pull/1602) | [overhangio/tutor](https://github.com/overhangio/tutor) | 2026-12-30 |
| [Return no servers for a missing or reserved realm](https://github.com/latchset/kdcproxy/pull/75) | [latchset/kdcproxy](https://github.com/latchset/kdcproxy) | 2026-12-29 |
| [Reject duplicate and self-referential crit header entries](https://github.com/latchset/jwcrypto/pull/449) | [latchset/jwcrypto](https://github.com/latchset/jwcrypto) | 2026-12-29 |
| [Wrap HOTP counter safely at u64::MAX, verify in constant time](https://github.com/latchset/kryoptic/pull/660) | [latchset/kryoptic](https://github.com/latchset/kryoptic) | 2026-12-29 |
| [Report padded length for one-shot AES-CBC-PAD encrypt into a short buffer](https://github.com/latchset/kryoptic/pull/659) | [latchset/kryoptic](https://github.com/latchset/kryoptic) | 2026-12-29 |
| [Fix PIN status flags after failed logins and PIN reset](https://github.com/latchset/kryoptic/pull/665) | [latchset/kryoptic](https://github.com/latchset/kryoptic) | 2026-12-29 |
| [Skip null SRV records in DNS discovery](https://github.com/latchset/kdcproxy/pull/73) | [latchset/kdcproxy](https://github.com/latchset/kdcproxy) | 2026-12-28 |
| [Reject truncated proxy messages instead of crashing](https://github.com/latchset/kdcproxy/pull/72) | [latchset/kdcproxy](https://github.com/latchset/kdcproxy) | 2026-12-28 |
| [Reject non-96-bit IV and truncated tag in AES-GCM](https://github.com/latchset/jwcrypto/pull/453) | [latchset/jwcrypto](https://github.com/latchset/jwcrypto) | 2026-12-28 |
| [Reject invalid HKDF and AES encrypt-data derivation parameters](https://github.com/latchset/kryoptic/pull/663) | [latchset/kryoptic](https://github.com/latchset/kryoptic) | 2026-12-28 |
| [Reject short PBES2 salt and invalid p2c on unwrap](https://github.com/latchset/jwcrypto/pull/450) | [latchset/jwcrypto](https://github.com/latchset/jwcrypto) | 2026-12-25 |
| [Reject PBKDF2 with zero iterations](https://github.com/latchset/kryoptic/pull/647) | [latchset/kryoptic](https://github.com/latchset/kryoptic) | 2026-12-25 |
| [Reject duplicate keys in JSON objects](https://github.com/latchset/jwcrypto/pull/448) | [latchset/jwcrypto](https://github.com/latchset/jwcrypto) | 2026-12-24 |
| [fix(G201): detect SQL built with fmt.Sprint and fmt.Sprintln](https://github.com/securego/gosec/pull/1931) | [securego/gosec](https://github.com/securego/gosec) | 2026-12-23 |
| [Reject invalid size when generating oct keys](https://github.com/latchset/jwcrypto/pull/442) | [latchset/jwcrypto](https://github.com/latchset/jwcrypto) | 2026-12-22 |
| [unshare: only match a numeric subid owner field when it is all digits](https://github.com/util-linux/util-linux/pull/4852) | [util-linux/util-linux](https://github.com/util-linux/util-linux) | 2026-12-22 |
| [Raise ValueError for an empty allowed_algs list](https://github.com/latchset/jwcrypto/pull/444) | [latchset/jwcrypto](https://github.com/latchset/jwcrypto) | 2026-12-21 |
| [Raise InvalidJWKValue for unsupported EC curves on import](https://github.com/latchset/jwcrypto/pull/443) | [latchset/jwcrypto](https://github.com/latchset/jwcrypto) | 2026-12-21 |
| [Fix FARM log parsing bounds and signature check](https://github.com/smartmontools/smartmontools/pull/727) | [smartmontools/smartmontools](https://github.com/smartmontools/smartmontools) | 2026-12-21 |
| [fix(G103): audit unsafe.Add](https://github.com/securego/gosec/pull/1906) | [securego/gosec](https://github.com/securego/gosec) | 2026-12-21 |
<!-- MERGED-PRS:END -->

## Writing

I write on [LinkedIn](https://www.linkedin.com/in/realmuhammadnaseer) about Pakistan's digital economy, freelancing, education and careers. Some of it is uncomfortable reading, including [30 Days to Expose Pakistan's Digital Fraud](https://www.linkedin.com/pulse/30-days-expose-pakistans-digital-fraud-muhammad-n-huizf/). I would rather say a true thing plainly than a safe thing that helps nobody.

## Questions

**Who is Muhammad Naseer?**
Muhammad Naseer is a technologist, educator and the Founder and Chairperson of ASTRIV, based in Islamabad, Pakistan. His work covers application security, cryptography, open source software, artificial intelligence and education technology. His [portfolio website](https://solohackerzorg.github.io/) and [LinkedIn profile](https://www.linkedin.com/in/realmuhammadnaseer) carry the current details.

**What is ASTRIV?**
[ASTRIV](https://astriv.co/) is the Academy of Science, Technology & Research for Innovative Vision, an education and technology ecosystem and agency in Islamabad. It connects learning, institutional software, careers work and client delivery so students can move from education into real work.

**What does Muhammad Naseer build?**
He builds and leads education technology, institutional software and security tools, and contributes security and correctness fixes to open source projects such as jwcrypto, where he is a collaborator, plus gosec, kryoptic, kdcproxy, util-linux and smartmontools. His own open source tools include NetDoctor for domain health checks, JOSE Lab for JWT, JWE and JWK security testing in the browser, PR Tracker for pull request triage, OrphanDNS for subdomain takeover monitoring, LeakLynx for secret leak scanning, CertVerify for certificate verification, ScamCheck Pakistan for spotting scam messages, and a lost and found system for COMSATS University Islamabad.

**How can I work with Muhammad Naseer or ASTRIV?**
For education, software, cybersecurity or careers work, [connect with Muhammad Naseer on LinkedIn](https://www.linkedin.com/in/realmuhammadnaseer) or start from the [ASTRIV website](https://astriv.co/).

## Work with me

If you lead a company or an institution and you are working on education, software, cybersecurity or the route from learning to career, I am open to a serious conversation. [LinkedIn](https://www.linkedin.com/in/realmuhammadnaseer) is the fastest way to reach me.

---

<div align="center">

**Muhammad Naseer**  
Founder and Chairperson, ASTRIV  
Islamabad, Pakistan

<img src="https://komarev.com/ghpvc/?username=solohackerzorg&style=flat-square&color=blueviolet" alt="Muhammad Naseer GitHub profile views counter" />

</div>
