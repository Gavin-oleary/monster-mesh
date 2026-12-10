# Pilot creatures: test scene handoff

Branch `creatures/pilot-test-scene` only. Nothing here is wired into a campaign scene or the Yawning Portal catalog.

- `Content/ASOT/Creatures/<Asset>/`: SKM_, SK_, PHYS_, ABP_, BP_, MI_, T_, Animations/AS_* for Troll, HookHorror (bare), Griffon, GuardDrake, AnimatedStove. `_Shared/`: M_CreatureMaster, AN_Hit.
- `Content/ASOT/Tests/Creatures/DA_CreatureTestCatalog`: a `UASOTAssemblyCatalog` with the five asset keys (`creature.<slug>.<variant>`).
- `Content/ASOT/Tests/Creatures/L_CreatureTest`: floor, light, a blocking wall and the five bodies placed from `layout-creature-test.json` (asot.visual-layout v3, entity ids `cc:instance:waterdeep-1482:<slug>_test_01`).
- `asot_integration_report.json`: checks run in the editor (same binaries as master at 2026-12-07 15:37): catalog keys resolve to Actor classes; each body has a registered query-collision capsule, not simulating, non-zero scale, grounded; a clear destination reads clear, a destination inside the wall reads blocked, and a player-size probe hits the body. All five pass.
- `lane_packages/`: per-creature handoff (statblock pins re-verified against the Dnd-Engine bestiary, body contract, approvals, provenance, known issues).

Built by the creature pipeline (`Z:\creatures-monsters\_pipeline`). Source of truth stays there; re-run `tools\unreal\commit_creature_branch.ps1` to refresh this branch.
