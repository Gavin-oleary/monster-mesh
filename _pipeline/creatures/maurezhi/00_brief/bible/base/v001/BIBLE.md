# Maurezhi: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | fiend / M / 7 |
| Statblocks | MPMM /monster/150, MTF /monster/76 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 183 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 91.5 cm (space 5 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: 5e/5.5e.

- Ghoul-like demon with an emaciated, hunched form and pale grey leathery skin. `[maurezhi.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.maurezhi.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| attack_raise_ghoul | attack | required | action:Raise Ghoul |
| attack_claws | attack | required | action:Claws |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Erratic devourer that steals the forms of those it eats. `[maurezhi.lore.02]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
