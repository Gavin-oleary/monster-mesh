# Homunculus: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | construct / T / 0 |
| Statblocks | MM /monster/226, XMM /monster/249 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 46 cm (provisional_lore) |
| Collision capsule | r 17.0 cm, half-height 23.0 cm (space 2.5 ft) |
| Movement | walk 20 ft, fly 40 ft |

## Appearance

Canon: 5e/5.5e.

- A tiny winged construct with leathery bat-like wings, big ears and a long tail. `[homunculus.lore.01]`
- Body sculpted from clay, ash and mandrake root. `[homunculus.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.homunculus.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| move_fly | move | required | fly |
| attack_bite | attack | required | action:Bite |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Loyal telepathic spy for its creator; bites with a sleep-inducing poison. `[homunculus.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
