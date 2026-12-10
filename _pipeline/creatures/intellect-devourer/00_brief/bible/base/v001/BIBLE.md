# Intellect Devourer: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | aberration / T / 2 |
| Statblocks | MM /monster/236, XMM /monster/259 |
| Body plan family | quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 60 cm (provisional_lore) |
| Collision capsule | r 17.0 cm, half-height 30.0 cm (space 2.5 ft) |
| Movement | walk 40 ft |

## Appearance

Canon: 5e/5.5e.

- Walking brain on four double-jointed bony legs with three-taloned feet. `[intellect-devourer.lore.01]`
- Brain matter protected by a crusty coat or clear membrane. `[intellect-devourer.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.intellect_devourer.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_claws | attack | required | action:Claws |
| attack_devour_intellect | attack | required | action:Devour Intellect |
| attack_claw | attack | required | action:Claw |
| attack_steal_body | attack | required | action:Steal Body |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Moves and attacks with shocking speed and makes warbling sounds. `[intellect-devourer.lore.04]`
- Created by mind flayers to devour minds and take over bodies. `[intellect-devourer.lore.05]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
