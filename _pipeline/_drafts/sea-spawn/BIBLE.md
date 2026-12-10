# Sea Spawn: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / M / 1 |
| Statblocks | MPMM /monster/190, VGM /monster/103 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 183 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 91.5 cm (space 5 ft) |
| Movement | walk 20 ft, swim 30 ft |

## Appearance

Canon: 5e/5.5e.

- Warped humanoid crossed with sea creatures: barnacle-crusted skin, fins, spines and fish-like features. `[sea-spawn.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.sea_spawn.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_swim | move | required | swim |
| attack_unarmed_strike | attack | required | action:Unarmed Strike |
| attack_piscine_anatomy | attack | required | action:Piscine Anatomy |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Transformed servant of sea powers, haunting coasts. `[sea-spawn.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
