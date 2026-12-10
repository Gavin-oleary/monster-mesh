# Nalfeshnee: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / L / 13 |
| Statblocks | MM /monster/285, XMM /monster/317 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 610 cm (provisional_lore) |
| Collision capsule | r 68.0 cm, half-height 305.0 cm (space 10 ft) |
| Movement | walk 20 ft, fly 30 ft |

## Appearance

Canon: 5e/5.5e.

- Corpulent bipedal demon mixing boar and ape features, with tusks and glowing red eyes. `[nalfeshnee.lore.01]`
- Tiny feathered wings, far too small for its body, that still let it fly. `[nalfeshnee.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.nalfeshnee.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| attack_horror_nimbus | attack | required | action:Horror Nimbus |
| attack_rend | attack | required | action:Rend |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Waddles rather than walks; bites and claws; uses a horror nimbus and teleports. `[nalfeshnee.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
