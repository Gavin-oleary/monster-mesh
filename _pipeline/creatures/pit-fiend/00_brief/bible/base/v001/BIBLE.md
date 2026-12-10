# Pit Fiend: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / L / 20 |
| Statblocks | MM /monster/310, XMM /monster/346 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 366 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 183.0 cm (space 10 ft) |
| Movement | walk 30 ft, fly 60 ft |

## Appearance

Canon: 5e/5.5e.

- Hulking scaled red humanoid devil with huge bat-like wings it often wraps around itself. `[pit-fiend.lore.01]`
- Huge venom-dripping fangs and a prehensile whip-like tail; often carries a mace. `[pit-fiend.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.pit_fiend.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| attack_mace | attack | required | action:Mace |
| attack_tail | attack | required | action:Tail |
| attack_devilish_claw | attack | required | action:Devilish Claw |
| attack_fiery_mace | attack | required | action:Fiery Mace |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | required | - |

## Behaviour (drives idle and ambient)

- Commands lesser devils; fights with bite, claws, mace and tail; casts fireballs. `[pit-fiend.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
