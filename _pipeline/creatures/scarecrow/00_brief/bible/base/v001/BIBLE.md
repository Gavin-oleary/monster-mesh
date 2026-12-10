# Scarecrow: creature bible (draft v1)

> Generated from `creature.json` (asot.creature_bible 1.0.0). Edit the JSON, not this file. Lore is **provisional** until the knowledge base replaces it.

## At a glance

| | |
|---|---|
| Type / size / CR | construct / M / 1 |
| Statblocks | MM /monster/348, XMM /monster/387, WttHC /monster/25 |
| Body plan family | biped_monster |
| Route | G |
| Render path | nanite_skinned |
| Primary measure | height = 183 cm (provisional_lore) |
| Collision capsule | r 34.0 cm, half-height 91.5 cm (space 5 ft) |
| Movement | walk 30 ft |

## Appearance

Canon: 5e/5.5e.

- Stuffed sackcloth figure shaped roughly like a person, animated by a bound evil spirit. `[scarecrow.lore.01]`
- Ragged clothes, a sack head with a carved face and long clawed fingers. `[scarecrow.lore.02]`

## Variants

| id | kind | default | asset_key | changes |
|---|---|---|---|---|
| base | base | yes | `creature.scarecrow.base` | - |

## Animation need list (root motion)

| clip | category | status | from |
|---|---|---|---|
| idle | idle | required | - |
| move_walk | move | required | walk |
| attack_claw | attack | required | action:Claw |
| attack_terrifying_glare | attack | required | action:Terrifying Glare |
| attack_fearsome_claw | attack | required | action:Fearsome Claw |
| hit_react | hit_react | required | - |
| death | death | required | - |
| cast | cast | not_required | No spellcasting or innate magic in the pinned statblocks (PD-09) |

## Behaviour (drives idle and ambient)

- Stands motionless until it strikes; its gaze terrifies and its claws slash. `[scarecrow.lore.04]`

## Open conflicts

- none

## References

Required views: front, side_left, back, three_quarter_front, head_front, head_side. Approved: 0.

## Provisional defaults relied on

PD-03, PD-04, PD-07
