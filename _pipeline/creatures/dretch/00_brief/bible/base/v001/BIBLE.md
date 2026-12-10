# Dretch: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / S / 1/4 |
| Statblocks | MM /monster/112, XMM /monster/132, WttHC /monster/11 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 122 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 61.0 cm (space 5 ft) |
| Movement | walk 20 ft |

## Appearance

Canon: 5e/5.5e.

- Squat, round-bodied demon on gaunt limbs; rubbery pale skin with bristles and bulging veins. `[dretch.lore.01]`
- Drooping eyes, squashed nose, lop ears and a slack mouth of small fangs; clawed hands. `[dretch.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.dretch.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_bite | attack | required | action:Bite |
| attack_claws | attack | required | action:Claws |
| attack_fetid_cloud | attack | required | action:Fetid Cloud (1/Day) |
| attack_rend | attack | required | action:Rend |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Lowly demons that fight in mobs and release a fetid cloud. `[dretch.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
