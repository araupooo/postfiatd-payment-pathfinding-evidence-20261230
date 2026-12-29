# Postfiatd Payment Pathfinding Evidence Pack

Upstream: postfiatorg/postfiatd
Pinned commit: 0085a1ff885d6a446369cf73a4430f75af22be55
Scope: payment pathfinding constraints (SendMax, DeliverMin, partial payment, default/explicit paths, RippleCalc delegation), synthetic liquidity/quality book, autobridge-style intermediate, failure modes. No Discord announcement.

## Method and limits

harness.py is a deterministic standard-library-only synthetic liquidity model: offers sorted by quality (price), consumed up to SendMax and available liquidity, partial delivery only with the flag and at or above DeliverMin, autobridge modeled as two books via an intermediate asset. It does not run postfiatd or prove live ledger pathfinding. Each claim maps in INDEX.md to a citation, exact substring checked at the pin, and a harness case. A tamper run is expected to fail and is logged.

## Claims

- C01: SendMax caps the maximum source amount the sender authorizes; getMaxSourceAmount derives the effective cap used by path calculation. Citation src/xrpld/app/tx/detail/Payment.cpp:1-722; harness case sendmax_caps_source.
- C02: DeliverMin, when present, sets a floor on delivered amount for partial payments; delivering below it is not acceptable. Citation src/xrpld/app/tx/detail/Payment.cpp:1-722; harness case deliver_min_floor.
- C03: tfPartialPayment permits delivering less than the requested amount; without it, insufficient liquidity fails instead of partially delivering. Citation src/xrpld/app/tx/detail/Payment.cpp:1-722; harness case partial_payment_flag.
- C04: tfNoRippleDirect disables the default direct path; defaultPathsAllowed reflects that flag. Citation src/xrpld/app/tx/detail/Payment.cpp:1-722; harness case no_ripple_direct.
- C05: Cross-currency payments delegate strand/liquidity calculation to RippleCalc rather than a simple balance transfer. Citation src/xrpld/app/tx/detail/Payment.cpp:1-722; harness case ripplecalc_delegation.
- C06: Explicit Paths supplied by the sender are passed into calculation alongside any default path. Citation src/xrpld/app/tx/detail/Payment.cpp:1-722; harness case explicit_paths.
- C07: Preclaim validates destination-side conditions before any path execution mutates balances. Citation src/xrpld/app/tx/detail/Payment.cpp:1-722; harness case preclaim_destination_checks.
- C08: doApply executes the payment, delivering the calculated amount or failing when liquidity/quality constraints are not met. Citation src/xrpld/app/tx/detail/Payment.cpp:1-722; harness case doapply_executes.
- C09: getMaxSourceAmount is the single helper reconciling Amount, SendMax and partial-payment semantics into a source cap. Citation src/xrpld/app/tx/detail/Payment.cpp:1-722; harness case max_source_helper.
- C10: defaultPathsAllowed gates whether the implicit default path may be used in addition to explicit paths. Citation src/xrpld/app/tx/detail/Payment.cpp:1-722; harness case default_paths_gate.
- C11: The requested delivery amount is read from sfAmount and is the target liquidity calculation tries to satisfy. Citation src/xrpld/app/tx/detail/Payment.cpp:1-722; harness case amount_target.
- C12: Preflight rejects malformed amounts and flag combinations before ledger-state checks. Citation src/xrpld/app/tx/detail/Payment.cpp:1-722; harness case preflight_validation.

## Reproduce

python3 harness.py
python3 verify_upstream.py
sha256sum -c MANIFEST.sha256
