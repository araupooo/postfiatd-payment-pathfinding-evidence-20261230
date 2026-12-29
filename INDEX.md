# Claim Index

Upstream pin: 0085a1ff885d6a446369cf73a4430f75af22be55
Format: claim | citation | exact source substring checked by verify_upstream.py | harness case

- C01 | src/xrpld/app/tx/detail/Payment.cpp:1-722 | `sfSendMax` | sendmax_caps_source
- C02 | src/xrpld/app/tx/detail/Payment.cpp:1-722 | `sfDeliverMin` | deliver_min_floor
- C03 | src/xrpld/app/tx/detail/Payment.cpp:1-722 | `tfPartialPayment` | partial_payment_flag
- C04 | src/xrpld/app/tx/detail/Payment.cpp:1-722 | `tfNoRippleDirect` | no_ripple_direct
- C05 | src/xrpld/app/tx/detail/Payment.cpp:1-722 | `RippleCalc` | ripplecalc_delegation
- C06 | src/xrpld/app/tx/detail/Payment.cpp:1-722 | `sfPaths` | explicit_paths
- C07 | src/xrpld/app/tx/detail/Payment.cpp:1-722 | `Payment::preclaim` | preclaim_destination_checks
- C08 | src/xrpld/app/tx/detail/Payment.cpp:1-722 | `Payment::doApply` | doapply_executes
- C09 | src/xrpld/app/tx/detail/Payment.cpp:1-722 | `getMaxSourceAmount` | max_source_helper
- C10 | src/xrpld/app/tx/detail/Payment.cpp:1-722 | `defaultPathsAllowed` | default_paths_gate
- C11 | src/xrpld/app/tx/detail/Payment.cpp:1-722 | `sfAmount` | amount_target
- C12 | src/xrpld/app/tx/detail/Payment.cpp:1-722 | `Payment::preflight` | preflight_validation

Artifacts: REPORT.md, INDEX.md, harness.py, verify_upstream.py, logs/harness.log, logs/verify.log, logs/clean-rerun.log, logs/tamper.log, MANIFEST.sha256.
