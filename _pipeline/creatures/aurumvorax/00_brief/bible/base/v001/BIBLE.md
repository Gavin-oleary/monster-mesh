# Aurumvorax: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | monstrosity / S / 2 |
| Statblocks | JttRC /monster/10 |
| Body plan family | quadruped |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | length = 150 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 60.0 cm (space 5 ft) |
| Movement | walk 30 ft, burrow 20 ft |

## Appearance

Canon: 5e/5.5e.

- Small eight-legged badger-like beast with long golden fur, silver eyes and coppery claws and teeth. `[aurumvorax.lore.01]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.aurumvorax.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_burrow | move | required | burrow |
| attack_bite | attack | required | action:Bite |
| attack_claw | attack | required | action:Claw |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Tolerates small animals but warns off larger creatures with a growling bark. `[aurumvorax.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side, top. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
