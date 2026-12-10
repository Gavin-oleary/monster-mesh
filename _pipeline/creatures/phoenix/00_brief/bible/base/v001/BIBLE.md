# Phoenix: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | elemental / G / 16 |
| Statblocks | MPMM /monster/181, MTF /monster/96 |
| Body plan family | hover |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 1200 cm (provisional_lore) |
| Collision capsule | r 136.0 cm, half-height 600.0 cm (space 20 ft) |
| Movement | walk 20 ft, fly 120 ft |

## Appearance

Canon: 5e/5.5e.

- Enormous bird with orange, red and violet feathers, blue-violet beak and claws, and glowing ruby eyes. `[phoenix.lore.01]`
- Body made of flame in solid shape that sheds its own light. `[phoenix.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.phoenix.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_beak | attack | required | action:Beak |
| attack_fiery_talons | attack | required | action:Fiery Talons |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Reclusive, but relentless and destructive when provoked; attacks undead on sight. `[phoenix.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
